#!/usr/bin/env python3
"""Builds the shopboardhq.com pages (English + Spanish in each page).

Edit the text here, then run:  python3 build.py
It rewrites index.html, features.html, pricing.html, faq.html, terms.html, privacy.html (and older versions of
those two, see LEGAL_VERSIONS) and sitemap.xml.

Prices and module contents must match ShopBoard's catalog (app spec 24, database tables
`prices`, `offers`, `offer_products`). Change them here only after they change there.
"""
import html
import json
import hashlib
import os

CONTACT = "hello@shopboardhq.com"   # change here once the real address is set up
APP = "https://app.shopboardhq.com/"   # the ShopBoard app (its first page is the sign-in)
SITE = "https://shopboardhq.com/"
YEAR = "2026"
UPDATED = "2026-12-15"   # sitemap lastmod


def ver(path):
    """Short fingerprint of a file, so browsers fetch the new copy whenever it changes."""
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:10]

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


# ---------------------------------------------------------------- CATALOG (from ShopBoard's live catalog, spec 24)
# (key, name EN, name ES, active crew logins EN, ES, monthly $)
TIERS = [
    ("crew", "Crew", "Cuadrilla", "Up to 10", "Hasta 10", 49),
    ("shop", "Shop", "Taller", "11–25", "11–25", 99),
    ("company", "Company", "Compañía", "26–50", "26–50", 179),
    ("large", "Large", "Grande", "51–100", "51–100", 299),
]
# Modules for sale: (name EN, name ES, monthly $ for Crew, Shop, Company, Large)
MODULES = [
    ("Leads & CRM", "Prospectos y clientes (CRM)", (19, 29, 49, 79)),
    ("Job Photos & Files", "Fotos y archivos de trabajos", (15, 25, 39, 59)),
    ("Safety & Compliance", "Seguridad y cumplimiento", (25, 39, 59, 99)),
    ("Equipment Management", "Manejo de equipo", (19, 29, 49, 79)),
    ("Quality Control", "Control de calidad", (25, 39, 59, 99)),
    ("Auto-translate", "Traducción automática", (10, 15, 25, 39)),
]
ANNUAL_MONTHS = 10   # a year costs 10 months: two months free


def money(n):
    return f"${n:,}"


NAV = [("features.html", "Features", "Funciones"),
       ("pricing.html", "Pricing", "Precios"),
       ("faq.html", "FAQ", "Preguntas")]


def jsonld(data):
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False, separators=(",", ":"))}</script>\n'


ORG = {
    "@type": "Organization", "@id": SITE + "#org", "name": "ShopBoard", "url": SITE,
    "logo": SITE + "assets/logo-512.png", "email": CONTACT,
}


def head(file, title_en, title_es, desc_en, desc_es=None, ld=None):
    url = SITE + ('' if file == 'index.html' else file)
    e = html.escape
    graph = [ORG] + (ld or [])
    return f'''<!doctype html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var l;try{{l=localStorage.getItem('sb-lang')}}catch(e){{}}if(!l)l=(navigator.language||'').toLowerCase().indexOf('es')===0?'es':'en';document.documentElement.setAttribute('data-lang',l);document.documentElement.setAttribute('lang',l)}})();</script>
<title>{e(title_en)}</title>
<meta name="title-en" content="{e(title_en)}">
<meta name="title-es" content="{e(title_es)}">
<meta name="description" content="{e(desc_en)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ShopBoard">
<meta property="og:title" content="{e(title_en)}">
<meta property="og:description" content="{e(desc_en)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ShopBoard: construction management in one connected workspace">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="es_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2B2F33">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/saira-latin-900-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css?v={ver('assets/site.css')}">
{jsonld({"@context": "https://schema.org", "@graph": graph})}</head>
<body>
<a class="skip" href="#main">{T("Skip to content", "Ir al contenido")}</a>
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
    <a class="btn btn-lime" href="index.html#join">{T("Get early access", "Acceso anticipado")}</a>
  </nav>
</div></header>
'''


def footer():
    return f'''<footer class="site-foot dark"><div class="wrap">
  <div style="display:flex;flex-direction:column;gap:10px;max-width:380px">
    <a class="brand" href="index.html" aria-label="ShopBoard home">{mark(56, 18)}<span class="disp" style="font-size:20px">Shop<span class="lime">Board</span></span></a>
    <div>{T("Construction management software for contractors and field crews. One connected workspace.", "Software de administración de construcción para contratistas y cuadrillas. Un solo espacio conectado.")}</div>
  </div>
  <nav aria-label="Footer">
    <a href="features.html">{T("Features", "Funciones")}</a>
    <a href="pricing.html">{T("Pricing", "Precios")}</a>
    <a href="faq.html">{T("FAQ", "Preguntas")}</a>
    <a href="terms.html">{T("Terms", "Términos")}</a>
    <a href="privacy.html">{T("Privacy", "Privacidad")}</a>
    <a href="{APP}">{T("Sign in", "Iniciar sesión")}</a>
    <a href="mailto:{CONTACT}">{CONTACT}</a>
  </nav>
  <div class="fine">© {YEAR} ShopBoard · shopboardhq.com</div>
</div></footer>
<script src="assets/site.js?v={ver('assets/site.js')}"></script>
</body>
</html>
'''


def card(title, text, tag=None, soon=False, addon=False):
    t = f'<span class="tag{" soon" if soon else ""}{" addon" if addon else ""}">{tag}</span>' if tag else '<div class="bar"></div>'
    return f'<div class="card">{t}<h3>{title}</h3><p>{text}</p></div>'


CORE_TAG = T("Every plan", "Todos los planes")
ADDON_TAG = T("Module", "Módulo")
SOON_TAG = T("Coming soon", "Próximamente")


def module_card(title, text, bullets, tag=None):
    t = f'<span class="tag addon">{ADDON_TAG}</span>' if tag is None else f'<span class="tag">{tag}</span>'
    li = "".join(f"<li>{b}</li>" for b in bullets)
    return f'<div class="card">{t}<h3>{title}</h3><p>{text}</p><ul>{li}</ul></div>'


EARLY_NOTE = T("ShopBoard is opening to contractors in stages. Request early access and we'll contact you when there's a spot for your company.",
               "ShopBoard se está abriendo a contratistas por etapas. Pide acceso anticipado y te contactamos cuando haya lugar para tu empresa.")


def cta_band(title_en, title_es):
    return f'''<section class="wrap"><div class="cta-band dark">
  <div style="display:flex;flex-direction:column;gap:10px;max-width:640px">
    <h2 class="disp" style="font-size:clamp(26px,3.4vw,36px)">{T(title_en, title_es)}</h2>
    <p>{EARLY_NOTE}</p>
  </div>
  <div class="ctas"><a class="btn btn-lime" href="index.html#join">{T("Get early access", "Acceso anticipado")}</a></div>
</div></section>
'''


# ---------------------------------------------------------------- SCREENSHOTS
# Real screens from the ShopBoard app, taken in a sample company (no real customer data).
# Files live in assets/shots/. A screenshot is shown only when its file exists, so nothing is ever faked.
SHOTS = [
    ("board", T("Project Board", "Tablero de proyectos"),
     T("See every job and every crew on one board, and move people where they're needed.",
       "Ve cada trabajo y cada cuadrilla en un solo tablero, y mueve a la gente a donde se necesita."),
     "ShopBoard crew board: a week of jobs with the crew assigned to each day"),
    ("schedule", T("Crew scheduling", "Calendario de cuadrillas"),
     T("Each job day with its crew, address, client contacts, job chat and sign-offs in one place.",
       "Cada día de trabajo con su cuadrilla, dirección, contactos del cliente, chat y firmas en un solo lugar."),
     "ShopBoard schedule: today's job with time, address, crew and job chat"),
    ("timecard", T("Time cards", "Tarjetas de tiempo"),
     T("Hours by person and job with clock-in distance from the site. Foremen check, the office approves, payroll downloads a CSV.",
       "Horas por persona y trabajo con la distancia al marcar. El mayordomo revisa, la oficina aprueba y nómina descarga un CSV."),
     "ShopBoard time review: approved daily hours with clock-in and clock-out distance from the job and overtime"),
    ("chat", T("Crew communication", "Comunicación con la cuadrilla"),
     T("A chat for every job keeps the crew and the office on the same page. With Auto-translate, messages show in each person's language.",
       "Un chat por trabajo mantiene a la cuadrilla y la oficina al tanto. Con Traducción automática, cada quien lee en su idioma."),
     "ShopBoard job chat: crew messages on a job, one translated automatically"),
    ("safety", T("Safety sign-offs", "Firmas de seguridad"),
     T("Toolbox talks, JHAs and daily logs tracked by job and signed on the phone (Safety & Compliance module).",
       "Charlas de seguridad, JHA y bitácoras por trabajo, firmadas en el teléfono (módulo de Seguridad y cumplimiento)."),
     "ShopBoard sign-offs: daily logs, JHAs and toolbox talks due on jobs"),
    ("home", T("Built for the phone", "Hecha para el teléfono"),
     T("Today's job, address, crew and sign-offs on the phone the crew already carries.",
       "El trabajo de hoy, la dirección, la cuadrilla y las firmas en el teléfono que ya trae la cuadrilla."),
     "ShopBoard on a phone: today's job with crew, directions and job chat"),
]


