#!/usr/bin/env python3
"""Builds the shopboardhq.com pages (English + Spanish in each page).

Edit the text here, then run:  python3 build.py
It rewrites index.html, features.html, pricing.html, faq.html and privacy.html.
"""

CONTACT = "hello@shopboardhq.com"   # change here once the real address is set up
APP = "https://app.shopboardhq.com/"   # the ShopBoard app (its first page is the sign-in)
YEAR = "2026"

S = ("M260,10 L798,10 L685,112 L300,112 L247,160 L268,176 L658,176 L775,282 L775,323 L623,453 "
     "L8,453 L152,340 L565,340 L602,307 L567,275 L186,275 L90,198 L90,148 Z")
B = ("M782,112 L885,10 L1342,10 L1440,103 L1440,175 L1380,227 L1460,298 L1460,360 L1342,453 L728,453 "
     "L860,340 L860,268 L765,176 Z M957,112 L1275,112 L1310,143 L1275,176 L957,176 Z "
     "M957,273 L1283,273 L1317,307 L1283,340 L957,340 Z")


def mark(w, h):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 1460 463" aria-hidden="true">'
            f'<path fill="#FFFFFF" d="{S}"/><path fill="#C8F031" fill-rule="evenodd" d="{B}"/></svg>')


def T(en, es):
    """Both languages; CSS shows the chosen one."""
    return f'<span class="l-en">{en}</span><span class="l-es" lang="es">{es}</span>'


NAV = [("features.html", "Features", "Funciones"),
       ("pricing.html", "Pricing", "Precios"),
       ("faq.html", "FAQ", "Preguntas")]


def head(file, title_en, title_es, desc_en):
    return f'''<!doctype html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var l;try{{l=localStorage.getItem('sb-lang')}}catch(e){{}}if(!l)l=(navigator.language||'').toLowerCase().indexOf('es')===0?'es':'en';document.documentElement.setAttribute('data-lang',l);document.documentElement.setAttribute('lang',l)}})();</script>
<title>{title_en}</title>
<meta name="title-en" content="{title_en}">
<meta name="title-es" content="{title_es}">
<meta name="description" content="{desc_en}">
<meta property="og:title" content="{title_en}">
<meta property="og:description" content="{desc_en}">
<meta property="og:url" content="https://shopboardhq.com/{'' if file == 'index.html' else file}">
<meta name="theme-color" content="#2B2F33">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/saira-latin-900-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
'''


def header(file):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{T(en, es)}</a>'
        for href, en, es in NAV)
    return f'''<header class="site-head dark"><div class="wrap">
  <a class="brand" href="index.html" aria-label="ShopBoard home">{mark(66, 21)}<span class="disp">Shop<span class="lime">Board</span></span></a>
  <nav class="nav" aria-label="Main">
    {links}
    <div class="lang" role="group" aria-label="Language / Idioma"><button type="button" data-set="en">EN</button><button type="button" data-set="es">ES</button></div>
    <a class="signin" href="{APP}">{T("Sign in", "Iniciar sesión")}</a>
    <a class="btn btn-lime" href="index.html#join">{T("Join the waitlist", "Únete a la lista")}</a>
  </nav>
</div></header>
'''


def footer():
    return f'''<footer class="site-foot dark"><div class="wrap">
  <div style="display:flex;flex-direction:column;gap:10px;max-width:360px">
    <a class="brand" href="index.html" aria-label="ShopBoard home">{mark(56, 18)}<span class="disp" style="font-size:20px">Shop<span class="lime">Board</span></span></a>
    <div>{T("The job board for your crew.", "El tablero de trabajo para tu cuadrilla.")}</div>
  </div>
  <nav aria-label="Footer">
    <a href="features.html">{T("Features", "Funciones")}</a>
    <a href="pricing.html">{T("Pricing", "Precios")}</a>
    <a href="faq.html">{T("FAQ", "Preguntas")}</a>
    <a href="privacy.html">{T("Privacy", "Privacidad")}</a>
    <a href="{APP}">{T("Sign in", "Iniciar sesión")}</a>
    <a href="mailto:{CONTACT}">{CONTACT}</a>
  </nav>
  <div class="fine">© {YEAR} ShopBoard · shopboardhq.com</div>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
'''


def card(title, text, tag=None, soon=False, addon=False):
    t = f'<span class="tag{" soon" if soon else ""}{" addon" if addon else ""}">{tag}</span>' if tag else '<div class="bar"></div>'
    return f'<div class="card">{t}<h3>{title}</h3><p>{text}</p></div>'


CORE_TAG = T("Core", "Incluido")
ADDON_TAG = T("Add-on", "Adicional")


def module_card(title, text, bullets, tag=None):
    t = f'<span class="tag addon">{ADDON_TAG}</span>' if tag is None else f'<span class="tag">{tag}</span>'
    li = "".join(f"<li>{b}</li>" for b in bullets)
    return f'<div class="card">{t}<h3>{title}</h3><p>{text}</p><ul>{li}</ul></div>'


PHONE = f'''<div class="phone-wrap" aria-hidden="true"><div class="phone"><div class="screen">
  <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="disp" style="font-size:22px">{T("Today", "Hoy")}</div><div class="muted">{T("Tue · Dec 8", "mar · 8 dic")}</div></div>
  <div class="mini"><div style="display:flex;justify-content:space-between;align-items:center"><div class="meta">6:30 AM</div><div class="pill">{T("On site", "En el sitio")}</div></div><div style="font-size:17px;font-weight:700">{T("Pergola install", "Instalación de pérgola")}</div><div class="muted">{T("Crew of 3 · Materials on trailer", "Cuadrilla de 3 · Material en el remolque")}</div><div class="mock-btn">{T("Clock in", "Marcar entrada")}</div></div>
  <div class="mini"><div class="meta">{T("Phase 2 of 3", "Fase 2 de 3")}</div><div style="font-size:17px;font-weight:700">{T("Well site: forms and pour", "Pozo: cimbra y colado")}</div><div class="muted">{T("JHA ✓ · Toolbox talk due Fri", "JHA ✓ · Charla de seguridad el viernes")}</div></div>
  <div class="mini" style="font-size:13px;color:#3E423A"><div><b style="color:#14171A">{T("Crew chat:", "Chat:")}</b> {T("Trailer's loaded, heading out.", "El remolque está cargado, ya vamos.")}</div></div>
</div></div></div>'''


