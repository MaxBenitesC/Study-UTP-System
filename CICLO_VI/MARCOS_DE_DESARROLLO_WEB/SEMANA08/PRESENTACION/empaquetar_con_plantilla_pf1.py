#!/usr/bin/env python3
"""Conserva el contenedor PF1 que el usuario abrió en Keynote; sustituye contenido.

No guarda una PPTX con python-pptx ni con LibreOffice. PptxGenJS crea los objetos
editables. Solo se actualizan las relaciones, recortes, notas y datos del paquete.
La alternativa visual usa exactamente el mismo contenedor y una PNG por página.
"""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
import zipfile
from pathlib import Path

from lxml import etree as ET
from PIL import Image

ROOT = Path(__file__).resolve().parent
COURSE = ROOT.parents[1]
COMPAT = ROOT / 'COMPATIBILIDAD'
TEMPLATE = COURSE / 'SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pptx'
MODEL = json.loads((COMPAT / 'MODELO_EDITABLE.json').read_text())
NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'rel': 'http://schemas.openxmlformats.org/package/2006/relationships',
    'ct': 'http://schemas.openxmlformats.org/package/2006/content-types',
    'ep': 'http://schemas.openxmlformats.org/officeDocument/2006/extended-properties',
    'vt': 'http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes',
    'dc': 'http://purl.org/dc/elements/1.1/',
    'cp': 'http://schemas.openxmlformats.org/package/2006/metadata/core-properties',
    'dcterms': 'http://purl.org/dc/terms/',
}


def el(prefix, local, **attrs):
    return ET.Element('{%s}%s' % (NS[prefix], local), **attrs)


def xml(element):
    return ET.tostring(element, xml_declaration=True, encoding='UTF-8', standalone=True)


def prepare_png():
    dest = ROOT / 'DERIVADOS/PNG_COMPATIBILIDAD'
    dest.mkdir(exist_ok=True)
    mapping = {}
    for source in sorted({o['archivo'] for s in MODEL['diapositivas'] for o in s['objetos'] if o['tipo'] == 'imagen'}):
        original = COURSE / source
        if original.suffix.lower() in ('.jpg', '.jpeg'):
            target = dest / (original.stem + '.png')
            with Image.open(original) as im:
                pixels = im.convert('RGB')
                # PNG sin EXIF/ICC: exactamente los píxeles RGB decodificados.
                plain = Image.new('RGB', pixels.size)
                plain.paste(pixels)
                plain.save(target)
            with Image.open(original) as original_im, Image.open(target) as converted:
                assert original_im.convert('RGB').tobytes() == converted.convert('RGB').tobytes()
            mapping[source] = str(target.relative_to(COURSE))
        else:
            mapping[source] = source
    (COMPAT / 'MAPA_PNG.json').write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n')
    print('Preparadas 3 copias PNG sin pérdida de píxeles; originales intactos.')


def make_note(template_bytes, text):
    note = ET.fromstring(template_bytes)
    tree = note.find('p:cSld/p:spTree', NS)
    for shape in list(tree.findall('p:sp', NS)):
        ph = shape.find('p:nvSpPr/p:nvPr/p:ph', NS)
        if ph is not None and ph.get('type') == 'sldNum':
            tree.remove(shape)
    body = next(shape.find('p:txBody', NS) for shape in tree.findall('p:sp', NS)
                if (shape.find('p:nvSpPr/p:nvPr/p:ph', NS) is not None and
                    shape.find('p:nvSpPr/p:nvPr/p:ph', NS).get('type') == 'body'))
    for paragraph in list(body.findall('a:p', NS)):
        body.remove(paragraph)
    for line in text.split('\n'):
        paragraph = el('a', 'p')
        run = el('a', 'r')
        run.append(el('a', 'rPr', lang='es-PE', sz='1200', dirty='0'))
        txt = el('a', 't')
        txt.text = line
        run.append(txt)
        paragraph.append(run)
        paragraph.append(el('a', 'endParaRPr', lang='es-PE', sz='1200', dirty='0'))
        body.append(paragraph)
    return xml(note)


def note_relationships(index):
    rels = ET.Element('{%s}Relationships' % NS['rel'], nsmap={None:NS['rel']})
    for rid, kind, target in [
        ('rId1', 'notesMaster', '../notesMasters/notesMaster1.xml'),
        ('rId2', 'slide', '../slides/slide%d.xml' % index),
    ]:
        rels.append(el('rel', 'Relationship', Id=rid, Type=NS['r']+'/'+kind, Target=target))
    return xml(rels)


