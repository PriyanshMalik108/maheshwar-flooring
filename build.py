#!/usr/bin/env python3
"""Static site generator for the Maheshwar Flooring Industries website."""
import os, html, json
OUT = os.path.dirname(os.path.abspath(__file__))
SYM = open(os.path.join(OUT, '_sym2.txt')).read()
DOTS = open(os.path.join(OUT, '_dots.txt')).read()
E = html.escape
EMAIL = 'maheshwarflooringindustriesltd@gmail.com'
SITE = 'https://priyanshmalik108.github.io/maheshwar-flooring/'
PH = lambda t='To be updated': f'<span class="ph">{t}</span>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DOC = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6"><path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/></svg>'

# ---------------------------------------------------------------- data
VERTS = [('fc', 'Floor coverings', 'Sheet flooring and mats for homes, workplaces, gyms and electrical rooms.', 'st_white_sheet'),
         ('cf', 'Coated fabrics', 'PVC leather cloth, foamed leather and laminates for seating, interiors and accessories.', 'sofa'),
         ('fs', 'Films & sheeting', 'Opaque, printed and clear PVC sheeting for covers, stationery, packaging and industry.', 'st_sheet_line'),
         ('ci', 'Compounds & infrastructure', 'PVC granules for processors and geomembranes for water and civil works.', 'st_aerial_top')]
VN = {k: n for k, n, *_ in VERTS}
APPS = {'res': 'Residential', 'com': 'Commercial & retail', 'hos': 'Hospitality', 'hc': 'Healthcare', 'fit': 'Sports & fitness',
        'auto': 'Automotive & transport', 'fur': 'Furniture & upholstery', 'ind': 'Industrial & electrical', 'inf': 'Infrastructure'}
SUN_SPEC = [('Format', 'Roll'), ('Thickness', '0.50 mm'), ('Roll width', '1.50 m and 2.00 m'), ('Roll length', '35 m'), ('Surface texture', 'Glossy'), ('Coverage per roll', '70.00 m² (2.00 m) · 52.50 m² (1.50 m)')]
SUN_FEAT = ['Comfort underfoot', 'Easy maintenance', 'Water & moisture resistance', 'Cost effective', 'Quick, flexible installation']
P = [  # slug, name, vertical, image, apps, summary, about
 ('pvc-flooring', 'PVC Flooring', 'fc', 'floor_close', ['res', 'com', 'hos', 'hc'], 'Printed vinyl sheet flooring in rolls, including the SUNSHINE range.',
  'MFIL’s printed vinyl flooring is supplied in easy-to-lay rolls. The flagship SUNSHINE range follows Indian and international design trends and is made in two roll widths.'),
 ('pvc-gym-flooring', 'PVC Gym Flooring', 'fc', 'gym', ['fit', 'com'], 'Hard-wearing PVC sheet flooring for gyms, studios and activity rooms.', 'Sheet flooring for fitness and activity spaces.'),
 ('pvc-coil-mats', 'PVC Coil Mats', 'fc', 'lobby', ['com', 'hos', 'ind'], 'Coil-loop mats for entrances and utility areas that trap dirt and moisture.', 'Coil-loop PVC matting for entrances, lobbies and work areas.'),
 ('pvc-insulating-mats', 'PVC Insulating Mats', 'fc', 'warehouse', ['ind'], 'PVC mats used in front of electrical panels, switchboards and substations.', 'Electrical insulating PVC matting for panel and switch rooms.'),
 ('pvc-leather-cloth', 'PVC Leather Cloth', 'cf', 'sofa', ['fur', 'auto'], 'Artificial leather for upholstery, seating, bags and footwear.', 'PVC-coated artificial leather cloth for upholstery and accessories.'),
 ('pvc-foamed-leather-cloth', 'PVC Foamed Leather Cloth', 'cf', 'car', ['auto', 'fur'], 'Soft, foamed artificial leather for vehicle and furniture seating.', 'Foamed PVC leather cloth with a softer hand for seating.'),
 ('pvc-printed-laminated-non-woven', 'PVC Printed Laminated with Non-Woven', 'cf', 'car_white', ['auto', 'fur'], 'Printed PVC laminated to a non-woven backing for linings and interiors.', 'Printed PVC film laminated to non-woven fabric.'),
 ('knitted-fabric', 'Knitted Fabric', 'cf', 'st_worker_line', ['fur', 'auto'], 'Knitted base fabric used for coating and lamination.', 'Knitted fabric used as a base for coated and laminated products.'),
 ('pvc-sheeting', 'PVC Sheeting', 'fs', 'st_sheet_line', ['com', 'ind'], 'Opaque and printed PVC sheeting for covers, stationery and industrial uses.', 'Flexible PVC sheeting in opaque and printed forms.'),
 ('pvc-clear-sheet', 'PVC Clear Sheet', 'fs', 'white_room', ['com', 'ind'], 'Transparent PVC sheet for covers, curtains and packaging.', 'Clear flexible PVC sheet.'),
 ('pvc-granules', 'PVC Granules', 'ci', 'st_hall', ['ind'], 'PVC compound granules for extrusion and moulding by processors.', 'PVC compound in granule form.'),
 ('geo-membrane', 'Geo Membrane', 'ci', 'st_aerial_green', ['inf'], 'PVC geomembrane for lining ponds, canals, tanks and civil works.', 'PVC geomembrane sheet for containment and waterproofing.')]
