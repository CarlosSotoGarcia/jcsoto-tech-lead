"""Genera el discurso modelo por diapositiva a partir de discurso.md.

A diferencia del ensayo (un entrenador que da instrucciones), aquí la voz dice exactamente lo que se presenta, en
primera persona. Cada oración se sintetiza aparte (voz es-MX-JorgeNeural) y luego se unen por diapositiva; así
discurso.html sabe en qué segundo empieza cada oración y la resalta mientras suena, junto a la imagen de la diapositiva
(tomada de deck/render/, que genera revisar_deck.py). Las acotaciones entre paréntesis se muestran pero no se dicen.
Salida en audio/discurso/, audio/discurso.json y audio/discurso-por-diapositiva.mp4; nada de eso va a git.

Uso (edge-tts como módulo, igual que generar_podcast.py):
    uv run --no-project --with edge-tts python generar_discurso.py [--sin-video | --solo-video]
"""
import asyncio
import json
import re
import shutil
import sys

from generar_podcast import AQUI, SALIDA, duracion, ffmpeg, sintetizar

RENDER = AQUI.parent / "deck" / "render"
DESTINO = SALIDA / "discurso"
TMP = DESTINO / "oraciones"
VOZ = "es-MX-JorgeNeural"
PAUSA_ORACION = 0.30
PAUSA_PARRAFO = 0.70
COLA_S = 0.8  # silencio al final de cada diapositiva en el MP4

# Solo para la voz, antes de PRONUNCIACION: el texto en pantalla conserva la escritura normal.
DICHO = [
    (r"\bE1 a E4\b", "E uno a E cuatro"),
    (r"\bE1c\b", "E uno ce"),
    (r"\bE3c\b", "E tres ce"),
    (r"\bPI(\d)\b", r"pe i \1"),
    (r"\bP(\d)\b", r"pe \1"),
    (r"\bCI\b", "ce i"),
    (r"\bITZ\b", "i te zeta"),
    (r"\bIA\b", "i a"),
    (r"\bURL\b", "u erre ele"),
    (r"\bsmoke tests\b", "smóuk tests"),
    (r"COCOMO II", "Cocomo dos"),
    (r"(\d),(\d{3})", r"\1\2"),
    (r"\bBacchelli\b", "Bakéli"),
    (r"\bWohlin\b", "Vólin"),
    (r"Höst", "Jost"),
    (r"\bWilcoxon\b", "Uílcoxon"),
    (r"ChatDev", "Chat Dev"),
    (r"\bCypress\b", "Sáipres"),
    (r"\bICSE\b", "íksi"),
    (r"Péraire", "Perér"),
    (r"\bRalph\b", "Ralf"),
    (r"Microsoft", "Máicrosoft"),
    (r"\bCohn\b", "Coun"),
    (r"\bNorth\b", "Nort"),
    (r"\bNygard\b", "Náigard"),
    (r"\bZheng\b", "Chéng"),
    (r"\bBoehm\b", "Béem"),
    (r"\bGherkin\b", "Guérkin"),
    (r"SWE-bench Lite", "suí bench Lait"),
    (r"\bbenchmark\b", "bénchmark"),
    (r"\bframework\b", "fréimuork"),
    (r"\bpackages\b", "pákeyes"),
    (r"\bservices\b", "sérvises"),
    (r"\bapps\b", "aps"),
]
FIN_ORACION = re.compile(r"(?<=[.?!»])\s+(?=[¿«A-ZÁÉÍÓÚÑ0-9])")


def dicho(texto: str) -> str:
    for patron, reemplazo in DICHO:
        texto = re.sub(patron, reemplazo, texto)
    return texto


def leer_discurso():
    slides, actual, parrafo = [], None, []

    def cerrar():
        if actual is not None and parrafo:
            texto = " ".join(parrafo).strip()
            if texto.startswith("(") and texto.endswith(")"):
                actual["parrafos"].append({"nota": texto[1:-1]})
            else:
                actual["parrafos"].append({"oraciones": [{"t": o} for o in FIN_ORACION.split(texto)]})
        parrafo.clear()

    for linea in (AQUI / "discurso.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+) · ([\w-]+) · (.+?) · (.+)$", linea)
        if m:
            cerrar()
            actual = {"n": int(m.group(1)), "id": m.group(2), "titulo": m.group(3), "tiempo": m.group(4),
                      "parrafos": []}
            slides.append(actual)
        elif not linea.strip():
            cerrar()
        elif actual is not None:
            parrafo.append(linea.strip())
    cerrar()
    for s in slides:
        if not any("oraciones" in p for p in s["parrafos"]) or not (RENDER / f"{s['id']}.png").exists():
            raise SystemExit(f"Diapositiva {s['n']} ({s['id']}): sin texto o sin imagen en deck/render")
    return slides