# ---------------------------------------------------------------- HOME
def home():
    f = "index.html"
    feats = [
        (T("Schedule and the Board", "Calendario y el Tablero"),
         T("Every job on the board, crews assigned, multi-week jobs planned in phases. Everyone sees where to be and when.",
           "Todos los trabajos en el tablero, cuadrillas asignadas y trabajos largos planeados por fases. Todos saben dónde y cuándo."), False),
        (T("Time cards with location", "Tarjetas de tiempo con ubicación"),
         T("Clock in and out on the phone with a location stamp. The foreman checks, you approve, payroll closes clean.",
           "Marcan entrada y salida en el teléfono con la ubicación. El mayordomo revisa, tú apruebas y la nómina cierra sin problemas."), False),
        (T("Chat and announcements", "Chat y anuncios"),
         T("Company and job chats inside the app, announcements with a \"Got it\" from each person, and a suggestion box.",
           "Chat de la empresa y de cada trabajo dentro de la app, anuncios con el \"Enterado\" de cada persona y un buzón de sugerencias."), False),
        (T("Safety & Compliance", "Seguridad y cumplimiento"),
         T("JHAs, toolbox talks and daily logs per job, your safety manual, incident and close-call reports, and an SDS library with QR stickers.",
           "JHA, charlas de seguridad y bitácoras diarias por trabajo, tu manual de seguridad, reportes de incidentes y casi-accidentes, y una biblioteca SDS con etiquetas QR."), True),
        (T("Equipment Management", "Manejo de equipo"),
         T("Know what you own, where it is and what shape it's in. Check-outs, pre-use inspections, service due and repairs with approval limits.",
           "Sabe qué tienes, dónde está y en qué condición. Préstamos, inspecciones antes de usar, servicio pendiente y reparaciones con límites de aprobación."), True),
        (T("Quality Control", "Control de calidad"),
         T("Checklists by phase with photos and sign-offs, punch lists, inspections, callbacks and a QC report for the customer.",
           "Listas por fase con fotos y firmas, listas de pendientes, inspecciones, regresos a garantía y un reporte de calidad para el cliente."), True),
    ]
    cards = "".join(card(t, x, ADDON_TAG if a else CORE_TAG, addon=a) for t, x, a in feats)
    return head(f, "ShopBoard: the job board for your crew", "ShopBoard: el tablero de trabajo para tu cuadrilla",
                "Schedule, time cards, crew chat and leads for contractors, plus safety, equipment and quality control add-ons. In English and Spanish.") + header(f) + f'''<main>
<div class="dark"><div class="wrap hero">
  <div class="hero-copy">
    <div class="eyebrow">{T("Crew app for contractors · Now taking a waitlist", "App para contratistas · Lista de espera abierta")}</div>
    <h1 class="disp">{T('The job board <span class="lime">for your crew.</span>', 'El tablero de trabajo <span class="lime">para tu cuadrilla.</span>')}</h1>
    <div class="slogan">{T('THINK. PLAN. <span class="lime">GET IT DONE.</span>', 'PIENSA. PLANEA. <span class="lime">HAZLO.</span>')}</div>
    <p class="lead">{T("Schedule, time cards, crew chat and leads in one app every guy on the crew can use. Add safety, equipment, quality control and more when you need them. On any phone, in English or Spanish.",
                       "Calendario, tarjetas de tiempo, chat y prospectos en una sola app que todos en la cuadrilla pueden usar. Agrega seguridad, equipo, control de calidad y más cuando los necesites. En cualquier teléfono, en inglés o español.")}</p>
    <div class="ctas"><a class="btn btn-lime" href="#join">{T("Join the waitlist", "Únete a la lista")}</a><a class="btn btn-ghost" href="features.html">{T("See all features", "Ver todas las funciones")}</a></div>
    <p class="hero-signin">{T(f'Already on ShopBoard? <a href="{APP}">Sign in</a>', f'¿Ya usas ShopBoard? <a href="{APP}">Inicia sesión</a>')}</p>
  </div>
  {PHONE}
</div></div>

<section class="wrap">
  <div class="intro"><h2 class="disp">{T("Everything the whiteboard did. Now in every pocket.", "Todo lo que hacía el pizarrón. Ahora en cada bolsillo.")}</h2>
  <p>{T("Built around how crews actually work: jobs that run in phases, guys who move between sites, and paperwork the GC wants by end of day.",
         "Hecha para cómo trabajan las cuadrillas de verdad: trabajos por fases, gente que se mueve entre obras y papeles que el contratista general quiere al final del día.")}</p></div>
  <div class="grid">{cards}</div>
  <p style="margin:28px 0 0"><a class="more" href="features.html">{T("See every feature and what's coming →", "Ver todas las funciones y lo que viene →")}</a></p>
</section>

<section class="wrap"><div class="story dark">
  <div class="story-copy">
    <div class="eyebrow">{T("Built on a real crew", "Hecha con una cuadrilla de verdad")}</div>
    <h2 class="disp" style="font-size:clamp(28px,3.5vw,38px)">{T("ICON Services runs on ShopBoard.", "ICON Services trabaja con ShopBoard.")}</h2>
    <p>{T("ShopBoard started as the app for my own company, ICON Services, in Southern Arizona: residential builds, commercial subcontracts and government jobs. It runs our schedule, time cards, safety paperwork, equipment and quality control today. Every new feature goes live on our crew first.",
           "ShopBoard empezó como la app de mi propia empresa, ICON Services, en el sur de Arizona: construcción residencial, subcontratos comerciales y trabajos de gobierno. Hoy maneja nuestro calendario, tarjetas de tiempo, papeles de seguridad, equipo y control de calidad. Cada función nueva se prueba primero con nuestra cuadrilla.")}</p>
    <div style="font-size:15px;color:#C9CCC2">{T("Ben Garcia, founder · licensed Arizona contractor", "Ben Garcia, fundador · contratista con licencia en Arizona")}</div>
    <div class="logo-card"><img src="assets/icon-services-logo.png" width="164" height="144" alt="ICON Services and Development logo"></div>
  </div>
  <div class="tiles">
    <div class="tile"><div class="disp">EN / ES</div><p>{T("Each person picks English or Spanish", "Cada persona elige inglés o español")}</p></div>
    <div class="tile"><div class="disp">{T("Any phone", "Cualquier teléfono")}</div><p>{T("iPhone, Android or a shop tablet", "iPhone, Android o una tableta en el taller")}</p></div>
    <div class="tile"><div class="disp">{T("Core + add-ons", "Básico + adicionales")}</div><p>{T("Pay only for the tools you use", "Paga solo por lo que usas")}</p></div>
    <div class="tile"><div class="disp">{T("Need to know", "Lo necesario")}</div><p>{T("Techs never see prices or client contacts", "Los técnicos nunca ven precios ni contactos")}</p></div>
  </div>
</div></section>

<section class="wrap">
  <div class="price-card" style="max-width:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px">
    <div style="display:flex;flex-direction:column;gap:8px">
      <div class="eyebrow on-light">{T("Pricing", "Precios")}</div>
      <div class="price">$49<small>{T("/mo", "/mes")}</small></div>
      <div style="font-size:16px;color:#3E423A">{T("Core app, starting price for crews up to 10 people. 30-day free trial with every add-on.", "App básica, precio inicial para cuadrillas de hasta 10 personas. 30 días de prueba gratis con todos los adicionales.")}</div>
    </div>
    <a class="btn btn-dark" href="pricing.html">{T("See pricing", "Ver precios")}</a>
  </div>
</section>

<section id="join" class="wrap join">
  <div class="join-copy"><h2 class="disp">{T("Get on the list.", "Apúntate.")}</h2>
  <p class="body-copy">{T("We're bringing contractors on in small groups. Join the waitlist and we'll reach out when there's a spot for your crew. No spam, no sales calls unless you ask.",
                           "Estamos sumando contratistas en grupos pequeños. Únete a la lista y te avisamos cuando haya lugar para tu cuadrilla. Sin spam y sin llamadas de ventas, a menos que las pidas.")}</p></div>
  <div class="formbox">
    <form id="wl" novalidate>
      <label>{T("Your name", "Tu nombre")}<input type="text" name="name" autocomplete="name" maxlength="120"></label>
      <label>{T("Email", "Correo electrónico")}<input type="email" name="email" required autocomplete="email" maxlength="254"></label>
      <label>{T("Company", "Empresa")}<input type="text" name="company" autocomplete="organization" maxlength="160"></label>
      <div class="two">
        <label>{T("Crew size", "Tamaño de cuadrilla")}<select name="crew_size">
          <option value="Just me" data-en="Just me" data-es="Solo yo">Just me</option>
          <option value="2–10" selected>2–10</option><option value="11–25">11–25</option><option value="26–50">26–50</option><option value="50+">50+</option></select></label>
        <label>{T("Trade", "Oficio")}<select name="trade">
          <option value="General contractor" data-en="General contractor" data-es="Contratista general">General contractor</option>
          <option value="Concrete / masonry" data-en="Concrete / masonry" data-es="Concreto / albañilería">Concrete / masonry</option>
          <option value="Framing / carpentry" data-en="Framing / carpentry" data-es="Estructura / carpintería">Framing / carpentry</option>
          <option value="Roofing" data-en="Roofing" data-es="Techos">Roofing</option>
          <option value="Electrical" data-en="Electrical" data-es="Electricidad">Electrical</option>
          <option value="Plumbing / HVAC" data-en="Plumbing / HVAC" data-es="Plomería / aire acondicionado">Plumbing / HVAC</option>
          <option value="Landscape / outdoor" data-en="Landscape / outdoor" data-es="Jardinería / exteriores">Landscape / outdoor</option>
          <option value="Other" data-en="Other" data-es="Otro">Other</option></select></label>
      </div>
      <div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <button class="btn btn-lime" type="submit" id="wl-btn">{T("Join the waitlist", "Únete a la lista")}</button>
      <div class="err" id="wl-err" role="alert"></div>
      <div class="muted">{T('We only use your info to contact you about ShopBoard. <a href="privacy.html">Privacy</a>', 'Solo usamos tus datos para contactarte sobre ShopBoard. <a href="privacy.html">Privacidad</a>')}</div>
    </form>
    <div class="done" id="wl-done" role="status">
      <div class="check"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#14171A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="5 12 10 17 19 7"/></svg></div>
      <h3 class="disp" style="font-size:28px">{T("You're on the list.", "Ya estás en la lista.")}</h3>
      <p class="body-copy wl-thanks">{T("Thanks. We'll email you when ShopBoard is ready for your crew.", "Gracias. Te enviaremos un correo cuando ShopBoard esté listo para tu cuadrilla.")}</p>
      <p class="body-copy wl-again" style="display:none">{T("You're already on the list. We'll be in touch.", "Ya estabas en la lista. Te contactaremos.")}</p>
    </div>
  </div>
</section>
</main>
''' + footer()