PD = {p[0]: p for p in P}
SECT = [('residential', 'Residential', 'res', 'hero_living', 'Homes and apartments need floors that look good, feel comfortable underfoot and are easy to clean.', ['Wide choice of wood and stone looks', 'Comfort underfoot', 'Water and stain resistance in kitchens', 'Quick installation over existing floors']),
        ('hospitality', 'Hospitality', 'hos', 'lobby', 'Hotels and restaurants need hard-wearing, easy-clean surfaces in lobbies, corridors and rooms.', ['Durable surface for heavy footfall', 'Easy daily cleaning', 'Entrance matting to trap dirt', 'Upholstery for seating']),
        ('healthcare', 'Healthcare', 'hc', 'hospital', 'Hospitals and clinics need floors that are quick to clean and kind to staff on long shifts.', ['Smooth surfaces that are easy to sanitise', 'Comfort underfoot', 'Few joints where dirt can collect', 'Upholstery for waiting areas']),
        ('sports-fitness', 'Sports & fitness', 'fit', 'court', 'Gyms, studios and courts need resilient floors that take impact and stay safe.', ['Resilient, cushioned surface', 'Grip underfoot', 'Hard-wearing under equipment', 'Easy to wipe down']),
        ('commercial', 'Offices & retail', 'com', 'office', 'Workplaces and shops need fast, low-disruption installs and floors that keep looking new.', ['Quick installation, minimal downtime', 'Wide range of designs', 'Easy maintenance', 'Clear sheeting for counters and partitions']),
        ('automotive', 'Automotive & transport', 'auto', 'car', 'Vehicle interiors need durable coated fabrics for seats, trims and linings.', ['Foamed leather cloth for seating', 'Laminates for linings', 'Abrasion resistance', 'Easy-clean surfaces']),
        ('furniture', 'Furniture & upholstery', 'fur', 'sofa', 'Sofas, chairs, bags and footwear rely on leather-look coated fabrics.', ['Leather-look finishes', 'Soft hand with foamed grades', 'Colour and texture options', 'Easy to clean']),
        ('industrial', 'Industrial & electrical', 'ind', 'warehouse', 'Plants, warehouses and switch rooms need protective matting and sheeting.', ['Insulating mats at electrical panels', 'Coil mats at entrances', 'Sheeting for covers and curtains', 'Granules for processors']),
        ('infrastructure', 'Infrastructure', 'inf', 'st_aerial_green', 'Water bodies, canals and civil works use geomembranes for lining and containment.', ['Lining for ponds, canals and tanks', 'Waterproofing layers', 'Large continuous sheets', 'Site installation support'])]
