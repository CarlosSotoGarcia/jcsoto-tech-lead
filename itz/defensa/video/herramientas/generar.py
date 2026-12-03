# Genera index.html y compositions/escena-N.html del video de la demo de Loom.
# Los tiempos salen de las frases de la narración (narracion/escena-N.srt); las coordenadas de los
# recuadros están en píxeles de cada recorte (assets/capturas/*.png, ver recortar.sh).
import json, pathlib, subprocess

BASE = pathlib.Path(__file__).resolve().parent.parent
VOZ = BASE / 'assets' / 'voz'
FW, FH, TOP = 1700, 665, 215
ZMAX = 1.9   # caja de la captura (dentro del 90 % de acción)
LEAD, TAIL = 0.6, 0.7
XF = 0.4                       # fundido entre tomas

def dur_audio(n):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                          str(VOZ / f'escena-{n}.mp3')], capture_output=True, text=True).stdout
    return float(out)

def tam(png):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                          '-of', 'csv=p=0', str(BASE / 'assets' / 'capturas' / f'{png}.png')], capture_output=True, text=True).stdout
    w, h = out.strip().split(',')
    return int(w), int(h)

# Cada toma: (captura, inicio relativo a la voz, rótulo, momento del rótulo, [(x, y, w, h, momento)])
# Los momentos son segundos desde que empieza la voz de la escena.
ESCENAS = [
    dict(kicker='1 · Punto de partida', lead=1.2, tomas=[
        ('s1a', 0.0, 'Proyecto nuevo: tres historias de usuario en Jira', 0.4, [(255, 140, 775, 530, 1.6, 'z')]),
        ('s1b', 7.63, 'Se seleccionan las tres y arranca la fase 1', 7.9, [(308, 555, 680, 128, 8.0)]),
    ]),
    dict(kicker='2 · Especificación y casos de prueba', tomas=[
        ('s2a', 0.0, 'Loom lee cada historia y escribe su especificación', 0.6, [(1062, 80, 330, 340, 1.2)]),
        ('s2b', 5.12, 'Criterios explícitos e inferidos; lo dudoso queda como supuesto', 5.6,
         [(270, 520, 780, 155, 5.8), (270, 700, 780, 150, 11.0)]),
        ('s2c', 16.2, '44 casos de prueba en las tres historias', 20.47, [(432, 286, 168, 46, 16.8)]),
    ]),
    dict(kicker='3 · Arquitectura y paquetes', tomas=[
        ('s3a', 0.0, 'Loom propone la arquitectura: stack, entidades, backend y frontend', 0.6, [(250, 360, 650, 260, 0.8, 'z')]),
        ('s3b', 7.12, 'Una persona la revisa y la aprueba', 7.4, [(745, 182, 225, 40, 7.6)]),
        ('s3c', 10.08, 'Cada historia se divide en paquetes; fueron doce', 10.6, [(615, 286, 190, 46, 11.5)]),
    ]),
    dict(kicker='4 · Generar y revisar', tomas=[
        ('s4a', 0.0, 'Genera, compila y prueba en local antes del Pull Request', 2.6, [(1060, 75, 345, 52, 2.9)]),
        ('s4b', 10.34, 'La revisión compara contra la historia, sus criterios y sus casos', 10.7, [(578, 430, 165, 40, 11.0)]),
        ('s4c', 14.5, 'Observaciones por categoría, incluidos los criterios de aceptación', 14.9, [(20, 160, 420, 260, 15.0, 'z'), (20, 605, 420, 135, 17.9)]),
    ]),
    dict(kicker='5 · Cuando algo falla', tomas=[
        ('s5a', 0.0, 'Compilación fallida, dos observaciones bloqueantes y CI en rojo', 2.9,
         [(576, 428, 168, 44, 3.6), (830, 192, 340, 60, 5.0)]),
        ('s5b', 12.07, 'Loom no deja fusionar: ronda de corrección', 12.3, [(830, 78, 340, 56, 12.6)]),
        ('s5c', 15.3, 'Las compuertas pasan a verde', 15.5, [(633, 428, 112, 42, 15.7)]),
        ('s5d', 18.6, 'Y entonces sí se fusiona', 18.8, [(638, 428, 105, 42, 19.0)]),
    ]),
    dict(kicker='6 · Desplegar y probar', tomas=[
        ('s6a', 0.0, 'Release y despliegue en Google Cloud', 0.6, [(282, 402, 252, 116, 2.2)]),
        ('s6b', 6.47, 'Pruebas de humo: un guion de navegador por caso de prueba', 6.8, [(290, 545, 710, 105, 7.0), (1060, 85, 330, 46, 9.5)]),
        ('s6c', 13.54, '36 de 44 aprobadas en E1c; aquí, la HU-001', 13.8,
         [(40, 22, 680, 34, 13.9), (40, 255, 1050, 145, 16.9)]),
    ]),
]
CIERRE = dict(kicker='7 · Cierre', linea='De tres historias de usuario a una aplicación desplegada y probada, con una persona que decide en los puntos que importan.', marca=7.78)

