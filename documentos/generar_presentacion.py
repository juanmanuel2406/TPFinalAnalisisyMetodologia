from pptx import Presentation
from pptx.util import Inches, Pt, Cm, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

W = prs.slide_width
H = prs.slide_height

# Color palette
DARK_BLUE = RGBColor(0, 51, 102)
MED_BLUE = RGBColor(0, 105, 180)
LIGHT_BLUE = RGBColor(0, 150, 220)
ACCENT_ORANGE = RGBColor(255, 140, 0)
WHITE = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(240, 240, 240)
DARK_GRAY = RGBColor(50, 50, 50)

def add_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, w, h, color, alpha=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, w, h, text, font_size=18, bold=False, color=DARK_GRAY, alignment=PP_ALIGN.LEFT, font_name='Calibri', italic=False):
    txBox = slide.shapes.add_textbox(left, top, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.italic = italic
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_bullet_list(slide, left, top, w, h, items, font_size=16, color=DARK_GRAY):
    txBox = slide.shapes.add_textbox(left, top, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = 'Calibri'
        p.space_after = Pt(6)
        p.level = 0
    return txBox

# ============================================================
# SLIDE 1: PORTADA
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_bg(slide, DARK_BLUE)

# Accent bar at top
add_rect(slide, 0, 0, W, Inches(0.15), ACCENT_ORANGE)

# Left decorative bar
add_rect(slide, Inches(0.8), Inches(1.5), Inches(0.08), Inches(3.5), ACCENT_ORANGE)

add_text_box(slide, Inches(1.3), Inches(1.8), Inches(10), Inches(1.2),
             "TRABAJO FINAL INTEGRADOR", font_size=18, bold=True, color=ACCENT_ORANGE)

add_text_box(slide, Inches(1.3), Inches(2.3), Inches(10), Inches(1.2),
             "Análisis y Metodologías de Sistemas", font_size=14, color=WHITE)

add_text_box(slide, Inches(1.3), Inches(3.0), Inches(10), Inches(1.5),
             "BusAlarm (Próxima Parada)", font_size=42, bold=True, color=WHITE)

add_text_box(slide, Inches(1.3), Inches(4.0), Inches(10), Inches(0.8),
             "Sistema de Alarma Inteligente para Transporte Público", font_size=20, color=LIGHT_GRAY)

# Bottom info
add_rect(slide, 0, Inches(6.2), W, Inches(1.3), RGBColor(0, 40, 80))
add_text_box(slide, Inches(1.3), Inches(6.4), Inches(5), Inches(0.4),
             "Matias Dettez  |  Juan Manuel Goncalves de Faría", font_size=16, color=WHITE)
add_text_box(slide, Inches(1.3), Inches(6.8), Inches(5), Inches(0.4),
             "Prof. Jonathan Zukowski  |  Julio 2026", font_size=14, color=LIGHT_GRAY)

# ============================================================
# SLIDE 2: EL PROBLEMA
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "❓ El Problema", font_size=32, bold=True, color=DARK_BLUE)

add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

items = [
    "Las personas que no se ubican en determinadas zonas no pueden viajar en colectivo sin depender de mirar Google Maps permanentemente.",
    "Esto genera estrés, incomodidad, y una experiencia de viaje frustrante.",
    "El pasajero no puede relajarse, escuchar música o dormirse por miedo a pasarse la parada.",
    "No existe una solución simple que automatice el aviso de descenso.",
]
add_bullet_list(slide, Inches(0.8), Inches(1.6), Inches(11), Inches(3), items, font_size=18, color=DARK_GRAY)

# Quote box
quote_box = add_rect(slide, Inches(0.8), Inches(4.5), Inches(11.5), Inches(1.5), LIGHT_GRAY)
add_text_box(slide, Inches(1.2), Inches(4.7), Inches(10.5), Inches(1.2),
             "\"Necesitamos una aplicación que nos avise cuándo bajarnos, para no tener que estar todo el viaje mirando el teléfono.\"",
             font_size=20, italic=True, color=MED_BLUE, alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 3: LA SOLUCIÓN
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "✅ La Solución: BusAlarm", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

steps = [
    ("1", "Abrir App", "Mapa interactivo con\n todas las paradas"),
    ("2", "Elegir Origen", "Tocás en el mapa\ntu parada de subida"),
    ("3", "Elegir Destino", "Seleccionás tu\nparada de bajada"),
    ("4", "Iniciar Viaje", "GPS activado,\n seguimiento en curso"),
    ("5", "Alarma!", "Sonido + vibración al\n estar por llegar"),
]

for i, (num, title, desc) in enumerate(steps):
    x = Inches(0.8 + i * 2.4)
    y = Inches(1.8)

    # Circle with number
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(0.9), Inches(0.9))
    circle.fill.solid()
    circle.fill.fore_color.rgb = MED_BLUE if i < 4 else ACCENT_ORANGE
    circle.line.fill.background()
    tf = circle.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].space_before = Pt(8)

    # Arrow between steps (except last)
    if i < 4:
        arrow_x = x + Inches(1.0)
        add_text_box(slide, arrow_x, y + Inches(0.15), Inches(0.5), Inches(0.6),
                     "→", font_size=28, bold=True, color=LIGHT_BLUE, alignment=PP_ALIGN.CENTER)

    # Title below
    add_text_box(slide, x - Inches(0.2), y + Inches(1.1), Inches(1.3), Inches(0.4),
                 title, font_size=14, bold=True, color=DARK_BLUE, alignment=PP_ALIGN.CENTER)

    # Description
    add_text_box(slide, x - Inches(0.2), y + Inches(1.5), Inches(1.3), Inches(0.8),
                 desc, font_size=11, color=DARK_GRAY, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(0.8), Inches(5.0), Inches(11), Inches(0.6),
             "El usuario viaja tranquilo. El sistema hace todo automáticamente.",
             font_size=16, bold=True, color=MED_BLUE, alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 4: MOCKUPS (placeholder)
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "📱 Prototipo de Pantallas", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

# Placeholder phone mockups
phone_colors = [LIGHT_GRAY, LIGHT_GRAY, LIGHT_GRAY]
phone_labels = ["Mapa con Paradas", "Selección de Destino", "Viaje en Curso"]
phone_descs = [
    "Vista del mapa interactivo\ncon todas las paradas\nmarcadas y accesibles.",
    "Origen y destino\nseleccionados. Botón\n\"Iniciar Viaje\" disponible.",
    "Seguimiento activo:\nparada actual, próxima\nparada, distancia restante."
]

for i in range(3):
    x = Inches(1.2 + i * 4.0)
    y = Inches(1.8)

    # Phone shape
    phone = add_rect(slide, x, y, Inches(2.5), Inches(4.5), RGBColor(200, 200, 200))
    screen = add_rect(slide, x + Inches(0.15), y + Inches(0.3), Inches(2.2), Inches(3.7), WHITE)

    # Label below
    add_text_box(slide, x, y + Inches(4.7), Inches(2.5), Inches(0.4),
                 phone_labels[i], font_size=14, bold=True, color=DARK_BLUE, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x, y + Inches(5.1), Inches(2.5), Inches(0.8),
                 phone_descs[i], font_size=11, color=DARK_GRAY, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(0.8), Inches(6.5), Inches(11), Inches(0.5),
             "* Insertar capturas reales de la aplicación aquí *", font_size=12, italic=True, color=RGBColor(150, 150, 150), alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 5: COMPARATIVA
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "⚡ ¿Por qué BusAlarm vs Google Maps?", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

# Table
rows, cols = 5, 3
tbl_left = Inches(1.5)
tbl_top = Inches(1.8)
tbl_w = Inches(10)
tbl_h = Inches(4.5)

table = slide.shapes.add_table(rows, cols, tbl_left, tbl_top, tbl_w, tbl_h).table
table.columns[0].width = Inches(5)
table.columns[1].width = Inches(2.5)
table.columns[2].width = Inches(2.5)

headers = ["Característica", "Google Maps", "BusAlarm"]
data = [
    ["Alarma automática al llegar", "❌ No", "✅ Sí"],
    ["Rompe modo silencio / No molestar", "❌ No", "✅ Sí"],
    ["Funciona con pantalla bloqueada", "❌ No", "✅ Sí"],
    ["Detección de parada anterior al destino", "❌ No", "✅ Sí"],
]

for i, h in enumerate(headers):
    cell = table.cell(0, i)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
    cell.fill.solid()
    cell.fill.fore_color.rgb = DARK_BLUE

for r, row_data in enumerate(data, 1):
    for c, val in enumerate(row_data):
        cell = table.cell(r, c)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.color.rgb = DARK_GRAY
            p.alignment = PP_ALIGN.CENTER
        if r % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(240, 248, 255)

add_text_box(slide, Inches(0.8), Inches(6.5), Inches(11), Inches(0.5),
             "BusAlarm no compite con Google Maps como navegador, lo complementa.", font_size=14, italic=True, color=MED_BLUE, alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 6: ¿POR QUÉ ÁGIL?
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "🔄 ¿Por qué Metodología Ágil (Scrum)?", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

reasons = [
    ("📌", "Requisitos evolutivos",
     "En una app de movilidad los requisitos cambian con el feedback real. Scrum permite ajustar el backlog Sprint a Sprint, algo imposible en cascada."),
    ("⚡", "Validación temprana",
     "Necesitamos probar rápido el GPS y la detección de paradas. Sprints de 2 semanas = ciclo rápido de feedback."),
    ("🛡️", "Riesgo controlado",
     "HU-10 (detectar parada actual) y HU-12 (parada anterior al destino) tienen alto riesgo técnico. Scrum los tacklea primero."),
    ("🎯", "Planificación adaptativa",
     "Si algo falla, pivotamos rápido. No esperamos al final del proyecto para descubrir problemas."),
]

for i, (icon, title, desc) in enumerate(reasons):
    y = Inches(1.6 + i * 1.3)
    add_text_box(slide, Inches(0.8), y, Inches(0.5), Inches(0.5),
                 icon, font_size=24, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1.5), y, Inches(4), Inches(0.4),
                 title, font_size=18, bold=True, color=DARK_BLUE)
    add_text_box(slide, Inches(1.5), y + Inches(0.4), Inches(10), Inches(0.6),
                 desc, font_size=14, color=DARK_GRAY)

# ============================================================
# SLIDE 7: PRODUCT BACKLOG
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "📋 Product Backlog", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

# Mini table
rows2, cols2 = 6, 4
table2 = slide.shapes.add_table(rows2, cols2, Inches(0.8), Inches(1.6), Inches(11.5), Inches(4.5)).table
table2.columns[0].width = Inches(1.5)
table2.columns[1].width = Inches(5)
table2.columns[2].width = Inches(2.5)
table2.columns[3].width = Inches(2.5)

headers2 = ["HU", "Nombre", "Prioridad", "Puntos (Fib.)"]
for i, h in enumerate(headers2):
    cell = table2.cell(0, i)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
    cell.fill.solid()
    cell.fill.fore_color.rgb = DARK_BLUE

backlog_rows = [
    ["HU-01", "Inicio de sesión", "Alta", "3"],
    ["HU-02", "Registro de usuario", "Alta", "3"],
    ["HU-03", "Mapa de paradas", "Alta", "5"],
    ["HU-04", "Paradas cercanas (GPS)", "Alta", "5"],
    ["HU-05", "Búsqueda de parada", "Media", "3"],
]
for r, row_data in enumerate(backlog_rows, 1):
    for c, val in enumerate(row_data):
        cell = table2.cell(r, c)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(12)
            p.font.color.rgb = DARK_GRAY
            p.alignment = PP_ALIGN.CENTER

add_text_box(slide, Inches(0.8), Inches(6.3), Inches(11), Inches(0.5),
             "Ver backlog completo en Notion: 15 HU principales + 5 extras  |  Total ~60 puntos de historia",
             font_size=13, italic=True, color=MED_BLUE, alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 8: GESTIÓN DEL CAMBIO
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "🔄 Gestión del Cambio en Scrum", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

# Scenario
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(11), Inches(0.5),
             "Escenario: El cliente pide un navegador peatonal paso a paso a mitad del proyecto",
             font_size=16, bold=True, color=MED_BLUE)

# Flow boxes
flow_items = [
    ("1", "El cambio\naparece"),
    ("2", "Va al\nProduct Backlog"),
    ("3", "Se estima\n(Fibonacci)"),
    ("4", "Se prioriza\nvs el resto"),
    ("5", "Se decide\nen equipo"),
]

for i, (num, label) in enumerate(flow_items):
    x = Inches(0.8 + i * 2.35)
    y = Inches(2.5)

    box = add_rect(slide, x, y, Inches(1.8), Inches(1.5), DARK_BLUE)
    add_text_box(slide, x, y + Inches(0.15), Inches(1.8), Inches(0.6),
                 num, font_size=28, bold=True, color=ACCENT_ORANGE, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x, y + Inches(0.6), Inches(1.8), Inches(0.8),
                 label, font_size=13, color=WHITE, alignment=PP_ALIGN.CENTER)

    if i < 4:
        add_text_box(slide, x + Inches(1.85), y + Inches(0.4), Inches(0.5), Inches(0.5),
                     "→", font_size=28, bold=True, color=LIGHT_BLUE, alignment=PP_ALIGN.CENTER)

# Decision options
add_text_box(slide, Inches(0.8), Inches(4.5), Inches(11), Inches(0.4),
             "Opciones para absorber el cambio:", font_size=16, bold=True, color=DARK_BLUE)

options = [
    "🔹 Opción A: Sacar funciones de baja prioridad (HU-16 a HU-20) para hacer espacio",
    "🔹 Opción B: Agregar un Sprint 4 de desarrollo",
    "🔹 Opción C: Reducir el alcance de algunas HU existentes",
]
add_bullet_list(slide, Inches(0.8), Inches(5.0), Inches(11), Inches(1.5), options, font_size=15, color=DARK_GRAY)

add_text_box(slide, Inches(0.8), Inches(6.5), Inches(11), Inches(0.5),
             "El cambio no es un problema, es una variable más del plan. El cliente decide qué prioriza.",
             font_size=14, bold=True, color=ACCENT_ORANGE, alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 9: MÉTRICAS
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_rect(slide, 0, 0, W, Inches(0.08), MED_BLUE)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.8),
             "📊 Métricas del Proyecto", font_size=32, bold=True, color=DARK_BLUE)
add_rect(slide, Inches(0.8), Inches(1.2), Inches(1.5), Inches(0.04), ACCENT_ORANGE)

# Metrics boxes
metrics = [
    ("15", "Requerimientos\nFuncionales"),
    ("5", "Requerimientos\nNo Funcionales"),
    ("15", "Historias de\nUsuario"),
    ("~60", "Puntos de\nHistoria"),
    ("80 h", "Horas\nEstimadas"),
    ("4", "Sprints\nPlanificados"),
]

for i, (num, label) in enumerate(metrics):
    x = Inches(0.8 + i * 2.0)
    y = Inches(1.8)

    box = add_rect(slide, x, y, Inches(1.7), Inches(1.7), LIGHT_GRAY)
    add_text_box(slide, x, y + Inches(0.2), Inches(1.7), Inches(0.8),
                 num, font_size=32, bold=True, color=DARK_BLUE, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x, y + Inches(0.9), Inches(1.7), Inches(0.7),
                 label, font_size=12, color=DARK_GRAY, alignment=PP_ALIGN.CENTER)

# Team
add_text_box(slide, Inches(0.8), Inches(4.0), Inches(11), Inches(0.5),
             "👥 Equipo de Trabajo", font_size=20, bold=True, color=DARK_BLUE)

team_items = [
    "Matias Dettez  —  Desarrollo y Documentación",
    "Juan Manuel Goncalves de Faría  —  Desarrollo y Backend",
]
add_bullet_list(slide, Inches(0.8), Inches(4.5), Inches(11), Inches(1), team_items, font_size=16, color=DARK_GRAY)

# Timeline
add_text_box(slide, Inches(0.8), Inches(5.5), Inches(11), Inches(0.5),
             "📅 Cronograma: Sprint 1 (Sem 1-2) → Sprint 2 (Sem 3-4) → Sprint 3 (Sem 5-6) → Sprint 4 (Estabilización)",
             font_size=14, bold=True, color=MED_BLUE, alignment=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 10: CIERRE
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, DARK_BLUE)
add_rect(slide, 0, 0, W, Inches(0.15), ACCENT_ORANGE)

add_text_box(slide, Inches(1), Inches(2), Inches(11), Inches(1),
             "🚌  BusAlarm", font_size=52, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(1), Inches(3.2), Inches(11), Inches(0.8),
             "Viajá tranquilo, nosotros te avisamos.", font_size=28, color=LIGHT_BLUE, alignment=PP_ALIGN.CENTER)

add_rect(slide, Inches(5), Inches(4.2), Inches(3.3), Inches(0.04), ACCENT_ORANGE)

add_text_box(slide, Inches(1), Inches(4.6), Inches(11), Inches(0.5),
             "Matias Dettez  |  Juan Manuel Goncalves de Faría", font_size=16, color=WHITE, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(5.1), Inches(11), Inches(0.5),
             "Prof. Jonathan Zukowski  |  Análisis y Metodologías de Sistemas  |  Julio 2026",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(1), Inches(6.2), Inches(11), Inches(0.5),
             "¿Preguntas?", font_size=24, bold=True, color=ACCENT_ORANGE, alignment=PP_ALIGN.CENTER)

# Save
output = "D:\\TP Final (Analisis y Metodologia)\\Presentacion_BusAlarm.pptx"
prs.save(output)
print(f"Presentación generada: {output}")
