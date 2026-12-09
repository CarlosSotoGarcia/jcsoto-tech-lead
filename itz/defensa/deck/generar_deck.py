# Pone tooltips (<span class="tip" data-tip="...">) en la primera aparición de cada término por diapositiva.
# Idempotente: parte de slides_orig/ (copia sin tooltips) y escribe en project/slides/.
import re, pathlib, shutil, html

base = pathlib.Path(__file__).parent
src = base / 'slides_orig'
dst = base / 'project' / 'slides'
if not src.exists():
    shutil.copytree(dst, src)

PI = {
    'PI1': 'Pregunta 1: ¿en qué medida los casos de prueba generados cubren los criterios de aceptación de la HU?',
    'PI2': 'Pregunta 2: ¿la revisión con la HU, sus casos y la arquitectura da observaciones más relevantes que solo con el diff?',
    'PI3': 'Pregunta 3: ¿el mismo flujo completa el ciclo en dominios distintos cambiando la configuración y no las skills?',
    'PI4': 'Pregunta 4: ¿qué cambia en calidad, tiempo y costo al intercambiar el proveedor de IA (Claude y Gemini)?',
    'PI5': 'Pregunta 5 (exploratoria): ¿qué defectos superan la revisión y la compilación y solo aparecen al ejecutar?',
}
APARTADOS = {
    '4.1.1': 'Enfoque de la investigación', '4.1.9': 'Validez y confiabilidad',
    '5.2.1': 'Primer proyecto (E1c): ejecución de punta a punta', '5.2.7': 'Autonomía: intervenciones manuales',
    '5.2.8': 'Costo y uso del modelo', '5.2.9': 'Segundo proyecto (E3c): ejecución de punta a punta',
    '5.2.11': 'Despliegue y validación funcional en E3c', '5.2.12': 'Lo que cambió en Loom para el segundo proyecto',
    '5.2.14': 'Revisión con contexto frente a solo el diff (experimento C)',
    '5.2.15': 'Cobertura de los criterios de aceptación por los casos de prueba',
    '5.2.16': 'Lo que las corridas no permiten concluir', '6.1.1': 'Respuesta a las preguntas de investigación',
    '6.2': 'Recomendaciones',
}
TABLAS = {
    '3.1': 'Criterios de comparación (estado del arte)', '4.4': 'Skills de Loom',
    '5.12': 'Cifras principales de E1c y E3c', '5.14': 'Calificación automática de las observaciones por condición',
    '5.15': 'Observaciones relevantes por la fuente que les asignó el revisor',
    '5.16': 'Cobertura de los criterios de aceptación por HU',
}