# ---------------------------------------------------------------- FEATURES
def features():
    f = "features.html"
    core = [
        (T("Schedule and the Board", "Calendario y el Tablero"),
         T("Put every job on the calendar and assign the crew on the Board. Multi-week jobs run in phases with gaps for other trades. Everyone gets an alert when they're assigned or a day changes.",
           "Pon cada trabajo en el calendario y asigna la cuadrilla en el Tablero. Los trabajos largos van por fases, con espacios para otros oficios. Todos reciben un aviso cuando los asignan o cambia un día.")),
        (T("Time cards", "Tarjetas de tiempo"),
         T("Clock in and out on the phone, with a location stamp at clock-in and clock-out only (no tracking in between). A reminder if someone hasn't clocked in, a flag when they clock in far from the job. The foreman checks, the office approves, and you download the week for payroll.",
           "Marcan entrada y salida en el teléfono, con la ubicación solo al marcar entrada y salida (sin rastreo entre medio). Un recordatorio si alguien no ha marcado y una alerta si marca lejos del trabajo. El mayordomo revisa, la oficina aprueba y descargas la semana para la nómina.")),
        (T("Time off", "Tiempo libre"),
         T("The crew asks for time off in the app. A foreman can recommend it, and the office or owner approves or denies it. It shows on the schedule.",
           "La cuadrilla pide tiempo libre en la app. El mayordomo puede recomendarlo y la oficina o el dueño lo aprueba o lo niega. Aparece en el calendario.")),
        (T("Chat, announcements and suggestions", "Chat, anuncios y sugerencias"),
         T("A company chat and job chats inside the app, so personal numbers stay out of group texts. Announcements get a \"Got it\" from each person, and you see who hasn't. A suggestion box takes ideas, signed or anonymous.",
           "Chat de la empresa y de cada trabajo dentro de la app, sin números personales en grupos de texto. Cada persona marca \"Enterado\" en los anuncios y ves quién falta. Un buzón recibe ideas, con nombre o anónimas.")),
        (T("Leads", "Prospectos"),
         T("Write down every call: name, phone, email, address, the work they want and where they heard of you. Mark it won and turn it into a job in one tap.",
           "Anota cada llamada: nombre, teléfono, correo, dirección, el trabajo que quieren y cómo te conocieron. Márcalo como ganado y conviértelo en trabajo con un toque.")),
        (T("Roles and permissions", "Roles y permisos"),
         T("Six roles: Owner, Admin, Office, Foreman, Crew lead and Tech. Add or remove single permissions for any person. Techs never see prices or client contacts, and you decide who else sees job money.",
           "Seis roles: Dueño, Admin, Oficina, Mayordomo, Líder de cuadrilla y Técnico. Agrega o quita permisos a cualquier persona. Los técnicos nunca ven precios ni contactos de clientes, y tú decides quién más ve el dinero del trabajo.")),
        (T("Your name, logo and colors", "Tu nombre, logo y colores"),
         T("The app shows your company's name and logo, in your colors, with a small \"Powered by ShopBoard\".",
           "La app muestra el nombre y logo de tu empresa, con tus colores, y un pequeño \"Powered by ShopBoard\".")),
        (T("English and Spanish", "Inglés y español"),
         T("Every screen and alert in both languages. Each person picks their own.",
           "Cada pantalla y aviso en los dos idiomas. Cada persona elige el suyo.")),
        (T("Any phone, no app store", "Cualquier teléfono, sin tienda de apps"),
         T("Works in the phone's browser and adds to the home screen like an app, with push alerts. Works on a shop or truck tablet too.",
           "Funciona en el navegador del teléfono y se agrega a la pantalla de inicio como una app, con avisos. También en una tableta del taller o la camioneta.")),
    ]
    modules = [
        (T("Leads & CRM", "Prospectos y clientes (CRM)"),
         T("For when the phone keeps ringing: follow every lead from the first call to a signed job.", "Para cuando el teléfono no para: sigue cada prospecto desde la primera llamada hasta el trabajo firmado."),
         [T("Pipeline: new, site visit, estimating, bid sent, won or lost", "Etapas: nuevo, visita, cotizando, cotización enviada, ganado o perdido"),
          T("Site meetings on the schedule, with reminders", "Citas en sitio en el calendario, con recordatorios"),
          T("Files and photos per lead, and a Leads chat channel", "Archivos y fotos por prospecto, y un canal de chat de prospectos"),
          T("Time spent on each lead, from the time card", "Tiempo dedicado a cada prospecto, desde la tarjeta de tiempo"),
          T("Customer list with contacts, history and duplicate merging", "Lista de clientes con contactos, historial y unión de duplicados")]),
        (T("Job Photos & Files", "Fotos y archivos de trabajo"),
         T("Proof of the work, kept with the job instead of on someone's phone.", "Prueba del trabajo, guardada con el trabajo y no en el teléfono de alguien."),
         [T("Before, progress and completion photos from anyone on site", "Fotos de antes, avance y terminado de cualquiera en la obra"),
          T("Videos and job documents", "Videos y documentos del trabajo"),
          T("Saved to your own Dropbox, organized by job", "Guardados en tu propio Dropbox, ordenados por trabajo"),
          T("Reminders when a job is missing its photos", "Recordatorios cuando a un trabajo le faltan fotos")]),
        (T("Safety & Compliance", "Seguridad y cumplimiento"),
         T("The paperwork GCs and agencies ask for, done on the phone.", "Los papeles que piden los contratistas generales y el gobierno, hechos en el teléfono."),
         [T("JHAs, toolbox talks and daily logs, switched on job by job, signed on the phone or the foreman's tablet", "JHA, charlas de seguridad y bitácoras diarias, activadas trabajo por trabajo, firmadas en el teléfono o la tableta del mayordomo"),
          T("Your safety manual and weekly Safety Essentials, with each person's sign-off and short quizzes", "Tu manual de seguridad y lo esencial de cada semana, con la firma de cada persona y preguntas cortas"),
          T("Incident, accident and close-call reports with witnesses, photos and fixes", "Reportes de incidentes, accidentes y casi-accidentes con testigos, fotos y correcciones"),
          T("SDS library, a kit for each truck and trailer, and QR stickers anyone can scan", "Biblioteca SDS, un kit para cada camioneta y remolque, y etiquetas QR que cualquiera puede escanear")]),
        (T("Equipment Management", "Manejo de equipo"),
         T("Know what you own, where it is and what shape it's in.", "Sabe qué tienes, dónde está y en qué condición."),
         [T("Equipment and vehicles with status: OK, needs repair, out of service", "Equipo y vehículos con su estado: bien, necesita reparación, fuera de servicio"),
          T("Check out to a person, truck or job, with full history", "Préstamo a una persona, camioneta o trabajo, con todo el historial"),
          T("Pre-use inspections, miles and hours readings, service due alerts", "Inspecciones antes de usar, millas y horas, avisos de servicio"),
          T("Problem reports with photos and repairs with approval limits per person", "Reportes de fallas con fotos y reparaciones con límites de aprobación por persona"),
          T("Small tools by shop or truck; papers on the phone even with no signal", "Herramienta menor por taller o camioneta; papeles en el teléfono aun sin señal")]),
        (T("Quality Control", "Control de calidad"),
         T("Catch problems before the customer does.", "Encuentra los problemas antes que el cliente."),
         [T("Checklists by job type and phase, checked with photos and signed off", "Listas por tipo de trabajo y fase, revisadas con fotos y firmadas"),
          T("Punch lists, deficiencies and rework, verified by the foreman", "Listas de pendientes, deficiencias y retrabajos, verificados por el mayordomo"),
          T("Outside inspections and warranty callbacks", "Inspecciones externas y regresos por garantía"),
          T("Scorecards (hours vs estimate) and a QC report PDF", "Calificaciones (horas contra lo estimado) y un reporte de calidad en PDF"),
          T("Starter checklists for common trades", "Listas iniciales para los oficios más comunes")]),
        (T("Advanced Language & Translation", "Idiomas y traducción avanzada"),
         T("Everyone reads in their own language.", "Cada quien lee en su propio idioma."),
         [T("Chat messages, job scope, incident reports and QC notes translated automatically between English and Spanish", "Mensajes del chat, alcance del trabajo, reportes de incidentes y notas de calidad traducidos automáticamente entre inglés y español"),
          T("The original is always one tap away", "El original siempre a un toque"),
          T("A monthly allowance by crew size, with a usage meter", "Un límite mensual según tu cuadrilla, con medidor de uso"),
          T("More languages being tested", "Más idiomas en pruebas")]),
    ]
    soon = [
        (T("Estimates and change orders", "Cotizaciones y órdenes de cambio"),
         T("Price list, estimates and change orders the customer signs on their phone, deposits and payment requests. Running on our own crew now; it joins the Sales bundle when it's released.",
           "Lista de precios, cotizaciones y órdenes de cambio que el cliente firma en su teléfono, anticipos y solicitudes de pago. Ya lo usa nuestra cuadrilla; se suma al paquete Ventas cuando salga.")),
        (T("Management dashboard and reports", "Panel de control y reportes"),
         T("Today's jobs and who's clocked in, what needs your attention, the week's hours by job and person, and jobs vs estimated hours. Reports you can filter and download.",
           "Los trabajos de hoy y quién marcó, lo que necesita tu atención, las horas de la semana por trabajo y persona, y trabajos contra horas estimadas. Reportes que puedes filtrar y descargar.")),
        (T("Schedule conflict warnings", "Avisos de choques en el calendario"),
         T("A warning before saving when someone is double-booked, off or unavailable. Managers can override with a reason.",
           "Un aviso antes de guardar cuando alguien queda en dos lugares, está libre o no disponible. Los encargados pueden continuar dando una razón.")),
        (T("Lead follow-up reminders", "Recordatorios de seguimiento"),
         T("Set a follow-up on any lead and get reminded when it's due.", "Pon un seguimiento a cualquier prospecto y recibe un aviso cuando toque.")),
        (T("Daily reports for GCs", "Reportes diarios para contratistas generales"),
         T("The daily log as a PDF with weather, delays and photos, emailed to the GC when the foreman signs.",
           "La bitácora diaria en PDF con clima, retrasos y fotos, enviada al contratista general cuando el mayordomo firma.")),
        (T("Onboarding and training records", "Ingreso de personal y capacitaciones"),
         T("New-hire checklists, and certifications like OSHA 10 and first aid with expiry reminders.",
           "Listas para personal nuevo y certificaciones como OSHA 10 y primeros auxilios con avisos de vencimiento.")),
        (T("Google Drive and SharePoint", "Google Drive y SharePoint"),
         T("Save photos and papers to Google Drive or SharePoint, not only Dropbox.", "Guarda fotos y papeles en Google Drive o SharePoint, no solo en Dropbox.")),
        (T("Client portal", "Portal para clientes"),
         T("Customers see the photos you share, approve change orders and message you about their job.",
           "Tus clientes ven las fotos que compartes, aprueban órdenes de cambio y te escriben sobre su trabajo.")),
        (T("App store versions", "Versiones en las tiendas de apps"),
         T("iPhone and Android apps, alongside the browser version.", "Apps para iPhone y Android, además de la versión en el navegador.")),
    ]
    core_cards = "".join(card(t, x, CORE_TAG) for t, x in core)
    mod_cards = "".join(module_card(t, x, b) for t, x, b in modules)
    soon_cards = "".join(card(t, x, T("Coming soon", "Próximamente"), soon=True) for t, x in soon)
    return head(f, "Features · ShopBoard", "Funciones · ShopBoard",
                "The ShopBoard core app and add-ons for contractors, and what's coming next.") + header(f) + f'''<main>
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Features", "Funciones")}</div>
  <h1 class="disp">{T('Run the crew <span class="lime">from one app.</span>', 'Maneja la cuadrilla <span class="lime">desde una app.</span>')}</h1>
  <p class="lead">{T("The core comes with every plan. Add-ons are there when you need them. Everything above “Coming soon” works today on live jobs.", "Lo básico viene en todos los planes. Los adicionales están cuando los necesites. Todo lo que está antes de “Próximamente” ya funciona en trabajos reales.")}</p>
</div></div>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("In every plan", "En todos los planes")}</div><h2 class="disp">{T("The core", "Lo básico")}</h2>
  <p>{T("Enough to run a crew day to day without buying anything else.", "Suficiente para manejar una cuadrilla día a día sin comprar nada más.")}</p></div>
  <div class="grid">{core_cards}</div>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Add what you need", "Agrega lo que necesites")}</div><h2 class="disp">{T("Add-ons", "Adicionales")}</h2>
  <p>{T("Each add-on can be bought on its own or in a bundle. Turning one off hides it and keeps its records, so they're there when you turn it back on.", "Cada adicional se compra solo o en paquete. Al apagarlo se oculta y guarda su información, así que sigue ahí cuando lo vuelvas a activar.")}</p></div>
  <div class="grid">{mod_cards}</div>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Planned, not available yet", "Planeado, aún no disponible")}</div><h2 class="disp">{T("Coming soon", "Próximamente")}</h2>
  <p>{T("On our roadmap. Each one goes live on our own crew first, then comes to ShopBoard.", "En nuestro plan. Cada una se prueba primero con nuestra cuadrilla y luego llega a ShopBoard.")}</p></div>
  <div class="grid">{soon_cards}</div>
</section>

<section class="wrap"><div class="ctas"><a class="btn btn-dark" href="index.html#join">{T("Join the waitlist", "Únete a la lista")}</a><a class="btn" style="border:2px solid #14171A;color:#14171A" href="pricing.html">{T("See pricing", "Ver precios")}</a></div></section>
</main>
''' + footer()


