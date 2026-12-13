/* MFIL Design Studio — interface */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const root = $('#studio'); if (!root) return;
const {Engine, homography, inv3, colMajor} = window.MFILStudio;
const D = window.MFIL_DESIGNS, WALLS = window.MFIL_WALLS, ROOMS = window.MFIL_ROOMS, base = root.dataset.base || 'img/';
const byId = Object.fromEntries(D.map(d => [d.id, d]));
const store = {get(k, d) {try {return JSON.parse(localStorage.getItem(k)) ?? d} catch (e) {return d}}, set(k, v) {try {localStorage.setItem(k, JSON.stringify(v))} catch (e) {}}};
const toast = m => window.mfilToast ? window.mfilToast(m) : null;
const cv = $('#stc'), stage = $('.st-stage', root), busy = $('.st-busy', root);
let eng;
try {eng = new Engine(cv, {base})} catch (e) {console.error('studio:', e.message); root.classList.add('nogl'); $('.st-nogl', root).hidden = false; return}

/* ---------- state ---------- */
const S = {room: 'living', d: 'oak-natural', wall: null, scale: 1, rot: 0, expo: 1, warm: 0, fb: 1, fs: 1, gloss: null, tint: null, split: 0};
const fromHash = () => {const h = new URLSearchParams(location.hash.slice(1)); if (h.get('d') && byId[h.get('d')]) S.d = h.get('d'); if (h.get('room') && ROOMS[h.get('room')]) S.room = h.get('room');
  if (h.get('w')) S.wall = '#' + h.get('w'); ['scale', 'rot', 'expo', 'warm', 'fb', 'fs'].forEach(k => {if (h.get(k) !== null && !isNaN(+h.get(k))) S[k] = +h.get(k)}); if (h.get('t')) S.tint = '#' + h.get('t')};
fromHash();
const hashOf = () => {const p = new URLSearchParams({room: S.room === 'user' ? 'living' : S.room, d: S.d}); if (S.wall) p.set('w', S.wall.slice(1)); if (S.tint) p.set('t', S.tint.slice(1));
  ['scale', 'rot', 'expo', 'warm', 'fb', 'fs'].forEach(k => {const def = {scale: 1, rot: 0, expo: 1, warm: 0, fb: 1, fs: 1}[k]; if (S[k] !== def) p.set(k, (+S[k]).toFixed(2).replace(/\.?0+$/, ''))}); return p.toString()};

/* ---------- render loop (on demand) ---------- */
let pending = false;
const render = () => {if (pending) return; pending = true; requestAnimationFrame(() => {pending = false; eng.draw(S); syncUI()})};
let ver = 0;
async function apply(what) {
  const v = ++ver; busy.classList.add('on');
  try {
    if (what.room) await eng.setRoom(what.room === 'user' ? userRoom : {id: what.room, ...ROOMS[what.room]});
    if (what.design) await eng.setDesign(byId[S.d]);
  } catch (e) {toast('Could not load — please retry')}
  if (v === ver) busy.classList.remove('on');
  stage.style.aspectRatio = cv.width + '/' + cv.height;
  render(); history.replaceState(null, '', '#' + hashOf());
}

/* ---------- rooms ---------- */
const roomsEl = $('.st-rooms', root);
roomsEl.innerHTML = Object.entries(ROOMS).map(([k, r]) => `<button type="button" data-room="${k}" aria-pressed="false"><img src="${base}studio/t_${k}.jpg" alt=""><span>${r.name}</span></button>`).join('') +
  `<label class="st-up"><input type="file" accept="image/*" hidden><span class="ic">＋</span><span>Your room</span></label>`;
$$('[data-room]', roomsEl).forEach(b => b.onclick = () => {S.room = b.dataset.room; quad.hidden = true; apply({room: S.room})});

