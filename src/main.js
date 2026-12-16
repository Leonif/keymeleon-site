// Аналітика без куків: Cloudflare Web Analytics і Umami (той самий сайт «Apps», що й Clipjar; Keymeleon відрізняється за hostname).
var ANALYTICS = {
  cloudflareToken: 'dc4a1addb3e34c32bff1e9236ef40120',
  umamiWebsiteId: '8b1a159b-0179-4d12-93ad-12dc84ec43e2'
};
(function () {
  function add(src, attrs) {
    var s = document.createElement('script'); s.defer = true; s.src = src;
    for (var k in attrs) s.setAttribute(k, attrs[k]);
    document.head.appendChild(s);
  }
  if (ANALYTICS.cloudflareToken) add('https://static.cloudflareinsights.com/beacon.min.js', { 'data-cf-beacon': JSON.stringify({ token: ANALYTICS.cloudflareToken }) });
  if (ANALYTICS.umamiWebsiteId) add('https://cloud.umami.is/script.js', { 'data-website-id': ANALYTICS.umamiWebsiteId });
  // Власний лічильник (AppPulse): сума відвідувань і завантажень за добу по країнах і джерелах, без ідентифікаторів.
  // Одна вкладка - одне відвідування, тож перехід між мовами його не подвоює.
  function once(event) {
    try {
      if (sessionStorage.getItem('counted-' + event)) return;
      sessionStorage.setItem('counted-' + event, '1');
      // Автовибір мови робить redirect, і справжнє джерело лишається тільки тут.
      var from = JSON.parse(sessionStorage.getItem('from') || 'null') || { r: document.referrer, q: location.search };
      sessionStorage.setItem('from', JSON.stringify(from));
      var tag = new URLSearchParams(from.q), host = '';
      try { host = new URL(from.r).hostname.replace(/^www\./, ''); } catch (e) {}
      if (host === location.hostname) host = '';
      navigator.sendBeacon('https://site-counter.leonif1.workers.dev/hit', JSON.stringify({
        site: 'keymeleon', event: event, source: tag.get('utm_source') || tag.get('ct') || host
      }));
    } catch (e) {}
  }
  once('view');
  document.querySelectorAll('a.btn[href*="/releases/download/"]').forEach(function (a) {
    a.addEventListener('click', function () { once('download'); });
  });
  // Ручний вибір мови запам'ятовуємо, щоб автовибір більше не перекидав.
  document.querySelectorAll('.langs a[data-lang]').forEach(function (a) {
    a.addEventListener('click', function () { try { localStorage.setItem('lang', a.getAttribute('data-lang')); } catch (e) {} });
  });
  // Кліпи грають лише коли їх видно.
  var vids = document.querySelectorAll('video[data-lazy]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) { if (!v.src) v.src = v.getAttribute('data-src'); v.play().catch(function () {}); } else v.pause();
      });
    }, { threshold: 0.3 });
    vids.forEach(function (v) { io.observe(v); });
  } else vids.forEach(function (v) { v.src = v.getAttribute('data-src'); v.autoplay = true; });
})();
