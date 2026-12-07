/* Constellation brick field for the hero background.
   Small warm pockets of bricks glow together, then the pocket moves on.
   Amber only. No pointer effect, no sweeping wave. Respects reduced motion. */
(function () {
  "use strict";
  var field = document.getElementById("hero-field");
  if (!field) return;

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var CELL = 60;
  var cols = 0, rows = 0, bricks = [], timers = [];

  function rc(i) { return { r: (i / cols) | 0, c: i % cols }; }
  function idx(r, c) { return (r < 0 || c < 0 || r >= rows || c >= cols) ? -1 : r * cols + c; }

  function clearTimers() {
    for (var i = 0; i < timers.length; i++) { clearTimeout(timers[i]); clearInterval(timers[i]); }
    timers = [];
  }

  function build() {
    var w = field.clientWidth, h = field.clientHeight;
    if (!w || !h) return;
    cols = Math.max(6, Math.round(w / CELL));
    rows = Math.max(4, Math.round(h / CELL));
    field.style.gridTemplateColumns = "repeat(" + cols + ", 1fr)";
    field.innerHTML = "";
    bricks = [];
    for (var i = 0; i < cols * rows; i++) {
      var b = document.createElement("span");
      b.className = "brick";
      var g = document.createElement("i");
      g.className = "glow";
      b.appendChild(g);
      field.appendChild(b);
      bricks.push(b);
    }
  }

  function litFor(b, cls, ms) {
    if (!b) return;
    b.classList.add(cls);
    timers.push(setTimeout(function () { b.classList.remove(cls); }, ms));
  }

  function pocket() {
    if (!bricks.length) return;
    var center = (Math.random() * bricks.length) | 0;
    var p = rc(center);
    var picks = [[0, 0], [-1, 0], [0, 1], [1, 1], [-1, -1], [1, -1], [0, 2]];
    picks.forEach(function (d, k) {
      if (Math.random() <= 0.25) return;
      var b = bricks[idx(p.r + d[0], p.c + d[1])];
      var cls = Math.random() > 0.5 ? "lit" : "soft";
      timers.push(setTimeout(function () {
        litFor(b, cls, 3400 + Math.random() * 2600);
      }, k * 180));
    });
  }

  function start() {
    clearTimers();
    for (var i = 0; i < bricks.length; i++) bricks[i].className = "brick";
    if (reduce) {
      var n = Math.max(4, (bricks.length / 44) | 0);
      for (var j = 0; j < n; j++) {
        var b = bricks[(Math.random() * bricks.length) | 0];
        if (b) b.classList.add(Math.random() > 0.5 ? "lit" : "soft");
      }
      return;
    }
    pocket();
    timers.push(setInterval(pocket, 2600));
  }

  build();
  start();

  var rz;
  window.addEventListener("resize", function () {
    clearTimeout(rz);
    rz = setTimeout(function () { build(); start(); }, 200);
  });
})();