/* ---------- upload your own room ---------- */
const quad = $('.st-quad', root); let userRoom = null;
$('.st-up input', root).onchange = async e => {
  const f = e.target.files[0]; if (!f) return;
  const im = await Engine.load(URL.createObjectURL(f)); const k = Math.min(1, 1600 / im.naturalWidth); const c = document.createElement('canvas');
  c.width = Math.round(im.naturalWidth * k); c.height = Math.round(im.naturalHeight * k); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height);
  const W = c.width, H = c.height;
  userRoom = {user: true, canvas: c, wall: false, size: 4, pts: [[W * .3, H * .62], [W * .7, H * .62], [W * .95, H * .97], [W * .05, H * .97]]};
  S.room = 'user'; await apply({room: 'user'}); setQuad(); quad.hidden = false;
  toast('Drag the four dots to the corners of your floor');
};
function setQuad() {
  const r = userRoom; const H = homography(r.pts); r.Hinv = colMajor(inv3(H));
  // average floor luminance inside quad for shading reference
  try {const x = r.canvas.getContext('2d'); let s = 0, n = 0; for (let i = 1; i < 6; i++) for (let j = 1; j < 6; j++) {const u = i / 6, v = j / 6, w = H[6] * u + H[7] * v + 1;
    const X = (H[0] * u + H[1] * v + H[2]) / w, Y = (H[3] * u + H[4] * v + H[5]) / w; const d = x.getImageData(X | 0, Y | 0, 1, 1).data;
    s += .2126 * (d[0] / 255) ** 2.2 + .7152 * (d[1] / 255) ** 2.2 + .0722 * (d[2] / 255) ** 2.2; n++} r.ref = Math.max(.02, s / n)} catch (e) {r.ref = .25}
  $$('i', quad).forEach((h, k) => {h.style.left = (r.pts[k][0] / r.canvas.width * 100) + '%'; h.style.top = (r.pts[k][1] / r.canvas.height * 100) + '%'});
  render();
}
$$('i', quad).forEach((h, k) => {
  h.addEventListener('pointerdown', e => {e.preventDefault(); h.setPointerCapture(e.pointerId);
    const mv = ev => {const b = stage.getBoundingClientRect(); userRoom.pts[k] = [Math.max(0, Math.min(1, (ev.clientX - b.left) / b.width)) * userRoom.canvas.width, Math.max(0, Math.min(1, (ev.clientY - b.top) / b.height)) * userRoom.canvas.height]; setQuad()};
    const up = () => {h.removeEventListener('pointermove', mv); h.removeEventListener('pointerup', up)};
    h.addEventListener('pointermove', mv); h.addEventListener('pointerup', up)});
});

/* ---------- designs ---------- */
const grid = $('.st-grid', root), cats = ['All', ...new Set(D.map(d => d.c))];
$('.st-cats', root).innerHTML = cats.map((c, i) => `<button type="button" aria-pressed="${i === 0}" data-c="${c}">${c}</button>`).join('');
grid.innerHTML = D.map(d => `<button type="button" class="sw2" data-d="${d.id}" data-c="${d.c}" title="${d.n}"><canvas width="160" height="160" aria-hidden="true"></canvas><span>${d.n}</span></button>`).join('');
let cat = 'All', q = '';
const filt = () => {let n = 0; $$('.sw2', grid).forEach(b => {const d = byId[b.dataset.d]; const sh = (cat === 'All' || d.c === cat) && (!q || (d.n + ' ' + d.c).toLowerCase().includes(q)); b.hidden = !sh; if (sh) n++}); $('.st-count', root).textContent = n + ' designs'};
$$('.st-cats button', root).forEach(b => b.onclick = () => {$$('.st-cats button', root).forEach(x => x.setAttribute('aria-pressed', x === b)); cat = b.dataset.c; filt()});
$('.st-search', root).oninput = e => {q = e.target.value.toLowerCase().trim(); filt()};
$$('.sw2', grid).forEach(b => b.onclick = () => pick(b.dataset.d));
function pick(id) {S.d = id; S.tint = null; S.gloss = null; apply({design: true}); const b = $(`.sw2[data-d="${id}"]`, grid); b && b.scrollIntoView({block: 'nearest', inline: 'nearest', behavior: 'smooth'})}
filt();
/* thumbnails rendered with the same shader, top view, from small material thumbnails */
(async () => {
  const tc = document.createElement('canvas'); tc.width = tc.height = 160; let te;
  try {te = new Engine(tc, {thumb: true, base})} catch (e) {return}
  const io = new IntersectionObserver(async es => {for (const en of es) {if (!en.isIntersecting) continue; io.unobserve(en.target); const b = en.target, d = byId[b.dataset.d];
    try {await te.setDesign(d); te.draw({flat: d.p === 'sheet' ? 1.2 : Math.max(1, d.w * 5)}); const g = $('canvas', b).getContext('2d'); g.drawImage(tc, 0, 0)} catch (e) {}}}, {root: grid, rootMargin: '200px'});
  $$('.sw2', grid).forEach(b => io.observe(b));
})();

