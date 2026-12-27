"""Arma album.json: altura y horizonte real de cada figurita (lo que se ve desde ahí, en cuatro distancias), calculado sobre el relieve.
Usa las agujas esculpidas de dem/ y Mapterhorn para el resto. `mira: [lon, lat]` en una figurita apunta la vista a ese cerro.
Uso: python tools/album.py <carpeta de trabajo>   Después: python build.py"""
import concurrent.futures as cf, io, json, math, pathlib, subprocess, sys, urllib.request
import numpy as np
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent; W = pathlib.Path(sys.argv[1]); W.mkdir(parents=True, exist_ok=True)
FIGS = json.loads(subprocess.run(['node', '-e', "globalThis.window={};require('./data.js');console.log(JSON.stringify(window.GUIA.album.figs))"], cwd=ROOT, capture_output=True, check=True, encoding='utf-8').stdout)
R = 26000
def xy(lon, lat): r = np.radians(lat); return (np.asarray(lon) + 180) / 360 * 4096, (1 - np.arcsinh(np.tan(r)) / math.pi) / 2 * 4096
los, las = [f['ll'][0] for f in FIGS], [f['ll'][1] for f in FIGS]; dx, dy = R / 72000, R / 111320
(x0, x1), (y0, y1) = [sorted(int(v) for v in p) for p in (xy(np.array([min(los) - dx, max(los) + dx]), -49.3)[0], xy(0, np.array([min(las) - dy, max(las) + dy]))[1])]
def tesela(k):
    x, y = k; f = ROOT/'dem'/'12'/str(x)/f'{y}.webp'
    if not f.exists():
        f = W/f'dem-{x}-{y}.webp'
        if not f.exists(): f.write_bytes(urllib.request.urlopen(urllib.request.Request(f'https://tiles.mapterhorn.com/12/{x}/{y}.webp', headers={'User-Agent': 'trail-check/1.0'}), timeout=60).read())
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32); return k, a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
M = np.zeros(((y1 - y0 + 1) * 512, (x1 - x0 + 1) * 512), np.float32)
with cf.ThreadPoolExecutor(8) as ex:
    for (x, y), a in ex.map(tesela, [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]): M[(y - y0) * 512:(y - y0 + 1) * 512, (x - x0) * 512:(x - x0 + 1) * 512] = a
def ele(lon, lat): x, y = xy(lon, lat); return M[np.clip((y - y0) * 512, 0, M.shape[0] - 1).astype(int), np.clip((x - x0) * 512, 0, M.shape[1] - 1).astype(int)].astype(float)
AZ, ANCHO = np.radians(np.arange(0, 360, 1.)), 72
res = {}
for f in FIGS:
    lon, lat = f['ll']; k = math.cos(math.radians(lat)); h0 = float(ele(lon, lat)); ojo = max(h0, f.get('alt', 0)) + 25; capas = []
    for r1, r2, paso in ((9000, R, 90), (3500, 9000, 40), (1200, 3500, 20), (250, 1200, 15)):
        r = np.arange(r1, r2, paso)[:, None]; E = ele(lon + r * np.sin(AZ) / (111320 * k), lat + r * np.cos(AZ) / 111320); capas.append(np.degrees(np.arctan2(E - ojo, r)).max(0))
    C = np.array(capas); H = C.max(0); V = np.array([[(i + j) % 360 for j in range(ANCHO)] for i in range(360)])
    if 'mira' in f: i = round(math.degrees(math.atan2((f['mira'][0] - lon) * k, f['mira'][1] - lat)) - ANCHO / 2) % 360
    else:
        tapa = np.maximum.accumulate(C[::-1], axis=0)[::-1]; asoma = sum(np.clip(C[j] - tapa[j + 1], 0, 3) for j in range(3))
        i = int(np.argmax(np.minimum(np.ptp(H[V], axis=1), 10) * .35 + 4 * asoma[V].mean(1) - np.ptp(C[3][V], axis=1) * .12))
    v = C[:, V[i]]; hi = v.max(); lo = min(v[3].min(), hi - 14); s = 600 / (hi - lo)
    res[f['id']] = {'h': f.get('alt') or round(h0 / 10) * 10, 's': [[int(round((q - lo) * s)) if q > lo else 0 for q in c] for c in v]}
(ROOT/'album.json').write_text(json.dumps(res, separators=(',', ':')), encoding='utf-8'); print(len(res), 'figuritas', {k: v['h'] for k, v in res.items()})
