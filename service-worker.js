const CACHE_NAME = 'vladi-portfolio-v34-navpreload-20261207';
const OFFLINE_URL = './offline.html';
const LOCALE_ROUTES = [
    'es', 'en', 'pt', 'it', 'fr', 'zh', 'zh-TW', 'ja', 'ko', 'tr', 'ru',
    'vi', 'th', 'de', 'uk', 'pl', 'ar', 'fa', 'id', 'nl', 'hi', 'el'
].map((locale) => `./i18n/${locale}/`);

const APP_SHELL = [
    './',
    './index.html',
    './offline.html',
    './manifest.webmanifest',
    './data/portfolio-i18n.json',
    './data/portfolio-translations.json',
    './i18n/localized.css',
    './i18n/localized.js',
    './i18n/translations.js',
    './assets/favicon.svg',
    './assets/icons/icon.svg',
    './assets/icons/icon-192.png',
    './assets/icons/icon-512.png',
    './assets/icons/icon-maskable-512.png',
    './assets/icons/apple-touch-icon.png',
    './assets/icons/avatar-vladimir.jpg',
    './assets/icons/1.png?v=5adde69a',
    './assets/icons/2.png?v=1a55b3e6',
    './servicios/auditoria-codigo-ia/',
    './servicios/auditoria-codigo-ia/audit-form.js',
    ...LOCALE_ROUTES
];

const NETWORK_FIRST_PATHS = new Set([
    '/',
    '/index.html',
    '/styles.css',
    '/app.js',
    '/pwa.js',
    '/manifest.webmanifest',
    '/i18n/localized.css',
    '/servicios/auditoria-codigo-ia/',
    '/servicios/auditoria-codigo-ia/index.html',
    '/servicios/auditoria-codigo-ia/audit-form.js'
]);

function toRelativePath(url) {
    const parsed = new URL(url);
    let pathname = parsed.pathname || '/';

    if (pathname === '') {
        pathname = '/';
    }

    return pathname;
}

async function networkFirst(request, fallbackUrl, preload) {
    const cache = await caches.open(CACHE_NAME);

    try {
        // Navigation preload: the browser starts this request while the SW is
        // still booting, so a slow startup no longer delays the page download.
        const preloaded = preload ? await preload : undefined;
        if (preloaded) {
            if (preloaded.ok) {
                cache.put(request, preloaded.clone());
            }
            return preloaded;
        }

        // cache: 'no-cache' bypasses the browser HTTP cache so we always
        // see the freshest copy of network-first assets (index.html, app.js,
        // pwa.js, styles.css, manifest). Without this, the browser may serve
        // a stale copy even when the SW asks for the network.
        const response = await fetch(request, { cache: 'no-cache' });
        if (response && response.ok) {
            cache.put(request, response.clone());
        }
        return response;
    } catch (error) {
        const cached = await cache.match(request, { ignoreSearch: request.mode === 'navigate' });
        if (cached) {
            return cached;
        }

        if (fallbackUrl) {
            const offline = await cache.match(fallbackUrl);
            if (offline) {
                return offline;
            }
        }

        throw error;
    }
}

async function cacheFirst(request) {
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(request);
    if (cached) {
        return cached;
    }

    const response = await fetch(request);
    if (response && response.ok) {
        cache.put(request, response.clone());
    }
    return response;
}

self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => cache.addAll(APP_SHELL))
    );
    self.skipWaiting();
});

self.addEventListener('activate', (event) => {
    event.waitUntil(
        Promise.all([
            caches.keys().then((keys) =>
                Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key)))
            ),
            self.registration.navigationPreload
                ? self.registration.navigationPreload.enable()
                : Promise.resolve()
        ])
    );
    self.clients.claim();
});

self.addEventListener('fetch', (event) => {
    if (event.request.method !== 'GET') {
        return;
    }

    const url = new URL(event.request.url);
    if (url.origin !== self.location.origin) {
        return;
    }

    const relativePath = toRelativePath(event.request.url);

    if (event.request.mode === 'navigate') {
        event.respondWith(networkFirst(event.request, OFFLINE_URL, event.preloadResponse));
        return;
    }

    if (NETWORK_FIRST_PATHS.has(relativePath)) {
        event.respondWith(networkFirst(event.request));
        return;
    }

    event.respondWith(cacheFirst(event.request));
});
