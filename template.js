// One menu behavior for every page: hamburger toggles, press outside closes.
(function () {
  if (window.__tMenuBound) return; window.__tMenuBound = true;
  var btn = document.querySelector('.t-menu-btn');
  var menu = document.querySelector('.t-menu');
  if (!btn || !menu) return;
  // Utility rows (WMATA Search/SmartTrip style, adapted): Call + Get Estimate.
  if (!menu.querySelector('.t-menu-utility')) {
    var u = document.createElement('div'); u.className = 't-menu-utility';
    u.innerHTML = '<a href="tel:+12029469600">Call (202) 946-9600</a>' +
      '<a href="https://clienthub.getjobber.com/hubs/9bf5d7a5-426a-4bbe-bc80-74c447fd4c07/public/requests/5087348/embedded_new">Get Estimate</a>';
    menu.appendChild(u);
  }
  function setIcon(open) { btn.textContent = open ? '\u2715' : '\u2630';
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Menu'); }
  function close() { menu.hidden = true; menu.style.removeProperty('display'); btn.setAttribute('aria-expanded', 'false'); setIcon(false); }
  btn.addEventListener('click', function (e) {
    e.stopPropagation();
    var open = menu.hidden;
    menu.style.removeProperty('display'); menu.hidden = !open;
    btn.setAttribute('aria-expanded', String(open)); setIcon(open);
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
  if (location.hash === "#menu-open") { menu.hidden = false; btn.setAttribute("aria-expanded", "true"); setIcon(true); }
})();
