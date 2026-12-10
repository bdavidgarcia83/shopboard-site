#!/usr/bin/env python3
"""Builds the shopboardhq.com pages (English + Spanish in each page).

Edit the text here, then run:  python3 build.py
It rewrites index.html, features.html, pricing.html, faq.html and privacy.html.
"""

CONTACT = "hello@shopboardhq.com"   # change here once the real address is set up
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
    <a href="mailto:{CONTACT}">{CONTACT}</a>
  </nav>
  <div class="fine">© {YEAR} ShopBoard · shopboardhq.com</div>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
'''


def card(title, text, tag=None, soon=False):
    t = f'<span class="tag{" soon" if soon else ""}">{tag}</span>' if tag else '<div class="bar"></div>'
    return f'<div class="card">{t}<h3>{title}</h3><p>{text}</p></div>'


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
           "Todos los trabajos en el tablero, cuadrillas asignadas y trabajos largos planeados por fases. Todos saben dónde y cuándo.")),
        (T("Time cards with location", "Tarjetas de tiempo con ubicación"),
         T("Clock in and out on the phone with a location stamp. The foreman checks, you approve, payroll closes clean.",
           "Marcan entrada y salida en el teléfono con la ubicación. El mayordomo revisa, tú apruebas y la nómina cierra sin problemas.")),
        (T("Safety paperwork and SDS", "Seguridad y hojas SDS"),
         T("JHAs, toolbox talks and daily logs switched on per job, plus an SDS library with truck kits and QR stickers.",
           "JHA, charlas de seguridad y bitácoras diarias por trabajo, más una biblioteca de SDS con kits por camioneta y etiquetas QR.")),
        (T("Chat and announcements", "Chat y anuncios"),
         T("One company chat inside the app, announcements that show who has seen them, and a suggestion box.",
           "Un chat de la empresa dentro de la app, anuncios que muestran quién los vio y un buzón de sugerencias.")),
        (T("Equipment and repairs", "Equipo y reparaciones"),
         T("Know what you own, where it is and what shape it's in. Check-outs, miles and hours, service due and repairs with approval limits.",
           "Sabe qué tienes, dónde está y en qué condición. Préstamos, millas y horas, servicio pendiente y reparaciones con límites de aprobación.")),
        (T("Roles and permissions", "Roles y permisos"),
         T("Owner, Admin, Office, Foreman, Crew lead and Tech, plus extras per person. Techs never see prices or client contacts.",
           "Dueño, Admin, Oficina, Mayordomo, Líder de cuadrilla y Técnico, más permisos por persona. Los técnicos nunca ven precios ni contactos de clientes.")),
    ]
    cards = "".join(card(t, x) for t, x in feats)
    return head(f, "ShopBoard: the job board for your crew", "ShopBoard: el tablero de trabajo para tu cuadrilla",
                "Schedule, time cards, safety paperwork, equipment and crew chat in one app for contractors. In English and Spanish. Join the waitlist.") + header(f) + f'''<main>
<div class="dark"><div class="wrap hero">
  <div class="hero-copy">
    <div class="eyebrow">{T("Crew app for contractors · Now taking a waitlist", "App para contratistas · Lista de espera abierta")}</div>
    <h1 class="disp">{T('The job board <span class="lime">for your crew.</span>', 'El tablero de trabajo <span class="lime">para tu cuadrilla.</span>')}</h1>
    <div class="slogan">{T('THINK. PLAN. <span class="lime">GET IT DONE.</span>', 'PIENSA. PLANEA. <span class="lime">HAZLO.</span>')}</div>
    <p class="lead">{T("Schedule, time cards, safety paperwork, equipment and crew chat in one app every guy on the crew can use. On any phone, in English or Spanish.",
                       "Calendario, tarjetas de tiempo, papeles de seguridad, equipo y chat en una sola app que todos en la cuadrilla pueden usar. En cualquier teléfono, en inglés o español.")}</p>
    <div class="ctas"><a class="btn btn-lime" href="#join">{T("Join the waitlist", "Únete a la lista")}</a><a class="btn btn-ghost" href="features.html">{T("See all features", "Ver todas las funciones")}</a></div>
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
    <p>{T("ShopBoard started as the app for my own company, ICON Services, in Southern Arizona: residential builds, commercial subcontracts and government jobs. It runs our schedule, time cards, safety paperwork and equipment today. Every new feature goes live on our crew first.",
           "ShopBoard empezó como la app de mi propia empresa, ICON Services, en el sur de Arizona: construcción residencial, subcontratos comerciales y trabajos de gobierno. Hoy maneja nuestro calendario, tarjetas de tiempo, papeles de seguridad y equipo. Cada función nueva se prueba primero con nuestra cuadrilla.")}</p>
    <div style="font-size:15px;color:#C9CCC2">{T("Ben Garcia, founder · licensed Arizona contractor", "Ben Garcia, fundador · contratista con licencia en Arizona")}</div>
    <div class="logo-card"><img src="assets/icon-services-logo.png" width="164" height="144" alt="ICON Services and Development logo"></div>
  </div>
  <div class="tiles">
    <div class="tile"><div class="disp">EN / ES</div><p>{T("Each person picks English or Spanish", "Cada persona elige inglés o español")}</p></div>
    <div class="tile"><div class="disp">{T("Any phone", "Cualquier teléfono")}</div><p>{T("iPhone, Android or a shop tablet", "iPhone, Android o una tableta en el taller")}</p></div>
    <div class="tile"><div class="disp">{T("On / off", "A tu medida")}</div><p>{T("Turn on only the tools you use", "Activa solo lo que usas")}</p></div>
    <div class="tile"><div class="disp">{T("Need to know", "Lo necesario")}</div><p>{T("Techs never see prices or client contacts", "Los técnicos nunca ven precios ni contactos")}</p></div>
  </div>
