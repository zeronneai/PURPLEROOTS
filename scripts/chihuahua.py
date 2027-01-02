#!/usr/bin/env python3
"""Genera /chihuahua a partir de /es. Uso: python3 scripts/chihuahua.py
Pagina cerrada: sin links al sitio general, contacto de Fabian, formulario por WhatsApp.
Si cambia algo en /es, se vuelve a correr y /chihuahua queda al dia."""
import re, os, json, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
TEL, TELV, WA = '+526142857193', '(614) 285 7193', '526142857193'
MAIL, NOMBRE = 'zeronne.ai@gmail.com', 'Fabian Burgos'
B = 'https://purpleroots.agency/chihuahua'
PAG = {
 'index': ('', 'Purple Roots Chihuahua | Agencia de inteligencia creativa', 'La misma agencia Purple Roots, ahora en Chihuahua. Encontramos por dónde se le va el tiempo y el dinero a tu negocio y lo arreglamos.'),
 'aiclonelaunch': ('/aiclonelaunch', 'AI Clone Launch | 13 videos sin grabarte | Purple Roots Chihuahua', None),
 'bsrootdiagnostic': ('/bsrootdiagnostic', 'Business Root Diagnostic | Purple Roots Chihuahua', None),
 'premiumrootsys': ('/premiumrootsys', 'Premium Root System | Purple Roots Chihuahua', None),
 'aicontent': ('/aicontent', 'Casos de video con IA | Purple Roots Chihuahua', None),
}
WAI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.700 13.600L3 21l4.500-1.200A9 9 0 1 0 12 3Z"/><path d="M8.700 8.300c.3-.7 1-.7 1.300-.1l.6 1.300c.1.3 0 .6-.2.9l-.4.500c.6 1.200 1.500 2.100 2.800 2.700l.6-.5c.2-.2.5-.3.8-.1l1.300.6c.6.3.6 1 0 1.400-.8.700-1.800.8-2.800.4a8.500 8.500 0 0 1-4.300-4.300c-.4-1-.4-2 .3-2.800Z"/></svg>'

def sub(s, pat, rep, n=None, flags=re.S):
    out, k = re.subn(pat, rep if callable(rep) else (lambda m: rep), s, flags=flags)
    if n is not None and k != n: sys.exit(f'{cur}: esperaba {n}, hubo {k}: {pat[:70]}')
    return out

ENVIO = """var WA = '%s';
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var btn = form.querySelector('button[type="submit"]'), prev = form.querySelector('.form__error'); if (prev) prev.remove();
        var val = function (n) { var f = form.elements[n]; return ((f && f.value) || '').trim(); };
        if (val('website')) return;
        var empty = ['name', 'company'].filter(function (f) { return !val(f); })[0];
        if (empty) {
          var err = d.createElement('p'); err.className = 'form__error'; err.setAttribute('role', 'alert');
          err.textContent = 'Escribe tu nombre y el de tu negocio.';
          btn.insertAdjacentElement('afterend', err); form.elements[empty].focus(); return;
        }
        var msg = 'Hola Fabian, soy ' + val('name') + ' de ' + val('company') + '. Vengo de la página de Purple Roots Chihuahua.\\n\\n' + val('goal') + (val('email') ? '\\nCorreo: ' + val('email') : '');
        var url = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
        var win = null; try { win = window.open(url, '_blank'); if (win) win.opener = null; } catch (x) {}
        inner.innerHTML = '<p class="eyebrow">Último paso</p><h2 class="drawer__title">Dale <em>enviar</em> en WhatsApp.</h2>' +
          '<p class="drawer__sub">Tu mensaje ya está escrito. En cuanto lo envíes, te contestamos para confirmar la hora.</p>' +
          '<a class="btn btn--primary" id="waGo" target="_blank" rel="noopener" style="margin-top:32px"><span class="btn__label"><span data-t="Abrir WhatsApp">Abrir WhatsApp</span></span></a>' +
          '<p class="form__note" style="margin-top:22px">¿No usas WhatsApp? <a id="mailGo">Mándalo por correo</a> o llama al <a href="tel:%s">%s</a>.</p>';
        d.getElementById('waGo').href = url;
        d.getElementById('mailGo').href = 'mailto:%s?subject=' + encodeURIComponent('Llamada de 15 minutos: ' + val('company')) + '&body=' + encodeURIComponent(msg);
        if (!win) location.href = url;
      });
    }

    /* ---------------- footer wordmark""" % (WA, TEL, TELV, MAIL)

