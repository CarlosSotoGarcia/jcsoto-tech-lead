"""Genera el podcast de estudio de la tesis a partir de los guiones episodio-N.md.

Cada línea «DALIA: …» o «JORGE: …» se sintetiza con edge-tts (voces es-MX de Microsoft) y las líneas
se unen con ffmpeg, con una pausa corta entre turnos. Los .mp3 quedan en audio/ y no van a git.

Uso (el ejecutable edge-tts está bloqueado por el control de aplicaciones; se usa como módulo):
    uv run --no-project --with edge-tts python generar_podcast.py [N ...]
"""
import asyncio
import re
import subprocess
import sys
from pathlib import Path

import edge_tts

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "audio"
TEMP = AQUI / "audio" / "tmp"
VOCES = {"DALIA": "es-MX-DaliaNeural", "JORGE": "es-MX-JorgeNeural"}
VELOCIDAD = "-5%"
PAUSA_S = 0.45

# Solo para la voz: cómo pronunciar términos en inglés o siglas. El guion conserva la escritura normal.
PRONUNCIACION = [
    (r"claude-sonnet-5", "clod sónet cinco"),
    (r"claude-opus-5-5", "clod ópus cinco punto cinco"),
    (r"Claude Code", "Clod Coud"),
    (r"\bClaude\b", "Clod"),
    (r"Pull Requests", "pul ricuests"),
    (r"Pull Request", "pul ricuest"),
    (r"\bskills\b", "esquils"),
    (r"\bskill\b", "esquil"),
    (r"\bdiff\b", "dif"),
    (r"\bbacklog\b", "báclog"),
    (r"Playwright", "Pléirait"),
    (r"GitHub", "Guit Jab"),
    (r"Google Cloud Run", "Gugl Claud Ran"),
    (r"Google Cloud", "Gugl Claud"),
    (r"Cloud SQL", "Claud ese cu ele"),
    (r"\bCLI\b", "ce ele i"),
    (r"\bAPIs\b", "a pe is"),
    (r"\bAPI\b", "a pe i"),
    (r"FastAPI", "Fast a pe i"),
    (r"MongoDB", "Mongo de be"),
    (r"PrimeNG", "Praim en yi"),
    (r"NestJS", "Nest yei es"),
    (r"\bVite\b", "Vit"),
    (r"Spring Boot", "Spring But"),
    (r"\bJira\b", "Yira"),
    (r"\bGemini\b", "Yémini"),
    (r"\bworktree\b", "uórctri"),
    (r"\bREADME\b", "rídmi"),
    (r"\brelease\b", "rilís"),
    (r"\bstacks\b", "estacs"),
    (r"\bstack\b", "estac"),
    (r"\bsprint\b", "esprint"),
    (r"\bissues\b", "íshus"),
    (r"\bissue\b", "íshu"),
    (r"DATABASE_URL", "database u erre ele"),
    (r"\bJDBC\b", "jota de be ce"),
    (r"Spec-Driven Development", "Spec dríven divélopment"),
    (r"SWE-bench", "suí bench"),
    (r"SWE-agent", "suí éiyent"),
    (r"AutoCodeRover", "Auto Coud Róver"),
    (r"OpenHands", "Open Jands"),
    (r"Agentless", "Éiyentles"),
    (r"MetaGPT", "Meta ye pe te"),
    (r"HumanEval", "Jiúman Ival"),
    (r"EvalPlus", "Íval plas"),
    (r"Copilot", "Cópailot"),
    (r"\btransformer\b", "transfórmer"),
    (r"\bISTQB\b", "i ese te cu be"),
    (r"\bADR\b", "a de erre"),
    (r"\bSGCR\b", "ese ge ce erre"),
    (r"\bIEEE\b", "i triple e"),
    (r"\bACM\b", "a ce eme"),
    (r"\barXiv\b", "árcaiv"),
    (r"Cloud Run", "Claud Ran"),
    (r"Markdown", "Márcdaun"),
    (r"\bbackend\b", "bákend"),
    (r"\bfrontend\b", "fróntend"),
    (r"\bReact\b", "Riáct"),
    (r"\bNode\b", "Noud"),
    (r"\bJava\b", "Yava"),
    (r"\bOpus\b", "Óupus"),
    (r"\bHevner\b", "Jévner"),
]


def para_voz(texto: str) -> str:
    for patron, reemplazo in PRONUNCIACION:
        texto = re.sub(patron, reemplazo, texto)
    return texto