DIRS = [('Prem Kapoor', 'Director'), ('Bihari Lal', 'Director'), ('Mahesh Kumar', 'Director'), ('Ashish Kapur', 'Director'), ('Kiran Kumari', 'Director'), ('Deepak Kumar Varma', 'Director'), ('Ritupriya Chakravorty', 'Additional Director')]
MARKETS = [('United Kingdom', 'Europe'), ('Saudi Arabia', 'Middle East'), ('UAE (Dubai)', 'Middle East'), ('China', 'East Asia'), ('Vietnam', 'South-East Asia'), ('Singapore', 'South-East Asia')]

# ---------------------------------------------------------------- chrome
NAV = [('M:co', 'Company'), ('MEGA', 'Products'), ('visualiser.html', 'Design Studio'), ('M:res', 'Resources'), ('global.html', 'Global'), ('M:inv', 'Investors'), ('contact.html', 'Contact')]
SMALL = {'co': ('about', [('about.html', 'About MFIL'), ('leadership.html', 'Leadership & board'), ('manufacturing.html', 'Manufacturing'), ('quality.html', 'Quality & R&D'), ('sustainability.html', 'Sustainability'), ('csr.html', 'CSR'), ('projects.html', 'Projects & clients'), ('gallery.html', 'Media gallery'), ('news.html', 'News & media'), ('careers.html', 'Careers'), ('suppliers.html', 'Suppliers'), ('insights.html', 'Insights')]),
         'res': ('resources', [('applications.html', 'Applications'), ('catalogue.html', 'Design catalogue'), ('architects.html', 'Architects & specifiers'), ('documents.html', 'Document library'), ('estimator.html', 'Project estimator'), ('resources.html', 'Installation & care'), ('insights.html', 'Insights'), ('support.html', 'Client support'), ('where-to-buy.html', 'Where to buy')]),
         'inv': ('investors', [('investors.html', 'Investor centre'), ('ipo.html', 'IPO & offer documents'), ('regulation-46.html', 'Regulation 46 disclosures'), ('investors.html#financials', 'Financial results'), ('investors.html#policies', 'Codes & policies'), ('investors.html#governance', 'Corporate governance'), ('investors.html#meetings', 'General meetings'), ('investors.html#grievance', 'Investor grievance'), ('investors.html#contact', 'Investor contact')])}

def mega(p):
    cols = ''.join(f'<div><h4>{E(n)}</h4>' + ''.join(f'<a href="{p}products/{s}.html">{E(nm)}</a>' for s, nm, v, *_ in P if v == k) + '</div>' for k, n, *_ in VERTS)
    return f'<div class="mega" role="menu">{cols}<div class="all"><a class="arrow" href="{p}products.html">All products</a><a class="arrow" href="{p}visualiser.html">Design Studio</a><a class="arrow" href="{p}catalogue.html">Design catalogue (59 looks)</a><a class="arrow" href="{p}compare.html">Compare products</a><a class="arrow" href="{p}resources.html">Catalogues &amp; guides</a></div></div>'

def header(p, cur):
    items = ''
    for href, label in NAV:
        if href.startswith('M:'):
            key, links = SMALL[href[2:]]
            on = ' on' if cur in [l.split('.')[0].split('#')[0] for l, _ in links] or cur == key else ''
            items += f'<div class="mm{on}"><button type="button" aria-expanded="false" aria-haspopup="true">{label} <svg width="10" height="10" viewBox="0 0 10 10"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button><div class="mega sm" role="menu">' + ''.join(f'<a href="{p}{l}">{t}</a>' for l, t in links) + '</div></div>'
        elif href == 'MEGA':
            items += f'<div class="mm{" on" if cur=="products" else ""}"><button type="button" aria-expanded="false" aria-haspopup="true">Products <svg width="10" height="10" viewBox="0 0 10 10"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>{mega(p)}</div>'
        else:
            items += f'<a href="{p}{href}"{" class=on" if cur==href.split(".")[0] else ""}>{label}</a>'
    dl = [('index.html', 'Home'), ('about.html', 'About'), ('leadership.html', 'Leadership & board'), ('products.html', 'Products'), ('applications.html', 'Applications'), ('visualiser.html', 'Design Studio'), ('catalogue.html', 'Design catalogue'), ('architects.html', 'Architects & specifiers'), ('documents.html', 'Document library'), ('estimator.html', 'Project estimator'), ('manufacturing.html', 'Manufacturing'), ('quality.html', 'Quality & R&D'), ('global.html', 'Global reach'), ('insights.html', 'Insights'), ('compare.html', 'Compare products'), ('support.html', 'Client support'),
          ('projects.html', 'Projects & clients'), ('sustainability.html', 'Sustainability'), ('investors.html', 'Investor relations'), ('ipo.html', 'IPO & offer documents'), ('regulation-46.html', 'Regulation 46 disclosures'), ('csr.html', 'CSR'), ('gallery.html', 'Media gallery'), ('where-to-buy.html', 'Where to buy'), ('resources.html', 'Resources'), ('news.html', 'News & media'), ('careers.html', 'Careers'), ('suppliers.html', 'Suppliers'), ('contact.html', 'Contact')]
    drawer = ''.join(f'<a href="{p}{h}">{l}</a>' for h, l in dl)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="curtain" id="curtain" aria-hidden="true"><div class="plate lg"><svg viewBox="0 0 234 100"><use href="#mk"/></svg><small>MAHESHWAR FLOORING INDUSTRIES LIMITED</small></div><div class="bar"><i></i></div></div>
