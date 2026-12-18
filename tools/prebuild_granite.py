"""Granite walls for the needles.

Satellite imagery is shot from above, so on vertical walls it is stretched into streaks.
This script paints real granite (cropped from the group's own photo img/glaciar-agujas.webp)
onto the steep faces of the sculpted terrain, mapped by wall position and elevation
(biplanar projection) so the rock keeps its real scale on the vertical faces.
Output: transparent raster tiles granite/{z}/{x}/{y}.webp (512 px), drawn over the satellite layer.

Needs dem/ from tools/prebuild_dem.py. Run: python tools/prebuild_granite.py
"""
import math, pathlib
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEM = ROOT / 'dem'
OUT = ROOT / 'granite'
BOUNDS = (-73.125, -49.305, -73.015, -49.250)   # needles of both groups
ZOOMS = range(11, 15)
T = 512
M = 111320.0
TEX_M = 0.9          # metres per texture pixel
EXAG = 1.15          # terrain exaggeration used by the page (walls look this much steeper)


def lon2x(lon, z): return (lon + 180) / 360 * 2 ** z
def lat2y(lat, z):
    r = math.radians(lat)
    return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** z


def load_dem_mosaic(z=12):
    x0, x1 = int(lon2x(BOUNDS[0], z)) - 1, int(lon2x(BOUNDS[2], z)) + 1
    y0, y1 = int(lat2y(BOUNDS[3], z)) - 1, int(lat2y(BOUNDS[1], z)) + 1
    rows = []
    for ty in range(y0, y1 + 1):
        row = []
        for tx in range(x0, x1 + 1):
            a = np.asarray(Image.open(DEM / str(z) / str(tx) / f'{ty}.webp').convert('RGB')).astype(np.float64)
            row.append(a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768)
        rows.append(np.hstack(row))
    return np.vstack(rows), x0, y0, z


def bilinear(A, fx, fy):
    h, w = A.shape
    fx = np.clip(fx, 0, w - 1.001); fy = np.clip(fy, 0, h - 1.001)
    i, j = fx.astype(int), fy.astype(int)
    u, v = fx - i, fy - j
    return (A[j, i] * (1 - u) * (1 - v) + A[j, i + 1] * u * (1 - v) + A[j + 1, i] * (1 - u) * v + A[j + 1, i + 1] * u * v)


