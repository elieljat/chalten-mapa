import pathlib, hashlib
d = pathlib.Path(__file__).parent
rd = lambda p: (d/p).read_text(encoding='utf-8')

def digest(paths):
    h = hashlib.sha1()
    for p in paths: h.update(str(p.relative_to(d)).encode()); h.update(p.read_bytes())
    return h.hexdigest()[:10]

# version of our own relief/granite tiles: changes only when they are rebuilt
localv = digest(sorted(p for f in ('dem', 'granite') for p in (d/f).rglob('*') if p.is_file()))

subs = {'__ROUTES__': rd('routes.geojson'), '__DEMINDEX__': rd('dem/index.json'), '__GRANITEINDEX__': rd('granite/index.json'),
        '__STATS__': rd('route-stats.json'), '__EXTRA__': rd('extra.geojson'), '__ALBUM__': rd('album.json'), '__LOCALV__': localv}
# 30/12/2026: index.html y guia.html ahora llevan a chalten.online. El mapa anterior está en el commit 3ae470e
for src, out in [('template.html', 'excursiones.html')]:
    html = rd(src)   # guia.html: same page as the cover, so the links already shared keep working
    for k, v in subs.items(): html = html.replace(k, v)
    (d/out).write_text(html, encoding='utf-8')
    print('ok', out, len(html))

# service worker for the guide (works without signal)
shellv = digest([d/'guia.html', d/'data.js', d/'data-en.js', d/'lib/qrcode.js', d/'manifest.webmanifest', d/'sw-template.js'])
(d/'sw.js').write_text(rd('sw-template.js').replace('__SHELLV__', shellv).replace('__LOCALV__', localv), encoding='utf-8')
print('ok sw.js', shellv, localv)

# one short page per business (l/<id>/): its own preview in WhatsApp, then straight to its card on the map
import json, subprocess
from html import escape
BASE = 'https://elieljat.github.io/chalten-mapa/'
places = json.loads(subprocess.run(['node', '-e', "globalThis.window={};require('./data.js');console.log(JSON.stringify(window.GUIA.places.filter(p=>!p.generic).map(p=>({...p,deal:(window.GUIA.deals||{})[p.id]}))))"],
                                   cwd=d, capture_output=True, check=True, encoding='utf-8').stdout)
for p in places:
    title = f"{p['name']} · El Chaltén en 3D"
    desc = (f"{p['deal']['pct']}% {p['deal']['es']}. " if p.get('deal') else '') + p.get('desc', '')
    to = f"../../guia.html#l={p['id']}"
    f = d/'l'/p['id']/'index.html'; f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{BASE}l/{p['id']}/"><meta property="og:image" content="{BASE}img/compartir.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<script>location.replace('{to}')</script><meta http-equiv="refresh" content="1;url={to}">
<style>body{{background:#0a141a;color:#f3efe8;font:16px system-ui;padding:24px}}a{{color:#ff7a3d}}</style></head>
<body><a href="{to}">{escape(p['name'])} en el mapa</a></body></html>
''', encoding='utf-8')
print('ok l/', len(places))
