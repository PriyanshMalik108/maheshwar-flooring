"""Design Studio, design catalogue / sample store, document library, architects zone (spec builder), project estimator.
Globals are injected by build.py."""
import json
from designs import DESIGNS, WALLS

ROOMS = json.load(open('img/studio/rooms.json'))


def studio_markup(p):
    data = (f'<script>window.MFIL_DESIGNS={json.dumps(DESIGNS)};window.MFIL_WALLS={json.dumps(WALLS)};'
            f'window.MFIL_ROOMS={json.dumps(ROOMS)};</script>')
    rng = lambda k, lo, hi, st, lab: f'<label class="st-rng"><span>{lab}<output></output></span><input type="range" min="{lo}" max="{hi}" step="{st}" data-s="{k}"></label>'
    return data + f'''<div class="studio" id="studio" data-base="{p}img/">
<div class="st-top"><div class="st-rooms" role="group" aria-label="Choose a room"></div>
<div class="st-acts"><button type="button" class="st-ab st-cmp" aria-pressed="false" title="Before / after"><svg viewBox="0 0 24 24"><path d="M12 3v18M5 7l-3 5 3 5M19 7l3 5-3 5"/></svg><span>Compare</span></button>
<button type="button" class="st-ab st-rand" title="Surprise me"><svg viewBox="0 0 24 24"><path d="M4 4h16v16H4zM8 8h.01M16 16h.01M12 12h.01"/></svg><span>Surprise</span></button>
<button type="button" class="st-ab st-save" title="Save look"><svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z"/></svg><span>Save</span></button>
<button type="button" class="st-ab st-share" title="Share link"><svg viewBox="0 0 24 24"><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/></svg><span>Share</span></button>
<button type="button" class="st-ab st-dl" title="Download image"><svg viewBox="0 0 24 24"><path d="M12 3v12M7 10l5 5 5-5M4 20h16"/></svg><span>Download</span></button>
<button type="button" class="st-ab st-fs" title="Full screen"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg><span>Full screen</span></button></div></div>
<div class="st-main">
<div class="st-stage"><canvas id="stc" aria-label="Room preview with the selected floor design"></canvas>
<div class="st-split" hidden><b>Before</b><b>After</b></div>
<div class="st-quad" hidden><i></i><i></i><i></i><i></i></div>
<div class="st-busy"><span></span></div>
<div class="st-nogl" hidden><p>Your browser does not support WebGL 2. Please open the studio in a recent version of Chrome, Edge, Safari or Firefox.</p></div>
<div class="st-label"><small class="st-cat"></small><b class="st-name"></b></div></div>
<aside class="st-panel">
<div class="st-tabs" role="tablist"><button type="button" role="tab" aria-selected="true">Floors</button><button type="button" role="tab" aria-selected="false">Walls</button><button type="button" role="tab" aria-selected="false">Light</button><button type="button" role="tab" aria-selected="false">Layout</button><button type="button" role="tab" aria-selected="false">Saved</button></div>
<div class="st-pane"><input class="st-search" type="search" placeholder="Search designs — oak, marble, herringbone…" aria-label="Search designs"><div class="st-cats"></div><small class="st-count note"></small><div class="st-grid"></div></div>
<div class="st-pane" hidden><p class="note st-wallnote" hidden>Wall colour is available in the Living room. Choose it from the room bar.</p><div class="st-walls"></div>
<label class="st-pick">Custom wall colour <input type="color" class="st-wallpick" value="#a5b497"></label></div>
<div class="st-pane" hidden><div class="st-presets"><button type="button" data-light="1,0">Daylight</button><button type="button" data-light="1.08,0.6">Warm evening</button><button type="button" data-light="0.85,-0.4">Cool overcast</button><button type="button" data-light="1.2,0.2">Bright</button></div>
{rng('expo', .5, 1.6, .01, 'Exposure')}{rng('warm', -1, 1, .01, 'Warmth')}{rng('fb', .5, 1.6, .01, 'Floor brightness')}{rng('fs', 0, 1.8, .01, 'Floor saturation')}
<label class="st-pick">Recolour floor <input type="color" class="st-tint" value="#8fb3c9"><button type="button" class="st-tintx tool">Original colour</button></label></div>
<div class="st-pane" hidden>{rng('scale', .4, 2.5, .01, 'Pattern scale')}{rng('rot', 0, 180, 1, 'Direction')}
<div class="st-presets"><button type="button" data-rot="0">Lengthwise</button><button type="button" data-rot="90">Crosswise</button><button type="button" data-rot="45">Diagonal</button></div>
<p class="note">Tip: use ← → keys to flip through designs. Upload a photo of your own room with “Your room”.</p><button type="button" class="tool st-reset">Reset all adjustments</button></div>
<div class="st-pane" hidden><div class="st-saved"></div></div>
</aside></div>
<div class="st-bar"><p class="note">Visualisations are illustrative renderings. Actual MFIL designs, colours and finishes may differ — request a physical sample before ordering.</p><div class="cta"><button type="button" class="btn ink st-sample">Add this design to samples</button><a class="btn ln" href="{p}catalogue.html">Browse catalogue</a></div></div>
</div>'''


