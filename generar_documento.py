from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

doc = Document()

# ---- Configuración de Estilos ----
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)
style.paragraph_format.line_spacing = 1.15
style.paragraph_format.space_after = Pt(4)

# ---- Configuración de Sección (Encabezado/Pie) ----
section = doc.sections[0]
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)

# Encabezado
header = section.header
header.is_linked_to_previous = False
hp = header.paragraphs[0]
hp.text = "BusAlarm - Sistema de Alarma Inteligente para Transporte Público"
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in hp.runs:
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(100, 100, 100)

# Pie de página con número de página
footer = section.footer
footer.is_linked_to_previous = False
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER

run = fp.add_run()
run.font.size = Pt(8)
run.font.color.rgb = RGBColor(100, 100, 100)

fldChar1 = OxmlElement('w:fldChar')
fldChar1.set(qn('w:fldCharType'), 'begin')
run._r.append(fldChar1)

instrText = OxmlElement('w:instrText')
instrText.set(qn('xml:space'), 'preserve')
instrText.text = ' PAGE '
run._r.append(instrText)

fldChar2 = OxmlElement('w:fldChar')
fldChar2.set(qn('w:fldCharType'), 'end')
run._r.append(fldChar2)

fp.add_run(" | BusAlarm v1.0")

# ============================================================
# 1. PORTADA
# ============================================================
for _ in range(4):
    doc.add_paragraph()

# Título
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("TRABAJO FINAL INTEGRADOR")
run.bold = True
run.font.size = Pt(16)
run.font.color.rgb = RGBColor(0, 51, 102)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Análisis y Metodologías de Sistemas")
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('"BusAlarm (Próxima Parada)"')
run.bold = True
run.font.size = Pt(24)
run.font.color.rgb = RGBColor(0, 70, 130)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Sistema de Alarma Inteligente para Transporte Público")
run.font.size = Pt(14)
run.font.italic = True

for _ in range(3):
    doc.add_paragraph()

# Datos
data = [
    ("Carrera:", "Analista de Sistemas / Licenciatura en Sistemas"),
    ("Proyecto:", "BusAlarm (Próxima Parada)"),
    ("Estudiantes:", "Matias Dettez y Juan Manuel Goncalves de Faría"),
    ("Profesor:", "Jonathan Zukowski"),
    ("Materia:", "Análisis y Metodología de Sistemas"),
    ("Fecha:", "Julio 2026"),
]

for label, value in data:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(label + " ")
    run.bold = True
    run.font.size = Pt(11)
    run = p.add_run(value)
    run.font.size = Pt(11)

doc.add_page_break()

# ============================================================
# 2. INTRODUCCIÓN Y OBJETIVOS DEL SISTEMA
# ============================================================
h = doc.add_heading("1. Introducción y Objetivos del Sistema", level=1)

doc.add_paragraph(
    "El transporte público es una de las herramientas de movilidad más utilizadas en las grandes "
    "ciudades. Sin embargo, existe una problemática muy importante: las personas que no se ubican "
    "en determinadas zonas no pueden viajar en colectivo sin tener que depender de mirar su "
    "ubicación en los mapas del celular (principalmente en Google Maps) durante todo el trayecto. "
    "Esto genera estrés, incomodidad y una dependencia constante de la pantalla que puede ser "
    "peligrosa en un entorno de movilidad urbana."
)
doc.add_paragraph(
    "BusAlarm (o 'Próxima Parada') es una aplicación móvil de movilidad urbana asistida por GPS "
    "diseñada para resolver este problema. El sistema permite al usuario visualizar todas las "
    "paradas de colectivo en un mapa interactivo, seleccionar su origen y destino, e iniciar un "
    "seguimiento del viaje en tiempo real. Mediante geolocalización GPS, el sistema detecta "
    "automáticamente la parada actual del usuario, calcula la distancia restante al destino y, "
    "al llegar a la parada anterior al destino, activa una alarma sonora y vibratoria para que "
    "el pasajero se prepare para descender. Una vez finalizado el viaje, el seguimiento se "
    "detiene automáticamente."
)