CSS = """
#root { position: absolute; inset: 0; background: #f4f0e8; font-family: Inter, sans-serif; color: #14171f; overflow: hidden; }
.kicker { position: absolute; left: 192px; top: 100px; margin: 0; font-size: 30px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #d9661f; }
.toma { position: absolute; inset: 0; }
.marco { position: absolute; overflow: hidden; border-radius: 14px; box-shadow: 0 18px 50px rgba(20,23,31,.28), 0 0 0 1px rgba(20,23,31,.12); background: #0a1220; }
.lienzo { position: absolute; inset: 0; transform-origin: 0 0; }
.deriva { position: absolute; inset: 0; transform-origin: 50% 50%; }
.lienzo img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; display: block; }
.hl { position: absolute; border: 4px solid #ff8a3d; border-radius: 10px; box-shadow: 0 0 0 4px rgba(20,23,31,.55); }
.rotulo { position: absolute; left: 192px; top: 146px; margin: 0; }
.rotulo span { display: inline-block; font-size: 36px; font-weight: 700; line-height: 1.15; max-width: 1530px; }
"""

def escena_html(i, esc):
    n = i + 1
    cid = f'e{n}'
    audio = dur_audio(n)
    lead = esc.get('lead', LEAD)
    total = round(lead + audio + TAIL, 2)
    partes, js = [], []
    tomas = esc['tomas']
    for k, (png, t0, rot, trot, hls) in enumerate(tomas):
        ini = 0.0 if k == 0 else round(lead + t0, 2)
        fin = total if k == len(tomas) - 1 else round(lead + tomas[k + 1][1] + XF, 2)
        w, h = tam(png)
        s = min(FW / w, FH / h)
        dw, dh = round(w * s), round(h * s)
        left, top = (1920 - dw) // 2, TOP + (FH - dh) // 2
        tid = f'{cid}-{png}'
        hl_html = ''
        estado = (0, 0, 1.0)
        for j, (x, y, hw, hh, th, *modo) in enumerate(sorted(hls, key=lambda t: t[4])):
            # acercamiento: el centro de la zona va al centro del marco, sin dejar huecos
            Z = max(1.0, min(ZMAX, 0.82 * dw / (hw * s), 0.82 * dh / (hh * s)))
            cx, cy = (x + hw / 2) * s, (y + hh / 2) * s
            tx = min(0, max(dw - dw * Z, dw / 2 - cx * Z)); ty = min(0, max(dh - dh * Z, dh / 2 - cy * Z))
            nuevo = (round(tx), round(ty), round(Z, 3))
            js.append(f'tl.fromTo("#{tid}-c", {{x: {estado[0]}, y: {estado[1]}, scale: {estado[2]}}}, '
                      f'{{x: {nuevo[0]}, y: {nuevo[1]}, scale: {nuevo[2]}, duration: 0.9, ease: "power2.inOut"{"" if j == 0 else ", immediateRender: false"}}}, {round(lead + th - 0.15, 2)});')
            estado = nuevo
            if modo:
                continue
            hid = f'{tid}-h{j}'
            hl_html += (f'<div id="{hid}" class="hl" style="left:{(x-8)/w*100:.2f}%;top:{(y-8)/h*100:.2f}%;'
                        f'width:{(hw+16)/w*100:.2f}%;height:{(hh+16)/h*100:.2f}%"></div>')
            js.append(f'tl.fromTo("#{hid}", {{opacity: 0, scale: 1.12}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "power3.out"}}, {round(lead + th, 2)});')
        partes.append(
            f'<div id="{tid}" class="clip toma" data-start="{ini}" data-duration="{round(fin - ini, 2)}" data-track-index="{1 + k % 2}" style="z-index:{k+1}">'
            f'<div id="{tid}-m" class="marco" style="left:{left}px;top:{top}px;width:{dw}px;height:{dh}px">'
            f'<div id="{tid}-c" class="lienzo"><div id="{tid}-d" class="deriva"><img src="assets/capturas/{png}.png" alt="">{hl_html}</div></div></div></div>')
        js.append(f'tl.fromTo("#{tid}-d", {{scale: 1}}, {{scale: 1.03, duration: {round(fin - ini, 2)}, ease: "none"}}, {ini});')
        js.append(f'tl.fromTo("#{tid}-m", {{opacity: 0}}, {{opacity: 1, duration: {XF if k else 0.35}, ease: "power1.inOut"}}, {ini});')
        rini = round(lead + trot, 2)
        rfin = fin if k == len(tomas) - 1 else round(lead + tomas[k + 1][1], 2)
        rid = f'{tid}-r'
        partes.append(f'<div id="{rid}" class="clip rotulo" data-start="{rini}" data-duration="{round(rfin - rini, 2)}" data-track-index="3" style="z-index:20"><span id="{rid}-t">{rot}</span></div>')
        js.append(f'tl.fromTo("#{rid}-t", {{opacity: 0, x: -14}}, {{opacity: 1, x: 0, duration: 0.3, ease: "power2.out"}}, {rini});')
    html = f"""<template>
<style>{CSS}</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
<p id="{cid}-k" class="kicker">{esc['kicker']}</p>
{chr(10).join(partes)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["{cid}"] = tl;
</script>
</template>
"""
    return html, total, lead

