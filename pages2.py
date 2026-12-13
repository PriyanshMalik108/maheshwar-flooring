"""Investor centre, IPO, Regulation 46, leadership, CSR, suppliers, gallery, terms, HTML sitemap.
Globals (E, PH, P, DIRS, EMAIL, DOC, ARR, page, write, hero_inner, subnav, bigcta, pdoc ...) are injected by build.py."""

POLICIES = ['Code of conduct for Board of Directors and senior management', 'Vigil mechanism / whistle-blower policy', 'Policy on related party transactions',
            'Policy for determining material subsidiaries', 'Policy for determination of materiality of events (Reg 30)', 'Archival policy',
            'Policy on preservation of documents (Reg 9)', 'Nomination and remuneration policy', 'Board diversity policy',
            'Dividend distribution policy (Reg 43A)', 'Corporate social responsibility (CSR) policy', 'Risk management policy',
            'Policy on prevention of sexual harassment at workplace (POSH)', 'Code of practices and procedures for fair disclosure of UPSI',
            'Code of conduct to regulate, monitor and report trading by designated persons', 'Familiarisation programme for independent directors',
            'Policy on board evaluation', 'Terms and conditions of appointment of independent directors']
COMMITTEES = [('Audit Committee', 'Section 177 · Regulation 18'), ('Nomination & Remuneration Committee', 'Section 178 · Regulation 19'),
              ('Stakeholders Relationship Committee', 'Section 178 · Regulation 20'), ('Corporate Social Responsibility Committee', 'Section 135'),
              ('Risk Management Committee', 'Regulation 21 · where applicable'), ('IPO Committee', 'For the proposed issue')]
REG46 = [('a', 'Details of business', 'about.html'), ('b', 'Terms and conditions of appointment of independent directors', None),
         ('c', 'Composition of various committees of the Board of Directors', 'investors.html#governance'),
         ('d', 'Code of conduct of Board of Directors and senior management personnel', None),
         ('e', 'Details of establishment of vigil mechanism / whistle-blower policy', None),
         ('f', 'Criteria of making payments to non-executive directors', None), ('g', 'Policy on dealing with related party transactions', None),
         ('h', 'Policy for determining material subsidiaries', None), ('i', 'Details of familiarisation programmes imparted to independent directors', None),
         ('j', 'Email address for grievance redressal and other relevant details', 'investors.html#grievance'),
         ('k', 'Contact information of designated officials responsible for assisting and handling investor grievances', 'investors.html#contact'),
         ('l', 'Financial information — notice of board meetings for results, financial results and complete annual report', 'investors.html#financials'),
         ('m', 'Shareholding pattern', 'investors.html#shareholding'),
         ('n', 'Details of agreements entered into with media companies and/or their associates', None),
         ('o', 'Schedule of analyst or institutional investor meets and presentations made', 'investors.html#presentations'),
         ('oa', 'Audio / video recordings and transcripts of post-earnings or quarterly calls', 'investors.html#presentations'),
         ('p', 'New name and old name of the listed entity (for one year after a change of name)', None),
         ('q', 'Advertisements as per Regulation 47(1)', 'investors.html#financials'),
         ('r', 'Credit ratings obtained for all outstanding instruments', 'investors.html#ratings'),
         ('s', 'Separate audited financial statements of each subsidiary', None),
         ('t', 'Secretarial compliance report (Regulation 24A(2))', 'investors.html#compliance'),
         ('u', 'Materiality policy (Regulation 30(4))', 'investors.html#policies'),
         ('v', 'Contact details of KMP authorised to determine materiality (Regulation 30(5))', 'investors.html#contact'),
         ('w', 'Disclosures under Regulation 30(8)', 'investors.html#announcements'),
         ('x', 'Statements of deviation(s) or variation(s) under Regulation 32', 'investors.html#compliance'),
         ('y', 'Dividend distribution policy (Regulation 43A(1))', 'investors.html#policies'),
         ('z', 'Annual return under Section 92 of the Companies Act, 2013', 'investors.html#annual'),
         ('za', 'Employee benefit scheme documents (SEBI SBEB & SE Regulations, 2021)', None)]
YEARS = ['FY 2026-27', 'FY 2025-26', 'FY 2024-25', 'FY 2023-24']