def shot_files(key):
    """(desktop/any image, its size) if present."""
    for ext in ("webp", "png", "jpg"):
        p = f"assets/shots/{key}.{ext}"
        if os.path.exists(p):
            return p
    return None


def img_size(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return (1440, 900)


def shots_section():
    items = []
    for key, title, cap, alt in SHOTS:
        p = shot_files(key)
        if not p:
            continue
        w, h = img_size(p)
        phone = " shot-phone" if key == "home" else ""
        alt_en = html.escape(alt)
        items.append(f'''<figure class="shot{phone}"><div class="frame"><img src="{p}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt_en}"></div>
  <figcaption><b>{title}</b><span>{cap}</span></figcaption></figure>''')
    if not items:
        return ""
    return f'''<section class="wrap" id="screens">
  <div class="intro"><div class="eyebrow on-light">{T("The real app", "La app real")}</div><h2 class="disp">{T("See ShopBoard at work.", "Mira ShopBoard en acción.")}</h2>
  <p>{T("These are actual ShopBoard screens, shown with a made-up sample company. Some screens use optional modules.", "Estas son pantallas reales de ShopBoard, con una empresa de ejemplo inventada. Algunas pantallas usan módulos opcionales.")}</p></div>
  <div class="shots">{"".join(items)}</div>
</section>
'''


PHONE = f'''<div class="phone-wrap" aria-hidden="true"><div class="phone"><div class="screen">
  <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="disp" style="font-size:22px">{T("Today", "Hoy")}</div><div class="muted">{T("Tue · Dec 8", "mar · 8 dic")}</div></div>
  <div class="mini"><div style="display:flex;justify-content:space-between;align-items:center"><div class="meta">6:30 AM</div><div class="pill">{T("On site", "En el sitio")}</div></div><div style="font-size:17px;font-weight:700">{T("Pergola install", "Instalación de pérgola")}</div><div class="muted">{T("Crew of 3 · Materials on trailer", "Cuadrilla de 3 · Material en el remolque")}</div><div class="mock-btn">{T("Clock in", "Marcar entrada")}</div></div>
  <div class="mini"><div class="meta">{T("Phase 2 of 3", "Fase 2 de 3")}</div><div style="font-size:17px;font-weight:700">{T("Well site: forms and pour", "Pozo: cimbra y colado")}</div><div class="muted">{T("JHA ✓ · Toolbox talk due Fri", "JHA ✓ · Charla de seguridad el viernes")}</div></div>
  <div class="mini" style="font-size:13px;color:#3E423A"><div><b style="color:#14171A">{T("Crew chat:", "Chat:")}</b> {T("Trailer's loaded, heading out.", "El remolque está cargado, ya vamos.")}</div></div>
</div></div></div>'''


def hero_visual():
    """The real dashboard/board screenshot when we have one; the drawn phone until then."""
    p = shot_files("hero")
    if not p:
        return PHONE
    w, h = img_size(p)
    return f'<div class="hero-shot"><div class="frame"><img src="{p}" width="{w}" height="{h}" fetchpriority="high" alt="ShopBoard crew board for a sample company: a week of jobs with the crew assigned to each day"></div></div>'


SOFTWARE = {
    "@type": "SoftwareApplication", "@id": SITE + "#app", "name": "ShopBoard",
    "applicationCategory": "BusinessApplication", "applicationSubCategory": "Construction management software",
    "operatingSystem": "Web browser (iPhone, Android, tablet, computer)",
    "url": SITE, "publisher": {"@id": SITE + "#org"}, "inLanguage": ["en", "es"],
    "description": "Construction management software for general contractors, subcontractors, remodelers and field-service businesses: project board, crew scheduling, time tracking, crew communication, time off, with safety, equipment and quality control modules.",
    "offers": [{"@type": "Offer", "name": f"ShopBoard {n} plan ({l} active crew logins)", "price": str(p), "priceCurrency": "USD",
                "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(p), "priceCurrency": "USD", "unitText": "MONTH"}}
               for _, n, _, l, _, p in TIERS],
}


# ---------------------------------------------------------------- HOME
def home():
    f = "index.html"
    core = [
        (T("Project Board and jobs", "Tablero de proyectos y trabajos"),
         T("Every job on one board with its crew, address, scope and contacts. Multi-week jobs run in phases.",
           "Cada trabajo en un tablero con su cuadrilla, dirección, alcance y contactos. Los trabajos largos van por fases.")),
        (T("Crew scheduling", "Calendario de cuadrillas"),
         T("Assign people to job days. Everyone sees where to be and when, and gets an alert when it changes.",
           "Asigna gente a cada día de trabajo. Todos ven dónde y cuándo, y reciben un aviso cuando cambia.")),
        (T("Time cards", "Tarjetas de tiempo"),
         T("Clock in and out on the phone with a location stamp. The foreman checks, the office approves, payroll downloads.",
           "Marcan entrada y salida en el teléfono con la ubicación. El mayordomo revisa, la oficina aprueba y nómina descarga.")),
        (T("Crew communication", "Comunicación con la cuadrilla"),
         T("Company and job chats, announcements with a \"Got it\" from each person, and a suggestion box.",
           "Chats de la empresa y de cada trabajo, anuncios con el \"Enterado\" de cada persona y un buzón de sugerencias.")),
        (T("Time off", "Tiempo libre"),
         T("Requests in the app, a foreman's recommendation, the office's decision, and it shows on the schedule.",
           "Solicitudes en la app, la recomendación del mayordomo, la decisión de la oficina, y aparece en el calendario.")),
        (T("Roles and permissions", "Roles y permisos"),
         T("Owner, Admin, Office, Foreman, Crew lead and Tech. Field crews never see prices or client contacts.",
           "Dueño, Admin, Oficina, Mayordomo, Líder y Técnico. La cuadrilla nunca ve precios ni contactos de clientes.")),
    ]
    mods = [
        (T("Safety & Compliance", "Seguridad y cumplimiento"),
         T("Safety sign-offs, toolbox talks, JHAs, daily logs, your safety manual, incident reports and an SDS library.",
           "Firmas de seguridad, charlas, JHA, bitácoras, tu manual de seguridad, reportes de incidentes y biblioteca SDS.")),
        (T("Equipment Management", "Manejo de equipo"),
         T("What you own, where it is and what shape it's in: check-outs, inspections, service and repairs.",
           "Qué tienes, dónde está y en qué condición: préstamos, inspecciones, servicio y reparaciones.")),
        (T("Quality Control", "Control de calidad"),
         T("Phase checklists with photos and sign-offs, punch lists, inspections and callbacks.",
           "Listas por fase con fotos y firmas, pendientes, inspecciones y regresos por garantía.")),
        (T("Job Photos & Files", "Fotos y archivos de trabajos"),
         T("Before, progress and completion photos and job documents, saved to your company's Dropbox by job.",
           "Fotos de antes, avance y terminado, y documentos, guardados en el Dropbox de tu empresa por trabajo.")),
        (T("Leads & CRM", "Prospectos y clientes (CRM)"),
         T("Every call from first contact to a signed job, with a customer directory.",
           "Cada llamada desde el primer contacto hasta el trabajo firmado, con directorio de clientes.")),
        (T("Auto-translate", "Traducción automática"),
         T("Chat, job scope and reports translated between English and Spanish.",
           "Chat, alcance del trabajo y reportes traducidos entre inglés y español.")),
    ]
    why = [
        (T("Built around real construction work", "Hecha para el trabajo real de construcción"),
         T("Jobs that run in phases, crews that move between sites, and the paperwork the GC wants by end of day. ShopBoard was built by a licensed contractor and is used daily on live jobs.",
           "Trabajos por fases, cuadrillas que se mueven entre obras y los papeles que el contratista general pide al final del día. ShopBoard la hizo un contratista con licencia y se usa a diario en trabajos reales.")),
        (T("For the office and the field", "Para la oficina y el campo"),
         T("The office plans, approves and reports. The crew sees their day, clocks in and signs off on the phone they already carry.",
           "La oficina planea, aprueba y reporta. La cuadrilla ve su día, marca y firma en el teléfono que ya trae.")),
        (T("One connected place", "Un solo lugar conectado"),
         T("Jobs, schedule, hours, messages and safety records live together instead of in group texts, whiteboards and spreadsheets.",
           "Trabajos, calendario, horas, mensajes y registros de seguridad juntos, en lugar de grupos de texto, pizarrones y hojas de cálculo.")),
        (T("Straightforward pricing", "Precios claros"),
         T("One price by the number of active crew logins. No per-feature surprises in the core.",
           "Un precio según el número de usuarios activos. Sin sorpresas en lo básico.")),
        (T("Add modules as you grow", "Agrega módulos al crecer"),
         T("Start with the core. Add safety, equipment, quality control and more when your company needs them.",
           "Empieza con lo básico. Agrega seguridad, equipo, control de calidad y más cuando tu empresa los necesite.")),
        (T("Easy to learn, in English and Spanish", "Fácil de aprender, en inglés y español"),
         T("Big buttons, plain words and every screen in both languages. Each person picks their own.",
           "Botones grandes, palabras sencillas y cada pantalla en los dos idiomas. Cada persona elige el suyo.")),
    ]
    core_cards = "".join(card(t, x, CORE_TAG) for t, x in core)
    mod_cards = "".join(card(t, x, ADDON_TAG, addon=True) for t, x in mods)
    why_cards = "".join(card(t, x) for t, x in why)
    return head(f, "ShopBoard: Construction Management Software for Contractors",
                "ShopBoard: software de administración de construcción para contratistas",
                "Construction management software for general contractors, subcontractors and remodelers: project board, crew scheduling, time tracking, crew communication and safety, in one place. English and Spanish.",
                ld=[SOFTWARE]) + header(f) + f'''<main id="main">
<div class="dark"><div class="wrap hero">
  <div class="hero-copy">
    <div class="eyebrow">{T("Construction management · One connected workspace", "Administración de construcción · Un solo espacio conectado")}</div>
    <h1 class="disp">{T('Run your construction business <span class="lime">from one place.</span>', 'Maneja tu empresa de construcción <span class="lime">desde un solo lugar.</span>')}</h1>
    <p class="lead">{T("ShopBoard brings your crews, schedules, projects, time tracking and communication together in one easy-to-use platform built for the construction industry, with safety management, equipment and quality control when you need them.",
                       "ShopBoard reúne tus cuadrillas, calendarios, proyectos, horas y comunicación en una plataforma fácil de usar, hecha para la construcción, con seguridad, equipo y control de calidad cuando los necesites.")}</p>
    <p class="for">{T("For general contractors, subcontractors, remodelers and field-service businesses.", "Para contratistas generales, subcontratistas, remodeladores y negocios de servicio en campo.")}</p>
    <div class="ctas"><a class="btn btn-lime" href="#join">{T("Get early access", "Acceso anticipado")}</a><a class="btn btn-ghost" href="features.html">{T("Explore features", "Ver funciones")}</a></div>
    <p class="hero-signin">{T(f'Already on ShopBoard? <a href="{APP}">Sign in</a>', f'¿Ya usas ShopBoard? <a href="{APP}">Inicia sesión</a>')}</p>
  </div>
  {hero_visual()}
</div></div>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("In every plan", "En todos los planes")}</div><h2 class="disp">{T("Everything the whiteboard did. Now in every pocket.", "Todo lo que hacía el pizarrón. Ahora en cada bolsillo.")}</h2>
  <p>{T("The core of ShopBoard runs your jobs and crews day to day, for the office and the field.",
         "Lo básico de ShopBoard maneja tus trabajos y cuadrillas día a día, para la oficina y el campo.")}</p></div>
  <div class="grid">{core_cards}</div>
</section>

{shots_section()}
<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Add what you need", "Agrega lo que necesites")}</div><h2 class="disp">{T("Modules", "Módulos")}</h2>
  <p>{T("Turn on more when your company needs it, one module at a time or in a bundle.",
         "Activa más cuando tu empresa lo necesite, un módulo a la vez o en paquete.")}</p></div>
  <div class="grid">{mod_cards}</div>
  <p style="margin:28px 0 0"><a class="more" href="features.html">{T("See every feature and what's coming →", "Ver todas las funciones y lo que viene →")}</a></p>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Why ShopBoard", "Por qué ShopBoard")}</div><h2 class="disp">{T("Made for contractors, not for a generic office.", "Hecha para contratistas, no para una oficina cualquiera.")}</h2></div>
  <div class="grid">{why_cards}</div>
</section>

<section class="wrap">
  <div class="price-card" style="max-width:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px">
    <div style="display:flex;flex-direction:column;gap:8px;max-width:720px">
      <div class="eyebrow on-light">{T("Pricing", "Precios")}</div>
      <div class="price">$49<small>{T("/mo", "/mes")}</small></div>
      <div style="font-size:16px;line-height:1.55;color:#3E423A">{T("Crew plan, up to 10 active crew logins. Larger plans from $99 a month. Annual billing gets two months free. 30-day trial.", "Plan Cuadrilla, hasta 10 usuarios activos. Planes más grandes desde $99 al mes. Pago anual con dos meses gratis. 30 días de prueba.")}</div>
    </div>
    <a class="btn btn-dark" href="pricing.html">{T("See pricing", "Ver precios")}</a>
  </div>
</section>

<section id="join" class="wrap join">
  <div class="join-copy"><div class="eyebrow on-light">{T("Early access", "Acceso anticipado")}</div><h2 class="disp">{T("Get early access.", "Pide acceso anticipado.")}</h2>
  <p class="body-copy">{T("ShopBoard is opening to contractors in stages. Tell us about your company and we'll reach out when there's a spot for your crew. No spam, and no sales calls unless you ask.",
                           "ShopBoard se está abriendo a contratistas por etapas. Cuéntanos de tu empresa y te contactamos cuando haya lugar para tu cuadrilla. Sin spam y sin llamadas de ventas, a menos que las pidas.")}</p></div>
  <div class="formbox">
    <form id="wl" novalidate>
      <label>{T("Your name", "Tu nombre")}<input type="text" name="name" autocomplete="name" maxlength="120"></label>
      <label>{T("Email", "Correo electrónico")}<input type="email" name="email" required autocomplete="email" maxlength="254"></label>
      <label>{T("Company", "Empresa")}<input type="text" name="company" autocomplete="organization" maxlength="160"></label>
      <div class="two">
        <label>{T("Crew size", "Tamaño de cuadrilla")}<select name="crew_size">
          <option value="1–10" selected>1–10</option><option value="11–25">11–25</option><option value="26–50">26–50</option><option value="51–100">51–100</option><option value="100+">100+</option></select></label>
        <label>{T("Trade", "Oficio")}<select name="trade">
          <option value="General contractor" data-en="General contractor" data-es="Contratista general">General contractor</option>
          <option value="Remodeler" data-en="Remodeler" data-es="Remodelación">Remodeler</option>
          <option value="Concrete / masonry" data-en="Concrete / masonry" data-es="Concreto / albañilería">Concrete / masonry</option>
          <option value="Framing / carpentry" data-en="Framing / carpentry" data-es="Estructura / carpintería">Framing / carpentry</option>
          <option value="Roofing" data-en="Roofing" data-es="Techos">Roofing</option>
          <option value="Electrical" data-en="Electrical" data-es="Electricidad">Electrical</option>
          <option value="Plumbing / HVAC" data-en="Plumbing / HVAC" data-es="Plomería / aire acondicionado">Plumbing / HVAC</option>
          <option value="Landscape / outdoor" data-en="Landscape / outdoor" data-es="Jardinería / exteriores">Landscape / outdoor</option>
          <option value="Field service" data-en="Field service" data-es="Servicio en campo">Field service</option>
          <option value="Other" data-en="Other" data-es="Otro">Other</option></select></label>
      </div>
      <div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <button class="btn btn-lime" type="submit" id="wl-btn">{T("Request early access", "Pedir acceso anticipado")}</button>
      <div class="err" id="wl-err" role="alert"></div>
      <div class="muted">{T('We only use your info to contact you about ShopBoard. <a href="privacy.html">Privacy</a>', 'Solo usamos tus datos para contactarte sobre ShopBoard. <a href="privacy.html">Privacidad</a>')}</div>
    </form>
    <div class="done" id="wl-done" role="status">
      <div class="check"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#14171A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="5 12 10 17 19 7"/></svg></div>
      <h3 class="disp" style="font-size:28px">{T("You're on the list.", "Ya estás en la lista.")}</h3>
      <p class="body-copy wl-thanks">{T("Thanks. We'll email you when there's a spot for your crew.", "Gracias. Te enviaremos un correo cuando haya lugar para tu cuadrilla.")}</p>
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
        (T("Project Board and jobs", "Tablero de proyectos y trabajos"),
         T("Every job with its address, scope, client and GC contacts, and crew. Plan crews on the Board and see the whole company at a glance.",
           "Cada trabajo con su dirección, alcance, contactos del cliente y del contratista general, y su cuadrilla. Planea en el Tablero y ve toda la empresa de un vistazo.")),
        (T("Crew scheduling", "Calendario de cuadrillas"),
         T("Put every job on the calendar and assign the crew. Multi-week jobs run in phases with gaps for other trades. Everyone gets an alert when they're assigned or a day changes.",
           "Pon cada trabajo en el calendario y asigna la cuadrilla. Los trabajos largos van por fases, con espacios para otros oficios. Todos reciben un aviso cuando los asignan o cambia un día.")),
        (T("Time cards and time tracking", "Tarjetas de tiempo y horas"),
         T("Clock in and out on the phone, with a location stamp at clock-in and clock-out only (no tracking in between). A reminder if someone hasn't clocked in, a flag when they clock in far from the job. The foreman checks, the office approves, and you download the week for payroll.",
           "Marcan entrada y salida en el teléfono, con la ubicación solo al marcar entrada y salida (sin rastreo entre medio). Un recordatorio si alguien no ha marcado y una alerta si marca lejos del trabajo. El mayordomo revisa, la oficina aprueba y descargas la semana para la nómina.")),
        (T("Team communication and announcements", "Comunicación y anuncios"),
         T("A company chat and job chats inside the app, so personal numbers stay out of group texts. Announcements get a \"Got it\" from each person, and you see who hasn't. A suggestion box takes ideas, signed or anonymous.",
           "Chat de la empresa y de cada trabajo dentro de la app, sin números personales en grupos de texto. Cada persona marca \"Enterado\" en los anuncios y ves quién falta. Un buzón recibe ideas, con nombre o anónimas.")),
        (T("Time-off management", "Tiempo libre"),
         T("The crew asks for time off in the app. A foreman can recommend it, and the office or owner approves or denies it. It shows on the schedule.",
           "La cuadrilla pide tiempo libre en la app. El mayordomo puede recomendarlo y la oficina o el dueño lo aprueba o lo niega. Aparece en el calendario.")),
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
         T("Works in the phone's browser and adds to the home screen like an app, with push alerts. Works on a shop or truck tablet and on a computer too.",
           "Funciona en el navegador del teléfono y se agrega a la pantalla de inicio como una app, con avisos. También en una tableta del taller o la camioneta y en la computadora.")),
    ]
    modules = [
        (T("Safety & Compliance", "Seguridad y cumplimiento"),
         T("The paperwork GCs and agencies ask for, done on the phone.", "Los papeles que piden los contratistas generales y el gobierno, hechos en el teléfono."),
         [T("Safety sign-offs: JHAs, toolbox talks and daily logs, switched on job by job, signed on the phone or the foreman's tablet", "Firmas de seguridad: JHA, charlas y bitácoras diarias, activadas trabajo por trabajo, firmadas en el teléfono o la tableta del mayordomo"),
          T("Your safety manual and weekly Safety Essentials, with each person's sign-off and short quizzes", "Tu manual de seguridad y lo esencial de cada semana, con la firma de cada persona y preguntas cortas"),
          T("Incident, accident and close-call reports with witnesses, photos and fixes", "Reportes de incidentes, accidentes y casi-accidentes con testigos, fotos y correcciones"),
          T("Safety Data Sheets (SDS) library, a kit for each truck and trailer, and QR stickers anyone can scan", "Biblioteca de hojas de seguridad (SDS), un kit para cada camioneta y remolque, y etiquetas QR que cualquiera puede escanear")]),
        (T("Equipment Management", "Manejo de equipo"),
         T("Know what you own, where it is and what shape it's in.", "Sabe qué tienes, dónde está y en qué condición."),
         [T("Equipment and vehicles with status: OK, needs repair, out of service", "Equipo y vehículos con su estado: bien, necesita reparación, fuera de servicio"),
          T("Check out to a person, truck or job, with full history", "Préstamo a una persona, camioneta o trabajo, con todo el historial"),
          T("Pre-use inspections, miles and hours readings, service due alerts", "Inspecciones antes de usar, millas y horas, avisos de servicio"),
          T("Problem reports with photos and repairs with approval limits per person", "Reportes de fallas con fotos y reparaciones con límites de aprobación por persona"),
          T("Small tools by shop or truck; vehicle papers on the phone even with no signal", "Herramienta menor por taller o camioneta; papeles del vehículo en el teléfono aun sin señal")]),
        (T("Quality Control", "Control de calidad"),
         T("Catch problems before the customer does.", "Encuentra los problemas antes que el cliente."),
         [T("Checklists by job type and phase, checked with photos and signed off", "Listas por tipo de trabajo y fase, revisadas con fotos y firmadas"),
          T("Punch lists, deficiencies and rework, verified by the foreman", "Listas de pendientes, deficiencias y retrabajos, verificados por el mayordomo"),
          T("Outside inspections and warranty callbacks", "Inspecciones externas y regresos por garantía"),
          T("Scorecards (hours vs estimate) and a QC report PDF", "Calificaciones (horas contra lo estimado) y un reporte de calidad en PDF"),
          T("Starter checklists for common trades", "Listas iniciales para los oficios más comunes")]),
        (T("Job Photos & Files", "Fotos y archivos de trabajos"),
         T("Proof of the work, kept with the job instead of on someone's phone.", "Prueba del trabajo, guardada con el trabajo y no en el teléfono de alguien."),
         [T("Before, progress and completion photos from anyone on site", "Fotos de antes, avance y terminado de cualquiera en la obra"),
          T("Short videos and job documents", "Videos cortos y documentos del trabajo"),
          T("Saved to your company's own Dropbox, organized by job", "Guardados en el Dropbox de tu propia empresa, ordenados por trabajo"),
          T("Reminders on the schedule when a job is missing its photos", "Recordatorios en el calendario cuando a un trabajo le faltan fotos")]),
        (T("Leads & CRM", "Prospectos y clientes (CRM)"),
         T("For when the phone keeps ringing: follow every lead from the first call to a signed job.", "Para cuando el teléfono no para: sigue cada prospecto desde la primera llamada hasta el trabajo firmado."),
         [T("Pipeline: new, site visit, estimating, bid sent, won or lost", "Etapas: nuevo, visita, cotizando, cotización enviada, ganado o perdido"),
          T("Site meetings on the schedule, with reminders", "Citas en sitio en el calendario, con recordatorios"),
          T("Files and photos per lead, and a Leads chat channel", "Archivos y fotos por prospecto, y un canal de chat de prospectos"),
          T("Turn a won lead into a job in one tap", "Convierte un prospecto ganado en trabajo con un toque"),
          T("Customer directory with contacts, history and duplicate merging", "Directorio de clientes con contactos, historial y unión de duplicados")]),
        (T("Auto-translate", "Traducción automática"),
         T("Everyone reads in their own language.", "Cada quien lee en su propio idioma."),
         [T("Chat messages, job scope, incident reports and QC notes translated automatically between English and Spanish", "Mensajes del chat, alcance del trabajo, reportes de incidentes y notas de calidad traducidos automáticamente entre inglés y español"),
          T("The original is always one tap away", "El original siempre a un toque"),
          T("A monthly allowance by plan size, with a usage meter", "Un límite mensual según tu plan, con medidor de uso")]),
    ]
    soon = [
        (T("Estimates and change orders with QuickBooks", "Cotizaciones y órdenes de cambio con QuickBooks"),
         T("Price list, estimates and change orders the customer signs on their phone, deposits and payment requests, connected to QuickBooks. A future offering: not part of ShopBoard today and not included in any plan or bundle.",
           "Lista de precios, cotizaciones y órdenes de cambio que el cliente firma en su teléfono, anticipos y solicitudes de pago, conectado con QuickBooks. Una oferta futura: hoy no es parte de ShopBoard ni está incluida en ningún plan o paquete.")),
        (T("Storage in ShopBoard", "Almacenamiento en ShopBoard"),
         T("Photos and files kept in ShopBoard itself, with a storage allowance based on your plan. Today, job photos and files are saved to your company's Dropbox.",
           "Fotos y archivos guardados en ShopBoard, con un límite de almacenamiento según tu plan. Hoy, las fotos y archivos se guardan en el Dropbox de tu empresa.")),
        (T("Google Drive, OneDrive and SharePoint", "Google Drive, OneDrive y SharePoint"),
         T("Connect one of these in place of Dropbox. Videos will keep going to your connected file service rather than ShopBoard's own storage.",
           "Conecta uno de estos en lugar de Dropbox. Los videos seguirán yendo a tu servicio de archivos conectado, no al almacenamiento de ShopBoard.")),
        (T("Custom subdomain and custom domain", "Subdominio y dominio propio"),
         T("Your company's own address, like yourcompany.shopboardhq.com, or your own domain.",
           "La dirección de tu propia empresa, como tuempresa.shopboardhq.com, o tu propio dominio.")),
        (T("Management dashboard and reports", "Panel de control y reportes"),
         T("Today's jobs and who's clocked in, what needs your attention, the week's hours by job and person, and jobs vs estimated hours. Reports you can filter and download.",
           "Los trabajos de hoy y quién marcó, lo que necesita tu atención, las horas de la semana por trabajo y persona, y trabajos contra horas estimadas. Reportes que puedes filtrar y descargar.")),
        (T("Schedule conflict warnings", "Avisos de choques en el calendario"),
         T("A warning before saving when someone is double-booked, off or unavailable. Managers can override with a reason.",
           "Un aviso antes de guardar cuando alguien queda en dos lugares, está libre o no disponible. Los encargados pueden continuar dando una razón.")),
        (T("Basic lead list in every plan", "Lista básica de prospectos en todos los planes"),
         T("Write down every call and turn a won lead into a job, without the full Leads & CRM module.",
           "Anota cada llamada y convierte un prospecto ganado en trabajo, sin el módulo completo de Prospectos y clientes.")),
        (T("Lead follow-up reminders", "Recordatorios de seguimiento"),
         T("Set a follow-up on any lead and get reminded when it's due.", "Pon un seguimiento a cualquier prospecto y recibe un aviso cuando toque.")),
        (T("More languages", "Más idiomas"),
         T("Auto-translate beyond English and Spanish.", "Traducción automática más allá del inglés y el español.")),
        (T("App store versions", "Versiones en las tiendas de apps"),
         T("iPhone and Android apps, alongside the browser version.", "Apps para iPhone y Android, además de la versión en el navegador.")),
    ]
    core_cards = "".join(card(t, x, CORE_TAG) for t, x in core)
    mod_cards = "".join(module_card(t, x, b) for t, x, b in modules)
    soon_cards = "".join(card(t, x, SOON_TAG, soon=True) for t, x in soon)
    return head(f, "Features: Construction Scheduling, Time Tracking & Safety · ShopBoard",
                "Funciones: calendario, horas y seguridad para construcción · ShopBoard",
                "ShopBoard features for contractors: project board, crew scheduling, construction time tracking, crew communication, time off, plus safety, equipment, quality control and photo modules.",
                ld=[SOFTWARE]) + header(f) + f'''<main id="main">
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Features", "Funciones")}</div>
  <h1 class="disp">{T('Run the crew <span class="lime">from one app.</span>', 'Maneja la cuadrilla <span class="lime">desde una app.</span>')}</h1>
  <p class="lead">{T("The core comes with every plan. Modules are there when you need them. Everything above “Coming soon” works today on live jobs.", "Lo básico viene en todos los planes. Los módulos están cuando los necesites. Todo lo que está antes de “Próximamente” ya funciona en trabajos reales.")}</p>
  <div class="ctas"><a class="btn btn-ghost" href="#core">{T("Core platform", "Plataforma básica")}</a><a class="btn btn-ghost" href="#modules">{T("Modules", "Módulos")}</a><a class="btn btn-ghost" href="#soon">{T("Coming soon", "Próximamente")}</a></div>
</div></div>

<section class="wrap" id="core">
  <div class="intro"><div class="eyebrow on-light">{T("In every plan", "En todos los planes")}</div><h2 class="disp">{T("Core platform", "Plataforma básica")}</h2>
  <p>{T("Enough to run your jobs and crews day to day without buying anything else.", "Suficiente para manejar tus trabajos y cuadrillas día a día sin comprar nada más.")}</p></div>
  <div class="grid">{core_cards}</div>
</section>

{shots_section()}
<section class="wrap" id="modules">
  <div class="intro"><div class="eyebrow on-light">{T("Add what you need", "Agrega lo que necesites")}</div><h2 class="disp">{T("Modules", "Módulos")}</h2>
  <p>{T('Each module can be added on its own or in a bundle. Turning one off hides it and keeps its records, so they\'re there when you turn it back on. <a href="pricing.html#modules">Module prices</a>.', 'Cada módulo se agrega solo o en paquete. Al apagarlo se oculta y guarda su información, así que sigue ahí cuando lo vuelvas a activar. <a href="pricing.html#modules">Precios de los módulos</a>.')}</p></div>
  <div class="grid">{mod_cards}</div>
</section>

<section class="wrap" id="soon">
  <div class="intro"><div class="eyebrow on-light">{T("Planned, not available yet", "Planeado, aún no disponible")}</div><h2 class="disp">{T("Coming soon", "Próximamente")}</h2>
  <p>{T("On our roadmap. None of these is available or included in a plan today. Each one is tested on live jobs before it comes to ShopBoard.", "En nuestro plan. Ninguna está disponible ni incluida en un plan hoy. Cada una se prueba en trabajos reales antes de llegar a ShopBoard.")}</p></div>
  <div class="grid">{soon_cards}</div>
</section>

{cta_band("Ready to try it with your crew?", "¿Listo para probarla con tu cuadrilla?")}
</main>
''' + footer()


# ---------------------------------------------------------------- PRICING
def pricing():
    f = "pricing.html"
    inc = [
        T("Project Board and jobs", "Tablero de proyectos y trabajos"),
        T("Crew scheduling", "Calendario de cuadrillas"),
        T("Time cards with location stamps, and payroll download", "Tarjetas de tiempo con ubicación y descarga para nómina"),
        T("Team chat, announcements with \"Got it\", and suggestion box", "Chat, anuncios con \"Enterado\" y buzón de sugerencias"),
        T("Time-off requests and approvals", "Solicitudes y aprobación de tiempo libre"),
        T("Roles and permissions", "Roles y permisos"),
        T("Your name, logo and colors", "Tu nombre, logo y colores"),
        T("English and Spanish", "Inglés y español"),
    ]
    tier_rows = "".join(
        f'<tr><th scope="row">{T(n_en, n_es)}</th><td>{T(l_en, l_es)}</td><td><b>{money(p)}</b>{T("/mo", "/mes")}</td><td><b>{money(p * ANNUAL_MONTHS)}</b>{T("/yr", "/año")}</td></tr>'
        for _, n_en, n_es, l_en, l_es, p in TIERS)
    tier_rows += f'<tr><th scope="row">{T("Enterprise", "Empresa")}</th><td>100+</td><td colspan="2">{T(f"Custom. <a href=\"mailto:{CONTACT}\">Contact us</a>", f"A la medida. <a href=\"mailto:{CONTACT}\">Contáctanos</a>")}</td></tr>'
    tier_heads = "".join(f'<th scope="col">{T(n_en, n_es)}<span>{T(l_en, l_es)}</span></th>' for _, n_en, n_es, l_en, l_es, _ in TIERS)
    mod_rows = "".join(
        f'<tr><th scope="row">{T(en, es)}</th>' + "".join(f'<td>{money(p)}</td>' for p in prices) + '</tr>'
        for en, es, prices in MODULES)
    how = [
        T("<b>Every active crew login counts.</b> Each person who can sign in, from the owner to the newest hand, counts toward your plan.",
          "<b>Cuenta cada usuario activo.</b> Cada persona que puede iniciar sesión, desde el dueño hasta el más nuevo, cuenta para tu plan."),
        T("<b>Growing? Upgrade.</b> Adding people beyond your plan's limit takes an upgrade to the next plan, right from the app.",
          "<b>¿Creciendo? Sube de plan.</b> Para agregar gente más allá del límite de tu plan hay que subir al siguiente, desde la app."),
        T("<b>30-day trial on every plan,</b> with every module for sale included. A payment card is required to start.",
          "<b>30 días de prueba en todos los planes,</b> con todos los módulos a la venta incluidos. Se necesita una tarjeta para empezar."),
        T("<b>After the trial, billing starts automatically</b> on the plan you chose, unless you cancel before day 30.",
          "<b>Al terminar la prueba, el cobro empieza solo</b> con el plan que elegiste, a menos que canceles antes del día 30."),
        T("<b>Monthly or annual.</b> Annual billing costs 10 months of fees: two months free.",
          "<b>Mensual o anual.</b> El pago anual cuesta 10 meses: dos meses gratis."),
        T("<b>Change anytime.</b> Additions start right away; removals and smaller plans take effect at the end of the period you paid for.",
          "<b>Cambia cuando quieras.</b> Lo que agregas empieza de inmediato; lo que quitas o un plan menor aplica al final del periodo que pagaste."),
        T("<b>Cancel anytime.</b> Your company's data is kept for 90 days so you can export it, then it's scheduled for deletion.",
          "<b>Cancela cuando quieras.</b> Los datos de tu empresa se guardan 90 días para que los exportes, y luego se programan para borrarse."),
    ]
    how_li = "".join(f"<li>{x}</li>" for x in how)
    inc_li = "".join(f"<li>{x}</li>" for x in inc)
    bundles = [
        (T("Sales", "Ventas"),
         T("For remodelers, residential contractors and service businesses.", "Para remodeladores, contratistas residenciales y negocios de servicio."),
         [T("Leads & CRM", "Prospectos y clientes (CRM)"), T("Job Photos & Files", "Fotos y archivos de trabajos")]),
        (T("Field & Safety", "Campo y seguridad"),
         T("For subcontractors, commercial and government work.", "Para subcontratistas y trabajos comerciales y de gobierno."),
         [T("Safety & Compliance", "Seguridad y cumplimiento"), T("Equipment Management", "Manejo de equipo"), T("Quality Control", "Control de calidad"), T("Job Photos & Files", "Fotos y archivos de trabajos")]),
        (T("Complete", "Completo"),
         T("For general contractors and growing companies.", "Para contratistas generales y empresas en crecimiento."),
         [T("Every module for sale, Auto-translate included", "Todos los módulos a la venta, con Traducción automática")]),
    ]
    bundle_cards = "".join(module_card(t, x, b, tag=T("Bundle", "Paquete")) for t, x, b in bundles)
    return head(f, "Pricing: Construction Management Software from $49/mo · ShopBoard",
                "Precios: software de construcción desde $49/mes · ShopBoard",
                "ShopBoard pricing by active crew logins: Crew $49, Shop $99, Company $179, Large $299 a month; annual billing gets two months free. Modules, bundles and a 30-day trial.",
                ld=[SOFTWARE]) + header(f) + f'''<main id="main">
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Pricing", "Precios")}</div>
  <h1 class="disp">{T('Priced by your crew, <span class="lime">add what you need.</span>', 'Precio según tu cuadrilla, <span class="lime">agrega lo que necesites.</span>')}</h1>
  <p class="lead">{T("Every plan includes the core platform. Your plan is set by the number of active crew logins. Add modules on their own or in a bundle.", "Todos los planes incluyen la plataforma básica. Tu plan depende del número de usuarios activos. Agrega módulos solos o en paquete.")}</p>
</div></div>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Plans", "Planes")}</div><h2 class="disp">{T("Core platform", "Plataforma básica")}</h2></div>
  <div class="table-wrap"><table class="ptable">
    <caption class="sr">{T("ShopBoard plans and prices in US dollars", "Planes y precios de ShopBoard en dólares")}</caption>
    <thead><tr><th scope="col">{T("Plan", "Plan")}</th><th scope="col">{T("Active crew logins", "Usuarios activos")}</th><th scope="col">{T("Monthly", "Mensual")}</th><th scope="col">{T("Annual (2 months free)", "Anual (2 meses gratis)")}</th></tr></thead>
    <tbody>{tier_rows}</tbody>
  </table></div>
  <div style="display:flex;flex-wrap:wrap;gap:24px;margin-top:28px;align-items:flex-start">
    <div class="card" style="flex:1 1 380px"><h3>{T("How it works", "Cómo funciona")}</h3><ul class="checks">{how_li}</ul></div>
    <div class="card" style="flex:1 1 340px"><h3>{T("Every plan includes", "Todos los planes incluyen")}</h3><ul class="checks">{inc_li}</ul>
      <p><a href="features.html#core">{T("See the core platform", "Ver la plataforma básica")}</a></p></div>
  </div>
</section>

<section class="wrap" id="modules">
  <div class="intro"><div class="eyebrow on-light">{T("Optional", "Opcional")}</div><h2 class="disp">{T("Modules", "Módulos")}</h2>
  <p>{T('Add any module to any plan. Module prices follow your plan size. Prices are per month; annual billing is 10 months. <a href="features.html#modules">What each module does</a>.', 'Agrega cualquier módulo a cualquier plan. El precio del módulo va según el tamaño de tu plan. Precios por mes; el pago anual es de 10 meses. <a href="features.html#modules">Qué hace cada módulo</a>.')}</p></div>
  <div class="table-wrap"><table class="ptable mtable">
    <caption class="sr">{T("Monthly module prices by plan, in US dollars", "Precios mensuales de módulos por plan, en dólares")}</caption>
    <thead><tr><th scope="col">{T("Module", "Módulo")}</th>{tier_heads}</tr></thead>
    <tbody>{mod_rows}</tbody>
  </table></div>
  <p class="note">{T("Enterprise module pricing is custom.", "Los precios de módulos para Empresa son a la medida.")}</p>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Packages", "Paquetes")}</div><h2 class="disp">{T("Bundles", "Paquetes")}</h2>
  <p>{T("Three bundles group the modules that go together. Bundle pricing is shown when you choose your plan, and before you switch we show what you already have and nothing changes until you confirm.", "Tres paquetes agrupan los módulos que van juntos. El precio del paquete se muestra al elegir tu plan, y antes de cambiar te mostramos lo que ya tienes; nada cambia hasta que confirmes.")}</p></div>
  <div class="grid">{bundle_cards}</div>
</section>

<section class="wrap">
  <div class="intro"><div class="eyebrow on-light">{T("Future offering", "Oferta futura")}</div><h2 class="disp">{T("Not available yet", "Aún no disponible")}</h2></div>
  <div class="grid">
    {card(T("Estimates and change orders with QuickBooks", "Cotizaciones y órdenes de cambio con QuickBooks"), T("Planned as a separate module. It can't be purchased today and isn't part of any plan or bundle.", "Planeado como un módulo aparte. Hoy no se puede comprar y no es parte de ningún plan ni paquete."), SOON_TAG, soon=True)}
    {card(T("Custom subdomain and custom domain", "Subdominio y dominio propio"), T("Your company's own web address for ShopBoard. Planned, not available yet.", "La dirección web propia de tu empresa para ShopBoard. Planeado, aún no disponible."), SOON_TAG, soon=True)}
    {card(T("Storage allowances and more file services", "Almacenamiento y más servicios de archivos"), T('Storage in ShopBoard by plan, and Google Drive, OneDrive and SharePoint connections. Today, job photos and files are saved to your company\'s Dropbox. <a href="faq.html#storage">How storage works</a>.', 'Almacenamiento en ShopBoard según tu plan, y conexión con Google Drive, OneDrive y SharePoint. Hoy, las fotos y archivos se guardan en el Dropbox de tu empresa. <a href="faq.html#storage">Cómo funciona</a>.'), SOON_TAG, soon=True)}
  </div>
</section>

{cta_band("Access opens in stages.", "El acceso se abre por etapas.")}
</main>
''' + footer()


# ---------------------------------------------------------------- FAQ
def faq():
    f = "faq.html"
    qs = [
        ("who", T("Who is ShopBoard designed for?", "¿Para quién es ShopBoard?"),
         T("General contractors, subcontractors, remodelers and field-service businesses: companies with crews in the field and someone in the office keeping the jobs, schedule and hours straight.",
           "Contratistas generales, subcontratistas, remodeladores y negocios de servicio en campo: empresas con cuadrillas en la obra y alguien en la oficina llevando los trabajos, el calendario y las horas."),
         "General contractors, subcontractors, remodelers and field-service businesses: companies with crews in the field and someone in the office keeping the jobs, schedule and hours straight."),
        ("start", T("When can I start using it?", "¿Cuándo puedo empezar a usarla?"),
         T("ShopBoard is opening to contractors in stages. Request early access and we'll contact you when there's a spot for your company.",
           "ShopBoard se está abriendo a contratistas por etapas. Pide acceso anticipado y te contactamos cuando haya lugar para tu empresa."),
         "ShopBoard is opening to contractors in stages. Request early access and we'll contact you when there's a spot for your company."),
        ("pricing", T("How does crew-based pricing work?", "¿Cómo funciona el precio por cuadrilla?"),
         T('Your plan is set by the number of active crew logins: Crew (up to 10) $49, Shop (11–25) $99, Company (26–50) $179 and Large (51–100) $299 a month, with custom pricing above 100. Every person who can sign in counts. See <a href="pricing.html">Pricing</a>.',
           'Tu plan depende del número de usuarios activos: Cuadrilla (hasta 10) $49, Taller (11–25) $99, Compañía (26–50) $179 y Grande (51–100) $299 al mes, con precio a la medida arriba de 100. Cuenta cada persona que puede iniciar sesión. Ver <a href="pricing.html">Precios</a>.'),
         "Your plan is set by the number of active crew logins: Crew (up to 10) $49, Shop (11–25) $99, Company (26–50) $179 and Large (51–100) $299 a month, with custom pricing above 100. Every person who can sign in counts."),
        ("grow", T("What happens when my company grows?", "¿Qué pasa cuando mi empresa crece?"),
         T("When you reach your plan's login limit, adding another person asks you to upgrade to the next plan. The upgrade happens in the app and is charged for the rest of the period. Your records and settings stay as they are.",
           "Cuando llegas al límite de usuarios de tu plan, agregar a otra persona te pide subir al siguiente plan. El cambio se hace en la app y se cobra por el resto del periodo. Tus registros y ajustes quedan igual."),
         "When you reach your plan's login limit, adding another person asks you to upgrade to the next plan. The upgrade happens in the app and is charged for the rest of the period. Your records and settings stay as they are."),
        ("trial", T("Is there a free trial?", "¿Hay prueba gratis?"),
         T("Yes. Every plan has a 30-day trial with every module for sale included, so you can try them all.",
           "Sí. Todos los planes tienen 30 días de prueba con todos los módulos a la venta incluidos, para que los pruebes."),
         "Yes. Every plan has a 30-day trial with every module for sale included, so you can try them all."),
        ("card", T("Is a payment card required?", "¿Se necesita una tarjeta?"),
         T("Yes, a card is required to start the trial. Billing starts automatically on the plan you chose after 30 days unless you cancel first. Card payments are handled by Stripe; ShopBoard never sees your card number.",
           "Sí, se necesita una tarjeta para empezar la prueba. El cobro empieza solo con el plan que elegiste a los 30 días, a menos que canceles antes. Los pagos con tarjeta los maneja Stripe; ShopBoard nunca ve el número de tu tarjeta."),
         "Yes, a card is required to start the trial. Billing starts automatically on the plan you chose after 30 days unless you cancel first. Card payments are handled by Stripe; ShopBoard never sees your card number."),
        ("cancel", T("Can I cancel?", "¿Puedo cancelar?"),
         T("Yes, anytime. Your plan stays active until the end of the period you paid for.",
           "Sí, cuando quieras. Tu plan sigue activo hasta el final del periodo que pagaste."),
         "Yes, anytime. Your plan stays active until the end of the period you paid for."),
        ("data", T("What happens to my data if I cancel?", "¿Qué pasa con mis datos si cancelo?"),
         T("Your company's data is retained for 90 days after cancellation, and you can export it during that time. After the retention period, it's scheduled for deletion. Files in your own Dropbox stay yours.",
           "Los datos de tu empresa se guardan 90 días después de cancelar, y puedes exportarlos en ese tiempo. Después de ese periodo, se programan para borrarse. Los archivos en tu propio Dropbox siguen siendo tuyos."),
         "Your company's data is retained for 90 days after cancellation, and you can export it during that time. After the retention period, it's scheduled for deletion. Files in your own Dropbox stay yours."),
        ("export", T("Can I export my company data?", "¿Puedo exportar los datos de mi empresa?"),
         T("Yes. The owner can download everything: your records as spreadsheet (CSV) files plus your photos, PDFs and signatures. Weekly approved hours can also be downloaded for payroll.",
           "Sí. El dueño puede descargar todo: tus registros en archivos de hoja de cálculo (CSV) más tus fotos, PDF y firmas. También puedes descargar las horas aprobadas de cada semana para la nómina."),
         "Yes. The owner can download everything: your records as spreadsheet (CSV) files plus your photos, PDFs and signatures. Weekly approved hours can also be downloaded for payroll."),
        ("storage", T("How does storage work? Can I connect external storage?", "¿Cómo funciona el almacenamiento? ¿Puedo conectar almacenamiento externo?"),
         T("Today, job photos, videos and documents are saved to your company's own Dropbox, organized by job, and stay yours. Coming soon: storage inside ShopBoard with an allowance based on your plan, and connections to Google Drive, OneDrive and SharePoint. Videos will always go to your connected file service rather than ShopBoard's own storage.",
           "Hoy, las fotos, videos y documentos de trabajo se guardan en el Dropbox de tu propia empresa, ordenados por trabajo, y siguen siendo tuyos. Próximamente: almacenamiento dentro de ShopBoard con un límite según tu plan, y conexión con Google Drive, OneDrive y SharePoint. Los videos siempre irán a tu servicio de archivos conectado, no al almacenamiento de ShopBoard."),
         "Today, job photos, videos and documents are saved to your company's own Dropbox, organized by job, and stay yours. Coming soon: storage inside ShopBoard with an allowance based on your plan, and connections to Google Drive, OneDrive and SharePoint. Videos will always go to your connected file service rather than ShopBoard's own storage."),
        ("separate", T("Can different companies access one another's information?", "¿Otras empresas pueden ver mi información?"),
         T("No. Every record in ShopBoard belongs to one company, and the database itself checks that each person only reaches their own company's records, not just the screens. Inside your company, roles and permissions decide who sees what.",
           "No. Cada registro en ShopBoard pertenece a una empresa, y la propia base de datos revisa que cada persona solo llegue a los registros de su empresa, no solo las pantallas. Dentro de tu empresa, los roles y permisos deciden quién ve qué."),
         "No. Every record in ShopBoard belongs to one company, and the database itself checks that each person only reaches their own company's records, not just the screens. Inside your company, roles and permissions decide who sees what."),
        ("phone", T("Can I use ShopBoard on a phone?", "¿Puedo usar ShopBoard en el teléfono?"),
         T("Yes. ShopBoard runs in the browser on any iPhone or Android phone, tablet or computer, and can be added to the home screen like an app, with push alerts. No app store needed. App store versions are planned.",
           "Sí. ShopBoard funciona en el navegador de cualquier iPhone, Android, tableta o computadora, y se agrega a la pantalla de inicio como una app, con avisos. No necesitas tienda de apps. Hay versiones para tiendas de apps en el plan."),
         "Yes. ShopBoard runs in the browser on any iPhone or Android phone, tablet or computer, and can be added to the home screen like an app, with push alerts. No app store needed. App store versions are planned."),
        ("modules", T("Are additional modules available?", "¿Hay módulos adicionales?"),
         T('Yes: Safety & Compliance, Equipment Management, Quality Control, Job Photos & Files, Leads & CRM and Auto-translate, on their own or in the Sales, Field & Safety or Complete bundles. Estimates and change orders with QuickBooks is a future offering and isn\'t available yet. See <a href="features.html#modules">Features</a>.',
           'Sí: Seguridad y cumplimiento, Manejo de equipo, Control de calidad, Fotos y archivos de trabajos, Prospectos y clientes (CRM) y Traducción automática, solos o en los paquetes Ventas, Campo y seguridad o Completo. Cotizaciones y órdenes de cambio con QuickBooks es una oferta futura y aún no está disponible. Ver <a href="features.html#modules">Funciones</a>.'),
         "Yes: Safety & Compliance, Equipment Management, Quality Control, Job Photos & Files, Leads & CRM and Auto-translate, on their own or in the Sales, Field & Safety or Complete bundles. Estimates and change orders with QuickBooks is a future offering and isn't available yet."),
        ("signin", T("How do I sign in?", "¿Cómo inicio sesión?"),
         T(f'If your company is already on ShopBoard, sign in at <a href="{APP}">app.shopboardhq.com</a> with the email your company invited. Add it to your home screen from there.',
           f'Si tu empresa ya usa ShopBoard, inicia sesión en <a href="{APP}">app.shopboardhq.com</a> con el correo con que te invitó tu empresa. Desde ahí agrégala a tu pantalla de inicio.'),
         "If your company is already on ShopBoard, sign in at app.shopboardhq.com with the email your company invited."),
        ("spanish", T("Does it work in Spanish?", "¿Funciona en español?"),
         T("Yes. Each person picks English or Spanish, and the whole app switches, alerts included. With the Auto-translate module, chat messages and job notes are translated too.",
           "Sí. Cada persona elige inglés o español y toda la app cambia, avisos incluidos. Con el módulo de Traducción automática, también se traducen los mensajes del chat y las notas de trabajo."),
         "Yes. Each person picks English or Spanish, and the whole app switches, alerts included. With the Auto-translate module, chat messages and job notes are translated too."),
        ("prices", T("Can my crew see what I charge?", "¿Mi cuadrilla puede ver lo que cobro?"),
         T("Techs never see prices, contract amounts or client contacts. You decide who else sees job money, person by person.",
           "Los técnicos nunca ven precios, montos de contrato ni contactos de clientes. Tú decides quién más ve el dinero del trabajo, persona por persona."),
         "Techs never see prices, contract amounts or client contacts. You decide who else sees job money, person by person."),
        ("location", T("Does it track my crew's location?", "¿Rastrea la ubicación de mi cuadrilla?"),
         T("Only at clock-in and clock-out, with the job and the time. There's no tracking in between.",
           "Solo al marcar entrada y salida, con el trabajo y la hora. No hay rastreo entre medio."),
         "Only at clock-in and clock-out, with the job and the time. There's no tracking in between."),
        ("builder", T("Who built ShopBoard?", "¿Quién hizo ShopBoard?"),
         T("Ben Garcia, a licensed Arizona contractor, built ShopBoard to run his own crews. It's used every day on live jobs, and new features are tested there first.",
           "Ben Garcia, contratista con licencia en Arizona, hizo ShopBoard para manejar sus propias cuadrillas. Se usa todos los días en trabajos reales, y las funciones nuevas se prueban ahí primero."),
         "Ben Garcia, a licensed Arizona contractor, built ShopBoard to run his own crews. It's used every day on live jobs, and new features are tested there first."),
    ]
    items = "".join(f'<details id="{k}"><summary>{q}</summary><p>{a}</p></details>' for k, q, a, _ in qs)
    import re
    faq_ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub(r"<[^>]+>", "", q.split('</span>')[0]),
         "acceptedAnswer": {"@type": "Answer", "text": plain}} for _, q, _, plain in qs]}
    return head(f, "FAQ: Pricing, Trial, Data & Phones · ShopBoard", "Preguntas: precios, prueba, datos y teléfonos · ShopBoard",
                "Answers about ShopBoard construction management software: who it's for, crew-based pricing, the 30-day trial, cancelling, data export, storage and using it on a phone.",
                ld=[faq_ld]) + header(f) + f'''<main id="main">
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("FAQ", "Preguntas")}</div>
  <h1 class="disp">{T("Questions", "Preguntas frecuentes")}</h1>
</div></div>
<section class="wrap" style="max-width:860px">
  {items}
  <p class="body-copy" style="margin-top:28px">{T(f'Something else? Email <a href="mailto:{CONTACT}">{CONTACT}</a>.', f'¿Otra pregunta? Escribe a <a href="mailto:{CONTACT}">{CONTACT}</a>.')}</p>
</section>
{cta_band("Want ShopBoard for your crew?", "¿Quieres ShopBoard para tu cuadrilla?")}
</main>
''' + footer()


# ---------------------------------------------------------------- TERMS AND PRIVACY (app spec 25)
# The texts live in legal/<page>-<version>.<lang>.md, copied from the app repo's docs/legal (approved by Ben).
# Each version: (version, date published). The newest is terms.html / privacy.html; older ones stay readable at
# terms-<version>.html / privacy-<version>.html, so every customer can see what they agreed to. To publish a new
# version: add its four files and a line here, run build.py, publish the site, then set terms_version in the app.
LEGAL_VERSIONS = [("2027-01", "2026-12-16")]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MONTHS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def long_date(ymd, lang):
    y, m, d = (int(x) for x in ymd.split("-"))
    return f"{MONTHS_EN[m - 1]} {d}, {y}" if lang == "en" else f"{d} de {MONTHS_ES[m - 1]} de {y}"


def md_inline(text):
    import re
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"([\w.+-]+@shopboardhq\.com)", r'<a href="mailto:\1">\1</a>', t) if "mailto:" not in t else t
    return t


def md_page(path, published, lang):
    """The approved text as HTML: no title line, no italic notes at the top, no ⚖️ marks, the real date."""
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    while lines and (lines[0].startswith("# ") or lines[0].strip() == "" or
                     (lines[0].startswith("*") and not lines[0].startswith("**"))):
        lines.pop(0)
    when = long_date(published, lang)
    out, para, items, table = [], [], [], []

    def flush():
        if para:
            out.append(f"<p>{md_inline(' '.join(para))}</p>"); para.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{md_inline(i)}</li>" for i in items) + "</ul>"); items.clear()
        if table:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in table if not set(r.replace("|", "").strip()) <= set("-: ")]
            head_row, body = rows[0], rows[1:]
            out.append('<div class="table-wrap"><table><thead><tr>' + "".join(f"<th>{md_inline(c)}</th>" for c in head_row)
                       + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table></div>"); table.clear()

    for raw in lines:
        line = raw.replace(" ⚖️", "").replace("⚖️", "").replace("[date published]", when).replace("[fecha de publicación]", when).rstrip()
        if not line.strip():
            flush(); continue
        if line.startswith("|"):
            if para or items: flush()
            table.append(line); continue
        if table: flush()
        if line.startswith("### "):
            flush(); out.append(f"<h3>{md_inline(line[4:])}</h3>")
        elif line.startswith("## "):
            flush(); out.append(f"<h2>{md_inline(line[3:])}</h2>")
        elif line.startswith("- "):
            if para: flush()
            items.append(line[2:])
        elif line.startswith("  ") and items:
            items[-1] += " " + line.strip()
        else:
            if items: flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


def legal_page(kind, version, published, file, older=None):
    names = {"terms": ("Terms of Service", "Términos de servicio"), "privacy": ("Privacy Policy", "Política de privacidad")}
    en_name, es_name = names[kind]
    en = md_page(f"legal/{kind}-{version}.en.md", published, "en")
    es = md_page(f"legal/{kind}-{version}.es.md", published, "es")
    note = ""
    if older:
        note = '<p class="legal-old">' + T(f'This is version {version}, kept for the record. <a href="{kind}.html">See the current {en_name}</a>.',
                                           f'Esta es la versión {version}, guardada como registro. <a href="{kind}.html">Ver los {es_name} vigentes</a>.' if kind == "terms"
                                           else f'Esta es la versión {version}, guardada como registro. <a href="{kind}.html">Ver la {es_name} vigente</a>.') + '</p>'
    past = [v for v, _ in LEGAL_VERSIONS[:-1]]
    others = ""
    if not older and past:
        others = '<p class="legal-past">' + T("Earlier versions: ", "Versiones anteriores: ") + ", ".join(f'<a href="{kind}-{v}.html">{v}</a>' for v in reversed(past)) + "</p>"
    desc = ("The Terms of Service for ShopBoard, including the subscription terms." if kind == "terms"
            else "How ShopBoard, shopboardhq.com and the waitlist handle information.")
    return head(file, f"{en_name} · ShopBoard", f"{es_name} · ShopBoard", desc) + header(file) + f'''<main id="main">
<div class="dark"><div class="wrap page-hero">
  <div class="eyebrow">{T("Legal", "Legal")}</div>
  <h1 class="disp">{T(en_name, es_name)}</h1>
</div></div>
<div class="wrap legal">{note}<div class="l-en">{en}</div><div class="l-es" lang="es">{es}</div>{others}</div>
</main>
''' + footer()


def legal_pages():
    """file name -> builder, for the newest version and every older one."""
    pages = {}
    *older, (cur, cur_date) = LEGAL_VERSIONS
    for kind in ("terms", "privacy"):
        pages[f"{kind}.html"] = (lambda k=kind: legal_page(k, cur, cur_date, f"{k}.html"))
        for v, d in older:
            pages[f"{kind}-{v}.html"] = (lambda k=kind, v=v, d=d: legal_page(k, v, d, f"{k}-{v}.html", older=True))
    return pages


def sitemap(pages):
    urls = "".join(f"  <url><loc>{SITE}{'' if p == 'index.html' else p}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


if __name__ == "__main__":
    pages = {"index.html": home, "features.html": features, "pricing.html": pricing, "faq.html": faq, **legal_pages()}
    for name, fn in pages.items():
        with open(name, "w", encoding="utf-8") as fh:
            fh.write(fn())
        print("wrote", name)
    with open("sitemap.xml", "w", encoding="utf-8") as fh:
        fh.write(sitemap(pages))
    print("wrote sitemap.xml")
