/* Sabaidee — interactions légères, sans dépendance */
(function () {
  'use strict';

  var header = document.querySelector('.site-header');
  var mobileBar = document.getElementById('mobile-bar');
  var solidAlways = header && header.classList.contains('site-header--solid');

  /* En-tête opaque au scroll + barre mobile */
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header && !solidAlways) header.classList.toggle('is-solid', y > 40);
    if (mobileBar) mobileBar.classList.toggle('is-visible', y > 420);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  var toggle = document.querySelector('.nav__toggle');
  var panel = document.getElementById('nav-panel');
  if (toggle && panel) {
    var useEl = toggle.querySelector('use');
    function setOpen(open) {
      panel.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
      if (useEl) useEl.setAttribute('href', 'assets/img/icons.svg#' + (open ? 'i-x' : 'i-menu'));
      if (open && header) header.classList.add('is-solid');
      else onScroll();
    }
    toggle.addEventListener('click', function () { setOpen(toggle.getAttribute('aria-expanded') !== 'true'); });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { setOpen(false); toggle.focus(); }
    });
  }

  /* Apparition au scroll */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* Horaires : jour courant + statut ouvert/fermé (heure de Paris) */
  var hours = document.getElementById('hours');
  var status = document.getElementById('open-status');
  if (hours) {
    var parts = {};
    try {
      new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Paris', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false })
        .formatToParts(new Date()).forEach(function (p) { parts[p.type] = p.value; });
    } catch (e) { /* navigateur ancien : heure locale */ }
    var days = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
    var now = new Date();
    var day = parts.weekday in days ? days[parts.weekday] : now.getDay();
    var mins = parts.hour ? (parseInt(parts.hour, 10) % 24) * 60 + parseInt(parts.minute, 10) : now.getHours() * 60 + now.getMinutes();

    var row = hours.querySelector('tr[data-day="' + day + '"]');
    if (row) row.classList.add('is-today');

    if (status) {
      var services = [[12 * 60, 14 * 60 + 30], [19 * 60, 22 * 60 + 30]];
      var openDay = day >= 2 && day <= 6;
      var open = openDay && services.some(function (s) { return mins >= s[0] && mins < s[1]; });
      var msg;
      if (open) {
        msg = 'Ouvert maintenant';
      } else if (openDay && mins < services[0][0]) {
        msg = 'Fermé · ouvre à 12h00';
      } else if (openDay && mins >= services[0][1] && mins < services[1][0]) {
        msg = 'Fermé · réouvre à 19h00';
      } else {
        msg = 'Fermé · ouvre ' + (day === 6 || day === 0 ? 'mardi' : day === 1 ? 'demain' : 'demain') + ' à 12h00';
      }
      status.textContent = msg;
      status.classList.add(open ? 'is-open' : 'is-closed');
    }
  }

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
