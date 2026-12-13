"""Insights hub + articles, Quality & R&D, Client support, Compare tool. Globals injected by build.py."""

ARTICLES = [
    ('choosing-vinyl-flooring', 'Guide', 'How to choose vinyl flooring for your space', 'living_light',
     'Footfall, moisture, comfort and maintenance decide which vinyl floor will perform best in a room.',
     [('Start with footfall', 'A bedroom and a hospital corridor ask very different things of a floor. Heavier traffic calls for a thicker product with a more robust wear layer, while low-traffic rooms can use lighter, more economical sheet flooring.'),
      ('Check exposure to water', 'Kitchens, bathrooms and utility areas benefit from sheet flooring laid with few seams, because fewer joints mean fewer places for water and dirt to collect.'),
      ('Think about comfort and sound', 'Cushioned and foam-backed vinyl feels softer underfoot and can reduce impact noise — useful in homes, schools and clinics.'),
      ('Match the design to the room', 'Wood looks add warmth to living spaces, stone and concrete looks suit modern interiors, and plain colours work well in institutional settings. Use the floor visualiser to compare designs in a real room.'),
      ('Plan for maintenance', 'Vinyl is generally cleaned with a damp mop and a mild, neutral cleaner. Entrance mats and furniture pads keep the surface looking new for longer.')]),
    ('sheet-vs-tiles-vs-lvt', 'Explainer', 'Vinyl sheet, vinyl tiles and LVT — what is the difference?', 'floor_close',
     'Three common formats of vinyl flooring, and where each one makes sense.',
     [('Sheet vinyl', 'Supplied in wide rolls and laid in large pieces with few seams. It installs quickly over big areas and resists water well, which is why it is popular in homes, hospitals and commercial spaces.'),
      ('Vinyl tiles', 'Smaller square pieces that are easy to handle and replace individually. They suit areas where sections may need replacing or where patterns are created by combining colours.'),
      ('Luxury vinyl tiles and planks (LVT)', 'Thicker, rigid or semi-rigid planks and tiles with realistic wood and stone visuals. They are usually more premium and are often installed with click or glue-down systems.'),
      ('Which to choose?', 'For large areas on a budget with minimal seams, sheet vinyl is usually the practical choice. Where premium looks or plank formats matter, LVT is often preferred. MFIL’s range focuses on PVC sheet flooring in rolls.')]),
    ('caring-for-pvc-flooring', 'Care', 'Caring for PVC flooring: a simple routine', 'minimal',
     'A few habits keep vinyl floors looking new for years.',
     [('Daily', 'Sweep or vacuum to remove grit. Fine sand acts like sandpaper on any floor surface.'),
      ('Weekly', 'Damp mop with a mild, pH-neutral cleaner. Avoid soaking the floor and avoid harsh solvents, which can damage the surface.'),
      ('Protect', 'Place entrance mats at doors, use felt pads under furniture legs, and lift heavy items rather than dragging them.'),
      ('Spills and stains', 'Wipe spills promptly. For stubborn marks, use a soft cloth and a cleaner recommended for vinyl floors, and test on a small hidden area first.')]),
    ('what-is-pvc-coated-fabric', 'Explainer', 'What is PVC coated fabric (leather cloth)?', 'sofa',
     'How artificial leather is made and where it is used.',
     [('The basic idea', 'PVC coated fabric — often called leather cloth or artificial leather — is a textile base coated with layers of PVC compound to create a durable, leather-like surface.'),
      ('Foamed grades', 'Foamed leather cloth includes an expanded layer that gives a softer, fuller feel, which is useful for seating in vehicles and furniture.'),
      ('Base fabrics', 'Knitted fabrics and non-woven materials are commonly used as backings, depending on the stretch, strength and feel required.'),
      ('Where it is used', 'Upholstery, automotive seating and trims, bags, footwear and accessories — wherever a durable, easy-to-clean, leather-look material is needed.')]),
    ('geomembranes-explained', 'Explainer', 'Geomembranes explained', 'st_aerial_green',
     'Low-permeability sheets that line and protect water bodies and civil works.',
     [('What they do', 'A geomembrane is a sheet with very low permeability, used to contain liquids or stop seepage. It acts as a barrier between the water or material it holds and the ground beneath.'),
      ('Common uses', 'Lining farm ponds, canals, reservoirs and tanks; waterproofing layers in construction; and containment in industrial and environmental projects.'),
      ('Installation basics', 'The ground is prepared and cleared of sharp objects, the sheet is laid and joined, and edges are anchored — often in a trench at the top of the slope.')]),
    ('ipo-process-india', 'Investors', 'How an IPO works in India: the key stages', 'st_aerial_estate',
     'From board approval to listing — the main steps a company goes through.',
     [('Preparation', 'The company obtains board and shareholder approvals, appoints intermediaries such as book running lead managers, a registrar and legal counsel, and prepares restated financial statements.'),
      ('Draft offer document', 'A Draft Red Herring Prospectus (DRHP) is filed with SEBI and the stock exchange(s) and made public for comments. SME issues are filed with the SME platform of the exchange.'),
      ('Red Herring Prospectus', 'After observations are addressed, the RHP is filed with the Registrar of Companies. The price band is announced before the issue opens.'),
      ('Bidding and allotment', 'Investors apply through ASBA or UPI during the bid period. After closing, the basis of allotment is finalised, shares are credited to demat accounts and trading begins.'),
      ('After listing', 'The company follows the SEBI (LODR) Regulations, including periodic results, shareholding disclosures and the website disclosures under Regulation 46.')])]

