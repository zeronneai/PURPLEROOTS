/* Purple Roots landing pages: video players and the one form (same Apps Script endpoint as the rest of the site). */
(function () {
  'use strict';
  var d = document, L = d.documentElement.lang === 'es' ? 'es' : 'en';
  var T = { en: { all: 'Please fill in every field.', sending: 'Sending...', err: 'Something went wrong. Please try again, or message us on WhatsApp.', h: 'Got it.', p: 'We will contact you soon to set your 15-minute call.' },
    es: { all: 'Llena todos los campos, por favor.', sending: 'Enviando...', err: 'Algo falló. Inténtalo de nuevo o escríbenos por WhatsApp.', h: 'Listo.', p: 'Te contactamos pronto para agendar tu llamada de 15 minutos.' } }[L];
  function track(n) { try { if (window.fbq) fbq('trackCustom', n); if (window.gtag) gtag('event', n); } catch (e) {} }
  var rm = false, save = false; try { rm = matchMedia('(prefers-reduced-motion: reduce)').matches; save = !!(navigator.connection && navigator.connection.saveData); } catch (e) {}

  /* silent previews play only while on screen */
  if ('IntersectionObserver' in window && !rm && !save) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) {
      var v = e.target; if (!e.isIntersecting) { v.pause(); return; }
      if (!v.src) v.src = v.getAttribute('data-src');
      var p = v.play(); if (p && p.then) p.then(function () { v.classList.add('on'); }).catch(function () {});
    }); }, { threshold: 0.35 });
    [].forEach.call(d.querySelectorAll('video.prev'), function (v) { io.observe(v); });
  }
  /* hero: plays in place with sound */
  var box = d.getElementById('pitch');
  if (box) box.querySelector('button').addEventListener('click', function () {
    var pv = box.querySelector('.prev'); if (pv) { pv.pause(); pv.remove(); }
    var v = d.createElement('video'); v.src = box.getAttribute('data-full'); v.controls = true; v.playsInline = true;
    box.appendChild(v); box.classList.add('on'); v.focus(); var p = v.play(); if (p && p.catch) p.catch(function () {}); track('PitchVideoPlay');
  });
  /* gallery: opens in the player */
  var pl = d.getElementById('player'), last = null;
  function close() { if (!pl.classList.contains('on')) return; pl.classList.remove('on'); var v = pl.querySelector('video'); if (v) v.remove(); d.body.style.overflow = ''; if (last) last.focus(); }
  if (pl) {
    [].forEach.call(d.querySelectorAll('button[data-full]'), function (b) { b.addEventListener('click', function () {
      last = b; var v = d.createElement('video'); v.src = b.getAttribute('data-full'); v.controls = true; v.playsInline = true; pl.appendChild(v);
      pl.classList.add('on'); d.body.style.overflow = 'hidden'; pl.querySelector('button').focus(); var p = v.play(); if (p && p.catch) p.catch(function () {}); track('WorkVideoPlay');
    }); });
    pl.querySelector('button').addEventListener('click', close);
    pl.addEventListener('click', function (e) { if (e.target === pl) close(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }
  /* phone: button bar after the hero, hidden while the form is on screen */
  var bar = d.getElementById('bar'), hero = d.getElementById('hero'), st = d.getElementById('start');
  if (bar && 'IntersectionObserver' in window) {
    var s = { h: true, f: false };
    var bo = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.target === hero) s.h = e.isIntersecting; else s.f = e.isIntersecting; }); bar.classList.toggle('on', !s.h && !s.f); });
    bo.observe(hero); bo.observe(st);
  }
  /* form */
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycby_FcqUjJIuyfwG6ZnxvOLqeETVAW6NBGGya7YUYJfKe0I3FifQwPO8vGfwm3Vlhiov5g/exec';
  var form = d.getElementById('leadForm'); if (!form) return;
  var G = window.PRGuard, guard = G ? G.mount(d.getElementById('leadCf'), L) : null, sms = G && G.consent ? G.consent(d.getElementById('leadSms'), L) : null;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var btn = form.querySelector('button[type="submit"]'), old = form.querySelector('.form__error'); if (old) old.remove();
    function bad(m) { var p = d.createElement('p'); p.className = 'form__error'; p.setAttribute('role', 'alert'); p.textContent = m; btn.insertAdjacentElement('beforebegin', p); }
    function val(n) { return (form.elements[n].value || '').trim(); }
    var empty = ['name', 'company', 'phone', 'email', 'goal'].filter(function (n) { return !val(n); })[0];
    if (empty) { bad(T.all); form.elements[empty].focus(); return; }
    if (G) { var ge = G.check({ name: val('name'), biz: val('company'), email: val('email'), phone: val('phone'), msg: val('goal') }, L); if (ge) { bad(ge); return; } }
    var was = btn.textContent, goal = form.getAttribute('data-offer') + '. ' + val('goal'); btn.disabled = true; btn.textContent = T.sending;
    var fd = new FormData(form); fd.set('goal', goal); if (sms) sms.append(fd);
    fd.append('k', 'pra26'); fd.append('t', String(Math.round(performance.now()))); fd.append('form', 'contact'); fd.append('biz', val('company')); fd.append('msg', goal);
    if (window.PRTrack) window.PRTrack.append(fd);
    (guard ? guard.token() : Promise.resolve('')).then(function (tok) {
      if (guard && guard.enabled && !tok) { btn.disabled = false; btn.textContent = was; bad(guard.msg); throw 'nocf'; }
      fd.append('cf', tok); return fetch(ENDPOINT, { method: 'POST', mode: 'no-cors', body: fd });
    }).then(function () {
      if (window.PRTrack) window.PRTrack.lead('contact');
      var x = d.createElement('div'); x.className = 'form done'; x.setAttribute('role', 'status'); x.innerHTML = '<div><h3>' + T.h + '</h3><p>' + T.p + '</p></div>'; form.replaceWith(x);
    }).catch(function (x) { if (x === 'nocf') return; btn.disabled = false; btn.textContent = was; bad(T.err); });
  });
})();
