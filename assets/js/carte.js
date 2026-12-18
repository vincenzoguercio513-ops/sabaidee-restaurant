/* Carte : onglets de catégories synchronisés au scroll + recherche */
(function () {
  'use strict';

  var nav = document.getElementById('menu-nav');
  var sections = Array.prototype.slice.call(document.querySelectorAll('[data-menu-section]'));
  if (!nav || !sections.length) return;
  var links = Array.prototype.slice.call(nav.querySelectorAll('a'));

  function setActive(id) {
    links.forEach(function (a) {
      var on = a.getAttribute('href') === '#' + id;
      a.classList.toggle('is-active', on);
      if (on) {
        a.setAttribute('aria-current', 'true');
        var list = nav;
        var left = a.offsetLeft - list.clientWidth / 2 + a.clientWidth / 2;
        list.scrollTo({ left: left, behavior: 'smooth' });
      } else {
        a.removeAttribute('aria-current');
      }
    });
  }

  /* Scroll-spy */
  var current = null;
  function spy() {
    var hd = document.querySelector('.head'), mn = document.querySelector('.menu-nav');
    var offset = (hd ? hd.offsetHeight : 72) + (mn ? mn.offsetHeight : 60) + 16;
    var active = null;
    sections.forEach(function (s) {
      if (s.hidden) return;
      if (s.getBoundingClientRect().top - offset <= 0) active = s.id;
    });
    if (!active) {
      var first = sections.filter(function (s) { return !s.hidden; })[0];
      active = first ? first.id : null;
    }
    if (active && active !== current) { current = active; setActive(active); }
  }
  window.addEventListener('scroll', spy, { passive: true });
  spy();

  /* Recherche */
  var input = document.getElementById('menu-search');
  var empty = document.getElementById('menu-empty');
  var count = document.getElementById('search-count');
  function norm(s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  var items = Array.prototype.slice.call(document.querySelectorAll('.menu-item'));
  items.forEach(function (li) { li._s = norm(li.getAttribute('data-search') || ''); });

  var t;
  function filter() {
    var q = norm(input.value.trim());
    var shown = 0;
    items.forEach(function (li) {
      var ok = !q || li._s.indexOf(q) !== -1;
      li.hidden = !ok;
      if (ok) shown++;
    });
    sections.forEach(function (s) {
      var any = s.querySelector('.menu-item:not([hidden])');
      s.hidden = !any;
    });
    links.forEach(function (a) {
      var sec = document.getElementById(a.getAttribute('href').slice(1));
      a.parentElement.hidden = sec ? sec.hidden : false;
    });
    document.body.classList.toggle('search-active', !!q);
    empty.classList.toggle('is-visible', shown === 0);
    count.textContent = q ? shown + ' plat' + (shown > 1 ? 's' : '') + ' trouvé' + (shown > 1 ? 's' : '') : '';
    spy();
  }
  if (input) {
    input.addEventListener('input', function () { clearTimeout(t); t = setTimeout(filter, 120); });
  }
})();