def initials(n):
    return ''.join(w[0] for w in n.split()[:2])


def qk(k, t, h, extra='', ext=False):
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="qk" href="{h}"{tgt}><small>{k}</small><b>{t}</b>{extra or "<span class=arrow>Open</span>"}</a>'


def docs(items, two=False):
    return f'<div class="docs{" two" if two else ""}">' + ''.join(pdoc(t) for t in items) + '</div>'


def build_more():
    investors(); ipo(); reg46(); leadership(); csr(); suppliers(); gallery(); terms(); sitemap_html()


def investors():
    p = ''
    fy_tabs = '<div class="pill-row" data-tabs="fy" role="tablist">' + ''.join(f'<button type="button" role="tab" aria-selected="{str(i == 0).lower()}">{y}</button>' for i, y in enumerate(YEARS)) + '</div>'
    fy_panes = ''.join(f'<div data-pane="fy"{" hidden" if i else ""} style="margin-top:16px">' + docs([f'Financial results — {y}', f'Audited financial statements — {y}', f'Newspaper publication of results (Reg 47) — {y}', f'Notice of board meeting for results — {y}']) + '</div>' for i, y in enumerate(YEARS))
    board = '<div class="grid g2">' + ''.join(f'<div class="card"><div class="person"><i>{initials(n)}</i><div><b>{E(n)}</b><small>{r} · DIN {PH()}</small></div></div></div>' for n, r in DIRS) + '</div>'
    ctab = '<div class="scroll" style="margin-top:10px"><table class="tb"><thead><tr><th>Committee</th><th>Basis</th><th>Chairperson</th><th>Members</th></tr></thead><tbody>' + ''.join(f'<tr><td>{c}</td><td>{b}</td><td>{PH()}</td><td>{PH()}</td></tr>' for c, b in COMMITTEES) + '</tbody></table></div>'
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in [
        ('Is MFIL listed?', 'Not yet. MFIL is an unlisted public company at the pre-IPO stage. Exchange, ISIN and scrip code will be published on listing.'),
        ('Where can I read the offer document?', 'Once filed, the DRHP, RHP and prospectus will be available on the IPO page and on the websites of SEBI, the stock exchange(s) and the lead manager(s).'),
        ('How do I check IPO allotment status?', 'Allotment status is provided by the registrar to the issue. The link will be published on the IPO page.'),
        ('Who do I contact for share-related queries?', 'The company secretary and compliance officer, or the registrar and transfer agent once appointed.')])
    S = [
        ('overview', 'Overview', '<div class="grid g3 stg">' + qk('Proposed listing', 'IPO & offer documents', 'ipo.html') + qk('Statutory', 'Regulation 46 disclosures', 'regulation-46.html') + qk('Results', 'Financial results', '#financials') + qk('Governance', 'Board & committees', '#governance') + qk('Documents', 'Codes & policies', '#policies') + qk('Support', 'Investor grievance', '#grievance') + '</div>'
         '<p class="lead" style="margin-top:22px">Maheshwar Flooring Industries Limited (CIN U36100DL2006PLC151880) is an unlisted public company preparing for an initial public offering. This investor centre follows the website disclosure requirements of the Companies Act, 2013 and the SEBI (LODR) Regulations, 2015, to be populated from the date of listing.</p>'),
        ('announcements', 'Announcements & exchange filings', '<p class="lead">Events and information disclosed under Regulation 30, board meeting intimations and outcomes — kept online for five years and thereafter as per the archival policy.</p><div style="margin-top:16px">' + docs(['Intimation of board meetings', 'Outcome of board meetings', 'Disclosures under Regulation 30', 'Press releases', 'Closure of trading window']) + '</div>'),
        ('financials', 'Financial results', fy_tabs + fy_panes),
        ('annual', 'Annual report & annual return', docs(['Annual report (Board’s report, financial statements, auditor’s report)', 'Annual return — Form MGT-7 (Section 92(3))', 'Notice of Annual General Meeting'])),
        ('shareholding', 'Shareholding pattern', f'<div class="grid g2"><div class="card"><h3>Pre-issue shareholding</h3><p class="note">Promoter, promoter group and public shareholding as per the offer document. {PH()}</p></div><div class="card"><h3>Quarterly pattern (Reg 31)</h3><p class="note">Published every quarter after listing.</p></div></div><div style="margin-top:16px">' + docs(['Shareholding pattern', 'Reconciliation of share capital audit report (Reg 76)']) + '</div>'),
        ('governance', 'Board, committees & governance', board + f'<p class="note">As per MCA records. Category (executive / non-executive / independent) and profiles {PH()}.</p><h3 style="margin-top:26px">Committees of the board</h3>' + ctab + '<div style="margin-top:16px">' + docs(['Terms and conditions of appointment of independent directors', 'Familiarisation programme for independent directors', 'Corporate governance report']) + '</div><p style="margin-top:12px"><a class="arrow" href="leadership.html">Leadership & board profiles</a></p>'),
        ('policies', 'Codes & policies', docs(POLICIES, True)),
        ('meetings', 'General meetings & postal ballot', docs(['AGM / EGM notices', 'Voting results (Reg 44) and scrutiniser’s report', 'Proceedings / transcript of general meetings', 'Postal ballot notices and results'])),
        ('presentations', 'Investor presentations & calls', docs(['Investor presentation', 'Schedule of analyst / institutional investor meets', 'Earnings call audio recordings', 'Earnings call transcripts'])),
        ('ratings', 'Credit ratings', docs(['Credit rating letters and rationale'])),
        ('compliance', 'Compliance reports', docs(['Secretarial compliance report (Reg 24A)', 'Compliance certificate — share transfer facility (Reg 7(3))', 'Statement of investor complaints (Reg 13(3))', 'Certificate under Reg 40(9)', 'Certificate under Reg 74(5), SEBI (DP) Regulations', 'Statement of deviation / variation (Reg 32)', 'Monitoring agency reports — use of IPO proceeds', 'Related party transaction disclosures (Reg 23(9))'], True)),
        ('dividend', 'Dividend & IEPF', docs(['Dividend history', 'Unclaimed / unpaid dividend details', 'Shares transferred to IEPF', 'Nodal officer for IEPF'])),
        ('shareholders', 'Shareholder services', f'<div class="grid g2 stg"><div class="card"><h3>KYC & nomination</h3><p class="note">Forms ISR-1, ISR-2, ISR-3, SH-13 and SH-14 for PAN, KYC, bank details and nomination. {PH("Forms to be uploaded")}</p></div><div class="card"><h3>Dematerialisation</h3><p class="note">Equity shares in dematerialised form. ISIN {PH()}.</p></div><div class="card"><h3>Registrar & transfer agent</h3><p class="note">Name, address and contact {PH()}.</p></div><div class="card"><h3>Insider trading</h3><p class="note">Fair-disclosure code and code for designated persons are under Codes &amp; policies; trading-window notices under Announcements.</p></div></div>'),
        ('grievance', 'Investor grievance redressal', '<p class="lead">Shareholders may write to the company secretary and compliance officer. Unresolved complaints may be escalated to SEBI or through online dispute resolution.</p><div class="grid g3 stg" style="margin-top:16px">'
         + qk('Step 1', 'Write to the company', f'mailto:{EMAIL}?subject=Investor%20grievance', f'<span class="note" style="overflow-wrap:anywhere">{EMAIL}</span>')
         + qk('Step 2', 'SEBI SCORES', 'https://scores.sebi.gov.in/', '<span class="arrow">scores.sebi.gov.in</span>', True)
         + qk('Step 3', 'SMART ODR portal', 'https://smartodr.in/', '<span class="arrow">smartodr.in</span>', True) + f'</div><p class="note">Dedicated investor grievance email {PH()}.</p>'),
        ('contact', 'Investor contact', f'<dl class="kv"><dt>Company secretary & compliance officer</dt><dd>{PH()}</dd><dt>KMP authorised under Reg 30(5)</dt><dd>{PH()}</dd><dt>Chief financial officer</dt><dd>{PH()}</dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd><dt>Registered office</dt><dd>10703/25, Ground Floor, Jhandewalan Road, Nabi Karim, Paharganj, New Delhi – 110055 <span class="ph">To confirm</span></dd><dt>CIN</dt><dd>U36100DL2006PLC151880</dd><dt>Registrar & transfer agent</dt><dd>{PH()}</dd></dl>'),
        ('faq', 'Investor FAQ', faq),
        ('disclaimer', 'Disclaimer', '<p class="lead">Information in this section is provided for shareholders and the public. Nothing on this website constitutes an offer, invitation or solicitation to subscribe to or purchase securities. Investment decisions should be made only on the basis of the offer document filed with SEBI and the stock exchange(s).</p>')]
    nav = ''.join(f'<a href="#{i}">{t}</a>' for i, t, _ in S)
    secs = ''.join(f'<div class="sec2 rv" id="{i}"><h2>{t}</h2>{c}</div>' for i, t, c in S)
    body = hero_inner(p, [(None, 'Investors')], 'Investor relations.', 'Governance, disclosures, filings and shareholder services of Maheshwar Flooring Industries Limited.', 'st_aerial_estate', 'Illustrative aerial') + f'''
<section class="stats"><div class="wrap"><div class="st"><b>Unlisted</b><span>Public company</span></div><div class="st"><b>Pre-IPO</b><span>Current stage</span></div><div class="st"><b><span data-n="2006">2006</span></b><span>Incorporated</span></div><div class="st"><b><span data-n="7">7</span></b><span>Board members</span></div><div class="st"><b>RoC</b><span>Delhi</span></div></div></section>
<section class="band"><div class="wrap side"><nav aria-label="Investor sections">{nav}</nav><div>{secs}</div></div></section>'''
    write('investors.html', page('investors.html', 'Investor relations — Maheshwar Flooring Industries Limited', 'Financial results, annual reports, shareholding pattern, governance, codes and policies, general meetings, grievance redressal and contacts for MFIL investors.', body, 'investors'))