</div></section>

<section class="wrap">
  <div class="price-card" style="max-width:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px">
    <div style="display:flex;flex-direction:column;gap:8px">
      <div class="eyebrow on-light">{T("Pricing", "Precios")}</div>
      <div class="price">$49<small>{T("/mo", "/mes")}</small></div>
      <div style="font-size:16px;color:#3E423A">{T("Starting price, for crews up to 10 people. 30-day free trial.", "Precio inicial, para cuadrillas de hasta 10 personas. 30 días de prueba gratis.")}</div>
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
         T("Clock in and out on the phone, with a location stamp both times. Time for estimating or errands too. The foreman checks, the office approves, and you download the week for payroll.",
           "Marcan entrada y salida en el teléfono, con la ubicación las dos veces. También tiempo para cotizar o mandados. El mayordomo revisa, la oficina aprueba y descargas la semana para la nómina.")),
        (T("Time off", "Tiempo libre"),
         T("The crew asks for time off in the app. A foreman can recommend it, and the office or owner approves or denies it.",
           "La cuadrilla pide tiempo libre en la app. El mayordomo puede recomendarlo y la oficina o el dueño lo aprueba o lo niega.")),
        (T("Safety paperwork", "Papeles de seguridad"),
         T("JHAs, toolbox talks and daily logs, switched on job by job, so government and commercial jobs get them and residential jobs don't have to. Signed on the phone or the foreman's tablet, with reminders when they're due.",
           "JHA, charlas de seguridad y bitácoras diarias, activadas trabajo por trabajo: los de gobierno y comerciales las llevan y los residenciales no tienen que. Se firman en el teléfono o en la tableta del mayordomo, con recordatorios.")),
        (T("Safety manual and Essentials", "Manual de seguridad y lo esencial"),
         T("Your safety manual and the short must-knows in the app, with each person's \"I've read this\" on record.",
           "Tu manual de seguridad y lo esencial en la app, con el \"Ya lo leí\" de cada persona registrado.")),
        (T("SDS library and truck kits", "Biblioteca SDS y kits por camioneta"),
         T("Safety data sheets for every product, a kit for each truck and trailer, and QR stickers that open the right sheets. Anyone can report a missing sheet.",
           "Hojas de seguridad de cada producto, un kit para cada camioneta y remolque, y etiquetas QR que abren las hojas correctas. Cualquiera puede reportar una hoja que falta.")),
        (T("Chat, announcements and suggestions", "Chat, anuncios y sugerencias"),
         T("A company chat and job chats inside the app, so personal numbers stay out of group texts. Announcements show who has seen them. A suggestion box takes ideas, signed or anonymous.",
           "Chat de la empresa y de cada trabajo dentro de la app, sin números personales en grupos de texto. Los anuncios muestran quién los vio. Un buzón recibe ideas, con nombre o anónimas.")),
        (T("Job photos", "Fotos de trabajo"),
         T("Before, progress and completion photos on every job, from anyone on site, kept with the job instead of on someone's phone.",
           "Fotos de antes, avance y terminado en cada trabajo, de cualquiera en la obra, guardadas con el trabajo y no en el teléfono de alguien.")),
        (T("Roles and permissions", "Roles y permisos"),
         T("Six roles: Owner, Admin, Office, Foreman, Crew lead and Tech. Add or remove single permissions for any person. Techs never see prices or client contacts; foremen and office see job money.",
           "Seis roles: Dueño, Admin, Oficina, Mayordomo, Líder de cuadrilla y Técnico. Agrega o quita permisos a cualquier persona. Los técnicos nunca ven precios ni contactos de clientes; mayordomos y oficina sí ven el dinero del trabajo.")),
        (T("English and Spanish", "Inglés y español"),
         T("Every screen and alert in both languages. Each person picks their own.",
           "Cada pantalla y aviso en los dos idiomas. Cada persona elige el suyo.")),
        (T("Any phone, no app store", "Cualquier teléfono, sin tienda de apps"),
         T("Works in the phone's browser and adds to the home screen like an app, with push alerts. Works on a shop or truck tablet too.",
           "Funciona en el navegador del teléfono y se agrega a la pantalla de inicio como una app, con avisos. También en una tableta del taller o la camioneta.")),
        (T("Turn tools on or off", "Activa o apaga funciones"),
         T("Only use what you need. Switching something off hides it and keeps its records.",
           "Usa solo lo que necesitas. Apagar algo lo oculta y guarda su información.")),
    ]
    equip = [
        T("Equipment and vehicles list with status: OK, needs repair, out of service", "Lista de equipo y vehículos con su estado: bien, necesita reparación, fuera de servicio"),
        T("Check out to a person, truck or job, with full history", "Préstamo a una persona, camioneta o trabajo, con todo el historial"),
        T("Miles and hours readings, with a Friday reminder and service due alerts", "Millas y horas, con recordatorio los viernes y avisos de servicio"),
        T("Problem reports with photos, volunteer repairs and approval limits per person", "Reportes de fallas con fotos, reparaciones voluntarias y límites de aprobación por persona"),
        T("Small tools by shop or truck, with requests for new ones", "Herramienta menor por taller o camioneta, con pedidos de herramienta nueva"),
        T("Registration and insurance on the phone, even with no signal, and QR stickers on every item", "Registro y seguro en el teléfono, aun sin señal, y etiquetas QR en cada equipo"),
    ]
    soon = [
        (T("Estimates and change orders", "Cotizaciones y órdenes de cambio"),
         T("Sent by link, signed by the customer on their phone. A signed estimate becomes the job; work waits on unsigned change orders.",
           "Se mandan por enlace y el cliente firma en su teléfono. La cotización firmada se vuelve el trabajo; el trabajo espera las órdenes de cambio sin firmar.")),
        (T("QuickBooks", "QuickBooks"),
         T("Customers, signed estimates, deposit links, job hours and purchases sent to QuickBooks.",
           "Clientes, cotizaciones firmadas, enlaces de anticipo, horas por trabajo y compras enviados a QuickBooks.")),
        (T("Daily reports for GCs", "Reportes diarios para contratistas generales"),
         T("The daily log as a PDF with weather, delays and photos, emailed to the GC when the foreman signs.",
           "La bitácora diaria en PDF con clima, retrasos y fotos, enviada al contratista general cuando el mayordomo firma.")),
        (T("Punch lists", "Listas de pendientes"),
         T("Items with photos, assigned and checked off, then signed off by the customer.",
           "Pendientes con fotos, asignados y marcados, y al final firmados por el cliente.")),
        (T("Chat auto-translate", "Traducción automática del chat"),
         T("Each message shows in the reader's language, with the original one tap away.",
           "Cada mensaje aparece en el idioma de quien lo lee, con el original a un toque.")),
        (T("Clock-in reminder", "Recordatorio para marcar"),
         T("An alert when someone hasn't clocked in after their start time, and flags for clock-ins far from the job.",
           "Un aviso cuando alguien no ha marcado después de su hora, y alertas cuando marcan lejos del trabajo.")),
        (T("Equipment inspections", "Inspecciones de equipo"),
         T("Pre-use checklists for trucks and heavy equipment.", "Listas de revisión antes de usar camionetas y maquinaria.")),
        (T("Onboarding and training records", "Ingreso de personal y capacitaciones"),
         T("New-hire checklists, and certifications like OSHA 10 and first aid with expiry reminders.",
           "Listas para personal nuevo y certificaciones como OSHA 10 y primeros auxilios con avisos de vencimiento.")),
        (T("Dropbox, Google Drive and SharePoint", "Dropbox, Google Drive y SharePoint"),
         T("Copies of photos and papers saved to your own file service.", "Copias de fotos y papeles guardadas en tu propio servicio de archivos.")),
        (T("Client portal", "Portal para clientes"),
         T("Customers see the photos you share, approve change orders and message you about their job.",
           "Tus clientes ven las fotos que compartes, aprueban órdenes de cambio y te escriben sobre su trabajo.")),
        (T("Your logo on the app", "Tu logo en la app"),
         T("Your company's name and logo, with a small \"Powered by ShopBoard\".", "El nombre y logo de tu empresa, con un pequeño \"Powered by ShopBoard\".")),
        (T("App store versions", "Versiones en las tiendas de apps"),
         T("iPhone and Android apps, alongside the browser version.", "Apps para iPhone y Android, además de la versión en el navegador.")),
    ]
    core_cards = "".join(card(t, x) for t, x in core)
    equip_list = "".join(f"<li>{x}</li>" for x in equip)
    soon_cards = "".join(card(t, x, T("Coming soon", "Próximamente"), soon=True) for t, x in soon)
    return head(f, "Features · ShopBoard", "Funciones · ShopBoard",
                "Everything ShopBoard does for contractors today, and what's coming next.") + header(f) + f'''<main>
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Features", "Funciones")}</div>
  <h1 class="disp">{T('Run the crew <span class="lime">from one app.</span>', 'Maneja la cuadrilla <span class="lime">desde una app.</span>')}</h1>
  <p class="lead">{T("Everything below works today on live jobs. Further down is what we're building next.", "Todo lo de abajo ya funciona en trabajos reales. Más abajo está lo que estamos construyendo.")}</p>
</div></div>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("In every plan", "En todos los planes")}</div><h2 class="disp">{T("The core", "Lo básico")}</h2></div>
  <div class="grid">{core_cards}</div>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Add-on", "Adicional")}</div><h2 class="disp">{T("Equipment and repairs", "Equipo y reparaciones")}</h2>
  <p>{T("Know what you own, where it is, what shape it's in, and get repairs done quickly with clear approval.", "Sabe qué tienes, dónde está y en qué condición, y resuelve reparaciones rápido con aprobaciones claras.")}</p></div>
  <div class="card" style="max-width:760px"><ul>{equip_list}</ul></div>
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
        T("Time cards with location, and payroll download", "Tarjetas de tiempo con ubicación y descarga para nómina"),
        T("Time off requests", "Solicitudes de tiempo libre"),
        T("JHAs, toolbox talks and daily logs", "JHA, charlas de seguridad y bitácoras diarias"),
        T("Safety manual sign-offs and SDS library", "Firmas del manual de seguridad y biblioteca SDS"),
        T("Chat, announcements and suggestion box", "Chat, anuncios y buzón de sugerencias"),
        T("Job photos", "Fotos de trabajo"),
        T("Roles and permissions", "Roles y permisos"),
        T("English and Spanish", "Inglés y español"),
    ]
    inc_li = "".join(f"<li>{x}</li>" for x in inc)
    return head(f, "Pricing · ShopBoard", "Precios · ShopBoard",
                "ShopBoard starts at $49 a month for crews up to 10 people, with a 30-day free trial.") + header(f) + f'''<main>
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Pricing", "Precios")}</div>
  <h1 class="disp">{T('Simple pricing <span class="lime">by crew size.</span>', 'Precios sencillos <span class="lime">según tu cuadrilla.</span>')}</h1>
  <p class="lead">{T("One price for your whole crew, not per feature. Full plans for bigger crews are announced at launch.", "Un precio para toda tu cuadrilla, no por función. Los planes para cuadrillas más grandes se anuncian al lanzar.")}</p>