# (regex, tooltip). Orden: lo más largo primero. Una sola vez por diapositiva y por clave.
G = [
    ('PI', r'PI1 a PI5', 'Las cinco preguntas específicas de investigación (diapositiva 4).'),
    *[(k, rf'\b{k}\b', v) for k, v in PI.items()],
    ('E1c', r'\bE1c\b', 'Corrida completa del proyecto P1, control de inventarios (Java con Spring Boot y Angular), 21 de septiembre de 2026.'),
    ('E3c', r'\bE3c\b', 'Corrida completa del proyecto P2, agenda de un taller mecánico (Node con NestJS y React), 26 y 27 de septiembre de 2026.'),
    ('E1–E4', r'\bE1–E4\b', 'Corridas planeadas con la API de Claude y de Gemini; quedaron configuradas pero no se ejecutaron (sin saldo y con la facturación bloqueada).'),
    ('HU', r'\bHUs?\b', 'Historia de usuario: un requerimiento escrito desde el punto de vista de quien usa el sistema, con sus criterios de aceptación.'),
    ('PR', r'\bPull Requests?\b|\bPRs?\b', 'Pull Request: solicitud para integrar un cambio de código a la rama principal; ahí se revisa y se prueba antes de fusionarlo.'),
    ('diff', r'\bdiff\b', 'Solo las líneas que cambió el Pull Request, sin la historia de usuario, sus casos de prueba ni la arquitectura.'),
    ('CI', r'\bCI\b', 'Integración continua: GitHub compila y corre las pruebas de cada Pull Request; Loom no fusiona si no está en verde.'),
    ('humo', r'pruebas de humo', 'Pruebas contra la aplicación ya desplegada: Loom escribe y ejecuta un guion de navegador (Playwright) por cada caso de prueba.'),
    ('skill', r'\bskills?\b', 'Instrucciones empaquetadas que el modelo sigue para una tarea: especificar, generar casos de prueba, generar código, revisar, probar…'),
    ('compuerta', r'\bcompuertas?\b', 'Comprobación que no depende del modelo (compilar, análisis estático, pruebas, CI) y que debe pasar antes de avanzar.'),
    ('ADR', r'\bADR(?:-\d{4})?\b', 'Registro de decisión de arquitectura: un documento numerado por decisión, que no se edita después; un cambio de decisión genera otro.'),
    ('release', r'\b[Rr]elease\b', 'Versión etiquetada de la aplicación que Loom genera y despliega en Google Cloud cuando se fusionan los paquetes.'),
    ('stack', r'\b[Ss]tacks?\b', 'Conjunto de lenguajes y frameworks de la aplicación; por ejemplo, Java con Spring Boot y Angular.'),
    ('nocional', r'costo nocional', 'Lo que habría costado por API según informa el CLI; no es una factura: las corridas usaron una suscripción.'),
    ('CLI', r'\bCLI\b', 'Interfaz de línea de comandos: aquí, Claude Code ejecutado por Loom con una suscripción.'),
    ('API', r'\bAPI\b', 'Acceso programático al modelo, que se cobra por uso (tokens).'),
    ('COCOMO', r'COCOMO II\.2000|COCOMO II|COCOMO', 'Modelo de estimación de esfuerzo de software (Boehm, USC): persona-mes = 2.94 × (miles de líneas)^E × multiplicadores; 152 h por persona-mes.'),
    ('nominal', r'\(nominal\)', 'Factores del modelo en su valor medio: un equipo y un proyecto promedio.'),
    ('Wilcoxon', r'Wilcoxon', 'Prueba estadística no paramétrica para datos pareados: compara las dos condiciones sobre los mismos Pull Requests.'),
    ('Hevner', r'Hevner et al\.', 'Hevner, March, Park y Ram (2004), «Design science in information systems research», MIS Quarterly 28(1).'),
    ('Jira', r'\bJira\b', 'Herramienta de Atlassian para gestionar el backlog y las historias de usuario.'),
    ('Playwright', r'\bPlaywright\b', 'Herramienta que automatiza el navegador; con ella corren las pruebas de humo.'),
    ('CloudRun', r'Google Cloud Run', 'Servicio de Google Cloud que ejecuta contenedores; ahí se despliega la aplicación generada.'),
    ('ITZ', r'\bITZ\b', 'Instituto Tecnológico de Zacatecas.'),
    ('segundo', r'Un segundo modelo', 'claude-opus-5-5: distinto del modelo revisor, pero de la misma familia (Claude). Por eso PI2 se reporta como preliminar.'),
]

def apartado_tip(m):
    nums = re.findall(r'\d+\.\d+(?:\.\d+)?', m.group(0))
    partes = [f'{n} {APARTADOS[n]}' for n in nums if n in APARTADOS]
    return 'Tesis v05 · ' + '; '.join(partes) if partes else None

def tabla_tip(m):
    n = m.group(1)
    return f'Tesis v05 · Tabla {n}: {TABLAS[n]}' if n in TABLAS else None

# Exclusiones: la diapositiva ya define el término.
EXCLUIR = {'preguntas': {'PI1', 'PI2', 'PI3', 'PI4', 'PI5'}, 'metodologia': {'E1c', 'E3c'}}

