# Product playbook page template

The literal HTML of the product playbook page. It holds two placeholder tokens, each appearing exactly once: `__TITLE__` and `__DATA__`. Do not edit anything inside the fenced block below; copy it exactly when building a page.

```html
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A product sales playbook for one product: who buys it, pains, value points, discovery questions, objections, proof, competitors, pricing talk and sales process. Each line shows where it came from (the team's document, real sales calls or public pages), what buyers said, how reps answered and what to add or change. Dark header, tab per section, white content.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
/* LOOK the Zime learning path page: dark header and hero, sticky tab bar, white content, one square accent, hairline rows. */
:root{color-scheme:light;--bg:#FFFFFF;--s1:#F6F4F0;--s2:#E7EBE5;--bd:rgba(22,23,20,.14);--tx:#161714;--body:#4A4B44;--mu:#6C6C66;--ac:#FE7F50;--act:#B8431A;--red:#B42318;--grn:#1F6B3A;--amb:#8A5A00;--sans:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
.dark{color-scheme:dark;--bg:#161714;--s1:#252622;--bd:rgba(255,255,255,.18);--tx:#FFFFFF;--body:#C3C6BB;--mu:#C3C6BB;--act:#FE7F50;background:var(--bg);color:var(--tx)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--tx);font:400 15px/1.55 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip;overflow-wrap:anywhere}
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}@media(max-width:700px){.wrap{padding:0 18px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
h1,h2,h3{font-weight:400;margin:0;text-wrap:balance}
h1{font-size:clamp(30px,4vw,48px);line-height:1.08;letter-spacing:-.03em}
h2{font-size:24px;letter-spacing:-.02em;margin:44px 0 8px}h3{font-size:16px;font-weight:600}
p{color:var(--body);margin:0}.note{font-size:13.5px;color:var(--mu)}
a{color:var(--tx);text-decoration:underline;text-underline-offset:3px}button{font:inherit;color:var(--tx);cursor:pointer}
:focus-visible{outline:2px solid var(--ac);outline-offset:3px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;box-sizing:border-box;min-height:36px;background:transparent;border:1px solid var(--bd);border-radius:6px;padding:0 16px;font-weight:500;font-size:14px;line-height:1;white-space:nowrap}
.btn:hover{background:var(--s1)}.btn.pri{background:var(--tx);border-color:var(--tx);color:var(--bg)}.btn.pri:hover{opacity:.88}.btn.sm{min-height:28px;padding:0 12px;font-size:12.5px}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding-top:22px;padding-bottom:4px}header .logo svg{height:28px;width:auto;display:block}
.tools{display:flex;gap:8px;flex-wrap:wrap}
.hero{padding-top:36px;padding-bottom:24px}.hero p{font-size:17px;max-width:72ch;margin-top:12px}
.eyebrow{display:flex;gap:12px;align-items:flex-start;text-transform:uppercase;letter-spacing:.04em;font-size:13px;font-weight:600;margin:0 0 16px;color:var(--tx)}
.eyebrow::before,nav a[aria-current=page]::before{content:"";width:8px;height:8px;background:var(--ac);display:inline-block;flex:none}.eyebrow::before{margin-top:.42em}
.facts{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}.facts span{font-size:13.5px;color:var(--body);border:1px solid var(--bd);border-radius:6px;padding:5px 12px;white-space:nowrap}
.msg{min-height:20px;font-size:13.5px;color:var(--body);margin-top:14px}.msg.err{color:#FFB4A8}.msg.ok{color:#B9E6C6}
nav{position:sticky;top:env(safe-area-inset-top,0);border-bottom:1px solid var(--bd);z-index:5}
nav .wrap{display:flex;gap:6px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}@media(max-width:900px){nav .wrap{flex-wrap:nowrap;overflow-x:auto}}
nav a{display:flex;gap:9px;align-items:center;flex:none;white-space:nowrap;text-decoration:none;padding:6px 12px;border-radius:6px;color:var(--body);font-weight:500;font-size:14.5px}
nav a:hover{color:var(--tx)}nav a[aria-current=page]{background:#fff;color:#161714}nav a .n{font-size:12px;opacity:.7}
main.wrap{padding-bottom:96px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:28px}
.tile{background:var(--s1);border:1px solid var(--bd);border-radius:8px;padding:14px 16px}
.tile .k{display:block;font-size:12.5px;color:var(--mu)}.tile .v{font-size:28px;line-height:1.2;font-variant-numeric:tabular-nums}
.mix{margin-top:22px;padding:14px 16px;border:1px solid var(--bd);border-radius:8px}
.mix .track{display:flex;height:8px;border-radius:99px;overflow:hidden;background:var(--s2);margin:10px 0}
.mix .track i{display:block;height:100%}.mix .track .doc{background:var(--tx)}.mix .track .calls{background:var(--ac)}.mix .track .web{background:#9AA39A}
.mix .lg{display:flex;gap:18px;flex-wrap:wrap;font-size:13.5px;color:var(--body)}.mix .lg span::before{content:"";display:inline-block;width:8px;height:8px;margin-right:7px;background:var(--tx)}
.mix .lg .calls::before{background:var(--ac)}.mix .lg .web::before{background:#9AA39A}
.list{border-top:1px solid var(--bd);list-style:none;margin:14px 0 0;padding:0}.list li{display:flex;gap:12px;align-items:baseline;flex-wrap:wrap;padding:12px 0;border-bottom:1px solid var(--bd);color:var(--body)}
.list li b{color:var(--tx);font-weight:600;flex:0 0 260px}.list li .r{margin-left:auto;font-size:13px;color:var(--mu)}
.blk{border:1px solid var(--bd);border-radius:8px;margin-top:16px;overflow:hidden}
.grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr) minmax(0,1fr)}
.hd{background:var(--s1);border-bottom:1px solid var(--bd)}.hd span{padding:12px 18px;font:600 12px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu)}.hd span+span{border-left:1px solid var(--bd)}
.row{border-bottom:1px solid var(--bd)}.row:last-child{border-bottom:0}.row>div{padding:18px 18px}.row>div+div{border-left:1px solid var(--bd)}
.row>.wide{grid-column:2/5}
.ft{margin:0 0 4px;font-size:14.5px;font-weight:600;color:var(--tx)}.txt{margin:6px 0 0;font-size:14px;color:var(--body);overflow-wrap:anywhere}
.tag{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;padding:2px 8px;border-radius:4px;border:1px solid var(--bd);color:var(--mu);white-space:nowrap}
.tag.won,.tag.confirmed{color:var(--grn);border-color:var(--grn)}.tag.lost,.tag.contradicted{color:var(--red);border-color:var(--red)}.tag.open,.tag.missing{color:var(--act);border-color:var(--act)}.tag.unused{color:var(--amb);border-color:var(--amb)}
.tag.src{text-transform:none;letter-spacing:0;font-weight:500}.tags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px}
.q{margin:0 0 16px;padding:0 0 0 12px;border-left:2px solid var(--bd)}.q:last-child{margin-bottom:0}.q p{font-size:14px;color:var(--tx);overflow-wrap:anywhere}
.q .by{display:flex;gap:6px 8px;flex-wrap:wrap;align-items:center;margin-top:6px;font-size:12.5px;color:var(--mu)}.q .by a{color:var(--mu)}
.na{color:var(--mu);font-size:13.5px}
.sg{border:1px solid var(--bd);border-left:3px solid var(--ac);border-radius:6px;padding:10px 12px;margin-bottom:10px}.sg:last-child{margin-bottom:0}.sg.play{border-left-color:var(--tx)}.sg.ok{border-left-color:var(--grn);background:#F1F8F3}.sg.rej{border-left-color:var(--red);background:#FCF3F2}.sg.rej p{color:var(--mu);text-decoration:line-through}.sg .rv{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-top:8px}.rbar{display:flex;gap:10px 14px;align-items:center;flex-wrap:wrap;border:1px solid var(--bd);border-radius:8px;padding:10px 14px;margin:14px 0}.rbar b{font-weight:600;font-size:14px}.rbar .trk{flex:1 1 160px;height:6px;border-radius:3px;background:var(--s2);overflow:hidden}.rbar .trk i{display:block;height:100%;background:var(--grn)}.btn.on{background:var(--tx);border-color:var(--tx);color:var(--bg)}
.pub{margin-top:12px;padding:10px 12px;background:var(--s1);border-radius:6px;font-size:13.5px}.pub .lb{display:block;font:600 11px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu);margin-bottom:4px}
.take{margin:16px 0 0;padding:16px 18px;background:var(--s1);border:1px solid var(--bd);border-radius:8px}.take ul{margin:6px 0 0;padding-left:18px;color:var(--body)}.take li{margin:4px 0}
.cl{display:none}
details.fold{margin-top:14px;border:1px solid var(--bd);border-radius:8px;padding:12px 16px}details.fold summary{cursor:pointer;font-weight:600}
.top{border-top:1px solid var(--bd);list-style:none;margin:14px 0 0;padding:0;counter-reset:n}.top li{counter-increment:n;display:grid;grid-template-columns:28px minmax(0,1fr);gap:4px 10px;padding:14px 0;border-bottom:1px solid var(--bd)}.top li::before{content:counter(n);font-weight:600;color:var(--act)}.top b{font-weight:600}.top p{grid-column:2;font-size:14px}.top .r{grid-column:2;font-size:12.5px;color:var(--mu)}
.lb{display:block;font:600 11px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu);margin-bottom:4px}.sg p{font-size:14px}
.links{display:flex;gap:6px 14px;flex-wrap:wrap;margin-top:8px;font-size:13px}
.empty{padding:28px 16px;text-align:center;color:var(--mu);border:1px dashed var(--bd);border-radius:8px;margin-top:16px}
.modal{position:fixed;inset:0;background:rgba(22,23,20,.5);display:flex;align-items:flex-start;justify-content:center;padding:10vh 16px;z-index:20;overflow-y:auto}.modal[hidden]{display:none}
.mbox{background:var(--bg);border-radius:8px;max-width:520px;width:100%;padding:24px;box-sizing:border-box}.mbox h3{font-size:18px;margin-bottom:8px}.mbox .act{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:20px}
.mbox pre{white-space:pre-wrap;background:var(--s1);border:1px solid var(--bd);border-radius:6px;padding:10px;font:13px/1.5 ui-monospace,Menlo,monospace;margin:12px 0 0}
@media(max-width:900px){.grid{display:block}.grid.hd{display:none}.row{border-bottom:6px solid var(--s1)}.row>div{border-left:0!important;border-bottom:1px solid var(--bd);padding:14px 16px}.row>div:last-child{border-bottom:0}.cl{display:block;font:600 11px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu);margin-bottom:8px}.list li{gap:4px 12px}.list li b{flex:1 1 60%}.list li .r{margin-left:0;flex-basis:100%}.hero{padding-top:24px;padding-bottom:16px}.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
.mbox.wide{max-width:780px}.vrow .rv{display:flex;gap:8px;justify-content:flex-end;flex-wrap:nowrap}.vrow>div:nth-child(2){min-width:0}.vrow .btn.sm{min-height:30px;padding:0 12px;white-space:nowrap}.vrow{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--bd)}.vlist .vrow:first-child{border-top:1px solid var(--bd);margin-top:12px}.vrow .tag{white-space:nowrap}.dadd{color:var(--grn)}.ddel{color:var(--red)}.vtxt{max-height:46vh;overflow:auto;margin-top:12px;padding:10px 12px;background:var(--s1);border:1px solid var(--bd);border-radius:6px;font-size:13px;line-height:1.5}.vtxt p{margin:0 0 6px}
@media print{nav,.tools,.msg,.modal,.rv,.rbar .btn{display:none!important}.dark{background:#fff;color:#161714;--tx:#161714;--body:#4A4B44;--bd:rgba(22,23,20,.14)}.row{break-inside:avoid}}
</style></head><body>
<div class="dark"><header class="wrap"><span class="logo" aria-label="Zime"><img src="https://zime.ai/landing-assets/zime-logo.svg" alt="Zime" height="28" style="height:28px;width:auto;display:block" onerror="this.replaceWith(document.createTextNode('Zime'))"></span>
<div class="tools"><button class="btn" id="b-refresh">Refresh</button><button class="btn" id="b-hist">Version history</button><button class="btn" id="b-pub">Publish to Zime</button><button class="btn pri" id="b-export">Export</button></div></header>
<div class="hero wrap"><p class="eyebrow" id="eyebrow"></p><h1 id="h1"></h1><p id="lede"></p><div class="facts" id="facts"></div><p class="msg" id="msg" role="status"></p></div></div>
<nav class="dark" aria-label="Sections"><div class="wrap" id="nav"></div></nav>
<main class="wrap" id="main"></main>
<div class="modal" id="modal" hidden role="dialog" aria-modal="true" aria-labelledby="mh"><div class="mbox" id="mbox"></div></div>
<script>
const EMB = __DATA__;
/* Version history. Every build is saved in this page's own database (versions and vdata). Nothing is stored in Zime. */
const VCHUNK = 100000;
async function vLoad(db) { const snap = await db.collection('versions').orderBy('n').get(); if (snap.metadata && snap.metadata.fromCache) throw new Error('cache'); return snap.docs.map((x) => x.data()); }
async function vData(db, v) { let s = ''; for (let i = 0; i < (v.parts || 0); i++) { const d = await db.doc('vdata/v' + v.n + '-' + i).get(); if (!d.exists) throw new Error('missing part ' + i); s += d.data().s; } return JSON.parse(s); }
async function vSave(db, n, data, summary, restored) {
  const s = JSON.stringify(data), parts = Math.max(1, Math.ceil(s.length / VCHUNK));
  for (let i = 0; i < parts; i++) await db.doc('vdata/v' + n + '-' + i).set({ s: s.slice(i * VCHUNK, (i + 1) * VCHUNK) });
  const rec = { n, build_id: data.build_id || '', at: new Date().toISOString(), summary, parts, size: s.length }; if (restored) rec.restored = true;
  await db.doc('versions/v' + n).set(rec); return rec;
}
async function pick() {
  const none = { data: EMB, db: null, vers: [] };
  try {
    const c = window.claude; if (!(c && c.use)) return none; const db = await c.use('db'); if (!db) return none;
    let vers; try { vers = await vLoad(db); } catch (e) { return { data: EMB, db, vers: null }; }
    const last = vers[vers.length - 1];
    if (last && last.restored) { try { return { data: await vData(db, last), db, vers }; } catch (e) { /* show the build in the page */ } }
    return { data: EMB, db, vers };
  } catch (e) { return none; }
}
const lineDiff = (a, b) => { const A = new Set(a), B = new Set(b); return { add: b.filter((x) => !A.has(x)), del: a.filter((x) => !B.has(x)) }; };
function start(P, vdb, vers) {
let VERS = vers || [];
const $ = (s) => document.querySelector(s);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined && x !== null) e.textContent = x; return e; };
let tab = 'overview', dl = null;
const SRC = { doc: 'Your document', calls: 'Calls', web: 'Public web' };
const FLAG = { confirmed: 'Confirmed by calls', missing: 'Missing from document', contradicted: 'Calls disagree', unused: 'Not heard on calls' };
const FLAG_HEAD = { missing: 'Add: calls show it, the document does not', contradicted: 'Change: calls disagree with the document', unused: 'Review: in the document, not heard on calls' };
const withDoc = P.mode === 'document';
const COLS = ['Playbook line', 'What buyers said', 'How our reps answered', withDoc ? 'What to do, and what to change' : 'What to do'];
const lab = (c, i) => { c.prepend(el('span', 'cl', COLS[i])); return c; };
const fmt = (d) => { const x = new Date(d + 'T00:00:00Z'); return isNaN(x) ? String(d || '') : x.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' }); };
const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
const safe = (u) => /^https:\/\//.test(u || '');
const short = (n) => String(n || '').replace(/^\s*\d+\s*[.):-]\s*/, '').replace(/\s*\(.*\)\s*$/, '').trim() || String(n || '');
const allRows = () => P.sections.flatMap((s) => s.rows.map((r) => ({ s, r })));
const changes = () => allRows().filter((x) => x.r.flag && x.r.flag !== 'confirmed');
/* Review: approve or reject each "What to do" and each add or change line. Saved with the page when it has a database, else kept in this browser. */
const KINDS = ['play', 'suggestion'], items = [], state = {}; let only = false;
const SKEY = 'pp-review:' + P.company + ':' + P.product.name + ':' + P.builtAt;
let saved = {}; try { saved = JSON.parse(localStorage.getItem(SKEY) || '{}') || {}; } catch (e) { saved = {}; }
P.sections.forEach((s) => s.rows.forEach((r, i) => { r._k = s.key + ':' + i; KINDS.forEach((k) => { if (!r[k]) return; const id = r._k + ':' + k, base = 'pending'; items.push({ id, r, s, k, base }); state[id] = saved[id] || base; }); }));
const isPending = (id) => state[id] === 'pending';
const rowPending = (r) => KINDS.some((k) => r[k] && isPending(r._k + ':' + k));
let rdb = null; const dkey = (id) => 'reviews/' + id.replace(/[^A-Za-z0-9_-]/g, '_');
function keep() { try { localStorage.setItem(SKEY, JSON.stringify(state)); } catch (e) { /* kept for this visit only */ } }
function setState(ids, to) {
  ids.forEach((id) => { state[id] = to; }); keep(); render();
  if (!rdb) return;
  Promise.all(ids.map((id) => { const d = rdb.doc(dkey(id)); return to === 'pending' ? d.delete() : d.set({ id, state: to, at: Date.now() }); }))
    .catch(() => say('Your choice is kept in this browser only. Saving for everyone needs edit access to this page.', 'err'));
}
function sgBox(r, k, label, cls) {
  const id = r._k + ':' + k, s = state[id], g = el('div', cls + (s === 'approved' ? ' ok' : s === 'rejected' ? ' rej' : '')), a = el('div', 'rv');
  g.append(el('span', 'lb', label), el('p', '', r[k]));
  const mk = (t, to) => { const b = el('button', 'btn sm', t); b.onclick = () => setState([id], to); return b; };
  if (s === 'pending') a.append(mk('Approve', 'approved'), mk('Reject', 'rejected')); else a.append(el('span', 'tag ' + (s === 'approved' ? 'confirmed' : 'contradicted'), s === 'approved' ? 'Approved' : 'Rejected'), mk('Undo', 'pending'));
  g.append(a); return g;
}
function reviewBar(list, scope) {
  if (!list.length) return null; const done = list.filter((x) => !isPending(x.id)).length, open = list.filter((x) => isPending(x.id)), d = el('div', 'rbar'), tr = el('div', 'trk'), i = el('i');
  i.style.width = Math.round(done / list.length * 100) + '%'; tr.append(i); d.append(el('b', '', done + ' of ' + list.length + ' reviewed' + (scope ? ' ' + scope : '')), tr);
  const f = el('button', 'btn sm' + (only ? ' on' : ''), only ? 'Showing: needs review' : 'Show only needs review'); f.onclick = () => { only = !only; render(); }; d.append(f);
  if (open.length) { const ap = el('button', 'btn sm', 'Approve all ' + open.length); ap.onclick = () => setState(open.map((x) => x.id), 'approved'); d.append(ap); }
  return d;
}
function say(t, kind) { const m = $('#msg'); m.textContent = t || ''; m.className = 'msg' + (kind ? ' ' + kind : ''); }
function quote(x) {
  const f = el('figure', 'q'); f.append(el('p', '', x.quote)); const by = el('div', 'by');
  if (x.outcome) by.append(el('span', 'tag ' + x.outcome, x.outcome));
  by.append(el('span', '', [x.who, x.deal, x.stage && !P.stage ? short(x.stage) + ' stage' : '', x.date ? fmt(x.date) : ''].filter(Boolean).join(' · ')));
  if (safe(x.url)) { const a = el('a', '', 'Open call'); a.href = x.url; a.target = '_blank'; a.rel = 'noopener'; by.append(a); }
  f.append(by); return f;
}
function quotes(list, none) { const c = el('div'); if (!list || !list.length) { c.append(el('span', 'na', none || 'N/A')); return c; } list.forEach((x) => c.append(quote(x))); return c; }
function links(r) { const l = (r.links || []).filter((x) => safe(x.url)); if (!l.length) return null; const d = el('div', 'links'); l.forEach((x) => { const a = el('a', '', x.label || x.url.replace(/^https:\/\//, '').split('/')[0]); a.href = x.url; a.target = '_blank'; a.rel = 'noopener'; d.append(a); }); return d; }
function rowEl(r) {
  const e = el('div', 'grid row'), c1 = el('div'), tags = el('div', 'tags');
  tags.append(el('span', 'tag src', SRC[r.origin] || r.origin)); if (r.flag) tags.append(el('span', 'tag ' + r.flag, FLAG[r.flag]));
  c1.append(tags, el('p', 'ft', r.title)); if (r.docLine) c1.append(el('p', 'txt', r.docLine)); if (r.text && r.origin !== 'web') c1.append(el('p', 'txt', r.text)); if (typeof r.deals === 'number') c1.append(el('p', 'note', 'Heard on ' + plural(r.deals, 'deal')));
  e.append(c1);
  if (r.origin === 'web') { const w = el('div', 'wide'); w.append(el('p', 'txt', r.text || '')); const l = links(r); if (l) w.append(l); if (r.play) { const g = sgBox(r, 'play', 'What to do', 'sg play'); g.style.marginTop = '12px'; w.append(g); } e.append(w); return e; }
  if (!(r.buyers || []).length && !(r.reps || []).length && !r.buyerNote && !r.repNote) { const w = el('div', 'wide'); w.append(el('span', 'na', r.flag === 'unused' ? 'Not heard on the calls read.' : 'No call evidence.')); [['play', 'What to do', 'sg play'], ['suggestion', 'Suggested', 'sg']].forEach((x) => { if (r[x[0]]) { const g = sgBox(r, x[0], x[1], x[2]); g.style.marginTop = '12px'; w.append(g); } }); e.append(w); return e; }
  const b = quotes(r.buyers, 'No buyer quote found on these calls.'), p = quotes(r.reps, 'No rep reply found on these calls.'), s = el('div');
  if (r.buyerNote) { if (!(r.buyers || []).length) b.textContent = ''; b.prepend(el('p', 'txt', r.buyerNote)); }
  if (r.repNote) { if (!(r.reps || []).length) p.textContent = ''; p.prepend(el('p', 'txt', r.repNote)); }
  if (r.publicNote) { const pn = el('div', 'pub'); pn.append(el('span', 'lb', 'Public pages say'), el('p', '', r.publicNote)); const l2 = links(r); if (l2) pn.append(l2); c1.append(pn); } else { const l = links(r); if (l) b.append(l); }
  if (r.play) s.append(sgBox(r, 'play', 'What to do', 'sg play'));
  if (r.suggestion) s.append(sgBox(r, 'suggestion', r.flag === 'missing' ? 'Add to playbook' : r.flag === 'contradicted' ? 'Change in playbook' : 'Suggested', 'sg'));
  if (!r.play && !r.suggestion) s.append(el('span', 'na', r.flag === 'confirmed' ? 'Keep as is. Calls confirm this line.' : 'N/A'));
  e.append(lab(b, 1), lab(p, 2), lab(s, 3)); return e;
}
function table(rows) {
  const blk = el('div', 'blk'), hd = el('div', 'grid hd');
  COLS.forEach((x) => hd.append(el('span', '', x)));
  const list = only ? rows.filter(rowPending) : rows; if (!list.length) return el('div', 'empty', 'Nothing left to review here.');
  blk.append(hd); list.forEach((r) => blk.append(rowEl(r))); return blk;
}
function takeBox(s) { if (!(s.takeaways || []).length) return null; const d = el('div', 'take'); d.append(el('span', 'lb', 'Key points')); const ul = el('ul'); s.takeaways.forEach((x) => ul.append(el('li', '', x))); d.append(ul); return d; }
function sectionView(s) {
  const f = document.createDocumentFragment(); f.append(el('h2', '', s.tab || s.title));
  const tk = takeBox(s); if (tk) f.append(tk);
  const rb = reviewBar(items.filter((x) => x.s === s), 'in this section'); if (rb) f.append(rb);
  if (s.rows.length) f.append(table(s.rows)); else f.append(el('div', 'empty', s.emptyNote || 'No evidence found for this section.'));
  return f;
}
function overview() {
  const f = document.createDocumentFragment(), t = el('div', 'tiles'), d = P.deals || {};
  [[(P.stage && P.stage.name ? 'Deals with calls at this stage' : 'Deals with this product'), (d.won || 0) + (d.lost || 0) + (d.open || 0)], ['Won', d.won], ['Lost', d.lost], ['Calls read', P.calls]].forEach((x) => { const b = el('div', 'tile'); b.append(el('span', 'k', x[0]), el('span', 'v', String(x[1] == null ? 'N/A' : x[1]))); t.append(b); });
  f.append(t);
  const rb = reviewBar(items, ''); if (rb) { f.append(rb); const pd = items.filter((x) => isPending(x.id)); if (only && pd.length) { const bySec = P.sections.map((s) => [s, pd.filter((x) => x.s === s).length]).filter((x) => x[1]); const ul0 = el('ul', 'list'); bySec.forEach((x) => { const li = el('li'), a = el('a', '', x[0].title), b = el('b'); a.href = '#' + x[0].key; b.append(a); li.append(b, el('span', '', x[1] + ' to review')); ul0.append(li); }); f.append(ul0); } }
  const n = { doc: 0, calls: 0, web: 0 }; allRows().forEach((x) => { n[x.r.origin] = (n[x.r.origin] || 0) + 1; }); const tot = n.doc + n.calls + n.web || 1;
  const mix = el('div', 'mix'); const tr = el('div', 'track'), lg = el('div', 'lg');
  ['doc', 'calls', 'web'].forEach((k) => { if (!n[k]) return; const i = el('i', k); i.style.width = (n[k] / tot * 100) + '%'; tr.append(i); lg.append(el('span', k, SRC[k] + ': ' + n[k] + ' (' + Math.round(n[k] / tot * 100) + '%)')); });
  mix.append(tr, lg); f.append(mix);
  const bb = briefBox(); if (bb) { f.append(el('h2', '', 'The ' + (P.stage.label || short(P.stage.name)) + ' stage in short')); f.append(bb); }
  const ab = P.product.about, ch = changes();
  if (P.summary || (ab && ab.text)) { f.append(el('h2', '', 'Summary')); if (P.summary) f.append(el('p', '', P.summary)); if (ab && ab.text) { const d = el('div', 'take'); d.append(el('p', '', ab.text)); const l = links(ab); if (l) d.append(l); f.append(d); } }
  if (ch.length) { const p = el('p', 'note'); p.style.margin = '16px 0 0'; const a = el('a', '', plural(ch.length, 'line') + ' to add or change'); a.href = '#changes'; p.append(a); f.append(p); }
  const top = allRows().filter((x) => x.r.play && typeof x.r.deals === 'number').sort((a, b) => b.r.deals - a.r.deals).slice(0, 5);
  if (top.length) { f.append(el('h2', '', 'Top plays')); const ol = el('ol', 'top'); top.forEach((x) => { const li = el('li'), a = el('a', '', x.r.title), b = el('b'); a.href = '#' + x.s.key; b.append(a); li.append(b, el('p', '', x.r.play), el('span', 'r', (x.s.tab || x.s.title) + ' · heard on ' + plural(x.r.deals, 'deal'))); ol.append(li); }); f.append(ol); }
  return f;
}
const rowStages = (r) => [...new Set((r.buyers || []).concat(r.reps || []).map((q) => q.stage).filter(Boolean))];
function byStage() { if (P.stage || !(P.stages || []).length) return []; return P.stages.map((n) => ({ n, rows: allRows().filter((x) => rowStages(x.r).includes(n)) })).filter((g) => g.rows.length); }
function stagesView() {
  const f = document.createDocumentFragment(); f.append(el('h2', '', 'By stage'));
  byStage().forEach((g) => { const h = el('h3', '', short(g.n) + ' · ' + plural(g.rows.length, 'line')); h.style.margin = '28px 0 0'; f.append(h); const ol = el('ol', 'top'); g.rows.forEach((x) => { const li = el('li'), a = el('a', '', x.r.title), b = el('b'); a.href = '#' + x.s.key; b.append(a); li.append(b); if (x.r.play) li.append(el('p', '', x.r.play)); li.append(el('span', 'r', x.s.tab || x.s.title)); ol.append(li); }); f.append(ol); });
  return f;
}
function briefBox() {
  const b = P.stage && P.stage.brief; if (!b) return null; const d = el('div', 'take');
  const add = (k, v) => { if (!v || (Array.isArray(v) && !v.length)) return; d.append(el('span', 'lb', k)); if (Array.isArray(v)) { const ul = el('ul'); v.forEach((x) => ul.append(el('li', '', x))); ul.style.marginBottom = '12px'; d.append(ul); } else { const p = el('p', '', v); p.style.marginBottom = '12px'; d.append(p); } };
  add('Goal of this stage', b.goal); add('Who joins from the buyer', b.joins); add('What must be true to move on', b.exit); add('Next step to ask for', b.nextStep); return d;
}
function changesView() {
  const f = document.createDocumentFragment(); f.append(el('h2', '', 'What to add or change'));
  const rbc = reviewBar(items.filter((x) => x.r.flag && x.r.flag !== 'confirmed'), 'on flagged lines'); if (rbc) f.append(rbc);
  ['missing', 'contradicted', 'unused'].forEach((k) => { const rows = changes().filter((x) => x.r.flag === k); if (!rows.length) return; const h = el('h3', '', FLAG_HEAD[k] + ' (' + rows.length + ')'); h.style.marginTop = '28px'; f.append(h); f.append(table(rows.map((x) => x.r))); });
  return f;
}
function sources() {
  const f = document.createDocumentFragment(); f.append(el('h2', '', 'Where each line comes from'));
  const ul = el('ul', 'list'), add = (k, t, r) => { const li = el('li'); li.append(el('b', '', k), el('span', '', t)); if (r) li.append(el('span', 'r', r)); ul.append(li); };
  if (P.stage) add('Deal stage', 'Only calls held while the deal was in this stage, as named in your CRM.', P.stage.name);
  if (!withDoc) add('Structure', 'No document was given, so the default playbook sections were used.', '');
  if (withDoc) add(SRC.doc, 'Lines copied word for word from the document you gave.', P.document && P.document.name);
  add(SRC.calls, 'What buyers and reps said on recorded calls where this product came up, from Zime.', P.range ? 'Deals ' + fmt(P.range.from) + ' to ' + fmt(P.range.to) : '');
  add(SRC.web, 'Public pages, each with its link.', 'Read ' + fmt(P.builtAt)); f.append(ul);
  if ((P.asked || []).length) { const dt = el('details', 'fold'), sm = el('summary', '', plural(P.asked.length, 'question') + ' asked to Ask Zime'); dt.append(sm); const q = el('ul', 'list'); P.asked.forEach((a) => { const li = el('li'); li.append(el('span', '', a)); q.append(li); }); dt.append(q); f.append(dt); }
  const l = []; allRows().forEach((x) => (x.r.links || []).forEach((y) => { if (safe(y.url) && !l.some((z) => z.url === y.url)) l.push(y); }));
  if (l.length) { f.append(el('h2', '', 'Public pages linked')); const q = el('ul', 'list'); l.forEach((y) => { const li = el('li'), a = el('a', '', y.label || y.url); a.href = y.url; a.target = '_blank'; a.rel = 'noopener'; li.append(a, el('span', 'r', y.url.replace(/^https:\/\//, '').split('/')[0])); q.append(li); }); f.append(q); }
  if ((P.checks || []).length) { f.append(el('h2', '', 'Check before reps use this')); const q = el('ul', 'list'); P.checks.forEach((c) => { const li = el('li'); li.append(el('span', '', c)); q.append(li); }); f.append(q); }
  return f;
}
function head() {
  const ST = P.stage && (P.stage.label || short(P.stage.name)); document.title = P.product.name + (ST ? ' ' + ST : '') + ' playbook';
  $('#eyebrow').textContent = withDoc ? 'Your playbook, checked against Zime calls and public pages' : 'Built from Zime calls and public pages';
  $('#h1').textContent = (ST || 'Product') + ' playbook'; $('#lede').hidden = true;
  const fx = $('#facts'); fx.textContent = '';
  ['Product: ' + P.product.name, P.range ? 'Deals ' + fmt(P.range.from) + ' to ' + fmt(P.range.to) : '', withDoc && P.document ? 'Document: ' + P.document.name : '', 'Built ' + fmt(P.builtAt)].filter(Boolean).forEach((t) => fx.append(el('span', '', t)));
}
function render() {
  head(); const nav = $('#nav'); nav.textContent = '';
  const tabs = [['overview', 'Overview', null]].concat(P.sections.map((s) => [s.key, s.tab || s.title, s.rows.length]));
  if (byStage().length) tabs.push(['stages', 'By stage', null]);
  if (changes().length) tabs.push(['changes', 'Add or change', changes().length]); tabs.push(['sources', 'Sources', null]);
  if (!tabs.some((t) => t[0] === tab)) tab = 'overview';
  tabs.forEach((t) => { const a = el('a', '', t[1]); a.href = '#' + t[0]; if (t[0] === tab) a.setAttribute('aria-current', 'page'); if (t[2] !== null) a.append(el('span', 'n', String(t[2]))); nav.append(a); });
  const m = $('#main'); m.textContent = '';
  m.append(tab === 'overview' ? overview() : tab === 'sources' ? sources() : tab === 'changes' ? changesView() : tab === 'stages' ? stagesView() : sectionView(P.sections.find((s) => s.key === tab)));
}
function route() { const h = (location.hash || '').slice(1); if (h) tab = h; render(); const hr = document.querySelector('.hero'); const top = hr ? hr.getBoundingClientRect().bottom + window.scrollY : 0; if (window.scrollY > top) window.scrollTo(0, top); }
window.addEventListener('hashchange', route);
function modal(build) { const m = $('#modal'), b = $('#mbox'); b.textContent = ''; b.className = 'mbox'; build(b); m.hidden = false; const f = b.querySelector('button'); if (f) f.focus(); }
function closeModal() { $('#modal').hidden = true; }
$('#modal').onclick = (e) => { if (e.target === $('#modal')) closeModal(); };
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });
/* Export: a text PDF and a CSV of every line, made in the page. */
function csv() {
  const q = (v) => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"', j = (l) => (l || []).map((x) => x.quote + ' (' + [x.who, x.deal, x.outcome].filter(Boolean).join(', ') + ')').join(' | ');
  const L = [['Section', 'Source', 'Check', 'Line', 'Document text', 'Detail', 'Deals', 'What buyers said', 'How reps answered', 'What to do', 'What to do review', 'Add or change', 'Add or change review', 'Links'].map(q).join(',')];
  allRows().forEach(({ s, r }) => L.push([s.title, SRC[r.origin], r.flag ? FLAG[r.flag] : '', r.title, r.docLine, r.text, r.deals, [r.buyerNote, j(r.buyers)].filter(Boolean).join(' | '), [r.repNote, j(r.reps)].filter(Boolean).join(' | '), r.play, r.play ? state[r._k + ':play'] : '', r.suggestion, r.suggestion ? state[r._k + ':suggestion'] : '', (r.links || []).map((x) => x.url).join(' ')].map(q).join(',')));
  return L.join('\r\n');
}
function pdfLines() {
  const L = [], add = (t, o) => L.push(Object.assign({ t: String(t == null ? '' : t), s: 10, b: false, i: 0 }, o || {}));
  add(P.company + ': ' + P.product.name + stageName() + ' playbook', { s: 18, b: true }); add((P.range ? 'Deals ' + fmt(P.range.from) + ' to ' + fmt(P.range.to) + ' · ' : '') + 'built ' + fmt(P.builtAt), { s: 9 }); if (P.summary) add(P.summary, { gap: 6 });
  P.sections.forEach((s) => { add(s.title, { s: 14, b: true, gap: 14 }); (s.takeaways || []).forEach((x) => add('- ' + x, { i: 8 }));
    s.rows.forEach((r) => { add(r.title + '  [' + SRC[r.origin] + (r.flag ? ', ' + FLAG[r.flag] : '') + ']', { b: true, i: 8, gap: 5 }); if (r.docLine) add(r.docLine, { i: 8 }); if (r.text) add(r.text, { i: 8 });
      (r.buyers || []).forEach((x) => add('Buyer: ' + x.quote + ' (' + [x.who, x.deal, x.outcome].filter(Boolean).join(', ') + ')', { i: 18, s: 9 }));
      (r.reps || []).forEach((x) => add('Rep: ' + x.quote + ' (' + [x.who, x.deal, x.outcome].filter(Boolean).join(', ') + ')', { i: 18, s: 9 }));
      if (r.repNote) add('Reps: ' + r.repNote, { i: 18, s: 9 }); const st = (k) => (state[r._k + ':' + k] === 'pending' ? '' : ' [' + state[r._k + ':' + k] + ']'); if (r.play) add('What to do' + st('play') + ': ' + r.play, { i: 18 }); if (r.suggestion) add('Add or change' + st('suggestion') + ': ' + r.suggestion, { i: 18 }); (r.links || []).forEach((x) => add(x.url, { i: 18, s: 8 })); }); });
  return L;
}
function makePdf() {
  const W = 595, H = 842, M = 48, pages = []; let ops = [], y = H - M;
  const esc = (t) => t.replace(/[\u2018\u2019]/g, "'").replace(/[\u201C\u201D]/g, '"').replace(/[\u2013\u2014]/g, '-').replace(/\u2026/g, '...').replace(/[^\x20-\x7E\xA0-\xFF]/g, '?').replace(/([\\()])/g, '\\$1');
  pdfLines().forEach((l) => { const lead = l.s * 1.35, max = Math.max(10, Math.floor((W - 2 * M - l.i) / (l.s * (l.b ? 0.56 : 0.5)))), out = []; let cur = '';
    l.t.split(/\s+/).forEach((w) => { while (w.length > max) { if (cur) { out.push(cur); cur = ''; } out.push(w.slice(0, max)); w = w.slice(max); } if (cur && (cur + ' ' + w).length > max) { out.push(cur); cur = w; } else cur = cur ? cur + ' ' + w : w; });
    out.push(cur); if (l.gap) y -= l.gap;
    out.forEach((t) => { if (y - lead < M) { pages.push(ops); ops = []; y = H - M; } y -= lead; if (t) ops.push('0.1 0.1 0.1 rg BT /' + (l.b ? 'F2' : 'F1') + ' ' + l.s + ' Tf 1 0 0 1 ' + (M + l.i) + ' ' + y.toFixed(1) + ' Tm (' + esc(t) + ') Tj ET'); }); });
  pages.push(ops); const objs = [], kids = [];
  objs[0] = '<< /Type /Catalog /Pages 2 0 R >>'; objs[2] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>'; objs[3] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>';
  pages.forEach((p, i) => { const pn = 5 + i * 2, cn = pn + 1; kids.push(pn + ' 0 R'); p.push('0.45 0.45 0.45 rg BT /F1 8 Tf 1 0 0 1 ' + (W - M - 50) + ' 24 Tm (Page ' + (i + 1) + ' of ' + pages.length + ') Tj ET'); const s = p.join('\n');
    objs[pn - 1] = '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ' + W + ' ' + H + '] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents ' + cn + ' 0 R >>'; objs[cn - 1] = '<< /Length ' + s.length + ' >>\nstream\n' + s + '\nendstream'; });
  objs[1] = '<< /Type /Pages /Kids [' + kids.join(' ') + '] /Count ' + pages.length + ' >>';
  let out = '%PDF-1.4\n'; const off = []; objs.forEach((o, i) => { off[i] = out.length; out += (i + 1) + ' 0 obj\n' + o + '\nendobj\n'; });
  const x = out.length; out += 'xref\n0 ' + (objs.length + 1) + '\n0000000000 65535 f \n' + off.map((n) => String(n).padStart(10, '0') + ' 00000 n \n').join('') + 'trailer\n<< /Size ' + (objs.length + 1) + ' /Root 1 0 R >>\nstartxref\n' + x + '\n%%EOF';
  const bytes = new Uint8Array(out.length); for (let i = 0; i < out.length; i++) bytes[i] = out.charCodeAt(i) & 255; return bytes;
}
const stageName = () => { const s = P.stage && (P.stage.label || short(P.stage.name)); return s ? ' ' + s : ''; };
const fileBase = () => (P.company + ' ' + P.product.name + stageName() + ' playbook').replace(/[^A-Za-z0-9 ._-]/g, '');
async function save(name, data, type) {
  if (!dl) { say('Export is not available in this view. Ask Claude to export the playbook, or open the page from its own link and try again.', 'err'); return; }
  try { await dl.save({ filename: name, data: new Blob([data], { type }) }); say('Saved ' + name + '.', 'ok'); } catch (e) { say('The file was not saved. If you declined the save, press Export again.', 'err'); }
}
function exportOpen() {
  modal((b) => { const h = el('h3', '', 'Export this playbook'); h.id = 'mh'; b.append(h, el('p', '', 'A PDF of every section, or a spreadsheet with one line per row.'));
    const a = el('div', 'act'), p = el('button', 'btn pri', 'PDF'), c = el('button', 'btn', 'Spreadsheet (CSV)'), x = el('button', 'btn', 'Close');
    p.onclick = () => { closeModal(); let bytes; try { bytes = makePdf(); } catch (e) { say('The PDF could not be made. Export the spreadsheet instead.', 'err'); return; } save(fileBase() + '.pdf', bytes, 'application/pdf'); };
    c.onclick = () => { closeModal(); save(fileBase() + '.csv', csv(), 'text/csv'); }; x.onclick = closeModal; a.append(p, c, x); b.append(a); });
}
$('#b-export').onclick = exportOpen;
/* Refresh: reads the Zime call list for calls since this build. It changes nothing and costs no credits. A rebuild runs in the Claude chat. */
let mcp = null;
const sinceDay = () => String(P.builtAt || '').slice(0, 10);
async function refreshOpen() {
  const since = sinceDay(), what = P.product.name + stageName() + ' playbook';
  const cmd = 'Refresh my ' + what + '. Read only calls since ' + since + ', keep my approvals, update this playbook and say what changed.';
  modal((b) => {
    const h = el('h3', '', 'Refresh this playbook'); h.id = 'mh'; b.append(h, el('p', '', 'Checks Zime for recorded calls since this build (' + since + '). It reads the call list only. It does not change this page and costs no credits.'));
    const out = el('div'); out.style.marginTop = '12px'; b.append(out);
    const box = el('div'); box.style.marginTop = '16px';
    box.append(el('p', '', 'A rebuild runs in your Claude chat, because it reads transcripts and asks Zime. Paste this there. Your approvals stay and the page says what changed.'), el('pre', '', cmd));
    const a = el('div', 'act'), cp = el('button', 'btn pri', 'Copy rebuild command'), x = el('button', 'btn', 'Close');
    cp.onclick = () => { try { navigator.clipboard.writeText(cmd).then(() => { cp.textContent = 'Copied'; }, () => { cp.textContent = 'Select the text and copy it'; }); } catch (e) { cp.textContent = 'Select the text and copy it'; } };
    x.onclick = closeModal; a.append(cp, x); box.append(a); b.append(box);
    if (!mcp) { out.append(el('p', '', 'Zime is not connected in this view, so new calls cannot be checked here. Allow the Zime connector and open Refresh again, or paste the command in Claude.')); return; }
    out.append(el('p', '', 'Checking...'));
    mcp.callTool('Zime', 'list_meetings', { list: true, recorded: true, query: P.product.name, limit: 100, start_date: since, end_date: new Date().toISOString().slice(0, 10) }, { cache: false, signal: AbortSignal.timeout(100000) }).then((r) => {
      let items = []; try { const j = JSON.parse(typeof r.payload === 'string' ? r.payload : JSON.stringify(r.payload)); items = j.items || []; } catch (e) { items = []; }
      out.textContent = '';
      if (!items.length) { out.append(el('p', '', 'No new recorded calls match ' + P.product.name + ' since ' + since + '. This playbook is current.')); return; }
      out.append(el('p', '', items.length + ' recorded call' + (items.length === 1 ? '' : 's') + ' since ' + since + ' match "' + P.product.name + '" by title or deal. This matches titles only, so a rebuild finds the real mentions.'));
      items.slice(0, 8).forEach((c) => out.append(el('p', '', [c.title, (c.start_time || c.date || '').slice(0, 10), c.deal_name].filter(Boolean).join(' · '))));
    }, (e) => { out.textContent = ''; out.append(el('p', '', 'Could not check Zime (' + ((e && (e.code || e.message)) || 'error') + '). Try again, or paste the command in Claude.')); });
  });
}
$('#b-refresh').onclick = refreshOpen;
/* Version history: list, view, compare and restore. */
function verLines(d) {
  const L = [], st = d.stage && (d.stage.label || d.stage.name); L.push(d.company + ': ' + d.product.name + (st ? ' ' + short(st) : '') + ' playbook'); if (d.summary) L.push(d.summary);
  (d.sections || []).forEach((s) => { L.push('## ' + s.title); (s.takeaways || []).forEach((x) => L.push('- ' + x));
    (s.rows || []).forEach((r) => { L.push('### ' + r.title); if (r.docLine) L.push('Document: ' + r.docLine); if (r.text) L.push(r.text);
      (r.buyers || []).forEach((x) => L.push('Buyer: ' + x.quote + ' (' + [x.who, x.deal, x.outcome].filter(Boolean).join(', ') + ')'));
      (r.reps || []).forEach((x) => L.push('Rep: ' + x.quote + ' (' + [x.who, x.deal, x.outcome].filter(Boolean).join(', ') + ')'));
      if (r.repNote) L.push('Reps: ' + r.repNote); if (r.play) L.push('What to do: ' + r.play); if (r.suggestion) L.push('Add or change: ' + r.suggestion); }); });
  return L;
}
const vWhen = (v) => { const d = new Date(v.at); return isNaN(d) ? '' : d.toLocaleString('en-US', { month: 'short', day: 'numeric', year: 'numeric', hour: 'numeric', minute: '2-digit' }); };
async function registerBuild() {
  if (!vdb || vers === null || P !== EMB || !EMB.build_id) return;
  try { if (VERS.some((v) => v.build_id === EMB.build_id)) return; const n = (VERS.length ? VERS[VERS.length - 1].n : 0) + 1; VERS.push(await vSave(vdb, n, EMB, EMB.change_summary || (n === 1 ? 'First build' : 'Rebuilt'), false)); } catch (e) { /* only editors can save a version */ }
}
function histOpen() {
  modal((b) => {
    b.classList.add('wide'); const h = el('h3', '', 'Version history'); h.id = 'mh'; b.append(h);
    if (!vdb || vers === null) { b.append(el('p', '', 'Version history needs the page database. Open this page from its own link in Claude and try again.')); const x = el('button', 'btn', 'Close'); x.onclick = closeModal; b.append(x); return; }
    if (!VERS.length) { b.append(el('p', '', 'No versions saved yet. The first one is saved when the playbook is published, or when an editor opens this page.')); const x = el('button', 'btn', 'Close'); x.onclick = closeModal; b.append(x); return; }
    b.append(el('p', '', 'Every build of this playbook is kept here, in this page. Nothing is stored in Zime.'));
    const list = el('div', 'vlist'), box = el('div'); box.style.marginTop = '14px';
    const busy = (t) => { box.textContent = ''; box.append(el('p', '', t)); };
    VERS.slice().reverse().forEach((v, i) => {
      const row = el('div', 'vrow'); row.append(el('span', 'tag' + (i === 0 ? ' confirmed' : ''), 'v' + v.n));
      const m = el('div'); m.append(el('div', '', v.summary || ''), el('div', 'by', vWhen(v) + (i === 0 ? ' · current' : ''))); row.append(m);
      const act = el('div', 'rv'), view = el('button', 'btn sm', 'View');
      view.onclick = async () => { busy('Loading...'); try { const d = await vData(vdb, v); box.textContent = ''; const w = el('div', 'vtxt'); verLines(d).forEach((l) => w.append(el('p', '', l))); box.append(el('b', '', 'Version ' + v.n), w); } catch (e) { busy('Could not load this version.'); } };
      act.append(view);
      if (i < VERS.length - 1) { const prev = VERS[VERS.length - 2 - i], cmp = el('button', 'btn sm', 'Compare with v' + prev.n);
        cmp.onclick = async () => { busy('Loading...'); try { const [a, c] = await Promise.all([vData(vdb, prev), vData(vdb, v)]); const df = lineDiff(verLines(a), verLines(c)); box.textContent = '';
          box.append(el('b', '', 'Version ' + prev.n + ' to version ' + v.n + ': ' + df.add.length + ' lines added, ' + df.del.length + ' removed.')); const w = el('div', 'vtxt');
          df.add.slice(0, 60).forEach((l) => w.append(el('p', 'dadd', 'Added: ' + l.slice(0, 260)))); df.del.slice(0, 60).forEach((l) => w.append(el('p', 'ddel', 'Removed: ' + l.slice(0, 260))));
          if (!df.add.length && !df.del.length) w.append(el('p', '', 'No line changes between these versions.')); box.append(w); } catch (e) { busy('Could not compare these versions.'); } };
        act.append(cmp); }
      if (i > 0) { const rs = el('button', 'btn sm', 'Restore');
        rs.onclick = async () => { busy('Restoring...'); try { const d = await vData(vdb, v), n = VERS[VERS.length - 1].n + 1; await vSave(vdb, n, d, 'Restored from version ' + v.n, true); location.reload(); } catch (e) { busy('Could not restore. Only editors can restore a version.'); } };
        act.append(rs); }
      row.append(act); list.append(row);
    });
    const a = el('div', 'act'), x = el('button', 'btn', 'Close'); x.onclick = closeModal; a.append(x); b.append(list, box, a);
  });
}
$('#b-hist').onclick = histOpen;
/* Publish: saves the approved lines in Zime Documents as a PDF, replacing the earlier file. Company admins only; Zime decides. The first call only counts and writes nothing. */
const pubData = () => {
  const d = JSON.parse(JSON.stringify(P, (k, v) => (k === '_k' ? undefined : v)));
  d.sections.forEach((s, si) => s.rows.forEach((r, ri) => { const src = P.sections[si].rows[ri], dec = {}; KINDS.forEach((k) => { if (src[k]) dec[k] = state[src._k + ':' + k]; }); r.decisions = dec; }));
  return d;
};
const pubReason = (e) => {
  const raw = String((e && e.message) || e || ''); let j = null;
  try { j = JSON.parse(raw); } catch (x) { const i = raw.indexOf('{'); if (i >= 0) { try { j = JSON.parse(raw.slice(i)); } catch (y) { j = null; } } }
  const code = String((j && (j.error || j.code)) || (e && e.code) || '').toUpperCase(), msg = String((j && j.message) || raw), both = code + ' ' + msg;
  if (/no approved/i.test(msg)) return 'Nothing to publish yet. No line on this page is approved. Click Approve on the lines you want, or Approve all, then press Publish again.';
  if (/ADMIN_REQUIRED|FORBIDDEN/.test(code) || /admin/i.test(msg)) return "Ask your admin to publish this. You don't have admin rights.";
  if (/NOT_GRANTED/.test(code) || /not.granted|not allowed/i.test(msg)) return 'Zime access is off for this page. Allow the Zime connector, then publish again.';
  if (/session|sign.?in|unauthori/i.test(both)) return 'Zime could not tell who you are. Sign in to Zime in this Claude chat and try again.';
  if (/too.large|too big|payload/i.test(both)) return 'This page is too big to publish in one go.';
  if (/timeout|abort|timed out/i.test(both)) return 'Zime took too long to answer. Nothing was saved. Try again in a minute.';
  return 'Publish did not work and nothing was saved. Try again, or ask your admin.';
};
const zimeAnswer = (r) => {
  let j; try { j = JSON.parse(typeof r.payload === 'string' ? r.payload : JSON.stringify(r.payload)); } catch (e) { throw new Error('Zime sent an answer this page could not read.'); }
  if (j && j.error) throw new Error(j.message || 'Zime could not publish this.'); return (j && j.data) || j;
};
async function publishOpen() {
  await registerBuild();
  const last = VERS.length ? VERS[VERS.length - 1] : null, st = P.stage && P.stage.name ? (P.stage.label || short(P.stage.name)) : '';
  const args = { kind: 'playbook', key: st ? { name: P.product.name, stage: st } : { name: P.product.name }, title: P.product.name + stageName() + ' playbook', version: last ? last.n : 1, build_id: P.build_id || P.builtAt, built_at: P.builtAt, data: pubData() };
  const call = (more) => mcp.callTool('Zime', 'artifact_publish', Object.assign({}, args, more), { cache: false, signal: AbortSignal.timeout(120000) }).then(zimeAnswer);
  modal((b) => {
    const h = el('h3', '', 'Publish to Zime'); h.id = 'mh'; b.append(h, el('p', '', 'Saves this playbook in Zime Documents as a PDF. Only approved lines are published. Company admins only.'));
    const out = el('div'); out.style.marginTop = '12px'; b.append(out);
    const a = el('div', 'act'), go = el('button', 'btn pri', 'Publish'), x = el('button', 'btn', 'Close'); go.disabled = true; x.onclick = closeModal; a.append(go, x); b.append(a);
    const fail = (e) => { out.textContent = ''; out.append(el('p', '', pubReason(e))); };
    if (!mcp) { go.style.display = 'none'; out.append(el('p', '', 'Zime is not connected in this view. Allow the Zime connector and open Publish again.')); return; }
    out.append(el('p', '', 'Checking...'));
    call({}).then((j) => {
      const c = j.counts || {}; out.textContent = '';
      out.append(el('p', '', plural(c.approved || 0, 'approved line') + ' in ' + plural(c.rows || 0, 'row') + ' will be published. ' + (c.pending || 0) + ' pending and ' + (c.rejected || 0) + ' rejected will not be. ' + (j.replaces_earlier_file ? 'This replaces the earlier file for this playbook.' : 'This is the first file for this playbook.')));
      go.disabled = false;
      go.onclick = () => { go.disabled = true; out.textContent = ''; out.append(el('p', '', 'Publishing...')); call({ confirm: true }).then((r) => { out.textContent = ''; out.append(el('p', '', (r.status === 'unchanged' ? 'Already up to date in Zime Documents: ' : r.status === 'replaced' ? 'Replaced in Zime Documents: ' : 'Saved in Zime Documents: ') + r.file_name)); go.style.display = 'none'; }, (e) => { fail(e); go.disabled = false; }); };
    }, (e) => { go.style.display = 'none'; fail(e); });
  });
}
$('#b-pub').onclick = publishOpen;

(async () => { try { const c = window.claude; if (c && c.use) dl = await c.use('downloads'); } catch (e) { dl = null; } try { const c = window.claude; if (c && c.use) mcp = await c.use('mcp'); } catch (e) { mcp = null; } })();
/* Reviews saved with the page: everyone who opens it sees the same choices. Without the page database the choices stay in this browser. */
(async () => {
  try {
    const c = window.claude; if (!(c && c.use)) return; const db = await c.use('db'); if (!db) return;
    const known = new Set(items.map((x) => x.id));
    db.collection('reviews').onSnapshot((snap) => {
      if (snap.metadata && snap.metadata.fromCache) return;
      const next = {}; snap.docs.forEach((d) => { const v = d.data() || {}; if (known.has(v.id) && (v.state === 'approved' || v.state === 'rejected')) next[v.id] = v.state; });
      let changed = false; items.forEach((x) => { const to = next[x.id] || x.base; if (state[x.id] !== to) { state[x.id] = to; changed = true; } });
      rdb = db; keep(); if (changed) render();
    }, () => { rdb = null; });
  } catch (e) { rdb = null; }
})();
route();
registerBuild();
}
Promise.race([pick(), new Promise((r) => setTimeout(() => r({ data: EMB, db: null, vers: null }), 3500))]).then((p) => start(p.data, p.db, p.vers));
</script>
</body></html>

```
