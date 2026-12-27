"""Rearma los recorridos: routes.geojson, extra.geojson (líneas de esquí y aproximaciones) y route-stats.json.

Fuente: senderos de OpenStreetMap (ODbL), eligiendo entre variantes la que tiene trazas GPS públicas a menos de 25 m.
No usa tracks de Wikiloc: son de sus autores y sus condiciones no permiten el uso comercial.
Uso: python tools/rutas.py <carpeta de trabajo>   (ahí guarda lo que baja; borrarla para actualizar)
Después: python build.py
"""
import concurrent.futures as cf, heapq, io, json, math, pathlib, re, sys, time, urllib.parse, urllib.request
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = pathlib.Path(sys.argv[1]); W.mkdir(parents=True, exist_ok=True)
K = 111320; KX = K * math.cos(math.radians(-49.3)); XY = np.array([KX, K])

def get(url, data=None):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(url, data=data, headers={'User-Agent': 'trail-check/1.0'}), timeout=90).read()
        except Exception as e: err = e; time.sleep(3)
    raise err

# ---------- OpenStreetMap: caminos y trazas GPS ----------
def caminos():
    f = W/'caminos.json'
    if not f.exists():
        q = '[out:json][timeout:80];(way["highway"~"path|footway|track|steps|bridleway"](-49.50,-73.35,-48.98,-72.75);way["highway"](-49.42,-72.97,-49.20,-72.83););out geom tags;'
        f.write_bytes(get('https://overpass-api.de/api/interpreter', urllib.parse.urlencode({'data': q}).encode()))
    return json.loads(f.read_bytes())['elements']
CAJAS = ['-73.30,-49.45,-73.08,-49.05', '-73.08,-49.45,-72.95,-49.29', '-73.08,-49.29,-72.95,-49.05', '-72.95,-49.45,-72.78,-49.29',
         '-72.95,-49.29,-72.78,-49.05', '-73.20,-49.56,-72.80,-49.45', '-73.05,-49.05,-72.78,-48.97']
def trazas(caja):
    f = W/f"gps{caja.replace(',', '_')}.txt"
    if not f.exists():
        pts = []
        for p in range(60):
            q = re.findall(r'lat="([-\d.]+)" lon="([-\d.]+)"', get(f'https://api.openstreetmap.org/api/0.6/trackpoints?bbox={caja}&page={p}').decode('utf8', 'replace'))
            pts += q
            if len(q) < 5000: break
        f.write_text('\n'.join(f'{x} {y}' for y, x in pts))
    return np.loadtxt(f, ndmin=2).reshape(-1, 2)
with cf.ThreadPoolExecutor(3) as ex: GPS = cKDTree(np.vstack(list(ex.map(trazas, CAJAS))) * XY)

# ---------- red de senderos ----------
G = {}; segs = []
for e in caminos():
    t = e['tags']; f = 20 if t.get('access') in ('private', 'no') and t.get('foot') not in ('yes', 'designated', 'permissive') else 1 if t['highway'] in ('path', 'footway', 'steps', 'track', 'bridleway') else 1.6
    g = [(round(p['lon'], 7), round(p['lat'], 7)) for p in e['geometry']]
    segs += [(a, b, f) for a, b in zip(g, g[1:]) if a != b]
A = np.array([a for a, _, _ in segs]) * XY; B = np.array([b for _, b, _ in segs]) * XY
lejos = np.max([GPS.query(A * (1 - t) + B * t)[0] for t in (0, .5, 1)], axis=0)
for (a, b, f), l, d in zip(segs, np.hypot(*(B - A).T), lejos):
    w = l * f * (1 if d < 25 else 1.5); G.setdefault(a, []).append((b, w)); G.setdefault(b, []).append((a, w))
