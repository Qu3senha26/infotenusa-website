#!/usr/bin/env python3
"""Generates service, town, privacy and 404 pages + sitemap for infotenusa.com.
Run from repo root: python3 _build/build.py   (Jekyll ignores the _build folder.)"""
import json, os, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://infotenusa.com"
PHONE, TEL, WA = "(475) 206-9136", "+14752069136", "https://wa.me/14752069136"
PT_ALT = {"/security-camera-installation/":"/pt/instalacao-de-cameras-de-seguranca/","/danbury-ct/":"/pt/danbury-ct/"}
TODAY = datetime.date.today().isoformat()
e = html.escape

SERVICES = [
 dict(slug="security-camera-installation", short="Security cameras", name="Security Camera Installation",
  title="Security Camera Installation in Brookfield & Danbury, CT | InfoTen",
  desc="Security camera systems for homes and businesses in Brookfield, Danbury and Western CT. PoE cameras, NVR recording, phone viewing. Free on-site estimate.",
  img="install", img_alt="InfoTen installer mounting an outdoor security camera",
  lead="Wired PoE camera systems that record reliably, cover the spots that matter and that you can check from your phone. Planned around your property, installed clean, and set up on your phone before we leave.",
  includes=["Coverage plan: we walk the property and mark each camera's field of view","PoE IP cameras: domes, bullets, turrets and PTZ, indoor and outdoor","Network video recorder (NVR) sized for weeks of motion recording","Clean cable runs, weatherproof connections and tidy mounting","Phone app set up for you and anyone you choose","A short walkthrough on reviewing and exporting footage"],
  sections=[("Homes","Front door, driveway, backyard and side yards. Most homes need 4 to 8 cameras. We place them so faces and plates are readable, not just shapes."),
            ("Businesses","Stores, restaurants, laundromats and offices. Multi-camera coverage of entrances, registers and parking, with recording that keeps weeks of history and remote viewing for owners."),
            ("Upgrades and fixes","Old analog system, cameras that keep going offline, or a recorder that stopped recording? We check what can be reused and replace only what needs replacing.")],
  brands="Reolink, Ubiquiti UniFi Protect, Ring and other major brands",
  faq=[("How much does a security camera system cost?","It depends on the number of cameras, the cable path and the recorder. After a free on-site visit you get an itemized quote with equipment, labor and warranty listed line by line."),
       ("Wired or wireless cameras?","For most homes and every business we recommend wired PoE cameras: one cable carries power and video, so there are no batteries to charge and the picture doesn't drop with Wi-Fi. Battery cameras still have a place where running a cable isn't practical."),
       ("How long is footage kept?","It depends on the recorder's drive and how many cameras record. A typical setup keeps a few weeks of motion recording; we size the drive to what you need."),
       ("Can I see my cameras from my phone?","Yes. We install and test the app on your phone before we leave.")]),
 dict(slug="wifi-network-installation", short="Wi-Fi & networking", name="Wi-Fi & Network Installation",
  title="Whole-Home Wi-Fi & Network Installation in Brookfield & Danbury, CT | InfoTen",
  desc="Fix Wi-Fi dead zones for good. Mesh and wired access points, switches and business networks in Brookfield, Danbury and Western CT. Free on-site estimate.",
  img="wifi", img_alt="Mesh Wi-Fi unit with Ethernet backhaul installed by InfoTen",
  lead="Wi-Fi that reaches every room and every floor, built on equipment that lasts. We find where the signal drops, then fix it with the right mix of mesh units, wired access points and cabling.",
  includes=["Walk-through and signal check to find dead zones","Mesh systems (TP-Link Deco) or wired access points (UniFi, TP-Link Omada)","Ethernet backhaul where possible, for full speed on every floor","Switches, routers and firewalls for home offices and businesses","Separate guest network","Speed test before and after, so you can see the difference"],
  sections=[("Homes and condos","Multi-floor houses, basements, detached garages and condos with thick walls. We place units where they actually help, not just where there is an outlet."),
            ("Home offices","Stable video calls and a wired connection to your desk, separated from the kids' gaming and the smart TVs."),
            ("Businesses","Staff and guest Wi-Fi, PoE switches for cameras and access points, and a network that keeps your POS and phones online.")],
  brands="Ubiquiti UniFi, TP-Link Deco and Omada",
  faq=[("Why is my Wi-Fi slow in some rooms?","Distance, walls, floors and interference all weaken the signal. A single router rarely covers a multi-floor house. Adding properly placed access points, ideally wired, fixes it."),
       ("Mesh or wired access points?","Mesh is quick and works well in many homes. Wired access points give the best speed and stability, especially in larger homes and businesses. We'll recommend one after seeing the space."),
       ("Can you use the router from my internet provider?","Often, yes. We can put it in bridge mode and run your own system behind it, or build around it, depending on the provider."),
       ("Do you set up business networks?","Yes: staff and guest Wi-Fi, PoE switches, firewalls and the network behind cameras and POS systems.")]),
 dict(slug="home-theater-installation", short="Home theater & AV", name="Home Theater & AV Installation",
  title="Home Theater, TV Mounting & Surround Sound in Brookfield & Danbury, CT | InfoTen",
  desc="Home theater, surround sound, TV mounting with hidden wires and multi-room audio in Brookfield, Danbury and Western CT. Free on-site estimate.",
  img="rack", img_alt="Equipment rack with organized network and AV cabling",
  lead="From a clean TV mount with hidden wires to a dedicated 5.1 or 7.1 theater room. We design the system around the room, run the wiring right and make it easy to use with one remote.",
  includes=["TV wall mounting with wires hidden in the wall","Soundbars and 5.1 / 7.1 surround sound systems","Speaker wiring (14/4) and in-wall or in-ceiling speakers","Projectors and screens","Central equipment rack and network for streaming","Everything set up on one remote or app"],
  sections=[("Living rooms","A mounted TV, no visible cables and sound that fills the room, without turning the living room into a project."),
            ("Dedicated theaters and basements","A planned room: speaker positions, wiring, rack and calibration."),
            ("Multi-room audio","Music in the kitchen, patio and living room, controlled from your phone.")],
  brands="major TV, receiver, speaker and streaming brands",
  faq=[("Can you hide the TV wires?","Yes, in most walls we run the cables inside the wall with a proper in-wall power kit, so nothing hangs below the TV."),
       ("Do I need a receiver for surround sound?","For a true 5.1 or 7.1 system, yes. For simpler setups a good soundbar with a subwoofer can be enough. We'll recommend based on the room and budget."),
       ("Is it better to pre-wire during a renovation?","Yes. Running speaker and network cable while the walls are open costs less and gives a cleaner result."),
       ("Can you work with equipment I already have?","Often, yes. Tell us what you have and we'll be honest about whether it's worth keeping.")]),
 dict(slug="smart-home-installation", short="Smart home & locks", name="Smart Home & Smart Lock Installation",
  title="Smart Lock, Video Doorbell & Smart Home Installation in Brookfield & Danbury, CT | InfoTen",
  desc="Smart locks (including narrow-stile doors), video doorbells, outdoor cameras and home automations installed in Brookfield, Danbury and Western CT.",
  img="homecam", img_alt="Outdoor smart camera installed on a house by InfoTen",
  lead="Locks, doorbells, cameras and lighting that work together and that you control from one app. Installed properly, connected to a network that can handle them.",
  includes=["Smart locks, including retrofits on narrow-stile commercial doors","Video doorbells and outdoor smart cameras","Smart switches, lighting scenes and schedules","Connecting devices to one app","Making sure your Wi-Fi reaches the devices at the door and yard"],
  sections=[("Smart locks","Keyless entry for family, cleaners and guests, with codes you can change from your phone. We have retrofitted narrow-stile mortise doors that most off-the-shelf locks don't fit."),
            ("Doorbells and outdoor cameras","Video doorbells and smart cameras that stay online, because the Wi-Fi was checked first."),
            ("Automations","Lights on at sunset, doors locked at night, alerts when something happens.")],
  brands="Ring and other major smart home brands",
  faq=[("Will a smart lock fit my door?","Most residential doors, yes. Narrow-stile and commercial doors need specific hardware; we check the door during the visit."),
       ("My video doorbell keeps going offline. Can you fix it?","Usually the cause is weak Wi-Fi at the door or low power. We test both and fix the cause, not just reset the device."),
       ("Do I need a hub?","Some systems need one, others don't. We recommend the simplest setup that does what you want.")]),
 dict(slug="structured-wiring", short="Wiring & racks", name="Structured Wiring & Network Racks",
  title="Structured Wiring, CAT6 & Network Rack Installation in Brookfield & Danbury, CT | InfoTen",
  desc="CAT6 data runs, speaker wiring, patch panels and organized network/AV racks for homes and businesses in Brookfield, Danbury and Western CT.",
  img="rack", img_alt="Organized network rack with patch panels and switches",
  lead="The backbone behind cameras, Wi-Fi and AV. Planned cable runs, a labeled patch panel and a tidy central rack, so every system is easy to maintain and expand.",
  includes=["CAT6 data runs to rooms, access points and cameras","14/4 speaker wire for home theater and multi-room audio","Patch panels, keystone jacks and wall plates","Central network and AV racks","Labeling of every run","Documentation of what was installed"],
  sections=[("New builds and renovations","Pre-wire while the walls are open: network, speakers, cameras and TV locations, planned once and done right."),
            ("Existing homes","Clean runs through attics, basements and walls to fix Wi-Fi, add cameras or wire a home office."),
            ("Offices and stores","Organized racks and labeled cabling that make support faster and outages shorter.")],
  brands="CAT6 cable, patch panels, PoE switches and racks from established brands",
  faq=[("Why wire instead of using Wi-Fi?","A cable gives full speed and never drops. Wiring access points, cameras, TVs and desks frees your Wi-Fi for phones and laptops."),
       ("Do you label the cables?","Yes. Every run is labeled at both ends and on the patch panel."),
       ("Can you clean up a messy rack?","Yes. We re-terminate, label and organize existing equipment and cabling.")]),
]