NOTAS = True
PIE_DE_GLOSARIO = False
ICONOS = True
ICONO = '<span class="gl">ⁱ</span>'
iconos = []
SIN_ICONOS = {'glosario-1', 'glosario-2', 'portada', 'cierre', 'indice', 'referencias-1', 'referencias-2'}
def procesar(sid, texto):
    global terminos
    terminos = []
    usados = set(EXCLUIR.get(sid, set()))
    # separa etiquetas y texto; no toca <aside>, <style>, ni el contenido de un .tip
    partes = re.split(r'(<[^>]+>)', texto)
    salida, dentro_aside, en_footer = [], False, 0
    en_titulo = False
    pila_div = []
    for p in partes:
        if p.startswith('<'):
            if p.startswith('<aside'): dentro_aside = True
            if re.match(r'<h[12][ >]', p): en_titulo = True
            if re.match(r'</h[12]>', p): en_titulo = False
            if p.startswith('</aside'): dentro_aside = False
            if p.startswith('<div'):
                pila_div.append('footer' in p)
            elif p.startswith('</div') and pila_div:
                pila_div.pop()
            salida.append(p); continue
        if dentro_aside or not p.strip() or (ICONOS and en_titulo):
            salida.append(p); continue
        footer = any(pila_div)
        reemplazos = []  # (ini, fin, tip)
        claves = {}
        def libre(a, b): return all(b <= x or a >= y for x, y, _ in reemplazos)
        for clave, rx, tip in G:
            if clave in usados: continue
            for m in re.finditer(rx, p):
                if libre(m.start(), m.end()):
                    reemplazos.append((m.start(), m.end(), tip)); usados.add(clave); claves[(m.start(), m.end())] = clave; break
        for m in re.finditer(r'Apartados? [\d.]+(?:(?:, | a | y )[\d.]+)*', p):
            t = apartado_tip(m)
            if t and libre(m.start(), m.end()): reemplazos.append((m.start(), m.end(), t))
        for m in re.finditer(r'Tabla (\d+\.\d+)', p):
            t = tabla_tip(m)
            if t and libre(m.start(), m.end()): reemplazos.append((m.start(), m.end(), t))
        reemplazos.sort()
        if NOTAS:
            for a, b, tip in reemplazos:
                if tip not in [t for _, t in terminos]:
                    terminos.append((p[a:b], tip))
            if ICONOS and not footer:
                out, pos = [], 0
                for a, b, tip in reemplazos:
                    if (a, b) not in claves: continue
                    iconos.append(claves[(a, b)])
                    out += [p[pos:b], ICONO]
                    pos = b
                out.append(p[pos:])
                p = ''.join(out)
            salida.append(p); continue
        out, pos = [], 0
        for a, b, tip in reemplazos:
            cls = 'tip up' if footer else 'tip'
            out += [p[pos:a], f'<span class="{cls}" tabindex="0" data-tip="{html.escape(tip, quote=True)}">{p[a:b]}</span>']
            pos = b
        out.append(p[pos:])
        salida.append(''.join(out))
    res = ''.join(salida).replace(ICONO + '</i>', '</i>' + ICONO)
    if NOTAS and terminos:
        glos = ' Términos de esta diapositiva: ' + ' '.join(f'{t} = {html.escape(d.rstrip(".") , quote=False)}.' for t, d in terminos if not t.startswith('Apartado') and not t.startswith('Tabla'))
        res = res.replace('</aside>', glos + '</aside>', 1)
    return res

# Nota al pie: definición corta de cada término marcado con ⓘ, en el orden en que aparece.
PIE = {
    'PI': ('PI1–PI5', 'las cinco preguntas específicas'),
    'PI1': ('PI1', '¿los casos cubren los criterios de la HU?'),
    'PI2': ('PI2', '¿la revisión con contexto supera a la de solo el <i>diff</i>?'),
    'PI3': ('PI3', '¿el flujo sirve en otro dominio sin cambiar skills?'),
    'PI4': ('PI4', '¿qué cambia al cambiar de proveedor de IA?'),
    'PI5': ('PI5', '¿qué defectos solo aparecen al ejecutar?'),
    'E1c': ('E1c', 'corrida del proyecto de inventarios (Java y Angular)'),
    'E3c': ('E3c', 'corrida del proyecto de agenda de taller (Node y React)'),
    'HU': ('HU', 'historia de usuario'),
    'PR': ('PR', 'Pull Request: cambio que se revisa antes de fusionarlo'),
    'diff': ('<i>diff</i>', 'solo las líneas cambiadas, sin HU ni arquitectura'),
    'CI': ('CI', 'integración continua: GitHub compila y prueba cada PR'),
    'humo': ('Pruebas de humo', 'guion de navegador contra la aplicación desplegada'),
    'skill': ('Skill', 'instrucciones que el modelo sigue para una tarea'),
    'compuerta': ('Compuerta', 'comprobación que no depende del modelo'),
    'ADR': ('ADR', 'registro de decisión de arquitectura'),
    'release': ('Release', 'versión etiquetada que se despliega'),
    'stack': ('Stack', 'lenguajes y frameworks de la aplicación'),
    'nocional': ('Costo nocional', 'lo que costaría por API; no es una factura'),
    'CLI': ('CLI', 'línea de comandos (Claude Code con suscripción)'),
    'API': ('API', 'acceso al modelo que se cobra por uso'),
    'COCOMO': ('COCOMO II', 'modelo de estimación de esfuerzo (Boehm)'),
    'nominal': ('Nominal', 'factores de COCOMO II en su valor medio'),
    'Wilcoxon': ('Wilcoxon', 'prueba estadística para datos pareados'),
    'Jira': ('Jira', 'gestor del backlog y las HUs'),
    'Playwright': ('Playwright', 'automatiza el navegador'),
    'CloudRun': ('Cloud Run', 'servicio de Google Cloud que corre contenedores'),
    'ITZ': ('ITZ', 'Instituto Tecnológico de Zacatecas'),
    'segundo': ('Segundo modelo', 'calificador distinto del revisor, de la misma familia'),
}
MAXPIE = 290
PRIORIDAD = ['PI1', 'PI2', 'PI3', 'PI4', 'PI5', 'PI', 'E1c', 'E3c', 'diff', 'segundo', 'nocional', 'COCOMO', 'nominal',
             'Wilcoxon', 'compuerta', 'humo', 'CI', 'skill', 'ADR', 'HU', 'PR', 'release', 'stack', 'CLI', 'API',
             'Jira', 'Playwright', 'CloudRun', 'ITZ']
