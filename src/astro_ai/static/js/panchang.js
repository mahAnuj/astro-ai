/* /panchang: the yellow mark moves with the clock, and the Moon's slider walks through the thirty tithis. The page says all of it
   in words without this file. */
(function () {
  'use strict';
  function place(el, from, to) {
    var share = (Date.now() / 1000 - from) / (to - from) * 100;
    el.style.display = share >= 0 && share <= 100 ? '' : 'none';
    el.style.left = share.toFixed(2) + '%';
  }
  function tick() {
    document.querySelectorAll('[data-lines]').forEach(function (box) {
      var t = box.getAttribute('data-lines').split(',').map(Number);
      box.querySelectorAll('[data-now]').forEach(function (el) { place(el, t[0], t[1]); });
    });
    document.querySelectorAll('[data-now-day]').forEach(function (el) {
      var t = el.getAttribute('data-now-day').split(',').map(Number);
      place(el, t[0], t[1]);
    });
  }
  /* The unlit part of the Moon at a Sun-Moon angle. The same arcs as moon_dark() in day_lines.py. */
  function dark(angle, x, y, r) {
    var c = Math.cos(angle * Math.PI / 180), waxing = angle < 180;
    return 'M' + x + ' ' + (y - r) + 'A' + r + ' ' + r + ' 0 0 ' + (waxing ? 0 : 1) + ' ' + x + ' ' + (y + r) +
      'A' + Math.abs(c * r).toFixed(2) + ' ' + r + ' 0 0 ' + (waxing === (c > 0) ? 0 : 1) + ' ' + x + ' ' + (y - r) + 'z';
  }
  function moon(box) {
    var set = JSON.parse(box.getAttribute('data-moon')), bar = box.querySelector('input'), path = box.querySelector('[data-moon-dark]'), face = box.querySelector('[data-moon-face]');
    var name = box.querySelector('[data-moon-line] strong'), number = box.querySelector('[data-moon-line] span'), first = bar.value;
    bar.disabled = false;
    bar.addEventListener('input', function () {
      var i = Number(bar.value);
      var angle = bar.value === first ? set.angle : i * 12 + 6;
      path.setAttribute('d', dark(angle, 100, 100, 97));
      /* The picture is lit from the left; a waxing Moon is lit on the right. */
      if (angle < 180) face.setAttribute('transform', 'matrix(-1 0 0 1 200 0)'); else face.removeAttribute('transform');
      name.textContent = set.names[i];
      number.textContent = i + 1;
      bar.setAttribute('aria-valuetext', set.names[i]);
    });
  }
  document.querySelectorAll('[data-moon]').forEach(moon);
  tick();
  setInterval(tick, 60000);
})();
