# Números del deck narrado del comité (transile separado de productores), con el puerto abierto por el SGC.
# Uso: python3 deck-narrado.py <carpeta calculo> <D1 local, ej. 2026-12-03T22:00> [salida.json]
import json, os, sys, bisect, collections as C, datetime as dt, statistics as st
K = sys.argv[1].rstrip('/') + '/'; D1 = dt.datetime.fromisoformat(sys.argv[2]); OUT = sys.argv[3] if len(sys.argv) > 3 else None
D0 = dt.datetime.fromisoformat(os.environ.get('D0', '2026-11-26T22:00')); W = os.environ.get("VICENTIN_ROOT", "/mnt/comite-work") + "/data/sgc/"
OFS = 3.7   # min: el SGC publica el bruto ~3,7 min después de que la cámara SLZBalIngFte ve el camión en la balanza (mediana 20–26/11)
AR = dt.timezone(dt.timedelta(hours=-3))
U = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(AR).replace(tzinfo=None)
T = lambda s: dt.datetime.fromisoformat(s[:19]) if s else None
od = lambda t: (t + dt.timedelta(hours=2)).date().isoformat()
m = lambda a, b: (b - a).total_seconds() / 60
ag = lambda v: dict(media=round(st.mean(v)), mediana=round(st.median(v)), n=len(v)) if v else None
res = {}
# ---------- SGC: bruto válido del puerto ----------
rows = {}
d = (D0 - dt.timedelta(days=1)).date()
while d <= (D1 + dt.timedelta(days=1)).date():
    f = f'{W}{d.isoformat()}/ingresos.json'
    if os.path.exists(f): rows.update(json.load(open(f, encoding='utf-8')))
    d += dt.timedelta(days=1)
polls = sorted(T(json.loads(l)['at']) for l in open(W + '_polls.jsonl') if '"ok":true' in l)
def valido(t):   # el poller venía leyendo sin hueco cuando apareció el bruto
    i = bisect.bisect_left(polls, t)
    return i > 0 and m(polls[i - 1], t) <= 5
TERM = C.defaultdict(list); nb = C.Counter()
for r in rows.values():
    if r.get('PLANTA') != 'TERMINAL DE EMBARQUE': continue
    b = T(r.get('brutoAt')); ok = b is not None and valido(b); nb[ok] += 1
    if ok: TERM[r['PATENTECAMION']].append(b - dt.timedelta(minutes=OFS))
for v in TERM.values(): v.sort()
def bal(p, a, b):
    if not (a and b): return None
    return next((x for x in TERM.get(p, []) if a - dt.timedelta(minutes=5) <= x <= b), None)
