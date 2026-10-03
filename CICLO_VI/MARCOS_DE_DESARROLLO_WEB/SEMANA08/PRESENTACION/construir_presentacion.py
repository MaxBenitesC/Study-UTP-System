#!/usr/bin/env python3
"""Construye una presentación editable; encuadra las imágenes sin alterarlas."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

try:
    import pptx
except ImportError:
    sys.path.insert(0, '/tmp/vet_pptx_deps')

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
COURSE = HERE.parents[1]
ASSETS = COURSE / 'SEMANA08/CAPTURAS_PPT'
SPEC = COURSE / 'SEMANA08/ESPECIFICACION_PPT_VETERINARIA_18_SLIDES.md'
OUT = HERE / 'Veterinaria_Chumpitaz.pptx'
BG, NAVY, INK = 'F5F7FB', '0F172A', '1F2937'
GREEN, CYAN, MUTED, BORDER = '059669', '0891B2', '475569', 'D8DFEA'
DARK, WHITE, MINT = '0B1120', 'FFFFFF', '34D399'
FONT, MONO = 'Liberation Sans', 'DejaVu Sans Mono'
W, H = 40/3, 7.5

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
prs._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}sldSz').set('type', 'screen16x9')
prs.core_properties.title = 'Plataforma web para la Veterinaria Chumpitaz'
prs.core_properties.subject = 'Diseño UML e implementación web'
prs.core_properties.author = 'Equipo Veterinaria Chumpitaz'
prs.core_properties.keywords = 'Veterinaria, UML, DER, Spring Boot, Thymeleaf, Bootstrap'
prs.core_properties.comments = 'Presentación universitaria con notas de exposición independientes de quien exponga.'
manifest: list[dict] = []
guion: list[str] = ['# Guion de apoyo de la presentación\n\nNotas independientes de la persona que exponga. Tiempo provisional: 14 min 40 s, más transiciones.\n']


def color(value):
    return RGBColor.from_string(value)


def rect(slide, x, y, w, h, fill=WHITE, line=None, radius=False):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                               Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color(fill)
    if line:
        sh.line.color.rgb = color(line)
        sh.line.width = Pt(.7)
    else:
        sh.line.fill.background()
    if radius:
        sh.adjustments[0] = .08
    for effect in sh._element.xpath('.//a:effectRef'):
        effect.set('idx', '0')
    return sh


def txt(slide, text, x, y, w, h, size=22, bold=False, shade=INK,
        align=PP_ALIGN.LEFT, font=FONT, valign=MSO_ANCHOR.TOP):
    sh = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(.015)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = valign
    for i, line in enumerate(text.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.font.name = font
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color(shade)
        p.space_before = Pt(0)
        p.space_after = Pt(4 if '\n' in text else 0)
        p.line_spacing = 1.02
    return sh


def badge(slide, text, x=.55, y=1.04, w=2.40, shade=GREEN, fill='E5F4ED'):
    rect(slide, x, y, w, .36, fill=fill, radius=True)
    txt(slide, text, x+.11, y+.035, w-.22, .29, 18, True, shade)


def new_slide(title, state=None, dark=False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color(DARK if dark else BG)
    index = len(prs.slides)
    manifest.append({'slide': index, 'titulo': title, 'imagenes': []})
    if not dark:
        txt(slide, title, .55, .36, 12.20, .60, 32, True, NAVY)
        rect(slide, .55, .94, 12.23, .025, GREEN)
        if state:
            badge(slide, state)
    return slide


def pic(slide, file, roi, box, caption=None, caption_y=None, caption_size=19,
        panel=True, panel_fill=WHITE, panel_line=BORDER, pad=.07):
    path = file if isinstance(file, Path) else ASSETS / file
    with Image.open(path) as im:
        iw, ih = im.size
    x0, y0, x1, y1 = roi or (0, 0, iw, ih)
    assert 0 <= x0 < x1 <= iw and 0 <= y0 < y1 <= ih, (path.name, roi, (iw, ih))
    x, y, w, h = box
    if panel:
        rect(slide, x, y, w, h, panel_fill, panel_line, radius=True)
    rw, rh = x1-x0, y1-y0
    scale = min((w-2*pad)/rw, (h-2*pad)/rh)
    pw, ph = rw*scale, rh*scale
    px, py = x+(w-pw)/2, y+(h-ph)/2
    sh = slide.shapes.add_picture(str(path), Inches(px), Inches(py), Inches(pw), Inches(ph))
    sh.crop_left, sh.crop_right = x0/iw, (iw-x1)/iw
    sh.crop_top, sh.crop_bottom = y0/ih, (ih-y1)/ih
    sh.name = f'Evidencia: {path.name} | {caption or "detalle"}'
    sh._element.nvPicPr.cNvPr.set('descr', caption or path.stem)
    manifest[-1]['imagenes'].append({'archivo': str(path.relative_to(COURSE)),
                                    'recorte_px': [x0, y0, x1, y1], 'caption': caption,
                                    'caja_pulgadas': list(box)})
    if caption:
        cy = caption_y if caption_y is not None else y+h+.10
        txt(slide, caption, x, cy, w, .61, caption_size, True,
            WHITE if panel_fill == DARK else MUTED)
    return sh


def takeaway(slide, text, y=6.88, size=22):
    rect(slide, .55, y-.09, .06, .37, GREEN)
    txt(slide, text, .76, y-.04, 11.98, .43, size, False, INK)


def ideas(slide, lines, x, y, w, size=22, step=.63):
    for i, text in enumerate(lines):
        rect(slide, x, y+i*step+.10, .055, .21, GREEN)
        txt(slide, text, x+.20, y+i*step, w-.20, step-.07, size)


spec = SPEC.read_text()
fichas = {}
for match in re.finditer(r'^### Ficha S(\d+) —.*?\n(.*?)(?=^### Ficha S|^## Resumen de montaje)', spec, re.M | re.S):
    fichas[int(match[1])] = match[2]


def notes(slide, index, extra=''):
    ficha = fichas.get(index, '')
    objective = re.search(r'\*\*Objetivo:\*\* (.*)', ficha)
    explanation = re.search(r'\*\*Nota de exposición:\*\* «(.*?)»', ficha, re.S)
    pointing = re.search(r'\*\*Señalamiento:\*\* (.*)', ficha)
    precision = re.search(r'\*\*Precisión:\*\* (.*)', ficha)
    transition = re.search(r'\*\*(?:Paso a la siguiente|Paso al cierre|Transición[^:]*):\*\* «(.*?)»', ficha)
    seconds = re.search(r'\*\*Tiempo de ensayo:\*\* (\d+) segundos', ficha)
    state = ('Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados.'
             if 3 <= index <= 9 else
             'Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD.'
             if 10 <= index <= 17 else 'Contexto del proyecto y exposición universitaria.')
    text = '\n\n'.join([
        'OBJETIVO\n'+(objective[1] if objective else 'Presentar el proyecto y su evidencia.'),
        'EXPLICACIÓN\n'+(explanation[1].replace('\n', ' ') if explanation else
           ('Presentamos la plataforma web para la Veterinaria Chumpitaz. Seguiremos una solicitud de cita para enlazar el problema, los diagramas y las pantallas del prototipo.' if index == 1 else 'Gracias por su atención. Quedamos atentos a sus preguntas sobre el modelado y la implementación.')),
        'ELEMENTOS QUE SEÑALAR\n'+(pointing[1] if pointing else 'Relacionar las imágenes y sus captions con la idea central del título.'),
        'ESTADO Y PRECISIONES\n'+state+(' '+precision[1] if precision else '')+(' '+extra if extra else ''),
        'TRANSICIÓN Y ENSAYO\n'+(transition[1] if transition else
            ('Pasamos del contexto a los actores, luego a los datos, las interacciones y la implementación.' if index != 18 else 'Abrir el espacio de preguntas.'))+
        '\nTiempo provisional: '+(seconds[1] if seconds else ('20' if index == 1 else '10'))+' segundos.'
    ])
    slide.notes_slide.notes_text_frame.text = text
    guion.append('\n## '+manifest[-1]['titulo']+'\n\n'+text+'\n')


HOME = '01_pagina_principal.png'
FORM = '02_formulario_reserva.png'
TICKET = '03_comprobante_cita.png'
CU, CL, SQ = '09_uml_casos_de_uso.jpeg', '10_uml_clases.jpeg', '11_uml_secuencia.jpeg'
HOME_ROI = (286, 180, 1644, 914)
FORM_ROI = (700, 240, 1200, 810)
TICKET_ROI = (638, 148, 1260, 1008)
CU_CLIENT = (0, 5, 884, 355)
CU_ADMIN = (0, 360, 884, 865)
CL_OWNER = (0, 4, 255, 385)
CL_CITA = (85, 410, 430, 785)
SQ_INSERT = (748, 237, 1048, 304)

# Portada: autoría, sin número de entrega ni responsables por bloques.
s = new_slide('Plataforma web para la Veterinaria Chumpitaz', dark=True)
rect(s, .72, .62, .64, .07, MINT)
txt(s, 'Plataforma web para la\nVeterinaria Chumpitaz', .70, 1.02, 7.28, 2.01, 44, True, WHITE)
txt(s, 'Diseño UML e implementación web', .72, 3.07, 7.2, .60, 24, False, MINT)
txt(s, 'INTEGRANTES', .72, 4.02, 6.9, .40, 20, True, MINT)
txt(s, 'Benites Corazón Max Anderson\nLázaro Rodríguez Wilson Daniel\nBonifacio Macari Jorge Antonio\nMendoza Pérez Peter', .72, 4.47, 7.35, 1.54, 20, False, WHITE)
txt(s, 'Marcos de Desarrollo Web', .72, 6.35, 7.3, .40, 20, True, WHITE)
txt(s, 'Docente: Hernán Francisco Peña Carnero', .72, 6.82, 7.35, .38, 20, False, 'AAB8CC')
pic(s, HOME, HOME_ROI, (8.30, 1.76, 4.35, 3.28), 'Plataforma web de la veterinaria',
    caption_y=5.21, panel_fill=DARK, panel_line='334155', pad=.02)
notes(s, 1)

s = new_slide('Problemática y objetivo de la plataforma')
pic(s, HERE/'DERIVADOS/Problematica_PF1-06.png', (160, 527, 1328, 1378),
    (.55, 1.46, 6.00, 4.27), 'Problema identificado en PF1')
pic(s, HOME, HOME_ROI, (6.78, 1.46, 6.00, 4.27), 'Prototipo web actual')
ideas(s, ['Coordinación por canales tradicionales e información distribuida.',
          'Objetivo: organizar la información y las solicitudes de cita.'], .55, 6.24, 12.20, step=.47)
notes(s, 2, 'La problemática parte del diagnóstico de PF1. No se presentan métricas de mejora verificadas. Las cifras promocionales visibles en la web no constituyen resultados de investigación.')

s = new_slide('Casos de uso: visión general', 'Diseño propuesto')
pic(s, CU, None, (.55, 1.57, 5.90, 5.05), 'Actores y alcance funcional')
pic(s, CU, CU_CLIENT, (6.78, 1.57, 6.00, 2.68), 'Solicitud de cita: detalle del cliente')
ideas(s, ['Cliente: consulta y solicita.', 'Administración: gestiona las citas.',
          'Soporte TI: mantiene usuarios y contenido.'], 6.78, 5.16, 6.00, step=.60)
notes(s, 3)

s = new_slide('Actores y funcionalidades del sistema', 'Diseño propuesto')
pic(s, CU, CU_CLIENT, (.55, 1.57, 6.00, 4.20), 'Cliente: consulta y solicitud')
pic(s, CU, CU_ADMIN, (6.78, 1.57, 6.00, 4.20), 'Administración y soporte: gestión')
ideas(s, ['Solicitud: propietario, mascota, servicio, fecha y horario.',
          'Gestión administrativa: requiere iniciar sesión.'], .55, 6.24, 12.20, step=.47)
notes(s, 4, 'Las relaciones include representan pasos incluidos en los casos de uso: no opciones independientes. Consulta de productos, seguimiento y gestión son alcance diseñado; no funciones verificadas en el prototipo.')

s = new_slide('Diagrama de clases: estructura del sistema', 'Diseño propuesto')
pic(s, CL, None, (.55, 1.57, 5.90, 5.05), 'Modelo de clases del sistema')
pic(s, CL, CL_CITA, (6.78, 1.57, 6.00, 3.05), 'Cita, servicio y estado: detalle')
ideas(s, ['Propietario y Mascota: solicitante y paciente.', 'Cita: fecha, hora y estado.',
          'Servicio: atención solicitada.'], 6.78, 5.18, 6.00, size=21, step=.70)
notes(s, 5, 'Propietario solicita; Usuario gestiona. PanelAdministracion administra varias citas. No inventar multiplicidades para Usuario–PanelAdministracion. Estas clases no existen todavía como entidades Java en la aplicación.')

s = new_slide('Entidades, relaciones y estados de cita', 'Diseño propuesto')
pic(s, CL, CL_OWNER, (.55, 1.57, 3.89, 4.05), 'Propietario y sus mascotas: detalle')
pic(s, CL, CL_CITA, (4.72, 1.57, 3.89, 4.05), 'Cita, servicio y estados: detalle')
der = COURSE/'SEMANA08/INFORME/DIAGRAMAS/DER_Veterinaria_Chumpitaz.png'
pic(s, der, (574, 1544, 977, 2225), (8.89, 1.57, 3.89, 4.05), 'DER: claves de Cita (detalle)')
txt(s, 'Propietario–Mascota: 1 a 1..*     Mascota–Cita: 1 a 0..*', .55, 6.65, 8.18, .39, 20)
txt(s, 'PK identifica · FK relaciona', 8.89, 6.65, 3.89, .43, 20, True, GREEN)
notes(s, 6, 'Se incorpora el DER creado para el capítulo 18 del informe sin añadir una diapositiva. Mostrar idCita como PK y las FK de propietario, mascota, gestor, servicio y estado. PK identifica una fila; FK relaciona tablas. El DER completo está en el informe. La relación Propietario–Mascota exige al menos una mascota en este diseño; Mascota puede tener cero o muchas citas. Cada cita corresponde a un servicio. Estados propuestos: PENDIENTE, CONFIRMADA, CANCELADA y REPROGRAMADA. No existe BD implementada; no confundir claves futuras con el código aleatorio del comprobante.')

s = new_slide('Diagrama de secuencia: visión general', 'Diseño propuesto')
pic(s, SQ, None, (.55, 1.57, 8.80, 4.98), 'Seis participantes y dos momentos del proceso')
pic(s, SQ, SQ_INSERT, (9.58, 1.57, 3.20, 1.94), 'Registro previsto con estado PENDIENTE', caption_y=3.68)
ideas(s, ['Lectura de arriba hacia abajo.', 'Solicitud y gestión posterior.', 'Persistencia prevista en BD.'], 9.58, 4.76, 3.20, size=21, step=.72)
notes(s, 7, 'Contar seis participantes: Cliente, Vista, Controller, Servicio de Citas, Base de Datos y Personal Administrativo. El texto del PDF original dice cinco; seguir el dibujo. La línea horizontal separa la solicitud de la gestión posterior.')

s = new_slide('Registro de una solicitud de cita', 'Diseño propuesto')
pic(s, SQ, (0, 0, 1060, 402), (.55, 1.57, 8.40, 3.70), 'Recorrido previsto de la solicitud')
pic(s, SQ, SQ_INSERT, (9.20, 1.57, 3.58, 3.70), 'Persistencia prevista de la cita')
ideas(s, ['Vista: recibe y valida los datos.', 'Controller y Servicio: procesan la solicitud.',
          'BD: guarda; la respuesta vuelve a la Vista.'], .55, 5.99, 12.20, step=.40, size=21)
notes(s, 8, 'El INSERT, la respuesta JSON y el idCita persistido son parte del diseño. El código actual no envía una solicitud POST a un servicio de negocio; usa JavaScript y sessionStorage.')

s = new_slide('Gestión posterior de la solicitud', 'Diseño propuesto')
pic(s, SQ, (435, 405, 1263, 705), (.55, 1.57, 8.40, 3.70), 'Actualización solicitada por administración')
pic(s, SQ, (745, 495, 1040, 565), (9.20, 1.57, 3.58, 3.70), 'Cambio de estado previsto en la BD')
ideas(s, ['Administración solicita el cambio al Controller.', 'El Servicio actualiza el estado en la BD.',
          'La confirmación regresa a administración.'], .55, 5.99, 12.20, step=.40, size=21)
notes(s, 9, 'En este tramo la flecha llega directamente desde Personal Administrativo al Controller. El Controller delega cambiarEstado en Servicio de Citas; no añadir un paso por la Vista. El panel y la actualización en BD están pendientes.')

s = new_slide('Configuración y arranque con Spring Boot', 'Implementado')
rect(s, .55, 1.57, 7.20, 4.23, WHITE, BORDER, radius=True)
pic(s, '12_codigo_dependencias_pom.png', (40, 70, 1043, 506), (.65, 1.69, 7.00, 3.22),
    'pom.xml: Java, Web MVC y Thymeleaf', caption_y=5.98, panel=False)
txt(s, 'Java 21 · Web MVC + Thymeleaf', .82, 5.15, 6.60, .45, 22, True, GREEN)
pic(s, '08_arranque_spring_boot.png', (20, 208, 475, 360), (8.00, 1.57, 4.78, 1.43),
    panel_fill=DARK, panel_line='334155', pad=.06)
pic(s, '08_arranque_spring_boot.png', (1200, 637, 1920, 718), (8.00, 3.16, 4.78, 1.45),
    'Aplicación iniciada en el puerto 8080', caption_y=4.76, panel_fill=WHITE)
txt(s, 'Tomcat embebido\nlocalhost:8080', 8.04, 5.40, 4.67, .86, 22, True, GREEN)
takeaway(s, 'Java 21 · Spring Boot 4.1.1 · Web MVC · Thymeleaf')
notes(s, 10, 'El POM muestra dependencias; el log demuestra el arranque. Tomcat atiende HTTP en el puerto 8080. Web MVC aporta el manejo de solicitudes; Thymeleaf resuelve las plantillas. Spring Cloud aparece en el POM, pero no prueba microservicios implementados. Se usa un recorte para el banner y otro para las líneas de arranque.')

s = new_slide('Controlador y renderización con Thymeleaf', 'Implementado')
pic(s, '13_codigo_controlador_rutas.png', (0, 50, 827, 565), (.55, 1.57, 7.20, 4.23),
    'InicioVeterinaria.java: rutas GET y vistas')
pic(s, HOME, HOME_ROI, (8.00, 1.57, 4.78, 4.23), 'index.html: página renderizada')
takeaway(s, 'URL → Controller → nombre de vista → plantilla HTML')
notes(s, 11, 'return "index" resuelve templates/index.html; return "confirmacion" resuelve la plantilla del comprobante. /confirmacion.html es una ruta GET del controlador, no una prueba de que sea un archivo servido desde static. La integración de Thymeleaf es básica: no hay atributos th:* ni datos enviados mediante Model.')

s = new_slide('Funcionamiento actual y alcance pendiente')
pic(s, '14_codigo_reserva_sessionstorage.png', (90, 32, 645, 286), (.55, 1.46, 7.20, 2.12),
    'Datos que forman el comprobante')
pic(s, '14_codigo_reserva_sessionstorage.png', (65, 302, 1076, 615), (.55, 4.14, 7.20, 2.09),
    'Guardado temporal y apertura de la vista')
rect(s, 8.00, 1.46, 4.78, 5.44, WHITE, BORDER, radius=True)
badge(s, 'Implementado', 8.25, 1.73, 2.45)
txt(s, 'Formulario y comprobante\nDatos en sessionStorage\nImpresión del navegador', 8.27, 2.33, 4.25, 1.49, 21)
badge(s, 'Pendiente', 8.25, 4.05, 2.10, shade=CYAN, fill='E1F1F6')
txt(s, 'Procesamiento en el servidor\nServicio y base de datos\nAutenticación y administración', 8.27, 4.65, 4.23, 1.78, 21)
notes(s, 12, 'La generación CHUMP usa un número aleatorio, no una clave de BD. sessionStorage conserva información por sesión/pestaña; el comprobante se abre en una pestaña nueva del mismo origen. El fallo reportado del fondo oscurecido después de cerrar no se corrigió: la exposición usa estas evidencias y cualquier demo debe ensayarse. No afirmar que el cierre del modal quedó reparado.')

s = new_slide('Servicios y navegación de la plataforma', 'Implementado')
pic(s, HOME, HOME_ROI, (.55, 1.57, 3.89, 3.30), 'Inicio y acceso a la reserva')
pic(s, '06_catalogo_especialidades.png', (290, 242, 1600, 845), (4.72, 1.57, 3.89, 3.30),
    'Catálogo de servicios')
pic(s, '07_seccion_emergencias.png', (294, 430, 1047, 807), (8.89, 1.57, 3.89, 3.30),
    'Información de urgencias')
for x, action in zip((.55, 4.72, 8.89), ('Consultar información', 'Explorar especialidades', 'Acceder a la reserva')):
    txt(s, action, x, 5.77, 3.89, .57, 22, True, GREEN)
takeaway(s, 'La navegación conecta información, especialidades y acceso al formulario.')
notes(s, 13, 'Los servicios presentados son contenido de interfaz; el catálogo de productos del modelo aún es propuesto. Los números promocionales de la portada web no se usan como evidencia de impacto. La captura de urgencias es información de la página, no validación de disponibilidad clínica.')

s = new_slide('Diseño de la interfaz con Bootstrap', 'Implementado')
rect(s, .55, 1.57, 7.20, 4.38, WHITE, BORDER, radius=True)
pic(s, '15_codigo_bootstrap_columnas.png', (205, 40, 955, 160), (.75, 1.82, 6.80, 1.28), panel=False)
txt(s, 'col-12: una columna\ncol-md-6: dos columnas\ncol-lg-4: tres columnas', .90, 3.65, 6.55, 1.62, 22, True, GREEN, font=MONO)
txt(s, 'Fila y columnas de las tarjetas', .55, 6.05, 7.20, .50, 19, True, MUTED)
pic(s, FORM, FORM_ROI, (8.00, 1.57, 4.78, 4.38), 'Formulario dentro de un modal')
takeaway(s, 'Bootstrap organiza la distribución y los componentes de interfaz.', y=6.88, size=21)
notes(s, 14, 'required es una validación del navegador; las reglas de negocio y la validación en el servidor quedan pendientes. Las clases de columnas prueban la distribución declarada, no una prueba exhaustiva de cada pantalla y navegador.')

s = new_slide('Demostración de la solicitud de cita', 'Implementado')
pic(s, FORM, FORM_ROI, (.55, 1.57, 6.00, 4.38), 'Datos ingresados en el formulario')
pic(s, TICKET, (663, 419, 1235, 715), (6.78, 1.57, 6.00, 4.38), 'Resumen generado por el prototipo')
takeaway(s, 'Propietario y mascota · Servicio · Fecha y turno')
notes(s, 15, 'Ambas capturas corresponden al mismo ejemplo de escritorio. La etiqueta de éxito pertenece a la interfaz: no demuestra confirmación administrativa ni agenda persistida. No comprobar disponibilidad real ni enviar WhatsApp en esta demostración.')

s = new_slide('Comprobante e impresión', 'Implementado')
pic(s, TICKET, TICKET_ROI, (.55, 1.57, 6.00, 4.38), 'Comprobante en el navegador')
pic(s, '04_vista_impresion_pdf.png', (510, 111, 1703, 925), (6.78, 1.57, 6.00, 4.38),
    'Vista previa para imprimir o guardar PDF')
takeaway(s, 'El navegador permite imprimir el resumen o guardarlo como PDF.')
notes(s, 16, 'window.print abre la vista previa del navegador. La captura demuestra la opción de guardar, no que ya se entregó un PDF al negocio. WhatsApp usa un número de muestra y no envía mensajes automáticamente. El botón Cerrar se muestra como parte de la interfaz, sin afirmar que su incidencia fue corregida.')

s = new_slide('Adaptación a dispositivos móviles')
badge(s, 'Vista probada: 390 × 844', w=3.67)
pic(s, '16_inicio_movil_390x844.png', (168, 70, 561, 915), (.55, 1.57, 3.89, 4.38), 'Inicio móvil')
pic(s, '18_formulario_movil_completado_390x844.png', (157, 57, 551, 905),
    (4.72, 1.57, 3.89, 4.38), 'Formulario móvil completo')
pic(s, '20_comprobante_movil_390x844.png', (153, 63, 547, 908),
    (8.89, 1.57, 3.89, 4.38), 'Comprobante móvil: parte superior')
takeaway(s, 'Menú adaptable · Campos organizados · Datos ajustados al ancho')
notes(s, 17, 'La captura del comprobante es parcial: no muestra los botones inferiores. Algunas opciones se abrevian por el ancho disponible. Esta evidencia corresponde al tamaño probado, no a validación de todos los móviles. El desplazamiento vertical de páginas largas es normal.')

s = new_slide('Gracias por su atención', dark=True)
rect(s, 6.34, .83, .64, .07, MINT)
txt(s, 'Gracias por su atención', .75, 1.35, 11.83, 1.00, 44, True, WHITE, PP_ALIGN.CENTER)
txt(s, '¿Preguntas?', .75, 2.47, 11.83, .55, 26, False, MINT, PP_ALIGN.CENTER)
pic(s, HOME, HOME_ROI, (3.00, 3.35, 3.18, 2.20), 'Plataforma web', panel_fill=DARK, panel_line='334155')
pic(s, TICKET, TICKET_ROI, (7.15, 3.35, 3.18, 2.20), 'Solicitud demostrada', panel_fill=DARK, panel_line='334155')
txt(s, 'Equipo Veterinaria Chumpitaz', .75, 6.45, 11.83, .50, 22, False, 'AAB8CC', PP_ALIGN.CENTER)
notes(s, 18)


def validate():
    assert len(prs.slides) == 18
    for index, slide in enumerate(prs.slides, 1):
        assert len(manifest[index-1]['imagenes']) == (1 if index == 1 else 2 if index == 18 else
                                                   3 if index in (6, 10, 13, 17) else 2)
        assert slide.notes_slide.notes_text_frame.text.strip()
        for sh in slide.shapes:
            assert sh.left >= 0 and sh.top >= 0, (index, sh.name)
            assert sh.left+sh.width <= prs.slide_width+30, (index, sh.name, 'ancho')
            assert sh.top+sh.height <= prs.slide_height+30, (index, sh.name, 'alto')
    assert not any(re.match(r'^\d', item['titulo']) for item in manifest)


if __name__ == '__main__':
    # Retirar los campos automáticos también de las plantillas y páginas de notas.
    # Así no aparecen si posteriormente se cambia de diseño o se imprimen notas.
    containers = [*prs.slide_masters, *prs.slide_layouts, prs.notes_master]
    containers.extend(s.notes_slide for s in prs.slides)
    for container in containers:
        for shape in list(container.shapes):
            if shape.is_placeholder and shape.placeholder_format.type in {
                PP_PLACEHOLDER.SLIDE_NUMBER, PP_PLACEHOLDER.DATE, PP_PLACEHOLDER.FOOTER
            }:
                shape._element.getparent().remove(shape._element)
    validate()
    prs.save(OUT)
    from normalizar_pptx import normalizar
    normalizar(OUT)
    (HERE/'MANIFIESTO.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    (HERE/'GUION_DE_APOYO.md').write_text('\n'.join(guion))
    source_paths = list((COURSE/'SEMANA08/Veterinaria/veterinaria/src').rglob('*'))
    source_paths += list(ASSETS.rglob('*'))
    source_paths += [COURSE/'SEMANA08/Veterinaria/veterinaria/pom.xml']
    snapshot = {str(p.relative_to(COURSE)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in source_paths if p.is_file()}
    (HERE/'HUELLAS_FUENTES.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2)+'\n')
    print(f'PPTX creada: {OUT}\nDiapositivas: {len(prs.slides)}\nImágenes insertadas: {sum(len(m["imagenes"]) for m in manifest)}')