doc.add_paragraph("Objetivos del sistema:", style='List Bullet')
objetivos = [
    "Permitir que personas desorientadas puedan viajar en colectivo sin depender de Google Maps.",
    "Eliminar el miedo a pasarse de parada durante el viaje.",
    "Proveer una herramienta simple e intuitiva para la navegación en transporte público.",
    "Automatizar la detección de paradas y la activación de la alarma de descenso.",
    "Registrar el historial de viajes realizados por el usuario.",
]
for obj in objetivos:
    doc.add_paragraph(obj, style='List Bullet')

doc.add_page_break()

# ============================================================
# 3. INGENIERÍA DE REQUISITOS TRADICIONAL
# ============================================================
h = doc.add_heading("2. Ingeniería de Requisitos Tradicional", level=1)

# --- 3.1 Requerimientos Funcionales ---
h2 = doc.add_heading("2.1 Requerimientos Funcionales", level=2)

doc.add_paragraph(
    "A continuación se detallan los 15 requerimientos funcionales mínimos del sistema "
    "BusAlarm, numerados según el estándar RFXX."
)

rf_list = [
    ("RF01", "Inicio de Sesión",
     "El sistema debe permitir al usuario acceder a su cuenta mediante un formulario de inicio "
     "de sesión que verifique usuario y contraseña, y cargue las configuraciones guardadas "
     "del usuario."),

    ("RF02", "Registro de Usuario",
     "El sistema debe permitir al usuario crear una cuenta nueva solicitando nombre, correo "
     "electrónico y contraseña, almacenando los datos de forma segura en la base de datos."),

    ("RF03", "Visualización del Mapa de Paradas",
     "El sistema debe cargar y mostrar un mapa interactivo con todas las paradas de colectivo "
     "disponibles, incluyendo calles y ubicaciones georreferenciadas."),

    ("RF04", "Detección de Paradas Cercanas",
     "El sistema debe detectar la ubicación actual del usuario mediante GPS y mostrar las "
     "paradas de colectivo más próximas a su posición."),

    ("RF05", "Búsqueda de Parada por Nombre",
     "El sistema debe permitir al usuario buscar una parada específica por nombre, mostrando "
     "las coincidencias encontradas y su ubicación en el mapa."),

    ("RF06", "Selección de Parada de Origen",
     "El sistema debe permitir al usuario elegir la parada donde se subirá al colectivo, "
     "guardando la selección y marcándola en el mapa."),

    ("RF07", "Selección de Parada de Destino",
     "El sistema debe permitir al usuario elegir la parada donde debe descender, guardando "
     "la selección y marcándola en el mapa."),

    ("RF08", "Cálculo de Cantidad de Paradas",
     "El sistema debe determinar y mostrar la cantidad de paradas que existen entre el origen "
     "y el destino seleccionados, contando las paradas intermedias del recorrido."),

    ("RF09", "Inicio de Seguimiento del Viaje",
     "El sistema debe comenzar el monitoreo del viaje cuando el usuario sube al colectivo, "
     "activando el GPS e iniciando la verificación continua de la ubicación."),

    ("RF10", "Detección de Parada Actual",
     "El sistema debe determinar en todo momento cerca de qué parada se encuentra el usuario "
     "mediante la comparación de sus coordenadas GPS con las coordenadas de las paradas."),

    ("RF11", "Cálculo de Distancia al Destino",
     "El sistema debe medir y actualizar constantemente la distancia restante en metros entre "
     "la posición actual del usuario y la parada de destino seleccionada."),

    ("RF12", "Detección de Parada Anterior al Destino",
     "El sistema debe identificar cuándo el usuario se encuentra en la parada inmediatamente "
     "anterior a su destino, comparando la parada actual con la secuencia de la ruta."),

    ("RF13", "Activación de Alarma de Descenso",
     "El sistema debe generar una alerta sonora y vibratoria cuando el usuario esté por llegar "
     "a su destino, reproduciendo sonido, activando la vibración y mostrando una notificación "
     "en pantalla para que el pasajero se prepare para descender."),

    ("RF14", "Visualización de Información del Viaje",
     "El sistema debe mostrar durante el recorrido información útil como la parada actual, la "
     "próxima parada y la distancia restante al destino."),

    ("RF15", "Finalización del Viaje",
     "El sistema debe finalizar el seguimiento automáticamente al llegar al destino, "
     "desactivando el GPS y guardando el registro del recorrido realizado en el historial "
     "del usuario."),
]

