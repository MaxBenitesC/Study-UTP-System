import openpyxl
from datetime import datetime, date
from pathlib import Path

base_dir = Path("/home/ilkay/Documentos/UTP/CICLO_VI/GESTION_DE_PROYECTOS")
mat_dir = base_dir / "SEMANA07/MATERIALES"
out_dir = base_dir / "SEMANA07/ENTREGABLES"
out_dir.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------------
# 1. MATRIZ DE COMUNICACIONES (Lenguaje natural universitario)
# -------------------------------------------------------------
print("Actualizando Matriz de Comunicaciones...")
wb_com = openpyxl.load_workbook(mat_dir / "Formato_Tarea_Matriz_Comunicaciones.xlsx")
ws_com = wb_com.active

# Nombre del proyecto
ws_com["B3"] = "Implementación de Terminales de Autoservicio y Modernización de Cajas en Tiendas Retail — NCR VOYIX"

# Limpiar filas 7 a 10
for r in range(7, 11):
    for c in range(1, 8):
        ws_com.cell(row=r, column=c).value = None

reuniones_data = [
    (
        "Reunión de seguimiento con el cliente y comité del proyecto",
        "Quincenal",
        "Gerente de Proyecto\nRepresentante de Operaciones de Tienda\nJefe de Sistemas del Cliente",
        "Revisar el avance de instalación de las terminales de autoservicio, cumplimiento de fechas del cronograma y coordinar la intervención en las próximas tiendas.",
        "Informe de avance quincenal y acta de reunión",
        "Gerente de Proyecto",
        "Reunión virtual por Microsoft Teams, convocada con 48 horas de anticipación con agenda previa."
    ),
    (
        "Reunión diaria de coordinación técnica de instalación nocturna",
        "Diaria (durante los días de instalación)",
        "Líder Técnico de Instalación\nTécnicos de Campo\nAdministrador de Tienda Nocturno",
        "Coordinar los trabajos nocturnos de instalación de cajas y terminales (de 11:00 p. m. a 6:00 a. m.), revisar el cableado y asegurar que la tienda abra sin problemas a las 8:00 a. m.",
        "Lista de verificación y reporte de turno",
        "Líder Técnico de Instalación",
        "Presencial en la tienda donde se realiza la instalación."
    ),
    (
        "Reunión de coordinación con proveedores de cobro con tarjeta",
        "Semanal",
        "Líder Técnico de Instalación\nSoporte de Pasarela de Pagos (Niubiz / Izipay)\nSoporte de Tienda",
        "Coordinar la configuración de los equipos de cobro con tarjeta en las terminales de autoservicio y solucionar problemas de conexión bancaria.",
        "Minuta de acuerdos de la reunión",
        "Líder Técnico de Instalación",
        "Reunión virtual."
    )
]

for idx, rdata in enumerate(reuniones_data, start=7):
    for c_idx, val in enumerate(rdata, start=1):
        ws_com.cell(row=idx, column=c_idx).value = val

# Limpiar filas 14 a 19
for r in range(14, 20):
    for c in range(1, 8):
        ws_com.cell(row=r, column=c).value = None

informes_data = [
    (
        "Plan del proyecto y cronograma de instalación",
        "Al finalizar la planificación",
        "Equipo de proyecto\nGerencia de Operaciones de Tienda\nAdministradores de Tienda",
        "Informar a todos los involucrados las fechas programadas para instalar las cajas y terminales en cada una de las tiendas.",
        "Electrónico (archivo en repositorio virtual)",
        "Gerente de Proyecto",
        "Se enviará por correo corporativo y se realizará una presentación al equipo."
    ),
    (
        "Informe mensual de avance del proyecto",
        "Mensual",
        "Comité del proyecto\nGerencia del cliente",
        "Informar el número de tiendas completadas, actividades realizadas, cumplimiento de fechas y riesgos identificados.",
        "Electrónico (documento PDF)",
        "Gerente de Proyecto",
        "Se entregará en los primeros 3 días hábiles de cada mes."
    ),
    (
        "Acta de entrega y conformidad por tienda",
        "Al finalizar cada tienda intervenida",
        "Gerente de Tienda\nJefatura de Cajas\nGerente de Proyecto",
        "Formalizar que las cajas y terminales de autoservicio quedaron funcionando correctamente y que los cajeros fueron capacitados.",
        "Documento firmado y copia digital",
        "Líder Técnico de Instalación",
        "Documento necesario para dar por terminada la instalación en la tienda y dar paso al acompañamiento inicial."
    )
]

