#!/usr/bin/env python3
"""Construye el informe desde Markdown y actualiza el índice con LibreOffice.

Requisitos locales: pandoc, LibreOffice, python-docx y python3-uno.
Uso: python3 SEMANA08/INFORME/construir_informe_hasta_diagramas.py
No modifica fuentes históricas de SEMANA04 ni código de la aplicación.
"""

from pathlib import Path
from copy import deepcopy
import argparse
import re
import subprocess
import tempfile
import time
import uuid

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from docx.styles import BabelFish

ROOT = Path(__file__).resolve().parent
PF1_DOCX = ROOT.parent.parent / "SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.docx"
FONT = "DejaVu Serif"
BODY_COLOR = "18312B"
HEADING_COLOR = "0D5F4B"
SUBHEADING_COLOR = "117A61"
MUTED_COLOR = "5E746D"
STEM = "Informe_Veterinaria_Chumpitaz_hasta_diagramas"
MARKER = "[[INDICE_AUTOMATICO]]"


def xml_property(parent, name, **attrs):
    child = parent.find(qn("w:" + name))
    if child is None:
        child = OxmlElement("w:" + name)
        parent.append(child)
    for key, value in attrs.items():
        child.set(qn("w:" + key), str(value))
    return child


def style_font(style, name, size, bold=False, color=BODY_COLOR):
    style.font.name = name
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)
    rf = style.element.get_or_add_rPr()
    fonts = xml_property(rf, "rFonts", ascii=name, hAnsi=name, eastAsia=name, cs=name)
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn("w:" + attr), None)