def cierre_html(n):
    cid = f'e{n}'
    audio = dur_audio(n)
    total = round(LEAD + audio + 1.6, 2)
    html = f"""<template>
<style>
#root {{ position: absolute; inset: 0; background: #14171f; color: #f4f0e8; font-family: Inter, sans-serif; overflow: hidden; }}
.kicker {{ position: absolute; left: 192px; top: 104px; margin: 0; font-size: 30px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #d9661f; }}
#{cid}-linea {{ position: absolute; left: 192px; top: 330px; width: 1500px; margin: 0; font-size: 68px; font-weight: 700; line-height: 1.18; }}
#{cid}-marca {{ position: absolute; left: 192px; top: 760px; margin: 0; font-size: 120px; font-weight: 900; letter-spacing: -.02em; color: #d9661f; }}
</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
<p id="{cid}-k" class="kicker">{CIERRE['kicker']}</p>
<p id="{cid}-linea" data-hold="true">{CIERRE['linea']}</p>
<p id="{cid}-marca">Loom</p>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#{cid}-linea", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.6, ease: "power2.out"}}, {LEAD});
tl.fromTo("#{cid}-marca", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power2.out"}}, {round(LEAD + CIERRE['marca'], 2)});
window.__timelines["{cid}"] = tl;
</script>
</template>
"""
    return html, total, LEAD

(BASE / 'compositions').mkdir(exist_ok=True)
hosts, audios, t = [], [], 0.0
for i, esc in enumerate(ESCENAS + [None]):
    n = i + 1
    html, total, lead = cierre_html(n) if esc is None else escena_html(i, esc)
    (BASE / 'compositions' / f'escena-{n}.html').write_text(html, encoding='utf-8')
    hosts.append(f'<div id="e{n}" data-composition-id="e{n}" data-composition-src="compositions/escena-{n}.html" '
                 f'data-start="{round(t, 2)}" data-duration="{total}" data-track-index="1" data-track-kind="graphics" '
                 f'data-width="1920" data-height="1080"></div>')
    audios.append(f'<audio id="voz-{n}" class="clip" src="assets/voz/escena-{n}.mp3" data-start="{round(t + lead, 2)}" '
                  f'data-duration="{round(dur_audio(n), 2)}" data-track-index="3" data-volume="1"></audio>')
    t += total
dur = round(t, 2)

