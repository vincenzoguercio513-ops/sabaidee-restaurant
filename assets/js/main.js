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

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Découpe des titres en lettres */
  document.querySelectorAll('[data-split]').forEach(function (el) {
    var text = el.textContent;
    el.setAttribute('aria-label', text);
    el.textContent = '';
    var n = 0;
    text.split(' ').forEach(function (word, w) {
      if (w > 0) {
        var sp = document.createElement('span');
        sp.className = 'ch sp'; sp.setAttribute('aria-hidden', 'true'); sp.textContent = ' ';
        sp.style.setProperty('--c', n++);
        el.appendChild(sp);
      }
      var wrap = document.createElement('span');
      wrap.className = 'word'; wrap.setAttribute('aria-hidden', 'true');
      Array.prototype.forEach.call(word, function (c) {
        var s = document.createElement('span');
        s.className = 'ch'; s.style.setProperty('--c', n++); s.textContent = c;
        wrap.appendChild(s);
      });
      el.appendChild(wrap);
    });
  });

  /* Ouverture : animation d'entrée */
  requestAnimationFrame(function () {
    document.body.classList.add('is-loaded');
    document.querySelectorAll('.opening [data-split]').forEach(function (el) { el.classList.add('is-in'); });
  });

  /* Apparitions lentes au défilement */
  var reveals = document.querySelectorAll('.reveal, .reveal-img, .reveal-zoom, [data-split-scroll], .menu-call');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* Défilement fluide + parallaxe */
  var lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new window.Lenis({ duration: 1.35, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true, anchors: { offset: -80 } });
    function raf(time) { lenis.raf(time); requestAnimationFrame(raf); }
    requestAnimationFrame(raf);
  }

  var speeds = Array.prototype.slice.call(document.querySelectorAll('[data-speed], [data-spin], [data-drift]'));
  var fade = document.querySelector('[data-fade]');
  var ticking = false;
  function parallax() {
    ticking = false;
    var vh = window.innerHeight;
    var y = window.scrollY || window.pageYOffset;
    speeds.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var d = (r.top + r.height / 2) - vh / 2;
      if (el.dataset.speed) el.style.setProperty('--py', (-d * parseFloat(el.dataset.speed)).toFixed(1) + 'px');
      if (el.dataset.spin) el.style.setProperty('--rot', (d / vh * parseFloat(el.dataset.spin)).toFixed(2) + 'deg');
      if (el.dataset.drift) el.style.setProperty('--px', (d * parseFloat(el.dataset.drift)).toFixed(1) + 'px');
    });
    if (fade) {
      var p = Math.min(1, y / (vh * 0.8));
      fade.style.setProperty('--fade', (1 - p).toFixed(3));
      fade.style.setProperty('--fy', (y * 0.35).toFixed(1) + 'px');
    }
  }
  if (!reduce) {
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(parallax); } }, { passive: true });
    window.addEventListener('resize', parallax);
    parallax();
  }

  /* Rail des incontournables */
  var rail = document.getElementById('rail');
  if (rail) {
    var prev = document.querySelector('[data-rail="prev"]');
    var next = document.querySelector('[data-rail="next"]');
    function step() { var c = rail.querySelector('.dish-card'); return c ? c.getBoundingClientRect().width + 28 : 320; }
    function update() {
      if (prev) prev.disabled = rail.scrollLeft < 8;
      if (next) next.disabled = rail.scrollLeft + rail.clientWidth > rail.scrollWidth - 8;
    }
    if (prev) prev.addEventListener('click', function () { rail.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
    if (next) next.addEventListener('click', function () { rail.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
    rail.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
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
      var openDay = day !== 1; /* fermé le lundi */
      var open = openDay && services.some(function (s) { return mins >= s[0] && mins < s[1]; });
      var msg;
      if (open) {
        msg = 'Ouvert maintenant';
      } else if (openDay && mins < services[0][0]) {
        msg = 'Fermé · ouvre à 12h00';
      } else if (openDay && mins >= services[0][1] && mins < services[1][0]) {
        msg = 'Fermé · réouvre à 19h00';
      } else {
        msg = 'Fermé · ouvre ' + (day === 0 ? 'mardi' : 'demain') + ' à 12h00';
      }
      status.textContent = msg;
      status.classList.add(open ? 'is-open' : 'is-closed');
    }
  }

  /* Plan Google Maps : chargé seulement après accord (cookies tiers) */
  var map = document.getElementById('map');
  if (map) {
    var KEY = 'sbd-maps-ok';
    var gate = map.innerHTML;
    var revoke = document.getElementById('map-revoke');
    var store = function (v) { try { v ? localStorage.setItem(KEY, '1') : localStorage.removeItem(KEY); } catch (e) {} };
    var agreed = function () { try { return localStorage.getItem(KEY) === '1'; } catch (e) { return false; } };
    var showMap = function () {
      map.innerHTML = '';
      var f = document.createElement('iframe');
      f.title = 'Plan : Sa Bai Dee, 71 avenue Charles Rouxel, Pontault-Combault';
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      f.src = map.getAttribute('data-src');
      map.appendChild(f);
      map.classList.add('is-on');
      if (revoke) revoke.hidden = false;
    };
    var bindGate = function () {
      var btn = document.getElementById('map-accept');
      if (btn) btn.addEventListener('click', function () { store(true); showMap(); });
    };
    if (agreed()) showMap(); else bindGate();
    if (revoke) revoke.querySelector('button').addEventListener('click', function () {
      store(false);
      map.innerHTML = gate;
      map.classList.remove('is-on');
      revoke.hidden = true;
      bindGate();
    });
  }

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