# Camino a Piedra del Fraile: la senda que muestran las trazas GPS y OpenStreetMap todavía no tiene
def atajo(a, b, salto=45):
    """Une dos nodos saltando de punto GPS en punto GPS (el salto largo cuesta más, así sigue la huella)."""
    C = GPS.data; lo, hi = np.minimum(a, b) * XY - 150, np.maximum(a, b) * XY + 150
    P = np.vstack([np.array([a, b]) * XY, C[((C > lo) & (C < hi)).all(1)]]); T = cKDTree(P); D = {0: 0}; Q = [(0, 0)]; V = {}
    while Q:
        d, u = heapq.heappop(Q)
        if u == 1: break
        if d > D[u]: continue
        for v in T.query_ball_point(P[u], salto):
            w = d + np.hypot(*(P[v] - P[u])) ** 1.5
            if w < D.get(v, 1e18): D[v] = w; V[v] = u; heapq.heappush(Q, (w, v))
    q = [1]
    while q[-1]: q.append(V[q[-1]])
    p = P[q[::-1]] / XY; return [tuple(round(float(x), 7) for x in c) for c in p]
def cerca(p): return min(G, key=lambda n: math.hypot(*((np.array(n) - p) * XY)))
g = atajo(cerca((-72.9480, -49.2352)), cerca((-72.9545, -49.2382)))
for a, b in zip(g, g[1:]):
    if a != b: w = math.hypot(*((np.array(a) - b) * XY)); G.setdefault(a, []).append((b, w)); G.setdefault(b, []).append((a, w))
NODOS = list(G); ND = cKDTree(np.array(NODOS) * XY)
def nodo(p):
    d, i = ND.query(np.array(p) * XY); assert d < 60, f'{p} está a {d:.0f} m de un sendero'; return NODOS[i]
def ruta(*via):
    out = []
    for a, b in zip(via, via[1:]):
        a, b = nodo(a), nodo(b); D = {a: 0}; Q = [(0, a)]; V = {}
        while Q:
            d, u = heapq.heappop(Q)
            if u == b: break
            if d > D[u]: continue
            for v, w in G[u]:
                if d + w < D.get(v, 1e18): D[v] = d + w; V[v] = u; heapq.heappush(Q, (d + w, v))
        assert b in D, f'sin camino de {a} a {b}'
        q = [b]
        while q[-1] != a: q.append(V[q[-1]])
        out += q[::-1][1 if out else 0:]
    return out

# ---------- relieve, para el desnivel y el perfil ----------
_t = {}
def tesela(x, y):
    if (x, y) not in _t:
        f = W/f'dem-{x}-{y}.webp'
        if not f.exists(): f.write_bytes(get(f'https://tiles.mapterhorn.com/12/{x}/{y}.webp'))
        a = np.asarray(Image.open(io.BytesIO(f.read_bytes())).convert('RGB')).astype(float); _t[x, y] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    return _t[x, y]
def alto(lon, lat):
    X = (lon + 180) / 360 * 4096; r = math.radians(lat); Y = (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 4096
    return tesela(int(X), int(Y))[int(Y % 1 * 512), int(X % 1 * 512)]
def paso(c, m):
    q = np.array(c) * XY; s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; t = np.linspace(0, s[-1], max(2, int(s[-1] / m)))
    return np.c_[np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])] / XY, s[-1]
def datos(c):
    p, L = paso(c, 25); h = np.array([alto(*q) for q in p]); h = np.convolve(np.pad(h, 4, mode='edge'), np.ones(9) / 9, 'valid')
    up = down = 0; ref = h[0]
    for v in h:
        if v - ref > 8: up += v - ref; ref = v
        elif ref - v > 8: down += ref - v; ref = v
    gps = (GPS.query(paso(c, 20)[0] * XY)[0] < 25).mean()
    return {'km': round(L / 1000, 1), 'up': int(round(up, -1)), 'down': int(round(down, -1)), 'min': int(h.min()), 'max': int(h.max()),
            'prof': [int(round(v)) for v in np.interp(np.linspace(0, len(h) - 1, 60), range(len(h)), h)]}, gps

