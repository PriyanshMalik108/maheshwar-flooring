"""Page content for the MFIL site. build_all(g) receives build.py globals."""

def build_all(g):
    globals().update(g)
    import pages2; pages2.__dict__.update(g); pages2.__dict__.update({k: v for k, v in globals().items() if k in ('VZ', 'LAYERS', 'PROC', 'FAQ', 'STATES')})
    home(); about(); products(); product_pages(); applications(); manufacturing(); global_(); sustainability()
    import pages3; pages3.__dict__.update(g); pages3.build_extra()
    pages2.build_more(); projects();
    import pages4; pages4.__dict__.update(g); pages4.build_all4()
    where_to_buy(); resources(); news(); careers(); contact(); legal(); notfound(); seo()

VZ = [('original', 'Original', ''), ('oak', 'Light oak', 'wood'), ('walnut', 'Smoked walnut', 'wood'), ('grey', 'Weathered grey', 'wood'),
      ('marble', 'White marble', 'tile'), ('nero', 'Nero marble', 'tile'), ('concrete', 'Grey concrete', 'tile'), ('rustic', 'Rustic plank', 'wood')]
LAYERS = [('Protective top coat', 'A surface coating that helps resist scuffs and stains and makes cleaning easier.', 'linear-gradient(135deg,rgba(255,255,255,.75),rgba(200,235,240,.55))'),
          ('Clear wear layer', 'A transparent PVC layer that protects the printed design from foot traffic.', 'linear-gradient(135deg,rgba(160,220,235,.65),rgba(120,190,215,.5))'),
          ('Printed design film', 'The decorative layer carrying the wood, stone or pattern design.', 'url(__P__img/tx_oak.jpg) center/cover'),
          ('PVC core & backing', 'The body of the sheet that gives it strength, flexibility and comfort underfoot.', 'linear-gradient(135deg,#2c3e50,#1b2a3a)')]
PROC = [('Compounding', 'PVC resin is blended with plasticisers, stabilisers and fillers to the formulation for each product.', 'st_hall'),
        ('Calendering & coating', 'The compound is formed into film and sheet, or coated onto fabric for leather cloth.', 'st_sheet_line'),
        ('Printing & lamination', 'Designs are printed and layers are laminated together, including non-woven and knitted backings.', 'st_worker_machine'),
        ('Embossing & finishing', 'Surface textures and protective coats are applied to give the final look and feel.', 'st_white_sheet'),
        ('Inspection', 'Rolls are checked for thickness, finish and defects under the ISO 9001:2015 quality system.', 'st_worker_line'),
        ('Winding & dispatch', 'Finished material is wound into rolls, packed and moved to dispatch for India and export.', 'st_roll_wind'),
        ('Warehousing', 'Finished goods are stored and loaded for distributors, projects and export containers.', 'st_forklift'),
        ('Customer support', 'Our sales team assists with samples, quantities and installation guidance.', 'st_worker_walk')]

def stats():
    return '''<section class="stats"><div class="wrap">
<div class="st"><b><span data-n="2006">2006</span></b><span>Incorporated</span></div>
<div class="st"><b><span data-n="12">12</span></b><span>Product lines</span></div>
<div class="st"><b><span data-n="4">4</span></b><span>Product verticals</span></div>
<div class="st"><b><span data-n="6">6</span><em>+</em></b><span>Export markets</span></div>
<div class="st"><b>ISO</b><span>9001:2015 certified</span></div></div></section>'''

def hs(p):
    panels = ''.join(f'<a class="panel" href="{p}products.html?v={k}" data-cursor="Explore"><img src="{p}img/{img}.jpg" alt="" loading="lazy"><div class="t"><span class="n">0{i+1} / 04</span><h3 style="font-size:clamp(24px,2.4vw,32px);margin-top:8px">{E(n)}</h3><p style="color:#C9D5E1;margin-top:8px">{E(d)}</p><ul>' + ''.join(f'<li>{E(nm)}</li>' for s, nm, v, *_ in P if v == k) + '</ul></div></a>' for i, (k, n, d, img) in enumerate(VERTS))
    return f'''<section class="hs world"><div class="pin"><div class="track">
<div class="intro"><p class="kick">Four verticals</p><h2 class="split">One polymer. Four product worlds.</h2><p class="lead" style="margin-top:16px">From the floor under your feet to the seat of a car and the lining of a canal — scroll through what MFIL makes.</p></div>
{panels}</div><div class="bar"><i></i></div></div></section>'''

def layers(p):
    lays = ''.join(f'<div class="lay" style="background:{bg.replace("__P__", p)}"></div>' for n, d, bg in reversed(LAYERS))
    lst = ''.join(f'<div><i style="background:{bg.replace("__P__", p)}"></i><span><b>{E(n)}</b><br><span style="color:#9FB0C3;font-size:15px">{E(d)}</span></span></div>' for n, d, bg in LAYERS)
    return f'''<section class="ly world" style="height:300svh"><div class="pin wrap">
<div><p class="kick">Inside a vinyl floor</p><h2 class="split">Layer by layer.</h2><p class="lead" style="margin-top:16px">Printed vinyl sheet flooring is built up from several functional layers. Scroll to take one apart.</p><div class="lylist">{lst}</div><p class="note">Typical construction of printed PVC sheet flooring, shown for illustration. Product-specific construction to be confirmed.</p></div>
<div class="stack3d" aria-hidden="true">{lays}</div></div></section>'''

def viz_block(p, full=False):
    sw = ''.join(f'<button type="button" data-k="{k}" data-kind="{kd}" aria-pressed="{str(i==0).lower()}" class="{"orig" if k=="original" else ""}" style="{"" if k=="original" else f"background-image:url({p}img/tx_{k}.jpg)"}"><span>{n}</span></button>' for i, (k, n, kd) in enumerate(VZ))
    return f'''<div class="vz"><div class="vzf mask"><canvas id="vzc" data-base="{p}img/" aria-label="Room preview with the selected floor design" width="1600" height="1064"></canvas><span class="lbl" id="vzl">Original floor</span></div>
<div><p class="kick">Design Studio</p><h2 class="split" style="font-size:clamp(28px,3vw,40px)">See it in the room before you order.</h2><p class="lead" style="margin-top:12px">Tap a design to lay it on the floor. Lighting and shadows from the room are kept.</p>
<div class="sw" id="sw">{sw}</div><div class="vzs"><button class="btn ink" id="vzadd" type="button">Add to sample request</button>{'' if full else f'<a class="btn ln" href="{p}visualiser.html">Open Design Studio</a>'}</div>
<p class="note">Designs shown are illustrative textures. The final MFIL design catalogue is {PH()}.</p></div></div>'''

