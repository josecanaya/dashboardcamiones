# Deck narrado comité 4–9/12 con la MISMA estructura y formato que el PDF del 27/11–3/12 (17 láminas).
import json, os, sys, statistics as st
# Uso: python gen_deck_narrado.py <carpeta calculo>  (sin argumento: la carpeta del script). Escribe <calculo>/deck2/project.
H = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)); J = lambda f: json.load(open(os.path.join(H, f), encoding='utf-8'))
OLD = os.environ.get('DECK_ANT', os.path.join(H, 'deck-ant'))   # deck del comité anterior: deck.css, portada y separadores
OUT = os.path.join(H, 'deck2', 'project'); os.makedirs(OUT + '/slides', exist_ok=True)
N = J('deck-narrado2.json'); X = J('deck-narrado2-extra.json'); R7 = J('r7-por-carta.json'); CP = J('calada-producto.json'); OT = J('otros-productos.json')
LQ = J('liquidos-criterio.json'); TJ = J('turnos-jornada.json')
B = {'e67b274bb848e916eca48910434f4656': '9e89286a43bbed0d81a73fe9eb28c138', '95dc702aaf0d55b773374b05ca4ccc56': '13ecbbd2efbb457171b173337160b920',
     '455ff6b83405c151036fb9560e39e4b6': 'cfb53caa4202c7a0412e126d75cbea05', '73e6207c5794210414ec139cee3cb9b9': '9cf6ad31f71336ef62d662e154d3c90e'}
LN, LB = '/_blob/4a13345d7e27882ccaf88d8c64d91151', '/_blob/685215ca3684d68365eef004c92fbedc'
DIAS = ['2026-12-04', '2026-12-05', '2026-12-06', '2026-12-07', '2026-12-08', '2026-12-09']; LLENOS = DIAS[:-1]
DL = dict(zip(DIAS, ['Vie 4', 'Sáb 5', 'Dom 6', 'Lun 7', 'Mar 8', 'Mié 9*'])); DLL = dict(zip(DIAS, ['viernes 4', 'sábado 5', 'domingo 6', 'lunes 7', 'martes 8', 'miércoles 9']))
INI = dict(zip(DIAS, 'VSDLMM'))
TX, BO, GD, GM, GL, VI, VM, VL, RO, NA, NAO, GR, LI = '#14281E', '#4A5D52', '#0B5638', '#3A8F63', '#9CCBAE', '#2E1B4E', '#6B5A93', '#A99BCF', '#B83A26', '#E3A33F', '#9A5B0C', '#B7C3BB', '#D3E2D7'
def hm(m):
    m = round(m); return f'{m // 60} h {m % 60:02d}' if m >= 60 else f'{m}'
def hmm(m):
    m = round(m); return f'{m // 60} h {m % 60:02d}' if m >= 60 else f'{m} min'
def dmin(x):
    x = round(x); s = '−' if x < 0 else '+'
    return f'{s}{hm(abs(x))}' if abs(x) >= 60 else f'{s}{abs(x)}'
mil = lambda n: f'{round(n):,}'.replace(',', '.')
PIE = f'<div class="pie"><img src="{LN}" alt="Nueva Vicentin Argentina"><p>Comité de Logística Nodo Sur · 04/12–09/12</p><img src="{LB}" alt="Bimtrazer"></div>'
def sec(i, body, nota):
    open(f'{OUT}/slides/{i}.html', 'w', encoding='utf-8').write(f'<section id="{i}" data-transition="fade">\n{body}\n{PIE}\n<aside>{nota}</aside>\n</section>')
cab = lambda t: f'<div class="cab"><h2 class="tit">{t}</h2></div>'
def ley(items, sq=22):
    return '<div style="display:flex; flex-direction:row; gap:32px; align-items:center">' + ''.join(
        f'<div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:{sq}px; height:{sq}px; background:{c}; border-radius:4px"></div><p style="font-size:24px; color:{BO}">{t}</p></div>' for c, t in items) + '</div>'
def seg(w, color, txt, cl=False, h=60, fs=24):
    return f'<div class="seg{" cl" if cl else ""}" style="width:{max(13, round(w))}px; height:{h}px; background:{color}"><p style="font-size:{fs}px">{txt}</p></div>'
nota_mie = '<p style="font-size:22px; color:#4A5D52">* el miércoles 9, hasta las 12 h.</p>'

# ---------------- números base ----------------
TR = N['transile']; CG = N['cargas']; T = CG['tramos']; PA = CG['puertoAbierto']
tr_ric = T['ingreso'] + T['espera'] + T['carga'] + T['pesada'] + T['acal'] + T['calsal']; tr_tot = tr_ric + T['ida'] + PA['fila'] + PA['descarga']
P = N['r7']['puertoAbierto']; r7_ric = P['ingreso'] + P['playa1'] + P['salida']; r7_pto = P['playaOsl'] + P['descarga'] + P['egreso']; r7_tot = r7_ric + P['inter'] + r7_pto
ANT = dict(ingreso=11, playa1=108, salida=33, inter=12, playaOsl=66, descarga=39, egreso=18); ant_tot = 286
R7V = R7['viajes']; R7D = R7['porDia']

# ---------------- deck.json / css / portada / divisores ----------------
order = ['portada', 'circuitos', 'div-transile', 'tr-titular', 'tr-vuelta', 'tr-dias', 'tr-ritmo', 'tr-reparto', 'tr-calada',
         'div-descargas', 'resumen-planta', 'viaje', 'tendencia', 'ds-dias', 'fila', 'calada', 'volcables']