def build_studio():
    p = ''
    body = hero_inner(p, [(None, 'Design Studio')], 'Design your floor. Live.', f'{len(DESIGNS)} floor designs, {len(WALLS) - 1} wall colours, lighting, pattern and layout controls — in real rooms or a photo of your own.', 'studio_hero') + f'''
<section class="band tight"><div class="wrap">{studio_markup(p)}</div></section>
<section class="band paper"><div class="wrap grid g4 stg">
<div class="card lift"><span class="num">01</span><h3>Pick a room</h3><p class="note">Living room, commercial atrium or sports hall — or upload a photo of your own space and mark the floor corners.</p></div>
<div class="card lift"><span class="num">02</span><h3>Try designs</h3><p class="note">Woods, herringbone, chevron, marble, terrazzo, tiles, commercial and sports looks — rendered with the room’s real light.</p></div>
<div class="card lift"><span class="num">03</span><h3>Make it yours</h3><p class="note">Change wall colour, lighting, plank direction, pattern scale, or recolour the floor to any shade.</p></div>
<div class="card lift"><span class="num">04</span><h3>Save & share</h3><p class="note">Save looks, compare before/after, download an image or share a link — then request samples.</p></div></div></section>'''
    extra = f'<script src="{p}assets/js/studio.js" defer></script><script src="{p}assets/js/studio-ui.js" defer></script>'
    write('visualiser.html', page('visualiser.html', 'Design Studio — floor visualiser — Maheshwar Flooring Industries Limited', f'Try {len(DESIGNS)} floor designs in real rooms or your own photo: change wall colours, lighting, pattern direction and scale, compare before/after, save and share.', body, 'visualiser', extra_js=extra))


def build_catalogue():
    p = ''
    cats = sorted({d['c'] for d in DESIGNS}, key=lambda c: [x['c'] for x in DESIGNS].index(c))
    pills = '<div class="pill-row" id="catf"><button type="button" aria-pressed="true" data-c="all">All</button>' + ''.join(f'<button type="button" aria-pressed="false" data-c="{c}">{c}</button>' for c in cats) + '</div>'
    pat = {'plank': 'Plank', 'tile': 'Tile', 'herring': 'Herringbone', 'chevron': 'Chevron', 'basket': 'Basket weave', 'hex': 'Hexagon', 'checker': 'Checkerboard', 'sheet': 'Seamless sheet'}
    cards = ''.join(f'''<div class="dc" data-c="{d["c"]}" data-d="{d["id"]}"><div class="dci"><canvas width="320" height="320" aria-hidden="true"></canvas><span class="dcb">{pat[d["p"]]}</span></div>
<div class="dct"><small>{d["c"]}</small><h3>{d["n"]}</h3><div class="dca"><a class="tool" href="visualiser.html#d={d["id"]}">Try in room</a><button type="button" class="tool" data-sample="Floor design: {d["n"]}">+ Sample</button></div></div></div>''' for d in DESIGNS)
    body = hero_inner(p, [('products.html', 'Products'), (None, 'Design catalogue')], 'The design catalogue.', f'{len(DESIGNS)} floor looks to explore, try in a room and order as free samples.', 'catalogue_hero') + f'''
<section class="band"><div class="wrap"><div class="head"><div>{pills}</div><input class="srchin" type="search" id="catq" placeholder="Search designs" aria-label="Search designs"></div>
<div class="dgrid" id="dgrid" style="margin-top:22px">{cards}</div>
<p class="note" style="margin-top:20px">Designs are illustrative visualisations to help you explore looks. The final MFIL design range and availability will be confirmed by our sales team.</p></div></section>
<section class="band paper"><div class="wrap split2"><div><p class="kick">Sample box</p><h2 class="split">Order up to six samples.</h2><p class="lead" style="margin-top:12px">Add designs with “+ Sample”, then open the sample box at the bottom right to send your request.</p></div><div class="cta"><a class="btn ink" href="visualiser.html">Open Design Studio {ARR}</a><a class="btn ln" href="compare.html">Compare products</a></div></div></section>'''
    data = f'<script>window.MFIL_DESIGNS={json.dumps(DESIGNS)};</script>'
    extra = f'{data}<script src="{p}assets/js/studio.js" defer></script><script src="{p}assets/js/catalogue.js" defer></script>'
    write('catalogue.html', page('catalogue.html', 'Design catalogue — Maheshwar Flooring Industries Limited', f'Browse {len(DESIGNS)} floor designs — woods, herringbone, marble, terrazzo, tiles, commercial and sports looks — and order samples.', body, 'products', extra_js=extra))