# ----------------------------------------------------------------------------- HOME
def home():
    p = ''
    hero = f'''<section class="hero"><video class="bg" id="hv" data-auto autoplay muted loop playsinline preload="auto" poster="img/factory_poster.jpg"><source src="img/factory_film_m.mp4" media="(max-width:760px)" type="video/mp4"><source src="img/factory_film_hd.mp4" type="video/mp4"></video>
<canvas class="rib" id="rib" aria-hidden="true"></canvas><span class="vtag">Illustrative footage</span>
<div class="wrap"><p class="kick" style="color:var(--teal)">SIDCUL Sitarganj · Uttarakhand · Since 2006</p><h1 class="split">Engineered PVC surfaces for the way India builds.</h1>
<p class="sub rv">Maheshwar Flooring Industries Limited makes vinyl flooring, coated fabrics, PVC sheeting, compounds and geomembranes — for homes, workplaces, vehicles and infrastructure, in India and six export markets.</p>
<div class="cta rv"><a class="btn pri" href="products.html">Explore products {ARR}</a><a class="btn gh" href="visualiser.html">Open the Design Studio</a></div>
<div class="hf rv"><div><b>12 product lines</b><span>Across four verticals</span></div><div><b>ISO 9001:2015</b><span>Certified quality system</span></div><div><b>Exports</b><span>UK · UAE · KSA · SG · VN · CN</span></div>
<button class="vp" id="vp" type="button" aria-label="Pause background film"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path id="vpi" d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg></button></div></div>
<span class="scue">Scroll</span></section>'''
    marq = '<div class="marq" aria-hidden="true"><div id="marq">' + ''.join(f'<span>{E(n)}</span>' for _, n, *_ in P) + '</div></div>'
    intro = f'''<section class="band"><div class="wrap split2">
<div><p class="kick">Who we are</p><h2 class="split">A Delhi-incorporated manufacturer with a plant in Uttarakhand’s SIDCUL estate.</h2></div>
<div class="rv"><p class="lead">Incorporated on 25 August 2006, Maheshwar Flooring Industries Limited manufactures PVC-based products at A-194(B), SIDCUL Sitarganj Industrial Area. Our range covers floor coverings, coated fabrics, films and sheeting, PVC compounds and geomembranes, supplied to distributors, projects and export customers.</p>
<div class="cta" style="margin-top:24px"><a class="btn ink" href="about.html">About MFIL</a><a class="arrow" href="manufacturing.html">How we manufacture</a></div></div></div></section>'''
    aerial = f'''<section class="band tight"><div class="wrap"><div class="mask" style="border-radius:28px;overflow:hidden;aspect-ratio:21/9;position:relative"><video data-auto muted loop playsinline preload="none" poster="img/st_aerial_estate.jpg" style="width:100%;height:100%;object-fit:cover"><source src="img/aerial_loop.mp4" type="video/mp4"></video></div>
<p class="note">Aerial footage is illustrative of an industrial estate and is not MFIL’s plant. Plant photography and drone footage: {PH()}.</p></div></section>'''
    sectors = ''.join(f'<a class="icard tilt" href="applications.html#{s}" data-cursor="View"><img src="img/{img}.jpg" alt="" loading="lazy"><div class="t"><small>Sector</small><h3>{E(n)}</h3><p>{E(d)}</p></div></a>' for s, n, a, img, d, _ in SECT[:4])
    apps = f'''<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Applications</p><h2 class="split">Where our materials work.</h2></div><a class="btn ln" href="applications.html">All nine sectors {ARR}</a></div><div class="grid g4 stg">{sectors}</div></div></section>'''
    sun = f'''<section class="band"><div class="wrap split2"><div class="pimg mask"><img src="img/hero_living.jpg" alt="Living room with wood-look vinyl floor (illustrative)" loading="lazy" data-par=".08"></div>
<div><p class="kick">Flagship range</p><h2 class="split">SUNSHINE vinyl flooring.</h2><p class="lead" style="margin-top:14px">Glossy 0.50 mm printed vinyl in 35 m rolls, in 1.50 m and 2.00 m widths — up to 70 m² from a single roll.</p>
<ul class="feat">{''.join(f'<li>{f}</li>' for f in SUN_FEAT)}</ul><div class="cta" style="margin-top:26px"><a class="btn ink" href="products/pvc-flooring.html">View specification</a><button class="btn ln" type="button" data-sample="PVC Flooring (SUNSHINE)">Add to samples</button></div></div></div></section>'''
    combos = [('r_visualiser', 'Herringbone Walnut · Sage walls'), ('r_catalogue', 'Carrara Marble · Navy walls'), ('r_insights', 'Classic Walnut · Terracotta walls'), ('r_sitemap', 'Checkerboard Marble · Charcoal walls'), ('r_architects', 'Classic Terrazzo · Atrium')]
    viz = f'''<section class="band paper"><div class="wrap split2" style="align-items:center"><div class="ba rv" id="ba" data-cursor="Drag"><img src="img/studio/living.jpg" alt="Room before"><img class="af" src="img/r_visualiser.jpg" alt="Room after with new floor and walls"><span class="hdl"></span><span class="tg l">Before</span><span class="tg r">After</span></div>
<div><p class="kick">MFIL Design Studio</p><h2 class="split">Redesign a room in one click.</h2><p class="lead" style="margin-top:12px">59 floor designs, 19 wall colours, lighting, pattern direction and scale — in real rooms or a photo of your own. Drag the slider to compare.</p>
<div class="ba-dots" id="badots">{''.join(f'<button type="button" data-img="{i}" aria-pressed="{str(k == 0).lower()}">{n}</button>' for k, (i, n) in enumerate(combos))}</div>
<div class="cta" style="margin-top:22px"><a class="btn ink" href="visualiser.html">Open the Design Studio {ARR}</a><a class="btn ln" href="catalogue.html">Browse 59 designs</a></div></div></div></section>'''
    glob = f'''<section class="band world"><div class="wrap split2"><div><p class="kick">Global reach</p><h2 class="split">From Sitarganj to six countries.</h2><p class="lead" style="margin-top:14px">MFIL exports to markets across Europe, the Middle East and Asia.</p><ul class="mkl" id="mkl"></ul><div class="cta" style="margin-top:24px"><a class="btn pri" href="global.html">Export enquiries {ARR}</a></div></div>{mapsvg()}</div></section>'''
    inv = f'''<section class="band"><div class="wrap split2"><div><p class="kick">Investor relations</p><h2 class="split">Preparing for the public markets.</h2><p class="lead" style="margin-top:14px">MFIL is an unlisted public company at the pre-IPO stage. Governance, financial and offer documents will be published here as they become available.</p>
<div class="cta" style="margin-top:24px"><a class="btn ink" href="investors.html">Investor centre</a><a class="arrow" href="investors.html#contact">Investor contact</a></div></div>
<div class="grid g2 stg"><div class="fact"><small>CIN</small><b style="font-size:16px;word-break:break-all">U36100DL2006PLC151880</b></div><div class="fact"><small>Status</small><b>Unlisted public · pre-IPO</b></div><div class="fact"><small>Incorporated</small><b>25 Aug 2006</b></div><div class="fact"><small>Board</small><b>7 directors</b></div></div></div></section>'''
    upd = f'''<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Latest</p><h2 class="split">Updates &amp; quick links.</h2></div></div><div class="grid g4 stg">
<a class="qk" href="ipo.html"><small>Investors</small><b>IPO &amp; offer documents</b><span class="arrow">Open</span></a><a class="qk" href="regulation-46.html"><small>Compliance</small><b>Regulation 46 disclosures</b><span class="arrow">Open</span></a><a class="qk" href="resources.html#downloads"><small>Downloads</small><b>Catalogues &amp; data sheets</b><span class="arrow">Open</span></a><a class="qk" href="where-to-buy.html"><small>Network</small><b>Find a dealer</b><span class="arrow">Open</span></a></div></div></section>'''
    testi = f'''<section class="band"><div class="wrap"><div class="head"><div><p class="kick">Customers</p><h2 class="split">What our customers say.</h2></div><p class="lead">Testimonials will be published with the customer’s permission.</p></div><div class="grid g3 stg">{''.join(f'<blockquote class="quote sm"><p>{PH("Customer testimonial")}</p><footer>{PH("Name, company")}</footer></blockquote>' for _ in range(3))}</div></div></section>'''
    ins = f'''<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Insights</p><h2 class="split">Learn before you buy.</h2></div><a class="btn ln" href="insights.html">All insights {ARR}</a></div><div class="grid g3 stg">
<a class="icard tilt" href="insights/choosing-vinyl-flooring.html" style="aspect-ratio:4/3" data-cursor="Read"><img src="img/living_light.jpg" alt="" loading="lazy"><div class="t"><small>Guide</small><h3>How to choose vinyl flooring</h3></div></a>
<a class="icard tilt" href="insights/sheet-vs-tiles-vs-lvt.html" style="aspect-ratio:4/3" data-cursor="Read"><img src="img/floor_close.jpg" alt="" loading="lazy"><div class="t"><small>Explainer</small><h3>Sheet vs tiles vs LVT</h3></div></a>
<a class="icard tilt" href="insights/ipo-process-india.html" style="aspect-ratio:4/3" data-cursor="Read"><img src="img/st_aerial_estate.jpg" alt="" loading="lazy"><div class="t"><small>Investors</small><h3>How an IPO works in India</h3></div></a></div></div></section>'''
    body = hero + stats() + marq + intro + hs(p) + aerial + apps + sun + layers(p) + viz + testi + glob + inv + ins + upd + bigcta(p)
    write('index.html', page('index.html', 'Maheshwar Flooring Industries Limited — PVC flooring, coated fabrics & sheeting', 'Maheshwar Flooring Industries Limited manufactures PVC vinyl flooring, coated fabrics, PVC sheeting, granules and geomembranes at SIDCUL Sitarganj, Uttarakhand, and exports to six countries.', body, 'index').replace('href="index.html"', 'href="./"', 0))