<div class="prog" id="prog"></div>
<header class="hd"><div class="wrap in">
 <a class="brand" href="{p}index.html" aria-label="Maheshwar Flooring Industries Limited — home"><svg class="c" viewBox="0 0 234 100"><use href="#mk"/></svg></a>
 <nav class="nav" aria-label="Main">{items}</nav>
 <button class="sbtn" type="button" aria-label="Search the site (Ctrl+K)" data-search><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg></button>
 <a class="btn pri" href="{p}contact.html?type=sample">Request a sample</a>
 <button class="burger" type="button" aria-label="Open menu"><i></i><i></i><i></i></button>
</div></header>
<nav class="drawer" aria-label="Mobile menu"><button class="x" type="button" aria-label="Close menu">×</button><button class="dsearch" type="button" data-search>Search the site…</button>{drawer}<small>{E(EMAIL)}</small></nav>
<div class="srch" role="dialog" aria-modal="true" aria-label="Search"><div class="sbox"><input type="search" placeholder="Search products, pages, investor documents…" aria-label="Search" autocomplete="off"><button type="button" class="sx" aria-label="Close search">Esc</button></div><ul class="sres"></ul></div>'''

def footer(p):
    soc = ''.join(f'<span class="s" title="{n} — link to be added" aria-label="{n} (to be added)"><svg viewBox="0 0 24 24"><path d="{d}"/></svg></span>' for n, d in [
        ('LinkedIn', 'M4 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM3 9h3v12H3zM9 9h3v1.7c.5-.9 1.7-1.9 3.5-1.9 3.4 0 4 2.2 4 5V21h-3v-6c0-1.4 0-3.2-2-3.2s-2.3 1.5-2.3 3.1V21H9z'),
        ('YouTube', 'M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1c.4-1.2.4-3.8.4-3.8s0-2.6-.4-3.8zM10 15V9l5.2 3z'),
        ('Instagram', 'M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2A3.2 3.2 0 1 1 12 8.8a3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2c-2.7 0-3 0-4.1.1C4.3 2.2 2.2 4.3 2.1 7.9 2 9 2 9.3 2 12s0 3 .1 4.1c.1 3.6 2.2 5.7 5.8 5.8 1.1.1 1.4.1 4.1.1s3 0 4.1-.1c3.6-.1 5.7-2.2 5.8-5.8.1-1.1.1-1.4.1-4.1s0-3-.1-4.1c-.1-3.6-2.2-5.7-5.8-5.8C15 2 14.7 2 12 2z')])
    col = lambda h, l: f'<div><h4>{h}</h4>' + ''.join(f'<a href="{p}{a}">{b}</a>' for a, b in l) + '</div>'
    return f'''<footer class="ftr"><div class="wrap">
 <div class="fg">
  <div><div class="plate"><svg viewBox="0 0 234 100"><use href="#mk"/></svg><small>MAHESHWAR FLOORING INDUSTRIES LIMITED</small></div>
   <p style="margin-top:16px;max-width:36ch">Maheshwar Flooring Industries Limited — PVC floor coverings, coated fabrics, films &amp; sheeting, compounds and geomembranes from SIDCUL Sitarganj, Uttarakhand.</p>
   <p style="margin-top:12px">CIN U36100DL2006PLC151880 · ISO 9001:2015</p><div class="soc">{soc}</div></div>
  {col('Company', [('about.html', 'About us'), ('leadership.html', 'Leadership'), ('manufacturing.html', 'Manufacturing'), ('sustainability.html', 'Sustainability'), ('csr.html', 'CSR'), ('gallery.html', 'Media gallery'), ('insights.html', 'Insights'), ('news.html', 'News & media'), ('careers.html', 'Careers'), ('suppliers.html', 'Suppliers')])}
  {col('Products', [('products.html?v=fc', 'Floor coverings'), ('products.html?v=cf', 'Coated fabrics'), ('products.html?v=fs', 'Films & sheeting'), ('products.html?v=ci', 'Compounds & infra'), ('visualiser.html', 'Design Studio'), ('catalogue.html', 'Design catalogue'), ('architects.html', 'For architects'), ('documents.html', 'Document library')])}
  {col('Investors', [('investors.html', 'Investor centre'), ('ipo.html', 'IPO & offer documents'), ('investors.html#financials', 'Financial results'), ('investors.html#annual', 'Annual report & return'), ('investors.html#policies', 'Codes & policies'), ('regulation-46.html', 'Regulation 46 disclosures'), ('investors.html#grievance', 'Investor grievance')])}
  {col('Connect', [('contact.html', 'Contact us'), ('support.html', 'Client support'), ('where-to-buy.html', 'Where to buy'), ('global.html', 'Export enquiries'), ('contact.html?type=sample', 'Request samples'), ('privacy.html', 'Privacy policy'), ('terms.html', 'Terms of use'), ('disclaimer.html', 'Disclaimer'), ('sitemap.html', 'Sitemap')])}
 </div>
 <div class="fb"><span>© <span id="yr">2026</span> Maheshwar Flooring Industries Limited. Photographs and footage are illustrative (Unsplash, Pexels).</span><span><a href="https://scores.sebi.gov.in/" target="_blank" rel="noopener">SEBI SCORES</a> · <a href="https://smartodr.in/" target="_blank" rel="noopener">SMART ODR</a> · Website concept by Priyansh Malik · Draft for client review</span></div>