DOCS = [('Catalogue', 'SUNSHINE vinyl flooring catalogue', 'Floor coverings'), ('Catalogue', 'Company profile', 'Corporate'), ('Catalogue', 'Coated fabrics shade card', 'Coated fabrics'),
        ('Data sheet', 'PVC Flooring — technical data sheet', 'Floor coverings'), ('Data sheet', 'PVC Gym Flooring — technical data sheet', 'Floor coverings'), ('Data sheet', 'PVC Insulating Mats — technical data sheet', 'Floor coverings'),
        ('Data sheet', 'PVC Leather Cloth — technical data sheet', 'Coated fabrics'), ('Data sheet', 'PVC Sheeting — technical data sheet', 'Films & sheeting'), ('Data sheet', 'Geo Membrane — technical data sheet', 'Compounds & infrastructure'),
        ('Installation', 'Vinyl sheet flooring — installation guide', 'Floor coverings'), ('Installation', 'Geomembrane — installation guide', 'Compounds & infrastructure'), ('Maintenance', 'Floor care & maintenance guide', 'Floor coverings'),
        ('Certificate', 'ISO 9001:2015 certificate', 'Corporate'), ('Certificate', 'Product test reports', 'Corporate'), ('Sustainability', 'Environmental product declaration (EPD)', 'Corporate'),
        ('Sustainability', 'Safety data sheet (SDS)', 'Corporate'), ('BIM / CAD', 'BIM objects (Revit / IFC)', 'Floor coverings'), ('BIM / CAD', 'CAD hatch patterns (DWG)', 'Floor coverings'),
        ('Specification', 'Specification clauses (Word)', 'Floor coverings'), ('Warranty', 'Product warranty terms', 'Corporate')]


def build_documents():
    p = ''
    types = sorted({t for t, *_ in DOCS}, key=lambda x: [d[0] for d in DOCS].index(x))
    rows = ''.join(f'<div class="dl-row" data-t="{t}" data-v="{v}"><span class="dl-ic">{DOC}</span><div><b>{n}</b><small>{t} · {v}</small></div><span class="ph">To be uploaded</span><button type="button" class="tool" disabled>PDF</button></div>' for t, n, v in DOCS)
    body = hero_inner(p, [('resources.html', 'Resources'), (None, 'Document library')], 'Document library.', 'Catalogues, data sheets, installation guides, certificates, BIM/CAD files and specifications in one place.', 'documents_hero') + f'''
<section class="band"><div class="wrap"><div class="libbar"><input class="srchin" id="dlq" type="search" placeholder="Search documents" aria-label="Search documents"><select id="dlt" aria-label="Document type"><option value="">All types</option>{''.join(f'<option>{t}</option>' for t in types)}</select><select id="dlv" aria-label="Product vertical"><option value="">All verticals</option>{''.join(f'<option>{v}</option>' for v in ['Floor coverings', 'Coated fabrics', 'Films & sheeting', 'Compounds & infrastructure', 'Corporate'])}</select><span class="note" id="dln"></span></div>
<div class="dl-list" id="dll">{rows}</div></div></section>''' + bigcta(p, 'Need a document that isn’t here?', 'Our team can share technical data, test reports and drawings on request.')
    write('documents.html', page('documents.html', 'Document library — Maheshwar Flooring Industries Limited', 'Catalogues, technical data sheets, installation guides, certificates, BIM/CAD files and specification clauses.', body, 'resources'))


