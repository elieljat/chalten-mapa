"""Pre-compute the sculpted terrain tiles for the Fitz Roy / Cerro Torre massif.

Free DEMs (Copernicus GLO-30 via Mapterhorn) cut the granite needles 300-860 m short.
This script fetches the Mapterhorn terrarium tiles around the massif, smooths the
lossy-WebP banding, raises every needle and crest defined in sculpt.json
(final = max(DEM, sculpture) + rock detail on the sculpted walls) and writes
lossless terrarium WebP tiles to dem/{z}/{x}/{y}.webp plus dem/index.json.
The page fetches these tiles for the massif and the raw Mapterhorn tiles elsewhere.

Run: python tools/prebuild_dem.py
"""
import io, json, math, pathlib, urllib.request
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'dem'
BBOX = (-73.26, -49.42, -72.84, -49.17)   # lon0, lat0, lon1, lat1: massif + surrounding valleys
ZOOMS = range(8, 13)                      # Mapterhorn serves 512 px tiles up to z12 here
T = 512
M = 111320.0
LAT0 = -49.28
KX = M * math.cos(math.radians(LAT0))


def lon2x(lon, z): return (lon + 180) / 360 * 2 ** z
def lat2y(lat, z):
    r = math.radians(lat)
    return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** z
def y2lat(y, z): return np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * y / 2 ** z))))


_cache = {}
def fetch(z, x, y):
    key = (z, x, y)
    if key not in _cache:
        rq = urllib.request.Request(f'https://tiles.mapterhorn.com/{z}/{x}/{y}.webp', headers={'User-Agent': 'Mozilla/5.0'})
        a = np.asarray(Image.open(io.BytesIO(urllib.request.urlopen(rq, timeout=60).read())).convert('RGB')).astype(np.float64)
        _cache[key] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    return _cache[key]


def smooth(E, passes=2):
    for _ in range(passes):
        P = np.pad(E, 1, mode='edge')
        E = (P[1:-1, :-2] + 2 * P[1:-1, 1:-1] + P[1:-1, 2:]) / 4
        P = np.pad(E, 1, mode='edge')
        E = (P[:-2, 1:-1] + 2 * P[1:-1, 1:-1] + P[2:, 1:-1]) / 4
    return E


def prof(H, W, k, t):
    inside = H - W * np.power(np.minimum(t, 1), k)
    return np.where(t <= 1, inside, H - W * (1 + k * (t - 1)))


def tower(f, tw, u, v):
    """Granite tower: faceted base (superellipse p<2 gives sharp aretes), fluted walls
    (buttresses and couloirs), a small summit cone and near-vertical walls below it."""
    p = tw.get('p', 1.6)
    au, av = np.abs(u / f['asp']) + 1e-6, np.abs(v) + 1e-6
    r = (au ** p + av ** p) ** (1 / p)
    th = np.arctan2(v, u / f['asp'])
    fl = 1 + tw.get('flute', 0.12) * (0.55 * np.sin(5 * th + 0.7) + 0.3 * np.sin(9 * th + 2.1) + 0.15 * np.sin(14 * th + 4.0))
    t = r / (f['R'] * fl)
    a, kk, e, W = tw.get('a', 0.25), tw.get('k', 6.0), tw.get('e', 0.85), f['W']
    tc = np.minimum(t, 1)
    inside = f['H'] - W * (a * tc ** e + (1 - a) * tc ** kk)   # e<1: pointed summit
    edge = W * (a * e + (1 - a) * kk)          # slope at the foot of the wall, carried on outward
    return np.where(t <= 1, inside, f['H'] - W - edge * (t - 1))


def sculpture(mx, my, feats):
    best = np.full(mx.shape, -1e9)
    for f in feats:
        if f['type'] == 0:
            a = math.radians(f['az'])
            dx, dy = mx - f['x'], my - f['y']
            u = dx * math.sin(a) + dy * math.cos(a)
            v = dx * math.cos(a) - dy * math.sin(a)
            tw = f.get('tower')
            if tw:
                h = tower(f, tw, u, v)
            else:
                h = prof(f['H'], f['W'], f['k'], np.sqrt((u / f['asp']) ** 2 + v ** 2) / f['R'])
        else:
            s = np.clip(((mx - f['ax']) * f['dx'] + (my - f['ay']) * f['dy']) / f['L2'], 0, 1)
            ex, ey = mx - (f['ax'] + s * f['dx']), my - (f['ay'] + s * f['dy'])
            h = prof(f['hA'] + (f['hB'] - f['hA']) * s, f['W'], f['k'], np.sqrt(ex * ex + ey * ey) / f['R'])
        np.maximum(best, h, out=best)
    return best