def ipo():
    p = ''
    steps = [('Board & shareholder approvals', 'Approval of the proposed issue and related matters.'),
             ('Appointment of intermediaries', 'Book running lead manager(s), registrar, legal counsel, auditors and monitoring agency.'),
             ('Draft Red Herring Prospectus', 'DRHP filed with SEBI and the stock exchange(s) for public comments.'),
             ('Observations & RHP', 'Observations incorporated; RHP filed with the Registrar of Companies.'),
             ('Bid / offer period', 'Price band announcement, anchor and public bidding through ASBA / UPI.'),
             ('Allotment & listing', 'Basis of allotment, credit of shares and commencement of trading.')]
    tl = ''.join(f'<div><b>{n}</b><p>{d}</p></div>' for n, d in steps)
    ofr = docs(['Draft Red Herring Prospectus (DRHP)', 'Addendum to DRHP', 'Red Herring Prospectus (RHP)', 'Prospectus', 'Abridged prospectus', 'Price band advertisement',
                'Pre-issue and post-issue advertisements', 'Basis of allotment', 'Material contracts and documents for inspection', 'Audited financial statements of material subsidiaries (if any)',
                'Financial information of group companies', 'Industry report relied upon in the offer document', 'Monitoring agency report on use of proceeds', 'Statement of deviation / variation (Reg 32)'], True)
    body = hero_inner(p, [('investors.html', 'Investors'), (None, 'IPO')], 'Initial public offering.', 'Offer documents, issue information and investor resources for the proposed IPO.', 'st_aerial_plant', 'Illustrative aerial') + f'''
<section class="band"><div class="wrap split2" style="align-items:start"><div><p class="kick">Status</p><h2 class="split">Preparing for listing.</h2><p class="lead" style="margin-top:12px">MFIL is at the pre-IPO stage. This page will carry every offer document and issue-related disclosure as it is filed.</p>
<dl class="kv" style="margin-top:22px"><dt>Issue type</dt><dd>{PH()}</dd><dt>Proposed exchange(s)</dt><dd>{PH()}</dd><dt>Book running lead manager(s)</dt><dd>{PH()}</dd><dt>Registrar to the issue</dt><dd>{PH()}</dd><dt>Issue size / price band</dt><dd>{PH()}</dd><dt>Objects of the issue</dt><dd>{PH()}</dd></dl></div>
<div><p class="kick">Typical IPO process</p><div class="tl rv">{tl}</div></div></div></section>
<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Offer documents</p><h2 class="split">Documents.</h2></div></div>{ofr}</div></section>
<section class="band"><div class="wrap"><div class="grid g3 stg"><div class="card lift"><h3>Check allotment status</h3><p class="note">Registrar’s allotment status link {PH()}.</p></div><div class="card lift"><h3>How to apply</h3><p class="note">Apply through ASBA with your bank, or through UPI via a registered broker. Details will be in the RHP.</p></div><div class="card lift"><h3>Investor queries</h3><p class="note">Write to <a href="mailto:{EMAIL}" style="overflow-wrap:anywhere">{EMAIL}</a></p></div></div>
<p class="note" style="margin-top:22px">This page is for information only and is not an offer or invitation to subscribe to securities. Read the offer document, including “Risk Factors”, before investing.</p></div></section>'''
    write('ipo.html', page('ipo.html', 'IPO & offer documents — Maheshwar Flooring Industries Limited', 'Offer documents, issue timeline and investor resources for the proposed IPO of Maheshwar Flooring Industries Limited.', body, 'investors'))


