# Learning path page template

The literal HTML of the onboarding hub / learning path page. It holds two placeholder tokens, each appearing exactly once: `__TITLE__` and `__DATA__`. Do not edit anything inside the fenced block below; copy it exactly when building a page.

```html
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A seller learning hub for deals where a competitor or product comes up, built from real call transcripts and closed deals: what buyers say, objection handling with verbatim quotes and links to call moments, a 30 day path, role plays, a quiz and a manager view. Onboarding hub layout: dark header and hero, white content, like a competitive enablement course.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
/* LOOK the onboarding hub: dark header and hero, white content, one square accent, 6px buttons, hairline rows.
   IDEA a course cut from real call tape: every lesson is a buyer's words and our reply. */
:root{color-scheme:light;--bg:#FFFFFF;--s1:#F6F4F0;--s2:#E7EBE5;--bd:rgba(22,23,20,.14);--tx:#161714;--body:#4A4B44;--mu:#6C6C66;--ac:#FE7F50;--act:#B8431A;--red:#B42318;--sans:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
.dark{color-scheme:dark;--bg:#161714;--s1:#252622;--bd:rgba(255,255,255,.18);--tx:#FFFFFF;--body:#C3C6BB;--mu:#C3C6BB;--act:#FE7F50;background:var(--bg);color:var(--tx)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--tx);font:400 16px/1.55 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip;overflow-wrap:anywhere}
.wrap{max-width:1160px;margin:0 auto;padding:0 32px}@media(max-width:700px){.wrap{padding:0 18px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
h1,h2,h3{font-weight:400;margin:0;text-wrap:balance}
h1{font-size:clamp(34px,4.6vw,56px);line-height:1.06;letter-spacing:-.035em}
h2{font-size:26px;letter-spacing:-.02em;margin:48px 0 12px}section>h2:first-child{margin-top:32px}h2+p,h2+p.note{font-size:16px;line-height:1.55;color:var(--body);margin:0 0 20px}h3{font-size:17px;font-weight:500}
p,li{color:var(--body)}p{max-width:68ch}.acc{color:var(--ac)}
.lab{display:block;font:600 12px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu)}.card .lab{margin:16px 0 4px}.card ul{margin:6px 0 16px}.note{font-size:14px;color:var(--mu)}
a{color:var(--tx);text-decoration:underline;text-underline-offset:3px}button,input,textarea{font:inherit;color:var(--tx)}
:focus-visible{outline:2px solid var(--ac);outline-offset:3px}
.btn{display:inline-flex;align-items:center;background:transparent;border:1px solid var(--tx);border-radius:6px;padding:9px 18px;cursor:pointer;font-weight:500}
.btn:hover{background:var(--s1)}.btn.pri{background:var(--tx);color:var(--bg)}.btn.pri:hover{opacity:.88}.btn:disabled{opacity:.45;cursor:default}
.chip{display:inline-block;padding:7px 14px;border-radius:6px;border:1px solid var(--bd);color:var(--body);font-size:14px}
.card{background:var(--s1);border:1px solid var(--bd);border-radius:8px;padding:22px;margin-bottom:14px}.card p{margin:8px 0}
.field{background:var(--s1);border:1px solid var(--bd);border-radius:6px;padding:9px 14px;width:100%;font-size:16px}.card .field{background:var(--bg)}
</style></head><body>

<style>
header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding-top:24px;padding-bottom:4px}header .logo svg{height:30px;width:auto;display:block}
.hero{padding-top:44px;padding-bottom:26px}.hero p{font-size:19px}
.eyebrow{display:flex;gap:12px;align-items:flex-start;text-transform:uppercase;letter-spacing:.04em;font-size:14px;font-weight:600;margin:0 0 18px;color:var(--tx)}
.eyebrow::before,nav a[aria-current=page]::before{content:"";width:8px;height:8px;background:var(--ac);display:inline-block;flex:none}.eyebrow::before{margin-top:.42em}
.facts{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px}.facts span{font-size:14px;color:var(--body);border:1px solid var(--bd);border-radius:6px;padding:6px 12px;white-space:nowrap}
nav{position:sticky;top:env(safe-area-inset-top,0);background:var(--bg);border-bottom:1px solid var(--bd);z-index:2}
nav .wrap{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px}
nav a{display:flex;gap:9px;align-items:center;flex:none;white-space:nowrap;text-decoration:none;padding:8px 14px;border-radius:6px;color:var(--body);font-weight:500}
nav a:hover{color:var(--tx)}nav a[aria-current=page]{background:#fff;color:#161714}
.tools{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.tools .btn,.mbox .btn{box-sizing:border-box;justify-content:center;min-height:36px;padding:0 16px;font-size:14px;line-height:1;white-space:nowrap}.tools .chip{display:inline-flex;align-items:center;box-sizing:border-box;min-height:36px;padding:0 14px;font-size:13px;line-height:1;white-space:nowrap}.mbox .btn.sm{min-height:30px;padding:0 12px;font-size:13px}
.modal{position:fixed;inset:0;background:rgba(22,23,20,.5);display:flex;align-items:flex-start;justify-content:center;padding:10vh 16px;z-index:20;overflow-y:auto}.modal[hidden]{display:none}
.mbox{background:var(--bg);color:var(--tx);border-radius:8px;max-width:560px;width:100%;padding:24px;box-sizing:border-box}.mbox h3{font-size:18px;margin:0 0 8px}.mbox p{margin:0 0 8px;font-size:15px;color:var(--body)}.mbox .act{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:20px}
.mbox pre{white-space:pre-wrap;background:var(--s1);border:1px solid var(--bd);border-radius:6px;padding:10px;font:13px/1.5 ui-monospace,Menlo,monospace;margin:12px 0 0}
.msg{font-size:14px;margin:8px 0 0;color:var(--body)}.msg:empty{display:none}.msg.err{color:var(--red)}
.mbox.wide{max-width:780px}.vrow .rv{display:flex;gap:8px;justify-content:flex-end;flex-wrap:nowrap}.vrow>div:nth-child(2){min-width:0}.vrow{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--bd)}.vlist .vrow:first-child{border-top:1px solid var(--bd);margin-top:12px}.vrow .tag{white-space:nowrap}.vrow .note{font-size:13px;color:var(--mu)}.dadd{color:#1F6B3A}.ddel{color:var(--red)}.vtxt{max-height:46vh;overflow:auto;margin-top:12px;padding:10px 12px;background:var(--s1);border:1px solid var(--bd);border-radius:6px;font-size:13px;line-height:1.5}.vtxt p{margin:0 0 6px;font-size:13px}.btn.sm{justify-content:center;min-height:30px;padding:0 12px;font-size:12.5px}
@media print{.tools,.modal{display:none!important}}
</style>
<div class="dark"><header class="wrap"><span class="logo" aria-label="Zime"><img src="https://zime.ai/landing-assets/zime-logo.svg" alt="Zime" height="28" style="height:28px;width:auto;display:block" onerror="this.replaceWith(document.createTextNode('Zime'))"></span><div class="tools"><button class="btn" id="b-refresh" type="button">Refresh</button><button class="btn" id="b-hist" type="button">Version history</button><button class="btn" id="b-pub" type="button">Publish to Zime</button><button class="btn pri" id="b-export" type="button">Export</button></div></header>
<div class="hero wrap"><p class="eyebrow" id="eyebrow"></p><h1 id="h1"></h1>
<p id="lede"></p>
<div class="facts" id="facts"></div><p class="msg" id="msg" role="status"></p></div></div>
<nav class="dark" aria-label="Sections"><div class="wrap"><a href="#comp" id="navcomp"></a><a href="#watch">Watch</a><a href="#talk">Talk track</a><a href="#path">30 day path</a><a href="#practice">Practice</a><a href="#quiz">Quiz</a><a href="#ask">Ask</a><a href="#manager">Manager view</a><a href="#sources">Sources</a></div></nav>

<style>
main.wrap{padding-bottom:96px}section[hidden]{display:none}
.deals{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}.deal{background:var(--s1);border:1px solid var(--bd);border-radius:8px;padding:20px}
.deal h3{margin:10px 0 2px}.deal .meta{font-size:13px;font-weight:500;color:var(--mu)}.deal p{font-size:15px;margin:10px 0 0}
.tag{display:inline-block;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;padding:2px 8px;border-radius:4px;border:1px solid var(--bd);color:var(--mu)}
.tag.won{color:var(--act);border-color:var(--act)}.tag.lost{color:var(--red);border-color:var(--red)}
.opens{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px 14px}.opens>div{display:flex;flex-direction:column}.opens>div>.q{flex:1}
.q{background:var(--s1);border:1px solid var(--bd);border-radius:8px;padding:16px 18px;margin:0}
.q blockquote{margin:6px 0 10px;color:var(--tx);font-size:15.5px;line-height:1.55}.q.rep{background:var(--bg);border-left:3px solid var(--tx)}.q.coach{background:var(--bg);border-style:dashed}
.card .q{background:var(--bg)}.q .by{font-size:13px;color:var(--mu);display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.rows{border-top:1px solid var(--bd);list-style:none;margin:0;padding:0}.rows li{padding:14px 0;border-bottom:1px solid var(--bd)}.rows li b{color:var(--tx);font-weight:600}
</style>
<main class="wrap">
<section id="comp">
<h2>Deals</h2>
<p class="note" id="scope"></p>
<div class="deals" id="deals"></div>
<h2 id="opensh"></h2>
<p id="opensp"></p>
<div class="opens" id="opens"></div>
<h2>Where we win</h2>
<ul class="rows" id="wins"></ul>
</section>

<section id="watch" hidden>
<h2>Watch</h2>
<div id="clips"></div>
</section>

<style>
details.obj{border-bottom:1px solid var(--bd)}details.obj:first-of-type{border-top:1px solid var(--bd)}
details.obj summary{cursor:pointer;list-style:none;padding:16px 0;display:flex;justify-content:space-between;gap:14px;align-items:center}
details.obj summary::-webkit-details-marker{display:none}details.obj summary h3{font-size:18px}details.obj summary h3::before{content:"+";display:inline-block;width:22px;color:var(--mu)}details.obj[open] summary h3::before{content:"\2212"}
details.obj summary .cnt{font-size:13px;color:var(--mu);white-space:nowrap}@media(max-width:600px){details.obj summary{flex-direction:column;align-items:flex-start;gap:4px}}
.objb{padding:0 0 22px}.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}.cols>div{display:grid;gap:12px;align-content:start}
.dd{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;margin-top:14px}.dd div{border-radius:8px;padding:14px 16px;background:var(--s1);border:1px solid var(--bd);font-size:15px;color:var(--body)}
.dd b{display:block;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;margin-bottom:4px;color:var(--tx)}
@media(max-width:760px){.cols,.dd{grid-template-columns:1fr}}
ol.dq li{margin:8px 0}
</style>
<section id="talk" hidden>
<h2>Open with discovery</h2>
<div class="cols" id="coach"></div>
<h2>Discovery questions</h2>
<ol class="dq" id="dq"></ol>
<h2>Objections</h2>
<div id="objs"></div>
</section>

<style>
.bar{height:10px;border-radius:99px;background:var(--s2);overflow:hidden;margin:6px 0}.bar i{display:block;height:100%;background:var(--ac);width:0;transition:width .4s}
.task{display:grid;grid-template-columns:24px minmax(0,1fr) auto;gap:12px;padding:13px 0;border-bottom:1px solid var(--bd);align-items:start}
.task input[type=checkbox]{width:18px;height:18px;margin-top:3px;accent-color:#161714}.task label{display:block;font-weight:500}.task small{display:block;color:var(--mu);font-size:14px}
.due{font-size:12px;font-weight:500;color:var(--mu);white-space:nowrap}.task .sub{grid-column:2/4}.ctl{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
</style>
<section id="path" hidden>
<h2>Your 30 day path</h2>
<div class="ctl"><label for="start">Start date</label><input type="date" id="start" class="field" style="width:auto"><span class="note" id="saved">Loading your progress</span></div>
<p id="pctn" aria-live="polite"></p><div class="bar"><i id="pctbar"></i></div>
<div id="tasks"></div>
</section>

<section id="practice" hidden>
<h2>Role plays</h2>
<div id="plays"></div>
</section>

<style>fieldset{margin:0 0 14px;min-width:0}legend{float:left;width:100%;font-weight:600;margin-bottom:8px;padding:0;color:var(--tx)}legend+*{clear:both}.opt{display:flex;gap:10px;align-items:flex-start;padding:5px 0;color:var(--body)}.opt input{margin-top:5px;accent-color:#161714}</style>
<section id="quiz" hidden>
<h2 id="quizh"></h2>
<p class="note">Questions and one short answer, all from the calls in this path. Your answers are saved with your progress, and the page owner and editors can see them.</p>
<div id="quizbox"></div>
</section>

<section id="ask" hidden>
<h2 id="askh"></h2>
<p>Claude answers only from the quotes and deals in this path, and names the call it used. Check anything important before you use it on a call.</p>
<div id="askbox" hidden><label for="q" class="note">Your question</label><textarea id="q" rows="3" class="field" placeholder=""></textarea>
<p><button class="btn pri" id="go" type="button">Ask Claude</button></p><div id="ans" class="card" hidden style="white-space:pre-wrap"></div></div>
<p id="askoff" class="note">Asking works when this page is open in Claude and you are signed in.</p>
</section>

<style>.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid var(--bd)}th{font-weight:600;color:var(--tx)}td{color:var(--body)}td.nw{white-space:nowrap}.ok{color:var(--act);font-weight:600}</style>
<section id="manager" hidden>
<h2>Team progress</h2>
<p>Visible to the page owner and editors. Sign off once you have heard a rep run the discovery questions and handle two objections.</p>
<div id="team"><p class="note">Loading</p></div>
</section>

<section id="sources" hidden>
<h2>Sources</h2>
<p id="srcp"></p>
<div class="scroll"><table id="calltable"></table></div>
<h2>Checks</h2>
<ul class="rows" id="checks"></ul>
</section>
</main>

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
function start(DATA, vdb, vers) {
let VERS = vers || [];
const $ = (id) => document.getElementById(id);
const el = (t, txt, c) => { const e = document.createElement(t); if (txt != null) e.textContent = txt; if (c) e.className = c; return e; };
const C = DATA.calls, Q = DATA.q, comp = DATA.subject, H = DATA.hero;
$('eyebrow').textContent = H.eyebrow; { const h = $('h1'), i = H.accent ? H.title.indexOf(H.accent) : -1; if (i >= 0) { h.append(document.createTextNode(H.title.slice(0, i)), el('span', H.accent, 'acc'), document.createTextNode(H.title.slice(i + H.accent.length))); } else h.textContent = H.title; }
$('lede').textContent = H.lede; $('navcomp').textContent = comp + ' on our calls';
$('opensh').textContent = 'What buyers say'; $('opensp').hidden = true;
DATA.wins.forEach(([b, t]) => { const li = el('li'); li.append(el('b', b + ' '), document.createTextNode(t)); $('wins').append(li); });
DATA.discovery.forEach((t) => $('dq').append(el('li', t)));
DATA.checks.forEach(([b, t]) => { const li = el('li'); li.append(el('b', b + ' '), document.createTextNode(t)); $('checks').append(li); });
$('quizh').textContent = 'Quiz: ' + comp + ' on our calls'; $('askh').textContent = 'Ask about ' + comp + ' deals'; $('q').placeholder = DATA.askPlaceholder;
const fmt = (d) => new Date(d + 'T00:00:00Z').toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' });
const link = (id) => { const q = Q[id], c = C[q[0]]; return c[4] + '?t=' + q[1]; };
function quote(id) {
  const q = Q[id], c = C[q[0]], f = el('figure', null, 'q' + (q[4] === 'rep' ? ' rep' : q[4] === 'coach' ? ' coach' : ''));
  f.append(el('span', q[4] === 'buyer' ? 'Buyer' : q[4] === 'rep' ? 'Our rep' : 'Coaching', 'lab'), el('blockquote', '"' + q[5] + '"'));
  const by = el('figcaption', null, 'by'); const nm = q[3].replace(', ' + c[2], ''); by.append(el('span', nm + ' · ' + c[2] + ' · ' + fmt(c[0])));
  if (c[3] === 'won' || c[3] === 'lost') by.append(el('span', c[3] === 'won' ? 'Won' : 'Lost', 'tag ' + c[3]));
  const a = el('a', 'Hear it at ' + q[2]); a.href = link(id); a.target = '_blank'; a.rel = 'noopener'; by.append(a);
  f.append(by); return f;
}
const used = Object.keys(C), ext = used.filter((k) => C[k][3] !== 'internal'), orgs = new Set(ext.map((k) => C[k][2]));
const won = DATA.deals.filter((d) => d.outcome === 'won').length, lost = DATA.deals.length - won;
[[DATA.deals.length + ' closed deals'], [won + ' won, ' + lost + ' lost'], [used.length + ' calls'], [Object.keys(Q).length + ' quotes']].forEach((x) => $('facts').append(el('span', x[0])));
$('scope').textContent = 'Closed between ' + fmt(DATA.card.from) + ' and ' + fmt(DATA.card.to) + ', with ' + comp + ' discussed on a call. ' + (DATA.card.deals != null && DATA.card.deals !== DATA.deals.length ? 'The battle card counts ' + DATA.card.deals + ' closed deals; Zime could confirm ' + comp + ' on calls in these ' + DATA.deals.length + '. ' : '') + 'Open deals and customer calls from the same months are used for practice.';
DATA.deals.forEach((d) => { const b = el('div', null, 'deal'); b.append(el('span', d.outcome === 'won' ? 'Won' : 'Lost', 'tag ' + d.outcome), el('h3', d.name), el('div', 'Closed ' + fmt(d.close) + ' · ' + d.amount + ' · ' + d.owner, 'meta'), el('p', d.story));
  const a = el('a', 'Open deal in Zime'); a.href = d.url; a.target = '_blank'; a.rel = 'noopener'; const p = el('p'); p.append(a); b.append(p); $('deals').append(b); });
DATA.opens.forEach(([t, id]) => { const w = el('div'); w.append(el('h3', t)); w.lastChild.style.margin = '0 0 8px'; w.append(quote(id)); $('opens').append(w); });

/* watch */
const CLIPS = DATA.clips;
CLIPS.forEach(([id, t, s]) => { const c = el('div', null, 'card'); c.append(el('h3', t), el('p', s), quote(id)); $('clips').append(c); });

/* talk track */
DATA.coach.forEach((id) => { $('coach').append(quote(id)); });
DATA.obj.forEach((o) => {
  const d = el('details', null, 'obj'), s = el('summary'); s.append(el('h3', o.title), el('span', o.say.length + (o.say.length === 1 ? ' buyer quote' : ' buyer quotes') + ' · ' + o.reply.length + (o.reply.length === 1 ? ' reply' : ' replies'), 'cnt')); d.append(s);
  const b = el('div', null, 'objb'); b.append(el('p', o.lesson));
  const cols = el('div', null, 'cols'), l = el('div'), r = el('div'); l.append(el('span', 'What buyers said', 'lab')); r.append(el('span', 'How our reps answered', 'lab'));
  o.say.forEach((id) => l.append(quote(id))); o.reply.forEach((id) => r.append(quote(id))); cols.append(l, r); b.append(cols);
  const dd = el('div', null, 'dd'), x = el('div'), y = el('div'); x.append(el('b', 'Do'), document.createTextNode(o.do)); y.append(el('b', "Don't"), document.createTextNode(o.dont)); dd.append(x, y); b.append(dd);
  d.append(b); $('objs').append(d);
});

/* sources */
$('srcp').textContent = used.length + ' recorded calls between ' + fmt(used.map((k) => C[k][0]).sort()[0]) + ' and ' + fmt(used.map((k) => C[k][0]).sort().pop()) + ', retrieved from Zime on ' + DATA.built + ', plus the Zime vs ' + comp + ' battle card' + (DATA.card.version ? ' (version ' + DATA.card.version + ')' : '') + '. Quotes are verbatim from transcripts, including transcription errors. [...] marks text left out.';
{ const tb = $('calltable'), hr = el('tr'); ['Date', 'Call', 'Account', 'Status', ''].forEach((h) => hr.append(el('th', h))); tb.append(hr);
  used.sort((a, b) => C[a][0] < C[b][0] ? -1 : 1).forEach((k) => { const c = C[k], tr = el('tr'); tr.append(el('td', fmt(c[0]), 'nw'), el('td', c[1]), el('td', c[2]), el('td', { won: 'Closed won', lost: 'Closed lost', open: 'Open or prospect', customer: 'Customer', internal: 'Internal coaching' }[c[3]]));
    const td = el('td'), a = el('a', 'Open'); a.href = c[4]; a.target = '_blank'; a.rel = 'noopener'; td.append(a); tr.append(td); tb.append(tr); }); }

/* path */
const PATH = DATA.path;
const ALL = []; PATH.forEach((p) => p[1].forEach((t) => ALL.push(t)));
let state = { start: new Date().toLocaleDateString('en-CA'), done: {}, links: {}, tries: [] }, ready = false, db = null, user = null, me = null, mgr = false, signed = {}, plays = {}, team = [];
const isDone = (s, id, uid) => id === 'so' ? !!signed[uid] : !!(s.done && s.done[id]);
const pctOf = (s, uid) => Math.round(ALL.filter((t) => isDone(s, t[0], uid)).length / ALL.length * 100);
function due(d) { const x = new Date(state.start + 'T00:00:00'); if (isNaN(x)) return 'Day ' + d; x.setDate(x.getDate() + d - 1); return 'Due ' + x.toLocaleDateString(undefined, { month: 'short', day: 'numeric' }); }
function bar() { const p = pctOf(state, me); $('pctn').textContent = p + '% of your path is complete' + (me && signed[me] ? '. Signed off by your manager.' : '.'); $('pctbar').style.width = p + '%'; }
function renderTasks() {
  const box = $('tasks'); box.textContent = ''; $('start').value = state.start;
  PATH.forEach((p) => { box.append(el('h2', p[0])); p[1].forEach((t) => {
    const id = t[0], row = el('div', null, 'task'), c = el('input'), body = el('div'), lab = el('label', t[1]);
    c.type = 'checkbox'; c.id = 'c-' + id; c.checked = isDone(state, id, me); c.disabled = !ready || id === 'qz' || id === 'so'; lab.htmlFor = c.id;
    c.onchange = () => { state.done[id] = c.checked; bar(); save(); };
    body.append(lab, el('small', t[2])); if (t[4]) { const a = el('a', 'Open'); a.href = t[4]; body.append(a); }
    row.append(c, body, el('span', due(t[3]), 'due'));
    if (t[5]) { const s = el('div', null, 'sub'), i = el('input'), m = el('small', '', 'note'); i.type = 'url'; i.className = 'field'; i.id = 'u-' + id; i.disabled = !ready; i.value = state.links[id] || ''; i.placeholder = 'https:// link to your doc'; i.setAttribute('aria-label', 'Link for ' + t[1]);
      i.onchange = () => { const v = i.value.trim(); if (v && !v.startsWith('https://')) { m.textContent = 'Use a link that starts with https://'; return; } m.textContent = ''; state.links[id] = v; save(); }; s.append(i, m); row.append(s); }
    box.append(row); }); });
  bar();
}
$('start').onchange = function () { if (this.value) { state.start = this.value; renderTasks(); save(); } };
let queue = Promise.resolve();
function save() {
  if (db && me) { queue = queue.then(() => db.doc('progress/' + me).set(JSON.parse(JSON.stringify(state)))).then(() => { $('saved').textContent = 'Saved. Your manager can see this.'; }, () => { $('saved').textContent = 'Could not save. Ask the page owner for contributor access.'; }); }
  else { try { localStorage.setItem('clp-' + DATA.slug, JSON.stringify(state)); $('saved').textContent = 'Saved in this browser only.'; } catch (e) { $('saved').textContent = 'Progress is not being saved.'; } }
}
function merge(d) { if (!d) return; state = { start: d.start || state.start, done: Object.assign({}, d.done), links: Object.assign({}, d.links), tries: Array.isArray(d.tries) ? d.tries.slice(-10) : [] }; }
function local() { try { merge(JSON.parse(localStorage.getItem('clp-' + DATA.slug))); } catch (e) {} ready = true; $('saved').textContent = 'Saved in this browser only.'; renderTasks(); renderQuiz(); $('team').textContent = 'Team progress appears when reps open this page in Claude and are signed in.'; }

/* role plays */
const SCEN = DATA.scenarios;
function renderPlays() {
  const box = $('plays'); box.textContent = '';
  SCEN.forEach((s) => {
    const c = el('div', null, 'card'), url = plays[s[0]]; c.append(el('h3', s[1]), el('p', s[2]));
    const ul = el('ul'); s[3].forEach((g) => ul.append(el('li', g))); c.append(el('span', 'Good looks like', 'lab'), ul);
    const g = el('div'); g.style.cssText = 'display:grid;gap:10px;margin:12px 0'; s[4].forEach((id) => g.append(quote(id))); c.append(g);
    if (typeof url === 'string' && url.startsWith('https://')) { const a = el('a', 'Open Zime role play'); a.href = url; a.target = '_blank'; a.rel = 'noopener'; c.append(a); }
    else c.append(el('p', 'Zime role play link not added yet.', 'note'));
    if (mgr && db) { const f = el('div', null, 'ctl'), i = el('input'), b = el('button', 'Save link', 'btn'), m = el('span', '', 'note'); i.type = 'url'; i.className = 'field'; i.style.flex = '1'; i.id = 'rp-' + s[0]; i.value = url || ''; i.placeholder = 'https:// Zime role play link'; i.setAttribute('aria-label', 'Role play link for ' + s[1]); b.type = 'button';
      b.onclick = () => { const v = i.value.trim(); if (v && !v.startsWith('https://')) { m.textContent = 'Use a link that starts with https://'; return; } const n = Object.assign({}, plays); n[s[0]] = v; db.doc('config/roleplays').set(n).catch(() => { m.textContent = 'Could not save the link.'; }); };
      f.append(i, b, m); c.append(f); }
    box.append(c);
  });
}

/* quiz */
const QZ = DATA.quiz;
function score(a) { return QZ.filter((q, i) => a[i] === q[2]).length; }
function renderQuiz(retake) {
  const box = $('quizbox'); box.textContent = ''; const last = state.tries[state.tries.length - 1];
  if (last && !retake) {
    box.append(el('p', 'You scored ' + score(last.a) + ' out of ' + QZ.length + '.'));
    QZ.forEach((q, i) => { if (last.a[i] !== q[2]) { const c = el('div', null, 'card'); c.append(el('h3', (i + 1) + '. ' + q[0]), el('p', 'Right answer: ' + q[1][q[2]])); box.append(c); } });
    const r = el('button', 'Take it again', 'btn'); r.type = 'button'; r.onclick = () => renderQuiz(true); box.append(r); return;
  }
  const f = el('form');
  QZ.forEach((q, i) => { const s = el('fieldset', null, 'card'); s.append(el('legend', (i + 1) + '. ' + q[0]));
    q[1].forEach((o, j) => { const l = el('label', null, 'opt'), x = el('input'); x.type = 'radio'; x.name = 'z' + i; x.value = j; x.required = true; l.append(x, el('span', o)); s.append(l); }); f.append(s); });
  const s = el('div', null, 'card'), l = el('label', DATA.quizPrompt), t = el('textarea'); t.id = 'zt'; l.htmlFor = 'zt'; l.style.fontWeight = '600'; t.rows = 4; t.required = true; t.maxLength = 1000; t.className = 'field'; s.append(l, t); f.append(s);
  const b = el('button', 'Submit answers', 'btn pri'); b.disabled = !ready; f.append(b);
  f.onsubmit = (e) => { e.preventDefault(); if (!ready) return; const a = QZ.map((q, i) => Number(f.querySelector('input[name="z' + i + '"]:checked').value));
    state.tries = state.tries.concat({ at: new Date().toISOString(), a, text: t.value.trim() }).slice(-10); state.done.qz = true; save(); renderTasks(); renderQuiz(); $('quiz').scrollIntoView(); };
  box.append(f);
}

/* manager */
function renderTeam() {
  const box = $('team'); if (!mgr) { box.textContent = 'Only the page owner and editors can see team progress.'; return; }
  box.textContent = ''; if (!team.length) { box.append(el('p', 'No rep has saved progress yet. Share the page and they will appear here.', 'note')); return; }
  Promise.resolve(user.profiles(team.map((r) => r.id))).then((ps) => {
    box.textContent = ''; const w = el('div', null, 'scroll'), tb = el('table'), hr = el('tr');
    ['Rep', 'Progress', 'Quiz', 'Written answer', 'Assignments', 'Sign off'].forEach((h) => hr.append(el('th', h))); tb.append(hr);
    team.forEach((r) => { const d = r.d, tr = el('tr'), tries = Array.isArray(d.tries) ? d.tries : [], lt = tries[tries.length - 1];
      tr.append(el('td', (ps[r.id] && ps[r.id].name) || 'Someone'), el('td', pctOf(d, r.id) + '%', 'nw'), el('td', lt && Array.isArray(lt.a) ? score(lt.a) + ' of ' + QZ.length : 'Not taken', 'nw'), el('td', lt ? String(lt.text || '') : ''));
      const ac = el('td'); ALL.filter((t) => t[5]).map((t) => t[0]).forEach((k, i) => { const u = d.links && d.links[k]; if (typeof u === 'string' && u.startsWith('https://')) { const a = el('a', (ALL.find((t) => t[0] === k) || [0, k])[1]); a.href = u; a.target = '_blank'; a.rel = 'noopener'; ac.append(a, el('br')); } }); if (!ac.childNodes.length) ac.textContent = 'None'; tr.append(ac);
      const sc = el('td'), on = !!signed[r.id], b = el('button', on ? 'Remove sign off' : 'Sign off', 'btn'); b.type = 'button';
      b.onclick = () => { const ref = db.doc('signoffs/' + r.id); (on ? ref.delete() : ref.set({ at: new Date().toISOString() })).catch(() => { sc.append(el('p', 'Could not update.', 'note')); }); };
      if (on) sc.append(el('p', 'Signed off', 'ok')); sc.append(b); tr.append(sc); tb.append(tr); });
    w.append(tb); box.append(w);
  });
}

/* routing */
const TABS = ['comp', 'watch', 'talk', 'path', 'practice', 'quiz', 'ask', 'manager', 'sources'];
let firstRoute = true;
function route() { let h = location.hash.slice(1); if (!TABS.includes(h)) h = 'comp'; TABS.forEach((t) => { $(t).hidden = t !== h; }); document.querySelectorAll('nav a').forEach((a) => { if (a.hash === '#' + h) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  if (!firstRoute) { const hr = document.querySelector('.hero'); if (hr) { const top = hr.getBoundingClientRect().bottom + window.scrollY; if (window.scrollY > top) window.scrollTo(0, top); } } firstRoute = false; }
addEventListener('hashchange', route); route();
renderTasks(); renderPlays(); renderQuiz();

/* Export and Refresh. Export makes a PDF or Markdown in the page. Refresh lists recorded calls since the build and gives a rebuild command. It changes nothing and costs no credits. */
let dl = null, mcp = null;
const modal = (build) => { const m = $('modal'), b = $('mbox'); b.textContent = ''; b.className = 'mbox'; build(b); m.hidden = false; const f = b.querySelector('button'); if (f) f.focus(); };
const closeModal = () => { $('modal').hidden = true; };
$('modal').onclick = (e) => { if (e.target === $('modal')) closeModal(); };
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });
const asList = (v) => (Array.isArray(v) ? v : v ? [v] : []);
const quoteLineOf = (d, id) => { const q = d.q[id], c = d.calls[q[0]]; return '"' + q[5] + '"  ' + q[3] + ', ' + c[2] + ', ' + fmt(c[0]) + ', at ' + q[2]; };
function docItems(d) {
  d = d || DATA; const D = [], add = (k, t) => { if (t != null && String(t) !== '') D.push({ k, t: String(t) }); }, ql = (id) => quoteLineOf(d, id), sj = d.subject;
  add('h1', d.hero.title); add('p', d.hero.lede);
  add('p', ['Subject: ' + sj, d.deals.length + ' closed deals', 'Built ' + d.built].join(' · '));
  add('h2', 'Closed deals');
  d.deals.forEach((x) => { add('h3', x.name + ' (' + x.outcome + ', closed ' + x.close + (x.amount ? ', ' + x.amount : '') + ')'); add('p', x.story); });
  add('h2', 'Objections and how to answer them');
  d.obj.forEach((o) => { add('h3', o.title);
    if (asList(o.say).length) add('p', 'What buyers said'); asList(o.say).forEach((id) => add('q', ql(id)));
    if (asList(o.reply).length) add('p', 'How our reps answered'); asList(o.reply).forEach((id) => add('q', ql(id)));
    if (o.lesson) add('p', 'Lesson: ' + o.lesson); asList(o.do).forEach((x) => add('li', 'Do: ' + x)); asList(o.dont).forEach((x) => add('li', 'Do not: ' + x)); });
  add('h2', 'How buyers describe ' + sj); d.opens.forEach(([t, id]) => { add('h3', t); add('q', ql(id)); });
  add('h2', 'Where we win'); d.wins.forEach(([b, x]) => add('li', b + ' ' + x));
  add('h2', 'Discovery questions'); d.discovery.forEach((x) => add('li', x));
  add('h2', '30 day path'); d.path.forEach((ph) => { add('h3', ph[0]); ph[1].forEach((x) => add('li', x[1] + (x[3] != null ? ' (day ' + x[3] + ')' : '') + (x[2] ? ': ' + x[2] : ''))); });
  add('h2', 'Role plays'); d.scenarios.forEach((s) => { add('h3', s[1]); add('p', s[2]); asList(s[3]).forEach((x) => add('li', 'Good looks like: ' + x)); });
  add('h2', 'Quiz'); d.quiz.forEach((q, i) => { add('h3', (i + 1) + '. ' + q[0]); q[1].forEach((o, j) => add('li', o + (j === q[2] ? '  [correct]' : ''))); });
  add('h2', 'Check before reps use this'); d.checks.forEach(([b, x]) => add('li', b + ' ' + x));
  add('h2', 'Calls used'); Object.keys(d.calls).forEach((k) => { const c = d.calls[k]; add('li', c[1] + ', ' + c[2] + ', ' + fmt(c[0]) + ' (' + c[3] + ')'); });
  return D;
}
function pdfLines() {
  return docItems().map((x) => x.k === 'h1' ? { t: x.t, s: 18, b: true, i: 0 } : x.k === 'h2' ? { t: x.t, s: 14, b: true, i: 0, gap: 14 } : x.k === 'h3' ? { t: x.t, s: 11, b: true, i: 8, gap: 5 } : x.k === 'q' ? { t: x.t, s: 9, b: false, i: 18 } : { t: (x.k === 'li' ? '- ' : '') + x.t, s: 10, b: false, i: 8 });
}
function markdown() { return docItems().map((x) => (x.k === 'h1' ? '# ' : x.k === 'h2' ? '## ' : x.k === 'h3' ? '### ' : x.k === 'li' ? '- ' : x.k === 'q' ? '> ' : '') + x.t).join('\n\n') + '\n'; }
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

const fileBase = () => ('Zime vs ' + comp + ' learning path').replace(/[^A-Za-z0-9 ._-]/g, '');
const say = (t, kind) => { const m = $('msg'); if (m) { m.textContent = t || ''; m.className = 'msg' + (kind ? ' ' + kind : ''); } };
async function saveFile(name, data, type) {
  if (!dl) { say('Export is not available in this view. Open the page from its own link and try again.', 'err'); return; }
  try { await dl.save({ filename: name, data: new Blob([data], { type }) }); say('Saved ' + name + '.', 'ok'); } catch (e) { say('The file was not saved. If you declined the save, press Export again.', 'err'); }
}
function exportOpen() {
  modal((b) => { const h = el('h3', 'Export this learning path'); h.id = 'mh'; b.append(h, el('p', 'A PDF of the whole path, or a Markdown file you can reuse.'));
    const a = el('div', null, 'act'), p = el('button', 'PDF', 'btn pri'), m = el('button', 'Markdown', 'btn'), x = el('button', 'Close', 'btn');
    p.onclick = () => { closeModal(); let bytes; try { bytes = makePdf(); } catch (e) { say('The PDF could not be made. Export Markdown instead.', 'err'); return; } saveFile(fileBase() + '.pdf', bytes, 'application/pdf'); };
    m.onclick = () => { closeModal(); saveFile(fileBase() + '.md', markdown(), 'text/markdown'); }; x.onclick = closeModal; a.append(p, m, x); b.append(a); });
}
const sinceDay = () => { const d = new Date(DATA.built); return isNaN(d) ? '' : d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
function refreshOpen() {
  const since = sinceDay() || (DATA.card && DATA.card.to) || '';
  const cmd = 'Refresh my competitive learning path for ' + comp + '. Read only calls since ' + since + ', update the existing page and say what changed.';
  modal((b) => {
    const h = el('h3', 'Refresh this learning path'); h.id = 'mh'; b.append(h, el('p', 'Checks Zime for recorded calls since this build (' + since + '). It reads the call list only. It does not change this page and costs no credits.'));
    const out = el('div'); out.style.marginTop = '12px'; b.append(out);
    const box = el('div'); box.style.marginTop = '16px';
    box.append(el('p', 'A rebuild runs in your Claude chat, because it reads transcripts and asks Zime. Paste this there. The page keeps its link and says what changed.'), el('pre', cmd));
    const a = el('div', null, 'act'), cp = el('button', 'Copy rebuild command', 'btn pri'), x = el('button', 'Close', 'btn');
    cp.onclick = () => { try { navigator.clipboard.writeText(cmd).then(() => { cp.textContent = 'Copied'; }, () => { cp.textContent = 'Select the text and copy it'; }); } catch (e) { cp.textContent = 'Select the text and copy it'; } };
    x.onclick = closeModal; a.append(cp, x); box.append(a); b.append(box);
    if (!mcp) { out.append(el('p', 'Zime is not connected in this view, so new calls cannot be checked here. Allow the Zime connector and open Refresh again, or paste the command in Claude.')); return; }
    out.append(el('p', 'Checking...'));
    mcp.callTool('Zime', 'list_meetings', { list: true, recorded: true, query: comp, limit: 100, start_date: since, end_date: new Date().toISOString().slice(0, 10) }, { cache: false, signal: AbortSignal.timeout(100000) }).then((r) => {
      let items = []; try { const j = JSON.parse(typeof r.payload === 'string' ? r.payload : JSON.stringify(r.payload)); items = j.items || []; } catch (e) { items = []; }
      out.textContent = '';
      if (!items.length) { out.append(el('p', 'No new recorded calls match ' + comp + ' since ' + since + '. This path is current.')); return; }
      out.append(el('p', items.length + ' recorded call' + (items.length === 1 ? '' : 's') + ' since ' + since + ' match "' + comp + '" by title or deal. This matches titles only, so a rebuild finds the real mentions.'));
      items.slice(0, 8).forEach((c) => out.append(el('p', [c.title, (c.start_time || c.date || '').slice(0, 10), c.deal_name].filter(Boolean).join(' · '))));
    }, (e) => { out.textContent = ''; out.append(el('p', 'Could not check Zime (' + ((e && (e.code || e.message)) || 'error') + '). Try again, or paste the command in Claude.')); });
  });
}
$('b-export').onclick = exportOpen; $('b-refresh').onclick = refreshOpen;
/* Version history: list, view, compare and restore. */
const verLines = (d) => docItems(d).map((x) => (x.k === 'h1' ? '# ' : x.k === 'h2' ? '## ' : x.k === 'h3' ? '### ' : x.k === 'li' ? '- ' : x.k === 'q' ? '> ' : '') + x.t);
const vWhen = (v) => { const d = new Date(v.at); return isNaN(d) ? '' : d.toLocaleString('en-US', { month: 'short', day: 'numeric', year: 'numeric', hour: 'numeric', minute: '2-digit' }); };
async function registerBuild() {
  if (!vdb || vers === null || DATA !== EMB || !EMB.build_id) return;
  try { if (VERS.some((v) => v.build_id === EMB.build_id)) return; const n = (VERS.length ? VERS[VERS.length - 1].n : 0) + 1; VERS.push(await vSave(vdb, n, EMB, EMB.change_summary || (n === 1 ? 'First build' : 'Rebuilt'), false)); } catch (e) { /* only editors can save a version */ }
}
function histOpen() {
  modal((b) => {
    b.className = 'mbox wide'; const h = el('h3', 'Version history'); h.id = 'mh'; b.append(h);
    const close = () => { const a = el('div', null, 'act'), x = el('button', 'Close', 'btn'); x.onclick = closeModal; a.append(x); b.append(a); };
    if (!vdb || vers === null) { b.append(el('p', 'Version history needs the page database. Open this page from its own link in Claude and try again.')); close(); return; }
    if (!VERS.length) { b.append(el('p', 'No versions saved yet. The first one is saved when the learning path is published, or when an editor opens this page.')); close(); return; }
    b.append(el('p', 'Every build of this learning path is kept here, in this page. Nothing is stored in Zime.'));
    const list = el('div', null, 'vlist'), box = el('div'); box.style.marginTop = '14px';
    const busy = (t) => { box.textContent = ''; box.append(el('p', t)); };
    VERS.slice().reverse().forEach((v, i) => {
      const row = el('div', null, 'vrow'); row.append(el('span', 'v' + v.n, 'tag' + (i === 0 ? ' open' : '')));
      const m = el('div'); m.append(el('div', v.summary || ''), el('div', vWhen(v) + (i === 0 ? ' · current' : ''), 'note')); row.append(m);
      const act = el('div', null, 'rv'), view = el('button', 'View', 'btn sm');
      view.onclick = async () => { busy('Loading...'); try { const d = await vData(vdb, v); box.textContent = ''; const w = el('div', null, 'vtxt'); verLines(d).forEach((l) => w.append(el('p', l))); box.append(el('b', 'Version ' + v.n), w); } catch (e) { busy('Could not load this version.'); } };
      act.append(view);
      if (i < VERS.length - 1) { const prev = VERS[VERS.length - 2 - i], cmp = el('button', 'Compare with v' + prev.n, 'btn sm');
        cmp.onclick = async () => { busy('Loading...'); try { const [a, c] = await Promise.all([vData(vdb, prev), vData(vdb, v)]); const df = lineDiff(verLines(a), verLines(c)); box.textContent = '';
          box.append(el('b', 'Version ' + prev.n + ' to version ' + v.n + ': ' + df.add.length + ' lines added, ' + df.del.length + ' removed.')); const w = el('div', null, 'vtxt');
          df.add.slice(0, 60).forEach((l) => w.append(el('p', 'Added: ' + l.slice(0, 260), 'dadd'))); df.del.slice(0, 60).forEach((l) => w.append(el('p', 'Removed: ' + l.slice(0, 260), 'ddel')));
          if (!df.add.length && !df.del.length) w.append(el('p', 'No line changes between these versions.')); box.append(w); } catch (e) { busy('Could not compare these versions.'); } };
        act.append(cmp); }
      if (i > 0) { const rs = el('button', 'Restore', 'btn sm');
        rs.onclick = async () => { busy('Restoring...'); try { const d = await vData(vdb, v), n = VERS[VERS.length - 1].n + 1; await vSave(vdb, n, d, 'Restored from version ' + v.n, true); location.reload(); } catch (e) { busy('Could not restore. Only editors can restore a version.'); } };
        act.append(rs); }
      row.append(act); list.append(row);
    });
    b.append(list, box); close();
  });
}
$('b-hist').onclick = histOpen;
/* Publish: saves the whole path in Zime Documents as a PDF, replacing the earlier file. Company admins only; Zime decides. The first call only counts and writes nothing. */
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
  const last = VERS.length ? VERS[VERS.length - 1] : null, built = String(DATA.built || '');
  const args = { kind: 'learning_path', key: { name: comp }, title: 'Zime vs ' + comp + ' learning path', version: last ? last.n : 1, build_id: DATA.build_id || built, built_at: built, data: JSON.parse(JSON.stringify(DATA)) };
  const call = (more) => mcp.callTool('Zime', 'artifact_publish', Object.assign({}, args, more), { cache: false, signal: AbortSignal.timeout(120000) }).then(zimeAnswer);
  modal((b) => {
    const h = el('h3', 'Publish to Zime'); h.id = 'mh'; b.append(h, el('p', 'Saves the whole learning path in Zime Documents as a PDF. Company admins only.'));
    const out = el('div'); out.style.marginTop = '12px'; b.append(out);
    const a = el('div', null, 'act'), go = el('button', 'Publish', 'btn pri'), x = el('button', 'Close', 'btn'); go.disabled = true; x.onclick = closeModal; a.append(go, x); b.append(a);
    const fail = (e) => { out.textContent = ''; out.append(el('p', pubReason(e))); };
    if (!mcp) { go.style.display = 'none'; out.append(el('p', 'Zime is not connected in this view. Allow the Zime connector and open Publish again.')); return; }
    out.append(el('p', 'Checking...'));
    call({}).then((j) => {
      out.textContent = '';
      out.append(el('p', 'The whole learning path will be published. ' + (j.replaces_earlier_file ? 'This replaces the earlier file for this path.' : 'This is the first file for this path.')));
      go.disabled = false;
      go.onclick = () => { go.disabled = true; out.textContent = ''; out.append(el('p', 'Publishing...')); call({ confirm: true }).then((r) => { out.textContent = ''; out.append(el('p', (r.status === 'unchanged' ? 'Already up to date in Zime Documents: ' : r.status === 'replaced' ? 'Replaced in Zime Documents: ' : 'Saved in Zime Documents: ') + r.file_name)); go.style.display = 'none'; }, (e) => { fail(e); go.disabled = false; }); };
    }, (e) => { go.style.display = 'none'; fail(e); });
  });
}
$('b-pub').onclick = publishOpen;

(async () => { try { if (window.claude && claude.use) dl = await claude.use('downloads'); } catch (e) { dl = null; } try { if (window.claude && claude.use) mcp = await claude.use('mcp'); } catch (e) { mcp = null; } })();

if (!window.claude) local();
else {
  claude.use('sample').then((sample) => { if (!sample) return; $('askbox').hidden = false; $('askoff').hidden = true;
    const facts = JSON.stringify({ deals: DATA.deals, calls: DATA.calls, quotes: DATA.q, objections: DATA.obj });
    $('go').onclick = function () { const q = $('q').value.trim(), out = $('ans'), b = this; if (!q) return; b.disabled = true; out.hidden = false; out.textContent = 'Thinking';
      sample('You coach a Zime seller on deals where ' + comp + ' comes up. Answer in under 150 words using only the DATA. Quote buyers or reps word for word when useful and name the call (account and date) you used. Do not invent results, prices or loss reasons; say when the data does not cover it. No dashes.\nDATA:\n' + facts + '\nQUESTION: ' + q, { onText: (x) => { out.textContent = x.text; } })
        .then((r) => { out.textContent = r.text; }, (e) => { out.textContent = e && e.code === 'not_granted' ? 'Asking is not allowed for this page.' : 'Claude could not answer just now. Try again in a minute.'; }).then(() => { b.disabled = false; }); }; });
  Promise.all([claude.use('db'), claude.use('user')]).then(([d, u]) => {
    db = d; user = u; if (!db || !user) { db = null; local(); return; }
    Promise.all([user.id(), user.canEdit()]).then(([id, ed]) => {
      me = id; mgr = !!ed; if (!me) { db = null; local(); return; }
      const t = setTimeout(() => { $('saved').textContent = 'Still loading. Check your connection.'; }, 10000);
      db.doc('progress/' + me).get().then((s) => { clearTimeout(t); if (s && s.exists) merge(s.data()); ready = true; $('saved').textContent = 'Your manager can see what you save here.'; renderTasks(); renderQuiz(); }, () => { clearTimeout(t); db = null; local(); });
      db.doc('config/roleplays').onSnapshot((s) => { plays = s && s.exists ? Object.assign({}, s.data()) : {}; renderPlays(); }, () => {});
      if (mgr) {
        db.collection('progress').onSnapshot((q) => { team = q.docs.map((x) => ({ id: x.id, d: x.data() })); renderTeam(); }, () => { $('team').textContent = 'Could not load team progress.'; });
        db.collection('signoffs').onSnapshot((q) => { signed = {}; q.docs.forEach((x) => { signed[x.id] = 1; }); renderTeam(); renderTasks(); }, () => {});
      } else { renderTeam(); db.doc('signoffs/' + me).onSnapshot((s) => { signed = {}; if (s && s.exists) signed[me] = 1; renderTasks(); }, () => {}); }
    }, () => { db = null; local(); });
  });
}
registerBuild();
}
Promise.race([pick(), new Promise((r) => setTimeout(() => r({ data: EMB, db: null, vers: null }), 3500))]).then((p) => start(p.data, p.db, p.vers));
</script>
</body></html>

```