CRUDAS = {'glosario-1', 'glosario-2'}
largos = {}
total = 0
for f in sorted(src.glob('*.html')):
    if f.stem in CRUDAS:
        (dst / f.name).write_text(f.read_text(encoding='utf-8'), encoding='utf-8'); continue
    # Sin ⁱ ni nota al pie (observación del codirector, 2026-12-09): las definiciones quedan
    # en las notas del orador y en las diapositivas de glosario.
    ICONOS = PIE_DE_GLOSARIO and f.stem not in SIN_ICONOS
    antes = len(iconos)
    nuevo = procesar(f.stem, f.read_text(encoding='utf-8'))
    mios = iconos[antes:]
    # Si la nota pasa de dos renglones, quita los términos menos necesarios (y su ⓘ).
    def texto(ks): return len(re.sub(r'<[^>]+>', '', ' · '.join(f'{PIE[k][0]} {PIE[k][1]}' for k in ks))) + 2
    quitar = []
    while mios and texto([k for k in mios if k not in quitar]) > MAXPIE:
        quitar.append(max((k for k in mios if k not in quitar), key=PRIORIDAD.index))
    if quitar:
        trozos = nuevo.split(ICONO)
        out = trozos[0]
        for k, t in zip(mios, trozos[1:]):
            out += ('' if k in quitar else ICONO) + t
        nuevo = out
        mios = [k for k in mios if k not in quitar]
        print(f.stem, 'sin ⓘ:', quitar)
    if mios:
        partes = [f'<b>{PIE[k][0]}</b> {PIE[k][1]}' for k in mios]
        pie = '<p class="pie"><span class="gl">ⁱ</span> ' + ' · '.join(partes) + '</p>' + chr(10)
        largos[f.stem] = len(re.sub(r'<[^>]+>', '', pie))
        assert '<div class="footer">' in nuevo, f.stem
        nuevo = nuevo.replace('<div class="footer">', pie + '<div class="footer">', 1)
        cab = re.match(r'<section[^>]*>', nuevo).group(0)
        if 'class="' in cab: cab2 = cab.replace('class="', 'class="con-pie ', 1)
        else: cab2 = cab.replace('<section', '<section class="con-pie"', 1)
        nuevo = nuevo.replace(cab, cab2, 1)
    # Nota: dentro de <table> el visor descarta el color del span (ni .gl ni style en línea):
    # ahí el ⓘ toma el color del texto de la celda. Probado el 2026-12-03.
    n = len(terminos)
    total += n
    (dst / f.name).write_text(nuevo, encoding='utf-8')
print('total', total)
print('largo del pie (caracteres):', sorted(largos.items(), key=lambda x: -x[1]))
import collections
print('iconos', len(iconos), sorted(collections.Counter(iconos).items()))