for code, title, desc in rf_list:
    p = doc.add_paragraph()
    run = p.add_run(f"{code}: {title}")
    run.bold = True
    run.font.size = Pt(11)
    doc.add_paragraph(desc)

doc.add_page_break()

# --- 3.2 Requerimientos No Funcionales ---
h2 = doc.add_heading("2.2 Requerimientos No Funcionales", level=2)

doc.add_paragraph(
    "Los siguientes requerimientos no funcionales definen los atributos de calidad, restricciones "
    "técnicas y condiciones operativas del sistema BusAlarm."
)

rnf_list = [
    ("RNF01", "Rendimiento y Capacidad de Respuesta",
     "El sistema debe procesar las actualizaciones de geolocalización y ejecutar el cálculo de "
     "distancia en un tiempo máximo de 500 milisegundos por ciclo. La aplicación no debe "
     "superar el 10% de uso de CPU en estado activo y el 2% en estado de servicio en segundo "
     "plano, garantizando una experiencia fluida para el usuario."),

    ("RNF02", "Consumo de Batería Optimizado",
     "El sistema debe diseñarse para un consumo energético eficiente. En modo de servicio en "
     "segundo plano con GPS activo, el consumo no debe exceder el 5% de batería por hora en "
     "dispositivos de gama media. El algoritmo de ahorro inteligente (RF13) debe reducir al "
     "menos un 40% el consumo respecto a un rastreo GPS continuo sin optimización."),

    ("RNF03", "Seguridad y Privacidad de Datos",
     "El sistema debe garantizar la confidencialidad e integridad de los datos del usuario "
     "mediante: (a) cifrado TLS 1.3 para todas las comunicaciones de red, (b) cifrado AES-256 "
     "para el almacenamiento local de credenciales y tokens de autenticación, (c) cumplimiento "
     "con la Ley de Protección de Datos Personales, y (d) política de privacidad que explicite "
     "que los datos de geolocalización no serán compartidos con terceros sin consentimiento "
     "explícito."),

    ("RNF04", "Compatibilidad Multiplataforma",
     "El sistema debe ser compatible con los dos ecosistemas móviles principales: (a) iOS "
     "versión 15.0 o superior, y (b) Android versión 10.0 (API 29) o superior. La funcionalidad "
     "de servicio en segundo plano debe adaptarse a las restricciones específicas de cada "
     "sistema operativo (Background Location Limits en iOS, Doze Mode en Android)."),

    ("RNF05", "Disponibilidad y Tolerancia a Fallos",
     "El sistema debe garantizar una disponibilidad del 99.5% (tiempo de actividad) para los "
     "servicios backend de consulta de rutas y autenticación. En caso de pérdida de conexión a "
     "Internet, la aplicación debe mantener la funcionalidad de geolocalización y alarma en "
     "modo offline, utilizando los datos de rutas almacenados en caché local."),
]

for code, title, desc in rnf_list:
    p = doc.add_paragraph()
    run = p.add_run(f"{code}: {title}")
    run.bold = True
    run.font.size = Pt(11)
    doc.add_paragraph(desc)

doc.add_page_break()

# ============================================================
# 4. TÉRMINOS Y CONDICIONES
# ============================================================
h = doc.add_heading("3. Documento de Términos y Condiciones del Proyecto", level=1)