</div></footer>
<div class="toast" role="status" aria-live="polite"></div><div class="cookie" hidden><p>We use only essential browser storage to remember your sample list. No tracking cookies. <a href="{p}privacy.html">Privacy policy</a></p><button class="btn pri" type="button">OK</button></div><div class="fab"><button class="bk" type="button" aria-label="Open sample request"><b>0</b>Sample request</button><button class="totop" type="button" aria-label="Back to top"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24" fill="none" stroke="#E3E8EC" stroke-width="2"/><circle class="pg" cx="26" cy="26" r="24" fill="none" stroke="#3CC4BE" stroke-width="2" stroke-dasharray="151" stroke-dashoffset="151"/></svg><svg class="ar" viewBox="0 0 24 24" fill="none" stroke="#0B1A2C" stroke-width="2"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button></div>
<aside class="bd2" aria-label="Sample request" data-contact="{p}contact.html"><div style="display:flex;justify-content:space-between;align-items:center"><h3>Sample request</h3><button class="btn ln bdx" type="button" style="min-height:44px;padding:0 16px">Close</button></div>
<p style="color:var(--mute);margin-top:8px;font-size:15px">Up to 6 designs per request. Our team will confirm availability and dispatch.</p><ul></ul><button class="btn pri bgo" type="button">Continue to request form</button></aside>'''

def page(name, title, desc, body, cur='', p='', solid=False, extra_js=''):
    canonical = SITE + name
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="claude:search" content="Corporate website for Maheshwar Flooring Industries Limited, an Indian manufacturer of PVC flooring, coated fabrics, sheeting and geomembranes. Visitors browse product pages, a floor visualiser, applications, manufacturing, export markets and investor relations. Dark navy and teal design with aerial factory film and animated transitions.">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#071321">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{SITE}img/og.jpg"><meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{p}img/favicon.png"><link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/css/site.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Organization","name":"Maheshwar Flooring Industries Limited","url":SITE,"logo":SITE+"img/logo_fill.png","email":EMAIL,"address":{"@type":"PostalAddress","streetAddress":"A-194(B), SIDCUL Sitarganj Industrial Area","addressLocality":"Sitarganj, Udham Singh Nagar","addressRegion":"Uttarakhand","postalCode":"262405","addressCountry":"IN"}})}</script>
</head>
<body data-root="{p}"{' data-solid="1"' if solid else ''}>
{SYM.replace('__P__', p)}
{header(p, cur)}
<main id="main">
{body}
</main>
{footer(p)}
{f'<script src="{p}assets/js/viz.js" defer></script>' if 'vzc' in body else ''}
<script src="{p}assets/js/search-index.js" defer></script>
<script src="{p}assets/js/site.js" defer></script>
{extra_js}
</body>
</html>'''