TOWNS = [
 dict(slug="brookfield-ct", name="Brookfield", county="Fairfield County",
  intro="Brookfield is home base: our address is 9 Bristol Path. That means short drive times, quick estimate visits and fast follow-up when you need support.",
  near=["New Milford","Danbury","Newtown","Bethel","Sherman","New Fairfield"]),
 dict(slug="danbury-ct", name="Danbury", county="Fairfield County",
  intro="Danbury is next door to our Brookfield base. We work in Danbury homes, condos and businesses, and we serve Danbury's large Portuguese-speaking community in Portuguese.",
  near=["Brookfield","Bethel","New Fairfield","Ridgefield","Newtown","Redding"]),
 dict(slug="new-milford-ct", name="New Milford", county="Litchfield County",
  intro="New Milford is just north of our Brookfield base. Larger homes and properties here often need more than one Wi-Fi access point and cameras that cover long driveways and outbuildings.",
  near=["Brookfield","Sherman","New Fairfield","Southbury","Danbury"]),
 dict(slug="newtown-ct", name="Newtown", county="Fairfield County",
  intro="Newtown is a short drive east of our Brookfield base. We install camera systems, whole-home Wi-Fi and home theaters for Newtown homeowners and local businesses.",
  near=["Brookfield","Bethel","Southbury","Redding","Danbury"]),
 dict(slug="bethel-ct", name="Bethel", county="Fairfield County",
  intro="Bethel sits between Danbury and Newtown, a few minutes from our Brookfield base. We work in Bethel homes and on Main Street-area businesses.",
  near=["Danbury","Brookfield","Newtown","Redding","Ridgefield"]),
 dict(slug="ridgefield-ct", name="Ridgefield", county="Fairfield County",
  intro="We've completed AV and network projects in Ridgefield. Many Ridgefield homes are large and spread out, which is where planned wiring, wired access points and a central rack make the biggest difference.",
  near=["Danbury","Redding","Wilton","Bethel","Weston"]),
]

