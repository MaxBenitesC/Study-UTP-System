#!/usr/bin/env python3
"""Verificación estructural de los entregables; no modifica sus fuentes."""
import hashlib
import io
import json
import posixpath
import re
import subprocess
import sys
import zipfile
from pathlib import Path

try:
    import pptx
except ImportError:
    sys.path.insert(0, '/tmp/vet_pptx_deps')
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from lxml import etree
from PIL import Image

ROOT = Path(__file__).resolve().parent
COURSE = ROOT.parents[1]
PPT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/'APF2_Veterinaria_Chumpitaz.pptx'
PDF = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT/'APF2_Veterinaria_Chumpitaz.pdf'

def norm(s):
    return ' '.join(s.split())

prs = Presentation(PPT)
manifest = json.loads((ROOT/'MANIFIESTO.json').read_text())
assert len(prs.slides) == len(manifest) == 18
assert abs(prs.slide_width/prs.slide_height - 16/9) < .0001
with zipfile.ZipFile(PPT) as package:
    assert package.testzip() is None
    namespace = {'ep': 'http://schemas.openxmlformats.org/officeDocument/2006/extended-properties',
                 'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}
    properties = etree.fromstring(package.read('docProps/app.xml'))
    assert properties.find('ep:Slides', namespace).text == '18'
    assert properties.find('ep:Notes', namespace).text == '18'
    assert properties.find('ep:PresentationFormat', namespace).text == 'On-screen Show (16:9)'
    presentation = etree.fromstring(package.read('ppt/presentation.xml'))
    slide_size = presentation.find('p:sldSz', namespace)
    assert (slide_size.get('cx'), slide_size.get('cy')) == ('12192000', '6858000')
    assert slide_size.get('type') in (None, 'screen16x9')
    for name in package.namelist():
        if name.endswith(('.xml', '.rels')):
            etree.fromstring(package.read(name))
        if name.endswith('.rels'):
            base = posixpath.dirname(posixpath.dirname(name))
            for relationship in etree.fromstring(package.read(name)):
                if relationship.get('TargetMode') != 'External':
                    target = posixpath.normpath(posixpath.join(base, relationship.get('Target'))).lstrip('/')
                    assert target in package.namelist(), (name, target)
        if re.fullmatch(r'ppt/(?:slides/slide|notesSlides/notesSlide)\d+\.xml', name):
            xml = package.read(name)
            assert b'type="slidenum"' not in xml and b'type="sldNum"' not in xml, name
captions, sizes = [], set()
names = ['Benites Corazón', 'Lázaro Rodríguez', 'Bonifacio Macari', 'Mendoza Pérez']
for i, slide in enumerate(prs.slides, 1):
    texts = [sh.text for sh in slide.shapes if sh.has_text_frame]
    assert norm(manifest[i-1]['titulo']) in [norm(t) for t in texts], i
    assert not re.match(r'^\d', manifest[i-1]['titulo'])
    expected = 0 if i == 18 else 1 if i == 1 else 3 if i in (6, 10, 13, 17) else 2
    pictures = [sh for sh in slide.shapes if sh.shape_type == MSO_SHAPE_TYPE.PICTURE]
    assert len(pictures) == expected, (i, len(pictures), expected)
    assert len(pictures) == len(manifest[i-1]['imagenes'])
    if i == 18:
        assert len(slide.shapes) == 1
        assert [norm(t) for t in texts if t.strip()] == ['Gracias por su atención']
    for sh in slide.shapes:
        assert sh.left >= 0 and sh.top >= 0
        assert sh.left+sh.width <= prs.slide_width+30
        assert sh.top+sh.height <= prs.slide_height+30
        if sh.has_text_frame:
            for paragraph in sh.text_frame.paragraphs:
                font_sizes = [paragraph.font.size] + [run.font.size for run in paragraph.runs]
                for font_size in filter(None, font_sizes):
                    sizes.add(int(font_size.pt))
                    assert font_size.pt >= 18
    for picture, entry in zip(pictures, manifest[i-1]['imagenes']):
        x0,y0,x1,y1 = entry['recorte_px']
        ratio = (x1-x0)/(y1-y0)
        assert abs(picture.width/picture.height-ratio)/ratio < .001, (i, entry)
        original = COURSE/entry['archivo']
        if original.suffix.lower() in ('.jpg', '.jpeg'):
            with Image.open(original) as source_image, Image.open(io.BytesIO(picture.image.blob)) as embedded:
                assert embedded.format == 'PNG'
                assert embedded.size == source_image.size
                assert embedded.convert('RGB').tobytes() == source_image.convert('RGB').tobytes(), (i, entry['archivo'])
        else:
            assert hashlib.sha256(picture.image.blob).hexdigest() == hashlib.sha256(original.read_bytes()).hexdigest(), (i, entry['archivo'])
    note = slide.notes_slide.notes_text_frame.text
    assert all(section in note for section in ['OBJETIVO', 'EXPLICACIÓN', 'ELEMENTOS QUE SEÑALAR',
                                              'ESTADO Y PRECISIONES', 'TRANSICIÓN Y ENSAYO'])
    assert not any(name in note for name in names), i
    if i > 1:
        assert not any(name in '\n'.join(texts) for name in names), i
    assert not any(term in '\n'.join(texts) for term in ['Avance 2', 'SEMANA08', 'Semana 08', 'APF2'])
snapshot = json.loads((ROOT/'HUELLAS_FUENTES.json').read_text())
change_log = ROOT/'CAMBIOS_FUENTES_AUTORIZADOS.json'
changes = json.loads(change_log.read_text()) if change_log.exists() else {}
for source, digest in snapshot.items():
    if source in changes:
        assert changes[source]['sha256_anterior'] == digest, source
        digest = changes[source]['sha256_actual']
    assert hashlib.sha256((COURSE/source).read_bytes()).hexdigest() == digest, source
pdf_info = subprocess.check_output(['pdfinfo', str(PDF)], text=True)
assert re.search(r'^Pages:\s+18$', pdf_info, re.M)
assert re.search(r'^Page size:\s+960\.\d+ x 540 pts', pdf_info, re.M)
pdf_text = subprocess.check_output(['pdftotext', '-layout', str(PDF), '-'], text=True)
pages = pdf_text.split('\f')
assert len([p for p in pages if p.strip()]) == 18
for i, page in enumerate(pages[:18]):
    assert norm(manifest[i]['titulo']) in norm(page), (i+1, 'título ausente en PDF')
print('OK: 18 diapositivas y 18 páginas PDF en 16:9.')
print('OK: portada y cierre acordados; títulos sin numeración ni etiquetas de entrega.')
print('OK: '+str(sum(len(s['imagenes']) for s in manifest))+' evidencias con recortes nativos; PNG originales intactas y JPEG convertidas sin pérdida de píxeles.')
print('OK: la diapositiva 18 contiene únicamente Gracias por su atención.')
print('OK: 18 notas completas, sin responsables asignados ni nombres de expositores.')
print('OK: metadatos coherentes: 18 diapositivas, 18 notas y formato 16:9.')
print('OK: XML legibles y relaciones internas completas.')
print('OK: las diapositivas proyectadas no tienen campos automáticos de numeración.')
print('OK: cajas dentro del lienzo; fuentes editables entre '+str(min(sizes))+' y '+str(max(sizes))+' pt.')
if changes:
    print('OK: '+str(len(snapshot)-len(changes))+' fuentes originales intactas y '+str(len(changes))+' corrección autorizada registrada.')
else:
    print('OK: '+str(len(snapshot))+' archivos originales de código/capturas conservan sus huellas.')
