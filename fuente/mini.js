(function () {
  var D = document, R = D.documentElement; R.classList.add('js');
  function $(s) { return D.querySelector(s); } function $$(s) { return [].slice.call(D.querySelectorAll(s)); }
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('ya'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' }) : null;
  $$('.sube').forEach(function (el) { if (io) io.observe(el); else el.classList.add('ya'); }); setTimeout(function () { $$('.sube').forEach(function (el) { el.classList.add('ya'); }); }, 5000);
  var bt = $('#tema'); try { var g = localStorage.getItem('fbe-web-tema'); if (g === 'dark' || g === 'light') R.dataset.theme = g; } catch (e) {}
  if (bt) bt.addEventListener('click', function () { var osc = R.dataset.theme ? R.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; function cambia() { R.dataset.theme = osc ? 'light' : 'dark'; try { localStorage.setItem('fbe-web-tema', R.dataset.theme); } catch (e) {} }
    if (!D.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches || R.classList.contains('quieto')) { cambia(); return; }
    var r = bt.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, rad = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)); R.classList.add('vt-tema');
    var t = D.startViewTransition(cambia); t.ready.then(function () { R.animate({ clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + rad + 'px at ' + x + 'px ' + y + 'px)'] }, { duration: 600, easing: 'cubic-bezier(.2,.7,.2,1)', pseudoElement: '::view-transition-new(root)' }); }).catch(function () {}); t.finished.then(function () { R.classList.remove('vt-tema'); }, function () { R.classList.remove('vt-tema'); }); });
  var cab = $('.cab'), av = $('#avance'), fijo = $('#fijo'), cierre = $('.cierre'), arr = $('#arriba'), antes = 0;
  function mirar() { var y = window.scrollY || 0, alto = R.scrollHeight - innerHeight; if (av) av.style.transform = 'scaleX(' + (alto > 0 ? Math.min(1, y / alto) : 0) + ')'; cab.classList.toggle('fina', y > 80); if (!$('.menu[open]')) cab.classList.toggle('oculta', y > 500 && y > antes + 4); if (y < antes - 4) cab.classList.remove('oculta'); if (fijo) fijo.classList.toggle('ver', y > 500 && (!cierre || cierre.getBoundingClientRect().top > innerHeight)); if (arr) arr.classList.toggle('ver', y > 1400); antes = y; }
  addEventListener('scroll', mirar, { passive: true }); mirar();
  var menu = $('.menu'); if (menu) menu.addEventListener('click', function (e) { if (e.target.tagName === 'A') menu.open = false; });
})();

/* 149 (22/12/2026). Guias gratuitas: en la tira de temas, que se queda arriba, marca el que se esta viendo */
(function () {
  var n = document.querySelector('.pag-guias-gratis .pr-i'); if (!n) return;
  var as = [].slice.call(n.querySelectorAll('a[href^="#"]')), gs = as.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); }), ult = -1, pend = false;
  function mira() {
    pend = false; var lim = 64 + n.offsetHeight + 30, act = 0;   /* cabecera (64) + la tira + un margen: vale con la cabecera a la vista o escondida */
    gs.forEach(function (g, i) { if (g && g.getBoundingClientRect().top <= lim) act = i; });
    if (act === ult) return; ult = act;
    as.forEach(function (a, i) { if (i === act) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    if (n.scrollWidth > n.clientWidth) n.scrollLeft = Math.max(0, as[act].offsetLeft - 20);
  }
  addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(mira); } }, { passive: true }); mira();
})();

/* 96 (22/12/2026). Panel de resultado en espera: mientras el numero grande es solo una raya, el panel lleva .res-espera (equi.css lo deja mas discreto) */
(function () {
  [].forEach.call(document.querySelectorAll('.tool-res'), function (q) {
    var g = [].filter.call(q.children, function (e) { return e.classList.contains('res-grande'); })[0]; if (!g || !window.MutationObserver) return;   /* solo si el numero es hijo directo: el del cronometro de Equilibrio va dentro del reloj y no se toca */
    function v() { q.classList.toggle('res-espera', /^[\u2013\u2014-]/.test(g.textContent.replace(/\s+/g, ''))); }
    v(); new MutationObserver(v).observe(g, { childList: true, characterData: true, subtree: true });
  });
})();

/* 85 (22/12/2026). Glosario al margen: en ordenador, la definicion del termino que se esta leyendo sale en la columna de al lado */
(function () {
  var lado = document.querySelector('.art-lado'), ts = [].slice.call(document.querySelectorAll('.art a.gl[title]'));
  if (!lado || !ts.length || !window.IntersectionObserver || !window.matchMedia) return;
  var mq = matchMedia('(min-width: 1000px)'), nota = null, vis = [], act = null;
  function pinta() {
    var t = vis[0] || null;
    /* solo si la columna, con la nota, cabe entera en la pantalla (va pegada arriba y no se puede desplazar) */
    if (t && (parseFloat(getComputedStyle(lado).top) || 88) + lado.offsetHeight > innerHeight - 8) t = null;
    if (t === act) return;
    if (act) act.classList.remove('gl-act'); act = t;
    if (!t) { nota.classList.remove('ver'); return; }
    nota.querySelector('b').textContent = t.textContent; nota.querySelector('span').textContent = t.getAttribute('title');
    nota.classList.add('ver'); t.classList.add('gl-act');
  }
  function arma() {
    if (nota || !mq.matches || getComputedStyle(lado).position !== 'sticky') return;
    nota = document.createElement('aside'); nota.className = 'gl-nota'; nota.setAttribute('aria-hidden', 'true');
    nota.innerHTML = '<small>Glosario</small><b></b><span></span>'; lado.appendChild(nota);
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { var i = vis.indexOf(e.target); if (e.isIntersecting && i < 0) vis.push(e.target); if (!e.isIntersecting && i >= 0) vis.splice(i, 1); });
      vis.sort(function (a, b) { return a.getBoundingClientRect().top - b.getBoundingClientRect().top; }); pinta();
    }, { rootMargin: '-15% 0px -30% 0px' });
    ts.forEach(function (t) { io.observe(t); });
  }
  arma(); if (mq.addEventListener) mq.addEventListener('change', arma);
})();