# ---------------------------------------------------------------- PRICING
def pricing():
    f = "pricing.html"
    inc = [
        T("Schedule and the Board", "Calendario y el Tablero"),
        T("Time cards with location stamps, and payroll download", "Tarjetas de tiempo con ubicación y descarga para nómina"),
        T("Time off requests", "Solicitudes de tiempo libre"),
        T("Chat, announcements with \"Got it\", and suggestion box", "Chat, anuncios con \"Enterado\" y buzón de sugerencias"),
        T("Leads: capture calls and turn won leads into jobs", "Prospectos: anota llamadas y convierte los ganados en trabajos"),
        T("Roles and permissions", "Roles y permisos"),
        T("Your name, logo and colors", "Tu nombre, logo y colores"),
        T("English and Spanish", "Inglés y español"),
    ]
    addons = [
        T("Leads & CRM", "Prospectos y clientes (CRM)"),
        T("Job Photos & Files", "Fotos y archivos de trabajo"),
        T("Safety & Compliance", "Seguridad y cumplimiento"),
        T("Equipment Management", "Manejo de equipo"),
        T("Quality Control", "Control de calidad"),
        T("Advanced Language & Translation", "Idiomas y traducción avanzada"),
    ]
    bundles = [
        (T("Sales", "Ventas"),
         T("For remodelers, residential contractors and handyman businesses.", "Para remodeladores, contratistas residenciales y negocios de mantenimiento."),
         [T("Leads & CRM", "Prospectos y clientes (CRM)"), T("Job Photos & Files", "Fotos y archivos de trabajo"),
          T("Estimates & change orders when they're released, at no extra charge", "Cotizaciones y órdenes de cambio cuando salgan, sin costo extra")]),
        (T("Field & Safety", "Campo y seguridad"),
         T("For subcontractors, commercial and government work.", "Para subcontratistas y trabajos comerciales y de gobierno."),
         [T("Safety & Compliance", "Seguridad y cumplimiento"), T("Equipment Management", "Manejo de equipo"), T("Quality Control", "Control de calidad"), T("Job Photos & Files", "Fotos y archivos de trabajo")]),
        (T("Complete", "Completo"),
         T("For general contractors and growing companies.", "Para contratistas generales y empresas en crecimiento."),
         [T("Every add-on for sale", "Todos los adicionales a la venta"), T("Advanced Language & Translation included", "Idiomas y traducción avanzada incluidos")]),
    ]
    inc_li = "".join(f"<li>{x}</li>" for x in inc)
    add_li = "".join(f"<li>{x}</li>" for x in addons)
    bundle_cards = "".join(module_card(t, x, b, tag=T("Bundle", "Paquete")) for t, x, b in bundles)
    return head(f, "Pricing · ShopBoard", "Precios · ShopBoard",
                "ShopBoard's core app starts at $49 a month for crews up to 10 people, with add-ons, bundles and a 30-day free trial.") + header(f) + f'''<main>
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Pricing", "Precios")}</div>
  <h1 class="disp">{T('Pay for your crew size, <span class="lime">add what you need.</span>', 'Paga según tu cuadrilla, <span class="lime">agrega lo que necesites.</span>')}</h1>
  <p class="lead">{T("Every company gets the core app, priced by crew size. Add single tools or a bundle on top. Full prices for every crew size, add-on and bundle are announced at launch.", "Cada empresa recibe la app básica, con precio según el tamaño de su cuadrilla. Encima agrega herramientas sueltas o un paquete. Los precios completos de cada tamaño, adicional y paquete se anuncian al lanzar.")}</p>
</div></div>

<section class="wrap" style="display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start">
  <div class="price-card" style="flex:1 1 380px">
    <div class="eyebrow on-light">{T("Core app, starting at", "App básica, desde")}</div>
    <div class="price">$49<small>{T("/mo", "/mes")}</small></div>
    <div style="font-size:16px;line-height:1.55;color:#3E423A">{T("For crews up to 10 people. Bigger crews pay by crew size; every active login counts.", "Para cuadrillas de hasta 10 personas. Las más grandes pagan según su tamaño; cuenta cada usuario activo.")}</div>
    <ul class="checks">
      <li>{T("30-day free trial with every add-on. A card is needed to start; the plan you pick begins on day 30 unless you cancel.", "30 días de prueba gratis con todos los adicionales. Se necesita una tarjeta para empezar; el plan que elijas empieza el día 30, a menos que canceles.")}</li>
      <li>{T("Pay yearly and get 2 months free", "Paga por año y llévate 2 meses gratis")}</li>
      <li>{T("Change your plan anytime; removing something takes effect at the end of the period you paid for", "Cambia tu plan cuando quieras; quitar algo aplica al final del periodo que pagaste")}</li>
      <li>{T("Cancel anytime; your data is kept 90 days so you can download it", "Cancela cuando quieras; guardamos tus datos 90 días para que los descargues")}</li>
    </ul>
    <a class="btn btn-lime" href="index.html#join">{T("Join the waitlist", "Únete a la lista")}</a>
  </div>
  <div class="card" style="flex:1 1 380px">
    <h3>{T("The core app includes", "La app básica incluye")}</h3>
    <ul class="checks">{inc_li}</ul>
    <h3 style="margin-top:10px">{T("Add-ons", "Adicionales")}</h3>
    <ul>{add_li}</ul>
    <p>{T('Add-on prices scale with crew size. <a href="features.html">See what each one does</a>.', 'Los precios de los adicionales van según el tamaño de la cuadrilla. <a href="features.html">Mira qué hace cada uno</a>.')}</p>
  </div>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Save with a bundle", "Ahorra con un paquete")}</div><h2 class="disp">{T("Bundles", "Paquetes")}</h2>
  <p>{T("A bundle costs less than buying its add-ons one by one. Already have one of them? We show what you'd save and any credit before you switch, and nothing changes until you confirm.", "Un paquete cuesta menos que comprar sus adicionales uno por uno. ¿Ya tienes alguno? Te mostramos cuánto ahorras y cualquier crédito antes de cambiar, y nada cambia hasta que confirmes.")}</p></div>
  <div class="grid">{bundle_cards}</div>
</section>
</main>
''' + footer()