QUALITY = [('Raw material inspection', 'Incoming resin, plasticisers, additives and fabrics checked against specifications.'),
           ('In-process control', 'Thickness, weight, finish and print registration monitored on the line.'),
           ('Laboratory testing', 'Physical tests on finished material as per product specifications.'),
           ('Calibration', 'Measuring instruments calibrated at defined intervals.'),
           ('Final inspection & packing', 'Rolls inspected, labelled and packed for dispatch.'),
           ('Customer feedback loop', 'Complaints and feedback reviewed for corrective action under ISO 9001:2015.')]


def build_extra():
    insights(); quality(); support(); compare()


def insights():
    p = ''
    cards = ''.join(f'<a class="icard tilt art" href="insights/{s}.html" data-cat="{c}" data-cursor="Read" style="aspect-ratio:4/3"><img src="img/{img}.jpg" alt="" loading="lazy"><div class="t"><small>{c}</small><h3>{E(t)}</h3><p>{E(d)}</p></div></a>' for s, c, t, img, d, _ in ARTICLES)
    cats = sorted({a[1] for a in ARTICLES})
    tabs = '<div class="pill-row" id="artf"><button type="button" aria-pressed="true" data-c="all">All</button>' + ''.join(f'<button type="button" aria-pressed="false" data-c="{c}">{c}</button>' for c in cats) + '</div>'
    body = hero_inner(p, [(None, 'Insights')], 'Insights & knowledge.', 'Guides on flooring, coated fabrics, geomembranes and the IPO process.', 'living_grey') + f'''
<section class="band"><div class="wrap">{tabs}<div class="grid g3 stg" id="arts" style="margin-top:26px">{cards}</div></div></section>''' + bigcta(p, 'Have a question we haven’t covered?', 'Our team can help with product selection, quantities and installation.')
    write('insights.html', page('insights.html', 'Insights — Maheshwar Flooring Industries Limited', 'Guides on choosing vinyl flooring, care, PVC coated fabrics, geomembranes and the IPO process in India.', body, 'insights'))
    for i, (s, c, t, img, d, secs) in enumerate(ARTICLES):
        p = '../'
        nxt = ARTICLES[(i + 1) % len(ARTICLES)]
        toc = ''.join(f'<a href="#s{k}">{h}</a>' for k, (h, _) in enumerate(secs))
        content = ''.join(f'<h2 id="s{k}" class="rv">{h}</h2><p class="rv">{b}</p>' for k, (h, b) in enumerate(secs))
        mins = max(2, round(sum(len(b.split()) for _, b in secs) / 200))
        body = hero_inner(p, [('insights.html', 'Insights'), (None, E(c))], E(t), E(d), img) + f'''
<section class="band"><div class="wrap side"><nav aria-label="In this article"><small class="note" style="margin:0 0 6px 14px">{c} · {mins} min read</small>{toc}<button class="btn ln" type="button" data-share style="margin-top:14px">Share</button></nav>
<article class="prose">{content}<p class="note" style="margin-top:30px">General information for guidance only. Follow product-specific instructions and professional advice for your project.</p>
<a class="qk" href="{nxt[0]}.html" style="margin-top:30px"><small>Next article</small><b>{E(nxt[2])}</b><span class="arrow">Read</span></a></article></div></section>'''
        write(f'insights/{s}.html', page(f'insights/{s}.html', f'{t} — MFIL Insights', d, body, 'insights', p))