doc.add_paragraph(
    "El presente documento establece los términos, condiciones, plazos y responsabilidades "
    "que rigen el desarrollo del sistema BusAlarm ('Próxima Parada') por parte del equipo de "
    "desarrollo (en adelante, 'La Célula de Trabajo') para el cliente (en adelante, 'El "
    "Contratante'), en el marco de la materia Análisis y Metodologías de Sistemas."
)

h3 = doc.add_heading("3.1 Alcance del Proyecto", level=2)
doc.add_paragraph(
    "El alcance del proyecto comprende el diseño, desarrollo y documentación de una aplicación "
    "móvil de movilidad urbana asistida por GPS, denominada BusAlarm, que incluye los 15 "
    "requerimientos funcionales especificados en la Sección 2.1 del presente documento, así "
    "como el cumplimiento de los requerimientos no funcionales detallados en la Sección 2.2. "
    "Quedan excluidos del alcance: (a) el desarrollo de infraestructura de servidores propia "
    "(se utilizarán servicios cloud), (b) la integración con sistemas de pago electrónico, y "
    "(c) el soporte para dispositivos con sistemas operativos anteriores a los especificados "
    "en RNF04."
)

h3 = doc.add_heading("3.2 Metodología de Trabajo", level=2)
doc.add_paragraph(
    "El proyecto se desarrollará bajo el marco de trabajo ágil Scrum, con las siguientes "
    "características:\n"
    "• Duración del Sprint: 2 semanas.\n"
    "• Cantidad de Sprints planificados: 3 Sprints de desarrollo + 1 Sprint de estabilización "
    "y documentación.\n"
    "• Ceremonias: Sprint Planning (inicio de cada Sprint), Daily Standup (15 minutos, 3 veces "
    "por semana), Sprint Review y Sprint Retrospective (fin de cada Sprint).\n"
    "• Artefactos: Product Backlog, Sprint Backlog, Incremento de producto y tablero Kanban."
)

h3 = doc.add_heading("3.3 Cronograma de Entregas", level=2)

# Tabla de entregas
table = doc.add_table(rows=6, cols=4)
table.style = 'Light Grid Accent 1'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ["Fase", "Descripción", "Fecha", "Producto"]
for i, h_text in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = h_text
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True

entregas = [
    ("Fase 1", "Alcance y Estructura Legal", "Clase Presencial (18/6)", "Documento de Requisitos + Términos"),
    ("Fase 2", "Laboratorio Metodológico (Ágil)", "Clase Virtual (semana próxima)", "Backlog en Notion + HU + Sprint"),
    ("Fase 3", "Estabilización y Documentación", "Semana previa a exposición", "Documento Final PDF"),
    ("Fase 4", "Pitch de Venta y Defensa Técnica", "Clase Presencial (2/7)", "Presentación oral + soporte visual"),
    ("Post-entrega", "Ajustes y correcciones", "A definir", "Versión final del documento"),
]

for row_idx, (fase, desc, fecha, producto) in enumerate(entregas, start=1):
    table.rows[row_idx].cells[0].text = fase
    table.rows[row_idx].cells[1].text = desc
    table.rows[row_idx].cells[2].text = fecha
    table.rows[row_idx].cells[3].text = producto

doc.add_paragraph()

h3 = doc.add_heading("3.4 Estimación de Horas de Construcción", level=2)
doc.add_paragraph(
    "La estimación del esfuerzo total del proyecto se ha realizado aplicando la metodología de "
    "Puntos de Historia utilizando la serie de Fibonacci (1, 2, 3, 5, 8, 13). "
    "A continuación se detalla la estimación por Sprint:"
)

est_data = [
    ("Sprint 1", "Mapa, paradas cercanas, búsqueda, origen y destino", "13", "20"),
    ("Sprint 2", "Seguimiento, detección de parada actual, distancia, alarma", "16", "24"),
    ("Sprint 3", "Info de viaje, finalización, favoritos, historial, extras", "15", "22"),
    ("Sprint 4", "Documentación, testing, ajustes y estabilización", "10", "14"),
]

