"""Genera el ensayo por diapositiva a partir de ensayo.md.

Por cada diapositiva: el audio del entrenador (voz es-MX-JorgeNeural), una imagen JPG de la diapositiva
(tomada de deck/render/, que genera revisar_deck.py) y su entrada en audio/ensayo.json, que lee ensayo.html.
Al final arma audio/ensayo-por-diapositiva.mp4: cada diapositiva en pantalla mientras suena su audio.
Todo lo generado queda en audio/ y no va a git.

Uso (como generar_podcast.py, edge-tts se usa como módulo):
    uv run --no-project --with edge-tts python generar_ensayo.py [--sin-video | --solo-video]
"""
import asyncio
import json
import re
import sys
from pathlib import Path

from generar_podcast import AQUI, SALIDA, ffmpeg, duracion, sintetizar

RENDER = AQUI.parent / "deck" / "render"
DESTINO = SALIDA / "ensayo"
VOZ = "es-MX-JorgeNeural"
COLA_S = 0.8  # silencio al final de cada diapositiva


def leer_ensayo():
    slides, actual = [], None
    for linea in (AQUI / "ensayo.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+) · ([\w-]+) · (.+?) · (.+)$", linea)
        if m:
            actual = {"n": int(m.group(1)), "id": m.group(2), "titulo": m.group(3), "tiempo": m.group(4),
                      "mensaje": "", "resalta": [], "ojo": [], "pasa": "", "voz": ""}
            slides.append(actual)
            continue
        m = re.match(r"^(MENSAJE|RESALTA|OJO|PASA|VOZ):\s*(.+)$", linea)
        if m and actual:
            campo, texto = m.group(1).lower(), m.group(2).strip()
            if campo in ("resalta", "ojo"):
                actual[campo].append(texto)
            else:
                actual[campo] = texto
    for s in slides:
        faltan = [c for c in ("mensaje", "voz") if not s[c]]
        if faltan or not (RENDER / f"{s['id']}.png").exists():
            raise SystemExit(f"Diapositiva {s['n']} ({s['id']}): falta {faltan or 'la imagen en deck/render'}")
    return slides


async def audios(slides):
    sem = asyncio.Semaphore(12)
    await asyncio.gather(*(sintetizar(s["voz"], VOZ, DESTINO / f"{s['n']:02d}.mp3", sem) for s in slides))


def main(con_video: bool, solo_video: bool = False):
    DESTINO.mkdir(parents=True, exist_ok=True)
    slides = leer_ensayo()
    if solo_video:  # reusa los audios ya generados
        return video(json.loads((SALIDA / "ensayo.json").read_text(encoding="utf-8")))
    asyncio.run(audios(slides))
    t = 0.0
    for s in slides:
        n = f"{s['n']:02d}"
        ffmpeg("-i", str(RENDER / f"{s['id']}.png"), "-vf", "scale=1600:-2", "-q:v", "3", str(DESTINO / f"{n}.jpg"))
        s["audio"] = f"audio/ensayo/{n}.mp3"
        s["img"] = f"audio/ensayo/{n}.jpg"
        s["dur"] = round(duracion(DESTINO / f"{n}.mp3"), 2)
        s["inicio"] = round(t, 2)  # segundo en que empieza la diapositiva dentro del MP4
        t += s["dur"] + COLA_S
    (SALIDA / "ensayo.json").write_text(json.dumps(slides, ensure_ascii=False), encoding="utf-8")
    print(f"ensayo.json: {len(slides)} diapositivas, {t / 60:.1f} min de audio")

    if con_video:
        video(slides)


def video(slides):
    partes = []
    for s in slides:
        n = f"{s['n']:02d}"
        parte = DESTINO / f"{n}.mp4"
        ffmpeg("-loop", "1", "-framerate", "5", "-i", str(DESTINO / f"{n}.jpg"), "-i", str(DESTINO / f"{n}.mp3"),
               "-af", f"apad=pad_dur={COLA_S}", "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
               "-vf", "scale=1280:720", "-r", "5", "-c:a", "aac", "-b:a", "80k", "-ar", "24000", "-ac", "1",
               "-t", f"{s['dur'] + COLA_S:.2f}", str(parte))
        partes.append(parte)
    lista = DESTINO / "lista.txt"
    lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
    mp4 = SALIDA / "ensayo-por-diapositiva.mp4"
    ffmpeg("-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", "-movflags", "+faststart", str(mp4))
    for p in partes:
        p.unlink()
    print(f"{mp4.name}: {duracion(mp4) / 60:.1f} min, {mp4.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    args = sys.argv[1:]
    main("--sin-video" not in args, "--solo-video" in args)