rng = np.random.default_rng(7)
LATT = [rng.random((4096, 4096)) for _ in range(4)]
def vnoise(x, y, L):
    i, j = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - i, y - j
    u, v = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    i %= 4095; j %= 4095
    a, b, c, d = L[j, i], L[j, i + 1], L[j + 1, i], L[j + 1, i + 1]
    return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v

def rock(mx, my):
    """Ridged noise: gullies, buttresses and flakes, slightly stretched along the fall line (N-S walls)."""
    s = np.zeros_like(mx)
    for (f, amp), L in zip([(1 / 190, 52), (1 / 80, 26), (1 / 34, 12), (1 / 15, 5)], LATT):
        s += amp * (1 - np.abs(2 * vnoise(mx * f + 2048, my * f * 1.35 + 2048, L) - 1))
    return s - 55


def build_feats():
    d = json.loads((ROOT / 'sculpt.json').read_text())
    xy = lambda lon, lat: ((lon + 73.05) * KX, (lat - LAT0) * M)
    feats = []
    for n in d['needles']:
        lon, lat, H, W, R, k, asp, az = n[:8]
        x, y = xy(lon, lat)
        feats.append(dict(type=0, x=x, y=y, H=H, W=W, R=R, k=k, asp=asp, az=az, tower=n[8] if len(n) > 8 else None))
    for c in d['crests']:
        for p, q in zip(c['pts'], c['pts'][1:]):
            ax, ay = xy(p[0], p[1]); bx, by = xy(q[0], q[1])
            feats.append(dict(type=1, ax=ax, ay=ay, dx=bx - ax, dy=by - ay, L2=(bx - ax) ** 2 + (by - ay) ** 2,
                              hA=p[2], hB=q[2], W=c['W'], R=c['R'], k=c['k']))
    return feats


def encode(E):
    v = np.clip(E + 32768, 0, 65535.996)
    v = np.round(v)  # whole metres: sub-metre detail is invisible and ruins compression
    r = np.floor(v / 256); g = v % 256; b = np.zeros_like(v)
    return Image.fromarray(np.dstack([r, g, b]).astype(np.uint8), 'RGB')


def main():
    feats = build_feats()
    index = []
    for z in ZOOMS:
        x0, x1 = int(lon2x(BBOX[0], z)), int(lon2x(BBOX[2], z))
        y0, y1 = int(lat2y(BBOX[3], z)), int(lat2y(BBOX[1], z))
        # mosaic with a 1-tile margin so smoothing has no seams
        mos = np.vstack([np.hstack([fetch(z, x, y) for x in range(x0 - 1, x1 + 2)]) for y in range(y0 - 1, y1 + 2)])
        mos = smooth(mos)
        ny, nx = mos.shape
        py = np.arange(ny)[:, None] + 0.5
        px = np.arange(nx)[None, :] + 0.5
        lat = y2lat((y0 - 1) + py / T, z)
        lon = ((x0 - 1) + px / T) / 2 ** z * 360 - 180
        mx = np.broadcast_to((lon + 73.05) * KX, mos.shape)
        my = np.broadcast_to((lat - LAT0) * M, mos.shape)
        sc = sculpture(mx, my, feats)
        up = sc > mos
        out = np.where(up, sc + rock(mx, my) * np.clip((sc - mos) / 180, 0, 1), mos)
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                oy, ox = (ty - y0 + 1) * T, (tx - x0 + 1) * T
                p = OUT / str(z) / str(tx)
                p.mkdir(parents=True, exist_ok=True)
                encode(out[oy:oy + T, ox:ox + T]).save(p / f'{ty}.webp', 'WEBP', lossless=True, quality=100, method=6)
                index.append(f'{z}/{tx}/{ty}')
        print(f'z{z}: {(x1 - x0 + 1) * (y1 - y0 + 1)} tiles')
    (OUT / 'index.json').write_text(json.dumps(index))
    total = sum(f.stat().st_size for f in OUT.rglob('*.webp'))
    print(len(index), 'tiles,', total // 1024, 'KB')


if __name__ == '__main__':
    main()