/* ---------- walls ---------- */
const wallsEl = $('.st-walls', root);
wallsEl.innerHTML = WALLS.map(([n, c]) => `<button type="button" data-w="${c || ''}" title="${n}" style="${c ? `--c:${c}` : ''}" class="${c ? '' : 'orig'}"><i></i><span>${n}</span></button>`).join('');
$$('button', wallsEl).forEach(b => b.onclick = () => {S.wall = b.dataset.w || null; render(); history.replaceState(null, '', '#' + hashOf())});
$('.st-wallpick', root).oninput = e => {S.wall = e.target.value; render()};

/* ---------- sliders ---------- */
$$('[data-s]', root).forEach(inp => {inp.oninput = () => {S[inp.dataset.s] = +inp.value; render()}; inp.onchange = () => history.replaceState(null, '', '#' + hashOf())});
$$('[data-rot]', root).forEach(b => b.onclick = () => {S.rot = +b.dataset.rot; render()});
$('.st-tint', root).oninput = e => {S.tint = e.target.value; render()};
$('.st-tintx', root).onclick = () => {S.tint = null; render()};
$('.st-reset', root).onclick = () => {Object.assign(S, {wall: null, scale: 1, rot: 0, expo: 1, warm: 0, fb: 1, fs: 1, gloss: null, tint: null, split: 0}); render(); toast('Reset to defaults')};
$$('[data-light]', root).forEach(b => b.onclick = () => {const [e, w] = b.dataset.light.split(',').map(Number); S.expo = e; S.warm = w; render()});

/* ---------- panel tabs ---------- */
$$('.st-tabs button', root).forEach((b, i) => b.onclick = () => {$$('.st-tabs button', root).forEach(x => x.setAttribute('aria-selected', x === b)); $$('.st-pane', root).forEach((p, j) => p.hidden = i !== j)});

/* ---------- compare (before / after) ---------- */
const split = $('.st-split', root);
$('.st-cmp', root).onclick = () => {S.split = S.split ? 0 : .5; render()};
split.addEventListener('pointerdown', e => {split.setPointerCapture(e.pointerId); const mv = ev => {const b = stage.getBoundingClientRect(); S.split = Math.max(.02, Math.min(.98, (ev.clientX - b.left) / b.width)); render()};
  const up = () => {split.removeEventListener('pointermove', mv); split.removeEventListener('pointerup', up)}; split.addEventListener('pointermove', mv); split.addEventListener('pointerup', up)});

/* ---------- save / share / download / fullscreen / samples ---------- */
const savedEl = $('.st-saved', root);
const drawSaved = () => {const L = store.get('mfil-studio', []); savedEl.innerHTML = L.length ? L.map((s, i) => `<div class="sv"><button type="button" data-i="${i}" class="sva"><img src="${s.img}" alt=""><span>${byId[s.state.d]?.n || ''}</span></button><button type="button" class="svx" data-x="${i}" aria-label="Delete">×</button></div>`).join('') : '<p class="note">Saved looks appear here. Use “Save look”.</p>';
  $$('.sva', savedEl).forEach(b => b.onclick = () => {const s = L[+b.dataset.i].state; const room = s.room !== S.room; Object.assign(S, s); apply({room: room ? S.room : null, design: true})});
  $$('.svx', savedEl).forEach(b => b.onclick = () => {L.splice(+b.dataset.x, 1); store.set('mfil-studio', L); drawSaved()})};
