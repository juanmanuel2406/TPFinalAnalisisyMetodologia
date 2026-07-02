import sys, os
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation

BASE = os.path.join('C:\\', 'Users', 'USUARIO', 'Documents', 'Doc Google Drive Juanmanuel',
    'Analisis de Sistemas 2edo Cuatrimentre 1 a'+'ño',
    '2026 Ananlisis y Metodolog'+'ía',
    'TP Final Extracted', 'TP Final (Analisis y Metodologia)')
PPT_PATH = os.path.join(BASE, 'Presentacion_BusAlarm.pptx')

prs = Presentation(PPT_PATH)

for slide_idx in [1, 2]:
    slide = prs.slides[slide_idx]
    print(f"=== SLIDE {slide_idx+1} ===")
    for j, shape in enumerate(slide.shapes):
        info = f"Shape {j}: type={shape.shape_type}"
        if shape.has_text_frame:
            t = shape.text_frame.text.strip()[:60]
            info += f' text="{t}"'
        elif hasattr(shape, 'image'):
            try:
                img_bytes = shape.image.blob
                info += f' [IMAGE] {len(img_bytes)}b'
            except:
                info += ' [IMAGE]'
        else:
            info += f' left={shape.left} top={shape.top} w={shape.width} h={shape.height}'
        print(f'  {info}')
