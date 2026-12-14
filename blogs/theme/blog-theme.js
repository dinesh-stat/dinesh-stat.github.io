// Portfolio theme for blog posts: keeps a post's light/dark mode in step with
// the site. Added to every blogs/*.html file in _site by _scripts/theme_blogs.py.
(function () {
  var root = document.documentElement;
  var inFrame = window.self !== window.top;
  if (inFrame) root.classList.add("in-frame");

  // Inside the site's frame: follow the parent page's body class.
  function parentDark() {
    try {
      var b = window.parent.document.body;
      if (!b) return null;
      if (b.classList.contains("quarto-dark")) return true;
      if (b.classList.contains("quarto-light")) return false;
    } catch (e) { /* not same-origin */ }
    return null;
  }

  // Opened on its own: use the choice saved by the site's toggle
  // ("default" = light, "alternate" = dark), else the reader's system setting,
  // which is what the site itself does.
  function savedDark() {
    try {
      var v = window.localStorage.getItem("quarto-color-scheme");
      if (v === "alternate") return true;
      if (v === "default") return false;
    } catch (e) {}
    return !!(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
  }

  function apply() {
    var d = inFrame ? parentDark() : null;
    if (d === null) d = savedDark();
    root.setAttribute("data-theme", d ? "dark" : "light");
  }

  apply();
  if (inFrame) {
    try {
      new MutationObserver(apply).observe(window.parent.document.body, {
        attributes: true, attributeFilter: ["class"]
      });
    } catch (e) {}
  }
})();
