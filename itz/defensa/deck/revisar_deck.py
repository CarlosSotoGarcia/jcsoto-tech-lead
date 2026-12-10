# Render como el visor de Slides (reference/viewer.md) + detección de textos encimados o desbordados.
import base64, json, re, sys, pathlib
from playwright.sync_api import sync_playwright
base = pathlib.Path(__file__).parent / 'project'
deck = json.loads((base/'deck.json').read_text(encoding='utf-8'))
orden = deck['order']
faces = ''.join(f"@font-face{{font-family:'{v['family']}';src:url('{v['href']}')}}" for v in deck.get('faces', {}).values() if v.get('src'))
fonts = ''.join(f'<link href="{v["href"]}" rel="stylesheet">' for v in deck.get('faces', {}).values() if v.get('href'))
VCSS = """* { margin: 0 } body { font: 32px/1.2 sans-serif }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate }
section[hidden], aside, noscript { display: none !important }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed { display: block } x-embed { background: #8884 !important }"""
css = (base/'deck.css').read_text(encoding='utf-8')
quiero = sys.argv[1:] or orden
# Las imágenes del deck son assets del artifact (/_blob/<id>) que no cargan fuera del visor. Para el render
# (que usan el PowerPoint, el ensayo y el discurso) se sustituyen por su archivo local (mismo sha256).
RAIZ = pathlib.Path(__file__).resolve().parents[3]
BLOBS = {
    '79cc926f14a19aae0ea782ed64b37ae0': 'itz/tesis/evidencia/corrida-E1c-2026-09-21/capturas/14-lista-de-hus-con-paquetes.png',
    '19848c10c955befe2f20d0ac9fefdb4d': 'itz/tesis/evidencia/corrida-E1c-2026-09-21/capturas/19-BASE-PT-01-observaciones-de-la-revision.png',
    '7916dd4926340efd73177e57045141df': 'itz/defensa/video/demo-loom-e1c-still.png',
}
def blobs_locales(html):
    def uri(m):
        f = RAIZ / BLOBS.get(m.group(1), '')
        if not f.is_file():
            print('sin archivo local para el blob', m.group(1)); return m.group(0)
        return 'src="data:image/png;base64,' + base64.b64encode(f.read_bytes()).decode() + '"'
    return re.sub(r'src="/_blob/([0-9a-f]+)"', uri, html)
FIX = """() => { const s=document.querySelector('section');
 for (const el of s.querySelectorAll('*')) { const p=el.parentElement; if(!p) continue; const cs=getComputedStyle(p), c=getComputedStyle(el);
   if (cs.display.includes('flex') && cs.flexDirection.startsWith('column') && parseFloat(c.flexGrow)>0) el.style.minHeight='0'; }
 document.querySelectorAll('.fragment').forEach(e=>e.classList.add('visible'));
 const T=[...s.querySelectorAll('p,h1,h2,h3,li,td,th,img,table')].filter(e=>e.getBoundingClientRect().height>0);
 const R=e=>{const r=e.getBoundingClientRect(); return r;};
 const out=[];
 for (let i=0;i<T.length;i++) for (let j=i+1;j<T.length;j++){ const a=T[i], b=T[j]; if(a.contains(b)||b.contains(a)) continue;
   const ra=R(a), rb=R(b); const w=Math.min(ra.right,rb.right)-Math.max(ra.left,rb.left), h=Math.min(ra.bottom,rb.bottom)-Math.max(ra.top,rb.top);
   if (w>4 && h>4) out.push(['encima', a.textContent.trim().slice(0,40), b.textContent.trim().slice(0,40), Math.round(w)+'x'+Math.round(h)]); }
 for (const e of s.querySelectorAll('div,p,td')) { if (e.scrollHeight > e.clientHeight+3 && getComputedStyle(e).overflow!=='visible' ) out.push(['recorta', e.className, e.textContent.trim().slice(0,40)]); }
 for (const e of T) { const r=R(e); const lim=s.classList.contains('con-pie')?1002:972; if (r.bottom>lim && !e.closest('.footer')) out.push(['bajo', e.textContent.trim().slice(0,40), Math.round(r.bottom)]); if (r.right>1920-90) out.push(['derecha', e.textContent.trim().slice(0,40), Math.round(r.right)]); }
 return out; }"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1920,'height':1080})
    for sid in quiero:
        i = orden.index(sid)
        html = blobs_locales((base/'slides'/f'{sid}.html').read_text(encoding='utf-8'))
        doc = f'<!doctype html><html><head><meta charset="utf-8">{fonts}<style>{VCSS}</style><style>{css} body{{counter-reset:page {i}}} .in{{animation:none!important}}</style></head><body>{html}</body></html>'
        pg.set_content(doc, wait_until='networkidle')
        r = pg.evaluate(FIX)
        pg.screenshot(path=str(pathlib.Path(__file__).parent/'render'/f'{sid}.png'))
        if r: print(sid, r)
    b.close()