res['sgcPuerto'] = {'conBrutoValido': nb[True], 'sinBrutoValido': nb[False]}
# ---------- transile: cartas y flota ----------
S = json.load(open(K + 'soja-silos-operativo.json'))
F = S['flota']; TP = set(x['patente'] for x in F['camiones'])
v = [c['viajes'] for c in F['camiones']]
hist = C.Counter(min(4, (x - 1) // 5) for x in v)
res['transile'] = dict(cartas=S['cartas'], camiones=S['camiones'], toneladas=S['toneladas'], ultimaCarta=S['ultimaCarta'],
    porDia={k: (x['cartas'], x['camiones']) for k, x in S['porDia'].items()}, viajesCamionMediana=st.median(v), viajesCamionMax=max(v),
    viajesCamionMin=min(v), hist=[hist[i] for i in range(5)], durMediana=F['durMediana'], viajesMedidos=F['viajesMedidos'],
    top=sorted(((c['viajes'], c['patente']) for c in F['camiones']), reverse=True)[:3])
TC = json.load(open(K + 'turnos-choferes.json'))['operativos']['soja']
res['choferes'] = {k: TC[k] for k in ('camionesUnChofer', 'choferes', 'unChoferPorFranja')}
res['choferes']['varios'] = [(x['patente'], x['viajes'], x['choferes']) for x in TC['camionesVariosChoferes']]
# ---------- transile: cargas en Ricardone (SGC) + cámaras ----------
cartas = json.load(open(K + 'cartas.json'))
SV = {c['ctg']: c for c in cartas if c.get('originCuit') == '30500959629' and c['typeCode'] == 74 and c.get('grain') == 'Soja' and c['originPlant'] == '21832' and c['plant'] == '25567' and c.get('stateCode') != 'AN'}
pt = {c['plates'][0] for c in SV.values()}
cob = json.load(open(K + 'cobertura-reconocida.json'))
ev = C.defaultdict(set)
for t in cob['camiones']:
    c = SV.get(t['ctg'])
    if c:
        for l in t['lecturas']:
            ev[c['plates'][0]].add((U(l['at']), l['nodo'].split(':')[1] if l['nodo'].startswith('ricardone') else 'SLZ ' + l['nodo'].split(':')[1], l.get('camara') or ''))

# Vuelta del transile separada por origen de la carga: Celda 16 vs silos (Kepler 1 y otros).
OUTV = {}
for GRP in ('c16', 'silos'):
    R = []
    for r in rows.values():
        if r['PATENTECAMION'] not in pt or r['PRODUCTO'] != 'SOJA' or 'LORENZO' not in r['PLANTA'] or not r.get('FECHASALIDA') or not r.get('FECHAINGRESO'): continue
        bi, bs = T(r['FECHAINGRESO']), T(r['FECHASALIDA'])
        if not D0 <= bs < D1: continue
        es16 = r['DEPOSITO1'] == 'CELDA 16N'
        if (GRP == 'c16') != es16: continue
        w = [x for x in sorted(ev[r['PATENTECAMION']]) if bi - dt.timedelta(hours=3) <= x[0] <= bs + dt.timedelta(hours=6)]
        f = lambda cond, a=None, b=None: next((x[0] for x in w if cond(x) and (a is None or x[0] >= a) and (b is None or x[0] <= b)), None)
        ing = f(lambda x: x[1] in ('Ingreso', 'Pre ingreso'), bi - dt.timedelta(hours=3), bi)
        if es16:
            c16 = f(lambda x: x[1] == 'Celda 16', bi, bs); p3 = f(lambda x: x[1] == 'Playa 3', c16 or bi, bs); kep = None
        else:
            c16 = None; p3 = None; kep = f(lambda x: x[1] == 'Volcable Silo Keppler', bi, bs)
        be = f(lambda x: x[1] == 'Balanza Egreso', p3 or kep or bi, bs + dt.timedelta(minutes=30))
        cal = f(lambda x: x[1] == 'Calada' and x[2].startswith('RicCal0'), be or p3 or kep or bi, bs + dt.timedelta(minutes=30))
        s2 = f(lambda x: x[1] == 'Salida 2', cal, bs + dt.timedelta(minutes=40)) if cal else None
        si = f(lambda x: x[1] == 'SLZ Ingreso', s2 or be or bs, (s2 or bs) + dt.timedelta(hours=2))
        se = f(lambda x: x[1] == 'SLZ Egreso', si, si + dt.timedelta(hours=8)) if si else None
        sb = bal(r['PATENTECAMION'], si, se)
        R.append(dict(ing=ing, bi=bi, c16=c16, p3=p3, kep=kep, be=be, cal=cal, s2=s2, si=si, sb=sb, se=se, dep=r['DEPOSITO1']))
    CARGA = 11; seg = []
    for g in R:
        s = {}
        def put(k, a, b, adj=0):
            if a and b:
                x = m(a, b) - adj
                if 0 <= x <= 600: s[k] = x
        put('ingreso', g['ing'], g['bi'])
        if g['kep']:
            put('espera', g['bi'], g['kep']); put('carga', g['kep'], g['be']); s['pesada'] = 0
        elif g['c16']: put('espera', g['bi'], g['c16']); put('carga', g['c16'], g['p3'])
        elif g['p3']:
            put('espera', g['bi'], g['p3'], CARGA)
            if 'espera' in s: s['carga'] = CARGA
        if not g['kep']: put('pesada', g['p3'], g['be'])
        put('acal', g['be'], g['cal']); put('calsal', g['cal'], g['s2']); put('ida', g['s2'], g['si']); put('puerto', g['si'], g['se'])
        if g['sb']: put('filaOsl', g['si'], g['sb']); put('descOsl', g['sb'], g['se'])
        seg.append(s)
    KK = ['ingreso', 'espera', 'carga', 'pesada', 'acal', 'calsal', 'ida', 'puerto']
    comp = [r for r in seg if all(k in r for k in KK)]
    cp = [r for r in comp if 'filaOsl' in r and 'descOsl' in r]
    OUTV[GRP] = dict(n=len(R), conCamaraCarga=sum(1 for x in R if x['c16'] or x['kep']), completos=len(comp),
        depositos=dict(C.Counter(str(x['dep']) for x in R)),
        tramos={k: round(st.mean(r[k] for r in comp)) for k in KK}, suma=round(sum(st.mean(r[k] for r in comp) for k in KK)),
        esperaMediana=round(st.median(r['espera'] for r in comp)),
        puertoAbierto=dict(n=len(cp), fila=round(st.mean(r['filaOsl'] for r in cp)), descarga=round(st.mean(r['descOsl'] for r in cp))) if cp else None)
json.dump(OUTV, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(OUTV, ensure_ascii=False, indent=1))