ICON = '<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44" fill="none" stroke="#fff" stroke-width="11"/><circle cx="50" cy="50" r="26" fill="#fff"/><circle cx="50" cy="50" r="15" fill="none" stroke="#3d77ba" stroke-width="3.5"/><path d="M50 24v52M24 50h52" stroke="#3d77ba" stroke-width="3.5"/></svg>'

BIZ = {"@type":"HomeAndConstructionBusiness","@id":SITE+"/#business","name":"InfoTen Installations","url":SITE+"/","telephone":"+1-475-206-9136",
 "address":{"@type":"PostalAddress","streetAddress":"9 Bristol Path","addressLocality":"Brookfield","addressRegion":"CT","postalCode":"06804","addressCountry":"US"},"image":SITE+"/img/install.jpg","logo":SITE+"/og-logo.png"}

def head(title, desc, path, extra_ld=(), img="og-logo.png", noindex=False, pt=None):
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in extra_ld)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{SITE}{path}">'}
{f'<link rel="alternate" hreflang="en" href="{SITE}{path}">\n<link rel="alternate" hreflang="pt" href="{SITE}{pt}">\n' if pt else ''}<link rel="icon" href="/favicon.png">
<meta name="theme-color" content="#0a1420">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/{img}">
<meta property="og:url" content="{SITE}{path}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600&family=Montserrat:wght@500;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/inner.css?v=1">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="util"><div class="wrap"><span>Free on-site estimates · Brookfield, Danbury &amp; Western CT · <b>Falamos português</b></span><span class="util-r"><a href="tel:{TEL}">{PHONE}</a><a href="{WA}">WhatsApp</a></span></div></div>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="InfoTen Installations home">{ICON}<span><b>INFO<span>TEN</span></b><small>INSTALLATIONS</small></span></a>
<nav class="nav" aria-label="Main"><a href="/#solutions">Services</a><a href="/#business">Businesses</a><a href="/#work">Our work</a><a href="/#areas">Service area</a><a class="lang" href="{pt or '/pt/'}" hreflang="pt" lang="pt">PT</a><a class="btn btn-primary" href="#contact">Free estimate</a></nav>
</div></header>
<main id="main">
'''

def crumbs(items):
    lis = " / ".join(f'<a href="{u}">{e(n)}</a>' if u else f'<span aria-current="page">{e(n)}</span>' for n,u in items)
    ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+(u or "")} for i,(n,u) in enumerate(items) if u is not None]}
    return f'<nav class="crumbs" aria-label="Breadcrumb">{lis}</nav>', ld

def contact(default_service="Security cameras", town=""):
    opts = ["Security cameras","Wi-Fi / networking","Home theater / AV","Smart home / smart lock","Wiring / rack","Business fiber","Something else"]
    o = "".join(f'<option{" selected" if x==default_service else ""}>{x}</option>' for x in opts)
    return f'''<section class="contact" id="contact"><div class="wrap">