def hero_inner(p, crumbs, title, sub, media, tag='', cta=''):
    cr = f'<a href="{p}index.html">Home</a>' + ''.join(f'<span>{c}</span>' if not h else f'<span><a href="{p}{h}">{c}</a></span>' for h, c in crumbs)
    if media.endswith('.mp4'):
        m = f'<video class="bg" data-auto muted loop playsinline preload="metadata" poster="{p}img/st_aerial_plant.jpg"><source src="{p}img/{media}" type="video/mp4"></video>'
    else:
        m = f'<img class="bg" src="{p}img/{media}.jpg" alt="" fetchpriority="high">'
    return f'''<section class="hero inner">{m}<canvas class="rib" id="rib" aria-hidden="true"></canvas>{f'<span class="vtag">{tag}</span>' if tag else ''}
<div class="wrap"><nav class="crumb" aria-label="Breadcrumb">{cr}</nav><h1 class="split">{title}</h1>{f'<p class="sub rv">{sub}</p>' if sub else ''}{cta}</div></section>'''

def subnav(items):
    return '<nav class="subnav" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{i}">{l}</a>' for i, l in items) + '</div></nav>'

def pcard(p, s, extra=''):
    slug, name, v, img, apps, summ, _ = PD[s]
    return f'<a class="pc tilt" href="{p}products/{slug}.html" data-v="{v}" data-a="{" ".join(apps)}" data-cursor="View"><div class="im"><img src="{p}img/{img}.jpg" alt="" loading="lazy"></div><div class="tx"><small>{E(VN[v])}</small><h3>{E(name)}</h3><p>{E(summ)}</p></div></a>'

def mapsvg():
    return f'<div class="map rv"><svg viewBox="0 0 1000 460" role="img" aria-label="Export routes from Sitarganj, India to six countries"><defs><linearGradient id="ag" x1="0" x2="1"><stop offset="0" stop-color="#2A9ACF"/><stop offset="1" stop-color="#3CC4BE"/></linearGradient></defs><path class="dots" d="{DOTS}"/><g id="arcs"></g></svg></div>'

def bigcta(p, title='Talk to our sales and export team', sub='Product enquiries, samples, dealer partnerships and export orders.', vid=True):
    m = f'<video data-auto muted loop playsinline preload="none" poster="{p}img/st_hall.jpg"><source src="{p}img/factory_film_m.mp4" type="video/mp4"></video>' if vid else f'<img src="{p}img/st_hall.jpg" alt="">'
    return f'<section class="band"><div class="wrap"><div class="big-cta rv">{m}<h2 class="split" style="max-width:18ch">{title}</h2><p class="lead" style="color:#C9D5E1;margin-top:14px">{sub}</p><div class="cta"><a class="btn pri" href="{p}contact.html">Contact us {ARR}</a><a class="btn gh" href="{p}contact.html?type=sample">Request samples</a></div></div></div></section>'

def write(path, s):
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

def pdoc(t, note=None):
    return f'<div class="doc pend" tabindex="0">{DOC}<div><b>{t}</b><small>{note or PH()}</small></div><span class="dl">PDF</span></div>'

