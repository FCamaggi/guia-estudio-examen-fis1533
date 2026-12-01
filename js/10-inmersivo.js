/* Immersive reading mode for the express guide: hides navigation chrome, centers the column,
   tries fullscreen and shows a reading-progress bar. Toggle with any [data-immersive] button; Esc exits. */
(function () {
  "use strict";
  var KEY = "fis1533-immersive";
  var root = document.documentElement;
  var exitBtn, bar;

  function ensureChrome() {
    if (exitBtn) return;
    exitBtn = document.createElement("button");
    exitBtn.type = "button";
    exitBtn.className = "xp-exit";
    exitBtn.textContent = "Salir del modo inmersivo";
    exitBtn.addEventListener("click", function () { set(false); });
    bar = document.createElement("div");
    bar.className = "xp-progress";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    document.body.appendChild(exitBtn);
  }

  function progress() {
    if (!bar || !root.classList.contains("xp-immersive")) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0) + "%";
  }

  function set(on) {
    ensureChrome();
    root.classList.toggle("xp-immersive", on);
    try { localStorage.setItem(KEY, on ? "1" : "0"); } catch (e) { /* storage blocked */ }
    var fs = document.fullscreenElement || document.webkitFullscreenElement;
    try {
      if (on && !fs && root.requestFullscreen) root.requestFullscreen().catch(function () {});
      else if (!on && fs && document.exitFullscreen) document.exitFullscreen().catch(function () {});
    } catch (e) { /* fullscreen unsupported (iOS Safari): the layout change alone is enough */ }
    document.querySelectorAll("[data-immersive]").forEach(function (b) { b.setAttribute("aria-pressed", on ? "true" : "false"); });
    progress();
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-immersive]");
    if (b) { e.preventDefault(); set(!root.classList.contains("xp-immersive")); }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && root.classList.contains("xp-immersive")) set(false);
  });
  document.addEventListener("fullscreenchange", function () {
    // Leaving fullscreen with the system gesture keeps the calm layout; only the button or Esc exits it.
    progress();
  });
  window.addEventListener("scroll", progress, { passive: true });
  window.addEventListener("resize", progress);

  function boot() {
    var saved = false;
    try { saved = localStorage.getItem(KEY) === "1"; } catch (e) { /* storage blocked */ }
    if (saved) { ensureChrome(); root.classList.add("xp-immersive"); progress(); }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
