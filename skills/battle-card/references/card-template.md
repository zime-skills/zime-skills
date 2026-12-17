# Battle card page template

The literal HTML of the battle card page. It holds two placeholder tokens, each appearing exactly once: `BATTLE_CARD_TITLE` and `__CARD__`. Do not edit anything inside the fenced block below; copy it exactly when building a page.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BATTLE_CARD_TITLE</title>
<meta name="claude:search" content="A competitor battle card built from closed won and lost deals and call transcripts. Shows deal counts, what customers say, how reps respond and suggested changes, with approve and reject buttons. Laid out as a table with a section list on the left, like a sales battle card or competitive analysis sheet.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
:root{--bg:#f9fafb;--ink:#333;--body:#4b5563;--muted:#6b7280;--line:#e5e7eb;--line2:#f3f4f6;--grid:#d1d5db;--teal:#459493;--teal-d:#397978;--orange:#fe7f50;--orange-bg:#fff7ed;--orange-fg:#c2410c;--win:#15803d;--win-bg:#dcfce7;--won:#22c55e;--loss:#b91c1c;--loss-bg:#fef2f2;--lost:#ef4444;--warn:#a16207;--partial:#e8a100;--r:8px}
:root{color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:var(--ink);font:14px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-wrap:anywhere}
button{font:inherit;cursor:pointer}
main{min-width:0}main.wrap{padding-top:32px;padding-bottom:96px}
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}@media(max-width:700px){.wrap{padding:0 18px}}
.dk{background:#161714;color:#fff;font-family:"Instrument Sans",Inter,system-ui,sans-serif}
.dk header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding-top:22px;padding-bottom:4px}.dk .logo svg{height:28px;width:auto;display:block}
.dk .tools{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.dk .btn{background:transparent;border:1px solid rgba(255,255,255,.18);color:#fff;border-radius:6px;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:36px;padding:0 16px;font-size:14px;font-weight:500;line-height:1;white-space:nowrap}.dk .btn:hover{background:#252622}
.dk .btn.pri{background:#fff;border-color:#fff;color:#161714}.dk .btn.pri:hover{background:#eee}.dk .btn[disabled]{opacity:.5}
.dk .hero{padding-top:40px;padding-bottom:32px}.dk .eyebrow{display:flex;gap:12px;align-items:flex-start;text-transform:uppercase;letter-spacing:.04em;font-size:13px;font-weight:600;margin:0 0 16px;color:#fff}
.dk .eyebrow::before,#rail a[aria-current=page]::before{content:"";width:8px;height:8px;background:var(--orange);display:inline-block;flex:none}.eyebrow::before{margin-top:.42em}
.dk h1{margin:0;font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1.1;letter-spacing:-.03em}
.dk #sub{margin:14px 0 0;max-width:80ch;font-size:15.5px;line-height:1.55;color:#C3C6BB}
.dk .stp{background:transparent;border:1px solid rgba(255,255,255,.3);color:#fff;vertical-align:middle;font-family:Inter,sans-serif}.dk .stp.published{border-color:#4ade80;color:#4ade80;background:transparent}
.navbar{position:sticky;top:0;border-top:1px solid rgba(255,255,255,.18);border-bottom:1px solid rgba(255,255,255,.18);z-index:5}
#rail{display:flex;gap:6px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}
#rail a{display:flex;gap:9px;align-items:center;flex:none;white-space:nowrap;text-decoration:none;padding:6px 12px;border-radius:6px;color:#C3C6BB;font-weight:500;font-size:14.5px;cursor:pointer}
#rail a:hover{color:#fff;background:transparent}#rail a[aria-current=page]{background:#fff;color:#161714}
@media(max-width:860px){#rail{flex-wrap:nowrap;overflow-x:auto}}
.top{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start;margin-bottom:16px}
.top h2{margin:0;font-size:22px}.top p{margin:2px 0 0;color:var(--muted);font-size:13px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;box-sizing:border-box;min-height:30px;border:1px solid var(--line);background:#fff;border-radius:6px;padding:0 12px;font-size:12.5px;line-height:1;white-space:nowrap;color:var(--ink)}
.btn:hover{background:var(--line2)}.btn.pri{background:var(--teal);border-color:var(--teal);color:#fff}.btn.pri:hover{background:var(--teal-d)}
.btn.sm{min-height:26px;padding:0 10px;font-size:12px}.btn.on{background:var(--teal);color:#fff;border-color:var(--teal)}.btn.no.on{background:var(--loss);border-color:var(--loss)}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-bottom:16px}
.stat{text-align:left;color:var(--ink);font:inherit;background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px;box-shadow:0 1px 2px rgba(0,0,0,.05)}
.stat.t{border-left:3px solid var(--orange)}.stat.w{border-left:3px solid var(--won)}.stat.l{border-left:3px solid var(--lost)}
.stat.on{outline:2px solid var(--teal)}.stat .k{display:block;font-size:12px;color:var(--body)}.stat .v{font-size:26px;font-weight:700;line-height:1.2}
.prog{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 20px;margin-bottom:32px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.prog .bar{flex:1;min-width:160px;height:6px;background:var(--line);border-radius:99px;overflow:hidden}.prog .bar i{display:block;height:100%;background:var(--teal)}
.sec{margin-bottom:32px}.sec>h3{font-size:20px;margin:0 0 16px;letter-spacing:-.01em}
.blk{background:#fff;border:1px solid var(--grid);border-radius:10px;margin-bottom:20px;overflow:hidden;box-shadow:0 1px 2px rgba(0,0,0,.05)}
.bh{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;padding:10px 20px;cursor:pointer;min-height:56px}.bh h4{margin:0;font-size:14px;flex:1 1 220px}.bh .cnt{font-size:12px;color:var(--muted)}
.chev{width:8px;height:8px;border-right:2px solid var(--muted);border-bottom:2px solid var(--muted);transform:rotate(45deg);transition:transform .15s}.blk.closed .chev{transform:rotate(-45deg)}.blk.closed .tbl{display:none}
.grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr)}
.hd{background:var(--bg);border-top:1px solid var(--grid);border-bottom:1px solid var(--grid)}.hd span{padding:12px 20px;font-size:12px;font-weight:600;color:#111827}.hd span+span{border-left:1px solid var(--grid)}
.row{border-bottom:1px solid var(--grid)}.row:last-child{border-bottom:0}.row>div{padding:18px 20px;min-width:0}
.row .c1{grid-column:1;grid-row:1/3}.row .c4{grid-column:4;grid-row:1/3}.row .w2{grid-column:2;grid-row:1}.row .w3{grid-column:3;grid-row:1}.row .l2{grid-column:2;grid-row:2}.row .l3{grid-column:3;grid-row:2}
.row .na{grid-column:2/4;grid-row:1/3}.row>.na.all{grid-column:2/5}
.row>.w2,.row>.w3,.row>.l2,.row>.l3,.row>.c4,.row>.na{border-left:1px solid var(--grid)}.row:not(.onlyl):not(.onlyw) .l2,.row:not(.onlyl):not(.onlyw) .l3{border-top:1px solid var(--grid)}.row.onlyw .w2,.row.onlyw .w3,.row.onlyl .l2,.row.onlyl .l3{grid-row:1/3}
.ft{margin:0 0 4px;font-size:13.5px;font-weight:600;color:#111827}.fsub{margin:0 0 4px;font-size:12.5px;color:var(--muted)}.lh{display:block;font-size:11px;font-weight:700;margin:0 0 6px}.lh.w{color:var(--win)}.lh.l{color:var(--loss)}.lw+.lw{margin-top:12px;padding-top:12px;border-top:1px solid var(--grid)}.stp{display:inline-flex;align-items:center;height:22px;padding:0 9px;margin-left:10px;border-radius:99px;font-size:11.5px;font-weight:600;vertical-align:middle;background:var(--line2);color:var(--body)}.stp.published{background:var(--win-bg);color:var(--win)}.keep{background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:10px 12px;color:var(--muted);font-size:13px}.newb{display:inline-flex;align-items:center;height:20px;padding:0 9px;border-radius:99px;background:var(--orange-bg);color:var(--orange-fg);border:1px solid #fed7aa;font-size:11px;font-weight:700;margin-bottom:6px}
.ln b{font-weight:600}.ln{font-size:13px}
.pill{display:inline-flex;align-items:center;height:22px;padding:0 9px;border-radius:99px;font-size:11.5px;font-weight:600}.pill.won{background:var(--win-bg);color:var(--win)}.pill.open{background:var(--orange-bg);color:var(--orange-fg)}.pill.lost{background:var(--loss-bg);color:var(--loss)}
.dl{display:inline-flex;align-items:center;height:22px;padding:0 9px;border:1px solid var(--line);border-radius:6px;font-size:12px;color:var(--body);margin-left:6px}
.txt{margin:8px 0 0;font-size:13px;line-height:1.55;overflow-wrap:anywhere}.na{color:var(--muted);font-size:13px}
.more{border:0;background:none;color:#2563eb;padding:0;margin-top:4px;font-size:12px}
.fol{display:flex;align-items:center;gap:8px;margin:0 0 6px;padding:4px 10px;border:1px solid var(--line);border-left-width:3px;border-radius:6px;background:#fff;font-size:12px}
.fol b{margin-right:auto;font-weight:600}.fol.F{border-left-color:var(--won)}.fol.P{border-left-color:var(--partial)}.fol.N{border-left-color:var(--lost)}
.fol.F span{color:var(--win)}.fol.P span{color:var(--warn)}.fol.N span{color:var(--loss)}
.fol.zero{background:var(--bg);border-left-color:var(--line);color:var(--muted);opacity:.8}.fol.zero b,.fol.zero span{font-weight:400;color:var(--muted)}
.sg{background:#fff;border:1px solid var(--line);border-left:3px solid var(--teal);border-radius:6px;padding:10px 12px;margin:0 0 10px}
.sg.ok{border-left-color:var(--win);background:#f6fef8}.sg.rej{border-left-color:var(--muted);background:#fafafa;color:var(--muted)}
.lb{display:block;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--teal-d);margin-bottom:4px}
.sg p{margin:0;font-size:13px;line-height:1.55;overflow-wrap:anywhere}.sg .act{display:flex;gap:6px;margin-top:8px;align-items:center;flex-wrap:wrap}
.tag{font-size:11px;font-weight:600;padding:1px 8px;border-radius:99px;background:var(--line2);color:var(--muted)}.tag.approved{background:var(--win-bg);color:var(--win)}.tag.rejected{background:var(--loss-bg);color:var(--loss)}
.out{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;margin:12px 0 20px}.out pre{margin:8px 0}.out pre{white-space:pre-wrap;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:10px;font-size:12.5px;margin:8px 0}
.empty{padding:24px;text-align:center;color:var(--muted)}
.tools{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.btn[disabled]{opacity:.5;cursor:not-allowed}
.msg{margin:0 0 12px;font-size:12.5px;color:var(--muted);min-height:0}.msg:empty{display:none}.msg.ok{color:var(--win)}.msg.err{color:var(--loss)}
.panel{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;margin:0 0 20px}.panel h3{margin:0 0 6px;font-size:14px}.panel .na{margin:0 0 12px;font-size:13px;color:var(--body)}
.panel .row2{display:flex;gap:8px;flex-wrap:wrap}.panel table{width:100%;border-collapse:collapse;font-size:13px}.panel th{text-align:left;font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);padding:6px 8px;border-bottom:1px solid var(--line)}
.panel td{padding:8px;border-bottom:1px solid var(--grid);vertical-align:top}.panel td .btn{margin-right:6px}.panel .df{margin:10px 0 0;padding:10px 12px;background:var(--bg);border:1px solid var(--line);border-radius:6px;font-size:12.5px}.panel .df ul{margin:4px 0 8px;padding-left:18px}.panel .df li{margin:0 0 3px;overflow-wrap:anywhere}
.prof{background:#fff;border:1px solid var(--line);border-radius:10px;padding:20px 24px;margin:0 0 12px}.prof p{margin:0 0 10px;font-size:13.5px;line-height:1.6;color:var(--body)}
.facts{display:grid;grid-template-columns:140px 1fr;gap:6px 12px;font-size:13px;margin:0}.facts dt{color:var(--muted)}.facts dd{margin:0;overflow-wrap:anywhere}
.prof a{color:var(--teal-d)}.prof .lb{margin-top:14px}.news{margin:4px 0 8px;padding:0 0 0 18px;font-size:13px;line-height:1.6}.news span{color:var(--muted);margin-right:6px}
.pub{padding:16px 20px;border-bottom:1px solid var(--grid)}.pub:last-child{border-bottom:0}.pub h5{margin:0 0 6px;font-size:13.5px}
.pub p,.pub li{margin:0 0 4px;font-size:13px;line-height:1.55;overflow-wrap:anywhere}.pub ul{margin:0;padding-left:18px}
.rate{display:grid;grid-template-columns:1fr 1fr;gap:12px}.rate b{display:block;font-size:11px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
.src{display:flex;gap:6px 12px;flex-wrap:wrap;margin-top:6px;font-size:12px}.src a{color:var(--teal-d)}
@media print{#toast,#msg,#panel,.dk,.navbar,.tools,.prog,.out,.act,.mor,.chev{display:none!important}main{padding:0}.blk.closed .tbl{display:block!important}
.txt{display:block!important;overflow:visible!important}.blk,.prof,.pub,.row{break-inside:avoid}body{background:#fff}.sec[hidden],#ov[hidden]{display:block!important}}
@media(max-width:860px){.stats{grid-template-columns:1fr}
.grid{display:block}.grid.hd{display:none}.row>div[data-l]::before{content:attr(data-l);display:block;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}.row>div{border-left:0!important;border-top:0!important;border-bottom:1px solid var(--grid)}.row>div:last-child{border-bottom:0}main{padding:16px 0}}
</style>
</head>
<body>
<div class="dk">
<header class="wrap"><span class="logo" aria-label="Zime"><img src="https://zime.ai/landing-assets/zime-logo.svg" alt="Zime" height="28" style="height:28px;width:auto;display:block" onerror="this.replaceWith(document.createTextNode('Zime'))"></span>
<div class="tools"><button class="btn" id="b-refresh">Refresh</button><button class="btn" id="b-hist">Version history</button><button class="btn" id="pdf">Export PDF</button><button class="btn pri" id="b-publish">Publish</button></div></header>
<div class="hero wrap"><p class="eyebrow" id="eb">Battle card</p><h1 id="ttl"></h1><p id="sub"></p></div>
</div>
<nav class="dk navbar" aria-label="Sections"><div class="wrap" id="rail"></div></nav>
<main class="wrap">
<p class="msg" id="msg"></p>
<div class="panel" id="panel" hidden></div>
<div id="ov">
<div class="stats" id="stats"></div>
<div class="prog" id="prog"></div>
<div class="out" id="out" hidden></div>
</div>
<div id="secs"></div>
</main>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
<script>
// Replace the next line's object with the exact "data" of the battle_card_get answer. Change nothing else.
const CARD = __CARD__;
const D = CARD;
const $ = (s) => document.querySelector(s);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
const state = {}, closed = {}; let filter = 'all', side = null, tab = 'ov';
const comp = (D.competitor && D.competitor.name) || 'Competitor';
const sugs = [];
function derive() {
  sugs.length = 0; Object.keys(state).forEach((k) => { delete state[k]; });
  D.sections.forEach((s) => s.blocks.forEach((b) => b.rows.forEach((r) => (r.suggestions || []).forEach((g) => { sugs.push(g); state[g.id] = g.status || 'pending'; }))));
  withFile = D.sections.some((s) => s.blocks.some((b) => b.rows.some((r) => r.source === 'card')));
}
const pending = (g) => state[g.id] === 'pending';
function fmt(d) { try { return new Date(d).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }); } catch (e) { return ''; } }
const short = (D.competitor && D.competitor.short) || comp;
const me = ((D.companyName || 'us').trim().split(/\s+/)[0]) || 'us';
let withFile = false;
const lowerFirst = (v) => v.charAt(0).toLowerCase() + v.slice(1);
const SIDE_TITLE = { won: 'Won deals', lost: 'Lost deals', open: 'Open deals' };
function sectionLabel(s) {
  switch (s.key) {
    case 'sw': return short + ' strengths and weaknesses';
    case 'obj': return 'Objections';
    case 'msg': return 'Messaging';
    case 'diff': return 'Differentiators and why ' + me;
    case 'feat': return 'Product issues and features';
    case 'analyst': return 'Analyst perspective';
    case 'cust': return 'Customer perspective';
    default: return s.title;
  }
}
function blockLabel(b) {
  const mine = withFile
    ? { strengths: 'Strengths in your battle card', weaknesses: 'Weaknesses in your battle card', strengths_new: 'Strengths to add to your battle card', weaknesses_new: 'Weaknesses to add to your battle card', objections: 'Objections in your battle card', objections_new: 'Objections to add to your battle card', cust_quotes: 'Customer quotes in your battle card' }
    : { strengths: short + ' strengths', weaknesses: short + ' weaknesses', strengths_new: short + ' strengths', weaknesses_new: short + ' weaknesses', objections: 'Objections', objections_new: 'Objections', cust_quotes: 'Customer quotes' };
  const rest = { offense: 'Messaging in offense', defense: 'Messaging in defense', diff: 'Where ' + me + ' differentiates', why: 'Why ' + me, issues: 'Product issues and features', analyst_reports: 'Analyst reports on ' + short, analyst_scores: 'Analyst scorecards', cust_ratings: 'Customer ratings', web_analyst: 'What analysts say about ' + short, web_ratings: 'Ratings on public review sites', web_reviews: 'What customers say in public reviews' };
  return mine[b.id] || rest[b.id] || b.title;
}
const isNewBlock = (b) => /_new$/.test(b.id || '') || /(not in|to add to) your battle card/i.test(b.title || '');
function colLabels(b, s, side) {
  const fresh = withFile ? 'New from your calls' : 'Found in calls';
  const tail = ['What customers say', 'How reps respond', 'What Zime suggests'];
  if (s.key === 'obj' && side) return [isNewBlock(b) ? fresh : 'In your battle card'].concat(tail);
  if (b.columnLabels && b.columnLabels.length === 4) return b.columnLabels;
  const noDoc = !b.rows.some((r) => r.source === 'card');
  let first = 'In your battle card';
  if (isNewBlock(b)) first = fresh; else if (noDoc && (s.key === 'analyst' || s.key === 'cust')) first = 'From public sources'; else if (noDoc) first = 'Found in calls';
  return [first].concat(tail);
}
const partOf = (g) => g.part || String(g.id).split(':').pop();
const STATE = { published: 'Published', draft: 'Draft', generating: 'Building', archived: 'Archived' };
function head() {
  $('#eb').textContent = 'Battle card \u00B7 ' + comp;
  $('#ttl').textContent = (D.companyName ? D.companyName + ' vs ' : 'Our company vs ') + comp;
  if (D.version && D.version.state) { const p = el('span', 'stp ' + D.version.state, STATE[D.version.state] || D.version.state); $('#ttl').append(p); }
  $('#sub').textContent = 'Version ' + ((D.version && D.version.number) || '') + ' (' + ((D.version && D.version.state) || 'draft') + ') · deals closed ' + fmt(D.closedDeals.closeFrom) + ' to ' + fmt(D.closedDeals.closeTo) + (D.closedDeals.products && D.closedDeals.products.length ? ' · Product: ' + D.closedDeals.products.join(', ') : '');
  if (D.closedDeals.basis === 'open') $('#sub').textContent += ' · Built from open early-stage deals: no closed deals with calls name this competitor. Not proof of what wins or loses';
  else if (!D.closedDeals.total) $('#sub').textContent += ' · Built from public sources only: no closed deals with calls name this competitor';
  document.title = ((D.companyName ? D.companyName + ' vs ' : 'Our company vs ') + comp) + ' battle card';
}
derive(); head();
function tiles() {
  const t = $('#stats'); t.textContent = '';
  (D.closedDeals.basis === 'open' ? [['t', 'Open early-stage deals', D.closedDeals.open, null]] : [['t', 'Total closed deals', D.closedDeals.total, null], ['w', 'Won', D.closedDeals.won, 'won'], ['l', 'Lost', D.closedDeals.lost, 'lost']]).forEach((x) => {
    const b = el('button', 'stat ' + x[0] + (side && side === x[3] ? ' on' : ''));
    b.append(el('span', 'k', x[1]), el('span', 'v', String(x[2])));
    b.title = x[3] ? 'Show only rows with ' + x[3] + ' deals. Click again to clear.' : 'Show all rows';
    b.onclick = () => { side = x[3] && side !== x[3] ? x[3] : null; render(); };
    t.append(b);
  });
}
function prog() {
  const n = sugs.length, done = sugs.filter((g) => !pending(g)).length, p = $('#prog'); p.textContent = '';
  const bar = el('div', 'bar'); const i = el('i'); i.style.width = (n ? Math.round(done / n * 100) : 0) + '%'; bar.append(i);
  p.append(el('b', '', done + ' of ' + n + ' suggestions reviewed'), bar);
  [['needs', 'Needs review (' + (n - done) + ')'], ['all', 'All rows']].forEach((f) => { const b = el('button', 'btn sm' + (filter === (f[0] === 'needs' ? 'needs' : 'all') ? ' on' : ''), f[1]); b.onclick = () => { filter = f[0]; render(); }; p.append(b); });
}
function lead(line) { const m = /^([^:]{2,70}:)\s+([\s\S]*)$/.exec(line); const d = el('div', 'ln'); if (m) { d.append(el('b', '', m[1]), document.createTextNode(' ' + m[2])); } else d.textContent = line; return d; }
const expanded = {};
function clamp(text) { const w = el('div'); const p = el('p', 'txt', text); w.append(p); if (text.length > 260) { const set = (on) => { p.style.cssText = on ? '' : 'display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden'; m.textContent = on ? 'Show less' : 'Show more'; }; const m = el('button', 'more', 'Show more'); set(!!expanded[text]); m.onclick = () => { expanded[text] = !expanded[text]; set(expanded[text]); }; w.append(m); } return w; }
function who(r, k) { const x = r[k]; const c = el('div'); c.append(el('span', 'pill ' + k, k === 'won' ? 'Won' : k === 'lost' ? 'Lost' : 'Open')); c.append(el('span', 'dl', x.customerDeals + (x.customerDeals === 1 ? ' deal' : ' deals'))); c.append(clamp(x.customersSay || 'N/A')); return c; }
function reps(r, k) {
  const x = r[k], c = el('div'), f = x.followed || { followed: 0, partly: 0, notFollowed: 0 };
  [['F', 'Followed', f.followed], ['P', 'Partially followed', f.partly], ['N', 'Not followed', f.notFollowed]].forEach((y) => { const d = el('div', 'fol ' + y[0] + (y[2] ? '' : ' zero')); d.append(el('b', '', y[1]), el('span', '', y[2] + (y[2] === 1 ? ' deal' : ' deals'))); c.append(d); });
  c.append(clamp(x.repsRespond || 'N/A')); return c;
}
function suggest(g) {
  const s = state[g.id], b = el('div', 'sg' + (s === 'approved' ? ' ok' : s === 'rejected' ? ' rej' : ''));
  const part = partOf(g); b.append(el('span', 'lb', part === 'addWon' || part === 'addLost' ? 'Add to battle card' : g.action), el('p', '', g.text));
  const a = el('div', 'act');
  if (s !== 'pending') a.append(el('span', 'tag ' + s, s === 'approved' ? 'Approved' : 'Rejected'));
  const mk = (label, to, cls) => { const x = el('button', 'btn sm ' + (cls || ''), label); x.onclick = () => { state[g.id] = to; render(); }; return x; };
  if (s === 'pending') a.append(mk('Approve', 'approved'), mk('Reject', 'rejected', 'no')); else a.append(mk('Undo', 'pending'));
  b.append(a); return b;
}
function firstCell(r) {
  const c1 = el('div', 'c1');
  if (r.source === 'new' && !r.text) c1.append(el('span', 'newb', 'New'));
  if (r.title === undefined) { c1.append(lead(r.line || '')); return c1; }
  if (r.title) c1.append(el('h5', 'ft', r.title));
  if (r.sub) c1.append(el('p', 'fsub', r.sub));
  if (r.text) c1.append(clamp(r.text));
  return c1;
}
const WON_PARTS = ['addWon', 'add'], LOST_PARTS = ['addLost', 'add', 'ask'];
function sugList(r, only) {
  const l = r.suggestions || [];
  if (!only) return l;
  const ok = only === 'won' ? WON_PARTS : LOST_PARTS;
  return l.filter((g) => ok.indexOf(partOf(g)) >= 0);
}
function sugCell(r, only) {
  const c4 = el('div', 'c4'), l = sugList(r, only);
  if (!only && r.split) {
    [['Learning from wins', 'w', l.filter((g) => partOf(g) === 'addWon')], ['Learning from losses', 'l', l.filter((g) => partOf(g) === 'addLost' || partOf(g) === 'ask')]].forEach((x) => {
      const w = el('div', 'lw'); if (x[2].length) { w.append(el('span', 'lh ' + x[1], x[0])); x[2].forEach((g) => w.append(suggest(g))); } else w.append(el('span', 'na', 'N/A')); c4.append(w);
    });
    return c4;
  }
  if (l.length) l.forEach((g) => c4.append(suggest(g)));
  else if (r.keep && !only) { const k = el('div', 'keep'); k.append(el('span', 'lb', 'Keep as is'), el('p', '', 'No change suggested.')); c4.append(k); }
  else c4.append(el('span', 'na', 'N/A'));
  return c4;
}
function rowEl(r, only, labels) {
  const L = labels || [];
  const has = {}; ['won', 'lost', 'open'].forEach((k) => { has[k] = !!r[k] && (!only || only === k); });
  const e = el('div', 'grid row' + (!has.won && !has.open && has.lost ? ' onlyl' : '') + ((has.won || has.open) && !has.lost ? ' onlyw' : ''));
  const c1 = firstCell(r); c1.dataset.l = L[0] || ''; e.append(c1);
  const hasSug = sugList(r, only).length > 0 || (!!r.keep && !only);
  if (!has.won && !has.lost && !has.open) { const n = el('div', 'na' + (hasSug ? '' : ' all'), 'N/A'); n.dataset.l = (L[1] || '') + ' and ' + lowerFirst(L[2] || ''); e.append(n); if (!hasSug) return e; }
  ['won', 'lost', 'open'].forEach((k) => { if (!has[k]) return; const a = el('div', (k === 'lost' ? 'l2' : 'w2') + ' side'), b = el('div', (k === 'lost' ? 'l3' : 'w3') + ' side'); a.append(who(r, k)); b.append(reps(r, k)); a.dataset.l = L[1] || ''; b.dataset.l = L[2] || ''; e.append(a, b); });
  const c4 = sugCell(r, only); c4.dataset.l = L[3] || ''; e.append(c4);
  return e;
}
const webLink = (l) => { const a = el('a', '', l.title || l.url); if (/^https?:/i.test(l.url || '')) { a.href = l.url; a.target = '_blank'; a.rel = 'noopener noreferrer'; } return a; };
function srcLinks(links) { const s = el('div', 'src'); (links || []).forEach((l) => s.append(webLink(l))); return s; }
function pubEl(r) {
  const e = el('div', 'pub');
  if (r.title) e.append(el('h5', '', r.title));
  if (r.ratings) {
    const g = el('div', 'rate');
    [[me, r.ratings.ours], [short, r.ratings.theirs]].forEach((x) => { const c = el('div'); c.append(el('b', '', x[0])); if (x[1] && x[1].length) x[1].forEach((v) => c.append(el('p', '', v))); else c.append(el('span', 'na', 'N/A')); g.append(c); });
    e.append(g);
  }
  const lines = r.lines || [];
  if (lines.length === 1) e.append(el('p', '', lines[0])); else if (lines.length) { const u = el('ul'); lines.forEach((v) => u.append(el('li', '', v))); e.append(u); }
  if (r.links && r.links.length) e.append(srcLinks(r.links));
  return e;
}
function profileEl(p) {
  const sec = el('section', 'sec'); sec.id = 'about'; sec.append(el('h3', '', 'About ' + short));
  const c = el('div', 'prof');
  if (p.description) c.append(el('p', '', p.description));
  const facts = [['Headquarters', p.headquarters], ['CEO', p.ceo], ['Company size', p.size], ['Products', (p.products || []).join(', ')]].filter((x) => x[1]);
  if (facts.length || p.website) {
    const d = el('dl', 'facts'); facts.forEach((x) => d.append(el('dt', '', x[0]), el('dd', '', x[1])));
    if (p.website) { const dd = el('dd'); dd.append(webLink({ title: p.website, url: /^https?:/i.test(p.website) ? p.website : '' })); d.append(el('dt', '', 'Website'), dd); }
    c.append(d);
  }
  if (p.news && p.news.length) { const u = el('ul', 'news'); p.news.forEach((n) => { const li = el('li'); if (n.date) li.append(el('span', '', n.date)); li.append(document.createTextNode(n.text + ' ')); li.append(webLink({ title: n.domain || 'Source', url: n.url })); u.append(li); }); c.append(el('span', 'lb', 'Recent news'), u); }
  c.append(el('span', 'na', 'From public sources'));
  sec.append(c); return sec;
}
function show(r) {
  if (side && !r[side]) return false;
  if (filter === 'needs' && (r.lines || r.ratings || r.links)) return false;
  if (filter === 'needs' && !(r.suggestions || []).some(pending)) return false;
  return true;
}
function render() {
  tiles(); prog(); showDecisions();
  const host = $('#secs'), rail = $('#rail'); host.textContent = ''; rail.textContent = '';
  const ova = el('a', '', 'Overview'); ova.dataset.t = 'ov'; ova.onclick = () => setTab('ov'); rail.append(ova);
  let shown = 0;
  if (D.profile && !side && filter === 'all') { const sec = profileEl(D.profile); host.append(sec); shown += 1; }
  D.sections.forEach((s, si) => {
    const id = 's' + si, label = sectionLabel(s), sec = el('section', 'sec'); sec.id = id; sec.append(el('h3', '', label)); let any = false;
    const sides = s.key === 'obj' ? (D.closedDeals.basis === 'open' ? ['open'] : ['won', 'lost']) : [null];
    sides.forEach((sd) => s.blocks.forEach((b, bi) => {
      if (b.layout && sd && sd !== sides[0]) return;
      const base = sd && !b.layout ? b.rows.filter((r) => r.source === 'card' || r[sd]) : b.rows;
      const rows = base.filter(show); if (!rows.length) return; any = true; shown += rows.length;
      const key = id + ':' + (sd || 'all') + ':' + bi, blk = el('div', 'blk' + (closed[key] ? ' closed' : ''));
      const all = base.flatMap((r) => sugList(r, sd)), open = all.filter(pending), h = el('div', 'bh');
      h.append(el('h4', '', sd ? SIDE_TITLE[sd] + ': ' + lowerFirst(blockLabel(b)) : blockLabel(b)));
      if (all.length && !open.length) h.append(el('span', 'pill won', 'All ' + all.length + ' reviewed')); else if (all.length) h.append(el('span', 'cnt', (all.length - open.length) + ' of ' + all.length + ' reviewed')); else h.append(el('span', 'cnt'));
      if (open.length) { const ap = el('button', 'btn sm', 'Approve all'); ap.onclick = (ev) => { ev.stopPropagation(); open.forEach((g) => { state[g.id] = 'approved'; }); render(); }; h.append(ap); }
      h.append(el('span', 'chev')); h.onclick = () => { closed[key] = !closed[key]; blk.classList.toggle('closed'); };
      const t = el('div', 'tbl');
      if (b.layout) { rows.forEach((r) => t.append(pubEl(r))); blk.append(h, t); sec.append(blk); return; }
      const hd = el('div', 'grid hd');
      const labels = colLabels(b, s, sd); labels.forEach((x) => hd.append(el('span', '', x)));
      t.append(hd); rows.forEach((r) => t.append(rowEl(r, sd, labels))); blk.append(h, t); sec.append(blk);
    }));
    if (any) { host.append(sec); const a = el('a', '', label); a.dataset.t = id; a.onclick = () => setTab(id); rail.append(a); }
  });
  if (!shown) host.append(el('div', 'empty', 'No rows match. Clear the filter above.'));
  watch();
}
function watch() { applyTab(); }
function setTab(x) { tab = x; applyTab(); const nb = document.querySelector('.hero').getBoundingClientRect().bottom + window.scrollY; if (window.scrollY > nb) window.scrollTo(0, nb); }
function applyTab() {
  const ids = [...document.querySelectorAll('#secs .sec')].map((s) => s.id).filter((x) => x !== 'about');
  if (tab !== 'ov' && ids.indexOf(tab) < 0) tab = 'ov';
  $('#ov').hidden = tab !== 'ov';
  document.querySelectorAll('#secs .sec').forEach((s) => { s.hidden = s.id === 'about' ? tab !== 'ov' : s.id !== tab; });
  document.querySelectorAll('#rail a').forEach((a) => { if (a.dataset.t === tab) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
}
function decisions() {
  const ok = sugs.filter((g) => state[g.id] === 'approved' && g.status !== 'approved'), no = sugs.filter((g) => state[g.id] === 'rejected' && g.status !== 'rejected');
  return ok.length || no.length ? 'Approve these battle card suggestions: ' + (ok.map((g) => g.id).join(', ') || 'none') + '. Reject these: ' + (no.map((g) => g.id).join(', ') || 'none') + '.' : '';
}
function showDecisions() {
  const d = decisions(), out = $('#out'); if (!d) { out.hidden = true; out.textContent = ''; return; }
  const txt = d + ' Then read ' + cardRef + ' from Zime again and update this page.';
  out.hidden = false; out.textContent = ''; out.append(el('b', '', 'To save your decisions in Zime, paste this to Claude'), el('pre', '', txt));
  const c = el('button', 'btn sm', 'Copy'); c.onclick = () => { try { navigator.clipboard.writeText(txt).then(() => { c.textContent = 'Copied'; }, () => { c.textContent = 'Select the text and copy it'; }); } catch (e) { c.textContent = 'Select the text and copy it'; } }; out.append(c);
}
const cardRef = 'the ' + comp + ' battle card' + (D.competitor && D.competitor.entityId ? ' (competitor_id ' + D.competitor.entityId + ')' : '');
let DL = null;
const dlReady = (() => { try { return window.claude && window.claude.use ? window.claude.use('downloads').then((x) => { DL = x; return x; }, () => null) : Promise.resolve(null); } catch (e) { return Promise.resolve(null); } })();
const fileBase = () => ((D.companyName ? D.companyName + ' vs ' : '') + comp).replace(/[^\w]+/g, '-').replace(/^-+|-+$/g, '') + '-battle-card';
function note(head, txt) { let n = $('#toast'); if (!n) { n = el('div'); n.id = 'toast'; n.style.cssText = 'position:fixed;right:20px;bottom:20px;z-index:50;max-width:360px;background:#1f2937;color:#fff;padding:12px 16px;border-radius:8px;font-size:13px;line-height:1.45;box-shadow:0 6px 24px rgba(0,0,0,.18)'; document.body.append(n); } n.textContent = ''; n.append(el('b', '', head)); if (txt) { const s = el('div', '', txt); s.style.cssText = 'margin-top:4px;color:#d1d5db'; n.append(s); } n.hidden = false; clearTimeout(note.t); note.t = setTimeout(() => { n.hidden = true; }, 6000); }
async function saveFile(filename, data, mime) {
  const dl = DL || await Promise.race([dlReady, new Promise((r) => setTimeout(() => r(null), 1500))]);
  if (dl) {
    try { await dl.save({ filename: filename, data: data }); note('Saved ' + filename); }
    catch (e) { if (e && e.code === 'declined') return; note('Could not save ' + filename, 'Saving files is not available in this view.'); }
    return;
  }
  try { const a = el('a'); a.href = URL.createObjectURL(new Blob([data], { type: mime })); a.download = filename; document.body.append(a); a.click(); a.remove(); }
  catch (e) { note('Could not save ' + filename, 'Saving files is not available in this view.'); }
}
const pdfText = (v) => String(v === undefined || v === null ? '' : v).replace(/[‘’′]/g, "'").replace(/[“”″]/g, '"').replace(/[–—−]/g, '-').replace(/…/g, '...').replace(/™/g, '(TM)').replace(/[   ]/g, ' ').replace(/•/g, '-').replace(/[^\x09\x0A\x20-\x7E¡-ÿ]/g, '?');
function buildPdf() {
  const doc = new window.jspdf.jsPDF({ orientation: 'landscape', unit: 'pt', format: 'a4' });
  const W = doc.internal.pageSize.getWidth(), H = doc.internal.pageSize.getHeight(), M = 36, CW = W - 2 * M, TOP = 56, BOT = 44, PAD = 7;
  const INK = [31, 41, 55], BODY = [75, 85, 99], MUTED = [107, 114, 128], TEAL = [57, 121, 120], ORANGE = [254, 127, 80], LINE = [209, 213, 219], HEAD = [236, 242, 246], WIN = [21, 128, 61], WINBG = [220, 252, 231], LOSS = [185, 28, 28], LOSSBG = [254, 242, 242], DARK = [11, 19, 17], SOFT = [249, 250, 251], AMBER = [161, 98, 7];
  const title = (D.companyName ? D.companyName + ' vs ' : 'Our company vs ') + comp;
  let y = 0;
  const font = (p) => { doc.setFont('helvetica', p.b ? 'bold' : 'normal'); doc.setFontSize(p.s || 8.5); };
  const lh = (p) => (p.s || 8.5) * 1.38;
  const linesOf = (p, w) => { font(p); return doc.splitTextToSize(pdfText(p.t), w); };
  const measure = (parts, w) => parts.reduce((h, p) => h + (p.gap || 0) + linesOf(p, w).length * lh(p), 0);
  function draw(parts, x, y0, w) {
    let yy = y0;
    parts.forEach((p) => {
      yy += p.gap || 0; const ls = linesOf(p, w); doc.setTextColor.apply(doc, p.c || INK);
      ls.forEach((l) => { doc.text(l, x, yy, { baseline: 'top' }); if (p.url) doc.link(x, yy, doc.getTextWidth(l), lh(p), { url: p.url }); yy += lh(p); });
    });
    return yy;
  }
  const need = (h) => { if (y + h > H - BOT) { doc.addPage(); y = TOP; } };
  const block = (parts, x, w) => { const h = measure(parts, w); need(h); draw(parts, x, y, w); y += h; };
  const rich = (parts, extra) => Object.assign({ content: '', parts: parts.length ? parts : [{ t: 'N/A', c: MUTED }] }, extra || {});
  function table(head, widths, body, opt) {
    doc.autoTable(Object.assign({
      startY: y, margin: { left: M, right: M, top: TOP, bottom: BOT }, head: head ? [head] : undefined, body: body, theme: 'grid', rowPageBreak: 'avoid', tableWidth: CW,
      styles: { font: 'helvetica', fontSize: 8.5, cellPadding: PAD, textColor: INK, lineColor: LINE, lineWidth: 0.5, valign: 'top', overflow: 'linebreak' },
      headStyles: { fillColor: HEAD, textColor: INK, fontStyle: 'bold', fontSize: 8.5, lineColor: LINE, lineWidth: 0.5 },
      columnStyles: widths.reduce((o, w, i) => { o[i] = { cellWidth: w }; return o; }, {}),
      didParseCell: (d) => { const r = d.cell.raw; if (d.section !== 'body' || !r || !r.parts) return; d.cell.text = ['']; d.cell.styles.minCellHeight = measure(r.parts, widths[d.column.index] - 2 * PAD) + 2 * PAD; if (r.fill) d.cell.styles.fillColor = r.fill; },
      didDrawCell: (d) => { const r = d.cell.raw; if (d.section !== 'body' || !r || !r.parts) return; draw(r.parts, d.cell.x + PAD, d.cell.y + PAD, d.cell.width - 2 * PAD); },
    }, opt || {}));
    y = doc.lastAutoTable.finalY + 16;
  }
  // Cover band
  doc.setFillColor.apply(doc, DARK); doc.rect(0, 0, W, 104, 'F'); doc.setFillColor.apply(doc, ORANGE); doc.rect(0, 104, W, 3, 'F');
  doc.setFont('helvetica', 'bold'); doc.setFontSize(8.5); doc.setTextColor.apply(doc, ORANGE); doc.text('BATTLE CARD', M, 34, { charSpace: 1.6 });
  doc.setFontSize(24); doc.setTextColor(255, 255, 255); doc.text(pdfText(title), M, 64);
  const tw = doc.getTextWidth(pdfText(title)), st = STATE[(D.version && D.version.state) || 'draft'] || 'Draft';
  doc.setFontSize(8); const sw = doc.getTextWidth(st) + 14; doc.setFillColor(38, 52, 48); doc.roundedRect(M + tw + 12, 50, sw, 16, 8, 8, 'F'); doc.setTextColor(238, 245, 241); doc.text(st, M + tw + 19, 61);
  doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.setTextColor(180, 196, 188);
  doc.text(pdfText('Version ' + ((D.version && D.version.number) || '') + '  ·  Deals closed ' + fmt(D.closedDeals.closeFrom) + ' to ' + fmt(D.closedDeals.closeTo) + (D.closedDeals.products && D.closedDeals.products.length ? '  ·  Product: ' + D.closedDeals.products.join(', ') : '')), M, 84);
  doc.setFontSize(8.5); doc.text('Exported ' + fmt(new Date()), W - M, 34, { align: 'right' });
  // Count tiles
  y = 126;
  const tilesData = D.closedDeals.basis === 'open' ? [['Open early-stage deals', D.closedDeals.open, ORANGE]] : [['Total closed deals', D.closedDeals.total, ORANGE], ['Won', D.closedDeals.won, [34, 197, 94]], ['Lost', D.closedDeals.lost, [239, 68, 68]]];
  const gw = 12, tW = (CW - gw * (tilesData.length - 1)) / tilesData.length;
  tilesData.forEach((t, i) => {
    const x = M + i * (tW + gw);
    doc.setFillColor(255, 255, 255); doc.setDrawColor.apply(doc, LINE); doc.setLineWidth(0.6); doc.roundedRect(x, y, tW, 56, 6, 6, 'FD');
    doc.setFillColor.apply(doc, t[2]); doc.roundedRect(x, y, 4, 56, 2, 2, 'F');
    doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); doc.setTextColor.apply(doc, MUTED); doc.text(t[0], x + 16, y + 20);
    doc.setFont('helvetica', 'bold'); doc.setFontSize(20); doc.setTextColor.apply(doc, INK); doc.text(String(t[1] === undefined || t[1] === null ? 'N/A' : t[1]), x + 16, y + 44);
  });
  y += 56 + 12;
  const done = sugs.filter((g) => !pending(g)).length;
  doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); doc.setTextColor.apply(doc, MUTED);
  doc.text(sugs.length ? done + ' of ' + sugs.length + ' suggestions reviewed' : 'No suggestions on this card', M, y + 6); y += 26;
  let pendingSec = null;
  const rowH = (row, widths) => 2 * PAD + Math.max.apply(null, row.map((c, i) => (c && c.parts ? measure(c.parts, widths[i] - 2 * PAD) : 12)));
  const sectionHead = (label) => { pendingSec = label; };
  const drawSection = (label) => { doc.setFont('helvetica', 'bold'); doc.setFontSize(14); doc.setTextColor.apply(doc, INK); doc.text(pdfText(label), M, y + 12); doc.setFillColor.apply(doc, TEAL); doc.rect(M, y + 19, 28, 2, 'F'); y += 34; };
  const blockHead = (label, right, after) => { const sec = pendingSec; pendingSec = null; need((sec ? 34 : 0) + 18 + 28 + (after || 24)); if (sec) drawSection(sec); doc.setFont('helvetica', 'bold'); doc.setFontSize(10.5); doc.setTextColor.apply(doc, INK); doc.text(pdfText(label), M, y + 9); if (right) { doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor.apply(doc, MUTED); doc.text(right, W - M, y + 9, { align: 'right' }); } y += 18; };
  // About
  if (D.profile) {
    const p = D.profile; need(120); drawSection('About ' + short);
    if (p.description) { block([{ t: p.description, s: 9.5, c: BODY }], M, CW); y += 8; }
    const facts = [['Headquarters', p.headquarters], ['CEO', p.ceo], ['Company size', p.size], ['Products', (p.products || []).join(', ')], ['Website', p.website]].filter((x) => x[1]);
    if (facts.length) table(null, [110, CW - 110], facts.map((f) => [rich([{ t: f[0], c: MUTED }], { fill: SOFT }), rich([{ t: f[1], c: f[0] === 'Website' ? TEAL : INK, url: f[0] === 'Website' && /^https?:/i.test(f[1]) ? f[1] : (f[0] === 'Website' ? 'https://' + f[1] : undefined) }])]));
    if (p.news && p.news.length) {
      const nw = [80, CW - 80 - 130, 130], nb = p.news.map((n) => [rich([{ t: n.date || '', c: MUTED }]), rich([{ t: n.text, c: BODY }]), rich([{ t: n.domain || 'Source', c: TEAL, url: /^https?:/i.test(n.url || '') ? n.url : undefined }])]);
      blockHead('Recent news', '', rowH(nb[0], nw));
      table(['Date', 'What happened', 'Source'], nw, nb);
    }
    need(14); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor.apply(doc, MUTED); doc.text('From public sources', M, y); y += 18;
  }
  const sugParts = (r) => {
    const l = r.suggestions || [], out = [];
    l.forEach((g, i) => {
      const s = state[g.id], part = partOf(g);
      out.push({ t: (part === 'addWon' || part === 'addLost' ? 'Add to battle card' : g.action || 'Suggestion').toUpperCase(), b: 1, s: 6.8, c: TEAL, gap: i ? 8 : 0 }, { t: g.text, c: BODY, gap: 2 });
      if (s !== 'pending') out.push({ t: s === 'approved' ? 'Approved' : 'Rejected', b: 1, s: 7.5, c: s === 'approved' ? WIN : LOSS, gap: 2 });
    });
    if (!l.length && r.keep) out.push({ t: 'KEEP AS IS', b: 1, s: 6.8, c: TEAL }, { t: 'No change suggested.', c: BODY, gap: 2 });
    return out;
  };
  const lineParts = (r) => {
    const out = [];
    if (r.source === 'new' && !r.text) out.push({ t: 'NEW', b: 1, s: 6.8, c: [194, 65, 12] });
    if (r.title === undefined) { out.push({ t: r.line || '', b: 1, gap: out.length ? 3 : 0 }); return out; }
    if (r.title) out.push({ t: r.title, b: 1, s: 9, gap: out.length ? 3 : 0 });
    if (r.sub) out.push({ t: r.sub, c: MUTED, s: 8, gap: 3 });
    if (r.text) out.push({ t: r.text, c: BODY, gap: 3 });
    return out;
  };
  D.sections.forEach((s) => {
    const blocks = s.blocks.filter((b) => b.rows && b.rows.length); if (!blocks.length) return;
    sectionHead(sectionLabel(s));
    blocks.forEach((b) => {
      const all = b.rows.flatMap((r) => r.suggestions || []), rev = all.filter((g) => !pending(g)).length;
      const bh = (body, widths) => blockHead(blockLabel(b), all.length ? rev + ' of ' + all.length + ' reviewed' : '', rowH(body[0], widths));
      if (b.layout === 'ratings') {
        const rw = [170, 220, 220, CW - 610], rb = b.rows.map((r) => [rich([{ t: r.title || '', b: 1 }]), rich(((r.ratings && r.ratings.ours) || []).map((v) => ({ t: v, c: BODY }))), rich(((r.ratings && r.ratings.theirs) || []).map((v) => ({ t: v, c: BODY }))), rich((r.links || []).map((l, i) => ({ t: l.title || l.url, c: TEAL, gap: i ? 2 : 0, url: /^https?:/i.test(l.url || '') ? l.url : undefined })))]);
        bh(rb, rw); table(['Review site', me, short, 'Source'], rw, rb);
        return;
      }
      if (b.layout) {
        const pw = [CW - 150, 150], pb = b.rows.map((r) => [rich((r.title ? [{ t: r.title, b: 1, s: 9 }] : []).concat((r.lines || []).map((v, i) => ({ t: v, c: BODY, gap: i || r.title ? 3 : 0 })))), rich((r.links || []).map((l, i) => ({ t: l.title || l.url, c: TEAL, gap: i ? 2 : 0, url: /^https?:/i.test(l.url || '') ? l.url : undefined })))]);
        bh(pb, pw); table(['From public sources', 'Source'], pw, pb);
        return;
      }
      const labels = colLabels(b, s, null), widths = [168, 48, 192, 192, CW - 600], body = [];
      b.rows.forEach((r) => {
        const sides = ['won', 'lost', 'open'].filter((k) => r[k]), sug = sugParts(r);
        if (!sides.length) { body.push([rich(lineParts(r)), rich([]), rich([]), rich([]), rich(sug)]); return; }
        sides.forEach((k, i) => {
          const x = r[k], f = x.followed || { followed: 0, partly: 0, notFollowed: 0 }, col = k === 'lost' ? LOSS : k === 'won' ? WIN : AMBER;
          const n = x.customerDeals === undefined ? 0 : x.customerDeals;
          body.push([
            i ? { content: '' } : rich(lineParts(r)),
            rich([{ t: k === 'won' ? 'WON' : k === 'lost' ? 'LOST' : 'OPEN', b: 1, s: 7.5, c: col }, { t: n + (n === 1 ? ' deal' : ' deals'), s: 7.5, c: MUTED, gap: 2 }], { fill: k === 'lost' ? LOSSBG : k === 'won' ? WINBG : [255, 247, 237] }),
            rich([{ t: x.customersSay || 'N/A', c: x.customersSay ? BODY : MUTED }]),
            rich([{ t: 'Followed ' + (f.followed || 0) + '  ·  Partially ' + (f.partly || 0) + '  ·  Not followed ' + (f.notFollowed || 0), s: 7.2, c: MUTED }, { t: x.repsRespond || 'N/A', c: x.repsRespond ? BODY : MUTED, gap: 4 }]),
            i ? { content: '' } : rich(sug),
          ]);
        });
      });
      bh(body, widths); table([labels[0], 'Deals', labels[1], labels[2], labels[3]], widths, body);
    });
    y += 6;
  });
  // Running header and footer
  const pages = doc.internal.getNumberOfPages();
  for (let i = 1; i <= pages; i += 1) {
    doc.setPage(i); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor.apply(doc, MUTED); doc.setDrawColor.apply(doc, LINE); doc.setLineWidth(0.5);
    if (i > 1) { doc.setFont('helvetica', 'bold'); doc.setTextColor.apply(doc, INK); doc.text(pdfText(title), M, 30); doc.setFont('helvetica', 'normal'); doc.setTextColor.apply(doc, MUTED); doc.text('Battle card', W - M, 30, { align: 'right' }); doc.line(M, 38, W - M, 38); }
    doc.line(M, H - 30, W - M, H - 30);
    doc.text('Built from closed deals, call transcripts and public sources in Zime', M, H - 18); doc.text('Page ' + i + ' of ' + pages, W - M, H - 18, { align: 'right' });
  }
  return doc.output('arraybuffer');
}
/* Toolbar: Refresh, Version history, Publish. They talk to the viewer's own Zime connector. */
let mcp = null, busy = false, panelOpen = '';
const ZIME = 'Zime';
const day = (d) => String(d || '').slice(0, 10);
const say = (t, kind) => { const m = $('#msg'); m.textContent = t || ''; m.className = 'msg' + (kind ? ' ' + kind : ''); };
function setBusy(on) { busy = on; ['#b-refresh', '#b-hist', '#b-publish'].forEach((id) => { const b = $(id); if (b && mcp) b.disabled = on; }); }
function errText(e) {
  const c = (e && e.code) || 'upstream_error'; let m = (e && e.message) || '';
  const i = m.indexOf('{'); if (i >= 0) { try { const j = JSON.parse(m.slice(i)); m = j.message || m; } catch (x) { /* keep the text as it is */ } }
  if (/FORBIDDEN|ADMIN_REQUIRED|admin/i.test(m)) return "Ask your admin to publish this. You don't have admin rights.";
  if (/no approved/i.test(m)) return 'Nothing to publish yet. No line on this card is approved. Click Approve on the lines you want, then press Publish again.';
  return ({
    needs_reauth: 'Reconnect Zime in claude.ai Settings, Connectors, then try again.',
    server_not_connected: 'Zime is not connected for you. Check claude.ai Settings, Connectors.',
    selection_required: 'Pick which Zime connector to use when claude.ai asks, then try again.',
    approval_required: 'This needs your approval. Click again and allow it when claude.ai asks.',
    not_in_manifest: 'Zime is turned off for this page in your view.',
    blocked_by_policy: 'This Zime action is not available to you.',
    tool_error: 'Zime could not do that' + (m ? ': ' + m.slice(0, 200) : '.'),
    server_unavailable: 'Zime did not answer in time. Try again.',
    response_too_large: 'Zime sent more than this page can take.',
  })[c] || 'Something went wrong talking to Zime (' + c + ').';
}
function unwrap(r) {
  let p = r && r.payload;
  if (typeof p === 'string') { try { p = JSON.parse(p); } catch (e) { /* plain text */ } }
  if (p && typeof p === 'object' && p.status && p.status !== 'resolved' && p.data === undefined) throw { code: 'tool_error', message: p.message || p.status };
  return p && typeof p === 'object' && p.data !== undefined ? p.data : p;
}
const readInput = () => {
  const i = { competitor_id: D.competitor.entityId, start_date: day(D.closedDeals.closeFrom), end_date: day(D.closedDeals.closeTo) };
  if (D.closedDeals.products && D.closedDeals.products.length === 1) i.product = D.closedDeals.products[0];
  return i;
};
const btn = (t, cls, fn) => { const b = el('button', 'btn ' + (cls || ''), t); b.onclick = fn; return b; };
function panel(kind) {
  const p = $('#panel');
  if (panelOpen === kind) { closePanel(); return null; }
  panelOpen = kind; p.hidden = false; p.textContent = ''; return p;
}
function closePanel() { panelOpen = ''; $('#panel').hidden = true; }
function swap(d) {
  const keep = D.companyName;
  Object.keys(D).forEach((k) => { delete D[k]; }); Object.assign(D, d);
  delete D.present; delete D.dashboard_path; if (!D.companyName) D.companyName = keep;
  derive(); head(); render();
}
async function fetchCard(versionId, note) {
  if (!mcp || busy) return; setBusy(true); say('Loading from Zime...');
  try {
    const input = readInput(); if (versionId) input.version_id = versionId;
    const d = unwrap(await mcp.callTool(ZIME, 'battle_card_get', input, { cache: false }));
    if (!d || !d.sections) throw { code: 'tool_error', message: d && d.version === null ? 'No card has been built for this competitor.' : 'Zime sent no card.' };
    swap(d); closePanel();
    say(note || ('Loaded version ' + ((d.version && d.version.number) || '') + ' from Zime at ' + new Date().toLocaleTimeString() + '.'), 'ok');
  } catch (e) { say(errText(e), 'err'); }
  setBusy(false);
}
function refreshStart() {
  if (busy) return;
  const n = sugs.filter((g) => state[g.id] !== (g.status || 'pending')).length;
  if (!n) { closePanel(); fetchCard(null); return; }
  const p = panel('refresh'); if (!p) return;
  p.append(el('h3', '', 'Refresh and drop ' + n + (n === 1 ? ' decision?' : ' decisions?')), el('p', 'na', 'These decisions are on this page only. Zime does not have them yet, and a refresh replaces the page with what Zime has. Copy the line under the review counter first if you want to keep them.'));
  const row = el('div', 'row2'); row.append(btn('Refresh anyway', 'pri', () => fetchCard(null)), btn('Cancel', '', closePanel)); p.append(row);
}
async function publishStart() {
  if (busy) return;
  if (D.version && D.version.state === 'published') { say('Version ' + D.version.number + ' is already published. Reps see it now.', 'ok'); return; }
  setBusy(true); say('Checking the card with Zime...');
  try {
    const input = { competitor_id: D.competitor.entityId }; if (D.version && D.version.id) input.version_id = D.version.id;
    const pre = unwrap(await mcp.callTool(ZIME, 'battle_card_publish', input, { cache: false }));
    const p = panel('pub') || panel('pub'); setBusy(false); say('');
    p.append(el('h3', '', 'Publish this card to reps?'));
    const c = (pre && (pre.suggestions || pre.counts)) || pre || {};
    const line = ['approved', 'pending', 'rejected'].filter((k) => c[k] != null).map((k) => c[k] + ' ' + k).join(', ');
    const v = (D.version && D.version.number) || '';
    const local = sugs.filter((g) => state[g.id] !== (g.status || 'pending')).length;
    p.append(el('p', 'na', 'Version ' + v + (line ? ': ' + line + ' in Zime.' : '.') + ' Reps will see the card with the approved suggestions added. Pending and rejected ones are left out.' + (local ? ' ' + local + (local === 1 ? ' decision' : ' decisions') + ' on this page are not in Zime yet and will be left out. Save them first with the line under the review counter.' : '')));
    const row = el('div', 'row2'); row.append(btn('Publish to reps', 'pri', () => publishDo(input)), btn('Cancel', '', closePanel)); p.append(row);
  } catch (e) { setBusy(false); say(errText(e), 'err'); }
}
async function publishDo(input) {
  if (busy) return; setBusy(true); say('Publishing...');
  try {
    unwrap(await mcp.callTool(ZIME, 'battle_card_publish', Object.assign({}, input, { confirm: true }), { cache: false }));
    closePanel(); setBusy(false);
    await fetchCard(null, 'Published. Reps now see this card.');
  } catch (e) {
    setBusy(false);
    const unsure = e && (e.code === 'server_unavailable' || e.code === 'upstream_error');
    say(unsure ? 'Zime did not confirm. Click Refresh to see if the card was published before trying again.' : errText(e), 'err');
  }
}
const when = (d) => (d ? fmt(d) : 'not yet');
function diffView(d) {
  const w = el('div', 'df'), rows = (a) => { const ul = el('ul'); a.slice(0, 12).forEach((x) => ul.append(el('li', '', x))); if (a.length > 12) ul.append(el('li', '', '+ ' + (a.length - 12) + ' more')); return ul; };
  const add = (d.added || []).map((x) => x.title), rem = (d.removed || []).map((x) => x.title);
  const chg = (d.changed || []).map((x) => x.field + ': ' + String(x.before || '').slice(0, 80) + ' then ' + String(x.after || '').slice(0, 80));
  w.append(el('b', '', add.length + ' added, ' + rem.length + ' removed, ' + chg.length + ' changed, ' + (d.unchanged || 0) + ' unchanged'));
  [['Added', add], ['Removed', rem], ['Changed', chg]].forEach((x) => { if (x[1].length) { w.append(el('div', '', x[0])); w.append(rows(x[1])); } });
  return w;
}
async function histOpen() {
  if (busy) return;
  const p = panel('hist'); if (!p) return;
  p.append(el('h3', '', 'Version history'), el('p', 'na', 'Loading from Zime...'));
  setBusy(true);
  try {
    const d = unwrap(await mcp.callTool(ZIME, 'battle_card_versions', { competitor_id: D.competitor.entityId }, { cache: false }));
    const list = (d && d.versions) || []; p.textContent = ''; p.append(el('h3', '', 'Version history'));
    if (!list.length) { p.append(el('p', 'na', 'Zime has no versions for this competitor yet.')); setBusy(false); return; }
    const t = el('table'), hd = el('tr'); ['Version', 'State', 'Built', 'Published', ''].forEach((x) => hd.append(el('th', '', x))); t.append(hd);
    const out = el('div');
    list.forEach((v) => {
      const tr = el('tr'), now = D.version && D.version.id === v.version_id;
      tr.append(el('td', '', 'v' + v.number + (now ? ' (shown)' : '')), el('td', '', STATE[v.state] || v.state), el('td', '', when(v.built_at)), el('td', '', when(v.published_at)));
      const a = el('td');
      if (!now) a.append(btn('View', 'sm', () => fetchCard(v.version_id, 'Showing version ' + v.number + ' from Zime. Refresh to go back to the live card.')));
      a.append(btn('What changed', 'sm', async () => {
        if (busy) return; setBusy(true); out.textContent = ''; out.append(el('p', 'na', 'Comparing v' + v.number + '...'));
        try { const r = unwrap(await mcp.callTool(ZIME, 'battle_card_diff', { version_id: v.version_id }, { cache: false })); out.textContent = ''; out.append(el('p', 'na', 'Version ' + v.number + ' against the version it was made from:'), diffView(r)); }
        catch (e) { out.textContent = ''; out.append(el('p', 'na', errText(e))); }
        setBusy(false);
      }));
      tr.append(a); t.append(tr);
    });
    const close = el('div', 'row2'); close.append(btn('Close', '', closePanel)); p.append(t, out, close);
  } catch (e) { p.textContent = ''; p.append(el('h3', '', 'Version history'), el('p', 'na', errText(e))); }
  setBusy(false);
}
$('#b-refresh').onclick = refreshStart; $('#b-hist').onclick = histOpen; $('#b-publish').onclick = publishStart;
(async () => {
  try { mcp = window.claude && window.claude.use ? await window.claude.use('mcp') : null; } catch (e) { mcp = null; }
  const off = (why) => { ['#b-refresh', '#b-hist', '#b-publish'].forEach((id) => { const b = $(id); b.disabled = true; b.title = why; }); say(why + ' Export PDF still works.'); };
  if (!mcp) { off('Refresh, Version history and Publish need the Zime connector in your Claude.'); return; }
  try {
    if (typeof mcp.listTools === 'function') {
      const r = await mcp.listTools(ZIME), arr = Array.isArray(r) ? r : (r && (r.tools || r.payload)) || [];
      const names = arr.map((x) => (typeof x === 'string' ? x : x && x.name));
      if (names.length && names.indexOf('battle_card_versions') < 0) { const b = $('#b-hist'); b.disabled = true; b.title = 'Zime has not been updated with version history yet.'; }
    }
  } catch (e) { /* the buttons stay on and each call reports its own error */ }
})();
$('#pdf').onclick = async () => {
  if (!window.jspdf || !window.jspdf.jsPDF || !window.jspdf.jsPDF.API.autoTable) { note('PDF export is not ready', 'The PDF library did not load. Reload the page and try again.'); return; }
  const b = $('#pdf'); b.disabled = true; b.textContent = 'Building PDF';
  try { await saveFile(fileBase() + '.pdf', buildPdf(), 'application/pdf'); }
  catch (e) { note('Could not build the PDF', 'Reload the page and try again.'); }
  b.disabled = false; b.textContent = 'Export PDF';
};
render();
</script>
</body>
</html>

```
