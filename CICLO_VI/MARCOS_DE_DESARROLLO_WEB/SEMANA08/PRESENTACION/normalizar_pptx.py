#!/usr/bin/env python3
"""Actualiza los metadatos OpenXML sin modificar las diapositivas o notas."""
from __future__ import annotations
import argparse
import io
import posixpath
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from lxml import etree
from PIL import Image

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL = 'http://schemas.openxmlformats.org/package/2006/relationships'
EP = 'http://schemas.openxmlformats.org/officeDocument/2006/extended-properties'
VT = 'http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes'
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
CP = 'http://schemas.openxmlformats.org/package/2006/metadata/core-properties'
DC = 'http://purl.org/dc/elements/1.1/'
DT = 'http://purl.org/dc/terms/'
XSI = 'http://www.w3.org/2001/XMLSchema-instance'


def xml(element):
    return etree.tostring(element, xml_declaration=True, encoding='UTF-8', standalone=True)


def normalizar(path: Path, thumbnail: Path | None = None):
    with zipfile.ZipFile(path) as source:
        assert source.testzip() is None
        infos = source.infolist()
        parts = {i.filename: source.read(i.filename) for i in infos}
    original = dict(parts)
    presentation = etree.fromstring(parts['ppt/presentation.xml'])
    rels = etree.fromstring(parts['ppt/_rels/presentation.xml.rels'])
    targets = {r.get('Id'): r.get('Target') for r in rels}
    slides = []
    titles = []
    for item in presentation.findall(f'{{{P}}}sldIdLst/{{{P}}}sldId'):
        target = targets[item.get(f'{{{R}}}id')]
        name = posixpath.normpath(posixpath.join('ppt', target)).lstrip('/')
        slides.append(name)
        slide = etree.fromstring(parts[name])
        texts = slide.xpath('//p:sp/p:txBody', namespaces={'p': P})
        strings = [' '.join(t.xpath('.//a:t/text()', namespaces={'a': A})).strip() for t in texts]
        titles.append(next((t for t in strings if t), ''))
    count = len(slides)
    notes = [n for n in parts if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml', n)]
    size = presentation.find(f'{{{P}}}sldSz')
    if abs(int(size.get('cx'))/int(size.get('cy'))-16/9) < .001:
        size.set('type', 'screen16x9')
        fmt = 'On-screen Show (16:9)'
    else:
        fmt = 'Custom'
    parts['ppt/presentation.xml'] = xml(presentation)

    previous_app = etree.fromstring(parts['docProps/app.xml'])
    app = etree.Element(f'{{{EP}}}Properties', nsmap={None: EP, 'vt': VT})
    application = previous_app.findtext(f'{{{EP}}}Application', '')
    if application == 'Microsoft Macintosh PowerPoint':
        application = 'python-pptx'
    for tag, value in [('Application', application), ('PresentationFormat', fmt),
                       ('Slides', str(count)), ('Notes', str(len(notes))),
                       ('HiddenSlides', '0'), ('MMClips', '0'), ('ScaleCrop', 'false')]:
        etree.SubElement(app, f'{{{EP}}}{tag}').text = value
    pairs = etree.SubElement(app, f'{{{EP}}}HeadingPairs')
    vector = etree.SubElement(pairs, f'{{{VT}}}vector', size='4', baseType='variant')
    for tag, value in [('lpstr', 'Theme'), ('i4', '1'), ('lpstr', 'Slide Titles'), ('i4', str(count))]:
        variant = etree.SubElement(vector, f'{{{VT}}}variant')
        etree.SubElement(variant, f'{{{VT}}}{tag}').text = value
    part_titles = etree.SubElement(app, f'{{{EP}}}TitlesOfParts')
    vector = etree.SubElement(part_titles, f'{{{VT}}}vector', size=str(count+1), baseType='lpstr')
    for title in ['Office Theme', *titles]:
        etree.SubElement(vector, f'{{{VT}}}lpstr').text = title
    for tag in ['LinksUpToDate', 'SharedDoc', 'HyperlinksChanged']:
        etree.SubElement(app, f'{{{EP}}}{tag}').text = 'false'
    etree.SubElement(app, f'{{{EP}}}AppVersion').text = previous_app.findtext(f'{{{EP}}}AppVersion', '1.0000')
    parts['docProps/app.xml'] = xml(app)

    core = etree.fromstring(parts['docProps/core.xml'])
    modified_by = core.find(f'{{{CP}}}lastModifiedBy')
    if modified_by is None:
        modified_by = etree.SubElement(core, f'{{{CP}}}lastModifiedBy')
    modified_by.text = 'Equipo Veterinaria Chumpitaz'
    for tag in ['created', 'modified']:
        element = core.find(f'{{{DT}}}{tag}')
        if element is None:
            element = etree.SubElement(core, f'{{{DT}}}{tag}')
        if tag == 'modified' or (element.text or '').startswith('2013-'):
            element.text = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
            element.set(f'{{{XSI}}}type', 'dcterms:W3CDTF')
    parts['docProps/core.xml'] = xml(core)

    root_rels = etree.fromstring(parts['_rels/.rels'])
    content_types = etree.fromstring(parts['[Content_Types].xml'])
    for relationship in list(root_rels):
        if relationship.get('Type', '').endswith('/metadata/thumbnail'):
            parts.pop(relationship.get('Target', '').lstrip('/'), None)
            root_rels.remove(relationship)
    for override in list(content_types):
        if 'thumbnail' in override.get('PartName', ''):
            content_types.remove(override)
    if thumbnail and thumbnail.is_file():
        # Miniatura de la portada renderizada, no edición de las capturas originales.
        with Image.open(thumbnail) as cover:
            thumb = cover.convert('RGB')
            thumb.thumbnail((640, 360))
            stream = io.BytesIO()
            thumb.save(stream, format='JPEG', quality=90)
        parts['docProps/thumbnail.jpeg'] = stream.getvalue()
        ids = {r.get('Id') for r in root_rels}
        index = 1
        while f'rId{index}' in ids:
            index += 1
        etree.SubElement(root_rels, f'{{{REL}}}Relationship', Id=f'rId{index}',
                         Type=REL+'/metadata/thumbnail', Target='docProps/thumbnail.jpeg')
        if not any(t.get('Extension') == 'jpeg' for t in content_types):
            etree.SubElement(content_types, f'{{{CT}}}Default', Extension='jpeg', ContentType='image/jpeg')
    parts['_rels/.rels'] = xml(root_rels)
    parts['[Content_Types].xml'] = xml(content_types)

    # Los XML de diapositivas, notas, layouts y todas las imágenes de evidencia quedan intactos.
    for name, data in original.items():
        if name.startswith(('ppt/slides/', 'ppt/notesSlides/', 'ppt/media/', 'ppt/slideLayouts/', 'ppt/slideMasters/')):
            assert parts[name] == data, name
    temporary = path.with_name(path.name+'.normalizado.tmp')
    with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_DEFLATED) as output:
        pending = dict(parts)
        for info in infos:
            if info.filename in pending:
                output.writestr(info, pending.pop(info.filename))
        for name, data in pending.items():
            output.writestr(name, data)
    with zipfile.ZipFile(temporary) as output:
        assert output.testzip() is None
    temporary.replace(path)
    return count, len(notes)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('pptx', type=Path)
    parser.add_argument('--miniatura', type=Path)
    args = parser.parse_args()
    slides, notes = normalizar(args.pptx, args.miniatura)
    print(f'Metadatos actualizados: {slides} diapositivas, {notes} notas; archivo {args.pptx}')
