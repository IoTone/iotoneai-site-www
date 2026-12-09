/* IoTone Japan spatial marks: pick one of the nine studies at random.
 *  [data-spatial-hero]   video: random study; click to step to the next.
 *  [data-spatial-still]  element: random study's poster as a background.
 *  [data-spatial-lazy]   video: play only while on screen.
 * Studies come from data/spatial.yaml, rendered into window.IOTONE_SPATIAL. */
(function () {
  var studies = window.IOTONE_SPATIAL || [];
  if (!studies.length) return;
  var base = '/images/design2026/spatial/v';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function pick() { return Math.floor(Math.random() * studies.length); }
  function label(s) { return 'V' + s.v + ' · ' + s.en + (s.ja ? ' ' + s.ja : ''); }

  document.querySelectorAll('[data-spatial-hero]').forEach(function (video) {
    var i = typeof window.IOTONE_SPATIAL_PICK === 'number' ? window.IOTONE_SPATIAL_PICK : pick();
    var caption = document.querySelector('[data-spatial-caption]');
    function show(k) {
      var s = studies[k];
      video.poster = base + s.v + '.jpg';
      if (!reduce) { video.src = base + s.v + '.mp4'; video.play().catch(function () {}); }
      video.setAttribute('aria-label', 'IoTone Japan spatial mark, ' + label(s));
      if (caption) caption.textContent = label(s);
    }
    show(i);
    video.addEventListener('click', function () { i = (i + 1) % studies.length; show(i); });
  });

  document.querySelectorAll('[data-spatial-still]').forEach(function (el) {
    el.style.setProperty('--x-spatial-still', 'url(' + base + studies[pick()].v + '.jpg)');
  });

  var lazy = document.querySelectorAll('[data-spatial-lazy]');
  if (reduce || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var v = e.target;
      if (e.isIntersecting) { if (!v.src) v.src = v.dataset.src; v.play().catch(function () {}); }
      else v.pause();
    });
  }, { rootMargin: '100px' });
  lazy.forEach(function (v) { io.observe(v); });
})();