PAGES_INDEX = []
HERO = {'about.html': 'st_aerial_plant', 'leadership.html': 'st_worker_walk', 'quality.html': 'st_worker_line', 'csr.html': 'st_aerial_park', 'sustainability.html': 'st_river',
 'suppliers.html': 'st_forklift', 'gallery.html': 'st_hall2', 'careers.html': 'st_worker_machine', 'news.html': 'r_news', 'projects.html': 'hospital', 'applications.html': 'office',
 'global.html': 'port', 'investors.html': 'st_aerial_estate', 'ipo.html': 'st_river2', 'regulation-46.html': 'r_reg46', 'contact.html': 'st_aerial_top', 'support.html': 'r_support',
 'where-to-buy.html': 'factory', 'resources.html': 'r_resources', 'documents.html': 'r_documents', 'estimator.html': 'r_estimator', 'architects.html': 'r_architects',
 'catalogue.html': 'r_catalogue', 'visualiser.html': 'r_visualiser', 'compare.html': 'st_coating', 'products.html': 'st_white_sheet', 'insights.html': 'r_insights',
 'insights/choosing-vinyl-flooring.html': 'living_light', 'insights/sheet-vs-tiles-vs-lvt.html': 'r_formats', 'insights/caring-for-pvc-flooring.html': 'r_caring',
 'insights/what-is-pvc-coated-fabric.html': 'st_finishing', 'insights/geomembranes-explained.html': 'st_aerial_estate2', 'insights/ipo-process-india.html': 'minimal',
 'privacy.html': 'living_grey', 'terms.html': 'hero_living', 'disclaimer.html': 'court', 'sitemap.html': 'r_sitemap',
 'products/pvc-flooring.html': 'floor_close', 'products/pvc-gym-flooring.html': 'gym', 'products/pvc-coil-mats.html': 'lobby', 'products/pvc-insulating-mats.html': 'warehouse',
 'products/pvc-leather-cloth.html': 'sofa', 'products/pvc-foamed-leather-cloth.html': 'car', 'products/pvc-printed-laminated-non-woven.html': 'car_white',
 'products/knitted-fabric.html': 'st_print_line', 'products/pvc-sheeting.html': 'st_sheet_line', 'products/pvc-clear-sheet.html': 'white_room', 'products/pvc-granules.html': 'st_hall',
 'products/geo-membrane.html': 'st_aerial_green'}
import hashlib
def _ver(f):
    try: return hashlib.md5(open(os.path.join(OUT, f), 'rb').read()).hexdigest()[:8]
    except Exception: return '1'
_write = write
def write(path, s):
    import re
    for f in ['assets/css/site.css', 'assets/js/site.js', 'assets/js/studio.js', 'assets/js/studio-ui.js', 'assets/js/catalogue.js', 'assets/js/search-index.js']:
        s = re.sub(r'(src|href)="((?:\.\./)?' + re.escape(f) + ')"', lambda m: f'{m.group(1)}="{m.group(2)}?v={_ver(f)}"', s)
    if path in HERO:
        s = re.sub(r'(<img class="bg" src="(?:\.\./)?img/)[^"]+(\.jpg")', lambda m: m.group(1) + HERO[path] + m.group(2), s, count=1)
    if path == 'manufacturing.html':
        s = s.replace('poster="img/st_aerial_plant.jpg"', 'poster="img/st_roll_wind.jpg"', 1)
    if path.endswith('.html') and path != '404.html':
        t = re.search(r'<title>(.*?)</title>', s); d = re.search(r'<meta name="description" content="(.*?)"', s)
        hs = re.findall(r'<h2[^>]*>(.*?)</h2>', s)
        PAGES_INDEX.append({'u': path, 't': html.unescape(t.group(1).split(' — ')[0]) if t else path, 'd': html.unescape(d.group(1)) if d else '', 'k': ' '.join(html.unescape(re.sub('<[^>]+>', '', h)) for h in hs)[:600]})
    _write(path, s)

from pages import build_all
build_all(globals())
_write('assets/js/search-index.js', 'window.MFIL_INDEX=' + json.dumps(PAGES_INDEX, ensure_ascii=False) + ';')
print('built', len(PAGES_INDEX))