for idx, idata in enumerate(informes_data, start=14):
    for c_idx, val in enumerate(idata, start=1):
        ws_com.cell(row=idx, column=c_idx).value = val

# Limpiar filas 22 a 25
for r in range(22, 26):
    for c in range(1, 8):
        ws_com.cell(row=r, column=c).value = None

chats_data = [
    (
        "Equipo técnico de instalación nocturna",
        "A demanda (activo durante las noches de trabajo)",
        "Técnicos de campo\nEspecialistas de software\nSupervisores de tienda",
        "Coordinar el avance de la instalación en vivo y resolver dudas técnicas rápidas durante la noche.",
        "Chat empresarial (Microsoft Teams)",
        "Líder Técnico de Instalación",
        "Uso exclusivo para coordinaciones del trabajo en tienda; no compartir mensajes personales."
    ),
    (
        "Coordinación de incidentes urgentes",
        "A demanda",
        "Gerente de Proyecto\nLíder Técnico\nRepresentantes de Tienda",
        "Comunicar de forma inmediata cualquier problema grave que impida terminar la instalación a tiempo antes de abrir la tienda.",
        "Chat empresarial y llamada de respaldo",
        "Gerente de Proyecto",
        "Para casos urgentes; si no hay respuesta en 15 minutos, se realiza llamada telefónica directa."
    )
]

for idx, cdata in enumerate(chats_data, start=22):
    for c_idx, val in enumerate(cdata, start=1):
        ws_com.cell(row=idx, column=c_idx).value = val

# Políticas oficiales (enseñadas por la miss en el guion)
ws_com["A27"] = "1.- Toda reunión debe generar un acta de reunión que se enviará por correo electrónico a todos los participantes de la reunión."
ws_com["A28"] = "2.- De no haber observaciones al acta de reunión, pasadas las 48 horas útiles se considerará aprobada por los participantes."
ws_com["A29"] = "3.- Todos los documentos del proyecto deberán colocarse en el repositorio en la nube previsto para el proyecto."

com_out_file = out_dir / "Matriz_de_Comunicaciones_Semana07_NCR_VOYIX.xlsx"
wb_com.save(com_out_file)
print(f"Guardado exitoso: {com_out_file.name}")


# -------------------------------------------------------------
# 2. MATRIZ DE RIESGOS (Lenguaje claro y formato oficial)
# -------------------------------------------------------------
print("\nActualizando Matriz de Riesgos...")
wb_risk = openpyxl.load_workbook(mat_dir / "Formato_Tarea_Matriz_Riesgos_Ejemplo2.xlsx")
ws_risk = wb_risk["3 Matriz de Riesgos2"]

# Limpiar filas 4 a 10
for r in range(4, 11):
    for c in range(1, 18):
        ws_risk.cell(row=r, column=c).value = None