# ----------------------------------------------------------------------------- ABOUT
def about():
    p = ''
    dirs = ''.join(f'<div class="card"><div class="person"><i>{"".join(w[0] for w in n.split()[:2])}</i><div><b>{E(n)}</b><small>{r}</small></div></div></div>' for n, r in DIRS)
    body = hero_inner(p, [(None, 'About')], 'Built on polymer know-how since 2006.', 'The story, people and principles behind Maheshwar Flooring Industries Limited.', 'st_aerial_plant', 'Illustrative aerial') + subnav([('story', 'Our story'), ('facts', 'Company facts'), ('values', 'What we stand for'), ('board', 'Board of directors'), ('milestones', 'Milestones'), ('awards', 'Awards'), ('certs', 'Certifications')]) + f'''
<section class="band" id="story"><div class="wrap split2"><div><p class="kick">Our story</p><h2 class="split">From Delhi to the foothills of Uttarakhand.</h2></div>
<div class="rv"><p class="lead">Maheshwar Flooring Industries Limited was incorporated in Delhi on 25 August 2006. Its manufacturing unit is located in the SIDCUL Sitarganj Industrial Area in Udham Singh Nagar district, Uttarakhand, where it makes PVC floor coverings, coated fabrics, films and sheeting, compounds and geomembranes.</p>
<p class="lead" style="margin-top:14px">Founding story, promoter background and growth narrative: {PH()}.</p></div></div></section>
<section class="band paper" id="facts"><div class="wrap split2"><div><p class="kick">Company facts</p><h2 class="split">At a glance.</h2><p class="lead" style="margin-top:12px">As per public registration records.</p></div>
<dl class="kv rv"><dt>Legal name</dt><dd>Maheshwar Flooring Industries Limited</dd><dt>CIN</dt><dd style="word-break:break-all">U36100DL2006PLC151880</dd><dt>Date of incorporation</dt><dd>25 August 2006</dd><dt>Registrar of Companies</dt><dd>RoC Delhi</dd><dt>Company type</dt><dd>Unlisted public company</dd>
<dt>Registered office</dt><dd>10703/25, Ground Floor, Jhandewalan Road, Nabi Karim, Paharganj, New Delhi – 110055 <span class="ph">To confirm</span></dd><dt>Manufacturing unit</dt><dd>A-194(B), SIDCUL Sitarganj Industrial Area, Udham Singh Nagar, Uttarakhand – 262405</dd><dt>GSTIN (plant)</dt><dd>05AADCB5586G1ZN</dd><dt>Quality system</dt><dd>ISO 9001:2015</dd></dl></div></section>
<section class="band" id="values"><div class="wrap"><div class="head"><div><p class="kick">What we stand for</p><h2 class="split">Our principles.</h2></div></div><div class="grid g4 stg">
<div class="card"><h3>Vision</h3><p class="note">{PH()}</p></div><div class="card"><h3>Mission</h3><p class="note">{PH()}</p></div><div class="card"><h3>Quality</h3><p class="note">Manufacturing under an ISO 9001:2015 certified quality management system.</p></div><div class="card"><h3>Customers</h3><p class="note">Samples, specification support and dispatch for distributors, projects and exporters.</p></div></div></div></section>
<section class="band world" id="board"><div class="wrap"><div class="head"><div><p class="kick">Leadership</p><h2 class="split">Board of directors.</h2></div><p class="lead">As per MCA records. Profiles and photographs {PH()}.</p></div><div class="grid g3 stg">{dirs}</div></div></section>
<section class="band" id="milestones"><div class="wrap split2" style="align-items:start"><div><p class="kick">Milestones</p><h2 class="split">Our journey.</h2></div>
<div class="tl rv"><div><b>2006</b><p>Company incorporated in Delhi (25 August).</p></div><div><b>2019</b><p>GST registration of the Sitarganj, Uttarakhand plant (9 May).</p></div><div><b>Certification</b><p>ISO 9001:2015 quality management system. Year {PH()}.</p></div><div><b>Exports</b><p>Supplying customers in the UK, UAE, Saudi Arabia, Singapore, Vietnam and China.</p></div><div><b>Next</b><p>Pre-IPO stage — preparing for listing.</p></div></div></div></section>
<section class="band" id="awards"><div class="wrap grid g2 stg"><div class="card lift"><p class="kick">Awards &amp; recognition</p><h3>{PH()}</h3><p class="note">Awards will be listed only with verifiable details.</p></div><div class="card lift"><p class="kick">Memberships</p><h3>{PH()}</h3><p class="note">Industry associations and export councils.</p></div></div></section>
<section class="band paper" id="certs"><div class="wrap"><div class="head"><div><p class="kick">Certifications</p><h2 class="split">Recognised standards.</h2></div></div><div class="grid g3 stg">
<div class="card"><h3>ISO 9001:2015</h3><p class="note">Quality management system. Certificate number and body {PH()}.</p></div><div class="card"><h3>Product test reports</h3><p class="note">{PH()}</p></div><div class="card"><h3>Other registrations</h3><p class="note">{PH()}</p></div></div>
<div class="cta"><a class="btn ink" href="leadership.html">Leadership &amp; board {ARR}</a><a class="btn ln" href="investors.html">Investor centre</a></div></div></section>''' + bigcta(p)
    write('about.html', page('about.html', 'About us — Maheshwar Flooring Industries Limited', 'Company facts, board of directors, milestones and certifications of Maheshwar Flooring Industries Limited.', body, 'about'))