<div class="sec-head"><span class="kicker light">Free estimate</span><h2>Tell us about your project</h2><p>Tell us what you need and we will set up a free on-site visit.</p></div>
<div class="grid">
<form class="quote" id="quote" novalidate>
<div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="row"><label>Town<input name="town" autocomplete="address-level2" value="{e(town)}"></label><label>Service<select name="service">{o}</select></label></div>
<label>Home or business?<select name="type"><option>Home</option><option>Business</option></select></label>
<label>Project details<textarea name="msg" placeholder="Example: 4 outdoor cameras for a 2-story house"></textarea></label>
<button class="btn btn-wa btn-lg" type="submit">Send request on WhatsApp</button>
<p class="note" id="qnote">Opens WhatsApp with your request filled in. Prefer a call? {PHONE}.</p>
</form>
<div class="contact-info">
<div class="item"><b>Call or text</b><a href="tel:{TEL}">{PHONE}</a></div>
<div class="item"><b>WhatsApp</b><a href="{WA}">Message us</a></div>
<div class="item"><b>Address</b><span>9 Bristol Path<br>Brookfield, CT 06804</span></div>
<div class="item"><b>Follow our work</b><a href="https://www.instagram.com/infotenusa/">@infotenusa</a></div>
</div></div></div></section>
'''

def footer():
    s = " · ".join(f'<a href="/{x["slug"]}/">{e(x["short"])}</a>' for x in SERVICES)
    t = " · ".join(f'<a href="/{x["slug"]}/">{e(x["name"])}</a>' for x in TOWNS)
    return f'''</main>
