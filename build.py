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
        '__STATS__': rd('route-stats.json'), '__EXTRA__': rd('extra.geojson'), '__LOCALV__': localv}
for src, out in [('template.html', 'index.html'), ('guia-template.html', 'guia.html')]:
    html = rd(src)
    for k, v in subs.items(): html = html.replace(k, v)
    (d/out).write_text(html, encoding='utf-8')
    print('ok', out, len(html))

# service worker for the guide (works without signal)
shellv = digest([d/'guia.html', d/'data.js', d/'data-en.js', d/'lib/qrcode.js', d/'manifest.webmanifest', d/'sw-template.js'])
(d/'sw.js').write_text(rd('sw-template.js').replace('__SHELLV__', shellv).replace('__LOCALV__', localv), encoding='utf-8')
print('ok sw.js', shellv, localv)