# ----------------------------------------------------------------------------- PRODUCTS
def products():
    p = ''
    vt = '<button type="button" data-v="all" aria-pressed="true">All</button>' + ''.join(f'<button type="button" data-v="{k}" aria-pressed="false">{E(n)}</button>' for k, n, *_ in VERTS)
    af = '<button type="button" data-a="all" aria-pressed="true">Any use</button>' + ''.join(f'<button type="button" data-a="{k}" aria-pressed="false">{E(n)}</button>' for k, n in APPS.items())
    body = hero_inner(p, [(None, 'Products')], 'Twelve products. Four verticals.', 'Filter by vertical or by where it will be used.', 'st_white_sheet', 'Illustrative footage still') + f'''
<section class="band"><div class="wrap"><div class="pill-row" id="vt" role="group" aria-label="Vertical">{vt}</div><div class="pill-row" id="af" role="group" aria-label="Application" style="margin-top:12px">{af}</div>
<div class="grid g3" id="pg" style="margin-top:32px">{''.join(pcard(p, s) for s, *_ in P)}</div><div class="cta"><a class="btn ln" href="compare.html">Compare products {ARR}</a><a class="btn ln" href="visualiser.html">Design Studio</a></div><p id="none" hidden class="lead" style="margin-top:20px">No products match. <button class="btn ln" id="clr" type="button">Clear filters</button></p></div></section>
<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Compare</p><h2 class="split">The range at a glance.</h2></div></div><div class="scroll rv"><table class="tb"><thead><tr><th>Product</th><th>Vertical</th><th>Typical uses</th><th>Specification</th></tr></thead><tbody>
{''.join(f'<tr><td><a href="products/{s}.html">{E(n)}</a></td><td>{E(VN[v])}</td><td>{", ".join(APPS[a] for a in ap)}</td><td>{"0.50 mm · 1.5/2.0 m × 35 m" if s=="pvc-flooring" else PH()}</td></tr>' for s, n, v, img, ap, *_ in P)}
</tbody></table></div></div></section>''' + bigcta(p, 'Need a product not listed?', 'Tell us the application and specification — our team will advise.')
    write('products.html', page('products.html', 'Products — Maheshwar Flooring Industries Limited', 'PVC flooring, gym flooring, coil mats, insulating mats, leather cloth, sheeting, clear sheet, granules and geomembranes from MFIL.', body, 'products'))

def product_pages():
    p = '../'
    for i, (slug, name, v, img, ap, summ, about) in enumerate(P):
        rvdata = f' data-rv="{slug}|{E(name)}|{img}"'
        sun = slug == 'pvc-flooring'
        spec = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in SUN_SPEC) if sun else ''.join(f'<dt>{a}</dt><dd>{PH()}</dd>' for a in ['Thickness', 'Width', 'Roll / pack size', 'Colours & designs', 'Finish', 'Standards'])
        feats = ''.join(f'<li>{f}</li>' for f in SUN_FEAT) if sun else f'<li>Features and performance data {PH()}</li>'
        calc = f'''<section class="band paper" id="calc"><div class="wrap split2" style="align-items:start"><div><p class="kick">Roll calculator</p><h2 class="split">How many rolls do you need?</h2><p class="lead" style="margin-top:12px">Based on the SUNSHINE roll sizes: 70.00 m² (2.00 m × 35 m) and 52.50 m² (1.50 m × 35 m).</p></div>
<div class="rv"><div class="calc"><label>Room length (m)<input id="cl" type="number" min="0" step="0.1" value="5" inputmode="decimal"></label><label>Room width (m)<input id="cw" type="number" min="0" step="0.1" value="4" inputmode="decimal"></label><label>Wastage allowance<select id="cs"><option value="0.05">5%</option><option value="0.1" selected>10%</option><option value="0.15">15%</option></select></label></div>
<div class="res"><div><b id="ra">—</b><span>Area incl. wastage</span></div><div><b id="r2">—</b><span>Rolls · 2.00 m width</span></div><div><b id="r15">—</b><span>Rolls · 1.50 m width</span></div></div><p class="note">Estimate only. Actual requirement depends on room shape, seams and design matching.</p></div></div></section>''' if sun else ''
        rel = [s for s, n2, v2, *_ in P if v2 == v and s != slug][:3]
        prev, nxt = P[i-1], P[(i+1) % len(P)]
        body = hero_inner(p, [('products.html', 'Products'), (None, E(name))], E(name), E(summ), img, '' if img.startswith('st_') is False else 'Illustrative', '') + f'''
<section class="band"><div class="wrap split2" style="align-items:start"><div class="pimg mask"><img src="{p}img/{img}.jpg" alt="{E(name)} (illustrative image)" loading="lazy"></div>
<div><p class="kick">{E(VN[v])}</p><h2 class="split" style="font-size:clamp(28px,3vw,42px)">{"SUNSHINE range" if sun else E(name)}</h2><p class="lead" style="margin-top:12px">{E(about)}</p>
<ul class="feat">{feats}</ul><div class="chips" style="margin-top:20px">{''.join(f'<a href="{p}applications.html">{APPS[a]}</a>' for a in ap)}</div>
<div class="cta" style="margin-top:26px"><button class="btn ink" type="button" data-sample="{E(name)}">Add to sample request</button><a class="btn ln" href="{p}contact.html?type=quote">Request a quote</a></div>
<div class="tools"><a href="{p}compare.html?p={slug}" class="tool"><svg viewBox="0 0 24 24"><path d="M4 6h7v12H4zM13 6h7v12h-7z"/></svg>Compare</a><button type="button" class="tool" data-print><svg viewBox="0 0 24 24"><path d="M6 9V3h12v6M6 17H4v-6h16v6h-2M7 14h10v7H7z"/></svg>Print spec</button><button type="button" class="tool" data-share><svg viewBox="0 0 24 24"><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/></svg>Share</button></div></div></div></section>
<section class="band paper"><div class="wrap split2" style="align-items:start"><div><p class="kick">Specification</p><h2 class="split">Technical details.</h2><p class="lead" style="margin-top:12px">{'From the SUNSHINE catalogue.' if sun else 'Technical data sheet to be published.'}</p><div class="docs" style="margin-top:20px">{pdoc('Product data sheet')}{pdoc('Test reports')}<a class="doc" href="{p}resources.html#install">{DOC}<div><b>Installation guidance</b><small>Page</small></div><span class="dl">View</span></a></div></div>
<dl class="kv rv">{spec}</dl></div></section>{calc}
<section class="band tight rvw" hidden><div class="wrap"><p class="kick">Recently viewed</p><div class="rvl"></div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><p class="kick">Related</p><h2 class="split">More in {E(VN[v])}.</h2></div><div class="cta"><a class="btn ln" href="{prev[0]}.html">← {E(prev[1])}</a><a class="btn ln" href="{nxt[0]}.html">{E(nxt[1])} →</a></div></div><div class="grid g3 stg">{''.join(pcard(p, s) for s in rel)}</div></div></section>''' + bigcta(p)
        body = body.replace('<section class="hero inner">', f'<section class="hero inner"{rvdata}>', 1)
        write(f'products/{slug}.html', page(f'products/{slug}.html', f'{name} — Maheshwar Flooring Industries Limited', f'{summ} Manufactured by Maheshwar Flooring Industries Limited, Sitarganj, Uttarakhand.', body, 'products', p))