def oraciones(slides):
    for s in slides:
        k = 0
        for p in s["parrafos"]:
            for o in p.get("oraciones", []):
                k += 1
                yield s, o, TMP / f"{s['n']:02d}-{k:03d}.mp3"


async def audios(slides):
    sem = asyncio.Semaphore(12)
    await asyncio.gather(*(sintetizar(dicho(o["t"]), VOZ, ruta, sem) for _, o, ruta in oraciones(slides)))


def silencio(seg: float):
    ruta = TMP / f"silencio-{int(seg * 1000)}.mp3"
    if not ruta.exists():
        ffmpeg("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{seg}", "-c:a", "libmp3lame", "-b:a", "48k",
               str(ruta))
    return ruta


def unir(slides):
    """Une las oraciones de cada diapositiva con sus pausas y anota en qué segundo empieza y termina cada una."""
    rutas = {id(o): ruta for _, o, ruta in oraciones(slides)}
    t_total = 0.0
    for s in slides:
        n = f"{s['n']:02d}"
        piezas, t = [], 0.0
        habladas = [p for p in s["parrafos"] if "oraciones" in p]
        for i, p in enumerate(habladas):
            for j, o in enumerate(p["oraciones"]):
                ruta = rutas[id(o)]
                d = duracion(ruta)
                o["ini"], o["fin"] = round(t, 2), round(t + d, 2)
                piezas.append(ruta)
                t += d
                ultima = i == len(habladas) - 1 and j == len(p["oraciones"]) - 1
                if not ultima:
                    pausa = PAUSA_ORACION if j < len(p["oraciones"]) - 1 else PAUSA_PARRAFO
                    piezas.append(silencio(pausa))
                    t += pausa
        lista = TMP / f"{n}.txt"
        lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in piezas), encoding="utf-8")
        ffmpeg("-f", "concat", "-safe", "0", "-i", str(lista), "-c:a", "libmp3lame", "-b:a", "48k", "-ar", "24000",
               "-ac", "1", str(DESTINO / f"{n}.mp3"))
        ffmpeg("-i", str(RENDER / f"{s['id']}.png"), "-vf", "scale=1600:-2", "-q:v", "3", str(DESTINO / f"{n}.jpg"))
        s["audio"] = f"audio/discurso/{n}.mp3"
        s["img"] = f"audio/discurso/{n}.jpg"
        s["dur"] = round(duracion(DESTINO / f"{n}.mp3"), 2)
        s["inicio"] = round(t_total, 2)
        t_total += s["dur"] + COLA_S
    return t_total


def main(con_video: bool, solo_video: bool = False):
    if solo_video:  # reusa los audios ya generados
        return video(json.loads((SALIDA / "discurso.json").read_text(encoding="utf-8")))
    slides = leer_discurso()
    if DESTINO.exists():
        shutil.rmtree(DESTINO)
    TMP.mkdir(parents=True)
    asyncio.run(audios(slides))
    t = unir(slides)
    (SALIDA / "discurso.json").write_text(json.dumps(slides, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(TMP)
    print(f"discurso.json: {len(slides)} diapositivas, {t / 60:.1f} min de audio")
    if con_video:
        video(slides)


def video(slides):
    partes = []
    for s in slides:
        n = f"{s['n']:02d}"
        parte = DESTINO / f"{n}.mp4"
        ffmpeg("-loop", "1", "-framerate", "5", "-i", str(DESTINO / f"{n}.jpg"), "-i", str(DESTINO / f"{n}.mp3"),
               "-af", f"apad=pad_dur={COLA_S}", "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
               "-vf", "scale=1280:720", "-r", "5", "-c:a", "aac", "-b:a", "64k", "-ar", "24000", "-ac", "1",
               "-t", f"{s['dur'] + COLA_S:.2f}", str(parte))
        partes.append(parte)
    lista = DESTINO / "lista.txt"
    lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
    mp4 = SALIDA / "discurso-por-diapositiva.mp4"
    ffmpeg("-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", "-movflags", "+faststart", str(mp4))
    for p in partes:
        p.unlink()
    lista.unlink()
    print(f"{mp4.name}: {duracion(mp4) / 60:.1f} min, {mp4.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    args = sys.argv[1:]
    main("--sin-video" not in args, "--solo-video" in args)