drawSaved();
$('.st-save', root).onclick = () => {if (S.room === 'user') {toast('Looks in your own photo cannot be saved — download instead'); return}
  eng.draw({...S, split: 0}); const t = document.createElement('canvas'); t.width = 240; t.height = Math.round(240 * cv.height / cv.width); t.getContext('2d').drawImage(cv, 0, 0, t.width, t.height);
  const L = store.get('mfil-studio', []); L.unshift({img: t.toDataURL('image/jpeg', .7), state: {...S, split: 0}}); store.set('mfil-studio', L.slice(0, 12)); drawSaved(); render(); toast('Look saved')};
$('.st-share', root).onclick = async () => {const url = location.href.split('#')[0] + '#' + hashOf(); try {if (navigator.share) {await navigator.share({title: 'My MFIL floor design', url}); return} await navigator.clipboard.writeText(url); toast('Link copied — anyone can open this look')} catch (e) {}};
$('.st-dl', root).onclick = () => {eng.draw({...S, split: 0}); const t = document.createElement('canvas'); t.width = cv.width; t.height = cv.height; const g = t.getContext('2d'); g.drawImage(cv, 0, 0);
  const d = byId[S.d]; g.fillStyle = 'rgba(7,19,33,.72)'; const fs = Math.round(t.width / 60); g.font = `600 ${fs}px Montserrat,Arial`; const txt = `MFIL Design Studio · ${d.n} · illustrative`; const w = g.measureText(txt).width;
  g.fillRect(t.width - w - fs * 2, t.height - fs * 2.4, w + fs * 1.4, fs * 1.8); g.fillStyle = '#fff'; g.fillText(txt, t.width - w - fs * 1.3, t.height - fs * 1.1);
  t.toBlob(b => {const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `MFIL-${d.id}.jpg`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000)}, 'image/jpeg', .92); render()};
$('.st-fs', root).onclick = () => {document.fullscreenElement ? document.exitFullscreen() : (root.requestFullscreen ? root.requestFullscreen() : root.classList.toggle('pseudo-fs'))};
$('.st-sample', root).onclick = () => window.addSample && window.addSample('Floor design: ' + byId[S.d].n);
$('.st-rand', root).onclick = () => {const pool = D.filter(d => d.id !== S.d); pick(pool[Math.floor(Math.random() * pool.length)].id)};
addEventListener('keydown', e => {if (e.target.closest('input,textarea,select')) return; const vis = $$('.sw2', grid).filter(b => !b.hidden).map(b => b.dataset.d); const i = vis.indexOf(S.d);
  if (e.key === 'ArrowRight' && root.matches(':hover,:focus-within')) {e.preventDefault(); pick(vis[(i + 1) % vis.length])}
  if (e.key === 'ArrowLeft' && root.matches(':hover,:focus-within')) {e.preventDefault(); pick(vis[(i - 1 + vis.length) % vis.length])}});

/* ---------- sync UI with state ---------- */
function syncUI() {
  const d = byId[S.d];
  $$('[data-room]', roomsEl).forEach(b => b.setAttribute('aria-pressed', b.dataset.room === S.room));
  $$('.sw2', grid).forEach(b => b.setAttribute('aria-pressed', b.dataset.d === S.d));
  $$('button', wallsEl).forEach(b => b.setAttribute('aria-pressed', (b.dataset.w || null) === S.wall));
  $$('[data-s]', root).forEach(i => {if (document.activeElement !== i) i.value = S[i.dataset.s]; const o = i.parentElement.querySelector('output'); o && (o.textContent = i.dataset.s === 'rot' ? Math.round(S.rot) + '°' : (+S[i.dataset.s]).toFixed(2))});
  $('.st-name', root).textContent = d.n; $('.st-cat', root).textContent = d.c;
  const wallOk = S.room !== 'user' && ROOMS[S.room] && ROOMS[S.room].wall; $('.st-wallnote', root).hidden = wallOk; wallsEl.classList.toggle('off', !wallOk);
  split.hidden = !S.split; split.style.left = (S.split * 100) + '%'; $('.st-cmp', root).setAttribute('aria-pressed', !!S.split);
}
apply({room: S.room, design: true});
addEventListener('hashchange', () => {const r = S.room, d = S.d; fromHash(); if (location.hash.slice(1) !== hashOf()) {} apply({room: S.room !== r ? S.room : null, design: S.d !== d || true})});
})();
