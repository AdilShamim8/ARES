/* AI Research Universe — theme toggle component.
   CSS custom properties already respond to prefers-color-scheme; this adds a
   manual override (auto | light | dark) persisted in localStorage, applied via
   the data-theme attribute that academy.css's dark block keys off. */
(function () {
  "use strict";
  var KEY = "aiResearchUniverse.theme";
  function current() { return localStorage.getItem(KEY) || "auto"; }
  function apply(mode) {
    document.documentElement.setAttribute("data-theme", mode);
    localStorage.setItem(KEY, mode);
  }
  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("theme-toggle");
    if (!btn) return;
    apply(current());
    function label() { return "Theme: " + current(); }
    btn.textContent = label();
    btn.setAttribute("aria-pressed", "false");
    btn.addEventListener("click", function () {
      var order = ["auto", "light", "dark"];
      var next = order[(order.indexOf(current()) + 1) % order.length];
      apply(next);
      btn.textContent = label();
    });
  });
})();