def reg46():
    p = ''
    rows = ''.join(f'<tr><td style="white-space:nowrap">46(2)({c})</td><td>{t}</td><td>{f"<a class=arrow href={u}>View</a>" if u else PH()}</td></tr>' for c, t, u in REG46)
    body = hero_inner(p, [('investors.html', 'Investors'), (None, 'Regulation 46')], 'Disclosures under Regulation 46.', 'SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015.', 'minimal') + f'''
<section class="band"><div class="wrap"><p class="lead">This index maps each website disclosure required under Regulation 46(2) to the relevant part of this website. Content will be kept updated within two working days of any change, as required by Regulation 46(3).</p>
<div class="scroll rv" style="margin-top:24px"><table class="tb"><thead><tr><th>Clause</th><th>Particulars</th><th>Link</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Clause references to be verified by the company secretary against the regulation as amended. If the shares are listed on an SME platform, Regulation 15(2) exempts clauses (b) to (i); the company may still disclose them voluntarily.</p></div></section>'''
    write('regulation-46.html', page('regulation-46.html', 'Disclosures under Regulation 46 of SEBI (LODR) — Maheshwar Flooring Industries Limited', 'Index of website disclosures under Regulation 46 of the SEBI (LODR) Regulations, 2015.', body, 'investors'))


