# Artifact page template

The literal HTML of the artifact page, used by every type (battle_card, playbook, product, learning_path). It holds two placeholder tokens, each appearing exactly once: `__TITLE__` and `__DATA__`. Do not edit anything inside the fenced block below; copy it exactly when building a page.

```html
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A sales artifact built from real Zime calls and deals: a battle card, playbook, product document or learning path. Every quote is checked against its transcript. Dark header with Refresh, Export and Version history, a tab per section, white content with hairline rows, and Approve or Reject on each line.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap">
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<style>
:root{color-scheme:light;--bg:#FFFFFF;--s1:#F6F4F0;--s2:#E7EBE5;--bd:rgba(22,23,20,.14);--tx:#161714;--body:#4A4B44;--mu:#6C6C66;--ac:#FE7F50;--act:#B8431A;--red:#B42318;--grn:#1F6B3A;--amb:#8A5A00;--sans:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
.dark{color-scheme:dark;--bg:#161714;--s1:#252622;--bd:rgba(255,255,255,.18);--tx:#FFFFFF;--body:#C3C6BB;--mu:#C3C6BB;--act:#FE7F50;background:var(--bg);color:var(--tx)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--tx);font:400 15px/1.55 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip}
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}@media(max-width:700px){.wrap{padding:0 18px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
h1,h2,h3{font-weight:400;margin:0;text-wrap:balance}
h1{font-size:clamp(30px,4vw,48px);line-height:1.08;letter-spacing:-.03em}
h2{font-size:24px;letter-spacing:-.02em;margin:36px 0 8px}h3{font-size:16px;font-weight:600}
p{color:var(--body);margin:0}.note{font-size:13.5px;color:var(--mu)}
a{color:var(--tx);text-decoration:underline;text-underline-offset:3px}button{font:inherit;color:var(--tx);cursor:pointer}
:focus-visible{outline:2px solid var(--ac);outline-offset:3px}
.btn{display:inline-flex;align-items:center;gap:8px;background:transparent;border:1px solid var(--bd);border-radius:6px;padding:8px 14px;font-weight:500;font-size:14px;white-space:nowrap}
.btn:hover{background:var(--s1)}.btn.pri{background:var(--tx);border-color:var(--tx);color:var(--bg)}.btn.pri:hover{opacity:.88}.btn.sm{padding:3px 10px;font-size:12.5px}
.btn.on{background:var(--tx);border-color:var(--tx);color:var(--bg)}.btn.on-ok{background:var(--grn);border-color:var(--grn);color:#fff}.btn.on-no{background:var(--red);border-color:var(--red);color:#fff}
.btn:disabled{opacity:.5;cursor:default}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding-top:22px;padding-bottom:4px}header .logo svg{height:28px;width:auto;display:block}
.tools{display:flex;gap:8px;flex-wrap:wrap}
.hero{padding-top:36px;padding-bottom:24px}.hero p{font-size:17px;max-width:72ch;margin-top:12px}
.eyebrow{display:flex;gap:12px;align-items:center;text-transform:uppercase;letter-spacing:.04em;font-size:13px;font-weight:600;margin:0 0 16px;color:var(--tx)}
.eyebrow::before,nav a[aria-current=page]::before{content:"";width:8px;height:8px;background:var(--ac);display:inline-block;flex:none}
.facts{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}.facts span{font-size:13.5px;color:var(--body);border:1px solid var(--bd);border-radius:6px;padding:5px 12px;white-space:nowrap}
nav{position:sticky;top:env(safe-area-inset-top,0);border-bottom:1px solid var(--bd);z-index:5}
nav .wrap{display:flex;gap:6px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}
nav a{display:flex;gap:9px;align-items:center;flex:none;white-space:nowrap;text-decoration:none;padding:6px 12px;border-radius:6px;color:var(--body);font-weight:500;font-size:14.5px}
nav a:hover{color:var(--tx)}nav a[aria-current=page]{background:#fff;color:#161714}nav a .n{font-size:12px;opacity:.7}
main{padding-bottom:80px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-top:28px}
.tile{background:var(--s1);border:1px solid var(--bd);border-radius:8px;padding:14px 16px}
.tile .k{display:block;font-size:12.5px;color:var(--mu)}.tile .v{font-size:28px;line-height:1.2;font-variant-numeric:tabular-nums}
.list{border-top:1px solid var(--bd);list-style:none;margin:14px 0 0;padding:0}.list li{display:flex;gap:12px;align-items:baseline;flex-wrap:wrap;padding:12px 0;border-bottom:1px solid var(--bd);color:var(--body)}
.list li b{color:var(--tx);font-weight:600;flex:0 0 260px}.list li .r{margin-left:auto;font-size:13px;color:var(--mu)}
.blk{border:1px solid var(--bd);border-radius:8px;margin-top:16px;overflow:hidden}
.grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr) 150px}
.hd{background:var(--s1);border-bottom:1px solid var(--bd)}.hd span{padding:10px 16px;font:600 12px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu)}.hd span+span{border-left:1px solid var(--bd)}
.row{border-bottom:1px solid var(--bd)}.row:last-child{border-bottom:0}.row>div{padding:18px 18px}.row>div+div{border-left:1px solid var(--bd)}
.row.no{opacity:.5}.row>.wide{grid-column:2/4}
.ft{margin:0 0 4px;font-size:14.5px;font-weight:600;color:var(--tx)}.txt{margin:6px 0 0;font-size:14px;color:var(--body);overflow-wrap:anywhere}
.tag{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;padding:2px 8px;border-radius:4px;border:1px solid var(--bd);color:var(--mu);white-space:nowrap}
.tag.won,.tag.confirmed{color:var(--grn);border-color:var(--grn)}.tag.lost,.tag.bad{color:var(--red);border-color:var(--red)}.tag.open{color:var(--act);border-color:var(--act)}
.tag.src{text-transform:none;letter-spacing:0;font-weight:500}.tags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px}
.q{margin:0;padding:0 0 0 12px;border-left:2px solid var(--bd)}.q p{font-size:14px;color:var(--tx);overflow-wrap:anywhere}
.q .by{display:flex;gap:6px 8px;flex-wrap:wrap;align-items:center;margin-top:6px;font-size:12.5px;color:var(--mu)}
.na{color:var(--mu);font-size:13.5px}
.rv{display:flex;gap:6px;flex-wrap:wrap}
.take{margin:16px 0 0;padding:16px 18px;background:var(--s1);border:1px solid var(--bd);border-radius:8px}.take ul{margin:6px 0 0;padding-left:18px;color:var(--body)}.take li{margin:4px 0}
.cl{display:none}
.top{border-top:1px solid var(--bd);list-style:none;margin:14px 0 0;padding:0;counter-reset:n}.top li{counter-increment:n;display:grid;grid-template-columns:28px minmax(0,1fr);gap:8px 10px;padding:16px 0;border-bottom:1px solid var(--bd)}.top li::before{content:counter(n);font-weight:600;color:var(--act)}.top li>*{grid-column:2}.top li>.q{margin-top:4px}.top b{font-weight:600}
.top li.done::before{content:"\2713"}
.qz{border:1px solid var(--bd);border-radius:8px;padding:16px 18px;margin-top:14px}.qz .opt{display:block;width:100%;text-align:left;border:1px solid var(--bd);background:transparent;border-radius:6px;padding:8px 12px;margin-top:8px;color:var(--tx)}.qz .opt.right{border-color:var(--grn);background:#E9F4EC}.qz .opt.wrong{border-color:var(--red);background:#FBEAE8}
.empty{padding:28px 16px;text-align:center;color:var(--mu);border:1px dashed var(--bd);border-radius:8px;margin-top:16px}
table{border-collapse:collapse;width:100%}th,td{border-bottom:1px solid var(--bd);padding:10px 12px;text-align:left;vertical-align:top}th{font:600 12px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu);background:var(--s1)}
.modal{position:fixed;inset:0;background:rgba(22,23,20,.5);display:flex;align-items:flex-start;justify-content:center;padding:8vh 16px;z-index:20;overflow:auto}.modal[hidden]{display:none}
.mbox{background:var(--bg);border-radius:8px;max-width:520px;width:100%;padding:22px}.mbox.wide{max-width:780px}.mbox h3{font-size:18px;margin-bottom:8px}.mbox .act{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.mbox pre{white-space:pre-wrap;background:var(--s1);border:1px solid var(--bd);border-radius:6px;padding:10px;font:13px/1.5 ui-monospace,Menlo,monospace;margin:12px 0 0}
.vrow{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--bd)}.vrow:first-of-type{border-top:1px solid var(--bd);margin-top:12px}
.dadd{color:var(--grn)}.ddel{color:var(--red);text-decoration:line-through}.dchg{color:var(--act)}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#161714;color:#fff;border-radius:6px;padding:10px 16px;z-index:60;display:none;font-size:14px}.toast.on{display:block}
@media(max-width:900px){.hd{display:none}.grid{display:block}.row{border-bottom:6px solid var(--s1)}.row>div{border-left:0!important;border-bottom:1px solid var(--bd);padding:14px 16px}.row>div:last-child{border-bottom:0}.cl{display:block;font:600 11px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:var(--mu);margin-bottom:8px}.list li b{flex:1 1 60%}.list li .r{margin-left:0;flex-basis:100%}.hero{padding-top:24px;padding-bottom:16px}.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head><body>
<div class="dark"><header class="wrap"><span class="logo" aria-label="Zime"><img src="https://zime.ai/landing-assets/zime-logo.svg" alt="Zime" height="28" style="height:28px;width:auto;display:block" onerror="this.replaceWith(document.createTextNode('Zime'))"></span>
<div class="tools"><button class="btn" id="bRefresh" type="button">Refresh</button><button class="btn" id="bExport" type="button">Export</button><button class="btn pri" id="bHist" type="button">Version history</button></div></header>
<div class="hero wrap"><p class="eyebrow" id="eyebrow"></p><h1 id="h1"></h1><p id="lede"></p><div class="facts" id="facts"></div></div></div>
<nav class="dark" aria-label="Sections"><div class="wrap" id="nav"></div></nav>
<main class="wrap" id="main"></main>
<div class="modal" id="modal" hidden role="dialog" aria-modal="true"><div class="mbox" id="mbox"></div></div>
<div class="toast" id="toast" role="status"></div>
<script type="application/json" id="data">__DATA__</script>
<script>
var D=JSON.parse(document.getElementById('data').textContent);
var KINDS={battle_card:'Battle card',playbook:'Playbook',product:'Product document',learning_path:'Learning path'};
var db=null,mcp=null,dl=null,REV={},VERS=[],LIVE=D,CUR=null,TAB='overview',QA={};
function $(i){return document.getElementById(i)}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function toast(m){var t=$('toast');t.textContent=m;t.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(function(){t.classList.remove('on')},3400)}
function slug(s){return String(s).toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')}
function er(e){return (e&&(e.code||e.message))||'error'}
function closeModal(){$('modal').hidden=true}
function openModal(node,wide){var b=$('mbox');b.textContent='';b.className='mbox'+(wide?' wide':'');b.appendChild(node);$('modal').hidden=false}
function head(title){var h=el('div');h.style.cssText='display:flex;justify-content:space-between;align-items:center;gap:12px';h.appendChild(el('h3',null,title));var c=el('button','btn sm','Close');c.type='button';c.onclick=closeModal;h.appendChild(c);return h}

/* ---------- pieces ---------- */
function tags(it){var t=el('div','tags');
 if(it.deals!=null)t.appendChild(el('span','tag',it.deals+(it.deals===1?' deal':' deals')));
 if(it.outcome)t.appendChild(el('span','tag '+it.outcome,it.outcome));
 (it.tags||[]).forEach(function(x){t.appendChild(el('span','tag src',x))});return t}
function quote(e){var q=el('div','q');q.appendChild(el('p',null,'“'+e.quote+'”'));
 var by=el('div','by');by.appendChild(el('span',null,[e.speaker,e.call,e.date,e.ts].filter(Boolean).join(' · ')));
 by.appendChild(el('span','tag '+(e.verified?'confirmed':'bad'),e.verified?'checked in transcript':'not checked'));q.appendChild(by);return q}
function cell(label,node,cls){var c=el('div',cls||'');c.appendChild(el('span','cl',label));c.appendChild(node);return c}
function reviewCell(it){var r=el('div','rv');var st=REV[it.id]||'';
 var a=el('button','btn sm'+(st==='approved'?' on-ok':''),'Approve'),b=el('button','btn sm'+(st==='rejected'?' on-no':''),'Reject');a.type=b.type='button';
 a.onclick=function(){setReview(it.id,st==='approved'?'':'approved')};b.onclick=function(){setReview(it.id,st==='rejected'?'':'rejected')};
 r.appendChild(a);r.appendChild(b);return r}
function evRow(it){
 var row=el('div','row grid'+(REV[it.id]==='rejected'?' no':''));row.id='i-'+it.id;
 var ev=it.evidence||[],by=ev.filter(function(e){return e.who==='buyer'})[0],rp=ev.filter(function(e){return e.who==='rep'})[0];
 var c1=el('div');c1.appendChild(el('span','cl','Point'));c1.appendChild(el('p','ft',it.title||''));c1.appendChild(tags(it));if(it.body&&(by||rp||it.expect_reply))c1.appendChild(el('p','txt',it.body));row.appendChild(c1);
 if(!by&&!rp&&!it.expect_reply){var w=el('div','wide');w.appendChild(el('span','cl','Detail'));w.appendChild(el('p','txt',it.body||''));row.appendChild(w)}
 else{
  row.appendChild(cell('Buyer said',by?quote(by):el('p','na','N/A')));
  row.appendChild(cell('Our rep said',rp?quote(rp):el('p','na','N/A. No reply from our rep in the call.')))}
 row.appendChild(cell('Review',reviewCell(it)));return row}
function stepList(s){var ol=el('ol','top');
 (s.items||[]).forEach(function(it){var li=el('li',REV[it.id]==='approved'?'done':'');li.id='i-'+it.id;
  li.appendChild(el('b',null,it.title));if(it.body)li.appendChild(el('p',null,it.body));li.appendChild(tags(it));
  (it.evidence||[]).slice(0,2).forEach(function(e){li.appendChild(quote(e))});
  var d=el('button','btn sm'+(REV[it.id]==='approved'?' on':''),REV[it.id]==='approved'?'Done':'Mark done');d.type='button';d.style.justifySelf='start';
  d.onclick=function(){setReview(it.id,REV[it.id]==='approved'?'':'approved')};li.appendChild(d);ol.appendChild(li)});return ol}
function quizList(s){var f=el('div');
 (s.items||[]).forEach(function(it,qi){var c=el('div','qz');c.appendChild(el('h3',null,(qi+1)+'. '+it.title));var picked=QA[it.id];
  (it.options||[]).forEach(function(o,oi){var cls='opt';if(picked!=null){if(oi===it.answer)cls+=' right';else if(oi===picked)cls+=' wrong'}
   var b=el('button',cls,o);b.type='button';b.onclick=function(){if(QA[it.id]==null){QA[it.id]=oi;render()}};c.appendChild(b)});
  if(picked!=null){var w=el('p','txt',(picked===it.answer?'Correct. ':'Not quite. ')+(it.why||''));w.style.marginTop='10px';c.appendChild(w)}
  f.appendChild(c)});return f}
function allItems(d){var a=[];(d.sections||[]).forEach(function(s){(s.items||[]).forEach(function(i){a.push(i)})});return a}

/* ---------- tabs ---------- */
function tabs(){var d=LIVE,t=[{k:'overview',l:'Overview'}];
 (d.sections||[]).forEach(function(s){t.push({k:s.id,l:s.title,n:(s.items||[]).length})});
 if((d.sources||[]).length)t.push({k:'sources',l:'Sources'});return t}
function renderNav(){var nav=$('nav');nav.textContent='';
 tabs().forEach(function(t){var a=el('a');a.href='#t-'+t.k;if(t.k===TAB)a.setAttribute('aria-current','page');a.appendChild(document.createTextNode(t.l));
  if(t.n!=null){var n=el('span','n',String(t.n));a.appendChild(n)}
  a.onclick=function(e){e.preventDefault();go(t.k)};nav.appendChild(a)})}
function go(k){TAB=k;try{history.replaceState(null,'','#t-'+k)}catch(e){location.hash='t-'+k}render();window.scrollTo(0,0)}
function overview(m){var d=LIVE,sc=d.counts||{};
 var tl=el('div','tiles');[['deals','Closed deals'],['won','Won'],['lost','Lost'],['calls','Calls read'],['quotes_ok','Quotes checked'],['quotes_dropped','Quotes dropped']].forEach(function(k){if(sc[k[0]]!=null){var t=el('div','tile');t.appendChild(el('span','k',k[1]));t.appendChild(el('span','v',String(sc[k[0]])));tl.appendChild(t)}});m.appendChild(tl);
 if((d.checks||[]).length){var tk=el('div','take');tk.appendChild(el('h3',null,'Check before sharing'));var u=el('ul');d.checks.forEach(function(c){u.appendChild(el('li',null,c))});tk.appendChild(u);m.appendChild(tk)}
 m.appendChild(el('h2',null,'What is inside'));
 var ul=el('ul','list');(d.sections||[]).forEach(function(s){var li=el('li');var b=el('b',null,s.title);li.appendChild(b);var its=s.items||[];var ap=its.filter(function(i){return REV[i.id]==='approved'}).length,rj=its.filter(function(i){return REV[i.id]==='rejected'}).length;
  li.appendChild(el('span',null,its.length+(its.length===1?' line':' lines')));li.appendChild(el('span','r',ap+' approved · '+rj+' rejected'));li.style.cursor='pointer';li.onclick=function(){go(s.id)};ul.appendChild(li)});m.appendChild(ul)}
function sourcesView(m){m.appendChild(el('h2',null,'Sources'));m.appendChild(el('p','note','Every call a quote on this page comes from.'));
 var b=el('div','blk');var t=el('table');t.innerHTML='<tr><th>Call</th><th>Date</th><th>Deal</th><th>Outcome</th></tr>';
 LIVE.sources.forEach(function(r){var tr=document.createElement('tr');[r.call,r.date,r.deal,r.outcome].forEach(function(x){var td=document.createElement('td');td.textContent=x||'';tr.appendChild(td)});t.appendChild(tr)});b.appendChild(t);m.appendChild(b)}
function sectionView(m,s){m.appendChild(el('h2',null,s.title));if(s.intro)m.appendChild(el('p','note',s.intro));
 var its=s.items||[];
 if(!its.length){m.appendChild(el('div','empty','No evidence in the calls for this section yet. Nothing is shown rather than a guess.'));return}
 if(s.kind==='quiz'){m.appendChild(quizList(s));return}
 if(s.kind==='steps'||(LIVE.type==='learning_path'&&s.kind!=='evidence')){m.appendChild(stepList(s));return}
 var b=el('div','blk');var h=el('div','grid hd');['Point','Buyer said','Our rep said','Review'].forEach(function(x){h.appendChild(el('span',null,x))});b.appendChild(h);
 its.forEach(function(it){b.appendChild(evRow(it))});m.appendChild(b)}
function render(){
 var d=LIVE;D=d;$('eyebrow').textContent=(KINDS[d.type]||'Artifact')+' · '+d.subject;$('h1').textContent=d.title;$('lede').textContent=d.summary||'';document.title=d.title;
 var f=$('facts');f.textContent='';var sc=d.counts||{};
 [d.range?'Deals closed '+d.range.from+' to '+d.range.to:null,sc.deals!=null?sc.deals+' closed deals':null,sc.quotes_ok!=null?sc.quotes_ok+' quotes checked':null,'Built '+(d.built_at||''),CUR?'Version '+CUR.n:'Unsaved build'].forEach(function(x){if(x)f.appendChild(el('span',null,x))});
 var ids=tabs().map(function(t){return t.k});if(ids.indexOf(TAB)<0)TAB='overview';
 renderNav();var m=$('main');m.textContent='';
 if(TAB==='overview')overview(m);else if(TAB==='sources')sourcesView(m);
 else{var s=(d.sections||[]).filter(function(x){return x.id===TAB})[0];if(s)sectionView(m,s)}}

/* ---------- review state ---------- */
var saving=Promise.resolve();
function setReview(id,val){if(val)REV[id]=val;else delete REV[id];render();
 if(!db)return;saving=saving.then(function(){return db.doc('review/state').set({map:REV,at:new Date().toISOString()})}).catch(function(e){toast('Not saved: '+er(e)+'. Only editors can save choices.')})}
async function loadDb(){
 try{db=await claude.use('db')}catch(e){db=null}if(!db)return;
 try{var r=await db.doc('review/state').get();if(r.exists)REV=(r.data().map)||{};render()}catch(e){}
 try{db.doc('review/state').onSnapshot(function(s){if(s.exists&&JSON.stringify(s.data().map||{})!==JSON.stringify(REV)){REV=s.data().map||{};render()}})}catch(e){}
 try{await registerBuild()}catch(e){}}
async function registerBuild(){
 var emb=JSON.parse(document.getElementById('data').textContent);
 var snap=await db.collection('versions').orderBy('n').get();if(snap.metadata&&snap.metadata.fromCache)return;
 VERS=snap.docs.map(function(x){return x.data()});
 var es=JSON.stringify(emb);
 if(!VERS.some(function(v){return v.data===es})){var n=(VERS.length?VERS[VERS.length-1].n:0)+1;
  var rec={n:n,built_at:emb.built_at,at:new Date().toISOString(),summary:emb.change_summary||(n===1?'First build':'Rebuilt from new calls'),data:es};
  if(rec.data.length>240000){toast('Build is too large to keep in version history.');return}
  await db.doc('versions/v'+n).set(rec);VERS.push(rec)}
 CUR=VERS[VERS.length-1];try{LIVE=JSON.parse(CUR.data)}catch(e){LIVE=emb}render()}

/* ---------- version history ---------- */
function flat(d){var m={};(d.sections||[]).forEach(function(s){(s.items||[]).forEach(function(it){m[it.id]=Object.assign({sec:s.title},it)})});return m}
function diffVers(a,b){var A=flat(a),B=flat(b),o={add:[],del:[],chg:[]};
 Object.keys(B).forEach(function(k){if(!A[k])o.add.push(B[k]);else if(JSON.stringify(A[k])!==JSON.stringify(B[k]))o.chg.push(B[k])});
 Object.keys(A).forEach(function(k){if(!B[k])o.del.push(A[k])});return o}
function showDiff(a,b,box){box.textContent='';var o=diffVers(JSON.parse(a.data),JSON.parse(b.data));
 box.appendChild(el('p','note','Version '+a.n+' to version '+b.n+': '+o.add.length+' added, '+o.chg.length+' changed, '+o.del.length+' removed.'));
 [['add','Added','dadd'],['chg','Changed','dchg'],['del','Removed','ddel']].forEach(function(k){o[k[0]].forEach(function(it){var p=el('p',k[2],k[1]+' in '+it.sec+': '+(it.title||it.body||it.id));p.style.marginTop='6px';box.appendChild(p)})});
 if(!o.add.length&&!o.chg.length&&!o.del.length)box.appendChild(el('p','txt','No line changes between these versions.'))}
function openHist(){var w=el('div');w.appendChild(head('Version history'));
 if(!db){w.appendChild(el('div','empty','Version history needs the page database. Sign in to Claude and reopen the page.'));openModal(w,true);return}
 if(!VERS.length){w.appendChild(el('div','empty','No versions saved yet. The first build is saved when an editor opens this page.'));openModal(w,true);return}
 var box=el('div'),dbox=el('div');dbox.style.marginTop='14px';
 VERS.slice().reverse().forEach(function(v,i){var row=el('div','vrow');row.appendChild(el('span',i===0?'tag open':'tag','v'+v.n));
  var m=el('div');m.appendChild(el('div',null,v.summary||''));var s=el('div','note',new Date(v.at).toLocaleString()+(i===0?' · current':''));m.appendChild(s);row.appendChild(m);
  var act=el('div','rv');var pr=el('button','btn sm','Preview');pr.type='button';pr.onclick=function(){LIVE=JSON.parse(v.data);CUR=v;render();closeModal();toast('Previewing v'+v.n+'. Nothing was changed.')};act.appendChild(pr);
  if(i<VERS.length-1){var prev=VERS[VERS.length-2-i];var cp=el('button','btn sm','Compare with v'+prev.n);cp.type='button';cp.onclick=function(){showDiff(prev,v,dbox)};act.appendChild(cp)}
  if(i>0){var rs=el('button','btn sm','Restore');rs.type='button';rs.onclick=function(){restore(v)};act.appendChild(rs)}
  row.appendChild(act);box.appendChild(row)});
 w.appendChild(box);w.appendChild(dbox);openModal(w,true)}
async function restore(v){try{var n=VERS[VERS.length-1].n+1;var d=JSON.parse(v.data);
  var rec={n:n,built_at:d.built_at,at:new Date().toISOString(),summary:'Restored from version '+v.n,data:v.data,restored:true};
  await db.doc('versions/v'+n).set(rec);VERS.push(rec);LIVE=d;CUR=rec;render();openHist();toast('Restored v'+v.n+' as v'+n+'. History kept.')}
 catch(e){toast('Could not restore: '+er(e)+'. Only editors can restore.')}}

/* ---------- export ---------- */
function toMarkdown(d){
 var o=['# '+d.title,'',d.summary||'','',KINDS[d.type]+' · built '+d.built_at+(d.range?' · deals closed '+d.range.from+' to '+d.range.to:''),''];
 (d.checks||[]).forEach(function(c){o.push('> Check before sharing: '+c)});if((d.checks||[]).length)o.push('');
 (d.sections||[]).forEach(function(s){o.push('## '+s.title,'');if(s.intro)o.push(s.intro,'');
  (s.items||[]).forEach(function(it){var st=REV[it.id]?' ['+REV[it.id]+']':'';o.push('### '+(it.title||'Item')+st);if(it.body)o.push(it.body);
   var meta=[];if(it.deals!=null)meta.push(it.deals+' deals');if(it.outcome)meta.push(it.outcome);if(meta.length)o.push('_'+meta.join(' · ')+'_');
   (it.evidence||[]).forEach(function(e){o.push('- **'+(e.who==='buyer'?'Buyer said':'Our rep said')+(e.speaker?' ('+e.speaker+')':'')+':** “'+e.quote+'” ('+[e.call,e.date,e.ts].filter(Boolean).join(', ')+')')});
   if(it.expect_reply&&!(it.evidence||[]).some(function(e){return e.who==='rep'}))o.push('- **Our rep said:** N/A');
   (it.options||[]).forEach(function(x,i){o.push((i===it.answer?'- [x] ':'- [ ] ')+x)});o.push('')})});
 if((d.sources||[]).length){o.push('## Sources','','| Call | Date | Deal | Outcome |','|---|---|---|---|');d.sources.forEach(function(r){o.push('| '+[r.call,r.date,r.deal,r.outcome].map(function(x){return String(x||'').replace(/\|/g,'/')}).join(' | ')+' |')})}
 return o.join('\n')}
function toPdf(d){var J=window.jspdf;if(!J)throw new Error('PDF library did not load');
 var p=new J.jsPDF({unit:'pt',format:'a4'});var W=595,H=842,M=48,y=M,pg=1;
 function foot(){p.setFont('helvetica','normal');p.setFontSize(8);p.setTextColor(140);p.text(d.title+'  |  page '+pg,M,H-24)}
 function need(h){if(y+h>H-48){foot();p.addPage();pg++;y=M}}
 function txt(s,size,bold,color,indent){p.setFont('helvetica',bold?'bold':'normal');p.setFontSize(size);p.setTextColor.apply(p,color||[40,40,40]);
  p.splitTextToSize(String(s),W-2*M-(indent||0)).forEach(function(l){need(size*1.45);p.text(l,M+(indent||0),y);y+=size*1.45})}
 p.setFontSize(22);var tl=p.splitTextToSize(d.title,W-2*M);var hh=Math.max(120,58+tl.length*28+34);
 p.setFillColor(22,23,20);p.rect(0,0,W,hh,'F');p.setFillColor(254,127,80);p.rect(M,36,7,7,'F');p.setTextColor(255,255,255);p.setFont('helvetica','bold');p.setFontSize(9);p.text((KINDS[d.type]||'').toUpperCase(),M+14,43);
 p.setFontSize(22);p.text(tl,M,76);p.setFont('helvetica','normal');p.setFontSize(9);p.setTextColor(195,198,187);p.text('Built '+d.built_at+(d.range?'  |  deals closed '+d.range.from+' to '+d.range.to:''),M,hh-18);
 y=hh+28;txt(d.summary||'',11,false);y+=8;
 var sc=d.counts||{};var parts=[];['deals','won','lost','calls','quotes_ok'].forEach(function(k){if(sc[k]!=null)parts.push(sc[k]+' '+({deals:'closed deals',won:'won',lost:'lost',calls:'calls read',quotes_ok:'quotes checked'})[k])});
 if(parts.length)txt(parts.join('   |   '),9,true,[184,67,26]);y+=6;
 (d.checks||[]).forEach(function(c){txt('Check before sharing: '+c,9,false,[160,60,40])});
 (d.sections||[]).forEach(function(s){y+=10;need(50);p.setFillColor(254,127,80);p.rect(M,y-6,7,7,'F');y+=12;txt(s.title,15,true,[22,23,20]);if(s.intro)txt(s.intro,9.5,false,[108,108,102]);y+=2;
  (s.items||[]).forEach(function(it){need(60);txt((it.title||'Item')+(REV[it.id]?'  ['+REV[it.id]+']':''),11,true);if(it.body)txt(it.body,10,false);
   var meta=[];if(it.deals!=null)meta.push(it.deals+' deals');if(it.outcome)meta.push(it.outcome);if(meta.length)txt(meta.join(' | '),8.5,false,[130,130,130]);
   (it.evidence||[]).forEach(function(e){txt((e.who==='buyer'?'Buyer said':'Our rep said')+(e.speaker?' ('+e.speaker+')':'')+':',8.5,true,e.who==='buyer'?[184,67,26]:[22,23,20],10);txt('“'+e.quote+'”',9.5,false,[30,30,30],10);txt([e.call,e.date,e.ts].filter(Boolean).join(', '),8,false,[130,130,130],10)});
   if(it.expect_reply&&!(it.evidence||[]).some(function(e){return e.who==='rep'}))txt('Our rep said: N/A',9,false,[130,130,130],10);y+=6})});
 foot();return p.output('blob')}
function openExport(){var w=el('div');w.appendChild(head('Export'));
 w.appendChild(el('p','txt','Both files carry the current content, including your Approve and Reject marks.'));
 var row=el('div','act');var pd=el('button','btn pri','Download PDF'),md=el('button','btn','Download Markdown'),cp=el('button','btn','Copy Markdown');[pd,md,cp].forEach(function(b){b.type='button';row.appendChild(b)});w.appendChild(row);
 var msg=el('p','note');msg.style.marginTop='12px';w.appendChild(msg);var base=slug(D.title);
 async function save(name,data){if(!dl){msg.textContent='Downloads are not available in this view. Use Copy Markdown instead.';return}try{await dl.save({filename:name,data:data});msg.textContent='Saved '+name}catch(e){msg.textContent='Not saved ('+er(e)+').'}}
 md.onclick=function(){save(base+'.md',new Blob([toMarkdown(D)],{type:'text/markdown'}))};
 pd.onclick=function(){try{save(base+'.pdf',toPdf(D))}catch(e){msg.textContent='PDF failed: '+e.message}};
 cp.onclick=function(){try{navigator.clipboard.writeText(toMarkdown(D)).then(function(){msg.textContent='Copied'},function(){msg.textContent='Copy refused by the browser'})}catch(e){msg.textContent='Copy refused by the browser'}};
 openModal(w)}

/* ---------- refresh ---------- */
async function openRefresh(){var w=el('div');w.appendChild(head('Refresh'));var since=(D.built_at||'').slice(0,10);
 w.appendChild(el('p','txt','Checks Zime for recorded calls since this build ('+since+'). It reads the call list only. It does not change this page and costs no credits.'));
 var out=el('div');out.style.marginTop='12px';w.appendChild(out);openModal(w,true);
 function box(){var c=el('div','take');c.appendChild(el('h3',null,'Rebuild from new calls'));
  c.appendChild(el('p','txt','A rebuild runs in your Claude chat, because it reads transcripts and asks Zime. It reads only calls since '+since+', keeps your Approve and Reject marks, saves a new version and says what changed. Deep level, about 4 to 12 credits for new calls.'));
  var t='Refresh my '+KINDS[D.type].toLowerCase()+' for '+D.subject+'. Read only calls since '+since+', keep my approvals, save as a new version and say what changed.';
  var b=el('button','btn pri','Copy rebuild command');b.type='button';b.style.marginTop='12px';
  b.onclick=function(){try{navigator.clipboard.writeText(t).then(function(){toast('Copied. Paste it in Claude.')},function(){toast('Copy refused. Select the text below.')})}catch(e){toast('Copy refused. Select the text below.')}};
  c.appendChild(b);var pre=el('pre',null,t);c.appendChild(pre);w.appendChild(c)}
 if(!mcp){out.appendChild(el('div','empty','Zime is not connected in this view. Allow the Zime connector, then try again.'));box();return}
 out.appendChild(el('p','note','Checking...'));
 try{var r=await mcp.callTool('Zime','list_meetings',{list:true,recorded:true,query:D.subject,limit:100,start_date:since,end_date:new Date().toISOString().slice(0,10)},{cache:false,signal:AbortSignal.timeout(100000)});
  var j=JSON.parse(typeof r.payload==='string'?r.payload:JSON.stringify(r.payload));var items=j.items||[];out.textContent='';
  if(!items.length)out.appendChild(el('p','txt','No new recorded calls mention '+D.subject+' since '+since+'. This build is current.'));
  else{out.appendChild(el('p','txt',items.length+' recorded call'+(items.length===1?'':'s')+' since '+since+' match "'+D.subject+'" by title or deal. The list matches on titles only, so a rebuild finds the real mentions.'));
   var b=el('div','blk');var t=el('table');t.innerHTML='<tr><th>Call</th><th>Date</th><th>Deal</th></tr>';items.slice(0,12).forEach(function(c){var tr=document.createElement('tr');[c.title,(c.start_time||c.date||'').slice(0,10),c.deal_name||''].forEach(function(x){var td=document.createElement('td');td.textContent=x;tr.appendChild(td)});t.appendChild(tr)});b.appendChild(t);out.appendChild(b)}
 }catch(e){out.textContent='';out.appendChild(el('div','empty','Could not check Zime ('+er(e)+'). Try again, or rebuild in chat.'))}
 box()}

/* ---------- wire ---------- */
$('modal').addEventListener('click',function(e){if(e.target===$('modal'))closeModal()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')closeModal()});
$('bRefresh').onclick=openRefresh;$('bExport').onclick=openExport;$('bHist').onclick=openHist;
(function(){var h=location.hash.replace('#t-','').replace('#','');if(h)TAB=h})();
window.addEventListener('hashchange',function(){var h=location.hash.replace('#t-','');if(h&&h!==TAB){TAB=h;render()}});
render();
(async function(){try{mcp=await claude.use('mcp')}catch(e){mcp=null}try{dl=await claude.use('downloads')}catch(e){dl=null}await loadDb()})();
</script></body></html>

```