# ----------------------------------------------------------------------------- APPLICATIONS
def applications():
    p = ''
    secs = ''
    for i, (sid, n, a, img, d, needs) in enumerate(SECT):
        prods = [x for x in P if a in x[4]]
        secs += f'''<section class="band{' paper' if i % 2 else ''}" id="{sid}"><div class="wrap split2"><div class="pimg mask" style="{'order:2' if i % 2 else ''}"><img src="{p}img/{img}.jpg" alt="" loading="lazy" data-par=".06"></div>
<div><p class="kick">0{i+1} · Sector</p><h2 class="split">{E(n)}</h2><p class="lead" style="margin-top:12px">{E(d)}</p><h4 style="margin-top:22px">What the space needs</h4><ul class="feat">{''.join(f'<li>{x}</li>' for x in needs)}</ul>
<h4 style="margin-top:22px">Suitable MFIL products</h4><div class="chips" style="margin-top:10px">{''.join(f'<a href="{p}products/{x[0]}.html">{E(x[1])}</a>' for x in prods)}</div></div></div></section>'''
    body = hero_inner(p, [(None, 'Applications')], 'Made for real spaces.', 'Nine sectors, the floor and surface requirements of each, and the MFIL products that suit them.', 'office') + subnav([(s[0], s[1]) for s in SECT]) + secs + bigcta(p, 'Specifying for a project?', 'Share drawings and quantities — our team will recommend materials and quantities.')
    write('applications.html', page('applications.html', 'Applications — Maheshwar Flooring Industries Limited', 'Residential, hospitality, healthcare, sports, commercial, automotive, furniture, industrial and infrastructure applications for MFIL PVC products.', body, 'applications'))

def visualiser():
    p = ''
    body = hero_inner(p, [(None, 'Floor visualiser')], 'Try a floor in seconds.', 'Lay different designs in a real room and add favourites to your sample request.', 'living_light') + f'''<section class="band"><div class="wrap">{viz_block(p, True)}</div></section>
<section class="band paper"><div class="wrap grid g3 stg"><div class="card"><h3>1 · Choose a design</h3><p class="note">Tap any swatch — the floor updates with the room’s own light and shadow.</p></div><div class="card"><h3>2 · Shortlist</h3><p class="note">Add designs to your sample request. Up to six per request.</p></div><div class="card"><h3>3 · Order samples</h3><p class="note">Send the request — our team confirms availability and dispatch.</p></div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><p class="kick">Coming next</p><h2 class="split">Upload your own room.</h2></div></div><p class="lead">Photo upload and the full MFIL design catalogue are {PH('Planned')}.</p></div></section>''' + bigcta(p)
    write('visualiser.html', page('visualiser.html', 'Floor visualiser — Maheshwar Flooring Industries Limited', 'Preview vinyl floor designs in a room and add them to a sample request.', body, 'visualiser'))