def visual_slide(old_slide, index):
    slide = ET.fromstring(old_slide)
    common = slide.find('p:cSld', NS)
    common.set('name', MODEL['diapositivas'][index-1]['titulo'])
    tree = common.find('p:spTree', NS)
    for node in list(tree):
        if ET.QName(node).localname not in ('nvGrpSpPr', 'grpSpPr'):
            tree.remove(node)
    for node in list(common):
        if node is not tree:
            common.remove(node)
    pic = el('p', 'pic')
    nv = el('p', 'nvPicPr')
    nv.append(el('p', 'cNvPr', id='2', name='Diapositiva visual', descr=MODEL['diapositivas'][index-1]['titulo']))
    locks = el('p', 'cNvPicPr')
    locks.append(el('a', 'picLocks', noChangeAspect='1'))
    nv.append(locks)
    nv.append(el('p', 'nvPr'))
    pic.append(nv)
    fill = el('p', 'blipFill')
    blip = el('a', 'blip')
    blip.set('{%s}embed' % NS['r'], 'rId3')
    fill.append(blip)
    stretch = el('a', 'stretch')
    stretch.append(el('a', 'fillRect'))
    fill.append(stretch)
    pic.append(fill)
    props = el('p', 'spPr')
    transform = el('a', 'xfrm')
    transform.append(el('a', 'off', x='0', y='0'))
    transform.append(el('a', 'ext', cx='12192000', cy='6858000'))
    props.append(transform)
    geom = el('a', 'prstGeom', prst='rect')
    geom.append(el('a', 'avLst'))
    props.append(geom)
    pic.append(props)
    tree.append(pic)
    rels = ET.Element('{%s}Relationships' % NS['rel'], nsmap={None:NS['rel']})
    for rid, kind, target in [
        ('rId1', 'slideLayout', '../slideLayouts/slideLayout1.xml'),
        ('rId2', 'notesSlide', '../notesSlides/notesSlide%d.xml' % index),
        ('rId3', 'image', '../media/diapositiva-%02d.png' % index),
    ]:
        rels.append(el('rel', 'Relationship', Id=rid, Type=NS['r']+'/'+kind, Target=target))
    return xml(slide), xml(rels)