json.dump({"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-09T18:00:00Z"}, "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]},
    "title": "Comité de Logística Nodo Sur · 4 – 9 dic · versión narrada", "order": order, "cover": "portada",
    "sections": {"s1": {"description": "Portada y los dos circuitos", "start": "portada"},
                 "s2": {"description": "Transile de soja: turnos, la vuelta, día por día, ritmo de carga, viajes por camión y la calada", "start": "div-transile"},
                 "s3": {"description": "Descargas: qué entró, puerta a puerta, tendencia, día por día, la fila del lunes, calada y volcables", "start": "div-descargas"}},
    "faces": {"ibm-plex-sans": {"family": "IBM Plex Sans", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap"}},
    "designSystems": []}, open(OUT + '/deck.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(OUT + '/deck.css', 'w', encoding='utf-8').write(open(OLD + '/deck.css', encoding='utf-8').read())
p = open(OLD + '/slides/portada.html', encoding='utf-8').read()
for a, b in B.items(): p = p.replace(a, b)
p = p.replace('Del 27 de noviembre al 3 de diciembre', 'Del 4 al 9 de diciembre')
p = p.split('<aside>')[0] + '<aside>Comité de logística de la semana del viernes 4 al miércoles 9 de diciembre, hasta las 12 h del miércoles: el jueves 10 y la tarde del miércoles no están. Mismo orden que el comité pasado: primero el transile de soja y después las descargas.</aside>\n</section>'
open(OUT + '/slides/portada.html', 'w', encoding='utf-8').write(p)
for d in ('div-transile', 'div-descargas'):
    open(f'{OUT}/slides/{d}.html', 'w', encoding='utf-8').write(open(f'{OLD}/slides/{d}.html', encoding='utf-8').read())

# ---------------- circuitos (sin título, como el PDF) ----------------
K = 3.4
def fila_circ(nom, color, viajes, tot, ric, tras, pto, i, sub=''):
    return f'''<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:56px;{" padding-bottom:40px; border-bottom:2px solid #D3E2D7" if i == 0 else ""}">
<div style="width:440px; display:flex; flex-direction:column; gap:4px">
<p style="font-size:34px; font-weight:600; color:{color}">{nom}</p>
<p style="font-size:120px; font-weight:600; line-height:1; color:{color}">{mil(viajes)}</p>
<p style="font-size:30px; color:#4A5D52">viajes</p>{sub}
</div>
<div style="flex:1; display:flex; flex-direction:column; gap:16px">
<p style="font-size:72px; font-weight:600; line-height:1; color:#14281E">{hm(tot)}</p>
<div class="barra">{seg(ric * K, GD, hm(ric), h=88, fs=36)}{seg(tras * K, GR, tras, True, 88, 24)}{seg(pto * K, VI, hm(pto), h=88, fs=36)}</div>
</div>
</div>'''
_c16 = sum(x[1] for x in X['ritmo']); _sil = sum(x[2] for x in X['ritmo']); _pc = round(100 * _c16 / (_c16 + _sil))
ORIG = chr(10) + f'' + f'<p style="font-size:24px; color:#9A5B0C; margin-top:6px">{_pc} % Celda 16 · {100 - _pc} % Silos</p>'
sec('circuitos', '<div style="display:flex; flex-direction:column; gap:40px; margin-top:24px">'
    + fila_circ('Transile de soja', NAO, TR['cartas'], tr_tot, tr_ric, T['ida'], PA['fila'] + PA['descarga'], 0, ORIG)
    + fila_circ('Descargas (R7)', GD, R7V, r7_tot, r7_ric, P['inter'], r7_pto, 1) + '</div>'
    + '<div style="display:flex; flex-direction:row; gap:40px; align-items:center; margin-left:496px">' + ''.join(
        f'<div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:24px; height:24px; background:{c}; border-radius:4px"></div><p style="font-size:28px; color:#4A5D52">{t}</p></div>'
        for c, t in ((GD, 'Ricardone'), (GR, 'Traslado'), (VI, 'Puerto'))) + '</div>',
    f'Los dos circuitos, en la misma escala. El transile es nuestra soja de los silos de Ricardone yendo al puerto: {TR["camiones"]} camiones, {mil(TR["cartas"])} viajes y {mil(TR["toneladas"])} toneladas de viernes 4 a miércoles 9 a las 12 h (la semana pasada, de viernes a jueves completos, fueron 1.125 viajes). Cada vuelta dura {hm(tr_tot)} y casi todo es Ricardone ({hm(tr_ric)}), porque ahí esperan para cargar; en el puerto están {PA["fila"] + PA["descarga"]}. De dónde cargaron: {_pc} % de la Celda 16 ({_c16} cargas) y {100 - _pc} % de los silos ({_sil}, casi todo Kepler 1). Las descargas (R7) son los camiones que llegan del campo, esperan en Playa 1, calan y van al puerto: {R7V} viajes y {hm(r7_tot)} puerta a puerta, {hm(r7_ric)} en Ricardone y {hm(r7_pto)} en el puerto; la semana pasada fueron 4 h 46. Datos: viajes y toneladas por cartas de porte; tiempos por cámaras vinculadas a cada carta; la fila del puerto, por la hora del peso bruto del SGC.')

# ---------------- tr-titular: camiones por turno ----------------
PT = X['puertaTurno']; rows = []
dd = [d for d in DIAS if d in TJ]
for i, d in enumerate(dd):
    t = TJ[d]; a = PT.get(d, {}); vd = a.get('dia'); vn = a.get('noche')
    vd = vd['media'] if vd and vd['n'] >= 10 else None; vn = vn['media'] if vn and vn['n'] >= 10 else None
    flag = ''; cd = cn = None
    if vd and vn and vn - vd >= 45: flag = f'▲ noche {dmin(vn - vd)} min' if vn - vd < 60 else f'▲ noche {dmin(vn - vd)}'; cn = RO
    if vd and vn and vd - vn >= 45: flag = f'▲ día {dmin(vd - vn)} min' if vd - vn < 60 else f'▲ día {dmin(vd - vn)}'; cd = RO
    if vd and vd > 300: cd = RO; flag = flag or '▲ más de 5 h'
    if vn and vn > 300: cn = RO; flag = flag or '▲ más de 5 h'
    bar = ''.join(seg(n * 13, c, n if n >= 3 else '', cl, 56) for n, c, cl in ((t['dia'], NA, True), (t['noche'], VI, False), (t['ambos'], NAO, False)) if n)
    rows.append(f'''<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:20px">
<p style="width:110px; font-size:28px; font-weight:600; color:#14281E">{DL[d]}</p>
<div class="barra" style="width:844px">{bar}</div>
<p style="width:170px; font-size:32px; font-weight:{700 if cd else 600}; color:{cd or NAO}; text-align:right">{hm(vd) if vd else "–"}</p>
<p style="width:170px; font-size:32px; font-weight:{700 if cn else 600}; color:{cn or VI}; text-align:right">{hm(vn) if vn else "–"}</p>
<p style="width:220px; font-size:24px; font-weight:600; color:#B83A26">{flag}</p>
</div>''')
amb = sum(TJ[d]['ambos'] for d in LLENOS); tot_c = sum(TJ[d]['ambos'] + TJ[d]['dia'] + TJ[d]['noche'] for d in LLENOS)
PS = X['puertaTurnoSemana']
sec('tr-titular', cab(f'{mil(TR["cartas"])} viajes: la mayoría de los camiones hizo los dos turnos')
    + ley(((NA, 'Turno día (7 a 19 h)'), (VI, 'Turno noche (19 a 7 h)'), (NAO, 'Los dos turnos')))
    + '<div style="display:flex; flex-direction:column; gap:10px; margin-top:8px">'
    + f'<div style="display:flex; flex-direction:row; align-items:center; gap:20px"><p style="width:110px"></p><p style="width:844px"></p><p style="width:170px; font-size:24px; color:#4A5D52; text-align:right">De día</p><p style="width:170px; font-size:24px; color:#4A5D52; text-align:right">De noche</p><p style="width:220px"></p></div>'
    + '\n'.join(rows) + '</div>' + nota_mie,
    f'El transile por turno. {mil(TR["cartas"])} viajes y {mil(TR["toneladas"])} toneladas con {TR["camiones"]} camiones distintos. El cambio de esta semana: la semana pasada los camiones se repartían mitad de día y mitad de noche y pocos hacían los dos turnos; desde el viernes 4 la mayoría hace los dos (en naranja oscuro): de viernes a martes, {amb} de {tot_c} camiones-día. El martes 8, 52 de 65. Las barras cuentan camiones según el horario de salida de sus cartas: turno día de 7 a 19 h; turno noche de 19 a 7 h, asignado al día en que empieza. A la derecha, el tiempo puerta a puerta por turno (entrada a Ricardone → salida del puerto, según la hora de entrada; viajes que cargaron en la Celda 16). En la semana, {hm(PS["dia"]["media"])} de día y {hm(PS["noche"]["media"])} de noche. En rojo lo que pasa de 5 horas o le saca 45 minutos o más al otro turno: el viernes la noche tardó 5 h 17 y el lunes el día, 5 h 35. El miércoles 9 va hasta las 12 h, por eso no tiene turno noche.')

# ---------------- tr-vuelta: Celda 16 y Silos por separado ----------------
VO = J('vuelta-origen.json')
def partes_de(o):
    t = o['tramos']; pa = o['puertoAbierto']
    return [(t['ingreso'], GL, True, 'Entrada'), (t['espera'], RO, False, 'Espera para cargar'), (t['carga'], NA, True, 'Carga'),
            (t['pesada'] + t['acal'] + t['calsal'], GM, False, 'Pesar, calar y salir'), (t['ida'], GR, True, 'Ida'), (pa['fila'], VM, False, 'Espera en el puerto'), (pa['descarga'], VI, False, 'Descarga')]
VTOT = {g: sum(p[0] for p in partes_de(VO[g])) for g in ('c16', 'silos')}
K = 1180 / max(VTOT.values())
def fila_vo(g, nom, i):
    o = VO[g]; pz = partes_de(o)
    bar = ''.join(f'<div class="seg{" cl" if cl else ""}" style="width:{round(m * K)}px; height:96px; background:{c}"><p style="font-size:{36 if m >= 60 else 28}px">{hm(m) if m * K >= 28 else ""}</p></div>' for m, c, cl, _ in pz if m > 0)
    return f'''<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:28px">
<div style="width:250px; display:flex; flex-direction:column; gap:2px"><p style="font-size:38px; font-weight:600; color:{NAO}">{nom}</p><p style="font-size:26px; color:{BO}">{mil(o["n"])} viajes</p></div>
<div class="barra">{bar}</div>
<p style="font-size:52px; font-weight:600; color:{TX}">{hm(VTOT[g])}</p>
</div>'''
dif_esp = VO['c16']['tramos']['espera'] - VO['silos']['tramos']['espera']
def tj2(r, rot, a, b, cls, cc):
    lin = lambda n, v: f'<div style="display:flex; flex-direction:row; justify-content:space-between; align-items:baseline"><p style="font-size:26px; color:{BO}">{n}</p><p class="cifra {cc}" style="font-size:56px{"; color:#14281E" if cls == "gris" else ""}">{v}</p></div>'
    return f'<div class="tarjeta {cls} entra" style="--i:{r}"><p class="rotulo">{rot}</p>{lin("Celda 16", a)}{lin("Silos", b)}</div>'
c, s_ = VO['c16'], VO['silos']
sec('tr-vuelta', cab(f'La Celda 16 espera {dif_esp} minutos más que los silos')
    + '<div style="margin-top:20px">' + ley(((GL, 'Entrada'), (RO, 'Espera para cargar'), (NA, 'Carga'), (GM, 'Pesar, calar y salir'), (GR, 'Ida'), (VM, 'Espera en el puerto'), (VI, 'Descarga'))) + '</div>'
    + '<div style="display:flex; flex-direction:column; gap:30px; margin-top:30px">' + fila_vo('c16', 'Celda 16', 0) + fila_vo('silos', 'Silos', 1) + '</div>'
    + '<div class="fila" style="margin-top:40px">'
    + tj2(2, 'Espera para cargar', hmm(c['tramos']['espera']), hmm(s_['tramos']['espera']), 'alerta', 'roja')
    + tj2(3, 'Espera en el puerto', hmm(c['puertoAbierto']['fila']), hmm(s_['puertoAbierto']['fila']), 'puerto', 'lila')
    + tj2(4, 'Descarga en el puerto', hmm(c['puertoAbierto']['descarga']), hmm(s_['puertoAbierto']['descarga']), 'puerto', 'lila')
    + tj2(5, 'Vuelta completa', hm(VTOT['c16']), hm(VTOT['silos']), 'gris', '') + '</div>',
    f'La vuelta de un camión del transile, tramo por tramo, separada según dónde cargó: la Celda 16 ({mil(c["n"])} cargas, {round(100 * c["n"] / (c["n"] + s_["n"]))} %) o los silos ({s_["n"]} cargas, casi todas Kepler 1 y {s_["depositos"].get("CHIEF 4", 0)} de Chief 4). '
    f'Celda 16: entra y va a la tara en {c["tramos"]["ingreso"]} minutos, espera para cargar {hmm(c["tramos"]["espera"])} (mediana {hmm(c["esperaMediana"])}), carga en 11 (estimado: la cámara de la Celda 16 leyó {c["conCamaraCarga"]} de {c["n"]} cargas, así que la espera se mide de la tara a Playa 3 y se le restan 11), pesa, cala y sale en {c["tramos"]["pesada"] + c["tramos"]["acal"] + c["tramos"]["calsal"]}, va al puerto en {c["tramos"]["ida"]} y en el puerto está {c["puertoAbierto"]["fila"]} esperando y {c["puertoAbierto"]["descarga"]} descargando: {hm(VTOT["c16"])}, sobre {c["completos"]} viajes con todas las lecturas. '
    f'Silos: entrada {s_["tramos"]["ingreso"]}, espera para cargar {hmm(s_["tramos"]["espera"])} (mediana {hmm(s_["esperaMediana"])}), de la tara a la cámara del volcable de Kepler (incluye la fila en Playa 3); la carga son {s_["tramos"]["carga"]} minutos medidos de esa cámara a la balanza de egreso, así que incluye ir a pesar; después cala y sale en {s_["tramos"]["acal"] + s_["tramos"]["calsal"]}, va al puerto en {s_["tramos"]["ida"]} y en el puerto está {s_["puertoAbierto"]["fila"]} esperando y {s_["puertoAbierto"]["descarga"]} descargando: {hm(VTOT["silos"])}, sobre {s_["completos"]} viajes con todas las lecturas. '
    f'La diferencia está en la espera para cargar: {dif_esp} minutos más en la Celda 16. La semana pasada (todo junto) la espera fue 1 h 55 y la vuelta 4 h 20. El puerto sale de la hora del peso bruto del SGC; la balanza de ingreso del puerto no tiene cámara desde el 26/11.')

# ---------------- tr-dias ----------------
TD = X['trDias']; K = 3.9; info = {}
for d in DIAS:
    g = lambda k: TD[d][k]['media'] if TD[d].get(k) else 0
    pz = [(g('ingreso'), GL, True), (g('espera'), RO, False), (g('carga'), NA, True), (g('pesada') + g('acal') + g('calsal'), GM, False), (g('ida'), GR, True), (g('puerto'), VI, False)]
    info[d] = (pz, sum(x[0] for x in pz), TR['porDia'][d][0])
best = max(LLENOS, key=lambda d: info[d][2] / info[d][1])
rows = []
for i, d in enumerate(DIAS):
    pz, tot, nv = info[d]; b = d == best
    bar = ''.join(seg(m * K, c, hm(m) if m * K >= 40 else '', cl) for m, c, cl in pz)
    st_ = 'background:#E4F1E8; border:3px solid #0B5638;' if b else 'border:3px solid transparent;'
    rows.append(f'''<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:20px; padding:6px 14px; border-radius:12px; {st_}">
<p style="width:110px; font-size:28px; font-weight:600; color:{GD if b else TX}">{DL[d]}</p>
<p style="width:150px; font-size:26px; color:{GD if b else BO}; {"font-weight:600;" if b else ""}">{nv} viajes</p>
<div class="barra">{bar}</div>
<p style="font-size:36px; font-weight:600; color:{GD if b else TX}">{hm(tot)}</p>
</div>''')
ESP = {d: info[d][0][1][0] for d in DIAS}
sec('tr-dias', cab(f'El día más eficiente fue el {DLL[best].split()[0]}, {info[best][2]} viajes en {hm(info[best][1])}')
    + ley(((GL, 'Entrada'), (RO, 'Espera para cargar'), (NA, 'Carga'), (GM, 'Pesar, calar y salir'), (GR, 'Ida'), (VI, 'Puerto')))
    + '<div style="display:flex; flex-direction:column; gap:8px; margin-top:8px">' + '\n'.join(rows) + '</div>' + nota_mie,
    f'La semana del transile día por día: cuántos viajes salieron y cuánto duró la vuelta, partida en tramos. El día más eficiente fue el {DLL[best]}: {info[best][2]} viajes con vueltas de {hm(info[best][1])}. Ese día la Celda 16 cargó {N["cargas"]["porDia"]["2026-12-08"]["silos"].get("CELDA 16N", 0)} camiones, casi el doble de un día normal, y Kepler 1 sumó {sum(v for k, v in N["cargas"]["porDia"]["2026-12-08"]["silos"].items() if k.startswith("KEPLER"))}: la espera para cargar (el tramo rojo) bajó a {hmm(ESP[best])}. Los días más lentos fueron el viernes 4 ({hm(info["2026-12-04"][1])}) y el lunes 7 ({hm(info["2026-12-07"][1])}), con la espera para cargar en {hm(ESP["2026-12-04"])} y {hm(ESP["2026-12-07"])}. Tramos: media por día de cada tramo; carga estimada en 11 minutos; puerto = de la entrada a la salida del puerto. Día operativo de 22 a 22 h. El miércoles 9 va hasta las 12 h.')

# ---------------- tr-ritmo: carga por hora (Celda 16 + Kepler 1) ----------------
RT = {}
for h_, c16, ot in X['ritmo']: RT[h_[:13]] = (c16, ot)
cal_dias = DIAS; hora = lambda d, h: RT.get(f'{d}T{h:02d}', (0, 0))
PROM = sum(sum(hora(d, h)) for d in DIAS for h in range(12 if d == '2026-12-09' else 24)) / (24 * len(LLENOS) + 12)
vmax = max(sum(v) for v in RT.values()); YM = 5 * -(-vmax // 5); PX = 395 / 24; HH = 190
def panel(ds):
    w = round(len(ds) * 395); svg = f'<svg viewBox="0 0 {w} 234" width="{w}" height="234" aria-hidden="true"><line x1="0" x2="{w}" y1="224" y2="224" stroke="#4A5D52" stroke-width="2"/>'
    for k in range(1, YM // 5 + 1): y = 224 - k * 5 / YM * HH; svg += f'<line x1="0" x2="{w}" y1="{y:.0f}" y2="{y:.0f}" stroke="#D3E2D7" stroke-width="1"/>'
    pts = []; lab = ''
    for j, d in enumerate(ds):
        last = 12 if d == '2026-12-09' else 24
        for h in range(last): pts.append((j * 395 + (h + 0.5) * PX, sum(hora(d, h)), h))
    for (x0, v0, h0), (x1, v1, h1) in zip(pts, pts[1:]):
        if x1 - x0 > PX + 1: continue
        c = NA if 7 <= h0 < 19 else VI; o = 0.55 if c == NA else 0.45
        svg += f'<polygon points="{x0:.1f},224 {x0:.1f},{224 - v0 / YM * HH:.1f} {x1:.1f},{224 - v1 / YM * HH:.1f} {x1:.1f},224" fill="{c}" fill-opacity="{o}"/>'
    svg += '<polyline fill="none" stroke="#14281E" stroke-width="2.5" stroke-linejoin="round" points="' + ' '.join(f'{x:.1f},{224 - v / YM * HH:.1f}' for x, v, h in pts) + '"/>'
    for j, d in enumerate(ds):
        svg += f'<line x1="{j * 395}" x2="{j * 395}" y1="20" y2="234" stroke="#14281E" stroke-width="3"/>'
        dp = [p for p in pts if j * 395 <= p[0] < (j + 1) * 395]; mx = max(dp, key=lambda p: p[1])
        svg += f'<circle cx="{mx[0]:.1f}" cy="{224 - mx[1] / YM * HH:.1f}" r="9" fill="#B83A26" stroke="#F5F8F4" stroke-width="3"/>'
        lab += f'<p style="position:absolute; left:{mx[0] - 70:.0f}px; top:{224 - mx[1] / YM * HH - 40:.0f}px; width:140px; font-size:24px; font-weight:700; color:#B83A26; text-align:center">{mx[1]}</p>'
    yp = 224 - PROM / YM * HH; svg += f'<line x1="0" x2="{w}" y1="{yp:.1f}" y2="{yp:.1f}" stroke="#B83A26" stroke-width="3" stroke-dasharray="12 8"/>'
    svg += '</svg>'
    yax = '<div style="width:56px; height:224px; position:relative"><div style="position:absolute; left:0px; top:' + str(round(224 - HH - 14)) + 'px; width:48px; height:' + str(HH + 28) + 'px; display:flex; flex-direction:column; justify-content:space-between">' + ''.join(f'<p style="font-size:22px; line-height:28px; color:#4A5D52; text-align:right">{v}</p>' for v in range(YM, -1, -5)) + '</div></div>'
    xs = ''.join(f'<p style="width:{PX * 6:.1f}px; font-size:20px; color:#4A5D52">{h} h</p>' for d in ds for h in (0, 6, 12, 18))
    nm = ''.join(f'<p style="width:395px; font-size:26px; font-weight:600; color:#14281E; text-align:center">{DL[d]} · {sum(sum(hora(d, h)) for h in range(24))} cargas</p>' for d in ds)
    return (f'<div style="display:flex; flex-direction:row">{yax}<div style="position:relative; width:{w}px; height:234px">{svg}{lab}</div></div>'
            f'<div style="display:flex; flex-direction:row; width:{w}px; margin-left:56px">{xs}</div><div style="display:flex; flex-direction:row; width:{w}px; margin-left:56px">{nm}</div>')
kep = sum(ot for _, c16, ot in X['ritmo']); porh = ', '.join(f'{DLL[d]} {sum(sum(hora(d, h)) for h in range(24)) / 24:.0f}'.replace('.', ',') for d in LLENOS); c16t = sum(c16 for _, c16, ot in X['ritmo'])
sec('tr-ritmo', cab('Carga por hora: Celda 16 y Kepler 1')
    + '<div style="display:flex; flex-direction:row; gap:32px; align-items:center">'
    + f'<div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:22px; height:22px; background:{NA}; border-radius:4px"></div><p style="font-size:24px; color:#4A5D52">Turno día (7 a 19 h)</p></div>'
    + f'<div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:22px; height:22px; background:{VI}; opacity:0.6; border-radius:4px"></div><p style="font-size:24px; color:#4A5D52">Turno noche (19 a 7 h)</p></div>'
    + '<p style="font-size:24px; color:#B83A26">● pico del día · hora</p>'
    + f'<div style="display:flex; flex-direction:row; gap:10px; align-items:center"><svg width="44" height="6" aria-hidden="true"><line x1="0" x2="44" y1="3" y2="3" stroke="#B83A26" stroke-width="3" stroke-dasharray="12 8"/></svg><p style="font-size:24px; color:#B83A26">promedio: {round(PROM)} cargas por hora</p></div></div>'
    + '<div style="display:flex; flex-direction:column; gap:4px">' + panel(DIAS[:3]) + panel(DIAS[3:]) + '</div>' + nota_mie,
    f'El ritmo de carga del transile en Ricardone, hora por hora: arriba de viernes a domingo, abajo de lunes a miércoles, en la misma escala. Área amarilla = turno día (7 a 19 h), violeta = turno noche; las líneas negras separan los días a las 0 h y el total de cada día es de 0 a 24 h. A diferencia de la semana pasada, cargan dos bocas: la Celda 16 ({c16t} cargas) y Kepler 1 ({kep}). Por hora: {porh}. La línea punteada es el promedio de toda la semana: {round(PROM)} cargas por hora (sobre las {24 * len(LLENOS) + 12} horas de viernes 4 a miércoles 9 a las 12 h). El martes 8 se cargó a otro ritmo, unas 12 a 13 por hora todo el día, y por eso ese día salieron 305 viajes. Hora de cada carga = hora del peso bruto en la balanza de Ricardone (SGC), o la de cierre si no hay bruto. El miércoles 9 va hasta las 12 h.')

# ---------------- tr-reparto ----------------
RP = X['reparto']
cuatro = {d: sum(v for k, v in RP[d]['hist'].items() if int(k) >= 4) for d in DIAS}; bd = max(LLENOS, key=lambda d: cuatro[d])
CW = 128
hdr = '<div style="display:flex; flex-direction:row; gap:10px; align-items:flex-end"><p style="width:190px"></p>' + ''.join(f'<p style="width:{CW}px; font-size:24px; color:#4A5D52; text-align:center">{k if k < 8 else "8+"}<br><span style="font-size:18px">{"viaje" if k == 1 else "viajes"}</span></p>' for k in range(1, 9)) + '<p style="width:150px; font-size:24px; color:#4A5D52; text-align:center">Promedio<br><span style="font-size:18px">viajes</span></p></div>'
rows = []
for i, d in enumerate(DIAS):
    b = d == bd; cells = ''; H = RP[d]['hist']; tot_d = sum(H[str(k)] for k in range(1, 9))
    pc = {k: int(100 * H[str(k)] / tot_d + 0.5) for k in range(1, 9)}; pmx = max(pc.values())
    for k in range(1, 9):
        p = pc[k]
        if not H[str(k)]:
            cells += f'<div style="width:{CW}px; height:60px; display:flex; align-items:center; justify-content:center"><div style="width:22px; height:3px; background:#D3E2D7; border-radius:2px"></div></div>'
        elif p == pmx:
            cells += f'<div style="width:{CW}px; height:60px; display:flex; align-items:center; justify-content:center; background:#0B5638; border-radius:10px; box-shadow:0 4px 10px rgba(11,86,56,0.25)"><p style="font-size:32px; font-weight:700; color:#FFFFFF">{p} %</p></div>'
        else:
            a = 0.08 + 0.42 * p / pmx
            cells += f'<div style="width:{CW}px; height:60px; display:flex; align-items:center; justify-content:center; background:rgba(58,143,99,{a:.2f}); border-radius:10px"><p style="font-size:28px; font-weight:600; color:#14281E">{p} %</p></div>'
    prom = int(RP[d]['media'] + 0.5)
    rows.append(f'<div class="entra" style="--i:{i}; display:flex; flex-direction:row; gap:10px; align-items:center; padding:4px 0; border-radius:14px;{" background:#E4F1E8; outline:3px solid #0B5638;" if b else ""}">'
                f'<div style="width:190px; padding-left:16px; display:flex; flex-direction:column"><p style="font-size:30px; font-weight:700; color:{GD if b else TX}">{DL[d]}</p><p style="font-size:20px; color:#4A5D52">{tot_d} camiones</p></div>{cells}'
                f'<div style="width:150px; display:flex; justify-content:center"><div style="width:60px; height:60px; border-radius:30px; display:flex; align-items:center; justify-content:center; background:{GD if b else "#FFFFFF"}; border:3px solid {GD if b else "#B7C3BB"}"><p style="font-size:34px; font-weight:700; color:{"#FFFFFF" if b else TX}">{prom}</p></div></div></div>')
sec('tr-reparto', cab(f'El {DLL[bd].split()[0]} {cuatro[bd]} camiones hicieron 4 viajes o más')
    + '<div style="display:flex; flex-direction:row; gap:28px; align-items:center"><p style="font-size:26px; color:#4A5D52">Porcentaje de camiones del día según cuántos viajes hicieron</p>'
    + '<div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:22px; height:22px; background:#0B5638; border-radius:5px"></div><p style="font-size:22px; color:#4A5D52">lo más frecuente del día</p></div></div>'
    + '<div style="display:flex; flex-direction:column; gap:6px; margin-top:0px">' + hdr + '\n'.join(rows) + '</div>' + nota_mie,
    f'Cuántos viajes hizo cada camión en el día, como porcentaje de los camiones que trabajaron ese día (la cantidad de camiones está debajo de cada día). El verde oscuro marca lo más frecuente de cada día. La semana pasada lo normal era 2 o 3 viajes por camión. Esta semana subió: el promedio va de {min(int(RP[d]["media"] + 0.5) for d in LLENOS)} a {max(int(RP[d]["media"] + 0.5) for d in LLENOS)} viajes por camión, porque muchos camiones trabajan los dos turnos. El {DLL[bd]} fue el máximo: {cuatro[bd]} de {RP[bd]["camiones"]} camiones hicieron 4 viajes o más y 14 hicieron 7 u 8; es el día en que la Celda 16 cargó el doble y salieron {RP[bd]["viajes"]} viajes. Viajes = cartas de porte de soja de los silos de Ricardone al puerto, por día operativo (de 22 a 22 h) de la salida de la carta; camión = patente del chasis; porcentajes y promedio redondeados a entero. {N["choferes"]["camionesUnChofer"]} de los {TR["camiones"]} camiones tuvieron un solo chofer declarado en la semana. El miércoles 9 va hasta las 12 h.')

# ---------------- tr-calada ----------------
TCd = X['trCalada']; CAL = ['RicCal03', 'RicCal04', 'RicCal05', 'RicCal06']; CN = ['Calle 3', 'Calle 4', 'Calle 5', 'Calle 6']
mxv = max(v for d in DIAS for v in TCd[d]['calles'].values())
hdr = '<div style="display:flex; flex-direction:row; align-items:center; gap:10px"><p style="width:130px"></p>' + ''.join(f'<p style="width:230px; font-size:26px; font-weight:600; color:#4A5D52; text-align:center">{n}</p>' for n in CN) + '<p style="width:230px; font-size:26px; font-weight:600; color:#9A5B0C; text-align:center">Total del día</p></div>'
rows = []
for i, d in enumerate(DIAS):
    x = TCd[d]; cells = ''
    for c in CAL:
        v = x['calles'].get(c, 0)
        cells += (f'<div style="width:230px; height:66px; display:flex; flex-direction:column; align-items:center; justify-content:center; background:rgba(227,163,63,{0.15 + 0.7 * v / mxv:.2f}); border-radius:8px"><p style="font-size:32px; font-weight:600; line-height:1.05; color:#14281E">{v}</p><p style="font-size:22px; color:#4A5D52">{round(v / x["horas"][c])} por hora</p></div>' if v >= 3 else
                  f'<div style="width:230px; height:66px; display:flex; align-items:center; justify-content:center"><p style="font-size:30px; color:#B7C3BB">{v or "–"}</p></div>')
    tt = sum(x['calles'].values())
    rows.append(f'<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:10px">\n<p style="width:130px; font-size:28px; font-weight:600; color:#14281E">{DL[d]}</p>\n{cells}\n<div style="width:230px; display:flex; flex-direction:column; align-items:center"><p style="font-size:34px; font-weight:700; line-height:1.05; color:#9A5B0C">{tt}</p><p style="font-size:22px; color:#9A5B0C">{round(tt / x["horasDia"])} por hora</p></div>\n</div>')
tl = sum(sum(TCd[d]['calles'].values()) for d in DIAS); c6 = sum(TCd[d]['calles'].get('RicCal06', 0) for d in DIAS); c4 = sum(TCd[d]['calles'].get('RicCal04', 0) for d in DIAS)
sec('tr-calada', cab('Camiones de transile calados según su calle')
    + '<div style="display:flex; flex-direction:column; gap:8px; margin-top:8px">' + hdr + '\n'.join(rows) + '</div>' + nota_mie,
    f'El transile en la calada, día por día y calle por calle. El viernes y el sábado caló sobre todo por la calle 6 (59 y 90), que no comparte con las descargas. Desde el domingo pasó a la calle 4 y a la 3, las mismas que usan las descargas: el martes 8, 140 por la 4. En la semana, {c4} por la calle 4 y {c6} por la 6. El ritmo es cuántos camiones del transile caló esa calle por hora, en las horas en que caló transile; el total va de 5 a 8 por hora. Son los {tl} viajes del transile que tienen la lectura de la cámara de la calada (de {mil(TR["cartas"])} cartas): los demás no tienen calle asignada, por eso el total es menor que los viajes del día. Día operativo de 22 a 22 h, el de la lectura en la calada. El miércoles 9 va hasta las 12 h.')

# ---------------- resumen-planta (sin título, como el PDF) ----------------
def barras(vals, c1, c2):
    m = max(vals) or 1; im = vals.index(max(vals)); out = '<div style="display:flex; flex-direction:row; gap:14px; align-items:flex-end; height:220px">'
    for k, v in enumerate(vals):
        out += f'<div style="width:44px; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; gap:6px; height:220px"><p style="font-size:20px; color:#4A5D52">{v}</p><div style="width:40px; height:{max(3, round(v / m * 170))}px; background:{c2 if k == im else c1 if v else "#D3E2D7"}; border-radius:4px 4px 0 0"></div></div>'
    return out + '</div><div style="display:flex; flex-direction:row; gap:14px">' + ''.join(f'<p style="width:44px; font-size:22px; color:#4A5D52; text-align:center">{INI[d]}</p>' for d in DIAS) + '</div>'
def card(i, c, tit, n, u, l1, l2, vals, c1):
    return f'''<div class="tarjeta entra" style="--i:{i}; border-left-color:{c}; gap:12px; padding:28px 32px">
<p style="font-size:28px; font-weight:600; color:{c}">{tit}</p>
<div style="display:flex; flex-direction:row; align-items:baseline; gap:12px"><p style="font-size:96px; font-weight:600; line-height:1; color:{c}">{n}</p><p style="font-size:30px; color:#4A5D52">{u}</p></div>
<p style="font-size:28px; font-weight:600; color:#14281E">{l1}</p>
<p style="font-size:26px; color:#4A5D52">{l2}</p>
{barras(vals, c1, c)}
</div>'''
op = OT['productos']; otd = [sum(p['porDia'].get(d, 0) for p in op) for d in DIAS]
lqd = [sum(sum(s.values()) for s in LQ['porDia'][d].values()) for d in DIAS]
lqT = sum(sum(LQ['porDia'][d]['TERMINAL_EMBARQUE'].values()) for d in DIAS); lqR = sum(sum(LQ['porDia'][d]['RICARDONE'].values()) for d in DIAS)
sec('resumen-planta', '<div class="fila" style="margin-top:16px; align-items:stretch">'
    + card(0, GD, 'Soja · R7', mil(R7V), 'viajes', f'{hm(r7_tot)} puerta a puerta', 'Descargas de soja al puerto', [R7D[d] for d in DIAS], GM)
    + card(1, '#8A3B12', 'Otros granos', sum(otd), 'camiones', ' · '.join(f'{p["nombre"]} {hm(p["totalMedia"])}' for p in op), 'A los silos de Ricardone', otd, '#C77A52')
    + card(2, '#1F4E7A', 'Líquidos', sum(lqd), 'movimientos', f'Terminal {lqT} · Ricardone {lqR}', 'Aceites, glicerina, borras e insumos', lqd, '#3F7FB5') + '</div>' + nota_mie,
    f'Qué entró a la planta en la semana, cuándo y cuánto tardó. Soja de las descargas (R7): {R7V} viajes, {hm(r7_tot)} puerta a puerta; el viernes y el sábado fueron los días con más viajes (212 y 210). Otros granos a los silos de Ricardone: {sum(otd)} camiones, ' + ', '.join(f'{p["nombre"].lower()} {p["viajes"]} ({hm(p["totalMedia"])} puerta a puerta)' for p in op) + f'. Líquidos: {sum(lqd)} movimientos, {lqT} en la terminal y {lqR} en Ricardone; el lunes 7 fue el día con más (14). Barras = cantidad por día operativo, de viernes a miércoles (el miércoles 9 hasta las 12 h). Soja por cartas de porte; otros granos y líquidos del SGC. El transile de soja va aparte, en su sección.')

# ---------------- viaje ----------------
K = 4.31
def vbar(x, h=72, fs=28, op=1):
    pz = [(x['ingreso'], GL, True), (x['playa1'], GD, False), (x['salida'], GM, False), (x['inter'], GR, True), (x['playaOsl'], VI, False), (x['descarga'], VM, False), (x['egreso'], VL, True)]
    return f'<div class="barra" style="opacity:{op}">' + ''.join(f'<div class="seg{" cl" if cl else ""}" style="width:{round(m * K)}px; height:{h}px; background:{c}"><p style="font-size:{fs}px">{hm(m)}</p></div>' for m, c, cl in pz) + '</div>'
dP1 = P['playa1'] - ANT['playa1']; dPt = (P['playaOsl'] + P['descarga']) - (ANT['playaOsl'] + ANT['descarga']); dCs = P['salida'] - ANT['salida']
dRs = (P['ingreso'] + P['inter'] + P['egreso']) - (ANT['ingreso'] + ANT['inter'] + ANT['egreso'])
w = lambda m: round(m * K)
lbl = (f'<p style="width:260px"></p><p style="width:{w(P["ingreso"])}px"></p><p style="width:{w(P["playa1"])}px; font-size:24px; color:#4A5D52; text-align:center">Playa 1 (pre-ingreso → calada)</p>'
       f'<p style="width:{w(P["salida"]) + 30}px; font-size:24px; color:#4A5D52; text-align:center">Calada → salida</p><p style="width:{w(P["inter"]) - 30}px"></p>'
       f'<p style="width:{w(P["playaOsl"]) + 40}px; font-size:24px; color:#4A5D52; text-align:center">Fila en el puerto</p><p style="width:{w(P["descarga"]) + 20}px; font-size:24px; color:#4A5D52; text-align:center">Descarga</p>')
ct = lambda i, cls, rot, v, cc: f'<div class="tarjeta {cls} entra" style="--i:{i}"><p class="rotulo">{rot}</p><p class="cifra {cc}" style="font-size:80px{"; color:#4A5D52" if cls == "gris" else ""}">{dmin(v) if v else "0"}</p></div>'
sec('viaje', cab(f'{hm(r7_tot)}, {ant_tot - r7_tot} min menos que la semana pasada')
    + '<div style="display:flex; flex-direction:column; gap:14px">'
    + f'<div class="entra" style="--i:0; display:flex; flex-direction:row; align-items:center; gap:24px"><p style="width:236px; font-size:22px; line-height:1.25; color:#8A968F">Semana pasada<br>{hm(ant_tot)}</p>{vbar(ANT, 40, 20, 0.35)}</div>'
    + f'<div class="entra" style="--i:1; display:flex; flex-direction:row; align-items:center; gap:24px"><p style="width:236px; font-size:30px; line-height:1.15; font-weight:600; color:#0B5638">Esta semana<br><span style="font-size:52px">{hm(r7_tot)}</span></p>{vbar(P, 110, 38)}</div>'
    + f'<div style="display:flex; flex-direction:row">{lbl}</div></div>'
    + '<div class="fila" style="margin-top:48px">' + ct(2, '', 'Playa 1', dP1, '') + ct(3, 'puerto', 'Puerto', dPt, 'lila') + ct(4, '', 'Calada → salida', dCs, '') + ct(5, 'gris', 'Ingreso, traslado y egreso', dRs, '') + '</div>',
    f'Ahora las descargas, el circuito común. El camión de descarga tardó {hm(r7_tot)} de la puerta de Ricardone a la salida del puerto, {ant_tot - r7_tot} minutos menos que la semana pasada, con menos viajes ({R7V} en seis días, el último hasta las 12 h, contra 1.338 en siete). Ninguno de estos viajes es del transile: revisado carta por carta y patente por patente. El viaje partido en tramos: verde es Ricardone, gris el traslado, violeta el puerto (oscuro la fila hasta la balanza, medio la descarga, claro la salida). Arriba la semana pasada, abajo esta, en la misma escala. La mejora está en las dos playas: Playa 1, la espera antes de la calada, bajó de {hm(ANT["playa1"])} a {hm(P["playa1"])} ({dP1} min), y en el puerto la fila bajó de {hm(ANT["playaOsl"])} a {P["playaOsl"]} min ({dPt} con la descarga). La calada hasta la salida quedó igual. Tramos = media de {P["n"]} viajes con todas las lecturas. La balanza de ingreso del puerto no tiene cámara desde el 26/11; la hora del pesaje es la del peso bruto del SGC.')

# ---------------- tendencia ----------------
VAL = [338, 316, 383, 304, 445, 389, 421, 346, 368, 296, 379, 276, 334, 303, 267, 230, 245, 273, 257, 206, 277, 248, 286, r7_tot]
LAB = ['17/6', '24/6', '8/7', '15/7', '24/7', '30/7', '7/8', '13/8', '21/8', '28/8', '4/9', '11/9', '18/9', '25/9', '4/10', '11/10', '22/10', '29/10', '5/11', '12/11', '19/11', '26/11', '3/12', '9/12']
n = len(VAL); med = round(st.mean(VAL)); xs = lambda i: 40 + i * (1584 / (n - 1)); ys = lambda v: 38.2 + (445 - v) * 1.2142
svg = f'<svg aria-label="Descargas, minutos puerta a puerta por semana desde el 17/6: esta semana {r7_tot}, promedio {med}" viewBox="0 0 1664 380" width="1664" height="380">'
svg += f'<line x1="0" x2="1664" y1="{ys(med):.1f}" y2="{ys(med):.1f}" stroke="#9AA8A0" stroke-width="3" stroke-dasharray="12 10"/>'
svg += '<polyline points="' + ' '.join(f'{xs(i):.0f},{ys(v):.1f}' for i, v in enumerate(VAL)) + '" fill="none" stroke="#0B5638" stroke-width="6" stroke-linejoin="round"/>'
svg += ''.join(f'<circle cx="{xs(i):.0f}" cy="{ys(v):.1f}" r="8" fill="#0B5638"/>' for i, v in enumerate(VAL[:-1]))
svg += f'<circle cx="{xs(n - 1):.0f}" cy="{ys(r7_tot):.1f}" r="16" fill="#F5F8F4" stroke="#0B5638" stroke-width="6"/></svg>'
imx, imn = VAL.index(max(VAL)), VAL.index(min(VAL))
labs = (f'<p style="position:absolute; left:1000px; top:{ys(med) - 45:.0f}px; width:400px; font-size:26px; color:#4A5D52">promedio desde junio: {hm(med)}</p>'
        f'<p style="position:absolute; left:{xs(n - 1) - 230:.0f}px; top:{ys(r7_tot) + 22:.0f}px; width:220px; font-size:40px; font-weight:700; color:#0B5638; text-align:right">{hm(r7_tot)}</p>'
        f'<p style="position:absolute; left:{xs(imx) - 70:.0f}px; top:-6px; width:140px; font-size:26px; font-weight:600; color:#4A5D52; text-align:center">{hm(VAL[imx])}</p>'
        f'<p style="position:absolute; left:{xs(imn) - 70:.0f}px; top:{ys(VAL[imn]) + 14:.0f}px; width:140px; font-size:26px; font-weight:600; color:#4A5D52; text-align:center">{hm(VAL[imn])}</p>')
xl = ''.join(f'<p style="position:absolute; left:{xs(i) - 50:.0f}px; top:392px; width:100px; font-size:24px; color:{GD if i == n - 1 else BO}; {"font-weight:700; " if i == n - 1 else ""}text-align:center">{LAB[i]}</p>' for i in range(n) if i % 4 == 0 or i == n - 1)
sec('tendencia', cab(f'Descargas: {hm(r7_tot)}, debajo del promedio')
    + f'<div style="display:flex; flex-direction:column; gap:10px; margin-top:24px"><div style="position:relative; width:1664px; height:430px">{svg}{labs}{xl}</div>'
    + '<p style="font-size:24px; color:#4A5D52">Tiempo puerta a puerta, por semana</p></div>',
    f'Para ponerlo en contexto: el tiempo puerta a puerta de las descargas, semana por semana desde junio. Esta semana, {hm(r7_tot)}: por debajo del promedio desde junio ({hm(med)}) y cerca del mejor valor ({hm(min(VAL))}, a mediados de noviembre). Veníamos de 4 h 46: bajamos {ant_tot - r7_tot} minutos, y en la lámina anterior se ve dónde (las dos playas). Ojo: la semana todavía no cerró (falta la tarde del miércoles y el jueves) y entraron menos viajes que la semana pasada.')

# ---------------- ds-dias ----------------
LS = R7['lista']; KK = ['ingreso', 'playa1', 'salida', 'inter', 'oslDesc', 'egreso']; K = 2.6; info = {}
for d in DIAS:
    cp = [x for x in LS if x['dia'] == d and all(x.get(k) is not None for k in KK)]
    mm = {k: st.mean(x[k] for x in cp) for k in KK}; info[d] = (mm, sum(mm.values()), R7D[d], len(cp))
best = max(LLENOS, key=lambda d: info[d][2] / info[d][1]); worst = max(LLENOS, key=lambda d: info[d][1])
rows = []
for i, d in enumerate(DIAS):
    mm, tot, nv, nc = info[d]; b = d == best
    pz = [(mm['ingreso'], GL, True), (mm['playa1'], GD, False), (mm['salida'], GM, False), (mm['inter'], GR, True), (mm['oslDesc'], VI, False), (mm['egreso'], VL, True)]
    bar = ''.join(seg(m * K, c, hm(m) if m * K >= 40 else '', cl) for m, c, cl in pz)
    st_ = 'background:#E4F1E8; border:3px solid #0B5638;' if b else 'border:3px solid transparent;'
    rows.append(f'''<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:20px; padding:6px 14px; border-radius:12px; {st_}">
<p style="width:110px; font-size:28px; font-weight:600; color:{GD if b else TX}">{DL[d]}</p>
<p style="width:150px; font-size:26px; color:{GD if b else BO}; {"font-weight:600;" if b else ""}">{nv} viajes</p>
<div class="barra">{bar}</div>
<p style="font-size:36px; font-weight:600; color:{GD if b else TX}">{hm(tot)}</p>
</div>''')
sec('ds-dias', cab(f'El día más eficiente fue el {DLL[best].split()[0]}, {info[best][2]} viajes en {hm(info[best][1])}')
    + ley(((GL, 'Entrada'), (GD, 'Playa 1'), (GM, 'Calada y salida'), (GR, 'Traslado'), (VI, 'Puerto hasta la volcable'), (VL, 'Salida del puerto')))
    + '<div style="display:flex; flex-direction:column; gap:8px; margin-top:8px">' + '\n'.join(rows) + '</div>' + nota_mie,
    f'Las descargas día por día: cuántos viajes entraron y cuánto tardó el camión de punta a punta, partido en tramos. El día más eficiente fue el {DLL[best]}: {info[best][2]} viajes en {hm(info[best][1])}, con Playa 1 en {hm(info[best][0]["playa1"])}. El más lento fue el {DLL[worst]}: {hm(info[worst][1])} con {info[worst][2]} viajes, y el tiempo se fue en el puerto ({hm(info[worst][0]["oslDesc"])} hasta la volcable). El lunes 7 tuvo la peor Playa 1 ({hm(info["2026-12-07"][0]["playa1"])}): se ve en la lámina siguiente. Tramos: media de cada día sobre los viajes con todas las lecturas, así que los tramos suman el total; puede diferir unos minutos del total de la semana. Día = día operativo (de 22 a 22 h) del ingreso a Ricardone. El miércoles 9 va hasta las 12 h: pocos viajes, todavía no es comparable.')

# ---------------- fila: el lunes 7 ----------------
FD = '2026-12-07'; F = X['fila'][FD]; p1, cl, ctr = F['p1'], F['cal'], F['calTr']
ym = 30; sx = 1664 / 24; sy = 280 / ym
svg = f'<svg aria-label="Lunes 7/12 por hora, solo descargas: camiones en Playa 1 (línea) y calados (barras)" viewBox="0 0 1664 280" width="1664" height="280">'
svg += f'<rect x="{10 * sx:.0f}" y="0" width="{3 * sx:.0f}" height="280" fill="#F6E3DF"/>'
for k in range(4): svg += f'<line x1="0" x2="1664" y1="{280 - k * 10 * sy:.1f}" y2="{280 - k * 10 * sy:.1f}" stroke="#D3E2D7" stroke-width="1"/>'
svg += '<polygon points="' + f'{0.5 * sx:.1f},280 ' + ' '.join(f'{(h + 0.5) * sx:.1f},{280 - v * sy:.1f}' for h, v in enumerate(p1)) + f' {23.5 * sx:.1f},280" fill="#B83A26" fill-opacity="0.08"/>'
for h, v in enumerate(cl): svg += f'<rect x="{(h + 0.5) * sx - 17:.1f}" y="{280 - max(v, 0.5) * sy:.1f}" width="34" height="{max(v, 0.5) * sy:.1f}" rx="4" fill="#0B5638"/>'
svg += '<polyline points="' + ' '.join(f'{(h + 0.5) * sx:.1f},{280 - v * sy:.1f}' for h, v in enumerate(p1)) + '" fill="none" stroke="#B83A26" stroke-width="5" stroke-linejoin="round"/>'
hp = p1.index(max(p1)); svg += f'<circle cx="{(hp + 0.5) * sx:.1f}" cy="{280 - p1[hp] * sy:.1f}" r="9" fill="#B83A26"/></svg>'
labs = (f'<p style="position:absolute; left:{10 * sx + 8:.0f}px; top:14px; width:220px; font-size:24px; font-weight:600; color:#B83A26">10 a 13 h: no se calan descargas</p>'
        f'<p style="position:absolute; left:{(hp + 0.5) * sx + 16:.0f}px; top:{280 - p1[hp] * sy - 30:.0f}px; width:300px; font-size:24px; font-weight:600; color:#B83A26">{p1[hp]} en fila a las {hp} h</p>')
xl = '<div style="display:flex; flex-direction:row">' + ''.join(f'<p style="width:208px; padding-left:16px; font-size:24px; color:#4A5D52">{h} h</p>' for h in range(0, 24, 3)) + '</div>'
tr1013 = sum(ctr[10:13]); p1d = info[FD][0]['playa1']
sec('fila', cab(f'Lunes 7: tres horas sin calar descargas, {p1[hp]} en fila')
    + '<div style="display:flex; flex-direction:column; gap:10px">'
    + '<div style="display:flex; flex-direction:row; gap:40px; align-items:center"><div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:36px; height:6px; background:#B83A26"></div><p style="font-size:24px; color:#4A5D52">En fila en Playa 1</p></div><div style="display:flex; flex-direction:row; gap:10px; align-items:center"><div style="width:20px; height:20px; background:#0B5638; border-radius:4px"></div><p style="font-size:24px; color:#4A5D52">Descargas caladas por hora</p></div></div>'
    + f'<div style="position:relative; width:1664px; height:280px">{svg}{labs}</div>{xl}</div>'
    + '<div class="fila">'
    + f'<div class="tarjeta alerta entra" style="--i:0"><p class="rotulo">De 10 a 13 h</p><p class="cifra roja">0 descargas</p></div>'
    + f'<div class="tarjeta entra" style="--i:1"><p class="rotulo">A las 14 h</p><p class="cifra">{cl[14]} caladas</p></div>'
    + f'<div class="tarjeta gris entra" style="--i:2"><p class="rotulo">Playa 1 ese día</p><p class="cifra" style="color:#14281E">{hm(p1d)}</p></div>'
    + '</div>',
    f'El lunes 7 fue el día con más espera en Playa 1 de la semana ({hm(p1d)} de media, contra {hm(P["playa1"])} de la semana). La línea roja es cuántos camiones de descarga esperaban en Playa 1 cada hora; las barras, cuántas descargas se calaron. Entre las 10 y las 13 la calada no caló ninguna descarga: en esas tres horas pasó solo transile ({tr1013} camiones) y algún otro grano. La fila subió de 3 a {p1[hp]} a las {hp} h. A las 14 se calaron {cl[14]} descargas de golpe y la fila bajó a {p1[15]}. Pregunta para el sector: ¿qué pasó en la calada entre las 10 y las 13? Solo descargas (R7); calados = primera lectura de la cámara de la calle de calada; en fila = camiones con lectura de pre-ingreso y todavía sin calar, en cada hora.')

# ---------------- calada por producto ----------------
cd_ = CP['calles']['sólida']; HC = X['horasCalada']; prods = ['Soja', 'Cártamo', 'Camelina', 'Girasol']
TOT = {d: sum(cd_[d].values()) for d in DIAS}; TP_ = {pn: sum(cd_[d].get(pn, 0) for d in DIAS) for pn in prods}; ALL = sum(TOT.values())
col = {'Soja': (11, 86, 56), 'Cártamo': (138, 59, 18), 'Camelina': (138, 59, 18), 'Girasol': (154, 91, 12), 'Total': (46, 27, 78)}
def ccell(v, pn, mx, ph):
    if not v: return '<div style="width:170px; height:76px; display:flex; flex-direction:column; align-items:center; justify-content:center; background:transparent; border-radius:8px"><p style="font-size:32px; font-weight:600; line-height:1.05; color:#14281E">–</p></div>'
    r, g, b = col[pn]
    return (f'<div style="width:170px; height:76px; display:flex; flex-direction:column; align-items:center; justify-content:center; background:rgba({r},{g},{b},{0.08 + 0.3 * v / mx:.2f}); border-radius:8px"><p style="font-size:32px; font-weight:600; line-height:1.05; color:#14281E">{v}</p>'
            + (f'<p style="font-size:22px; color:#4A5D52">{ph} por hora</p>' if ph else '') + '</div>')
hdr = '<div style="display:flex; flex-direction:row; align-items:center; gap:8px"><p style="width:180px"></p>' + ''.join(f'<p style="width:170px; font-size:26px; font-weight:600; color:#4A5D52; text-align:center">{DL[d]}</p>' for d in DIAS) + '<p style="width:150px; font-size:26px; font-weight:600; color:#4A5D52; text-align:right">Semana</p></div>'
rows = []
for i, pn in enumerate(prods + ['Total']):
    vals = [TOT[d] if pn == 'Total' else cd_[d].get(pn, 0) for d in DIAS]; mx = max(vals)
    cells = ''.join(ccell(v, pn, mx, round(v / HC[d]) if pn in ('Soja', 'Total') and HC.get(d) else None) for v, d in zip(vals, DIAS))
    rows.append(f'<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:8px"><p style="width:180px; font-size:28px; font-weight:600; color:#14281E">{pn}</p>{cells}<p style="width:150px; font-size:34px; font-weight:700; text-align:right; color:#14281E">{mil(sum(vals))}</p></div>')
pdia = round(st.mean(TOT[d] for d in LLENOS)); dmx = max(LLENOS, key=lambda d: TOT[d])
sec('calada', cab(f'Calada: {mil(ALL)} camiones, {pdia} por día; el {DLL[dmx].split()[0]}, {TOT[dmx]}')
    + '<div style="display:flex; flex-direction:column; gap:8px; margin-top:8px">' + hdr + '\n'.join(rows) + '</div>' + nota_mie,
    f'La actividad de la calada de Ricardone, por producto y por día. De viernes 4 a miércoles 9 a las 12 h calaron {mil(ALL)} camiones, unos {pdia} por día: {mil(TP_["Soja"])} de soja (descargas y transile), {TP_["Cártamo"]} de cártamo, {TP_["Camelina"]} de camelina y {TP_["Girasol"]} de girasol, que volvió a entrar el lunes y el martes después de semanas. El ritmo fue de 9 a 15 camiones por hora; el día con más fue el {DLL[dmx]}, con {TOT[dmx]} calados. Camión calado = viaje con carta de porte que tiene una lectura en una calle de grano de la calada (RicCal01 a 06); día operativo de 22 a 22 h; por hora = camiones del día dividido las horas en que hubo al menos un calado. El miércoles 9 va hasta las 12 h.')

# ---------------- volcables ----------------
VC = X['volcables']; VT = {v: sum(VC[d].get(v, 0) for d in DIAS) for v in ('V1', 'V2', 'V3', 'V4', 'V5')}; VTT = sum(VT.values())
vs = [v for v in sorted(VT, key=lambda v: -VT[v]) if VT[v] >= 5]; mx = max(VC[d].get(v, 0) for d in DIAS for v in vs)
rows = []
for i, v in enumerate(vs):
    cells = ''.join(f'<div style="width:170px; height:76px; display:flex; flex-direction:column; align-items:center; justify-content:center; background:{"rgba(46,27,78,%.2f)" % (0.04 + 0.3 * VC[d].get(v, 0) / mx) if VC[d].get(v, 0) else "transparent"}; border-radius:8px"><p style="font-size:32px; font-weight:600; line-height:1.05; color:#14281E">{VC[d].get(v, 0) or "–"}</p></div>' for d in DIAS)
    rows.append(f'<div class="entra" style="--i:{i}; display:flex; flex-direction:row; align-items:center; gap:8px">\n<p style="width:180px; font-size:28px; font-weight:600; color:#14281E">{v}</p>\n{cells}\n<div style="width:150px; display:flex; flex-direction:column; align-items:flex-end"><p style="font-size:34px; font-weight:700; line-height:1.05; color:#2E1B4E">{mil(VT[v])}</p><p style="font-size:22px; color:#4A5D52">{round(VT[v] / VTT * 100)} %</p></div>\n</div>')
tots = [sum(VC[d].values()) for d in DIAS]
rows.append(f'<div class="entra" style="--i:{len(vs)}; display:flex; flex-direction:row; align-items:center; gap:8px; border-top:2px solid #D3E2D7; padding-top:8px">\n<p style="width:180px; font-size:28px; font-weight:700; color:#14281E">Total</p>\n'
            + ''.join(f'<p style="width:170px; font-size:32px; font-weight:700; text-align:center; color:#14281E">{t}</p>' for t in tots) + f'\n<p style="width:150px; font-size:34px; font-weight:700; text-align:right; color:#14281E">{mil(VTT)}</p>\n</div>')
hdr = '<div style="display:flex; flex-direction:row; align-items:center; gap:8px"><p style="width:180px"></p>' + ''.join(f'<p style="width:170px; font-size:26px; font-weight:600; color:#4A5D52; text-align:center">{DL[d]}</p>' for d in DIAS) + '<p style="width:150px; font-size:26px; font-weight:600; color:#4A5D52; text-align:right">Semana</p></div>'
sec('volcables', cab(f'Volcables: la V3 recibió la mitad de las descargas')
    + '<div style="display:flex; flex-direction:column; gap:8px; margin-top:8px">' + hdr + '\n'.join(rows) + '</div>' + nota_mie,
    f'La actividad de cada volcable del puerto, por día. De viernes 4 a miércoles 9 a las 12 h hubo {mil(VTT)} descargas de soja (descargas de productores y transile). La V3, que abrió el martes pasado, fue la que más trabajó: {mil(VT["V3"])}, la mitad ({round(VT["V3"] / VTT * 100)} %), unas 160 a 200 por día. La V2 recibió {VT["V2"]} y la V5 {VT["V5"]}; el martes 8 la V5 subió a {VC["2026-12-08"].get("V5", 0)}. La V1 casi no se usó (solo el sábado, {VC["2026-12-05"].get("V1", 0)}) y la V4 no tuvo descargas. Descargas contadas por cartas de porte con destino al puerto y ubicadas con las cámaras de las volcables; si la cámara no leyó al camión, la volcable que estaba descargando ese producto mientras el camión estaba en el puerto. Día operativo de 22 a 22 h.')
print('ok', len(order), 'láminas; best tr', best, '| fila', FD, max(p1), '| calada', ALL, pdia, dmx, '| volc', VT, '| liq', sum(lqd), lqT, lqR, '| otros', sum(otd))