def leadership():
    p = ''
    dirs = ''.join(f'<div class="card lift"><div class="person"><i>{initials(n)}</i><div><b>{E(n)}</b><small>{r}</small></div></div><p class="note">Profile, qualifications, experience, DIN and other directorships {PH()}.</p></div>' for n, r in DIRS)
    kmp = ''.join(f'<div class="card lift"><small class="note" style="margin:0">{r}</small><h3 style="margin-top:6px">{PH("Name")}</h3></div>' for r in ['Managing Director / CEO', 'Chief Financial Officer', 'Company Secretary & Compliance Officer'])
    com = ''.join(f'<div class="card lift"><h3>{c}</h3><p class="note">{b}</p><p class="note">Chair & members {PH()}</p></div>' for c, b in COMMITTEES)
    body = hero_inner(p, [('about.html', 'Company'), (None, 'Leadership')], 'The people behind MFIL.', 'Board of directors, key managerial personnel and committees.', 'st_worker_walk', 'Illustrative still') + subnav([('message', 'Message'), ('board', 'Board'), ('kmp', 'Key managerial personnel'), ('committees', 'Committees')]) + f'''
<section class="band" id="message"><div class="wrap split2"><div><p class="kick">From the Managing Director</p><h2 class="split">A message to our stakeholders.</h2></div><blockquote class="quote rv"><p>{PH("Message from the Chairman / Managing Director — to be provided by the company")}</p><footer>— {PH("Name, designation")}</footer></blockquote></div></section>
<section class="band world" id="board"><div class="wrap"><div class="head"><div><p class="kick">Board of directors</p><h2 class="split">Our board.</h2></div><p class="lead">As per MCA records.</p></div><div class="grid g3 stg">{dirs}</div></div></section>
<section class="band" id="kmp"><div class="wrap"><div class="head"><div><p class="kick">Management</p><h2 class="split">Key managerial personnel.</h2></div></div><div class="grid g3 stg">{kmp}</div></div></section>
<section class="band paper" id="committees"><div class="wrap"><div class="head"><div><p class="kick">Governance</p><h2 class="split">Committees of the board.</h2></div></div><div class="grid g3 stg">{com}</div></div></section>''' + bigcta(p)
    write('leadership.html', page('leadership.html', 'Leadership & board — Maheshwar Flooring Industries Limited', 'Board of directors, key managerial personnel and board committees of Maheshwar Flooring Industries Limited.', body, 'about'))