LD = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Purple Roots Chihuahua", "url": B, "telephone": TEL, "email": MAIL,
  "image": "https://purpleroots.agency/assets/media/chatgpt-image-jul-27-2026-08-45-11-am-eahyth-w1200-h630.jpg",
  "address": {"@type": "PostalAddress", "addressLocality": "Chihuahua", "addressRegion": "Chihuahua", "addressCountry": "MX"}, "areaServed": "Chihuahua, México"}, ensure_ascii=False)

def comun(s, ruta, titulo, desc):
    s = sub(s, r'<title>.*?</title>', f'<title>{titulo}</title>', 1)
    for p in ('property="og:title"', 'name="twitter:title"'): s = sub(s, rf'<meta {p} content="[^"]*"', f'<meta {p} content="{titulo}"')
    if desc:
        for p in ('name="description"', 'property="og:description"', 'name="twitter:description"'): s = sub(s, rf'<meta {p} content="[^"]*"', f'<meta {p} content="{desc}"')
    s = sub(s, r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{B}{ruta}"', 1)
    s = sub(s, r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{B}{ruta}"')
    s = sub(s, r'<meta property="og:site_name" content="[^"]*"', '<meta property="og:site_name" content="Purple Roots Chihuahua"')
    s = sub(s, r'\s*<link rel="alternate" hreflang="[^>]*>', '')
    s = sub(s, r'\s*<script type="application/ld\+json">.*?</script>', '')
    # los prospectos de aqui no se mandan a la agencia: fuera Pixel/CAPI y grabaciones
    s = sub(s, r'\s*<!-- Microsoft Clarity -->\s*<script.*?</script>', '', 1)
    s = sub(s, r'\s*(?:<!-- Meta Pixel[^>]*-->)?\s*<script src="/assets/track\.js"></script>', '', 1)
    s = sub(s, r'\s*<noscript><img[^>]*facebook[^>]*></noscript>', '', 1)
    s = s.replace('</head>', f'  <script type="application/ld+json">{LD}</script>\n  <style>.nav__logo{{display:inline-flex;align-items:center;gap:12px}}.nav__city{{font:600 11px/1 var(--f-label,Inter,sans-serif);letter-spacing:.14em;text-transform:uppercase;color:var(--sun,#CCFF00);padding-left:12px;border-left:1px solid rgba(244,241,236,.28);white-space:nowrap}}@media(max-width:400px){{.nav__logo{{gap:9px}}.nav__city{{font-size:9.5px;padding-left:9px;letter-spacing:.1em}}}}.usd{{font-size:.34em;letter-spacing:.02em;margin-left:.25em;vertical-align:baseline}}@media(max-width:768px){{.final__inner{{padding-bottom:84px}}}}</style>\n</head>', 1)
    return s

def enlaces(s):
    s = sub(s, r'\s*<a class="lang".*?</a>', '')
    s = sub(s, r'<li><a href="/es/(?:produccion-de-video-el-paso|pago)">.*?</a></li>', '')
    s = sub(s, r'<li><a class="ig".*?</a></li>', f'<li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li>')
    s = sub(s, r'<a href="https://www\.instagram\.com/reel/[^>]*>(.*?)</a>', lambda m: f'<span>{m[1]}</span>')
    s = re.sub(r'href="/es(?=[/"#])', 'href="/chihuahua', s)
    s = s.replace('mailto:p.rootsagency@gmail.com', 'mailto:' + MAIL).replace('p.rootsagency@gmail.com', MAIL)
    s = s.replace('tel:+19152343655', 'tel:' + TEL).replace('+1 (915) 234-3655', TELV).replace('(915) 234-3655', TELV)
    return s

for nom, (ruta, titulo, desc) in PAG.items():
    cur = nom
    s = open('es/index.html' if nom == 'index' else f'es/{nom}/index.html', encoding='utf-8').read()
    s = comun(s, ruta, titulo, desc)
    s = enlaces(s)
    s = sub(s, r'(<a class="nav__logo".*?<img[^>]*>)</a>', lambda m: m[1] + '<span class="nav__city">Chihuahua</span></a>', 1)
    s = sub(s, r'<p class="eyebrow">WestStar Tower</p>', '<p class="eyebrow">Chihuahua, Chih.</p>', 1)
    # flotante: WhatsApp + llamada
    s = sub(s, r'<div class="wa wa--2"><a href="mailto:[^>]*>.*?</a>', f'<div class="wa wa--2"><a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WAI}</a>', 1)
    # formulario: todo llega por WhatsApp a Fabian
    s = sub(s, r"var ENDPOINT = .*?/\* -+ footer wordmark", ENVIO, 1)
    s = sub(s, r'\s*<label class="field"><span>Teléfono</span>.*?</label>', '', 1)
    s = sub(s, r'<label class="field"><span>Correo</span><input type="email" name="email" required', '<label class="field"><span>Correo (opcional)</span><input type="email" name="email"', 1)
    s = sub(s, r'\s*<div id="inquireSms"></div>\s*<div class="cf-box" id="inquireCf"></div>', '', 1)
    s = sub(s, r'\s*<script src="/assets/form-guard\.js"></script>', '', 1)
    s = sub(s, r'(<div id="qzLast".*?<button class="btn btn--primary" type="submit"><span class="btn__label">)<span data-t="[^"]*">[^<]*</span>', lambda m: m[1] + '<span data-t="Enviar por WhatsApp">Enviar por WhatsApp</span>', 1)
    s = sub(s, r'<p class="form__note">.*?<a ', '<p class="form__note">Se abre WhatsApp con tu mensaje ya escrito. <a ', 1)
    s = sub(s, r'<!-- JS POSTs to the Apps Script.*?-->', '<!-- Se envia por WhatsApp -->')
    s = s.replace('Última: ¿dónde te contactamos?', 'Última: ¿con quién hablamos?')
    s = s.replace('/assets/quiz.js', '/assets/quiz-chihuahua.js')
    # montos: son dolares
    s = re.sub(r'(<span class="big">\$[0-9][0-9.,]*[KM]?\+?)</span>', r'\1<i class="usd" style="font-style:normal">USD</i></span>', s)
    s = s.replace('data-prefix="$" data-suffix="M+">$21M+', 'data-prefix="$" data-suffix="M+">$21M+').replace('Generados para clientes', 'Dólares generados para clientes').replace('con $1,500 en anuncios', 'con $1,500 USD en anuncios').replace('$500K al año', '$500K USD al año')
    # pie
    s = sub(s, r'<h4>Oficinas</h4>\s*<p>.*?</p>', f'<h4>Purple Roots Chihuahua</h4><p>{NOMBRE}<br />Chihuahua, Chih.</p>')
    s = s.replace('2026 Purple Roots Agency', '2026 Purple Roots Chihuahua')
    if nom == 'index':
        s = sub(s, r'<p class="hero__kicker">[^<]*</p>', '<p class="hero__kicker">Agencia de inteligencia creativa en Chihuahua</p>', 1)
        s = sub(s, r'<p class="eyebrow">Quiénes somos</p>\s*<p class="about__t" data-fade>.*?</p>\s*<p class="lede" data-fade>.*?</p>',
            '<p class="eyebrow">Purple Roots Chihuahua</p>\n      <p class="about__t" data-fade>La misma agencia que trabaja en El Paso, Texas, ahora también en <em>Chihuahua</em>.</p>\n'
            '      <p class="lede" data-fade>El mismo equipo, el mismo método y la misma calidad, para los negocios de aquí. Unimos experiencia humana e inteligencia artificial para descubrir oportunidades, eliminar lo que no funciona y hacer tu negocio más rentable.</p>\n'
            f'      <p class="lede" data-fade>Aquí te atiende {NOMBRE} directamente, en español y con el equipo completo detrás.</p>', 1)
        s = sub(s, r'(Resultados <em>reales</em>\.</h2>)', lambda m: m[1] + '<p class="lede" data-fade>Lo que ya logramos con clientes de Purple Roots. Ahora lo hacemos en Chihuahua.</p>', 1)
        s = sub(s, r'<ul class="cinfo" data-fade>.*?</ul>', f'<ul class="cinfo" data-fade><li><b>{NOMBRE}</b>, Purple Roots Chihuahua</li><li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="tel:{TEL}">{TELV}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul>', 1)
    if nom == 'aiclonelaunch':
        # el video de ventas muestra el sitio general y el corto ofrece un descuento: no van aqui
        s = sub(s, r'\s*<section class="show theme-dark" id="showcase".*?</section>', '', 1)
        s = sub(s, r'<li class="fmt__card fmt__card--ai"><button (?:(?!</li>).)*?pra-vsl(?:(?!</li>).)*?</li>', '', 1)
        s = sub(s, r'data-full="/assets/media/pra-vsl-w1280\.mp4" data-poster="[^"]*" data-title="[^"]*"><span class="sr-only">[^<]*', 'data-full="/assets/ai/pra-animated.mp4" data-poster="/assets/ai/pra-animated.webp" data-title="Purple Roots"><span class="sr-only">Mira la película animada con sonido', 1)
        s = s.replace('pitch__player pitch__player--v', 'pitch__player').replace('/assets/ai/clone-pitch.webp', '/assets/ai/nadim-gym.webp').replace('/assets/ai/clone-pitch.mp4', '/assets/media/ai-nadim-gym-w1280.mp4')
        s = s.replace('El del video no es Nadim. Es su <em>clon</em>.', 'El del video no es nuestro fundador. Es su <em>clon</em>.')
        s = s.replace('Trabajamos con clientes en todo Estados Unidos, en inglés y en español.', 'En Chihuahua y en Estados Unidos, en español y en inglés.')
    s = re.sub(r'(<div class="final__actions" data-fade>.*?</a></div>)(?!<ul class="cinfo")', r'\1', s, flags=re.S)
    out = 'chihuahua/index.html' if nom == 'index' else f'chihuahua/{nom}/index.html'
    os.makedirs(os.path.dirname(out), exist_ok=True); open(out, 'w', encoding='utf-8').write(s)

# cuestionario local
cur = 'quiz'; q = open('assets/quiz.js', encoding='utf-8').read()
for a, b in [("'Menos de $1,000', 'De $1,000 a $5,000', 'Más de $5,000'", "'Menos de $10,000 pesos', 'De $10,000 a $50,000 pesos', 'Más de $50,000 pesos'"),
             ('Hora de la montaña (El Paso). Te', 'Hora de Chihuahua. Te'), ("'Offer: ' + offer", "'Me interesa: ' + offer"),
             ("'Preferred call: '", "'Llamada: '"), (" + ' (Mountain Time)'", ''), ("o.join(' | ')", "o.join('\\n')"),
             ("offer === 'x'", "offer === 'x'")]:
    if a not in q and a != "offer === 'x'": sys.exit('quiz: ' + a)
    q = q.replace(a, b)
q = q.replace("'Me interesa: ' + offer", "'Me interesa: ' + ({ General: 'una llamada de 15 minutos', 'AI Content': 'Contenido con IA', 'Website or platform': 'Página o plataforma' }[offer] || offer)")
open('assets/quiz-chihuahua.js', 'w', encoding='utf-8').write(q)

# aviso de privacidad propio
cur = 'privacidad'; s = open('es/privacidad/index.html', encoding='utf-8').read()
s = comun(s, '/privacidad', 'Aviso de privacidad | Purple Roots Chihuahua', 'Qué datos usa la página de Purple Roots Chihuahua y cómo pedir que se corrijan o se borren.')
s = sub(s, r'<nav class="nav">.*?</nav>', '<nav class="nav"><a class="nav__logo" href="/chihuahua" aria-label="Purple Roots Chihuahua"><img src="/assets/media/chatgpt-image-jul-27-2026-11-23-45-am-m0hfjz-white-h120-3bb3e.webp" alt="Purple Roots" width="150" height="30" /><span class="nav__city">Chihuahua</span></a><div class="nav__right"><a class="nav__back" href="/chihuahua">Volver</a></div></nav>', 1)
s = sub(s, r'<main class="legal">.*?</main>', f'''<main class="legal">
    <p class="eyebrow">Purple Roots Chihuahua</p>
    <h1>Aviso de <em>privacidad</em></h1>
    <p class="upd">Última actualización: 1 de enero de 2027</p>
    <p>{NOMBRE}, Purple Roots Chihuahua, en Chihuahua, Chihuahua, México, es responsable de los datos personales que nos compartes desde esta página.</p>
    <h2>Qué datos usamos</h2>
    <ul>
      <li><strong>Lo que tú nos mandas</strong>: tu nombre, el de tu negocio, tus respuestas y tu correo si lo escribes. El formulario no guarda nada en esta página: prepara un mensaje de WhatsApp y solo nos llega si tú lo envías. Al enviarlo, también vemos tu número.</li>
      <li><strong>Visitas</strong>: usamos Vercel Web Analytics y Google Analytics para saber qué páginas se visitan. Google puede usar cookies y recibir datos técnicos como tu dirección IP y tu navegador. No le enviamos lo que escribes en el formulario.</li>
    </ul>
    <h2>Para qué los usamos</h2>
    <p>Para contestarte, agendar tu llamada, prepararte una propuesta y trabajar contigo si decides contratarnos.</p>
    <h2>Con quién se comparten</h2>
    <p>No vendemos ni rentamos tus datos. Si contratas un proyecto, los comparte {NOMBRE} con el equipo de Purple Roots que trabaje en él. WhatsApp y Google los procesan según sus propias políticas.</p>
    <h2>Tus derechos</h2>
    <p>Puedes pedir acceso a tus datos, corregirlos, cancelarlos u oponerte a su uso escribiendo a <a href="mailto:{MAIL}">{MAIL}</a> o al {TELV}.</p>
    <h2>Cambios</h2>
    <p>Si este aviso cambia, publicaremos la nueva versión en esta misma página.</p>
  </main>''', 1)
s = sub(s, r'<footer class="foot">.*?</footer>', f'<footer class="foot"><div class="foot__nap"><strong>Purple Roots Chihuahua</strong><span>Chihuahua, Chih.</span><a href="tel:{TEL}">{TELV}</a></div><div class="foot__links"><a href="/chihuahua">Inicio</a></div></footer>', 1)
os.makedirs('chihuahua/privacidad', exist_ok=True); open('chihuahua/privacidad/index.html', 'w', encoding='utf-8').write(s)

# candado: nada puede llevar al sitio general ni a los contactos de la agencia
mal = []
for r, _, fs in os.walk('chihuahua'):
    for f in fs:
        t = open(os.path.join(r, f), encoding='utf-8').read()
        for m in re.finditer(r'(?:href|action)="([^"]+)"', t):
            h = m[1]
            if h.startswith('/') and not h.startswith(('/chihuahua', '/assets/')): mal.append((r, h))
            if re.match(r'https?://(www\.)?purpleroots', h) and not h.startswith(B): mal.append((r, h))
        for w in ('915', 'p.rootsagency', 'script.google.com', 'instagram.com', 'facebook', 'clarity', 'track.js', 'WestStar', 'N Mesa', '—', 'pra-vsl', 'clone-pitch'):
            for m in re.finditer(re.escape(w), t): mal.append((r, w, t[max(0, m.start()-40):m.end()+20].replace('\n', ' ')))
mal = [x for x in mal if 'girls915' not in str(x) and 'Girls Run' not in str(x)]
print('REVISAR' if mal else 'OK, sin salidas al sitio general'); [print(' ', x) for x in mal[:40]]