def leer_guion(ruta: Path):
    titulo, turnos = None, []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if linea.startswith("# "):
            titulo = linea[2:].strip()
            continue
        m = re.match(r"^(DALIA|JORGE):\s*(.+)$", linea)
        if m:
            turnos.append((m.group(1), m.group(2)))
    return titulo, turnos


async def sintetizar(texto: str, voz: str, destino: Path, sem: asyncio.Semaphore):
    async with sem:
        for intento in range(4):
            try:
                await edge_tts.Communicate(para_voz(texto), voz, rate=VELOCIDAD).save(str(destino))
                if destino.stat().st_size > 0:
                    return
            except Exception as e:  # red intermitente: reintentar
                if intento == 3:
                    raise RuntimeError(f"No se pudo sintetizar: {texto[:60]}…") from e
            await asyncio.sleep(2 * (intento + 1))


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def duracion(ruta: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


async def episodio(n: int, sem: asyncio.Semaphore):
    titulo, turnos = leer_guion(AQUI / f"episodio-{n}.md")
    carpeta = TEMP / f"ep{n}"
    carpeta.mkdir(parents=True, exist_ok=True)
    # Dalia anuncia el título del episodio.
    entrada = titulo.replace(" · ", ". ") + "."
    piezas = [("DALIA", entrada)] + turnos
    tareas, archivos = [], []
    for i, (quien, texto) in enumerate(piezas):
        destino = carpeta / f"{i:03d}.mp3"
        archivos.append(destino)
        tareas.append(sintetizar(texto, VOCES[quien], destino, sem))
    await asyncio.gather(*tareas)

    # El demuxer concat exige el mismo códec en todo: se pasa cada turno a WAV antes de unir.
    silencio = TEMP / "silencio.wav"
    if not silencio.exists():
        ffmpeg("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(PAUSA_S), "-c:a", "pcm_s16le", str(silencio))
    wavs = []
    for a in archivos:
        w = a.with_suffix(".wav")
        ffmpeg("-i", str(a), "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(w))
        wavs.append(w)
    lista = carpeta / "lista.txt"
    with lista.open("w", encoding="utf-8") as f:
        for w in wavs:
            f.write(f"file '{w.as_posix()}'\nfile '{silencio.as_posix()}'\n")
    salida = SALIDA / f"episodio-{n}.mp3"
    ffmpeg("-f", "concat", "-safe", "0", "-i", str(lista), "-ar", "24000", "-ac", "1",
           "-c:a", "libmp3lame", "-b:a", "64k", str(salida))
    print(f"episodio-{n}.mp3  {duracion(salida) / 60:.1f} min  ({len(piezas)} turnos)  {titulo}")


def indice(numeros):
    """Escribe audio/episodios.json: por episodio, su título, duración y el segundo en que empieza cada turno.

    La página del podcast lo usa para resaltar la transcripción mientras suena el audio.
    """
    import json
    pausa = duracion(TEMP / "silencio.wav")
    episodios = []
    for n in numeros:
        titulo, turnos = leer_guion(AQUI / f"episodio-{n}.md")
        piezas = [("DALIA", titulo.replace(" · ", ". ") + ".")] + turnos
        t, filas = 0.0, []
        for i, (quien, texto) in enumerate(piezas):
            filas.append({"v": quien.capitalize(), "t": round(t, 2), "x": texto})
            t += duracion(TEMP / f"ep{n}" / f"{i:03d}.wav") + pausa
        num, nombre = titulo.split(" · ", 1)
        episodios.append({"n": n, "titulo": nombre, "dur": round(duracion(SALIDA / f"episodio-{n}.mp3"), 1),
                          "audio": f"audio/episodio-{n}.mp3", "turnos": filas[1:], "inicio": filas[1]["t"]})
    (SALIDA / "episodios.json").write_text(json.dumps(episodios, ensure_ascii=False), encoding="utf-8")
    print(f"episodios.json: {len(episodios)} episodios")


async def main(numeros):
    SALIDA.mkdir(exist_ok=True)
    sem = asyncio.Semaphore(12)
    for n in numeros:
        await episodio(n, sem)


if __name__ == "__main__":
    args = sys.argv[1:]
    solo_indice = "--indice" in args
    nums = [int(x) for x in args if x.isdigit()] or sorted(
        int(p.stem.split("-")[1]) for p in AQUI.glob("episodio-*.md"))
    if not solo_indice:
        asyncio.run(main(nums))
    indice(sorted(int(p.stem.split("-")[1]) for p in SALIDA.glob("episodio-*.mp3")))