def build_architects():
    p = ''
    prod = ''.join(f'<option value="{s}">{E(n)}</option>' for s, n, *_ in P)
    des = ''.join(f'<option>{d["n"]}</option>' for d in DESIGNS)
    body = hero_inner(p, [(None, 'Architects & specifiers')], 'For architects & specifiers.', 'Specification builder, BIM/CAD, technical documents, samples and project support.', 'architects_hero') + subnav([('spec', 'Specification builder'), ('bim', 'BIM & CAD'), ('support', 'Project support'), ('cpd', 'Knowledge sessions')]) + f'''
<section class="band" id="spec"><div class="wrap split2" style="align-items:start"><div><p class="kick">Specification builder</p><h2 class="split">Write a specification clause in seconds.</h2><p class="lead" style="margin-top:12px">Choose the product, design and project details — copy the clause into your specification. Fields without published data show as “to be confirmed”.</p>
<div class="form" style="margin-top:20px"><label>Product<select id="sp_p">{prod}</select></label><label>Design / colour<select id="sp_d">{des}</select></label><label>Project<input id="sp_j" placeholder="Project name"></label><label>Area / location<input id="sp_a" placeholder="e.g. Ground floor lobby"></label>
<label>Installation<select id="sp_i"><option>Fully adhered with manufacturer-recommended adhesive</option><option>Loose-laid with double-sided tape at perimeter</option><option>As per manufacturer’s installation guide</option></select></label><label>Seams<select id="sp_s"><option>Butt joints</option><option>Heat-welded seams</option><option>As recommended by manufacturer</option></select></label></div></div>
<div><div class="specout"><pre id="spec_out"></pre><div class="cta"><button type="button" class="btn ink" id="sp_copy">Copy clause</button><button type="button" class="btn ln" id="sp_dl">Download .txt</button></div></div></div></div></section>
<section class="band world" id="bim"><div class="wrap"><div class="head"><div><p class="kick">BIM & CAD</p><h2 class="split">Design-ready files.</h2></div><a class="btn pri" href="documents.html">Document library {ARR}</a></div><div class="grid g4 stg">{''.join(f'<div class="card lift"><h3>{t}</h3><p class="note">{d}</p><span class="ph">To be uploaded</span></div>' for t, d in [('Revit families', 'Floor finish types with material parameters.'), ('IFC objects', 'Open BIM format for any platform.'), ('CAD hatches', 'DWG hatch patterns for drawings.'), ('Texture maps', 'Seamless textures for rendering.')])}</div></div></section>
<section class="band" id="support"><div class="wrap grid g3 stg"><a class="qk" href="catalogue.html"><small>Samples</small><b>Order design samples</b><span class="arrow">Catalogue</span></a><a class="qk" href="estimator.html"><small>Quantities</small><b>Project estimator</b><span class="arrow">Open</span></a><a class="qk" href="contact.html?type=quote"><small>Projects</small><b>Request project pricing</b><span class="arrow">Contact</span></a></div></section>
<section class="band paper" id="cpd"><div class="wrap split2"><div><p class="kick">Knowledge sessions</p><h2 class="split">Learn with our team.</h2><p class="lead" style="margin-top:12px">Technical sessions on resilient flooring selection, installation and maintenance for architects and contractors. Schedule {PH()}.</p></div><form class="form rv"><label>Name<input name="name" autocomplete="name"></label><label>Firm<input name="company"></label><label>Email<input name="email" type="email" autocomplete="email"></label><label>City<input name="city"></label><div class="f"><button class="btn ink" type="submit">Request a session</button></div><p class="ok f" style="display:none"></p></form></div></section>'''
    sun = json.dumps(dict(SUN_SPEC))
    js = f'''<script>document.addEventListener('DOMContentLoaded',()=>{{const $=s=>document.querySelector(s),SUN={sun};const out=$('#spec_out');
const run=()=>{{const p=$('#sp_p'),n=p.options[p.selectedIndex].text,isS=p.value==='pvc-flooring';
out.textContent=`SECTION: RESILIENT FLOORING\\nProject: ${{$('#sp_j').value||'[project]'}}\\nLocation: ${{$('#sp_a').value||'[area]'}}\\n\\n1. PRODUCT\\n   Manufacturer: Maheshwar Flooring Industries Limited, SIDCUL Sitarganj, Uttarakhand, India\\n   Product: ${{n}}${{isS?' (SUNSHINE range)':''}}\\n   Design / colour: ${{$('#sp_d').value}}\\n   Format: ${{isS?SUN['Format']+', '+SUN['Roll width']+' × '+SUN['Roll length']:'to be confirmed'}}\\n   Thickness: ${{isS?SUN['Thickness']:'to be confirmed'}}\\n   Surface: ${{isS?SUN['Surface texture']:'to be confirmed'}}\\n   Quality system: ISO 9001:2015\\n\\n2. INSTALLATION\\n   ${{$('#sp_i').value}}.\\n   Seams: ${{$('#sp_s').value}}.\\n   Subfloor to be clean, dry, level and sound before installation.\\n\\n3. SUBMITTALS\\n   Manufacturer's data sheet, samples of selected design, and maintenance instructions.\\n\\n4. MAINTENANCE\\n   Regular sweeping and damp mopping with a neutral cleaner as per manufacturer guidance.`}};
document.querySelectorAll('#spec select,#spec input').forEach(e=>e.addEventListener('input',run));run();
$('#sp_copy').onclick=async()=>{{try{{await navigator.clipboard.writeText(out.textContent);window.mfilToast&&mfilToast('Specification copied')}}catch(e){{}}}};
$('#sp_dl').onclick=()=>{{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([out.textContent],{{type:'text/plain'}}));a.download='MFIL-specification.txt';a.click()}};}});</script>'''
    write('architects.html', page('architects.html', 'Architects & specifiers — Maheshwar Flooring Industries Limited', 'Specification builder, BIM/CAD files, documents, samples and project support for architects and specifiers.', body, 'architects', extra_js=js))


