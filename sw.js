// Caché de la página de juegos: entrada instantánea en visitas siguientes.
// Sube VERSION cuando cambie este archivo o la lista precargada.
const VERSION = 'juegos-2026-12-14-v24';
const CACHE = VERSION;
const PRECACHE = [
  '/',
  '/index.html',
  '/lucha/',
  '/aether-core/',
  '/reviews.json',
  '/lucha/entrega-portada-web.webp','/lucha/entrega-mp-pelea-host-web.webp','/lucha/entrega-dialogo-afilado-web.webp','/lucha/entrega-destellos-kenney-web.webp','/lucha/entrega-mp-host-web.webp',
  '/lucha/entrega-cine-video-freya-web.webp',
  '/lucha/entrega-escenario-fragua-web.webp',
  '/lucha/entrega-escenario-dojo-web.webp',
  '/lucha/entrega-escenario-bosque-web.webp',
  '/lucha/entrega-escenario-luna-web.webp',
  '/lucha/entrega-escenario-aldea-web.webp',
  '/lucha/entrega-demo-atraccion-web.webp',
  '/lucha/entrega-tipografia-selector-web.webp',
  '/aether-core/entrega-cine-entrada-web.webp',
  '/aether-core/entrega-iconos-mapa-web.webp',
  '/aether-core/entrega-mapa-marco-web.webp',
  '/aether-core/entrega-capsula-capas-web.webp',
  '/aether-core/entrega-minimapa-hud-web.webp',
  '/aether-core/entrega-hud-misiles-web.webp',
  '/aether-core/entrega-terreno-am2r-web.webp',
  '/tutorial/iphone-1-tienda.webp','/tutorial/iphone-2-web.webp','/tutorial/iphone-3-archivo.webp','/tutorial/iphone-4-abrir.webp','/tutorial/iphone-5-juego.webp',
  '/tutorial/android-1-tienda.webp','/tutorial/android-2-web.webp','/tutorial/android-3-zip.webp','/tutorial/android-4-carpeta.webp','/tutorial/android-5-juego.webp'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Solo nuestro sitio; contador y demás servicios van directos a la red.
  if (url.origin !== self.location.origin) return;
  // Los juegos (PBP/ZIP) nunca se guardan: descarga siempre fresca y sin
  // llenar el teléfono. Lo mismo para audio y vídeo.
  if (/\.(pbp|zip|gz|mp3|mp4)$/i.test(url.pathname)) return;

  const esPagina = req.mode === 'navigate' ||
    url.pathname === '/' || url.pathname.endsWith('/') ||
    url.pathname.endsWith('.html') || url.pathname.endsWith('reviews.json');

  if (esPagina) {
    // HTML siempre fresco primero (sin caché HTTP): nadie se queda viendo
    // la página vieja. La caché solo rescata si no hay conexión.
    event.respondWith(
      caches.open(CACHE).then(async (cache) => {
        try {
          const res = await fetch(req, { cache: 'no-store' });
          if (res && res.ok) cache.put(req, res.clone());
          return res;
        } catch (e) {
          return (await cache.match(req, { ignoreSearch: true })) || Response.error();
        }
      })
    );
    return;
  }

  // Imágenes y demás estáticos: caché primero, refresco en segundo plano.
  event.respondWith(
    caches.open(CACHE).then(async (cache) => {
      const cached = await cache.match(req);
      const red = fetch(req).then((res) => {
        if (res && res.ok) cache.put(req, res.clone());
        return res;
      }).catch(() => cached);
      if (cached) {
        event.waitUntil(red.catch(() => {}));
        return cached;
      }
      return red;
    })
  );
});