def quality():
    p = ''
    steps = ''.join(f'<div class="card lift"><span class="num">0{k+1}</span><h3>{n}</h3><p class="note">{d}</p></div>' for k, (n, d) in enumerate(QUALITY))
    body = hero_inner(p, [('about.html', 'Company'), (None, 'Quality & R&D')], 'Quality built into every roll.', 'Quality assurance, testing, calibration and product development.', 'st_worker_line', 'Illustrative still') + subnav([('qa', 'Quality assurance'), ('lab', 'Laboratory'), ('rd', 'R&D'), ('certs', 'Certificates')]) + f'''
<section class="band" id="qa"><div class="wrap"><div class="head"><div><p class="kick">Quality assurance</p><h2 class="split">From raw material to dispatch.</h2></div><p class="lead">Operated under an ISO 9001:2015 certified quality management system.</p></div><div class="grid g3 stg">{steps}</div></div></section>
<section class="band world" id="lab"><div class="wrap split2" style="align-items:start"><div><p class="kick">Laboratory</p><h2 class="split">Testing capability.</h2><p class="lead" style="margin-top:12px">Test parameters and equipment {PH()}.</p></div>
<div class="scroll rv"><table class="tb"><thead><tr><th>Test</th><th>Standard / method</th><th>Applies to</th></tr></thead><tbody>{''.join(f'<tr><td>{t}</td><td>{PH()}</td><td>{a}</td></tr>' for t, a in [('Thickness', 'All sheet products'), ('Weight (GSM)', 'Flooring, leather cloth, sheeting'), ('Tensile strength', 'Coated fabrics, geomembrane'), ('Tear strength', 'Coated fabrics'), ('Abrasion resistance', 'Flooring, leather cloth'), ('Colour fastness', 'Printed products')])}</tbody></table></div></div></section>
<section class="band" id="rd"><div class="wrap split2"><div><p class="kick">Research & development</p><h2 class="split">New designs and better formulations.</h2></div><div class="grid g2 stg"><div class="card lift"><h3>Design development</h3><p class="note">{PH()}</p></div><div class="card lift"><h3>Formulation</h3><p class="note">{PH()}</p></div><div class="card lift"><h3>Customisation</h3><p class="note">{PH()}</p></div><div class="card lift"><h3>Prototyping</h3><p class="note">{PH()}</p></div></div></div></section>
<section class="band paper" id="certs"><div class="wrap"><div class="head"><div><p class="kick">Certificates</p><h2 class="split">Certificates & test reports.</h2></div></div><div class="docs two">{pdoc("ISO 9001:2015 certificate")}{pdoc("Product test reports")}{pdoc("Quality policy")}{pdoc("Other certifications")}</div></div></section>''' + bigcta(p)
    write('quality.html', page('quality.html', 'Quality & R&D — Maheshwar Flooring Industries Limited', 'Quality assurance, laboratory testing, calibration and R&D at MFIL under an ISO 9001:2015 quality management system.', body, 'about'))


def support():
    p = ''
    body = hero_inner(p, [(None, 'Client support')], 'We’re here after the sale too.', 'Order support, product queries, installation help and complaint registration.', 'st_worker_walk', 'Illustrative still') + f'''
<section class="band"><div class="wrap grid g4 stg">
<a class="qk" href="#complaint"><small>01</small><b>Register a complaint</b><span class="arrow">Form</span></a>
<a class="qk" href="resources.html#install"><small>02</small><b>Installation guidance</b><span class="arrow">Open</span></a>
<a class="qk" href="resources.html#care"><small>03</small><b>Care & maintenance</b><span class="arrow">Open</span></a>
<a class="qk" href="resources.html#faq"><small>04</small><b>FAQ</b><span class="arrow">Open</span></a></div></section>
<section class="band paper" id="complaint"><div class="wrap split2" style="align-items:start"><div><p class="kick">Complaint registration</p><h2 class="split">Tell us what went wrong.</h2><p class="lead" style="margin-top:12px">Share your invoice details and photographs. Our quality team reviews every complaint.</p>
<div class="tl" style="margin-top:24px"><div><b>Submit</b><p>Fill the form with invoice and batch details.</p></div><div><b>Review</b><p>Quality team examines the details and photographs.</p></div><div><b>Resolve</b><p>We respond with the resolution. Timelines {PH()}.</p></div></div></div>
<form class="form rv"><label>Name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label><label>Invoice no.<input name="inv"></label><label>Product<select name="type">{''.join(f'<option>{E(n)}</option>' for _, n, *_ in P)}</select></label><label>Batch / roll no.<input name="batch"></label>
<label class="f">Describe the issue<textarea name="msg"></textarea></label><label class="f">Photographs<input name="files" type="file" accept="image/*" multiple></label><div class="f"><button class="btn ink" type="submit">Submit complaint {ARR}</button></div><p class="ok f" style="display:none"></p></form></div></section>'''
    write('support.html', page('support.html', 'Client support — Maheshwar Flooring Industries Limited', 'Complaint registration, installation help and product support from MFIL.', body, 'support'))


def compare():
    p = ''
    opts = ''.join(f'<option value="{s}">{E(n)}</option>' for s, n, *_ in P)
    data = {s: {'n': n, 'v': VN[v], 'img': img, 'apps': [APPS[a] for a in ap], 's': summ} for s, n, v, img, ap, summ, _ in P}
    body = hero_inner(p, [('products.html', 'Products'), (None, 'Compare')], 'Compare products side by side.', 'Pick up to three products to compare vertical, uses and specifications.', 'st_white_sheet', 'Illustrative still') + f'''
<section class="band"><div class="wrap"><div class="cmpsel">{''.join(f'<label>Product {k+1}<select data-slot="{k}"><option value="">— Choose —</option>{opts}</select></label>' for k in range(3))}</div>
<div class="cmp" id="cmp"></div><p class="note">Specifications not yet published are shown as “To be updated”.</p></div></section>
<script>window.MFIL_PRODUCTS={__import__('json').dumps(data)};window.MFIL_SUN={__import__('json').dumps(dict(SUN_SPEC))};</script>'''
    write('compare.html', page('compare.html', 'Compare products — Maheshwar Flooring Industries Limited', 'Compare MFIL products side by side.', body, 'products'))
