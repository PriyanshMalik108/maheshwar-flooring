/* Design catalogue: renders each design with the studio shader (top view) and filters */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const grid = $('#dgrid'); if (!grid) return;
const D = Object.fromEntries(window.MFIL_DESIGNS.map(d => [d.id, d]));
let cat = 'all', q = '';
const filt = () => {let n = 0; $$('.dc', grid).forEach(c => {const d = D[c.dataset.d]; const sh = (cat === 'all' || d.c === cat) && (!q || (d.n + ' ' + d.c + ' ' + d.p).toLowerCase().includes(q)); c.classList.toggle('hid', !sh); if (sh) {c.style.animation = 'none'; void c.offsetWidth; c.style.animation = `pop .55s cubic-bezier(.2,.7,.1,1) ${(n++ % 8) * .035}s both`}})};
$$('#catf button').forEach(b => b.onclick = () => {$$('#catf button').forEach(x => x.setAttribute('aria-pressed', x === b)); cat = b.dataset.c; filt()});
$('#catq').oninput = e => {q = e.target.value.toLowerCase().trim(); filt()};
const tc = document.createElement('canvas'); tc.width = tc.height = 320; let te;
try {te = new window.MFILStudio.Engine(tc, {thumb: true, base: 'img/', pre: 'm_'})} catch (e) {return}
let chain = Promise.resolve();
const io = new IntersectionObserver(es => es.forEach(en => {if (!en.isIntersecting) return; io.unobserve(en.target); const c = en.target, d = D[c.dataset.d];
  chain = chain.then(async () => {try {await te.setDesign(d); te.draw({flat: d.p === 'sheet' ? 1.2 : Math.max(1, d.w * 5)}); $('canvas', c).getContext('2d').drawImage(tc, 0, 0); c.classList.add('ready')} catch (e) {}})}), {rootMargin: '300px'});
$$('.dc', grid).forEach(c => io.observe(c));
})();