def make_tileable(t):
    """Seamless wrap: cross-fade the texture with its half-shifted copy (no mirror artefacts)."""
    h, w, _ = t.shape
    sh = np.roll(np.roll(t, h // 2, axis=0), w // 2, axis=1)
    wy = np.sin(np.pi * (np.arange(h) + .5) / h)[:, None]
    wx = np.sin(np.pi * (np.arange(w) + .5) / w)[None, :]
    m = (wy * wx) ** 0.6
    return t * m[..., None] + sh * (1 - m[..., None])


def sample_tex(tex, u, v):
    h, w, _ = tex.shape
    uu, vv = np.mod(u, w), np.mod(v, h)
    i, j = uu.astype(int) % w, vv.astype(int) % h
    fu, fv = (uu - np.floor(uu))[..., None], (vv - np.floor(vv))[..., None]
    i1, j1 = (i + 1) % w, (j + 1) % h
    return (tex[j, i] * (1 - fu) * (1 - fv) + tex[j, i1] * fu * (1 - fv) + tex[j1, i] * (1 - fu) * fv + tex[j1, i1] * fu * fv)


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def load_ice():
    """Where there is ice or snow, from Sentinel-2 (22/03/2025, end of summer, 2 % cloud; Copernicus open data).
    tools/data/s2_agujas_20250322.npz holds NDSI = (green - SWIR) / (green + SWIR) and the green band on the
    10 m UTM 18S grid. Returns a function lon, lat -> 0..1 (1 = ice)."""
    from pyproj import Transformer
    from PIL import ImageFilter
    d = np.load(ROOT / 'tools' / 'data' / 's2_agujas_20250322.npz')
    ice = smoothstep(0.25, 0.5, d['ndsi']) * smoothstep(500, 1300, d['green'].astype(np.float64))
    ice = np.asarray(Image.fromarray((ice * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))) / 255.0
    a, b, c, dd, e, f = d['transform']
    tf = Transformer.from_crs('EPSG:4326', str(d['crs']), always_xy=True)
    def at(lon, lat):
        X, Y = tf.transform(np.broadcast_to(lon, (T, T)), np.broadcast_to(lat, (T, T)))
        return bilinear(ice, (X - c) / a - .5, (Y - f) / e - .5)
    return at


def main():
    ice_at = load_ice()
    photo = Image.open(ROOT / 'img' / 'glaciar-agujas.webp').convert('RGB')
    warm = np.asarray(photo.crop((1310, 60, 1580, 690))).astype(np.float64)     # warm golden granite wall
    rime = np.asarray(photo.crop((560, 300, 860, 640))).astype(np.float64)      # rime-plastered granite
    grey = np.asarray(Image.open(ROOT / 'img' / 'torre.webp').convert('RGB').crop((60, 350, 200, 800))).astype(np.float64)  # cool grey granite of the Torre group
    # keep the photos' texture but pull their colour slightly toward the satellite's cooler tone
    for t in (warm, rime, grey):
        g = t.mean(axis=2, keepdims=True)
        t[:] = g + (t - g) * 0.85
    warm, rime, grey = make_tileable(warm), make_tileable(rime), make_tileable(grey)
    dem, dx0, dy0, dz = load_dem_mosaic()
    gy, gx = np.gradient(dem)
    rng = np.random.default_rng(3)
    low = rng.random((64, 64))
    OUT.mkdir(exist_ok=True)
    n = 0
    for z in ZOOMS:
        x0, x1 = int(lon2x(BOUNDS[0], z)), int(lon2x(BOUNDS[2], z))
        y0, y1 = int(lat2y(BOUNDS[3], z)), int(lat2y(BOUNDS[1], z))
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                px = (np.arange(T) + 0.5)[None, :] / T
                py = (np.arange(T) + 0.5)[:, None] / T
                # position in the z12 DEM mosaic (pixel units)
                fx = ((tx + px) / 2 ** z * 2 ** dz - dx0) * T * np.ones((T, 1))
                fy = ((ty + py) / 2 ** z * 2 ** dz - dy0) * T * np.ones((1, T))
                lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * (ty + py) / 2 ** z)))) * np.ones((1, T))
                lon = ((tx + px) / 2 ** z * 360 - 180) * np.ones((T, 1))
                h = bilinear(dem, fx, fy)
                mpp = 2 * math.pi * 6378137 * math.cos(math.radians(-49.28)) / (2 ** dz * T)   # metres per DEM pixel
                sx = bilinear(gx, fx, fy) / mpp * EXAG
                sy = bilinear(gy, fx, fy) / mpp * EXAG
                slope = np.degrees(np.arctan(np.hypot(sx, sy)))
                xm = (lon + 73.05) * M * math.cos(math.radians(-49.28))
                ym = (lat + 49.28) * M
                # biplanar: walls facing E/W use (north, height), walls facing N/S use (east, height)
                wa, wb = np.abs(sx) ** 4, np.abs(sy) ** 4
                s = wa + wb + 1e-9
                vv = -h * EXAG / TEX_M
                cw = (sample_tex(warm, ym / TEX_M, vv) * (wa / s)[..., None] + sample_tex(warm, xm / TEX_M, vv) * (wb / s)[..., None])
                cr = (sample_tex(rime, ym / TEX_M * 1.1, vv * 1.1) * (wa / s)[..., None] + sample_tex(rime, xm / TEX_M * 1.1, vv * 1.1) * (wb / s)[..., None])
                # large-scale mix: rime on higher / south-facing faces, golden rock elsewhere, with patchy variation
                lv = bilinear(low, (xm / 600) % 63, (ym / 600) % 63)
                rimew = np.clip(smoothstep(2300, 3000, h) * 0.6 + (sy < 0) * 0.15 + (lv - 0.5) * 0.8, 0, 1)[..., None]
                cg = (sample_tex(grey, ym / TEX_M * 1.2, vv * 1.2) * (wa / s)[..., None] + sample_tex(grey, xm / TEX_M * 1.2, vv * 1.2) * (wb / s)[..., None])
                col = cw * (1 - rimew) + cr * rimew
                # Torre group (west): cooler grey granite, as in the photos
                greyw = (smoothstep(-73.075, -73.09, lon) * 0.65 + (sy > 0) * 0.15)[..., None]
                col = col * (1 - greyw) + cg * greyw
                # snow plastered on ledges: horizontal flecks, more on the less steep parts of the wall
                fl = bilinear(low, (xm / 9) % 63, (ym / 9 + h * EXAG / 3) % 63)
                snow = np.clip((fl - 0.55) * 3.2, 0, 1) * (1 - smoothstep(62, 80, slope)) * 0.85
                col = col * (1 - snow[..., None]) + np.array([238, 242, 246]) * snow[..., None]
                col *= (0.85 + 0.3 * bilinear(low, (xm / 230) % 63, (ym / 230) % 63))[..., None]
                # bake sun from the NW (same as the map's hillshade) into the rock
                nx, ny, nz = -sx, sy, np.ones_like(sx)          # gy grows southward → north-slope is -gy
                nl = np.sqrt(nx * nx + ny * ny + 1)
                az, el = math.radians(315), math.radians(38)
                lam = (nx * math.sin(az) * math.cos(el) + ny * math.cos(az) * math.cos(el) + nz * math.sin(el)) / nl
                col *= (0.78 + 0.42 * np.clip(lam, 0, 1))[..., None]
                # hanging glaciers and snowfields: where the satellite sees ice, paint ice instead of granite.
                # Sheer walls (over ~60 deg) stay rock: ice does not hold there and the satellite barely sees them.
                # the Torre group (west) carries big hanging glaciers on steeper faces than the Fitz group
                tw = smoothstep(-73.075, -73.09, lon)
                icew = ice_at(lon, lat) * (1 - np.clip((slope - (50 + 9 * tw)) / (13 + 2 * tw), 0, 1))
                band = bilinear(low, (xm / 40) % 63, (h * EXAG / 14) % 63)          # serac bands across the slope
                icec = np.array([226.0, 236, 246]) * (0.9 + 0.12 * band)[..., None]
                icec = icec * (0.8 + 0.3 * np.clip(lam, 0, 1))[..., None] + np.array([-14.0, -4, 10]) * (1 - np.clip(lam, 0, 1))[..., None]
                col = col * (1 - icew[..., None]) + icec * icew[..., None]
                alpha = smoothstep(36, 54, slope) * 0.97
                if alpha.max() < 0.02:
                    continue
                rgba = np.dstack([np.clip(col, 0, 255), alpha * 255]).astype(np.uint8)
                p = OUT / str(z) / str(tx)
                p.mkdir(parents=True, exist_ok=True)
                Image.fromarray(rgba, 'RGBA').save(p / f'{ty}.webp', 'WEBP', quality=78, method=5)
                n += 1
        print('z', z, 'done')
    import json
    (OUT / 'index.json').write_text(json.dumps(sorted(str(q.relative_to(OUT).with_suffix('')).replace('\\', '/') for q in OUT.rglob('*.webp'))))
    total = sum(f.stat().st_size for f in OUT.rglob('*.webp'))
    print(n, 'tiles,', total // 1024, 'KB')


if __name__ == '__main__':
    main()