riesgos_data = [
    {
        "fecha": date(2026, 9, 28),
        "condicion": "Debido a fallas de compatibilidad entre los equipos de cobro con tarjeta (POS/PinPad de Niubiz o Izipay) y el sistema de las terminales de autoservicio.",
        "riesgo": "Puede ocurrir que se rechacen las tarjetas o las transacciones demoren más de lo normal durante las pruebas en tienda.",
        "consecuencia": "Se ocasionará retrasos en la entrega de las cajas de autoservicio y que no se pueda cobrar con tarjeta en la apertura de la tienda.",
        "prob": 0.4,
        "costo": 0.4,
        "tiempo": 0.7,
        "alcance": 0.5,
        "calidad": 0.8,
        "impacto": 0.8,
        "exposicion": "=E4*J4",
        "valoracion": "Alto",
        "estrategia": "Mitigación",
        "plan_accion": "Realizar pruebas previas en laboratorio técnico 2 semanas antes de instalar en tienda, asegurando la compatibilidad de los equipos con el proveedor de pagos.",
        "plan_contingencia": "Regresar temporalmente a la configuración anterior de cobro tradicional, habilitar la atención en las cajas atendidas por cajeros y solicitar soporte técnico inmediato del proveedor de pagos.",
        "dueno": "Líder Técnico de Instalación",
        "estado": "Abierto"
    },
    {
        "fecha": date(2026, 9, 28),
        "condicion": "Debido a demoras en los trámites de aduana en el Puerto del Callao o retrasos en los permisos de importación de los equipos de autoservicio.",
        "riesgo": "Puede ocurrir que las terminales de autoservicio para las tiendas de provincias no lleguen al almacén en las fechas programadas.",
        "consecuencia": "Se ocasionará que se tenga que reprogramar a los técnicos de instalación y retrasar la inauguración del autoservicio en las tiendas.",
        "prob": 0.3,
        "costo": 0.6,
        "tiempo": 0.8,
        "alcance": 0.3,
        "calidad": 0.2,
        "impacto": 0.8,
        "exposicion": "=E5*J5",
        "valoracion": "Alto",
        "estrategia": "Mitigación",
        "plan_accion": "Gestionar los permisos de importación con 45 días de anticipación y mantener un stock de reserva de equipos en el almacén local.",
        "plan_contingencia": "Usar los equipos de reserva disponibles para las tiendas prioritarias y avanzar con la actualización de las cajas comunes mientras llegan las nuevas terminales.",
        "dueno": "Encargado de Logística",
        "estado": "Abierto"
    },
    {
        "fecha": date(2026, 9, 28),
        "condicion": "Debido a cortes o variaciones de voltaje en la red eléctrica de las tiendas o falta de un buen sistema de puesta a tierra.",
        "riesgo": "Puede ocurrir que las terminales de autoservicio se apaguen repentinamente o las balanzas de seguridad se descalibren durante el día.",
        "consecuencia": "Se ocasionará errores al pesar los productos, bloqueos en las cajas y quejas de los clientes por la demora.",
        "prob": 0.5,
        "costo": 0.3,
        "tiempo": 0.4,
        "alcance": 0.4,
        "calidad": 0.8,
        "impacto": 0.8,
        "exposicion": "=E6*J6",
        "valoracion": "Alto",
        "estrategia": "Evitar",
        "plan_accion": "Revisar la instalación eléctrica de cada tienda antes de instalar los equipos y colocar un sistema de respaldo de energía (UPS) exclusivo para las terminales de autoservicio.",
        "plan_contingencia": "Conectar temporalmente los equipos a la red eléctrica estabilizada de la tienda, cambiar la balanza dañada con el kit de repuestos y calibrarla nuevamente con pesas de prueba.",
        "dueno": "Técnico Electricista del Proyecto",
        "estado": "Abierto"
    },
    {
        "fecha": date(2026, 9, 28),
        "condicion": "Debido a la falta de práctica del personal de cajas con el nuevo sistema de autoservicio y la preocupación de pensar que la máquina reemplazará su trabajo.",
        "riesgo": "Puede ocurrir que los cajeros y supervisores no sepan cómo ayudar a los clientes o tarden en desbloquear las pantallas de autoservicio cuando salte una alerta.",
        "consecuencia": "Se ocasionará desorden y colas en la zona de autoservicio, haciendo que los clientes prefieran ir a las cajas tradicionales.",
        "prob": 0.4,
        "costo": 0.2,
        "tiempo": 0.3,
        "alcance": 0.4,
        "calidad": 0.7,
        "impacto": 0.7,
        "exposicion": "=E7*J7",
        "valoracion": "Medio",
        "estrategia": "Mitigación",
        "plan_accion": "Realizar capacitaciones prácticas de 16 horas para todo el personal de cajas antes de abrir, explicando que su nuevo rol será de orientadores y apoyo al cliente.",
        "plan_contingencia": "Contar con un técnico de apoyo presente en la tienda durante los primeros 10 días para acompañar a los cajeros y resolver cualquier duda o bloqueo al instante.",
        "dueno": "Coordinador de Capacitación",
        "estado": "Abierto"
    }
]