# --- Subtítulos: frases de la narración partidas en grupos de hasta ~64 caracteres ---
import re
def srt(n):
    bloques = (BASE.parent / 'narracion' / f'escena-{n}.srt').read_text(encoding='utf-8').strip().split(chr(10) + chr(10))
    out = []
    for b in bloques:
        l = b.strip().splitlines()
        a, z = [x.strip() for x in l[1].split('-->')]
        seg = lambda x: int(x[:2]) * 3600 + int(x[3:5]) * 60 + float(x[6:].replace(',', '.'))
        out.append((seg(a), seg(z), ' '.join(l[2:])))
    return out

DEBILES = set('de la el los las y en con que un una a para del se lo su sus no o al por'.split())
def partir(frase, maxc=62):
    # corta cerca de la mitad, de preferencia tras una coma o dos puntos, nunca tras una palabra débil
    if len(frase) <= maxc:
        return [frase]
    pal = frase.split()
    mejor = None
    for k in range(1, len(pal)):
        izq, der = ' '.join(pal[:k]), ' '.join(pal[k:])
        costo = abs(len(izq) - len(frase) / 2)
        costo += 0 if re.search(r'[,:;]$', pal[k - 1]) else 14
        costo += 40 if pal[k - 1].lower() in DEBILES else 0
        if mejor is None or costo < mejor[0]:
            mejor = (costo, izq, der)
    return partir(mejor[1], maxc) + partir(mejor[2], maxc)

guion = json.loads((BASE.parent / 'narracion' / 'guion.json').read_text(encoding='utf-8'))['escenas']
subs, inicio = [], 0.0
inicios = []
for i in range(len(hosts)):
    inicios.append(inicio)
    inicio += float(re.search(r'data-duration="([0-9.]+)"', hosts[i]).group(1))
for i, e in enumerate(guion[:len(ESCENAS)]):  # el cierre ya muestra su frase en pantalla
    n = i + 1
    lead = ESCENAS[i].get('lead', LEAD) if i < len(ESCENAS) else LEAD
    frases_srt = srt(n)
    frases = re.split(r'(?<=[.!?])\s+', e['texto'].strip())
    if len(frases) != len(frases_srt):
        frases = [f[2] for f in frases_srt]
    for (a, z, _), frase in zip(frases_srt, frases):
        gs = partir(frase)
        total_c = sum(len(g) for g in gs)
        t0 = a
        for g in gs:
            t1 = t0 + (z - a) * len(g) / total_c
            subs.append((round(inicios[i] + lead + t0, 2), round(inicios[i] + lead + t1, 2), g))
            t0 = t1
grupos_html, sjs = [], []
for k, (a, z, g) in enumerate(subs):
    gid = f'sub-{k}'
    grupos_html.append(f'<div id="{gid}" class="grupo"><span>{g}</span></div>')
    sjs.append(f'tl.fromTo("#{gid}", {{opacity: 0}}, {{opacity: 1, duration: 0.12, ease: "power1.out"}}, {a});')
    sjs.append(f'tl.to("#{gid}", {{opacity: 0, duration: 0.12, ease: "power2.in"}}, {round(z - 0.12, 2)});')
    sjs.append(f'tl.set("#{gid}", {{visibility: "hidden"}}, {z});')
(BASE / 'compositions' / 'subtitulos.html').write_text(f"""<template>
<style>
#root {{ position: absolute; inset: 0; pointer-events: none; }}
.grupo {{ position: absolute; left: 0; right: 0; top: 905px; text-align: center; opacity: 0; overflow: visible; }}
.grupo span {{ display: inline-block; font-family: Inter, sans-serif; font-size: 40px; font-weight: 700; line-height: 1.2; color: #f4f0e8;
  background: rgba(20,23,31,.88); padding: 8px 22px 10px; border-radius: 8px; max-width: 1536px; }}
</style>
<div id="root" data-composition-id="subtitulos" data-width="1920" data-height="1080">
{chr(10).join(grupos_html)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(sjs)}
window.__timelines["subtitulos"] = tl;
</script>
</template>
""", encoding='utf-8')
hosts.append(f'<div id="subtitulos" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" '
             f'data-start="0" data-duration="{dur}" data-track-index="2" data-track-kind="captions" style="z-index:50" '
             f'data-width="1920" data-height="1080"></div>')
print('subtítulos', len(subs), 'grupos; el más largo', max(len(x[2]) for x in subs))
index = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #f4f0e8; }}
#root {{ width: 100%; height: 100%; position: relative; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
{chr(10).join(audios)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
(BASE / 'index.html').write_text(index, encoding='utf-8')
print('duración', dur)