<footer><div class="wrap">
<div class="f-brand"><b>InfoTen Installations</b><br>9 Bristol Path, Brookfield, CT 06804<br><a href="tel:{TEL}">{PHONE}</a></div>
<div><b>Services</b><br>{s}</div>
<div><b>Areas</b><br>{t}</div>
<div><b>More</b><br><a href="https://www.instagram.com/infotenusa/">Instagram</a> · <a href="https://www.facebook.com/infoten.usa/">Facebook</a><br><a href="/pt/" hreflang="pt">Português</a> · <a href="/privacy/">Privacy policy</a></div>
</div><div class="wrap copy">© <span id="y">2026</span> InfoTen Installations. All rights reserved.</div></footer>
<div class="mbar" aria-label="Quick contact"><a href="tel:{TEL}">Call</a><a href="{WA}">WhatsApp</a><a class="hl" href="#contact">Free estimate</a></div>
<a class="float-wa" href="{WA}" aria-label="Message InfoTen on WhatsApp">WhatsApp</a>
<script src="/site.js"></script>
</body>
</html>
'''

def faq_html(faq):
    return "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in faq)

def faq_ld(faq):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}

def write(path, content):
    full = os.path.join(ROOT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(content)

urls = [("/", "1.0"), ("/pt/", "0.8"), ("/pt/instalacao-de-cameras-de-seguranca/", "0.8"), ("/pt/danbury-ct/", "0.8")]

# service pages
for s in SERVICES:
    path = f"/{s['slug']}/"
    cr, crld = crumbs([("Home","/"),(s["name"],path)])
    svc_ld = {"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["name"],"provider":BIZ,
              "areaServed":[{"@type":"City","name":f"{t['name']}, CT"} for t in TOWNS],"url":SITE+path,"image":f"{SITE}/img/{s['img']}.jpg"}
    others = "".join(f'<li><a href="/{o["slug"]}/">{e(o["name"])}</a></li>' for o in SERVICES if o is not s)
    towns = "".join(f'<li><a href="/{t["slug"]}/">{e(t["name"])}</a></li>' for t in TOWNS)
    body = f'''<section class="page-hero"><div class="wrap ph-grid">
<div>{cr}<span class="eyebrow">Brookfield · Danbury · Western CT</span>
<h1>{e(s["name"])} in Brookfield, Danbury &amp; Western Connecticut</h1>
<p class="lead">{e(s["lead"])}</p>{('<p class="pt-note"><a href="'+PT_ALT[path]+'" hreflang="pt" lang="pt">Leia em português →</a></p>') if path in PT_ALT else ''}
<div class="ctas"><a class="btn btn-primary btn-lg" href="#contact">Get a free on-site estimate</a><a class="btn btn-ghost btn-lg" href="tel:{TEL}">Call {PHONE}</a></div></div>
<figure class="ph-img"><img src="/img/{s['img']}.jpg" alt="{e(s['img_alt'])}" loading="eager"></figure>
</div></section>
<section><div class="wrap two-col">
<div><div class="sec-head"><span class="kicker">What's included</span><h2>What you get</h2></div><ul class="checks dark-ink">{"".join(f"<li>{e(i)}</li>" for i in s["includes"])}</ul>
<p class="muted">Equipment: {e(s["brands"])}. Your quote lists every item, labor and warranty line by line.</p></div>
<div class="stack">{"".join(f'<article class="card"><h3>{e(h)}</h3><p>{e(p)}</p></article>' for h,p in s["sections"])}</div>
</div></section>
<section class="alt"><div class="wrap"><div class="sec-head"><span class="kicker">How it works</span><h2>From first call to finished install</h2></div>
<div class="steps"><div class="step"><h3>Free on-site visit</h3><p>We look at the space and listen to what you need.</p></div><div class="step"><h3>Itemized quote</h3><p>Equipment, labor and warranty, line by line.</p></div><div class="step"><h3>Clean install</h3><p>Hidden wiring, labeled cables, space left clean.</p></div><div class="step"><h3>Set up &amp; support</h3><p>Apps on your phone before we leave, same team after.</p></div></div></div></section>
<section><div class="wrap narrow"><div class="sec-head"><span class="kicker">FAQ</span><h2>{e(s["short"])}: common questions</h2></div>{faq_html(s["faq"])}</div></section>
<section class="alt"><div class="wrap two-col"><div><h2 class="h3">Towns we serve</h2><ul class="linklist">{towns}</ul><p class="muted">Plus Sherman, New Fairfield, Redding, Weston, Wilton, Southbury and nearby towns.</p></div>
<div><h2 class="h3">Other services</h2><ul class="linklist">{others}</ul></div></div></section>
'''
    write(path, head(s["title"], s["desc"], path, [svc_ld, crld, faq_ld(s["faq"])], img=f"img/{s['img']}.jpg", pt=PT_ALT.get(path)) + body + contact({"Security cameras":"Security cameras","Wi-Fi & networking":"Wi-Fi / networking","Home theater & AV":"Home theater / AV","Smart home & locks":"Smart home / smart lock","Wiring & racks":"Wiring / rack"}[s["short"]]) + footer())
    urls.append((path, "0.9"))

# town pages
for t in TOWNS:
    path = f"/{t['slug']}/"
    n = t["name"]
    cr, crld = crumbs([("Home","/"),("Service area","/#areas"),(f"{n}, CT",path)])
    faq = [(f"Do you offer free estimates in {n}?", f"Yes. We visit your {n} home or business, look at the space and send an itemized quote."),
           (f"What do you install in {n}?", "Security camera systems, whole-home and business Wi-Fi, home theaters and TV mounting, smart locks and doorbells, and structured wiring and network racks."),
           ("Do you speak Portuguese?", "Yes. We work in English and Portuguese.")]
    ld = {"@context":"https://schema.org", **BIZ, "areaServed":{"@type":"City","name":f"{n}, CT"}}
    svc = "".join(f'<article class="card"><h3><a href="/{s["slug"]}/">{e(s["name"])}</a></h3><p>{e(s["lead"].split(". ")[0])}.</p><a class="more-link" href="/{s["slug"]}/">Learn more →</a></article>' for s in SERVICES)
    near = ", ".join(t["near"])
    nearlinks = "".join(f'<li><a href="/{o["slug"]}/">{e(o["name"])}</a></li>' for o in TOWNS if o is not t)
    body = f'''<section class="page-hero"><div class="wrap ph-grid">
