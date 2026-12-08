// Kryvex Video Studio: tiny deterministic timeline engine.
// Each scene page defines window.SCENE = { duration, fps, render(t) }.
// The renderer calls window.__seek(t) for every frame, so animation is
// frame-exact and reproducible (no wall-clock timing).
(function () {
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = {
    linear: x => x,
    out: x => 1 - Math.pow(1 - x, 3),
    inOut: x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
    back: x => { const c = 1.70158, c3 = c + 1; return 1 + c3 * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); },
  };
  // progress 0..1 of a tween that starts at `start` and lasts `dur` seconds
  const p = (t, start, dur, e = 'out') => ease[e](clamp((t - start) / dur));
  // fade in at `a`, fade out at `b` (window visibility helper)
  const win = (t, a, b, fin = 0.4, fout = 0.4) =>
    Math.min(p(t, a, fin, 'out'), 1 - p(t, b - fout, fout, 'inOut'));
  const lerp = (a, b, k) => a + (b - a) * k;
  const $ = s => document.querySelector(s);
  const $$ = s => [...document.querySelectorAll(s)];
  const set = (el, o) => { if (typeof el === 'string') el = $(el); Object.assign(el.style, o); };
  // typewriter: returns the first n chars of str at time t
  const type = (t, start, str, cps = 14) =>
    str.slice(0, Math.floor(clamp((t - start) * cps, 0, str.length)));

  window.K = { clamp, ease, p, win, lerp, $, $$, set, type };
  window.__seek = t => window.SCENE.render(t);
})();
