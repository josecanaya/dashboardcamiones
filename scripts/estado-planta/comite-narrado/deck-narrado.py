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
R = []; silo = C.Counter()
for r in rows.values():
    if r['PATENTECAMION'] not in pt or r['PRODUCTO'] != 'SOJA' or 'LORENZO' not in r['PLANTA'] or not r.get('FECHASALIDA') or not r.get('FECHAINGRESO'): continue
    bi, bs = T(r['FECHAINGRESO']), T(r['FECHASALIDA'])
    if not D0 <= bs < D1: continue
    silo[(od(bs), str(r.get('DEPOSITO1')))] += 1
    if r['DEPOSITO1'] != 'CELDA 16N': continue
    w = [x for x in sorted(ev[r['PATENTECAMION']]) if bi - dt.timedelta(hours=3) <= x[0] <= bs + dt.timedelta(hours=6)]
    f = lambda cond, a=None, b=None: next((x[0] for x in w if cond(x) and (a is None or x[0] >= a) and (b is None or x[0] <= b)), None)
    ing = f(lambda x: x[1] in ('Ingreso', 'Pre ingreso'), bi - dt.timedelta(hours=3), bi)
    c16 = f(lambda x: x[1] == 'Celda 16', bi, bs)
    p3 = f(lambda x: x[1] == 'Playa 3', c16 or bi, bs)
    be = f(lambda x: x[1] == 'Balanza Egreso', p3 or bi, bs + dt.timedelta(minutes=30))
    cal = f(lambda x: x[1] == 'Calada' and x[2].startswith('RicCal0'), be or p3 or bi, bs + dt.timedelta(minutes=30))
    s2 = f(lambda x: x[1] == 'Salida 2', cal, bs + dt.timedelta(minutes=40)) if cal else None
    si = f(lambda x: x[1] == 'SLZ Ingreso', s2 or be or bs, (s2 or bs) + dt.timedelta(hours=2))
    se = f(lambda x: x[1] == 'SLZ Egreso', si, si + dt.timedelta(hours=8)) if si else None
    sb = bal(r['PATENTECAMION'], si, se)
    R.append(dict(dia=od(bs), ing=ing, bi=bi, c16=c16, p3=p3, be=be, cal=cal, s2=s2, si=si, sb=sb, se=se))
CARGA = 11; seg = []
for g in R:
    s = {}
    def put(k, a, b, adj=0):
        if a and b:
            x = m(a, b) - adj
            if 0 <= x <= 600: s[k] = x
    put('ingreso', g['ing'], g['bi'])
    if g['c16']: put('espera', g['bi'], g['c16']); put('carga', g['c16'], g['p3'])
    elif g['p3']:
        put('espera', g['bi'], g['p3'], CARGA)
        if 'espera' in s: s['carga'] = CARGA
    put('pesada', g['p3'], g['be']); put('acal', g['be'], g['cal']); put('calsal', g['cal'], g['s2']); put('ida', g['s2'], g['si']); put('puerto', g['si'], g['se'])
    if g['sb']: put('filaOsl', g['si'], g['sb']); put('descOsl', g['sb'], g['se'])
    s['dia'] = g['dia']; seg.append(s)
KK = ['ingreso', 'espera', 'carga', 'pesada', 'acal', 'calsal', 'ida', 'puerto']
comp = [r for r in seg if all(k in r for k in KK)]
res['cargas'] = dict(n=len(R), conCelda16=sum(1 for x in R if x['c16']), conBalOsl=sum(1 for x in R if x['sb']), completos=len(comp),
    tramos={k: round(st.mean(r[k] for r in comp)) for k in KK}, suma=round(sum(st.mean(r[k] for r in comp) for k in KK)),
    tramosTodos={k: ag([r[k] for r in seg if k in r]) for k in KK + ['filaOsl', 'descOsl']})
cp = [r for r in comp if 'filaOsl' in r and 'descOsl' in r]
res['cargas']['puertoAbierto'] = dict(n=len(cp), puerto=round(st.mean(r['puerto'] for r in cp)), fila=round(st.mean(r['filaOsl'] for r in cp)), descarga=round(st.mean(r['descOsl'] for r in cp))) if cp else None
res['cargas']['porDia'] = {dd: dict(cargas=sum(1 for r in seg if r['dia'] == dd), espera=ag([r['espera'] for r in seg if r['dia'] == dd and 'espera' in r]),
    filaOsl=ag([r['filaOsl'] for r in seg if r['dia'] == dd and 'filaOsl' in r]), silos={s2: n for (d2, s2), n in silo.items() if d2 == dd}) for dd in sorted(set(r['dia'] for r in seg))}