def manufacturing():
    p = ''
    proc = ''.join(f'<div><img src="{p}img/{img}.jpg" alt="" loading="lazy"><div class="t"><h3>{n}</h3><p>{d}</p></div></div>' for n, d, img in PROC)
    body = hero_inner(p, [(None, 'Manufacturing')], 'Inside the plant.', 'From PVC compound to finished roll — at SIDCUL Sitarganj, Uttarakhand.', 'aerial_loop.mp4', 'Illustrative footage') + subnav([('plant', 'The plant'), ('process', 'Process'), ('layers', 'Construction'), ('quality', 'Quality'), ('capacity', 'Capacity')]) + f'''
<section class="band" id="plant"><div class="wrap split2"><div><p class="kick">The plant</p><h2 class="split">SIDCUL Sitarganj Industrial Area.</h2><p class="lead" style="margin-top:12px">Our unit at A-194(B) sits in an established state industrial estate in Udham Singh Nagar, Uttarakhand, with road access to the Delhi NCR market. Plant area, lines and installed capacity are {PH()}.</p></div>
<div class="mask" style="border-radius:24px;overflow:hidden;aspect-ratio:4/3"><video data-auto muted loop playsinline preload="none" poster="{p}img/st_hall.jpg" style="width:100%;height:100%;object-fit:cover"><source src="{p}img/factory_film_m.mp4" type="video/mp4"></video></div></div></section>
<section class="band world" id="process"><div class="wrap"><div class="head"><div><p class="kick">Process</p><h2 class="split">How PVC becomes product.</h2></div><p class="lead">Overview of the PVC processing steps used across our range. Line-by-line detail {PH()}.</p></div><div class="proc stg">{proc}</div>
<p class="note" style="margin-top:20px">Photographs are illustrative stock footage, not MFIL’s plant.</p></div></section>
<div id="layers">{layers(p)}</div>
<section class="band" id="quality"><div class="wrap split2" style="align-items:start"><div><p class="kick">Quality</p><h2 class="split">ISO 9001:2015 quality system.</h2><p class="lead" style="margin-top:12px">Raw material checks, in-process control and final inspection under a certified quality management system.</p></div>
<div class="grid g2 stg"><div class="card"><h3>Incoming material</h3><p class="note">{PH()}</p></div><div class="card"><h3>In-process checks</h3><p class="note">{PH()}</p></div><div class="card"><h3>Laboratory &amp; testing</h3><p class="note">{PH()}</p></div><div class="card"><h3>Final inspection</h3><p class="note">{PH()}</p></div></div></div></section>
<section class="band paper" id="capacity"><div class="wrap"><div class="head"><div><p class="kick">Capacity</p><h2 class="split">Scale.</h2></div></div><div class="grid g4 stg">{''.join(f'<div class="card"><small class="note" style="margin:0">{k}</small><h3 style="margin-top:8px">{PH()}</h3></div>' for k in ['Installed capacity', 'Production lines', 'Plant area', 'Workforce'])}</div></div></section>''' + bigcta(p)
    write('manufacturing.html', page('manufacturing.html', 'Manufacturing & quality — Maheshwar Flooring Industries Limited', 'MFIL’s PVC manufacturing at SIDCUL Sitarganj, Uttarakhand: process, construction and ISO 9001:2015 quality system.', body, 'manufacturing'))

def global_():
    p = ''
    cards = ''.join(f'<div class="card"><small class="note" style="margin:0">{r}</small><h3 style="margin-top:6px">{n}</h3><p class="note">Products supplied, partners and volumes {PH()}.</p></div>' for n, r in MARKETS)
    body = hero_inner(p, [(None, 'Global reach')], 'Made in India. Shipped worldwide.', 'Export markets, logistics and enquiries.', 'port') + f'''
<section class="band world"><div class="wrap split2"><div><p class="kick">Export markets</p><h2 class="split">Six countries, three regions.</h2><p class="lead" style="margin-top:12px">Hover a market to trace the route from Sitarganj.</p><ul class="mkl" id="mkl"></ul></div>{mapsvg()}</div></section>
<section class="band"><div class="wrap"><div class="head"><div><p class="kick">Markets</p><h2 class="split">Where we export.</h2></div></div><div class="grid g3 stg">{cards}</div></div></section>
<section class="band paper"><div class="wrap split2" style="align-items:start"><div><p class="kick">For importers</p><h2 class="split">Working with MFIL.</h2></div><div class="grid g2 stg"><div class="card"><h3>Ports &amp; Incoterms</h3><p class="note">{PH()}</p></div><div class="card"><h3>Minimum order</h3><p class="note">{PH()}</p></div><div class="card"><h3>Private label</h3><p class="note">{PH()}</p></div><div class="card"><h3>Documentation</h3><p class="note">GST-registered exporter. IEC and other details {PH()}.</p></div></div></div></section>''' + bigcta(p, 'Become an MFIL importer or distributor', 'Send your market, products of interest and expected volumes.')
    write('global.html', page('global.html', 'Global reach & exports — Maheshwar Flooring Industries Limited', 'MFIL exports PVC flooring and materials to the UK, UAE, Saudi Arabia, Singapore, Vietnam and China.', body, 'global'))

def sustainability():
    p = ''
    body = hero_inner(p, [(None, 'Sustainability')], 'Responsible manufacturing.', 'Our approach to environment, people and governance.', 'st_aerial_green', 'Illustrative aerial') + f'''
<section class="band"><div class="wrap grid g3 stg">{''.join(f'<div class="card"><p class="kick">{k}</p><h3>{h}</h3><p class="note">{PH()}</p></div>' for k, h in [('Environment', 'Energy, water and waste'), ('Materials', 'Recycling of process scrap'), ('Products', 'Long-life, low-maintenance surfaces'), ('People', 'Health and safety at the plant'), ('Community', 'Local employment in Udham Singh Nagar'), ('Governance', 'Board oversight and policies')])}</div></section>
<section class="band paper"><div class="wrap"><p class="lead">MFIL’s sustainability data and policies will be published here. No claims are made on this page until verified data is available.</p></div></section>''' + bigcta(p)
    write('sustainability.html', page('sustainability.html', 'Sustainability — Maheshwar Flooring Industries Limited', 'Environment, people and governance at Maheshwar Flooring Industries Limited.', body, 'sustainability'))

# ----------------------------------------------------------------------------- OTHER PAGES
def projects():
    p = ''
    body = hero_inner(p, [(None, 'Projects & clients')], 'Where MFIL is installed.', 'Executed projects, customers and distributors.', 'lobby') + f'''
<section class="band"><div class="wrap"><div class="head"><div><p class="kick">Executed projects</p><h2 class="split">Project gallery.</h2></div><p class="lead">Case studies with photographs and quantities {PH()}.</p></div><div class="pill-row" id="artf"><button type="button" aria-pressed="true" data-c="all">All</button>{''.join(f'<button type="button" aria-pressed="false" data-c="{c}">{c}</button>' for c in ['Healthcare', 'Sports & fitness', 'Commercial', 'Residential', 'Hospitality'])}</div><div class="grid g3 stg" id="arts" style="margin-top:24px">{''.join(f'<div class="icard art tilt" data-cat="{s}" style="aspect-ratio:4/3"><img src="{p}img/{im}.jpg" alt="" loading="lazy"><div class="t"><small>{s}</small><h3>Case study</h3><p>Project, location, product, area {PH()}</p></div></div>' for im, s in [('hospital', 'Healthcare'), ('gym', 'Sports & fitness'), ('office', 'Commercial'), ('living_grey', 'Residential'), ('court', 'Sports & fitness'), ('lobby', 'Hospitality')])}</div></div></section>
<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Clients</p><h2 class="split">Who we supply.</h2></div></div><div class="grid g4 stg">{''.join(f'<div class="card" style="text-align:center;min-height:110px;display:grid;place-items:center"><span class="ph">Client logo</span></div>' for _ in range(8))}</div><p class="note">Client names and logos will be shown only with their permission.</p></div></section>''' + bigcta(p)
    write('projects.html', page('projects.html', 'Projects & clients — Maheshwar Flooring Industries Limited', 'Executed projects and clients of MFIL.', body, 'projects'))