# ---------------------------------------------------------------- FAQ
def faq():
    f = "faq.html"
    qs = [
        (T("When can I start using it?", "¿Cuándo puedo empezar a usarla?"),
         T("We're bringing contractors on in small groups. Join the waitlist and we'll contact you as spots open.",
           "Estamos sumando contratistas en grupos pequeños. Únete a la lista y te contactamos cuando haya lugar.")),
        (T("How do I sign in?", "¿Cómo inicio sesión?"),
         T(f'If your company is already on ShopBoard, sign in at <a href="{APP}">app.shopboardhq.com</a> with the email your company invited. Add it to your home screen from there.',
           f'Si tu empresa ya usa ShopBoard, inicia sesión en <a href="{APP}">app.shopboardhq.com</a> con el correo con que te invitó tu empresa. Desde ahí agrégala a tu pantalla de inicio.')),
        (T("How much does it cost?", "¿Cuánto cuesta?"),
         T('The core app starts at $49 a month for crews up to 10 people. Bigger crews are priced by size, and every active login counts. Add-ons and bundles go on top. See <a href="pricing.html">Pricing</a>.',
           'La app básica empieza en $49 al mes para cuadrillas de hasta 10 personas. Las más grandes se cobran según su tamaño, y cuenta cada usuario activo. Los adicionales y paquetes van aparte. Ver <a href="pricing.html">Precios</a>.')),
        (T("What's in the core and what's an add-on?", "¿Qué es básico y qué es adicional?"),
         T('The core has the schedule and Board, time cards, time off, chat and announcements, leads, roles and permissions, in English and Spanish. Add-ons are Leads & CRM, Job Photos & Files, Safety & Compliance, Equipment, Quality Control and Advanced Language & Translation. See <a href="features.html">Features</a>.',
           'Lo básico trae el calendario y el Tablero, tarjetas de tiempo, tiempo libre, chat y anuncios, prospectos, roles y permisos, en inglés y español. Los adicionales son Prospectos y clientes (CRM), Fotos y archivos, Seguridad y cumplimiento, Equipo, Control de calidad, e Idiomas y traducción avanzada. Ver <a href="features.html">Funciones</a>.')),
        (T("Is there a free trial?", "¿Hay prueba gratis?"),
         T("Yes, 30 days, with every add-on included so you can try them all. You add a card when you sign up, and the plan you pick starts on day 30 unless you cancel.",
           "Sí, 30 días, con todos los adicionales incluidos para que los pruebes. Agregas una tarjeta al registrarte y el plan que elijas empieza el día 30, a menos que canceles.")),
        (T("Do my guys need to download anything?", "¿Mi gente tiene que descargar algo?"),
         T("No app store needed. ShopBoard runs in any phone's browser and can be added to the home screen like an app. App store versions are planned.",
           "No necesitan tienda de apps. ShopBoard funciona en el navegador de cualquier teléfono y se agrega a la pantalla de inicio como una app. Hay versiones para tiendas de apps en el plan.")),
        (T("Does it work in Spanish?", "¿Funciona en español?"),
         T("Yes. Each person picks English or Spanish, and the whole app switches, alerts included. With the Advanced Language & Translation add-on, chat messages and job notes are translated too.",
           "Sí. Cada persona elige inglés o español y toda la app cambia, avisos incluidos. Con el adicional de Idiomas y traducción avanzada, también se traducen los mensajes del chat y las notas de trabajo.")),
        (T("Can my crew see what I charge?", "¿Mi cuadrilla puede ver lo que cobro?"),
         T("Techs never see prices, contract amounts or client contacts. You decide who else sees job money, person by person.",
           "Los técnicos nunca ven precios, montos de contrato ni contactos de clientes. Tú decides quién más ve el dinero del trabajo, persona por persona.")),
        (T("Does it track my crew's location?", "¿Rastrea la ubicación de mi cuadrilla?"),
         T("Only at clock-in and clock-out, with the job and the time. There's no tracking in between.",
           "Solo al marcar entrada y salida, con el trabajo y la hora. No hay rastreo entre medio.")),
        (T("Do I have to use every feature?", "¿Tengo que usar todas las funciones?"),
         T("No. Buy only the add-ons you need, and switch off anything you don't use. Switching something off hides it and keeps its records.",
           "No. Compra solo los adicionales que necesites y apaga lo que no uses. Apagar algo lo oculta y guarda su información.")),
        (T("Does it work with my payroll or accounting?", "¿Funciona con mi nómina o contabilidad?"),
         T("You can download each week's approved hours as a spreadsheet for your payroll service today.",
           "Hoy puedes descargar las horas aprobadas de cada semana en una hoja de cálculo para tu servicio de nómina.")),
        (T("What happens to my data if I cancel?", "¿Qué pasa con mis datos si cancelo?"),
         T("Your company's data is yours. After you cancel, it's kept for 90 days so you can download it, then deleted.",
           "Los datos de tu empresa son tuyos. Después de cancelar, los guardamos 90 días para que los descargues y luego se borran.")),
        (T("Who built ShopBoard?", "¿Quién hizo ShopBoard?"),
         T("Ben Garcia, a licensed Arizona contractor. It's the app his company, ICON Services, runs on every day.",
           "Ben Garcia, contratista con licencia en Arizona. Es la app que usa su empresa, ICON Services, todos los días.")),
    ]
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs)
    return head(f, "FAQ · ShopBoard", "Preguntas · ShopBoard",
                "Answers about ShopBoard: signing in, pricing, add-ons, the free trial, Spanish, phones and your data.") + header(f) + f'''<main>
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("FAQ", "Preguntas")}</div>
  <h1 class="disp">{T("Questions", "Preguntas frecuentes")}</h1>
</div></div>
<section class="wrap" style="max-width:860px">
  {items}
  <p class="body-copy" style="margin-top:28px">{T(f'Something else? Email <a href="mailto:{CONTACT}">{CONTACT}</a>.', f'¿Otra pregunta? Escribe a <a href="mailto:{CONTACT}">{CONTACT}</a>.')}</p>
</section>
</main>
''' + footer()