def prepare_docx():
    source = (ROOT / (STEM + ".md")).read_text()
    source = re.sub(
        r"# ÍNDICE\n.*?(?=# 1\. ASPECTOS GENERALES)",
        MARKER + "\n\n", source, flags=re.S,
    )
    with tempfile.TemporaryDirectory(prefix="vet-markdown-") as td:
        md = Path(td) / "informe.md"
        md.write_text(source)
        subprocess.run([
            "pandoc", str(md), "--from=markdown-implicit_figures", "--to=docx",
            "--standalone",
            "--resource-path=" + str(ROOT), "--output=" + str(ROOT / (STEM + ".docx")),
        ], cwd=ROOT, check=True)

    d = Document(ROOT / (STEM + ".docx"))
    # Pandoc escribe algunos nombres integrados con mayúsculas que python-docx
    # no resuelve como nombres internos. Normalizar antes de aplicar estilos.
    for st in d.styles:
        st.name = BabelFish.ui2internal(st.name)
    d.core_properties.title = "Plataforma web para la Veterinaria Chumpitaz"
    d.core_properties.subject = "Análisis, Project Charter y diseño UML / DER"
    d.core_properties.author = "Equipo del proyecto Veterinaria Chumpitaz"
    d.core_properties.keywords = "Veterinaria, Spring Boot, UML, DER, citas"
    d.settings.odd_and_even_pages_header_footer = False
    for s in d.sections:
        s.page_width, s.page_height = Mm(210), Mm(297)
        s.left_margin = s.right_margin = Mm(23.5)
        s.top_margin, s.bottom_margin = Mm(22), Mm(20)
        s.header_distance, s.footer_distance = Mm(10), Mm(10)
        s.different_first_page_header_footer = True
        hp = s.header.paragraphs[0]
        hp.text = "Veterinaria Chumpitaz · Diseño del sistema"
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for run in hp.runs:
            run.font.name, run.font.size = FONT, Pt(8.5)
            run.font.color.rgb = RGBColor.from_string(MUTED_COLOR)
        border = xml_property(hp._p.get_or_add_pPr(), "pBdr")
        xml_property(border, "bottom", val="single", sz="5", space="6", color="DCE9E4")
        fp = s.footer.paragraphs[0]
        fp.text = "Página "
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        field = OxmlElement("w:fldSimple")
        field.set(qn("w:instr"), "PAGE")
        fp._p.append(field)
        for run in fp.runs:
            run.font.name, run.font.size = FONT, Pt(9)
            run.font.color.rgb = RGBColor.from_string(MUTED_COLOR)
        for part in (s.first_page_header, s.first_page_footer):
            for p in part.paragraphs:
                p.text = ""

    for name in ("Normal", "Body Text", "First Paragraph", "FirstParagraph"):
        if name not in d.styles:
            continue
        st = d.styles[name]
        style_font(st, FONT, 10.5)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.line_spacing = 1.12
        st.paragraph_format.widow_control = True
    for name in ("Heading 1", "Heading 2", "Heading 3"):
        st = d.styles[name]
        level = int(name[-1])
        style_font(st, FONT, {1: 16, 2: 12.5, 3: 11}[level], True,
                   HEADING_COLOR if level == 1 else SUBHEADING_COLOR)
        st.paragraph_format.space_before = Pt(10 if level > 1 else 14)
        st.paragraph_format.space_after = Pt(5 if level > 1 else 7)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.keep_together = True
        xml_property(st.element.get_or_add_pPr(), "outlineLvl", val=level - 1)
    for name in ("Caption", "Footnote Text"):
        if name in d.styles:
            style_font(d.styles[name], FONT, 9, color=MUTED_COLOR)
    for name in ("Source Code", "Verbatim Char"):
        if name in d.styles:
            style_font(d.styles[name], "Liberation Mono", 10)

    # Reutilizar las propiedades de los trece párrafos originales de portada.
    # El texto procede del Markdown actual, incluido «INFORME DEL PROYECTO».
    cover = Document(PF1_DOCX).paragraphs[:13]
    for target, original in zip(d.paragraphs[:13], cover):
        if target._p.pPr is not None:
            target._p.remove(target._p.pPr)
        if original._p.pPr is not None:
            target._p.insert(0, deepcopy(original._p.pPr))
        reference_run = original.runs[0] if original.runs else None
        for run in target.runs:
            if run._r.rPr is not None:
                run._r.remove(run._r.rPr)
            if reference_run is not None and reference_run._r.rPr is not None:
                run._r.insert(0, deepcopy(reference_run._r.rPr))
            run.font.name = FONT

    in_cover = True
    current_chapter = 0
    for p in d.paragraphs:
        p.paragraph_format.widow_control = True
        if p.text == MARKER:
            in_cover = False
            p.paragraph_format.page_break_before = True
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.keep_with_next = True
            continue
        if in_cover:
            p.paragraph_format.keep_together = True
            continue
        m = re.match(r"^(\d+)\. ", p.text)
        if p.style.name == "Heading 1" and m:
            current_chapter = int(m.group(1))
            if current_chapter == 1 or current_chapter == 3 or current_chapter >= 7:
                p.paragraph_format.page_break_before = True
        if p.text in ("16.2. Registro de una solicitud", "17.2. Clases y responsabilidades"):
            p.paragraph_format.page_break_before = True
        if p.text == "Objetivos específicos:":
            p.paragraph_format.keep_with_next = True
        if p._p.xpath(".//w:drawing"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.keep_together = True
        if p.text.startswith("Figura "):
            p.style = d.styles["Caption"]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(7)
            p.paragraph_format.keep_with_next = False
            p.paragraph_format.keep_together = True
            for r in p.runs:
                r.font.name, r.font.size, r.font.italic = FONT, Pt(9), True
                r.font.color.rgb = RGBColor.from_string(MUTED_COLOR)

    for table in d.tables:
        table.autofit = False
        tw = table._tbl.tblPr
        xml_property(tw, "tblLayout", type="fixed")
        xml_property(tw, "tblW", w="0", type="auto")
        borders = xml_property(tw, "tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            xml_property(borders, edge, val="single", sz="4", color="DCE9E4")
        margins = xml_property(tw, "tblCellMar")
        for edge in ("top", "bottom"):
            xml_property(margins, edge, w="50", type="dxa")
        for edge in ("left", "right"):
            xml_property(margins, edge, w="90", type="dxa")
        count = len(table.columns)
        weights = {2: [0.31, 0.69], 3: [0.23, 0.30, 0.47]}.get(count, [1 / count] * count)
        # Las tablas de causas y consecuencias requieren columnas equilibradas.
        first = " ".join(c.text for c in table.rows[0].cells)
        if "Principales causas" in first:
            weights = [0.5, 0.5]
        for col, weight in zip(table.columns, weights):
            col.width = Mm(163 * weight)
        for row_n, row in enumerate(table.rows):
            pr = row._tr.get_or_add_trPr()
            xml_property(pr, "cantSplit")
            if row_n == 0:
                xml_property(pr, "tblHeader")
            for col_n, cell in enumerate(row.cells):
                cell.width = Mm(163 * weights[col_n])
                if row_n == 0:
                    xml_property(cell._tc.get_or_add_tcPr(), "shd", fill="EAF3EE")
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.08
                    p.paragraph_format.keep_with_next = row_n == 0
                    p.paragraph_format.keep_together = True
                    for r in p.runs:
                        r.font.name, r.font.size = FONT, Pt(9.5)
                        r.font.color.rgb = RGBColor.from_string(BODY_COLOR)
                        if row_n == 0:
                            r.font.bold = True
    settings = d.settings.element
    xml_property(settings, "updateFields", val="true")
    d.save(ROOT / (STEM + ".docx"))
    print("DOCX preparado:", ROOT / (STEM + ".docx"), flush=True)


def export_with_index():
    import uno
    from com.sun.star.beans import PropertyValue
    from com.sun.star.style.BreakType import PAGE_BEFORE

    def prop(name, value):
        p = PropertyValue()
        p.Name, p.Value = name, value
        return p

    with tempfile.TemporaryDirectory(prefix="lo-vet-report-") as td:
        pipe = "vet_" + uuid.uuid4().hex
        profile = Path(td) / "profile"
        logfile = Path(td) / "libreoffice.log"
        with logfile.open("w+") as log:
            proc = subprocess.Popen([
                "libreoffice", "-env:UserInstallation=" + profile.as_uri(),
                "--headless", "--norestore", "--nodefault", "--nofirststartwizard",
                "--accept=pipe,name=" + pipe + ";urp;StarOffice.ServiceManager",
            ], stdout=log, stderr=log)
            desktop = doc = None
            try:
                local = uno.getComponentContext()
                resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
                deadline = time.monotonic() + 25
                while True:
                    try:
                        ctx = resolver.resolve("uno:pipe,name=" + pipe + ";urp;StarOffice.ComponentContext")
                        break
                    except Exception:
                        if time.monotonic() >= deadline:
                            log.seek(0)
                            raise RuntimeError("No se pudo conectar con LibreOffice. " + log.read()[-3000:])
                        time.sleep(0.25)
                desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
                # Nueva comprobación directa DOCX original -> PDF, solo lectura.
                proof_dir = ROOT / "FUENTES/REVISION_FORMATO"
                proof_dir.mkdir(exist_ok=True)
                original_doc = desktop.loadComponentFromURL(PF1_DOCX.as_uri(), "_blank", 0,
                    (prop("Hidden", True), prop("ReadOnly", True)))
                original_doc.storeToURL((proof_dir / "PF1_exportado_directamente_del_Word.pdf").as_uri(),
                    (prop("FilterName", "writer_pdf_Export"), prop("Overwrite", True)))
                original_doc.close(True)
                docx = ROOT / (STEM + ".docx")
                expected = [[c.text for row in table.rows for c in row.cells] for table in Document(docx).tables]
                doc = desktop.loadComponentFromURL(docx.as_uri(), "_blank", 0, (prop("Hidden", True), prop("UpdateDocMode", 3)))
                if doc is None:
                    raise RuntimeError("LibreOffice no abrió el DOCX.")
                if doc.TextTables.Count != len(expected):
                    raise RuntimeError("La importación cambió la cantidad de tablas.")
                for i, content in enumerate(expected):
                    table = doc.TextTables.getByIndex(i)
                    cells = sorted(table.getCellNames(), key=lambda c: (int(re.search(r'\d+', c).group()), re.match(r'[A-Z]+', c).group()))
                    actual = [table.getCellByName(c).String for c in cells]
                    normalize = lambda s: ' '.join(s.split())
                    if [normalize(s) for s in actual] != [normalize(s) for s in content]:
                        raise RuntimeError(f"La importación alteró celdas de la tabla {i + 1}.")
                search = doc.createSearchDescriptor()
                search.SearchString = MARKER
                found = doc.findFirst(search)
                if found is None:
                    raise RuntimeError("No se encontró el marcador del índice.")
                cursor = doc.Text.createTextCursorByRange(found)
                cursor.String = ""
                cursor.BreakType = PAGE_BEFORE
                toc = doc.createInstance("com.sun.star.text.ContentIndex")
                toc.Title = "ÍNDICE"
                toc.CreateFromOutline = True
                toc.CreateFromMarks = False
                toc.Level = 1
                toc.IsProtected = True
                tokens = (
                    (prop("TokenType", "TokenEntryText"),),
                    (prop("TokenType", "TokenTabStop"), prop("TabStopRightAligned", True), prop("TabStopFillCharacter", ".")),
                    (prop("TokenType", "TokenPageNumber"),),
                )
                uno.invoke(toc.LevelFormat, "replaceByIndex", (
                    1, uno.Any("[][]com.sun.star.beans.PropertyValue", tokens),
                ))
                doc.Text.insertTextContent(cursor, toc, False)
                styles = doc.StyleFamilies.getByName("ParagraphStyles")
                for name in ("Contents 1", "Contents Heading"):
                    st = styles.getByName(name)
                    st.CharFontName = FONT
                    st.CharHeight = 10.5 if name == "Contents 1" else 16
                    st.CharColor = int(BODY_COLOR if name == "Contents 1" else HEADING_COLOR, 16)
                    st.CharWeight = 100 if name == "Contents 1" else 150
                    st.ParaBottomMargin = 150 if name == "Contents 1" else 350
                    st.ParaTopMargin = 0
                    st.ParaLeftMargin = 0
                    st.ParaFirstLineIndent = 0
                    st.OutlineLevel = 0
                for _ in range(3):
                    doc.refresh()
                    toc.update()
                doc.storeAsURL(docx.as_uri(), (prop("FilterName", "Office Open XML Text"), prop("Overwrite", True)))
                doc.storeToURL((ROOT / (STEM + ".pdf")).as_uri(), (prop("FilterName", "writer_pdf_Export"), prop("Overwrite", True)))
                print("Índice actualizado y PDF exportado.", flush=True)
            finally:
                if doc is not None:
                    doc.close(True)
                if desktop is not None:
                    desktop.terminate()
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    proc.terminate()
                    proc.wait(timeout=10)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare-only", action="store_true", help="Generar Word antes de actualizar el índice y exportar.")
    parser.add_argument("--export-only", action="store_true", help="Actualizar índice/exportar el Word ya preparado.")
    args = parser.parse_args()
    if not args.export_only:
        prepare_docx()
    if not args.prepare_only:
        export_with_index()
