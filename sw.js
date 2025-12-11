// Service Worker for offline functionality
const CACHE_NAME = 'moviematch-v1';
const POSTER_CACHE = 'moviematch-posters-v1';

const urlsToCache = [
  '/',
  '/index.html',
  '/styles.css',
  '/script.js',
  '/server.js',
  '/404.html',
  '/manifest.json',
  '/posters/placeholder.jpg'
];

// All poster files to cache
const posterFiles = [
  'posters/71G8lzlN5lL._AC_SY679_.jpg',
  'posters/81A42kn23QL._AC_SY679_.jpg',
  'posters/81fDbsg9ENL._AC_SY679_.jpg',
  'posters/81JCuQh0DIL._AC_SY679_.jpg',
  'posters/81vTHovrz+L._AC_SY679_.jpg',
  'posters/81FC1b5SYGL._AC_SY679_.jpg',
  'posters/81B0P0AE0LL._AC_SY679_.jpg',
  'posters/81fz8Lvk-EL._AC_SY679_.jpg',
  'posters/815UlVhufNL._AC_SY679_.jpg',
  'posters/81v7kxCVXML._AC_SY679_.jpg',
  'posters/81RWhHkwEiL._AC_SY679_.jpg',
  'posters/81UWBqvKtiL._AC_SY679_.jpg',
  'posters/81ihX7XrdBL._AC_SY679_.jpg',
  'posters/71YuSh642JL._AC_SY679_.jpg',
  'posters/815FoSdec9L._AC_SY679_.jpg',
  'posters/81gyyZ8dYFL._AC_SY679_.jpg',
  'posters/81DgL5bV4DL._AC_SY679_.jpg',
  'posters/81RIpJpAX7L._AC_SY679_.jpg',
  'posters/81gi2QRsEiL._AC_SY679_.jpg',
  'posters/81OjbdPxwAL._AC_SY679_.jpg',
  'posters/81T4Gf9bJ+L._AC_SY679_.jpg',
  'posters/81DhsStnEML._AC_SY679_.jpg',
  'posters/81xUYY6jlVL._AC_SY679_.jpg',
  'posters/8195t5iDWYL._AC_SY679_.jpg',
  'posters/81O2NBqLCxL._AC_SY679_.jpg',
  'posters/81ewNYJv4FL._AC_SY679_.jpg',
  'posters/81Wf24gZ8QL._AC_SY679_.jpg',
  'posters/81UH3hTN7TL._AC_SY679_.jpg',
  'posters/81D86McpCOL._AC_SY679_.jpg',
  'posters/81FFHB894HL._AC_SY679_.jpg',
  'posters/81oaD5APlXL._AC_SY679_.jpg',
  'posters/81RPKpi0bnL._AC_SY679_.jpg',
  'posters/813uBNVyBkL._AC_SY679_.jpg',
  'posters/81D7DHPGy1L._AC_SY679_.jpg',
  'posters/81A8hwCUv-L._AC_SY679_.jpg',
  'posters/81RmK8JVzRL._AC_SY679_.jpg',
  'posters/716bo-axKSL._AC_SY679_.jpg',
  'posters/81niqzM96nL._AC_SY679_.jpg',
  'posters/81pBRoSZBdL._AC_SY679_.jpg',
  'posters/81rpPBAC7NL._AC_SY679_.jpg',
  'posters/81r4rDZAV7L._AC_SY679_.jpg',
  'posters/81Y84x6-HWL._AC_SY679_.jpg',
  'posters/81nJ3oaaEML._AC_SY679_.jpg',
  'posters/81MIi39xnsL._AC_SY679_.jpg',
  'posters/811v04MsC7L._AC_SY679_.jpg',
  'posters/81KpN3nj2wL._AC_SY679_.jpg',
  'posters/81wAjCqcWoL._AC_SY679_.jpg',
  'posters/81T3FR2Se9L._AC_SY679_.jpg',
  'posters/81AheefXzBL._AC_SY679_.jpg',
  'posters/81J5y5Z8YqL._AC_SY679_.jpg'
];

// Install event - cache resources
self.addEventListener('install', (event) => {
  event.waitUntil(
    Promise.all([
      // Cache main files
      caches.open(CACHE_NAME).then((cache) => {
        console.log('Caching main files');
        return cache.addAll(urlsToCache);
      }),
      // Cache poster images
      caches.open(POSTER_CACHE).then((cache) => {
        console.log('Caching poster images');
        return cache.addAll(posterFiles.map(p => '/' + p));
      })
    ])
  );
});

// Fetch event - serve from cache, fallback to network
self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request)
      .then((response) => {
        // Cache hit - return response
        if (response) {
          return response;
        }
        
        // Clone the request
        const fetchRequest = event.request.clone();
        
        return fetch(fetchRequest).then((response) => {
          // Check if valid response
          if (!response || response.status !== 200 || response.type !== 'basic') {
            return response;
          }
          
          // Clone the response
          const responseToCache = response.clone();
          
          // Determine which cache to use
          const cacheName = event.request.url.includes('/posters/') ? POSTER_CACHE : CACHE_NAME;
          
          caches.open(cacheName).then((cache) => {
            cache.put(event.request, responseToCache);
          });
          
          return response;
        }).catch(() => {
          // If fetch fails, try to serve from cache
          if (event.request.destination === 'image' || event.request.url.includes('/posters/')) {
            return caches.match('/posters/placeholder.jpg') || 
                   caches.match(event.request).then(response => response || new Response('', {status: 404}));
          }
          // For other requests, return cached version if available
          return caches.match(event.request);
        });
      })
  );
});

// Activate event - clean up old caches
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cacheName) => {
          if (cacheName !== CACHE_NAME && cacheName !== POSTER_CACHE) {
            console.log('Deleting old cache:', cacheName);
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
});

