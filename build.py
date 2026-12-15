import pathlib
d = pathlib.Path(__file__).parent
rd = lambda p: (d/p).read_text(encoding='utf-8')
subs = {'__ROUTES__': rd('routes.geojson'), '__DEMINDEX__': rd('dem/index.json'), '__GRANITEINDEX__': rd('granite/index.json'), '__STATS__': rd('route-stats.json'), '__EXTRA__': rd('extra.geojson')}
for src, out in [('template.html', 'index.html'), ('guia-template.html', 'guia.html')]:
    html = rd(src)
    for k, v in subs.items(): html = html.replace(k, v)
    (d/out).write_text(html, encoding='utf-8')
    print('ok', out, len(html))