def csr():
    p = ''
    areas = ['Education & skill development', 'Healthcare & sanitation', 'Environmental sustainability', 'Rural development', 'Women empowerment', 'Community support near Sitarganj']
    body = hero_inner(p, [('about.html', 'Company'), (None, 'CSR')], 'Corporate social responsibility.', 'CSR policy, committee and projects under Section 135 of the Companies Act, 2013.', 'st_aerial_green', 'Illustrative aerial') + f'''
<section class="band"><div class="wrap split2" style="align-items:start"><div><p class="kick">Framework</p><h2 class="split">CSR at MFIL.</h2><p class="lead" style="margin-top:12px">Where Section 135 applies, the CSR policy, committee composition and projects approved by the board are disclosed here.</p></div>{docs(['CSR policy', 'Composition of CSR committee', 'Annual action plan', 'CSR projects approved by the board', 'Impact assessment report (if applicable)'])}</div></section>
<section class="band paper"><div class="wrap"><div class="head"><div><p class="kick">Focus areas</p><h2 class="split">Where we can make a difference.</h2></div><p class="lead">Indicative areas from Schedule VII. Actual focus areas {PH()}.</p></div><div class="grid g3 stg">{''.join(f'<div class="card lift"><h3>{a}</h3><p class="note">Projects & spend {PH()}</p></div>' for a in areas)}</div></div></section>''' + bigcta(p)
    write('csr.html', page('csr.html', 'CSR — Maheshwar Flooring Industries Limited', 'CSR policy, committee and projects of Maheshwar Flooring Industries Limited.', body, 'about'))


def suppliers():
    p = ''
    items = ['PVC resin', 'Plasticisers', 'Stabilisers & additives', 'Fillers & pigments', 'Base fabrics & non-woven', 'Printing inks & lacquers', 'Packaging material', 'Logistics & services']
    body = hero_inner(p, [('about.html', 'Company'), (None, 'Suppliers')], 'Partner with our supply chain.', 'What we buy, and how to register as a vendor.', 'st_forklift', 'Illustrative still') + f'''
<section class="band"><div class="wrap"><div class="head"><div><p class="kick">What we buy</p><h2 class="split">Materials & services.</h2></div><p class="lead">Typical inputs for PVC processing. Specific requirements {PH()}.</p></div><div class="grid g4 stg">{''.join(f'<div class="card lift"><h3>{a}</h3></div>' for a in items)}</div></div></section>
<section class="band paper"><div class="wrap split2" style="align-items:start"><div><p class="kick">Vendor registration</p><h2 class="split">Register as a supplier.</h2><p class="lead" style="margin-top:12px">Share your company details and product range. Our purchase team will get in touch.</p></div>
<form class="form rv"><label>Name<input name="name" autocomplete="name"></label><label>Company<input name="company" autocomplete="organization"></label><label>Email<input name="email" type="email" autocomplete="email"></label><label>GSTIN<input name="gst"></label><label class="f">Materials / services offered<textarea name="msg"></textarea></label><div class="f"><button class="btn ink" type="submit">Submit {ARR}</button></div><p class="ok f" style="display:none"></p></form></div></section>'''
    write('suppliers.html', page('suppliers.html', 'Suppliers — Maheshwar Flooring Industries Limited', 'Materials and services MFIL buys, and vendor registration.', body, 'about'))