for idx, r in enumerate(riesgos_data, start=4):
    ws_risk.cell(row=idx, column=1, value=r["fecha"])
    ws_risk.cell(row=idx, column=2, value=r["condicion"])
    ws_risk.cell(row=idx, column=3, value=r["riesgo"])
    ws_risk.cell(row=idx, column=4, value=r["consecuencia"])
    ws_risk.cell(row=idx, column=5, value=r["prob"])
    ws_risk.cell(row=idx, column=6, value=r["costo"])
    ws_risk.cell(row=idx, column=7, value=r["tiempo"])
    ws_risk.cell(row=idx, column=8, value=r["alcance"])
    ws_risk.cell(row=idx, column=9, value=r["calidad"])
    ws_risk.cell(row=idx, column=10, value=r["impacto"])
    ws_risk.cell(row=idx, column=11, value=r["exposicion"])
    ws_risk.cell(row=idx, column=12, value=r["valoracion"])
    ws_risk.cell(row=idx, column=13, value=r["estrategia"])
    ws_risk.cell(row=idx, column=14, value=r["plan_accion"])
    ws_risk.cell(row=idx, column=15, value=r["plan_contingencia"])
    ws_risk.cell(row=idx, column=16, value=r["dueno"])
    ws_risk.cell(row=idx, column=17, value=r["estado"])


# Apply risk formatting
from openpyxl.styles import Border, Side
from copy import copy
med_side = Side(style="medium")
thin_side = Side(style="thin")

for r in [5, 6, 7]:
    for c in range(1, 18):
        cell_src = ws_risk.cell(4, c)
        cell_dst = ws_risk.cell(r, c)
        cell_dst.number_format = cell_src.number_format
        if cell_src.alignment: cell_dst.alignment = copy(cell_src.alignment)
        if cell_src.font: cell_dst.font = copy(cell_src.font)
        if c == 12 and cell_src.fill: cell_dst.fill = copy(cell_src.fill)

for r in [4, 5, 6, 7]:
    ws_risk.cell(r, 1).number_format = "dd/mm/yyyy"
    for c in range(5, 12):
        ws_risk.cell(r, c).number_format = "0%"

for c in range(1, 18):
    cell7 = ws_risk.cell(7, c)
    top = cell7.border.top if cell7.border else thin_side
    left = cell7.border.left if cell7.border else thin_side
    right = cell7.border.right if cell7.border else thin_side
    cell7.border = Border(left=left, right=right, top=top, bottom=med_side)

empty_border = Border()
for r in range(8, 12):
    for c in range(1, 18):
        ws_risk.cell(r, c).border = empty_border

risk_out_file = out_dir / "Matriz_de_Riesgos_Semana07_NCR_VOYIX.xlsx"
wb_risk.save(risk_out_file)
print(f"Guardado exitoso: {risk_out_file.name}")


# -------------------------------------------------------------
# 3. MATRIZ DE INVOLUCRAMIENTO DE INTERESADOS
# -------------------------------------------------------------
print("\nActualizando Matriz de Involucramiento de Interesados...")
wb_sh = openpyxl.load_workbook(mat_dir / "Formato_Tarea_Matriz_Involucramiento_Interesados.xlsx")
ws_sh = wb_sh.active