STATES = ['Andhra Pradesh', 'Assam', 'Bihar', 'Chandigarh', 'Chhattisgarh', 'Delhi', 'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jammu & Kashmir', 'Jharkhand', 'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Odisha', 'Punjab', 'Rajasthan', 'Tamil Nadu', 'Telangana', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']

def where_to_buy():
    p = ''
    body = hero_inner(p, [(None, 'Where to buy')], 'Find an MFIL dealer.', 'Distributors and dealers across India.', 'warehouse') + f'''
<section class="band"><div class="wrap split2" style="align-items:start"><div><p class="kick">Dealer finder</p><h2 class="split">Choose your state.</h2></div>
<div class="rv"><div class="form"><label class="f">State<select id="st">{''.join(f'<option>{s}</option>' for s in STATES)}</select></label><div class="f"><button class="btn ink" id="stb" type="button">Find dealers</button></div></div><p class="ok" id="sto" style="display:none;margin-top:14px"></p></div></div></section>
<section class="band paper"><div class="wrap split2"><div><p class="kick">Become a dealer</p><h2 class="split">Grow with MFIL.</h2><p class="lead" style="margin-top:12px">We are expanding our distribution network for flooring, mats and coated fabrics.</p></div><div><a class="btn ink" href="{p}contact.html?type=dealer">Apply for dealership {ARR}</a></div></div></section>'''
    write('where-to-buy.html', page('where-to-buy.html', 'Where to buy — Maheshwar Flooring Industries Limited', 'Find MFIL dealers and distributors across India, or apply to become a dealer.', body, 'where-to-buy'))

FAQ = [('What widths does SUNSHINE vinyl flooring come in?', 'SUNSHINE rolls are made in 1.50 m and 2.00 m widths, 35 m long, giving 52.50 m² and 70.00 m² per roll.'),
       ('What is the thickness of SUNSHINE flooring?', '0.50 mm, with a glossy surface texture.'),
       ('Can I get samples?', 'Yes. Add designs to the sample request from any product page or the visualiser, then send the form.'),
       ('Do you export?', 'Yes — MFIL exports to the UK, UAE, Saudi Arabia, Singapore, Vietnam and China. Use the export enquiry form.'),
       ('Where is the factory?', 'A-194(B), SIDCUL Sitarganj Industrial Area, Udham Singh Nagar, Uttarakhand – 262405.'),
       ('How do I clean vinyl flooring?', 'Sweep or vacuum regularly and clean with a damp mop and a mild, neutral cleaner. Avoid harsh solvents.')]

def resources():
    p = ''
    body = hero_inner(p, [(None, 'Resources')], 'Catalogues, guides and answers.', 'Downloads, installation, care and frequently asked questions.', 'minimal') + subnav([('downloads', 'Downloads'), ('install', 'Installation'), ('care', 'Care & maintenance'), ('faq', 'FAQ'), ('glossary', 'Glossary')]) + f'''
<section class="band" id="downloads"><div class="wrap"><div class="head"><div><p class="kick">Downloads</p><h2 class="split">Catalogues &amp; documents.</h2></div></div><div class="grid g2 stg">{''.join(pdoc(t) for t in ['SUNSHINE vinyl flooring catalogue', 'Company profile', 'Product data sheets', 'Coated fabrics shade card', 'ISO 9001:2015 certificate', 'Export price list (on request)'])}</div></div></section>
<section class="band paper" id="install"><div class="wrap split2" style="align-items:start"><div><p class="kick">Installation</p><h2 class="split">Laying vinyl sheet flooring.</h2><p class="lead" style="margin-top:12px">General good practice. Follow the product-specific guide when published.</p></div>
<div class="tl rv"><div><b>Prepare</b><p>Subfloor must be clean, dry, level and free of dust and grease.</p></div><div><b>Acclimatise</b><p>Unroll material in the room and let it relax before cutting.</p></div><div><b>Cut &amp; fit</b><p>Cut oversize, then trim to walls; match the pattern at seams.</p></div><div><b>Fix</b><p>Use the recommended adhesive or tape method for the area. Product-specific method {PH()}.</p></div><div><b>Finish</b><p>Roll out air bubbles and fit skirting or edge trims.</p></div></div></div></section>
<section class="band" id="care"><div class="wrap grid g3 stg"><div class="card"><h3>Daily</h3><p class="note">Sweep or vacuum to remove grit.</p></div><div class="card"><h3>Weekly</h3><p class="note">Damp mop with a mild, neutral cleaner.</p></div><div class="card"><h3>Protect</h3><p class="note">Use entrance mats and furniture pads; avoid dragging heavy items.</p></div></div></section>
<section class="band paper" id="faq"><div class="wrap split2" style="align-items:start"><div><p class="kick">FAQ</p><h2 class="split">Common questions.</h2></div><div class="rv">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}</div></div></section>
<section class="band" id="glossary"><div class="wrap"><div class="head"><div><p class="kick">Glossary</p><h2 class="split">Terms explained.</h2></div></div><dl class="kv rv" style="max-width:860px">{''.join(f'<dt>{a}</dt><dd style="font-weight:400">{b}</dd>' for a, b in [('PVC', 'Polyvinyl chloride, a versatile thermoplastic polymer.'), ('Calendering', 'Forming PVC compound into film or sheet between heated rollers.'), ('Wear layer', 'Transparent top layer that protects the printed design.'), ('Leather cloth', 'Fabric coated with PVC to give a leather-like surface.'), ('Geomembrane', 'Low-permeability sheet used to line or contain water and other materials.'), ('Granules / compound', 'Pre-mixed PVC in pellet form for extrusion or moulding.')])}</dl></div></section>'''
    write('resources.html', page('resources.html', 'Resources — Maheshwar Flooring Industries Limited', 'Catalogues, installation guidance, care, FAQ and glossary for MFIL products.', body, 'resources'))

def news():
    p = ''
    body = hero_inner(p, [(None, 'News & media')], 'News & media.', 'Company announcements, exhibitions and media resources.', 'st_worker_walk', 'Illustrative still') + f'''
<section class="band"><div class="wrap"><div class="grid g3 stg">{''.join(f'<div class="card"><small class="note" style="margin:0">{c}</small><h3 style="margin-top:6px">{PH("Headline to be updated")}</h3><p class="note">{PH()}</p></div>' for c in ['Company news', 'Exhibitions', 'Media coverage'])}</div></div></section>
<section class="band paper"><div class="wrap split2"><div><p class="kick">Media kit</p><h2 class="split">For the press.</h2></div><div class="docs">{''.join(pdoc(t) for t in ['Logo pack', 'Company fact sheet', 'Plant photographs'])}</div></div></section>'''
    write('news.html', page('news.html', 'News & media — Maheshwar Flooring Industries Limited', 'News, exhibitions and media resources from MFIL.', body, 'news'))

def careers():
    p = ''
    body = hero_inner(p, [(None, 'Careers')], 'Build what India stands on.', 'Careers in manufacturing, quality, sales and exports.', 'st_worker_machine', 'Illustrative still') + f'''
<section class="band"><div class="wrap grid g4 stg">{''.join(f'<div class="card"><h3>{t}</h3><p class="note">{d}</p></div>' for t, d in [('Production', 'Operators and supervisors at Sitarganj.'), ('Quality', 'Lab and inspection roles.'), ('Sales', 'Domestic sales and dealer development.'), ('Exports', 'International business and documentation.')])}</div></section>
<section class="band world"><div class="wrap"><div class="head"><div><p class="kick">Life at MFIL</p><h2 class="split">Why work with us.</h2></div></div><div class="grid g3 stg"><div class="card lift"><h3>Learn on the line</h3><p class="note">Hands-on exposure to PVC processing — calendering, coating, printing and lamination.</p></div><div class="card lift"><h3>Grow with a growing company</h3><p class="note">Be part of the journey as MFIL prepares to become a listed company.</p></div><div class="card lift"><h3>Safety first</h3><p class="note">Workplace safety and benefits {PH()}.</p></div></div></div></section>
<section class="band tight"><div class="wrap"><div class="alert rv"><b>Recruitment fraud alert</b><span>MFIL never asks candidates for money at any stage of hiring. Report suspicious offers to {EMAIL}.</span></div></div></section>
<section class="band paper"><div class="wrap split2" style="align-items:start"><div><p class="kick">Openings</p><h2 class="split">Current vacancies.</h2><p class="lead" style="margin-top:12px">{PH()}</p></div>
<form class="form rv"><label>Name<input name="name" autocomplete="name"></label><label>Email<input name="email" type="email" autocomplete="email"></label><label class="f">Area of interest<select name="type"><option>Production</option><option>Quality</option><option>Sales</option><option>Exports</option><option>Other</option></select></label><label class="f">Message<textarea name="msg"></textarea></label><label class="f">Resume (PDF)<input name="cv" type="file" accept=".pdf,.doc,.docx"></label><div class="f"><button class="btn ink" type="submit">Send application</button></div><p class="ok f" style="display:none"></p></form></div></section>'''
    write('careers.html', page('careers.html', 'Careers — Maheshwar Flooring Industries Limited', 'Careers at MFIL in production, quality, sales and exports.', body, 'careers'))

def contact():
    p = ''
    body = hero_inner(p, [(None, 'Contact')], 'Let’s talk.', 'Sales, samples, dealership, export and investor enquiries.', 'st_aerial_top', 'Illustrative aerial') + f'''
<section class="band"><div class="wrap split2" style="align-items:start"><div>
<div class="card"><p class="kick">Manufacturing unit</p><h3>A-194(B), SIDCUL Sitarganj Industrial Area</h3><p class="note">District Udham Singh Nagar, Uttarakhand – 262405, India</p></div>
<div class="card" style="margin-top:14px"><p class="kick">Registered office</p><h3>10703/25, Ground Floor, Jhandewalan Road</h3><p class="note">Nabi Karim, Paharganj, New Delhi – 110055 <span class="ph">To confirm</span></p></div>
<div class="card" style="margin-top:14px"><p class="kick">Email</p><h3 style="word-break:break-all"><a href="mailto:{EMAIL}">{EMAIL}</a></h3><p class="note">Phone {PH()}</p></div>
<div class="mask" style="margin-top:14px;border-radius:20px;overflow:hidden"><iframe title="Map of SIDCUL Sitarganj Industrial Area" src="https://www.openstreetmap.org/export/embed.html?bbox=79.62%2C28.88%2C79.74%2C28.96&amp;layer=mapnik" style="width:100%;height:300px;border:0" loading="lazy"></iframe></div></div>
<form class="form rv"><label>Name<input name="name" autocomplete="name" required></label><label>Company<input name="company" autocomplete="organization"></label><label>Email<input name="email" type="email" autocomplete="email" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
<label class="f">Enquiry type<select name="type"><option>Product enquiry</option><option>Sample request</option><option>Quote</option><option>Dealer / distributor</option><option>Export enquiry</option><option>Investor relations</option><option>Other</option></select></label><label class="f">Country<input name="country" value="India"></label><label class="f">Message<textarea name="msg"></textarea></label>
<div class="f"><button class="btn ink" type="submit">Send enquiry {ARR}</button></div><p class="ok f" style="display:none"></p></form></div></section>'''
    write('contact.html', page('contact.html', 'Contact — Maheshwar Flooring Industries Limited', 'Contact MFIL for products, samples, dealership, exports and investor relations.', body, 'contact'))

def legal():
    p = ''
    for slug, t, txt in [('privacy', 'Privacy policy', 'This website does not currently store personal data on a server. Your sample shortlist is kept only in your own browser. Enquiry form handling, cookies and analytics will be described here when connected. Full policy text to be finalised by the company.'),
                         ('disclaimer', 'Disclaimer', 'Information on this website is for general information. Product images and footage are illustrative and may differ from actual products and the company’s plant. Specifications are subject to change. Nothing on this website constitutes an offer or invitation to subscribe to securities. Full disclaimer to be finalised by the company.')]:
        body = hero_inner(p, [(None, t)], t, '', 'minimal') + f'<section class="band"><div class="wrap"><p class="lead">{txt}</p></div></section>'
        write(f'{slug}.html', page(f'{slug}.html', f'{t} — Maheshwar Flooring Industries Limited', t, body))

def notfound():
    body = f'<section class="band world" style="min-height:100svh;display:grid;place-items:center;text-align:center"><div class="wrap"><div class="big404">404</div><h2>This page has wandered off the factory floor.</h2><div class="cta" style="justify-content:center;margin-top:24px"><a class="btn pri" href="{SITE}">Back to home</a><a class="btn gh" href="{SITE}products.html">Products</a></div></div></section>'
    write('404.html', page('404.html', 'Page not found — Maheshwar Flooring Industries Limited', 'Page not found', body, p=SITE, solid=True))

def seo():
    pages = ['', 'about.html', 'products.html', 'applications.html', 'visualiser.html', 'manufacturing.html', 'global.html', 'sustainability.html', 'investors.html', 'projects.html', 'where-to-buy.html', 'resources.html', 'news.html', 'careers.html', 'contact.html', 'privacy.html', 'disclaimer.html', 'terms.html', 'sitemap.html', 'leadership.html', 'csr.html', 'suppliers.html', 'gallery.html', 'ipo.html', 'regulation-46.html', 'quality.html', 'support.html', 'compare.html', 'insights.html'] + [f'insights/{a[0]}.html' for a in __import__('pages3').ARTICLES] + [f'products/{s[0]}.html' for s in P]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in pages) + '</urlset>')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
