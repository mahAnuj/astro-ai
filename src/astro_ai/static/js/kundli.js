/* /kundli: the sky that folds into the chart, and the houses a reader can press. Drawing is sky.js's. */
(function () {
  'use strict';
  var calm = matchMedia('(prefers-reduced-motion: reduce)');

  /* Houses: a cell of the chart or a number under it shows that house's panel. */
  document.querySelectorAll('[data-houses]').forEach(function (box) {
    var controls = document.querySelectorAll('[data-house]');
    function show(n) {
      controls.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-house') === n ? 'true' : 'false'); });
      box.querySelectorAll('[data-house-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-house-panel') !== n; });
    }
    controls.forEach(function (c) {
      var n = c.getAttribute('data-house');
      c.addEventListener('click', function () { show(n); });
      if (c.tagName.toLowerCase() !== 'button') {
        c.addEventListener('keydown', function (e) {
          if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(n); }
        });
      }
    });
    show('1');
  });

  function picture(url) {
    return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = url; });
  }

  function sky(box) {
    var set = JSON.parse(box.getAttribute('data-kundli-sky')), place = box.querySelector('[data-kundli-canvas]');
    var steps = box.querySelectorAll('[data-fold]'), lines = box.querySelectorAll('[data-fold-line]');
    var canvas = document.createElement('canvas'), pen = canvas.getContext && canvas.getContext('2d');
    if (!pen || !window.Sky) { box.style.display = 'none'; return; }
    canvas.setAttribute('aria-hidden', 'true');
    canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%';
    var size = 0, at = 0, run = 0, coins, globes;
    function paint() {
      if (size) window.Sky.draw(pen, size, size, { m: at, pos: set.pos, lag: set.lag, turn: 0, asp: 1, up: 0.05, east: true, names: set.names, you: set.you, font: 'Hind,sans-serif', coins: coins, globes: globes });
    }
    function fit() {
      var w = place.getBoundingClientRect().width, r = Math.min(2, devicePixelRatio || 1);
      if (!w || Math.abs(w - size) < 1) return;
      size = w; canvas.width = canvas.height = w * r; pen.setTransform(r, 0, 0, r, 0, 0); paint();
    }
    function go(to) {
      steps.forEach(function (b) { b.setAttribute('aria-pressed', Number(b.getAttribute('data-fold')) === to ? 'true' : 'false'); });
      lines.forEach(function (p) { p.hidden = Number(p.getAttribute('data-fold-line')) !== to; });
      var from = at, began = performance.now(), mine = ++run, length = 1500 * Math.abs(to - from);
      if (calm.matches || !length) { at = to; paint(); return; }
      requestAnimationFrame(function step(now) {
        if (mine !== run || !canvas.isConnected) return;
        var q = Math.min(1, Math.max(0, (now - began) / length));
        at = from + (to - from) * q; paint();
        if (q < 1) requestAnimationFrame(step);
      });
    }
    Promise.all([picture(set.coins), picture(set.globes), document.fonts ? document.fonts.load('600 15px Hind', 'Sun सूर्य').catch(function () { return 0; }) : 0]).then(function (got) {
      coins = got[0]; globes = got[1]; place.append(canvas); fit();
      steps.forEach(function (b) { b.disabled = false; b.addEventListener('click', function () { go(Number(b.getAttribute('data-fold'))); }); });
      if ('ResizeObserver' in window) new ResizeObserver(fit).observe(place);
    }).catch(function () { box.style.display = 'none'; });
  }
  document.querySelectorAll('[data-kundli-sky]').forEach(sky);
})();