# ---------- recorridos: puntos de paso, y km de ida publicados por el Parque ----------
FITZ, CENTRO, PUENTE = (-72.8947, -49.3212), (-72.88625, -49.33885), (-72.9405, -49.2268)
LAGTORRE, LAGTRES, TORO, TIROLESA, VIENTO = (-72.98893, -49.3301), (-72.98572, -49.27979), (-73.0405, -49.38517), (-73.0616, -49.38885), (-73.11361, -49.39618)
FRAILE, PLIEGUE, CONDOR0 = (-73.01365, -49.22744), (-72.96752, -49.35944), (-72.88147, -49.33737)
RUTAS = {
    'tres': ([FITZ, (-72.9292, -49.30307), (-72.96091, -49.28123), LAGTRES], 10),
    'torre': ([(-72.89472, -49.33129), LAGTORRE], 9),
    'huemul': ([CENTRO, TORO, TIROLESA, VIENTO, (-73.10692, -49.42614), (-73.01469, -49.48623), (-72.9585, -49.48241), (-72.8821, -49.4157), (-72.8655908, -49.3583793), CENTRO], None),
    'cuadrado': ([PUENTE, FRAILE, (-73.0389, -49.24806)], None),
    'hielo': ([PUENTE, FRAILE, (-73.06574, -49.21267), (-73.14414, -49.18585), (-73.154919, -49.3772131), VIENTO, TIROLESA, TORO, CENTRO], None),
    'loma': ([CENTRO, PLIEGUE], 10),
    'maestri': ([LAGTORRE, (-73.00176, -49.3182)], 2),
    'madre': ([(-72.9569065, -49.333189), (-72.9534231, -49.2852252)], 7),
    'pilar': ([(-72.9445, -49.2412), (-72.94976, -49.26461), (-72.96091, -49.28123)], None),
    'chorrillo': ([FITZ, (-72.9073, -49.2956)], 3),
    'condores': ([CONDOR0, (-72.88036, -49.33952)], 1),
    'aguilas': ([CONDOR0, (-72.87099, -49.35033)], 2),
    'desierto': ([(-72.8909436, -49.0828351), (-72.837422, -49.0000119)], None),
}
if __name__ == '__main__':
    rs, st = [], {}
    def suma(k, c, of=None):
        st[k], g = datos(c); print(f"{k:10} {st[k]['km']:5} km  Parque {of}  +{st[k]['up']} m  GPS real {g:.0%}")
        return {'type': 'Feature', 'properties': {'id': k, 'gps': round(float(g), 2)}, 'geometry': {'type': 'LineString', 'coordinates': [[round(x, 5), round(y, 5)] for x, y in c]}}
    R = {}
    for k, (via, of) in RUTAS.items(): R[k] = ruta(*via); rs.append(suma(k, R[k], of))
    # Mirador Fitz Roy: la otra rama del sendero, entre los dos desvíos (la principal pasa por Laguna Capri)
    otra = ruta(FITZ, (-72.92007, -49.30023), (-72.96091, -49.28123)); ya = set(R['tres']); i = [n for n, q in enumerate(otra) if q not in ya]
    rs.append(suma('mfitz', otra[i[0] - 1:i[-1] + 2]))
    viejo = {f['properties']['id']: f for f in json.loads((ROOT/'extra.geojson').read_text(encoding='utf8'))['features']}
    # Cerro Solo: sendero hasta la laguna, orilla sur, y el final a mano hasta la cumbre (aproximado)
    solo = R['torre'] + [(-73.0030, -49.3318), (-73.0125, -49.3345), (-73.0195, -49.3385), (-73.0277, -49.3429)]
    ex = []
    for k, kind, c in (('solo', 'esqui', solo), ('pliegue', 'esqui', R['loma']), ('fitzapr', 'ascensiones', viejo['fitzapr']['geometry']['coordinates'])):
        f = suma(k, [tuple(p[:2]) for p in c]); f['properties']['kind'] = kind; ex.append(f)
    if 'ver' not in sys.argv:
        for n, l in (('routes.geojson', rs), ('extra.geojson', ex)): (ROOT/n).write_text(json.dumps({'type': 'FeatureCollection', 'features': l}, separators=(',', ':')), encoding='utf8')
        (ROOT/'route-stats.json').write_text(json.dumps(st), encoding='utf8')