# ---------------------------------------------------------------- PRIVACY
def privacy():
    f = "privacy.html"
    en = f'''<p><b>Effective December 10, 2026.</b> This policy covers shopboardhq.com and the ShopBoard waitlist. ShopBoard is run by Inspire Construction Services and Development, LLC, in Sierra Vista, Arizona ("we").</p>
<h2>What we collect</h2>
<ul><li><b>What you type in the waitlist form:</b> your name, email, company, crew size and trade.</li>
<li><b>Your language choice</b> (English or Spanish), saved only in your own browser.</li>
<li><b>Basic server logs</b> kept by our web host, such as IP address, browser type and pages visited, used to keep the site running and secure.</li></ul>
<p>We don't use advertising trackers or sell your information.</p>
<h2>How we use it</h2>
<ul><li>To contact you about ShopBoard, such as when a spot opens for your crew.</li>
<li>To understand which kinds of contractors are interested.</li></ul>
<h2>Who handles it for us</h2>
<ul><li><b>Supabase</b> stores the waitlist in the United States.</li>
<li><b>Hostinger</b> hosts this website.</li></ul>
<p>They handle your information only to provide their service to us. We don't share it with anyone else unless the law requires it.</p>
<h2>How long we keep it</h2>
<p>Until you ask us to remove it, or until we no longer need it to contact you about ShopBoard.</p>
<h2>Your choices</h2>
<p>Email <a href="mailto:{CONTACT}">{CONTACT}</a> to see, correct or delete your information, or to stop hearing from us. We'll answer within 30 days.</p>
<h2>Children</h2>
<p>This site is for businesses and isn't meant for anyone under 16.</p>
<h2>Changes</h2>
<p>If we change this policy, we'll update this page and its date. The ShopBoard app will have its own terms and privacy policy when sign-ups open.</p>
<h2>Contact</h2>
<p><a href="mailto:{CONTACT}">{CONTACT}</a></p>'''
    es = f'''<p><b>Vigente desde el 10 de diciembre de 2026.</b> Esta política cubre shopboardhq.com y la lista de espera de ShopBoard. ShopBoard es operado por Inspire Construction Services and Development, LLC, en Sierra Vista, Arizona ("nosotros").</p>
<h2>Qué recopilamos</h2>
<ul><li><b>Lo que escribes en el formulario:</b> tu nombre, correo, empresa, tamaño de cuadrilla y oficio.</li>
<li><b>Tu idioma</b> (inglés o español), guardado solo en tu navegador.</li>
<li><b>Registros básicos del servidor</b> de nuestro proveedor de hospedaje, como dirección IP, tipo de navegador y páginas visitadas, para mantener el sitio funcionando y seguro.</li></ul>
<p>No usamos rastreadores de publicidad ni vendemos tu información.</p>
<h2>Cómo la usamos</h2>
<ul><li>Para contactarte sobre ShopBoard, por ejemplo cuando haya lugar para tu cuadrilla.</li>
<li>Para entender qué tipo de contratistas están interesados.</li></ul>
<h2>Quién la maneja por nosotros</h2>
<ul><li><b>Supabase</b> guarda la lista de espera en Estados Unidos.</li>
<li><b>Hostinger</b> hospeda este sitio.</li></ul>
<p>Solo manejan tu información para darnos su servicio. No la compartimos con nadie más, salvo que la ley lo exija.</p>
<h2>Cuánto tiempo la guardamos</h2>
<p>Hasta que nos pidas borrarla, o hasta que ya no la necesitemos para contactarte sobre ShopBoard.</p>
<h2>Tus opciones</h2>
<p>Escribe a <a href="mailto:{CONTACT}">{CONTACT}</a> para ver, corregir o borrar tu información, o para dejar de recibir mensajes. Respondemos en 30 días.</p>
<h2>Menores</h2>
<p>Este sitio es para negocios y no está dirigido a menores de 16 años.</p>
<h2>Cambios</h2>
<p>Si cambiamos esta política, actualizaremos esta página y su fecha. La app de ShopBoard tendrá sus propios términos y política de privacidad cuando se abran los registros.</p>
<h2>Contacto</h2>
<p><a href="mailto:{CONTACT}">{CONTACT}</a></p>'''
    return head(f, "Privacy · ShopBoard", "Privacidad · ShopBoard", "How shopboardhq.com and the ShopBoard waitlist handle your information.") + header(f) + f'''<main>
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Privacy", "Privacidad")}</div>
  <h1 class="disp">{T("Privacy policy", "Política de privacidad")}</h1>
</div></div>
<div class="wrap legal"><div class="l-en">{en}</div><div class="l-es" lang="es">{es}</div></div>
</main>
''' + footer()


if __name__ == "__main__":
    pages = {"index.html": home, "features.html": features, "pricing.html": pricing, "faq.html": faq, "privacy.html": privacy}
    for name, fn in pages.items():
        with open(name, "w", encoding="utf-8") as fh:
            fh.write(fn())
        print("wrote", name)