<div>{cr}<span class="eyebrow">{e(n)}, CT · {e(t["county"])}</span>
<h1>Security Cameras, Wi-Fi &amp; Home Theater Installation in {e(n)}, CT</h1>
<p class="lead">{e(t["intro"])}</p>{('<p class="pt-note"><a href="'+PT_ALT[path]+'" hreflang="pt" lang="pt">Leia em português →</a></p>') if path in PT_ALT else ''}
<div class="ctas"><a class="btn btn-primary btn-lg" href="#contact">Get a free on-site estimate</a><a class="btn btn-ghost btn-lg" href="tel:{TEL}">Call {PHONE}</a></div></div>
<figure class="ph-img"><img src="/img/drill.jpg" alt="InfoTen installer drilling for an exterior camera mount" loading="eager"></figure>
</div></section>
<section><div class="wrap"><div class="sec-head"><span class="kicker">Services in {e(n)}</span><h2>What we install for {e(n)} homes and businesses</h2><p>One local team for cameras, network and AV, so everything is planned together and works together.</p></div>
<div class="grid g3">{svc}<article class="card"><h3>Business fiber internet</h3><p>We help {e(n)} businesses check fiber availability and set up the network behind it.</p><a class="more-link" href="#contact">Ask about fiber →</a></article></div></div></section>
<section class="alt"><div class="wrap two-col">
<div><div class="sec-head"><span class="kicker">Why InfoTen</span><h2>Why {e(n)} clients call us</h2></div>
<ul class="checks dark-ink"><li>Based in Brookfield, close to {e(n)}</li><li>7 years in business, 500+ clients served</li><li>Itemized quotes: equipment, labor and warranty line by line</li><li>Clean installs with hidden, labeled wiring</li><li>Apps set up on your phone before we leave</li><li>Service in English and Portuguese</li></ul></div>
<div><h2 class="h3">Also serving near {e(n)}</h2><p class="muted">{e(near)}.</p><ul class="linklist">{nearlinks}</ul></div>
</div></section>
<section><div class="wrap narrow"><div class="sec-head"><span class="kicker">FAQ</span><h2>Questions from {e(n)} clients</h2></div>{faq_html(faq)}</div></section>
'''
    write(path, head(f"Security Cameras, Wi-Fi & Home Theater Installation in {n}, CT | InfoTen", f"Security camera, Wi-Fi, home theater and smart home installation in {n}, CT. Local Brookfield team, itemized quotes, free on-site estimate. Falamos português.", path, [ld, crld, faq_ld(faq)], img="img/drill.jpg", pt=PT_ALT.get(path)) + body + contact(town=f"{n}") + footer())
    urls.append((path, "0.8"))

# privacy
pp = "/privacy/"
priv = f'''<section class="page-hero slim"><div class="wrap"><h1>Privacy Policy</h1><p class="lead">InfoTen Installations · Last updated: December 17, 2026</p></div></section>
<section><div class="wrap narrow prose">
<p>InfoTen Installations ("InfoTen," "we," "us") installs technology for homes and businesses in Connecticut, including networking, Wi-Fi, security cameras, audio/video and business internet services. This policy explains what information we collect, how we use it, and your choices.</p>
<h2>Information we collect</h2>
<ul><li><b>Information you give us:</b> your name, business name, phone number, email address, service address, and details you share about your current internet, phone or technology needs. You may give us this through our website, a Facebook or Instagram form, WhatsApp, text message, phone, email or in person.</li>
<li><b>Information collected automatically:</b> when you visit infotenusa.com, our website host and tools such as cookies may record basic technical data like your browser type, pages visited and approximate location.</li></ul>
<h2>How we use your information</h2>
<ul><li>To answer your request, check service availability at your address, and prepare quotes.</li><li>To schedule and perform installations and support.</li><li>To contact you by phone, text, WhatsApp or email about your request or service.</li><li>To improve our services and advertising.</li></ul>
<h2>When we share information</h2>
<p>We do not sell your personal information. We share it only:</p>
<ul><li><b>With internet service providers we refer customers to,</b> so they can confirm availability at your address and give you a quote. We share it only after you ask us to check service for you.</li>
<li><b>With service providers that help us run our business,</b> such as our customer management, messaging, scheduling and invoicing tools, who may use it only to provide services to us.</li>
<li><b>When required by law</b> or to protect our rights.</li></ul>
<h2>Text messages and WhatsApp</h2>
<p>If you give us your phone number, we may contact you by text or WhatsApp about your request. Message and data rates may apply. Reply STOP to stop text messages at any time.</p>
<h2>Advertising</h2>
<p>We advertise on platforms such as Facebook and Instagram. If you submit a lead form on those platforms, the platform shares the information you enter with us. Their own privacy policies also apply.</p>
<h2>How long we keep information</h2>
<p>We keep your information as long as needed to serve you and to meet legal, tax and accounting requirements.</p>
<h2>Your choices</h2>
<p>You can ask us to see, correct or delete your information, or to stop contacting you, by calling or messaging <a href="tel:{TEL}">475-206-9136</a> or writing to us at the address below.</p>
<h2>Contact us</h2>
<p>InfoTen Installations<br>9 Bristol Path, Brookfield, CT 06804<br><a href="tel:{TEL}">475-206-9136</a><br><a href="/">infotenusa.com</a></p>
</div></section>
'''
write(pp, head("Privacy Policy | InfoTen Installations", "How InfoTen Installations collects, uses and protects your information.", pp) + priv + contact() + footer())
urls.append((pp, "0.3"))

# 404
nf = '''<section class="page-hero slim"><div class="wrap"><h1>Page not found</h1><p class="lead">The page you are looking for moved or doesn't exist.</p><div class="ctas"><a class="btn btn-primary btn-lg" href="/">Go to the home page</a><a class="btn btn-ghost btn-lg" href="tel:+14752069136">Call (475) 206-9136</a></div></div></section>
'''
open(os.path.join(ROOT,"404.html"),"w").write(head("Page not found | InfoTen Installations","Page not found.","/404.html",noindex=True)+nf+contact()+footer())

# sitemap + robots
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u,p in urls) + "</urlset>\n"
open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nDisallow: /preview/\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
import subprocess, sys
subprocess.run([sys.executable, os.path.join(ROOT,"_build","build_pt.py")], check=True)
print("built", len(urls), "urls")