</div></div>

<section class="wrap" style="display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start">
  <div class="price-card" style="flex:1 1 380px">
    <div class="eyebrow on-light">{T("Starting at", "Desde")}</div>
    <div class="price">$49<small>{T("/mo", "/mes")}</small></div>
    <div style="font-size:16px;line-height:1.55;color:#3E423A">{T("For crews up to 10 people. Bigger crews pay by crew size; every active login counts.", "Para cuadrillas de hasta 10 personas. Las más grandes pagan según su tamaño; cuenta cada usuario activo.")}</div>
    <ul class="checks">
      <li>{T("30-day free trial", "30 días de prueba gratis")}</li>
      <li>{T("Pay yearly and get 2 months free", "Paga por año y llévate 2 meses gratis")}</li>
      <li>{T("Cancel anytime; your data is kept 90 days so you can download it", "Cancela cuando quieras; guardamos tus datos 90 días para que los descargues")}</li>
    </ul>
    <a class="btn btn-lime" href="index.html#join">{T("Join the waitlist", "Únete a la lista")}</a>
  </div>
  <div class="card" style="flex:1 1 380px">
    <h3>{T("Every plan includes", "Todos los planes incluyen")}</h3>
    <ul class="checks">{inc_li}</ul>
    <h3 style="margin-top:10px">{T("Add-ons", "Adicionales")}</h3>
    <p>{T("Some tools are add-ons, like Equipment and repairs. Add-on prices are announced at launch.", "Algunas funciones son adicionales, como Equipo y reparaciones. Sus precios se anuncian al lanzar.")}</p>
  </div>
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
        (T("How much does it cost?", "¿Cuánto cuesta?"),
         T('Plans start at $49 a month for crews up to 10 people. Bigger crews are priced by size, and every active login counts. See <a href="pricing.html">Pricing</a>.',
           'Los planes empiezan en $49 al mes para cuadrillas de hasta 10 personas. Las más grandes se cobran según su tamaño, y cuenta cada usuario activo. Ver <a href="pricing.html">Precios</a>.')),
        (T("Is there a free trial?", "¿Hay prueba gratis?"),
         T("Yes, 30 days. You add a card when you sign up, and the plan starts on day 30 unless you cancel.",
           "Sí, 30 días. Agregas una tarjeta al registrarte y el plan empieza el día 30, a menos que canceles.")),
        (T("Do my guys need to download anything?", "¿Mi gente tiene que descargar algo?"),
         T("No app store needed. ShopBoard runs in any phone's browser and can be added to the home screen like an app. App store versions are planned.",
           "No necesitan tienda de apps. ShopBoard funciona en el navegador de cualquier teléfono y se agrega a la pantalla de inicio como una app. Hay versiones para tiendas de apps en el plan.")),
        (T("Does it work in Spanish?", "¿Funciona en español?"),
         T("Yes. Each person picks English or Spanish, and the whole app switches, alerts included.",
           "Sí. Cada persona elige inglés o español y toda la app cambia, avisos incluidos.")),
        (T("Can my crew see what I charge?", "¿Mi cuadrilla puede ver lo que cobro?"),
         T("Techs never see prices, contract amounts or client contacts. Foremen and office staff can see job money, and you can add or remove that for any person.",
           "Los técnicos nunca ven precios, montos de contrato ni contactos de clientes. Mayordomos y oficina sí ven el dinero del trabajo, y puedes darlo o quitarlo a cualquier persona.")),
        (T("Do I have to use every feature?", "¿Tengo que usar todas las funciones?"),
         T("No. Turn on only what you use. Switching something off hides it and keeps its records.",
           "No. Activa solo lo que usas. Apagar algo lo oculta y guarda su información.")),
        (T("Does it work with QuickBooks?", "¿Funciona con QuickBooks?"),
         T("It's coming. Estimates, deposit links, job hours and purchases going to QuickBooks are on the roadmap. Payroll can use the weekly time download today.",
           "Viene en camino. Cotizaciones, enlaces de anticipo, horas por trabajo y compras hacia QuickBooks están en el plan. Para la nómina ya puedes descargar las horas de la semana.")),
        (T("What happens to my data if I cancel?", "¿Qué pasa con mis datos si cancelo?"),
         T("Your company's data is yours. After you cancel, it's kept for 90 days so you can download it, then deleted.",
           "Los datos de tu empresa son tuyos. Después de cancelar, los guardamos 90 días para que los descargues y luego se borran.")),
        (T("Who built ShopBoard?", "¿Quién hizo ShopBoard?"),
         T("Ben Garcia, a licensed Arizona contractor. It's the app his company, ICON Services, runs on every day.",
           "Ben Garcia, contratista con licencia en Arizona. Es la app que usa su empresa, ICON Services, todos los días.")),
    ]
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs)
    return head(f, "FAQ · ShopBoard", "Preguntas · ShopBoard",
                "Answers about ShopBoard: pricing, the free trial, Spanish, phones, QuickBooks and your data.") + header(f) + f'''<main>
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