table2 = doc.add_table(rows=5, cols=4)
table2.style = 'Light Grid Accent 1'
table2.alignment = WD_TABLE_ALIGNMENT.CENTER

headers2 = ["Sprint", "Módulos", "Puntos de Historia", "Horas Estimadas"]
for i, h_text in enumerate(headers2):
    cell = table2.rows[0].cells[i]
    cell.text = h_text
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True

for row_idx, (sprint, modulos, puntos, horas) in enumerate(est_data, start=1):
    table2.rows[row_idx].cells[0].text = sprint
    table2.rows[row_idx].cells[1].text = modulos
    table2.rows[row_idx].cells[2].text = puntos
    table2.rows[row_idx].cells[3].text = horas

doc.add_paragraph()

h3 = doc.add_heading("3.5 Horas de Trabajo del Equipo", level=2)
doc.add_paragraph(
    "El equipo está compuesto por 2 integrantes. Considerando una dedicación promedio de "
    "8 horas semanales por integrante fuera del aula, más las horas de laboratorio presencial "
    "y virtual, se estima una capacidad total de:\n"
    "• Horas totales del equipo: aproximadamente 80 horas.\n"
    "• Horas estimadas del proyecto: 80 horas.\n"
    "• Margen de contingencia: 10% (8 horas) sobre las horas estimadas.\n\n"
    "Este margen cubre posibles imprevistos técnicos, correcciones y ajustes de última hora."
)

h3 = doc.add_heading("3.6 Responsabilidades del Equipo", level=2)
doc.add_paragraph(
    "Cada integrante de La Célula de Trabajo se compromete a:\n"
    "• Asistir y participar activamente en todas las ceremonias del marco ágil.\n"
    "• Cumplir con las tareas asignadas en el Sprint Backlog dentro de los plazos acordados.\n"
    "• Mantener actualizado el tablero Kanban y el Product Backlog en Notion.\n"
    "• Comunicar de forma temprana cualquier bloqueo o desviación en las tareas.\n"
    "• Participar obligatoriamente en la exposición oral del Pitch final.\n\n"
    "El equipo está conformado por Matias Dettez y Juan Manuel Goncalves de Faría, "
    "actuando como célula de desarrollo ágil bajo la supervisión del Prof. Jonathan Zukowski."
)

h3 = doc.add_heading("3.7 Propiedad Intelectual y Confidencialidad", level=2)
doc.add_paragraph(
    "El código fuente, la documentación y los artefactos generados durante el desarrollo del "
    "proyecto son de propiedad compartida entre los integrantes del equipo con fines "
    "académicos. El Contratante (cátedra) podrá utilizar el material para fines educativos y "
    "de evaluación. Los datos personales y de geolocalización de los usuarios finales serán "
    "tratados conforme a la legislación vigente en materia de protección de datos personales."
)

h3 = doc.add_heading("3.8 Aceptación", level=2)
doc.add_paragraph(
    "Las partes declaran haber leído y aceptado los términos y condiciones aquí expuestos. "
    "Este documento entra en vigencia a partir de la fecha de su firma digital y se mantendrá "
    "vigente hasta la entrega final del proyecto."
)

doc.add_paragraph()
doc.add_paragraph()

# Firma
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Firmado digitalmente por La Célula de Trabajo")
run.italic = True

doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("____________________________________")
p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p2.add_run("Nombre y Firma del Representante del Equipo")

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("____________________________________")
p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p2.add_run("Nombre y Firma del Docente / Contratante")

# ============================================================
# Guardar documento
# ============================================================
output_path = "D:\\TP Final (Analisis y Metodologia)\\Documento_Formal_BusAlarm_v2.docx"
doc.save(output_path)
print(f"Documento generado exitosamente en: {output_path}")
