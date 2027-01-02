/* Lead questionnaire: one question at a time, questions change with the offer.
   It only fills the fields of #inquireForm; validation, Turnstile and sending stay in the page's own form code. */
(function (w, d) {
  var form = d.getElementById('inquireForm'); if (!form) return;
  var es = (d.documentElement.lang || 'en').slice(0, 2) === 'es', T = function (a, b) { return es ? b : a; };
  var when = [T('When do you need it?', '¿Para cuándo lo necesitas?'), T(['This month', 'In 1 to 3 months', 'No rush'], ['Este mes', 'En 1 a 3 meses', 'Sin prisa'])];
  var Q = {
    'General': [
      [T('What do you need the most help with?', '¿En qué necesitas más ayuda?'), T(['Getting more customers', 'Content', 'A website or app', 'Following up with leads', 'Not sure yet'], ['Conseguir más clientes', 'Contenido', 'Una página o app', 'Dar seguimiento a prospectos', 'Aún no sé'])],
      [T('What kind of business do you have?', '¿Qué tipo de negocio tienes?')],
      [T('If you could fix one thing this month, what would it be?', 'Si pudieras arreglar una sola cosa este mes, ¿cuál sería?')]],
    'Website or platform': [
      [T('What do you want to build?', '¿Qué quieres hacer?'), T(['A website', 'An online store', 'An app or portal', 'AI agents', 'Not sure yet'], ['Una página', 'Una tienda en línea', 'Una app o portal', 'Agentes con IA', 'Aún no sé'])],
      [T('What should it do for your business?', '¿Qué debe hacer por tu negocio?')],
      [T('Do you have a website today?', '¿Tienes página hoy?'), T(['Yes, and it works', 'Yes, but it needs work', 'No'], ['Sí, y funciona', 'Sí, pero le falta', 'No'])]],
    'AI Clone Launch': [
      [T('What do you sell, and who buys it?', '¿Qué vendes y quién te compra?')],
      [T('Where will you use the videos?', '¿Dónde vas a usar los videos?'), T(['Ads', 'Social media', 'My website', 'All of them'], ['Anuncios', 'Redes sociales', 'Mi página', 'En todos'])],
      [T('Are you posting videos today?', '¿Publicas videos hoy?'), T(['Every week', 'Once in a while', 'Not at all'], ['Cada semana', 'De vez en cuando', 'Nada'])]],
    'Business Root Diagnostic': [
      [T('Where do you think you are losing money or customers?', '¿Dónde crees que pierdes dinero o clientes?'), T(['Not enough leads', 'Slow follow-up', 'Leads come in but don’t buy', 'Too many tools', 'I don’t know'], ['Llegan pocos prospectos', 'Seguimiento lento', 'Llegan pero no compran', 'Demasiadas herramientas', 'No sé'])],
      [T('How much do you spend on marketing each month?', '¿Cuánto gastas en marketing al mes?'), T(['Nothing yet', 'Under $1,000', '$1,000 to $5,000', 'More than $5,000', 'I don’t know'], ['Nada todavía', 'Menos de $10,000 pesos', 'De $10,000 a $50,000 pesos', 'Más de $50,000 pesos', 'No sé'])],
      [T('What have you already tried?', '¿Qué has intentado ya?')]],
    'Premium Root System': [
      [T('What is the biggest problem in your sales right now?', '¿Cuál es el mayor problema de tus ventas hoy?')],
      [T('How do you follow up with leads today?', '¿Cómo das seguimiento a tus prospectos hoy?'), T(['A CRM', 'Spreadsheets', 'My phone', 'Nobody does'], ['Con un CRM', 'En hojas de cálculo', 'Desde mi teléfono', 'Nadie lo hace'])],
      [T('How many leads do you get in a month?', '¿Cuántos prospectos te llegan al mes?'), T(['Fewer than 20', '20 to 100', 'More than 100', 'I don’t know'], ['Menos de 20', 'De 20 a 100', 'Más de 100', 'No sé'])]],
    'Video Production': [
      [T('What type of video are you looking for?', '¿Qué tipo de video buscas?'), T(['A commercial', 'Short-form content', 'A brand film', 'An event', 'Not sure yet'], ['Un comercial', 'Contenido corto', 'Un video de marca', 'Un evento', 'Aún no sé'])],
      [T('Where will people see it?', '¿Dónde lo va a ver la gente?'), T(['Social media', 'TV and streaming', 'My website', 'At an event'], ['Redes sociales', 'TV y streaming', 'Mi página', 'En un evento'])], when],
    'AI Content': [
      [T('What do you want to make?', '¿Qué quieres hacer?'), T(['A trailer', 'A cartoon', 'An animated ad', 'My AI clone', 'Not sure yet'], ['Un tráiler', 'Una caricatura', 'Un anuncio animado', 'Mi clon con IA', 'Aún no sé'])],
      [T('What’s the story or idea?', '¿Cuál es la historia o la idea?')], when]
  };
  var goal = form.elements.goal, body = d.getElementById('qz'), last = d.getElementById('qzLast'), bar = d.getElementById('qzBar'), cnt = d.getElementById('qzCount'), back = d.getElementById('qzBack');
  var offer = form.getAttribute('data-offer') || 'General', step = 0, ans = [], day = '', part = '';
  var drawer = d.getElementById('inquireDrawer');
  function el(t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function days() { var o = [], t = new Date(); while (o.length < 6) { t = new Date(t.getFullYear(), t.getMonth(), t.getDate() + 1); if (t.getDay() % 6 && !/^(0-1|11-25)$/.test(t.getMonth() + '-' + t.getDate())) o.push(t); } return o; }
  function fmt(t, long) { return t.toLocaleDateString(es ? 'es-MX' : 'en-US', long ? { weekday: 'long', month: 'long', day: 'numeric' } : { weekday: 'short', month: 'short', day: 'numeric' }).replace(/ de /g, ' '); }
  function compose() {
    var o = ['Me interesa: ' + ({ General: 'una llamada de 15 minutos', 'AI Content': 'Contenido con IA', 'Website or platform': 'Página o plataforma' }[offer] || offer)]; (Q[offer] || Q.General).forEach(function (q, i) { if (ans[i]) o.push(q[0] + ' ' + ans[i]); });
    if (day) o.push('Llamada: ' + day + (part ? ', ' + part : ''));
    goal.value = o.join('\n');
  }
  function go(n) { step = Math.max(0, Math.min(4, n)); draw(true); }
  function chips(list, cur, cb, cls) {
    var g = el('div', 'qz__chips ' + (cls || '')); g.setAttribute('role', 'group');
    list.forEach(function (x) { var b = el('button', 'qz__chip', x[1]); b.type = 'button'; b.setAttribute('aria-pressed', String(cur === x[0])); b.addEventListener('click', function () { cb(x[0], b, g); }); g.appendChild(b); });
    return g;
  }
  function press(b, g) { [].forEach.call(g.children, function (x) { x.setAttribute('aria-pressed', String(x === b)); }); }
  function next(txt, fn) { var b = el('button', 'qz__next', txt || T('Next', 'Siguiente')); b.type = 'button'; b.addEventListener('click', fn); return b; }
  function draw(focus) {
    var set = Q[offer] || Q.General; body.innerHTML = '';
    bar.style.width = (step + 1) * 20 + '%'; cnt.textContent = T('Question ', 'Pregunta ') + (step + 1) + T(' of 5', ' de 5'); back.hidden = step === 0;
    last.hidden = step !== 4; body.hidden = step === 4; compose();
    if (step < 3) {
      var q = set[step], h = el('p', 'qz__q', q[0]); h.id = 'qzQ'; h.tabIndex = -1; body.appendChild(h);
      if (q[1]) body.appendChild(chips(q[1].map(function (x) { return [x, x]; }), ans[step], function (v, b, g) { ans[step] = v; press(b, g); setTimeout(function () { go(step + 1); }, 220); }));
      else {
        var t = el('textarea', 'qz__t'); t.rows = 3; t.value = ans[step] || ''; t.setAttribute('aria-labelledby', 'qzQ'); t.placeholder = T('Type your answer', 'Escribe tu respuesta');
        var er = el('p', 'form__error'), ok = function () { if (!t.value.trim()) { er.textContent = T('A few words are enough.', 'Con unas palabras basta.'); body.appendChild(er); t.focus(); return; } ans[step] = t.value.trim(); go(step + 1); };
        t.addEventListener('input', function () { ans[step] = t.value.trim(); });
        t.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ok(); } });
        body.appendChild(t); body.appendChild(next('', ok)); if (focus && matchMedia('(pointer: fine)').matches) setTimeout(function () { t.focus(); }, 60);
      }
    } else if (step === 3) {
      var h2 = el('p', 'qz__q', T('When is a good time for a 15-minute call?', '¿Cuándo te queda bien una llamada de 15 minutos?')); h2.tabIndex = -1; body.appendChild(h2);
      body.appendChild(chips(days().map(function (x) { return [fmt(x, true), fmt(x)]; }), day, function (v, b, g) { day = v; press(b, g); }, 'qz__chips--d'));
      var P = T(['Morning', 'Midday', 'Afternoon'], ['Mañana', 'Mediodía', 'Tarde']);
      body.appendChild(chips(P.map(function (x) { return [x, x]; }), part, function (v, b, g) { part = v; press(b, g); }, 'qz__chips--d'));
      body.appendChild(el('p', 'qz__n', T('Mountain Time. We’ll confirm the exact hour with you.', 'Hora de Chihuahua. Te confirmamos la hora exacta.')));
      body.appendChild(next(T('Next', 'Siguiente'), function () { if (day && part) return go(4); var n = body.querySelector('.form__error') || body.appendChild(el('p', 'form__error')); n.textContent = T('Pick a day and a time of day.', 'Escoge un día y un horario.'); }));
    }
    if (focus) { drawer.scrollTop = 0; if (step === 4 && matchMedia('(pointer: fine)').matches) form.elements.name.focus(); }
  }
  back.addEventListener('click', function () { go(step - 1); });
  d.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-inquire]'); if (!t) return;
    var o = t.getAttribute('data-offer') || form.getAttribute('data-offer') || 'General'; if (!Q[o]) o = 'General';
    if (o !== offer) { offer = o; ans = []; step = 0; }
    draw(false); setTimeout(compose, 0);
  }, true);
  form.addEventListener('submit', compose, true);
  draw(false);
})(window, document);