def build_estimator():
    p = ''
    prod = ''.join(f'<option value="{s}">{E(n)}</option>' for s, n, *_ in P)
    body = hero_inner(p, [('resources.html', 'Resources'), (None, 'Project estimator')], 'Project estimator.', 'Plan rooms, quantities and budget for your flooring project.', 'estimator_hero') + f'''
<section class="band"><div class="wrap split2" style="align-items:start">
<div><p class="kick">Rooms</p><h2 class="split" style="font-size:clamp(26px,2.6vw,36px)">Add every room.</h2>
<div id="est_rooms" class="est-rooms"></div><div class="cta"><button type="button" class="btn ln" id="est_add">+ Add room</button></div>
<div class="calc" style="margin-top:22px"><label>Roll width<select id="est_w"><option value="2">2.00 m (70 m² roll)</option><option value="1.5">1.50 m (52.5 m² roll)</option></select></label><label>Wastage<select id="est_x"><option value="0.05">5%</option><option value="0.1" selected>10%</option><option value="0.15">15%</option></select></label><label>Your price per m² (₹, optional)<input id="est_p" type="number" min="0" step="1" inputmode="decimal" placeholder="e.g. 0"></label></div></div>
<div><div class="est-out"><div class="res" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div><b id="eo_a">—</b><span>Total floor area</span></div><div><b id="eo_aw">—</b><span>Area incl. wastage</span></div><div><b id="eo_r">—</b><span>Rolls (35 m)</span></div><div><b id="eo_c">—</b><span>Material budget</span></div></div>
<canvas id="est_cv" width="640" height="360" aria-label="Room plan preview"></canvas><p class="note">Estimate based on SUNSHINE roll sizes. Actual quantities depend on room shape, seam layout and pattern matching — confirm with our team.</p>
<div class="cta"><button type="button" class="btn ink" id="est_send">Send for a quote</button><button type="button" class="btn ln" data-print>Print estimate</button></div></div></div></div></section>'''
    js = '''<script>document.addEventListener('DOMContentLoaded',()=>{const $=s=>document.querySelector(s);let R=[{n:'Living room',l:5,w:4},{n:'Bedroom',l:4,w:3.5}];
const cv=$('#est_cv'),g=cv.getContext('2d');
const draw=()=>{const box=$('#est_rooms');box.innerHTML=R.map((r,i)=>`<div class="est-r"><input value="${r.n.replace(/"/g,'&quot;')}" data-i="${i}" data-k="n" aria-label="Room name"><label>L (m)<input type="number" min="0" step="0.1" value="${r.l}" data-i="${i}" data-k="l" inputmode="decimal"></label><label>W (m)<input type="number" min="0" step="0.1" value="${r.w}" data-i="${i}" data-k="w" inputmode="decimal"></label><button type="button" data-x="${i}" aria-label="Remove room">×</button></div>`).join('');
 box.querySelectorAll('input').forEach(e=>e.oninput=()=>{const r=R[+e.dataset.i];r[e.dataset.k]=e.dataset.k==='n'?e.value:Math.max(0,+e.value||0);calc()});box.querySelectorAll('[data-x]').forEach(b=>b.onclick=()=>{R.splice(+b.dataset.x,1);draw()});calc()};
const calc=()=>{const a=R.reduce((s,r)=>s+r.l*r.w,0),x=+$('#est_x').value,aw=a*(1+x),rw=+$('#est_w').value,rolls=Math.ceil(aw/(rw*35)*10)/10,pr=+$('#est_p').value||0;
 $('#eo_a').textContent=a?a.toFixed(1)+' m²':'—';$('#eo_aw').textContent=a?aw.toFixed(1)+' m²':'—';$('#eo_r').textContent=a?rolls:'—';$('#eo_c').textContent=pr&&a?'₹'+Math.round(aw*pr).toLocaleString('en-IN'):'—';
 g.clearRect(0,0,640,360);const tot=R.reduce((s,r)=>s+r.l,0)||1;let x0=12;const sc=Math.min((616-(R.length-1)*10)/tot,300/Math.max(...R.map(r=>r.w),1));
 R.forEach((r,i)=>{const w=r.l*sc,h=r.w*sc;g.fillStyle=['#e7f6f5','#e6f0f8','#eef3e8','#f6efe6','#f1eef6'][i%5];g.strokeStyle='#14857F';g.lineWidth=2;g.fillRect(x0,24,w,h);g.strokeRect(x0,24,w,h);
  g.strokeStyle='rgba(20,133,127,.25)';g.lineWidth=1;for(let s=x0+rw*sc;s<x0+w;s+=rw*sc){g.beginPath();g.moveTo(s,24);g.lineTo(s,24+h);g.stroke()}
  g.fillStyle='#0B1A2C';g.font='600 13px Montserrat,Arial';g.fillText(r.n.slice(0,18),x0+6,44);g.font='12px Arial';g.fillText((r.l*r.w).toFixed(1)+' m²',x0+6,62);x0+=w+10});};
['#est_w','#est_x','#est_p'].forEach(s=>$(s).addEventListener('input',calc));$('#est_add').onclick=()=>{R.push({n:'Room '+(R.length+1),l:4,w:3});draw()};
$('#est_send').onclick=()=>{try{localStorage.setItem('mfil-prefill',JSON.stringify({type:'Quote',msg:'Project estimate: '+R.map(r=>`${r.n} ${r.l}×${r.w} m`).join('; ')+'. Total incl. wastage: '+$('#eo_aw').textContent+', rolls: '+$('#eo_r').textContent+'.'}))}catch(e){}location.href='contact.html'};draw()});</script>'''
    write('estimator.html', page('estimator.html', 'Project estimator — Maheshwar Flooring Industries Limited', 'Estimate floor area, rolls and budget for every room in your project.', body, 'resources', extra_js=js))


def build_all4():
    build_studio(); build_catalogue(); build_documents(); build_architects(); build_estimator()