def gallery():
    p = ''
    ims = ['st_aerial_plant', 'st_hall', 'st_sheet_line', 'st_worker_machine', 'st_roll_wind', 'st_white_sheet', 'st_worker_line', 'st_forklift', 'st_aerial_estate', 'st_worker_walk', 'st_aerial_top', 'st_aerial_green']
    grid = ''.join(f'<button type="button" class="gi" data-full="{p}img/{i}.jpg" aria-label="Open image {n+1}"><img src="{p}img/{i}.jpg" alt="Illustrative industrial photograph" loading="lazy"></button>' for n, i in enumerate(ims))
    body = hero_inner(p, [('about.html', 'Company'), (None, 'Gallery')], 'Media gallery.', 'Photographs and films. Current visuals are illustrative stock; MFIL plant media to be added.', 'st_hall', 'Illustrative still') + f'''
<section class="band"><div class="wrap"><div class="pill-row" data-tabs="gal" role="tablist"><button type="button" role="tab" aria-selected="true">Photographs</button><button type="button" role="tab" aria-selected="false">Films</button></div>
<div data-pane="gal" class="gal" style="margin-top:24px">{grid}</div>
<div data-pane="gal" hidden class="grid g2" style="margin-top:24px"><div class="vcard"><video controls preload="none" playsinline poster="{p}img/factory_poster.jpg"><source src="{p}img/factory_film_hd.mp4" type="video/mp4"></video><p class="note">Factory film (illustrative footage)</p></div><div class="vcard"><video controls preload="none" playsinline poster="{p}img/st_aerial_estate.jpg"><source src="{p}img/aerial_loop.mp4" type="video/mp4"></video><p class="note">Aerial film (illustrative footage)</p></div></div>
<p class="note" style="margin-top:20px">Footage and photographs from Pexels and Unsplash, used under their free licences. Not MFIL’s plant.</p></div></section>
<div class="lb" role="dialog" aria-modal="true" aria-label="Image viewer" hidden><button type="button" class="lbx" aria-label="Close">×</button><button type="button" class="lbp" aria-label="Previous">‹</button><img alt=""><button type="button" class="lbn" aria-label="Next">›</button></div>'''
    write('gallery.html', page('gallery.html', 'Media gallery — Maheshwar Flooring Industries Limited', 'Photographs and films.', body, 'about'))


def terms():
    p = ''
    body = hero_inner(p, [(None, 'Terms of use')], 'Terms of use', '', 'minimal') + '<section class="band"><div class="wrap"><p class="lead">By using this website you agree to use it for lawful purposes only. Content, trademarks and the company logo belong to Maheshwar Flooring Industries Limited. Images and footage marked illustrative are used under third-party free licences. Product information is indicative and subject to change without notice. Full terms to be finalised by the company.</p></div></section>'
    write('terms.html', page('terms.html', 'Terms of use — Maheshwar Flooring Industries Limited', 'Terms of use of this website.', body))


def sitemap_html():
    p = ''
    groups = [('Company', [('about.html', 'About'), ('leadership.html', 'Leadership & board'), ('manufacturing.html', 'Manufacturing'), ('quality.html', 'Quality & R&D'), ('sustainability.html', 'Sustainability'), ('csr.html', 'CSR'), ('projects.html', 'Projects & clients'), ('gallery.html', 'Media gallery'), ('news.html', 'News & media'), ('careers.html', 'Careers'), ('suppliers.html', 'Suppliers')]),
              ('Products', [('products.html', 'All products'), ('compare.html', 'Compare products')] + [(f'products/{s}.html', n) for s, n, *_ in P]),
              ('Solutions', [('applications.html', 'Applications'), ('visualiser.html', 'Floor visualiser'), ('global.html', 'Global reach'), ('where-to-buy.html', 'Where to buy'), ('resources.html', 'Resources'), ('insights.html', 'Insights'), ('support.html', 'Client support')]),
              ('Investors', [('investors.html', 'Investor centre'), ('ipo.html', 'IPO & offer documents'), ('regulation-46.html', 'Regulation 46 disclosures')]),
              ('Help', [('contact.html', 'Contact'), ('privacy.html', 'Privacy policy'), ('terms.html', 'Terms of use'), ('disclaimer.html', 'Disclaimer')])]
    cols = ''.join(f'<div class="card"><h3>{g}</h3><ul class="feat" style="gap:4px">' + ''.join(f'<li style="display:block"><a class="arrow" href="{p}{h}">{t}</a></li>' for h, t in l) + '</ul></div>' for g, l in groups)
    body = hero_inner(p, [(None, 'Sitemap')], 'Sitemap', '', 'minimal') + f'<section class="band"><div class="wrap grid g3 stg">{cols}</div></section>'
    write('sitemap.html', page('sitemap.html', 'Sitemap — Maheshwar Flooring Industries Limited', 'All pages on this website.', body))
