(function () {
  var panel = document.querySelector('.mnav');
  var openBtn = document.querySelector('.burger');
  var closeBtn = document.querySelector('.mnav__close');
  function setOpen(on) {
    if (!panel) return;
    panel.classList.toggle('is-open', on);
    document.documentElement.style.overflow = on ? 'hidden' : '';
    openBtn && openBtn.setAttribute('aria-expanded', on ? 'true' : 'false');
    if (on && closeBtn) closeBtn.focus(); else if (openBtn) openBtn.focus();
  }
  openBtn && openBtn.addEventListener('click', function () { setOpen(true); });
  closeBtn && closeBtn.addEventListener('click', function () { setOpen(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && panel && panel.classList.contains('is-open')) setOpen(false);
  });

  var form = document.querySelector('.form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      form.classList.add('is-sent');
      form.reset();
    });
  }
})();

(function () {
  var root = document.querySelector('.hs');
  if (!root) return;
  var slides = root.querySelectorAll('.hs__slide');
  var dots = root.querySelectorAll('.hs__dots button');
  var MS = 6000, i = 0, timer = null;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function show(n) {
    slides[i].classList.remove('is-active'); slides[i].setAttribute('aria-hidden', 'true');
    slides[i].querySelectorAll('a').forEach(function (a) { a.tabIndex = -1; });
    dots[i].classList.remove('is-active');
    i = (n + slides.length) % slides.length;
    var img = slides[i].querySelector('img'); if (img) img.loading = 'eager';
    slides[i].classList.add('is-active'); slides[i].removeAttribute('aria-hidden');
    slides[i].querySelectorAll('a').forEach(function (a) { a.removeAttribute('tabindex'); });
    dots[i].classList.add('is-active');
  }
  function start() { clearInterval(timer); if (!reduce) timer = setInterval(function () { show(i + 1); }, MS); }
  function go(n) { show(n); start(); }
  root.querySelector('.hs__next').addEventListener('click', function () { go(i + 1); });
  root.querySelector('.hs__prev').addEventListener('click', function () { go(i - 1); });
  dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); }); });
  root.addEventListener('mouseenter', function () { clearInterval(timer); });
  root.addEventListener('mouseleave', start);
  var x0 = null;
  root.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  root.addEventListener('touchend', function (e) {
    if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) go(dx < 0 ? i + 1 : i - 1);
  });
  document.addEventListener('visibilitychange', function () { if (document.hidden) clearInterval(timer); else start(); });
  // preload next images
  window.addEventListener('load', function () { slides.forEach(function (s) { var im = s.querySelector('img'); if (im) im.loading = 'eager'; }); });
  start();
})();