# Limpiar filas 5 a 11
for r in range(5, 12):
    for c in range(1, 8):
        ws_sh.cell(row=r, column=c).value = None

stakeholders_data = [
    {
        "interesado": "Gerencia de Operaciones y Sistemas de la Tienda (Cliente)",
        "desconocedor": None,
        "reticente": None,
        "neutral": None,
        "de_apoyo": "Actual",
        "lider": "Deseado",
        "estrategias": "Presentar informes mensuales de avance de instalación y ahorros proyectados en tiempo de atención. Pedir su apoyo activo para coordinar con los administradores de tienda y autorizar los trabajos nocturnos."
    },
    {
        "interesado": "Supervisores y Personal de Cajas de las Tiendas",
        "desconocedor": None,
        "reticente": "Actual",
        "neutral": None,
        "de_apoyo": "Deseado",
        "lider": None,
        "estrategias": "Capacitarlos de forma práctica sobre el uso del sistema de autoservicio, aclararles que no perderán su empleo sino que tendrán el rol de orientadores de tienda, y brindarles acompañamiento técnico presencial durante sus primeros días de uso."
    },
    {
        "interesado": "Clientes y Compradores de la Tienda",
        "desconocedor": "Actual",
        "reticente": None,
        "neutral": None,
        "de_apoyo": "Deseado",
        "lider": None,
        "estrategias": "Colocar letreros claros y llamativos en la entrada de las cajas ('Cajas de Autoservicio: pague en menos de 2 minutos'), poner personal de apoyo para guiar a los clientes en sus primeras compras y dar pequeños descuentos o cupones a quienes usen las nuevas cajas."
    },
    {
        "interesado": "Proveedores de Equipos de Pago con Tarjeta (Niubiz / Izipay)",
        "desconocedor": None,
        "reticente": None,
        "neutral": "Actual",
        "de_apoyo": "Deseado",
        "lider": None,
        "estrategias": "Firmar acuerdos de tiempo de atención para las pruebas en tienda, coordinar con sus técnicos reuniones semanales y solicitar su asistencia técnica durante las noches en que se hagan las instalaciones."
    }
]

for idx, sh in enumerate(stakeholders_data, start=5):
    ws_sh.cell(row=idx, column=1, value=sh["interesado"])
    ws_sh.cell(row=idx, column=2, value=sh["desconocedor"])
    ws_sh.cell(row=idx, column=3, value=sh["reticente"])
    ws_sh.cell(row=idx, column=4, value=sh["neutral"])
    ws_sh.cell(row=idx, column=5, value=sh["de_apoyo"])
    ws_sh.cell(row=idx, column=6, value=sh["lider"])
    ws_sh.cell(row=idx, column=7, value=sh["estrategias"])

from openpyxl.styles import Font, Alignment, Border, Side
thin_side = Side(style="thin")
med_side = Side(style="medium")
for c in range(1, 8):
    cell7 = ws_sh.cell(7, c)
    cell7.border = Border(left=cell7.border.left, right=cell7.border.right, top=cell7.border.top, bottom=thin_side)

ws_sh.row_dimensions[8].height = 55.0
for c in range(1, 8):
    cell8 = ws_sh.cell(8, c)
    cell8.font = Font(name="Calibri", size=11)
    cell8.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    if c == 1:
        cell8.border = Border(left=med_side, right=thin_side, top=thin_side, bottom=med_side)
    elif c == 7:
        cell8.border = Border(left=thin_side, right=med_side, top=thin_side, bottom=med_side)
    else:
        cell8.border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=med_side)


sh_out_file = out_dir / "Matriz_de_Involucramiento_Interesados_Semana07_NCR_VOYIX.xlsx"
wb_sh.save(sh_out_file)
print(f"Guardado exitoso: {sh_out_file.name}")