def package(mode, preview_dir=None):
    source_hash = hashlib.sha256(TEMPLATE.read_bytes()).hexdigest()
    with zipfile.ZipFile(TEMPLATE) as base:
        old = {name:base.read(name) for name in base.namelist() if not name.endswith('/')}
    parts = {name:data for name,data in old.items()
             if not name.startswith(('ppt/slides/', 'ppt/notesSlides/', 'ppt/media/'))}
    if mode == 'editable':
        with zipfile.ZipFile(COMPAT / 'Base_PptxGenJS.pptx') as generated:
            for name in generated.namelist():
                if not name.endswith('/') and name.startswith(('ppt/slides/', 'ppt/media/')):
                    parts[name] = generated.read(name)
        for index, spec in enumerate(MODEL['diapositivas'], 1):
            name = 'ppt/slides/slide%d.xml' % index
            slide = ET.fromstring(parts[name])
            slide.find('p:cSld', NS).set('name', spec['titulo'])
            pictures = slide.findall('p:cSld/p:spTree/p:pic', NS)
            images = [o for o in spec['objetos'] if o['tipo'] == 'imagen']
            assert len(pictures) == len(images)
            for picture, image in zip(pictures, images):
                fill = picture.find('p:blipFill', NS)
                crop = fill.find('a:srcRect', NS)
                if crop is None:
                    crop = el('a', 'srcRect')
                    fill.insert(1, crop)
                for side, ratio in image['crop'].items():
                    crop.set(side, str(round(ratio*100000)))
            # Mantiene el radio exactamente como en la composición aprobada.
            shapes = slide.findall('p:cSld/p:spTree/p:sp', NS)
            expected = [o for o in spec['objetos'] if o['tipo'] != 'imagen']
            assert len(shapes) == len(expected)
            for shape, obj in zip(shapes, expected):
                if obj['tipo'] == 'forma' and obj['forma'] == 'roundRect':
                    adjustments = shape.find('p:spPr/a:prstGeom/a:avLst', NS)
                    for adjustment in list(adjustments):
                        adjustments.remove(adjustment)
                    adjustments.append(el('a', 'gd', name='adj', fmla='val '+str(round(obj['radius']*100000))))
            parts[name] = xml(slide)
        target = ROOT / 'APF2_Veterinaria_Chumpitaz.pptx'
    else:
        assert preview_dir is not None
        for index in range(1,19):
            slide, rels = visual_slide(old['ppt/slides/slide1.xml'], index)
            parts['ppt/slides/slide%d.xml' % index] = slide
            parts['ppt/slides/_rels/slide%d.xml.rels' % index] = rels
            parts['ppt/media/diapositiva-%02d.png' % index] = (preview_dir/('diapositiva-%02d.png' % index)).read_bytes()
        target = ROOT / 'Veterinaria_Chumpitaz_visual.pptx'
    for index, spec in enumerate(MODEL['diapositivas'],1):
        parts['ppt/notesSlides/notesSlide%d.xml' % index] = make_note(old['ppt/notesSlides/notesSlide1.xml'], spec['notas'])
        parts['ppt/notesSlides/_rels/notesSlide%d.xml.rels' % index] = note_relationships(index)

    presentation = ET.fromstring(parts['ppt/presentation.xml'])
    slide_ids = presentation.find('p:sldIdLst', NS)
    for item in list(slide_ids):
        slide_ids.remove(item)
    rels = ET.fromstring(parts['ppt/_rels/presentation.xml.rels'])
    for relationship in list(rels):
        if relationship.get('Type').endswith('/slide'):
            rels.remove(relationship)
    for index in range(1,19):
        rid = 'rId'+str(index+99)
        sid = el('p','sldId',id=str(index+255))
        sid.set('{%s}id' % NS['r'],rid)
        slide_ids.append(sid)
        rels.append(el('rel','Relationship',Id=rid,Type=NS['r']+'/slide',Target='slides/slide%d.xml' % index))
    size = presentation.find('p:sldSz', NS)
    size.set('cx','12192000')
    size.set('cy','6858000')
    size.attrib.pop('type',None)  # El contenedor PF1 tampoco declara type.
    parts['ppt/presentation.xml'] = xml(presentation)
    parts['ppt/_rels/presentation.xml.rels'] = xml(rels)

    content = ET.fromstring(parts['[Content_Types].xml'])
    for item in list(content):
        if item.get('PartName','').startswith(('/ppt/slides/', '/ppt/notesSlides/', '/ppt/media/')):
            content.remove(item)
    for index in range(1,19):
        for directory, basename, kind in [('slides','slide','slide'), ('notesSlides','notesSlide','notesSlide')]:
            content.append(el('ct','Override',PartName='/ppt/%s/%s%d.xml' % (directory,basename,index),
                              ContentType='application/vnd.openxmlformats-officedocument.presentationml.%s+xml' % kind))
    assert any(item.get('Extension') == 'png' for item in content)
    parts['[Content_Types].xml'] = xml(content)

    app = ET.fromstring(parts['docProps/app.xml'])
    for local, text in [('Slides','18'),('Notes','18'),('PresentationFormat','On-screen Show (16:9)')]:
        app.find('ep:'+local, NS).text = text
    # Conserva los grupos de títulos usados por la plantilla que funciona.
    counts = app.findall('ep:HeadingPairs/vt:vector/vt:variant/vt:i4',NS)
    labels = app.findall('ep:HeadingPairs/vt:vector/vt:variant/vt:lpstr',NS)
    for label, count in zip(labels,counts):
        if 'slide' in (label.text or '').lower():
            count.text = '18'
    vector = app.find('ep:TitlesOfParts/vt:vector',NS)
    previous_counts = sum(int(c.text) for label,c in zip(labels,counts) if 'slide' not in (label.text or '').lower())
    existing = list(vector)[:previous_counts]
    if mode == 'editable':
        existing[0].text = 'Liberation Sans'
        existing[1].text = 'DejaVu Sans Mono'
    for item in list(vector):
        vector.remove(item)
    for item in existing:
        vector.append(copy.deepcopy(item))
    for spec in MODEL['diapositivas']:
        title = el('vt','lpstr')
        title.text = spec['titulo']
        vector.append(title)
    vector.set('size',str(len(vector)))
    parts['docProps/app.xml'] = xml(app)
    core = ET.fromstring(parts['docProps/core.xml'])
    for prefix, local, text in [
        ('dc','title','Plataforma web para la Veterinaria Chumpitaz'),
        ('dc','subject','Modelado UML e implementación web'),
        ('dc','creator','Equipo del proyecto Veterinaria Chumpitaz'),
        ('cp','lastModifiedBy','Equipo del proyecto Veterinaria Chumpitaz'),
        ('dc','description','Presentación universitaria de 18 diapositivas.'),
    ]:
        item = core.find(prefix+':'+local,NS)
        if item is None:
            item = el(prefix,local)
            core.append(item)
        item.text = text
    modified = core.find('dcterms:modified', NS)
    if modified is not None:
        modified.text = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    parts['docProps/core.xml'] = xml(core)

    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as out:
        for name,data in parts.items():
            out.writestr(name,data)
    assert hashlib.sha256(TEMPLATE.read_bytes()).hexdigest() == source_hash
    preserved = [name for name in old if name.startswith(('ppt/slideMasters/','ppt/slideLayouts/','ppt/theme/','ppt/notesMasters/'))]
    assert all(parts[name] == old[name] for name in preserved)
    report = {'modo':mode,'plantilla':str(TEMPLATE.relative_to(COURSE)),
              'sha256_plantilla':source_hash,'partes_plantilla_conservadas':preserved,
              'salida':target.name,'sha256_salida':hashlib.sha256(target.read_bytes()).hexdigest(),
              'diapositivas':18,'notas':18,
              'generador_objetos':'PptxGenJS 3.12.0' if mode == 'editable' else 'Una PNG completa por diapositiva'}
    (COMPAT/('RECONSTRUCCION_'+mode.upper()+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('Creado:',target.name,'—',len(preserved),'partes internas PF1 conservadas byte a byte.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('modo',choices=('preparar','editable','visual'))
    parser.add_argument('--renders',type=Path)
    args = parser.parse_args()
    if args.modo == 'preparar':
        prepare_png()
    else:
        package(args.modo,args.renders)
