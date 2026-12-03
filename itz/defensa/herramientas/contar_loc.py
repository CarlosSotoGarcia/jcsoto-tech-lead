import os, sys, re, collections
CODE = {'.java':'Java','.ts':'TypeScript','.tsx':'TypeScript','.js':'JavaScript','.jsx':'JavaScript','.html':'HTML','.css':'CSS','.scss':'CSS','.sql':'SQL','.py':'Python','.prisma':'Prisma','.sh':'Shell'}
CONF = {'.yml','.yaml','.json','.xml','.toml','.properties','.gradle','.kts','Dockerfile','.conf','.env.example'}
SKIP_DIRS = {'.git','node_modules','dist','build','target','.angular','coverage','.next','out'}
SKIP_FILES = {'package-lock.json','pnpm-lock.yaml','yarn.lock'}
def es_prueba(p):
    q=p.replace(os.sep,'/').lower()
    return bool(re.search(r'(/test/|/tests/|/__tests__/|/e2e/|\.spec\.|\.test\.|test\.java$|tests?\.java$|it\.java$)', q))
def sloc(path, ext):
    n=0; enbloque=False
    try: lines=open(path,encoding='utf-8',errors='ignore').read().splitlines()
    except Exception: return 0
    for l in lines:
        s=l.strip()
        if not s: continue
        if ext in ('.html',):
            n+=1; continue
        if enbloque:
            if '*/' in s: enbloque=False
            continue
        if s.startswith('/*'):
            if '*/' not in s: enbloque=True
            continue
        if s.startswith('//') or s.startswith('*') or (ext in ('.py','.sh') and s.startswith('#')) or (ext=='.sql' and s.startswith('--')):
            continue
        n+=1
    return n
for repo in sys.argv[1:]:
    tot=collections.Counter(); porleng=collections.Counter(); archivos=collections.Counter()
    for root,dirs,files in os.walk(repo):
        dirs[:]=[d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f in SKIP_FILES: continue
            p=os.path.join(root,f); ext=os.path.splitext(f)[1].lower()
            if ext in CODE:
                k='pruebas' if es_prueba(p) else 'produccion'
                n=sloc(p,ext); tot[k]+=n; porleng[CODE[ext]]+=n; archivos[k]+=1
            elif ext in CONF or f in CONF or f.startswith('Dockerfile'):
                n=sloc(p,ext); tot['config']+=n; archivos['config']+=1
    print('==',os.path.basename(repo)); print('  SLOC:',dict(tot),' total código:',tot['produccion']+tot['pruebas']); print('  archivos:',dict(archivos)); print('  por lenguaje:',dict(porleng.most_common()))