# ---------- calada y puerto por grupo (cámaras) ----------
G = C.defaultdict(lambda: {'cal': [], 'p1': []}); calle = C.Counter(); port = C.defaultdict(list); portAb = C.defaultdict(list)
for c in cob['camiones']:
    g = 'transile' if c['plate'] in TP else ('R7' if c['circuit'] == 'R7' else 'otros')
    f = {}
    for l in c.get('lecturas', []):
        n = l.get('nodo')
        if n and n not in f: f[n] = (U(l['at']), l.get('camara') or '')
    if 'ricardone:Calada' in f and f['ricardone:Calada'][1].startswith('RicCal0'):
        t0 = f['ricardone:Calada'][0]
        if D0 <= t0 < D1:
            calle[(g, f['ricardone:Calada'][1])] += 1; G[g]['cal'].append(t0)
            if 'ricardone:Pre ingreso' in f and f['ricardone:Pre ingreso'][0] < t0 < f['ricardone:Pre ingreso'][0] + dt.timedelta(hours=20):
                G[g]['p1'].append((f['ricardone:Pre ingreso'][0], t0))
    if 'san_lorenzo:Ingreso' in f and 'san_lorenzo:Egreso' in f:
        a, b = f['san_lorenzo:Ingreso'][0], f['san_lorenzo:Egreso'][0]
        if D0 <= a < D1 and 0 < m(a, b) < 24 * 60:
            port[g].append(m(a, b)); x = bal(c['plate'], a, b)
            if x: portAb[g].append((m(a, x), m(x, b)))
res['calada'] = {g: {k[1]: n for k, n in calle.items() if k[0] == g} for g in ('R7', 'transile', 'otros')}
res['caladosTotal'] = {g: len(G[g]['cal']) for g in G}
res['puertoCamaras'] = {g: dict(ag(x), abierto=dict(n=len(portAb[g]), fila=round(st.mean(a for a, b in portAb[g])) if portAb[g] else None, descarga=round(st.mean(b for a, b in portAb[g])) if portAb[g] else None)) for g, x in port.items()}
dias = [(D0 + dt.timedelta(days=i, hours=2)).date().isoformat() for i in range((D1 - D0).days + 1)]
def hora(dia, g):
    d0 = dt.datetime.fromisoformat(dia); HS = [d0 + dt.timedelta(hours=h) for h in range(24)]
    return [sum(1 for t in G[g]['cal'] if h <= t < h + dt.timedelta(hours=1)) for h in HS], [sum(1 for a, b in G[g]['p1'] if a <= h < b) for h in HS]
res['martes'] = dict(zip(('cal', 'p1'), hora(os.environ.get('DIA_FILA', '2026-12-01'), 'R7')))
cd = [d for d in dias if dt.datetime.fromisoformat(d) + dt.timedelta(days=1) <= D1 + dt.timedelta(hours=2)]
res['patron'] = {'dias': cd}
for g in ('R7', 'transile'):
    A = [0] * 24
    for dd in cd: A = [a + b for a, b in zip(A, hora(dd, g)[0])]
    res['patron'][g] = [round(a / len(cd), 1) for a in A]
# ---------- volcables (cartas) ----------
TR = set(SV)
Vt = json.load(open(K + 'calles-volcables-cartas.json'))['trips']
res['volcables'] = dict(C.Counter('transile' if t['ctg'] in TR else 'productores' for t in Vt))
# ---------- R7 por carta + pureza + puerto abierto ----------
R7 = json.load(open(K + 'r7-por-carta.json')); L = R7['lista']; byc = {c['ctg']: c for c in cartas}
TPall = set(p for c in cartas if c['ctg'] in TR for p in c.get('plates', []))
r7pl = set(p for x in L for p in (byc.get(x['ctg'], {}).get('plates') or [x['plate']]))
res['r7'] = dict(viajes=R7['viajes'], porDia=R7['porDia'], completos=R7['completos'], tramos={k: R7['tramos'][k] for k in R7['tramos'] if R7['tramos'][k]},
    pureza=dict(ctgTransile=sum(1 for x in L if x['ctg'] in TR), patenteFlota=sum(1 for x in L if x['plate'] in TP), patentesCartasTransile=len(r7pl & TPall)))
ab = []
for x in L:
    sli = T(x.get('sli'))
    if not (sli and x.get('oslDesc') is not None and x.get('total') is not None): continue
    vol = sli + dt.timedelta(minutes=x['oslDesc']); b = bal(x['plate'], sli, vol)
    if b: ab.append((x, m(sli, b), m(b, vol)))
comp7 = [(x, a, b) for x, a, b in ab if all(x.get(k) is not None for k in ('ingreso', 'playa1', 'salida', 'inter', 'egreso'))]
if comp7:
    res['r7']['puertoAbierto'] = dict(n=len(comp7), **{k: round(st.mean(x[k] for x, a, b in comp7)) for k in ('ingreso', 'playa1', 'salida', 'inter', 'oslDesc', 'egreso', 'total')},
        playaOsl=round(st.mean(a for x, a, b in comp7)), descarga=round(st.mean(b for x, a, b in comp7)))
    res['r7']['puertoAbiertoPorDia'] = {dd: dict(n=len(z), playaOsl=round(st.mean(a for x, a, b in z)), descarga=round(st.mean(b for x, a, b in z)))
        for dd in sorted(set(x['dia'] for x, a, b in comp7)) for z in [[y for y in comp7 if y[0]['dia'] == dd]]}
print(json.dumps(res, ensure_ascii=False))
if OUT: json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
