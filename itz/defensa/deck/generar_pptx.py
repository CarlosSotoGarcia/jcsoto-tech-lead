"""Genera la versión para proyectar de la defensa: PowerPoint y PDF de respaldo.

Cada diapositiva es la imagen renderizada por revisar_deck.py (render/<id>.png), en el orden de
project/deck.json, con el texto de su <aside> como notas del orador. La diapositiva demo-video lleva el
MP4 de la demo incrustado (se reproduce con un clic). El PDF lleva las mismas imágenes; el video va
aparte en la USB.

Uso (desde itz/defensa/deck/, después de generar_deck.py y revisar_deck.py):
    uv run --no-project --with python-pptx --with pillow python generar_pptx.py

Salida en salida/ (fuera de git: pesa decenas de MB por el video).
"""
import html
import json
import re
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.util import Emu

AQUI = Path(__file__).resolve().parent
PROYECTO = AQUI / "project"
RENDER = AQUI / "render"
SALIDA = AQUI / "salida"
VIDEO = AQUI.parent / "video" / "demo-loom-e1c-deck.mp4"
NOMBRE = "Defensa de tesis - Loom"

ANCHO, ALTO = Emu(12192000), Emu(6858000)  # 16:9, 13.333 × 7.5 in


def notas(id_: str) -> str:
    texto = (PROYECTO / "slides" / f"{id_}.html").read_text(encoding="utf-8")
    m = re.search(r"<aside[^>]*>(.*?)</aside>", texto, re.S)
    if not m:
        return ""
    limpio = re.sub(r"<br\s*/?>", "\n", m.group(1))
    limpio = re.sub(r"</(p|li)>", "\n", limpio)
    limpio = re.sub(r"<[^>]+>", "", limpio)
    limpio = html.unescape(limpio)
    return "\n".join(l.strip() for l in limpio.splitlines() if l.strip())


def main() -> None:
    orden = json.loads((PROYECTO / "deck.json").read_text(encoding="utf-8"))["order"]
    faltan = [i for i in orden if not (RENDER / f"{i}.png").exists()]
    if faltan:
        raise SystemExit(f"Faltan renders (corre revisar_deck.py): {faltan}")
    if not VIDEO.exists():
        raise SystemExit(f"Falta el video: {VIDEO}")
    SALIDA.mkdir(exist_ok=True)

    prs = Presentation()
    prs.slide_width, prs.slide_height = ANCHO, ALTO
    prs.core_properties.title = "Defensa de tesis"
    prs.core_properties.author = ""
    blanca = prs.slide_layouts[6]

    for i, id_ in enumerate(orden, 1):
        png = RENDER / f"{id_}.png"
        s = prs.slides.add_slide(blanca)
        if id_ == "demo-video":
            s.shapes.add_movie(str(VIDEO), 0, 0, ANCHO, ALTO,
                               poster_frame_image=str(png), mime_type="video/mp4")
        else:
            pic = s.shapes.add_picture(str(png), 0, 0, ANCHO, ALTO)
            pic.name = f"Diapositiva {i}"
        texto = notas(id_)
        if texto:
            s.notes_slide.notes_text_frame.text = texto

    pptx = SALIDA / f"{NOMBRE}.pptx"
    prs.save(pptx)

    imagenes = [Image.open(RENDER / f"{i}.png").convert("RGB") for i in orden]
    pdf = SALIDA / f"{NOMBRE}.pdf"
    imagenes[0].save(pdf, save_all=True, append_images=imagenes[1:], resolution=144)

    for f in (pptx, pdf):
        print(f"{f.name}: {f.stat().st_size / 2**20:.1f} MiB")
    print(f"{len(orden)} diapositivas")


if __name__ == "__main__":
    main()
