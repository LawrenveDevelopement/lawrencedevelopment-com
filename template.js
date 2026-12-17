// One menu behavior for every page: hamburger toggles, press outside closes.
(function () {
  if (window.__tMenuBound) return; window.__tMenuBound = true;
  var btn = document.querySelector('.t-menu-btn');
  var menu = document.querySelector('.t-menu');
  if (!btn || !menu) return;
  function close() { menu.hidden = true; menu.style.removeProperty('display'); btn.setAttribute('aria-expanded', 'false'); }
  btn.addEventListener('click', function (e) {
    e.stopPropagation();
    var open = menu.hidden;
    menu.style.removeProperty('display'); menu.hidden = !open;
    btn.setAttribute('aria-expanded', String(open));
  });
  document.addEventListener('click', function (e) {
    if (!menu.hidden && !e.target.closest('.t-menu,.t-menu-btn')) close();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { close(); btn.focus(); }
  });
  menu.addEventListener('click', function (e) {
    if (e.target.closest('a')) close();
  });
  if (location.hash === "#menu-open") { menu.hidden = false; btn.setAttribute("aria-expanded", "true"); }
})();
