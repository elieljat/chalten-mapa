// Service worker: keeps the guide working without signal.
// Pages and data: network first (revalidated), saved copy when there is no signal.
// Relief, granite and libraries: cache first (they never change for a given build).
// Satellite: saved as the person looks at the map, up to SAT_MAX tiles.
const SHELL = 'chalten-shell-1b14250994';
const LOCAL = 'chalten-local-9be27e0fec';     // our sculpted relief and granite tiles
const DEM = 'chalten-dem';                     // Mapterhorn relief, same URLs every build
const SAT = 'chalten-sat';
const LIBS = 'chalten-libs';                   // map library and fonts: versioned URLs, kept across builds
const KEEP = [SHELL, LOCAL, DEM, SAT, LIBS];
const SAT_MAX = 3000;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(SHELL).then(c => c.addAll(['./', 'guia.html', 'data.js', 'data-en.js', 'lib/qrcode.js', 'manifest.webmanifest'].map(u => new Request(u, {cache: 'reload'})))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('chalten-') && !KEEP.includes(k)).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

const usable = r => r && (r.ok || r.type === 'opaque');

async function cacheFirst(req, name) {
  const c = await caches.open(name);
  const hit = await c.match(req, {ignoreVary: true});
  if (hit) return hit;
  const res = await fetch(req);
  if (usable(res)) {
    await c.put(req, res.clone());
    if (name === SAT) trimSat(c);
  }
  return res;
}

let trimming = false;
async function trimSat(c) {
  if (trimming || Math.random() > 0.05) return;     // check now and then, not on every tile
  trimming = true;
  try {
    const ks = await c.keys();
    for (const k of ks.slice(0, Math.max(0, ks.length - SAT_MAX))) await c.delete(k);
  } finally { trimming = false; }
}

// The new version when there is signal; the saved one if there is none or it takes longer than 3 seconds.
async function networkFirst(e, req) {
  const c = await caches.open(SHELL);
  const net = fetch(req.url, {cache: 'no-cache'}).then(res => { if (res.ok) c.put(req.url.split('?')[0], res.clone()); return res; });
  const saved = () => c.match(req, {ignoreSearch: true, ignoreVary: true});
  e.waitUntil(net.catch(() => {}));
  const res = await Promise.race([net.catch(() => null), new Promise(r => setTimeout(r, 3000))]);
  return res && res.ok ? res : (await saved()) || net;
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  const same = u.origin === location.origin;
  if (u.hostname === 'server.arcgisonline.com') return e.respondWith(cacheFirst(req, SAT));
  if (u.hostname === 'tiles.mapterhorn.com') return e.respondWith(cacheFirst(req, DEM));
  if (same && /\/(dem|granite)\//.test(u.pathname)) return e.respondWith(cacheFirst(req, LOCAL));
  if (/^(unpkg\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)$/.test(u.hostname)) return e.respondWith(cacheFirst(req, LIBS));
  if (same) return e.respondWith(networkFirst(e, req));
});
