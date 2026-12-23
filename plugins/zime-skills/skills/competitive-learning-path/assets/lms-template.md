Learning path HTML template. The file is inside the code fence below. Write it out unchanged with the command in SKILL.md, section "Get the files": python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" assets/lms-template.md assets/lms-template.html



```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A seller learning path for one competitor, product or topic, built from real call transcripts and deals: objections, what buyers say, where we win and where we lose with learning from wins and losses, call moments to watch, discovery questions, a 30-day path, role plays, a quiz and a manager view. Dark header and hero, white content.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
/* The learning path's own content: deal cards, quote boxes, the path tasks, the quiz and the manager table. The theme is in the shared block. */
.card{background:var(--z-soft);border:1px solid var(--z-line);border-radius:10px;padding:18px 20px;margin-bottom:14px}.card>*{margin:0 0 8px}.card>:last-child{margin-bottom:0}.card ul{margin:0 0 12px;padding-left:18px;color:var(--z-body)}
.lab{display:block;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--z-muted)}
.field{width:100%;padding:8px 12px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit}
.z-btn.lg{min-height:34px;padding:0 14px;font-size:13.5px}
.deals{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px;margin-bottom:12px}
.deal{display:flex;flex-direction:column;gap:8px;border:1px solid var(--z-line);border-radius:10px;padding:16px 18px;font-size:13px}
.deal>*{margin:0}.deal .meta{font-size:12px;color:var(--z-muted)}.deal .z-list{max-height:240px;overflow:auto}.deal .go{margin-top:auto;padding-top:4px}
.pair{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;margin-bottom:20px}.card .pair{margin-bottom:8px}@media(max-width:760px){.pair{grid-template-columns:1fr}}
.qb{background:var(--z-bg);border:1px solid var(--z-line);border-radius:8px;padding:12px 14px;font-size:13px}.qb.coach{border-style:dashed}.qb .lab{margin:0 0 8px}.qb .z-q{margin:0}
.rows{border-top:1px solid var(--z-line);list-style:none;margin:0 0 20px;padding:0;font-size:13px}.rows li{padding:12px 0;border-bottom:1px solid var(--z-line);color:var(--z-body)}.rows li b{color:var(--z-ink);font-weight:600}
ol.dq{margin:0 0 20px;padding-left:20px;color:var(--z-body)}ol.dq li{margin:6px 0}
.pbar{height:8px;border-radius:99px;background:var(--z-line);overflow:hidden;margin:6px 0 12px}.pbar i{display:block;height:100%;background:var(--z-win);width:0;transition:width .4s}
.task{display:grid;grid-template-columns:24px minmax(0,1fr) auto;gap:12px;padding:12px 0;border-bottom:1px solid var(--z-line);align-items:start}
.task input[type=checkbox]{width:16px;height:16px;margin-top:3px;accent-color:#161714}.task label{display:block;font-weight:500}.task small{display:block;color:var(--z-muted);font-size:12.5px}
.due{font-size:12px;color:var(--z-muted);white-space:nowrap}.task .sub{grid-column:2/4}.ctl{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:8px}.ctl .z-note{margin:0}
fieldset{min-width:0}legend{float:left;width:100%;padding:0;font-weight:600;color:var(--z-ink)}legend+*{clear:both}.opt{display:flex;gap:10px;align-items:flex-start;padding:4px 0;color:var(--z-body)}.opt input{margin-top:4px;accent-color:#161714}
.scroll{overflow-x:auto;margin-bottom:20px}.scroll table{border-collapse:collapse;width:100%;font-size:13px}.scroll th,.scroll td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid var(--z-line)}.scroll th{font-weight:600}.scroll td{color:var(--z-body)}td.nw{white-space:nowrap}.ok{color:var(--z-win);font-weight:600}
@media (prefers-reduced-motion:reduce){.pbar i{transition:none}}
/* SHARED:BEGIN v1 css */
/* Shared page parts: the one theme, header, hero, tab bar, deal tiles, section heading, review bar, row table and dialogs
   of the three pages. A template adds only the classes of its own content, and takes every colour from the --z-* variables. */
:root{color-scheme:light;--z-bg:#fff;--z-soft:#f9fafb;--z-line:#d1d5db;--z-ink:#161714;--z-body:#4b5563;--z-muted:#6b7280;--z-accent:#fe7f50;--z-win:#1f6b3a;--z-loss:#b91c1c;--z-rep:#2f7a78;--z-link:#1d4ed8;--z-part:#b45309}
*{box-sizing:border-box}
body{margin:0;background:var(--z-bg);color:var(--z-ink);font:14px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-wrap:anywhere}
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}@media(max-width:700px){.wrap{padding:0 18px}}
main.wrap{min-width:0;padding-top:24px;padding-bottom:96px}
main h2{margin:0;font-size:16px;font-weight:700;line-height:1.4}main h3{margin:0;font-size:14px;font-weight:600;line-height:1.4}
main p{margin:0;color:var(--z-body)}main a{color:var(--z-link);text-decoration:underline;text-underline-offset:2px}
:focus-visible{outline:2px solid var(--z-accent);outline-offset:2px}
.z-dark{background:#161714;color:#fff;font-family:"Instrument Sans",Inter,system-ui,sans-serif}
.z-hero{padding-top:40px;padding-bottom:32px}
.z-eyebrow{display:flex;gap:12px;align-items:center;margin:0 0 16px;text-transform:uppercase;letter-spacing:.04em;font-size:13px;font-weight:600}.z-eyebrow::before{content:"";width:8px;height:8px;flex:none;background:var(--z-accent)}
.z-dark h1{margin:0;font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1.1;letter-spacing:-.03em}.z-acc{color:var(--z-accent)}
.z-sub{margin:14px 0 0;max-width:90ch;font-size:15.5px;color:#c3c6bb}.z-sub:empty,.z-eyebrow:empty{display:none}
.z-state{display:inline-flex;align-items:center;height:22px;padding:0 9px;margin-left:12px;border:1px solid rgba(255,255,255,.3);border-radius:99px;font:600 11.5px Inter,sans-serif;letter-spacing:0;vertical-align:middle}.z-state.published{border-color:#4ade80;color:#4ade80}
.z-nav{position:sticky;top:0;z-index:5;border-top:1px solid rgba(255,255,255,.18)}
#z-nav{display:flex;gap:6px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px;color:#c3c6bb}@media(max-width:860px){#z-nav{flex-wrap:nowrap;overflow-x:auto}}
.z-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;align-items:start;margin:0 0 16px}
.z-stat{border:1px solid var(--z-line);border-left:3px solid var(--z-accent);border-radius:10px;padding:14px 16px}.z-stat.won{border-left-color:var(--z-win)}.z-stat.lost{border-left-color:var(--z-loss)}
.z-stat .k{display:block;margin-bottom:6px;font-size:12px;color:var(--z-body)}.z-stat .z-num{height:auto;padding:0;border:0;border-radius:4px;background:none;font-size:18px;font-weight:700;line-height:1.3;color:var(--z-ink)}
.z-prog{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin:0 0 24px;padding:14px 20px;border:1px solid var(--z-line);border-radius:10px}.z-prog+.z-sh{margin-top:0}
.z-prog .bar{flex:1;min-width:160px;height:6px;border-radius:99px;overflow:hidden;background:var(--z-line)}.z-prog .bar i{display:block;height:100%;background:var(--z-win)}
.z-sh{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:24px 0 10px}.z-sh:first-child{margin-top:0}.z-sh .z-cnt{margin-left:auto}
.z-cnt{border:0;background:none;padding:0;font:inherit;font-size:12px;color:var(--z-muted);text-decoration:underline dotted;text-underline-offset:3px;cursor:pointer}.z-cnt[aria-pressed=true]{color:var(--z-ink);font-weight:600}
.z-note{margin:12px 0;font-size:13px;color:var(--z-muted)}
.z-head{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding-top:22px;padding-bottom:4px}
.z-logo svg{height:28px;width:auto;display:block}
.z-tools{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.z-btn{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:30px;padding:0 12px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit;font-size:12.5px;font-weight:500;line-height:1;white-space:nowrap;cursor:pointer}
.z-btn:hover{background:var(--z-soft)}.z-btn.pri{background:var(--z-ink);border-color:var(--z-ink);color:var(--z-bg)}.z-btn.pri:hover{opacity:.88}
.z-btn.sm{min-height:26px;padding:0 10px;font-size:12px}.z-btn[disabled]{opacity:.5;cursor:not-allowed}
.z-head .z-btn{min-height:36px;padding:0 16px;font-size:14px;background:transparent;color:var(--z-head-ink,#fff);border-color:color-mix(in srgb,var(--z-head-ink,#fff) 22%,transparent)}
.z-head .z-btn:hover{background:color-mix(in srgb,var(--z-head-ink,#fff) 10%,transparent)}
.z-head .z-btn.pri{background:var(--z-head-ink,#fff);border-color:var(--z-head-ink,#fff);color:var(--z-head-bg,#161714)}
.z-tab{display:flex;gap:9px;align-items:center;flex:none;white-space:nowrap;text-decoration:none;padding:6px 12px;border-radius:6px;color:inherit;font-weight:500;font-size:14.5px;cursor:pointer}
.z-tab::before{content:"";width:8px;height:8px;flex:none;background:transparent}
.z-tab[aria-current=page]{background:var(--z-head-ink,#fff);color:var(--z-head-bg,#161714)}.z-tab[aria-current=page]::before{background:var(--z-accent)}
.z-tab .z-n{font-size:12px;opacity:.7}.z-tab .z-tag{height:18px;color:inherit;border-color:currentColor;opacity:.75}
.z-msg{margin:12px 0;font-size:13px;line-height:1.5;color:var(--z-body)}.z-msg:empty{display:none}.z-msg.ok{color:var(--z-win)}.z-msg.err{color:var(--z-loss)}
.z-banner{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:12px 0;padding:10px 14px;background:var(--z-soft);border:1px solid var(--z-line);border-radius:8px;font-size:13px;color:var(--z-ink)}
.z-blk{background:var(--z-bg);border:1px solid var(--z-line);border-radius:10px;overflow:hidden;margin:0 0 20px}
.z-grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr)}
.z-hd{background:var(--z-soft);border-bottom:1px solid var(--z-line)}.z-hd .z-tag{padding:0 8px;margin-left:8px;vertical-align:middle;background:var(--z-bg)}.z-sub a{color:#fff;text-decoration:underline;text-underline-offset:2px}a.z-num{color:var(--z-link)}.z-qn{margin-left:2px}.z-hd span{padding:12px 20px;font-size:12px;font-weight:600;color:var(--z-ink)}.z-hd span+span{border-left:1px solid var(--z-line)}
.z-row{border-bottom:1px solid var(--z-line)}.z-row:last-child{border-bottom:0}
.z-c{min-width:0;padding:18px 20px;font-size:13px;line-height:20px;color:var(--z-body);overflow-wrap:anywhere}
.z-c1{grid-column:1}.z-c2{grid-column:2}.z-c3{grid-column:3}.z-c4{grid-column:4}
.z-c2,.z-c3,.z-c4{border-left:1px solid var(--z-line)}.z-nx{border-top:1px solid var(--z-line)}
.z-mr{display:flex;align-items:center;gap:6px;height:22px;white-space:nowrap;overflow:hidden}
.z-c>*{margin:0 0 8px}.z-c>:last-child{margin-bottom:0}.z-c p{margin:0}
.z-t{font-weight:600;color:var(--z-ink)}.z-fol{font-size:12px;color:var(--z-muted)}
.z-fb{display:grid;gap:6px}.z-c p+.z-fb{margin-top:8px}.z-fb button{display:flex;justify-content:space-between;align-items:center;gap:12px;width:100%;margin:0;padding:6px 10px;background:var(--z-soft);border:1px solid var(--z-line);border-left:3px solid color-mix(in srgb,var(--z-muted) 45%,var(--z-line));border-radius:8px;font:inherit;font-size:13px;line-height:20px;color:var(--z-muted);text-align:left;cursor:pointer}
.z-fb button:hover{background:var(--z-bg);border-color:var(--z-ink);color:var(--z-ink)}
.z-fb button[data-state=followed]{background:color-mix(in srgb,var(--z-win) 9%,var(--z-bg));border-color:color-mix(in srgb,var(--z-win) 35%,var(--z-bg));border-left-color:var(--z-win);color:var(--z-ink)}.z-fb button[data-state=followed] b{color:var(--z-win)}
.z-fb button[data-state=partly]{background:color-mix(in srgb,var(--z-part) 9%,var(--z-bg));border-color:color-mix(in srgb,var(--z-part) 35%,var(--z-bg));border-left-color:var(--z-part);color:var(--z-ink)}.z-fb button[data-state=partly] b{color:var(--z-part)}
.z-fb button[data-state=notFollowed]{background:color-mix(in srgb,var(--z-loss) 9%,var(--z-bg));border-color:color-mix(in srgb,var(--z-loss) 35%,var(--z-bg));border-left-color:var(--z-loss);color:var(--z-ink)}.z-fb button[data-state=notFollowed] b{color:var(--z-loss)}
.z-fb button[data-state]:hover{border-color:var(--z-ink)}
.z-fb b{flex:none;font-weight:600;color:var(--z-ink);white-space:nowrap;text-decoration:underline dotted;text-underline-offset:3px}
.z-links{display:flex;gap:4px 12px;flex-wrap:wrap;font-size:12px}.z-c a,.z-mbox a{color:var(--z-link);text-decoration:underline;text-underline-offset:2px}
.z-chip{display:inline-flex;align-items:center;flex:none;height:22px;padding:0 9px;border-radius:99px;font-size:11.5px;font-weight:600;line-height:1}
.z-chip.won{background:color-mix(in srgb,var(--z-win) 14%,var(--z-bg));color:var(--z-win)}.z-chip.lost{background:color-mix(in srgb,var(--z-loss) 10%,var(--z-bg));color:var(--z-loss)}
.z-chip.open{background:color-mix(in srgb,var(--z-accent) 16%,var(--z-bg));color:color-mix(in srgb,var(--z-accent) 62%,#000)}
.z-tag{display:inline-flex;align-items:center;flex:none;height:20px;padding:0 8px;border:1px solid var(--z-line);border-radius:4px;font-size:11px;font-weight:600;line-height:1;color:var(--z-muted);white-space:nowrap}
.z-tag.ok{color:var(--z-win);border-color:var(--z-win)}.z-tag.bad{color:var(--z-loss);border-color:var(--z-loss)}.z-tag.warn{color:color-mix(in srgb,var(--z-accent) 62%,#000);border-color:var(--z-accent)}
.z-lh{font-size:11px;font-weight:700;color:var(--z-muted)}.z-lh.won{color:var(--z-win)}.z-lh.lost{color:var(--z-loss)}.z-lh.open{color:color-mix(in srgb,var(--z-accent) 62%,#000)}
.z-na{color:var(--z-muted);font-size:13px}.z-c>.z-na{display:block}
.z-num{display:inline-flex;align-items:center;flex:none;height:22px;padding:0 9px;border:1px solid var(--z-line);border-radius:6px;background:none;font:inherit;font-size:12px;line-height:1;color:var(--z-body);text-decoration:underline dotted;text-underline-offset:3px;cursor:pointer}
span.z-num{text-decoration:none;cursor:default}.z-num[aria-expanded=true]{background:var(--z-soft);color:var(--z-ink)}
.z-list{list-style:none;padding:8px 10px;background:var(--z-soft);border-radius:6px;font-size:12.5px}.z-list li+li{margin-top:4px}.z-list small{color:var(--z-muted);font-size:12px;margin-left:6px}
.z-more{display:block;border:0;background:none;padding:0;margin-top:4px;font:inherit;font-size:12px;color:var(--z-ink);text-decoration:underline;cursor:pointer}
.z-q{margin:8px 0 0;padding:0 0 0 10px;border-left:2px solid var(--z-line)}.z-q p{color:var(--z-ink)}
.z-by{display:flex;gap:2px 8px;flex-wrap:wrap;align-items:center;margin-top:2px;font-size:12px;color:var(--z-muted)}.z-by a{color:var(--z-link)}
/* A suggestion is a small card: a colour border on the left, the action label, the text, the buttons. */
.z-ln{padding:8px 10px 9px 11px;background:var(--z-bg);border:1px solid var(--z-line);border-left:3px solid var(--z-accent);border-radius:8px}.z-ln.rep{border-left-color:var(--z-rep)}.z-ln.ok{border-left-color:var(--z-win)}.z-ln.rej{border-left-color:var(--z-muted)}
.z-la{display:block;margin:0 0 3px;font-size:10.5px;font-weight:700;line-height:16px;letter-spacing:.06em;text-transform:uppercase;color:color-mix(in srgb,var(--z-accent) 62%,#000)}.z-ln.rep .z-la{color:var(--z-rep)}.z-ln.rej .z-la{color:var(--z-muted)}.z-ln.rej .z-lt{color:var(--z-muted);text-decoration:line-through}.z-lt .z-tag{margin-left:8px;vertical-align:1px;text-decoration:none}
.z-rv{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:6px}
.z-ln textarea{display:block;width:100%;min-height:72px;box-sizing:border-box;padding:6px 8px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit}
.z-err{flex-basis:100%;font-size:12px;color:var(--z-loss)}
.z-modal{position:fixed;inset:0;z-index:30;display:flex;align-items:flex-start;justify-content:center;padding:10vh 16px;overflow-y:auto;background:rgba(22,23,20,.5)}.z-modal[hidden]{display:none}
.z-mbox{box-sizing:border-box;width:100%;max-width:520px;padding:24px;border-radius:8px;background:var(--z-bg);color:var(--z-ink);font-size:14px;line-height:1.5}.z-mbox.wide{max-width:820px}
.z-mbox h3{margin:0 0 8px;font-size:18px;font-weight:600}.z-mbox p{margin:0 0 8px;color:var(--z-body)}.z-mbox .z-acts{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:20px}.z-mbox .z-btn{min-height:34px;padding:0 14px;font-size:13.5px}.z-mbox .z-btn.sm{min-height:28px;padding:0 10px;font-size:12.5px}
.z-mbox pre{margin:12px 0 0;padding:10px;white-space:pre-wrap;background:var(--z-soft);border:1px solid var(--z-line);border-radius:6px;font:13px/1.5 ui-monospace,Menlo,monospace}
.z-vrow{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--z-line)}.z-vrow:first-child{border-top:1px solid var(--z-line)}
.z-vrow small{display:block;font-size:12.5px;color:var(--z-muted)}.z-vrow .z-rv{margin:0;justify-content:flex-end}
/* The evidence panel: the one dialog, drawn as a full-height drawer on the right. */
.z-modal.dw{padding:0;justify-content:flex-end;align-items:stretch;overflow:hidden}
.z-mbox.dw{display:flex;flex-direction:column;width:480px;max-width:100%;height:100%;padding:0;border-radius:0;overflow:hidden}
.z-dh{display:flex;gap:12px;align-items:flex-start;justify-content:space-between;padding:20px 24px 14px;border-bottom:1px solid var(--z-line)}.z-dh>div{min-width:0}.z-dh h3{margin:0 0 8px}
.z-x{flex:none;width:32px;height:32px;padding:0;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit;font-size:20px;line-height:1;cursor:pointer}.z-x:hover{background:var(--z-soft)}
.z-db{flex:1;min-height:0;overflow-y:auto;padding:16px 24px 32px;font-size:13px}.z-db h4{margin:0 0 8px;font-size:15px;font-weight:600;line-height:1.4}.z-db h4 small{margin-left:8px;font-size:12px;font-weight:500;color:var(--z-muted)}
.z-db .z-lh{display:block;margin:18px 0 6px}.z-db .z-list{margin:0;padding:10px 12px}.z-db .z-list li{display:flex;flex-wrap:wrap;gap:0 8px;align-items:baseline}.z-db .z-list small{margin-left:0}
.z-fi{display:block;width:100%;min-height:34px;margin:0 0 10px;padding:0 10px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit;font-size:13px}.z-db .z-more{margin-top:10px}.z-db .z-q{margin:0 0 14px}.z-db .z-note{margin:0 0 8px}
.z-seg{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 18px}
.z-seg button{min-height:28px;padding:0 10px;border:1px solid var(--z-line);border-radius:99px;background:var(--z-bg);color:var(--z-body);font:inherit;font-size:12px;font-weight:500;line-height:1;white-space:nowrap;cursor:pointer}
.z-seg button:hover{background:var(--z-soft);color:var(--z-ink)}.z-seg button[aria-pressed=true]{background:var(--z-ink);border-color:var(--z-ink);color:var(--z-bg)}
.z-rp{margin:8px 0 0 12px;padding:8px 10px;background:var(--z-soft);border-radius:6px}.z-rp .z-lh{margin:0 0 2px}.z-rp p{margin:0;color:var(--z-ink)}
@media(max-width:600px){.z-mbox.dw{width:100%}}
.z-df{margin-top:12px;padding:10px 12px;max-height:40vh;overflow:auto;background:var(--z-soft);border:1px solid var(--z-line);border-radius:6px;font-size:13px}.z-df ul{margin:4px 0 8px;padding-left:18px}.z-ch{margin:0 0 8px}.z-ch b{display:block}.z-ch p{margin:2px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;color:var(--z-ink)}.z-ch .z-lh{display:inline-block;min-width:48px;margin-right:6px}
@media(max-width:860px){.z-grid{display:block}.z-hd span+span{display:none}.z-row{border-bottom:6px solid var(--z-soft)}.z-c{border-left:0;border-top:0;border-bottom:1px solid var(--z-line)}.z-c:last-child{border-bottom:0}
.z-c[data-l]::before{content:attr(data-l);display:block;margin-bottom:6px;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--z-muted)}
.z-mr{height:auto;min-height:22px;flex-wrap:wrap;white-space:normal}.z-vrow{grid-template-columns:auto minmax(0,1fr)}.z-vrow .z-rv{grid-column:1/3;justify-content:flex-start}}
@media(max-width:480px){.z-tools{display:grid;grid-template-columns:1fr 1fr;width:100%}}
@media print{.z-head,.z-nav,.z-prog,.z-modal,.z-rv,.z-msg,.z-banner,.z-more,.z-sh .z-btn{display:none!important}.z-dark{background:#fff;color:#161714}.z-hero{padding-top:0}.z-sub{color:#4b5563}.z-state{border-color:#6b7280}.z-row{break-inside:avoid}}
/* SHARED:END css */
</style>
</head>
<body>
<!-- SHARED:BEGIN v1 header -->
<div class="z-dark">
<header class="wrap z-head"><span class="z-logo" aria-label="Zime"><svg xmlns="http://www.w3.org/2000/svg" viewBox="-0.4 2.1 4176.4 1390.3" width="418" height="139"><path d="M592 114l-64 8-59 13-48 15-42 17-32 16-45 26-59 41-53 47-41 44-39 52-24 39-36 72-20 55-10 33-9 40-10 73 0 94 9 65 13 58 21 63 26 58 14 25 21 35 42 58 40 44 40 36 49 37 44 28 72 36 55 20 39 11 38 8 69 10 93 0 74-10 51-12 65-22 58-26 59-35 56-41 44-40 38-43 38-50 31-51 31-63 20-56 16-60 10-65 1-40-1-82-6-52-7-33-19-67-11-31-15-33-18-35-21-35-27-40-85 0-365 366 2 18-4 21-4 9-15 17-10 9-19 6-13 2-23-5-8-3-8-6-18-19-6-21-1-15 3-16 4-11 13-15 13-11 23-7 25 1 366-365 0-85-52-35-42-23-43-20-60-21-51-13-56-10-40-3zM684 242l47 6 51 11 37 12 19 8 56 28 14 13 5 15-5 16-11 12-13 5-10 0-58-28-37-14-43-12-45-7-51-1-50 1-43 7-46 12-44 17-37 18-49 32-31 26-27 26-32 39-31 48-21 40-12 31-10 33-5 23-8 51 0 81 7 52 17 60 23 52 15 28 18 27 15 21 23 26 22 22 38 32 24 17 46 26 30 13 43 16 47 10 40 5 87-1 46-7 41-11 33-12 39-18 32-19 37-26 30-25 19-19 22-26 27-36 15-26 21-40 20-55 7-31 5-25 4-40-1-62-3-33-6-33-15-52-18-42-17-32-4-15 6-17 10-10 6-3 9-3 6 1 12 4 7 6 7 11 27 51 16 46 15 64 7 55 2 46-5 53-8 48-7 30-20 58-30 57-18 30-44 55-33 34-29 25-43 32-76 40-21 8-52 15-37 9-61 6-42 2-52-5-48-8-29-7-57-20-58-30-30-18-55-44-34-33-25-29-32-43-40-76-8-21-15-52-9-39-6-56-2-43 5-53 8-48 7-30 12-37 9-20 29-58 18-30 45-56 36-37 24-20 32-24 32-20 56-29 33-12 50-14 53-9 55-5zM665 465l25 3 33 7 18 10 8 10 4 14-4 14-8 10-11 6-12 2-25-7-27-4-54 0-29 6-27 9-20 9-20 12-32 26-28 32-14 22-8 17-9 24-7 37-1 32 2 32 7 30 12 31 15 25 16 22 26 27 22 16 27 15 31 12 31 7 33 2 36-2 30-6 41-18 34-22 17-16 17-19 12-15 12-19 9-19 8-22 7-33 1-26-1-37-5-25-5-16-1-7 3-13 7-11 11-7 14-3 13 5 12 13 6 12 7 36 4 31 1 27-8 52-4 19-12 33-17 33-7 11-29 36-13 13-15 14-25 19-30 16-34 16-25 7-30 5-28 3-21 1-52-7-21-5-31-12-34-16-12-8-36-29-13-13-14-15-18-25-21-36-12-28-6-23-6-29-3-29-1-23 8-54 4-19 12-33 12-24 12-20 20-26 23-25 39-31 37-20 27-12 33-9 29-4 29-2z" fill="#ff8255"/><path d="M1151 81l-78 79 1 158 158 1 158-157-158-2-2-158z" fill="#4a9694"/><path d="M2164 257l1 147 88 1 91-1 1-73-1-74-93-1zM2804 490l-30 3-26 6-25 9-27 13-16 12-22 17-22 23-17 21-3 1-2-8-1-79-169 1-1 540 2 118 49 1 129-1 1-41 1-353 1-20 4-21 7-21 12-25 11-14 14-13 15-10 19-8 24-7 18-1 22 1 20 4 15 6 13 9 11 11 9 12 9 22 4 13 2 22 1 29 1 404 6 1 45 1 130-1 1-52 2-342 1-24 3-21 8-24 8-17 13-19 12-11 15-10 19-9 21-4 21-2 22 2 19 4 15 6 15 9 12 12 11 15 6 14 6 21 3 24 1 35 0 343 1 49 16 2 88 0 66-1 12-1 0-390-2-89-7-39-12-36-15-31-19-24-19-18-13-10-28-15-21-9-30-8-35-5-36-2-32 1-25 4-21 5-21 9-23 11-22 16-21 17-18 18-22 26-19-30-14-18-22-20-23-14-29-12-33-8-37-5zM3842 490l-41 3-33 6-35 10-32 14-26 14-33 23-29 26-23 25-28 42-18 36-12 31-9 38-5 34-3 39 1 39 5 40 4 24 9 34 11 28 18 35 18 27 22 27 26 25 25 18 27 17 31 15 30 10 31 7 34 5 37 2 38-1 51-6 49-13 42-19 40-25 30-29 15-18 15-23 25-48 11-28 2-10-22-1-135 0-12 22-16 18-21 18-24 13-22 8-25 5-40 1-26-2-28-8-25-11-21-15-16-17-12-21-10-27-7-34-3-23 1-8 55-1 421-1 2-13-1-57-11-69-10-34-10-27-17-34-15-24-19-25-29-31-21-17-27-18-32-16-19-8-28-8-26-5-39-4zM3872 628l23 4 22 8 18 11 15 14 15 22 12 25 12 38 3 11-1 5-186 1-107-2 0-9 4-21 9-28 16-27 22-22 26-16 26-10 35-5zM1808 508l-278 1-1 68 1 66 317 3-343 384 1 137 173 1 433-1 1-34-1-101-366-2 343-386 0-118-2-19zM2165 509l-1 435 1 223 178 0 2-17 0-96-1-545-81-1z" fill="#fff"/></svg></span>
<div class="z-tools"><button class="z-btn" id="b-refresh" type="button">Refresh</button><button class="z-btn" id="b-hist" type="button">Version history</button><button class="z-btn" id="b-export" type="button">Export</button><button class="z-btn pri" id="b-publish" type="button">Publish</button></div></header>
<div class="z-hero wrap"><p class="z-eyebrow" id="z-eb"></p><h1 id="z-h1"></h1><p class="z-sub" id="z-sub"></p></div></div>
<nav class="z-dark z-nav" aria-label="Sections"><div class="wrap" id="z-nav"></div></nav>
<main class="wrap"><div id="view"></div></main>
<!-- SHARED:END header -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
<script>
/* SHARED:BEGIN v1 js */
/* Shared page code for the battle card, playbook and learning path pages.
   Edit only in skill-shared/shared-parts.html, then run sync.py. Three names are global: TOOLS, Z, ZP.

   Z  the Zime tools. Every tool name and every argument or answer field name of the server is in Z and nowhere else.
     Z.get({versionId, outline, lines})  the page data of one version (the newest one when versionId is left out).
                                      lines: true reads the learning lines with their decisions and no quotes
     Z.versions()                     [{id, number, state, by, at, summary}], newest first
     Z.diff({versionId, baseId})      {added[], removed[], changed[{rowId, what, before, after}], unchanged}: the whole
                                      text of each change, never cut
     Z.review({ids, decision, text})  decision: approved | rejected | pending; text alone is an edit; {all: true, decision}
                                      decides every pending line. Answers [{id, status, by, at, text}]
     Z.restore({versionId})           makes a new version from an old one
     Z.publish({confirm})             preview {counts, where, replaces}; with confirm {url}
     Z.newData()                      {since, calls, callItems, reason, dealsChanged, dealsNew, document, upToDate}; calls,
                                      dealsChanged and document are null when Zime cannot check them
     Z.save(data, summary)            stores a chat-built page as a version. Safe to repeat for one build_id. {id, number, state}
     Z.build({confirm})               battle card only: the same card again, from the page's own range, deal pick, product
                                      and document. no confirm {credits, deals, calls}; with confirm {versionId}
     Z.status({versionId})            {done, failed}
     Every call throws {case, message}. case: not_added | declined | approval | signed_out | no_right | blocked |
     no_answer | too_large | nothing_approved | refused | other.
     Each tool refuses arguments it does not know. Z.call cuts every call to the list in ARGS.

   ZP  the page parts.
     ZP.init({data, render, blocks, title, subject})  call once. Draws the page with render() at once, wires the four
                                      header buttons, and switches the Zime features on when Claude hands over the
                                      connector: then it saves the build once and reads the decisions. blocks() returns
                                      the export list, title() the page title (the export file name is made from it).
                                      subject {name, id, type, stage} is only needed when it is not data.subject.
     ZP.data  ZP.tab  ZP.doc          the data on screen, the open tab key, "battle card" | "playbook" | "learning path"
     ZP.head({eyebrow, title, accent, sub, noVersion})  the hero: eyebrow, heading with the state pill, and the sub line made
                                      of the version number (not with noVersion) and the sub parts. A sub part "\n" starts a
                                      new line. render() calls it.
     ZP.tabs([{key, label, n, tag}], show)   hash tabs. show(key) draws the tab. The tab stays in the link.
     ZP.tiles()                       the deal count tiles: Deals, Won and Lost (TILES names them; TILE_WORD puts "deals" after
                                      the number). A tile's number opens its deals in the side panel
     ZP.dealCount(n, word, title, ids)  a count that opens ZP.dealsPanel(title, ids). No deal list is drawn inside the page
     ZP.dealsPanel(title, ids)        the side panel with a deal list: name (a link to Pipeline review), outcome, stage and
                                      close date. 100 deals at a time with "Show more", and a name filter above 20 deals
     ZP.actionLabel(line)             what approving the line does: "Add to battle card", "Ask reps to do this better"...
                                      (ACT maps line.action). '' on a learning path, which has no review
     ZP.sectionHead(title, rows, tag) a section heading. With rows: "x of y reviewed" (a click shows only the rows that
                                      need review) and "Approve all". A learning path has no review, so no count
     ZP.reviewBar(rows)               "x of y suggestions reviewed", "Needs review (n)", "Approve all". '' when the
                                      page has no review. ZP.tabs puts it at the top of every tab that did not place it
     ZP.keep(row)  ZP.needsNote()     true when the row passes the needs review filter; the banner shown while it is on
     ZP.cols(rows)                    the four column headings
     ZP.rowGrid(rows, cols)           one table block: heading line plus ZP.row(row, cols) per row
     ZP.row(row, cols)                one four-column row with a line per side (won, lost, open). The side's chip is
                                      drawn once, in column 2 beside the deal count. Columns 2 and 3 show the side's
                                      summary; the quotes are in the evidence panel
     ZP.chip(side)  ZP.na()           the Won, Lost, Open chip and the one N/A
     ZP.panel(row, side, state)       the evidence panel, a drawer on the right: the row title, the side's chip, the deals
                                      (each a link to its Pipeline review page) and every quote with the rep reply under
                                      it. state: all | followed | partly | notFollowed. The three "followed" bars and the
                                      deal count beside the chip open it
     ZP.cut(text, n)                  the text cut to about n characters at a word boundary, with "..."
     ZP.quote(q, withChip)            one quote with speaker, deal link, date and call link
     ZP.replyOf(q)                    the rep reply of a quote as a quote of its own: "Rep" when the reply names no
                                      speaker, and no time when the reply has none (never the customer's)
     ZP.num(n, word, list)            a clickable count. list: [{t, url, sub}] or a function giving it (opens under the
                                      count, in the same cell), "#tab" (jumps there) or an https link (opens it)
     ZP.dealItems(ids, bare)          the list for ZP.num from deal ids. bare: without the outcome word
     ZP.review(line)                  one learning line with Approve, Reject, Edit, Undo (learning path: Edit only). An
                                      edited line carries a grey "Edited" tag (line.edited), never who or when
     ZP.learning(cell, lines, label)  row-level lines into a cell: a line with a side gets that side's label, the rest
                                      go under label when one is given (the row grid gives none: the card's own
                                      action label says what the line is)
     ZP.reviewAll(lines, decision)    one call for many lines, for "Approve all"
     ZP.lines(sections)               every learning line as {line, row, side}
     ZP.why()                         why review and the Zime buttons are off, or ''
     ZP.link(text, url)  ZP.btn(text, cls, fn)  ZP.plural(n, word)  ZP.safe(url)  ZP.cap(text)  ZP.SIDES  ZP.SRC
     ZP.list(words)                   "a, b and c"
     ZP.sideLabel(side)               "Learning from wins" | "Learning from losses" | "Learning from open deals"
     ZP.modal(build, wide)  ZP.closeModal()       the one dialog. wide: true for the wide box, 'dw' for the drawer
     ZP.redraw()                      draw the open tab again
     ZP.reload()                      read ZP.data again after it was changed in place (deals, links), then draw the page
     ZP.dialogs                       {refresh, history, exportOpen, publish}
     ZP.err(e)  ZP.say(text, kind)    the message for a failed call; the status line (kind: ok | err)
     ZP.rowBlocks(sections)           export blocks for row sections, following the one export rule
     ZP.exportAs(fmt)                 pdf | docx | md, made from blocks()
     ZP.saveFile(name, data, mime)    save through Claude, or a plain download when the page is a local file
     ZP.sync()                        read the decisions from Zime again; redraws only what changed
     ZP.fmtDate(d)  ZP.ts(sec)  ZP.el(tag, cls, text)  ZP.clamp(text)

   Review decisions (status, by, at) live in Zime only. The page data does not carry them: they are read after load. */
const TOOLS = { get: 'artifact_get', versions: 'artifact_versions', diff: 'artifact_diff', review: 'artifact_review',
  restore: 'artifact_restore', publish: 'artifact_publish', newData: 'artifact_new_data', save: 'artifact_save',
  build: 'artifact_build', status: 'artifact_status' };
const Z = {}, ZP = {};
(() => {
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined && x !== null) e.textContent = x; return e; };
  const DOC = { battle_card: 'battle card', playbook: 'playbook', learning_path: 'learning path' };
  const SIDES = ['won', 'lost', 'open'];
  const SIDE = { won: ['Won', 'Learning from wins'], lost: ['Lost', 'Learning from losses'], open: ['Open', 'Learning from open deals'] };
  /* A row from calls carries no source tag: the column heading says it. */
  const SRC = { doc: 'Your document', calls: '', web: 'Public web' };
  const CHECK = { confirmed: ['Confirmed by calls', 'ok'], missing: ['Missing from document', 'warn'], contradicted: ['Calls disagree', 'bad'], unused: ['Not heard on calls', ''] };
  const STATE = { published: 'Published', draft: 'Draft', generating: 'Building', archived: 'Archived' };
  const MSG = {
    not_added: 'Zime is not connected in your Claude. Nothing was saved. 1. Open Claude Settings, Connectors and add Zime. 2. If Zime is not listed, open Zime, Agents, MCP. 3. Reload this page.',
    signed_out: 'You are signed out of Zime. Nothing was saved. 1. Open Claude Settings, Connectors. 2. Reconnect Zime. 3. Try again.',
    declined: 'Zime is switched off for this page in your Claude. Nothing was saved. Allow Zime when Claude asks, or turn it on for this page, then reload.',
    approval: 'Claude needs your approval to use Zime here. Nothing was saved. Press the button again and choose Allow when Claude asks.',
    no_right: 'Your Zime account cannot do this. Nothing was saved. Ask your company admin.',
    blocked: 'This Zime action is not available to you in Claude. Nothing was saved.',
    no_answer: 'Zime did not answer. Try again in a minute.',
    timeout: 'Zime took too long to answer. Try again in a minute.',
    too_large: 'The answer from Zime is too large for this page to read. Open this in your Claude chat instead.',
    nothing_approved: 'Nothing to publish yet. No line is approved. Click Approve on the lines you want, then press Publish again.',
  };
  const ADMIN = 'Only a company admin can publish. Nothing was published. Ask your admin.';
  let O = {}, D = null, mcp = null, dl = null, deals = {}, built = {}, viewing = null, wait = false, needs = false, live = [], H = {};
  const safe = (u) => /^https:\/\//.test(u || '');
  const plural = (n, w) => n + (w ? ' ' + w + (n === 1 ? '' : 's') : '');
  const list = (a) => (a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);
  /* A summary made from a quote: about n characters, cut at a word boundary. */
  const cut = (text, n) => {
    const t = String(text || '').replace(/\s+/g, ' ').trim(); if (t.length <= n) return t;
    const s = t.slice(0, n + 1), i = s.lastIndexOf(' ');
    return (i > n * 0.6 ? s.slice(0, i) : s.slice(0, n)).replace(/[\s.,;:!?-]+$/, '') + '...';
  };
  const day = (d) => String(d || '').slice(0, 10);
  const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  const link = (t, u) => { if (!safe(u)) return el('span', '', t); const a = el('a', '', t); a.href = u; a.target = '_blank'; a.rel = 'noopener noreferrer'; return a; };
  const btn = (t, cls, fn) => { const b = el('button', 'z-btn ' + (cls || ''), t); b.type = 'button'; b.onclick = fn; return b; };
  const sidesOf = (r) => SIDES.filter((k) => r[k] && (r[k].say || (r[k].quotes || []).length || (r[k].rep && r[k].rep.followed)));
  const custOf = (x) => (x.quotes || []).filter((q) => q.role !== 'rep');
  /* How far reps followed the line, as three counts: [label, key in rep.followed]. The page and the exports use this one list. */
  const FOL = [['Followed', 'followed'], ['Partially followed', 'partly'], ['Not followed', 'notFollowed']];
  /* A rep reply as a quote of its own. It never takes the customer's name or time: with no speaker it is "Rep", with no
     time of its own it has none. */
  const REP = 'Rep';
  const replyOf = (q) => Object.assign({}, q, q.reply, { role: 'rep', speaker: q.reply.speaker || REP, sec: q.reply.sec == null ? null : q.reply.sec, noTime: q.reply.sec == null, reply: null });
  const repsOf = (x) => (x.quotes || []).flatMap((q) => (q.role === 'rep' ? [q] : q.reply && q.reply.text ? [replyOf(q)] : []));
  /* The deals behind each of the three counts: {followed: [ids], partly: [ids], notFollowed: [ids]}, or null when the data
     does not say. First rep.followed.byState. Else the state Zime puts on each rep reply (reply.followed), the best
     one per deal, as Zime counts. Either is used only when it gives every count its exact number of deals. */
  const RANK = { followed: 3, partly: 2, notFollowed: 1 };
  const splitOf = (x) => {
    const f = x.rep && x.rep.followed; if (!f) return null;
    const ok = (m) => (m && typeof m === 'object' && FOL.every((s) => Array.isArray(m[s[1]]) && m[s[1]].length === (f[s[1]] || 0)) ? m : null);
    const best = {}, m = { followed: [], partly: [], notFollowed: [] };
    (x.quotes || []).forEach((q) => { const c = q.reply && q.reply.followed; if (RANK[c] && !(RANK[best[q.dealId]] >= RANK[c])) best[q.dealId] = c; });
    Object.keys(best).forEach((id) => m[best[id]].push(id));
    return ok(f.byState) || ok(m);
  };

  /* Zime tools */
  function fail(e) {
    if (e && e.case) return e;
    let code = String((e && (e.code || e.error || e.name)) || ''), m = String((e && e.message) || '');
    const i = m.indexOf('{'); if (i >= 0) { try { const j = JSON.parse(m.slice(i)); code += ' ' + (j.error || j.code || ''); m = j.message || m; } catch (x) { /* keep the text as it is */ } }
    const both = code + ' ' + m;
    /* One case per thing the viewer can do about it. The codes are Claude's own, then the Zime server's. */
    const c = /nothing_approved|nothing_to_publish|no approved/i.test(both) ? 'nothing_approved'
      : /not_in_manifest|consent_required/i.test(code) ? 'declined'
        : /approval_required/i.test(code) ? 'approval'
          : /held_export/i.test(code) ? 'held'
            : /response_too_large/i.test(code) ? 'too_large'
              : /cancelled/i.test(code) ? 'timeout'
                : /server_not_connected|server_not_found|selection_required|not_granted|capability_disabled|capability_removed/i.test(both) ? 'not_added'
                  : /needs_reauth|unauthori[sz]ed/i.test(both) ? 'signed_out'
                    : /blocked_by_policy/i.test(code) ? 'blocked'
                      : /forbidden|admin_required/i.test(both) ? 'no_right'
                        : /invalid_argument|invalid_date_range|file_not_saved/i.test(code) && m ? 'refused'
                          : /server_unavailable|upstream_error|rate_limited|timeout|timed out|abort/i.test(both) ? 'no_answer' : 'other';
    /* held: Claude's own sentence for the viewer. refused: the server's own sentence. */
    return { case: c, message: MSG[c] || (c === 'held' && m) || (c === 'held' ? MSG.not_added : c === 'refused' ? m : 'Zime could not do that' + (m ? ': ' + m.slice(0, 200).replace(/\.$/, '') : '') + '. Nothing was saved.') };
  }
  const vid = () => (D.version && D.version.id) || undefined;
  const DECISION = { approved: 'approve', rejected: 'reject', pending: 'undo' };
  /* The arguments each tool takes, as the server registers them. */
  const ARGS = {
    build: ['kind', 'subject', 'subject_id', 'start_date', 'end_date', 'outcomes', 'stages', 'mode', 'document_id', 'product', 'confirm'],
    status: ['kind', 'version_id'],
    save: ['kind', 'subject', 'title', 'build_id', 'built_at', 'content', 'subject_type', 'subject_id', 'stage', 'change_summary'],
    get: ['kind', 'subject', 'subject_id', 'version_id', 'stage', 'start_date', 'end_date', 'product', 'quotes', 'outline'],
    versions: ['kind', 'subject', 'subject_id', 'stage'],
    diff: ['kind', 'version_id', 'against'],
    review: ['kind', 'version_id', 'decisions', 'all_pending'],
    restore: ['kind', 'version_id'],
    publish: ['kind', 'version_id', 'confirm'],
    newData: ['kind', 'version_id'],
  };
  const READS = ['get', 'versions', 'diff', 'status', 'newData'];
  const card = () => D.kind === 'battle_card';
  const base = () => String((D.links && D.links.base) || '').replace(/\/+$/, '');
  const abs = (u) => (safe(u) ? u : base() && /^\/(?!\/)/.test(u || '') ? base() + u : '');
  const some = (v) => (Array.isArray(v) && v.length ? v : undefined);
  /* The page's own scope: a battle card is named by its competitor and counted in its date range and product; a
     playbook or learning path is named by subject, type and stage. */
  const scope = () => {
    const s = O.subject || D.subject || {}, r = D.range || {}, id = s.id == null || String(s.id).length > 40 ? undefined : String(s.id);
    if (!card()) return { kind: D.kind, subject: s.name, subject_type: s.type, stage: s.stage, save_id: id };
    return { kind: D.kind, subject: s.name, subject_id: id, start_date: r.from && r.to ? day(r.from) : undefined, end_date: r.from && r.to ? day(r.to) : undefined, product: product() };
  };
  /* One product the user typed can stand for several product names. The words every name shares bring the same
     names back, and Z.build checks the answer. */
  const products = () => some(D.closedDeals && D.closedDeals.products) || [];
  const product = () => {
    if (typeof D.product === 'string' && D.product) return D.product;
    const p = products(), has = (n, w) => (' ' + n.toLowerCase().replace(/[^a-z0-9]+/g, ' ') + ' ').indexOf(' ' + w + ' ') >= 0;
    return p.length < 2 ? p[0] : p[0].toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim().split(' ').filter((w) => p.every((n) => has(n, w))).join(' ') || p[0];
  };
  Z.server = 'Zime';
  Z.call = async (name, args) => {
    if (!mcp) throw fail({ code: 'server_not_connected' });
    const all = Object.assign(scope(), args), send = {};
    if (name === 'save') all.subject_id = all.save_id;
    ARGS[name].forEach((k) => { if (all[k] !== undefined && all[k] !== null && all[k] !== '') send[k] = all[k]; });
    let p;
    /* Only a read gets a time limit: a call that is cut off may still have run. */
    try { p = (await mcp.callTool(Z.server, TOOLS[name], send, READS.indexOf(name) < 0 ? { cache: false } : { cache: false, signal: AbortSignal.timeout(120000) })).payload; } catch (e) { throw fail(e); }
    if (typeof p === 'string') { try { p = JSON.parse(p); } catch (e) { /* plain text */ } }
    if (!p || typeof p !== 'object') return p;
    if (p.error || p.status === 'error' || p.status === 'no_match') throw fail({ code: p.error || p.code || p.status, message: p.message || (p.status === 'no_match' ? 'Zime found no match for this name' : '') });
    if (p.status === 'multiple_matches') throw Object.assign(fail({ message: 'Zime found more than one match for this name' }), { candidates: p.candidates || [] });
    return p.data !== undefined ? p.data : p.items !== undefined ? p.items : p;
  };
  Z.ver = (v) => ({ id: v.version_id || v.id, number: v.number, state: v.state || 'draft', by: v.built_by || '', at: v.built_at || '', summary: v.summary || '' });
  /* A battle card outline carries no decisions, so its lines are read from the full answer with no quotes. */
  Z.get = (a) => Z.call('get', { version_id: a && a.versionId, outline: (a && (a.outline || (a.lines && !card()))) || undefined, quotes: a && a.lines && card() ? 0 : 10 });
  Z.versions = () => Z.call('versions', {}).then((r) => ((r && r.versions) || []).map(Z.ver).sort((a, b) => b.number - a.number));
  Z.diff = (a) => Z.call('diff', { version_id: a.versionId, against: a.baseId }).then((r) => ({
    added: (r.added || []).map((x) => x.title || x), removed: (r.removed || []).map((x) => x.title || x), unchanged: r.unchanged || 0,
    changed: (r.changed || []).map((x) => (typeof x === 'string' ? { what: x } : { rowId: x.rowId, what: FIELD[x.field] || cap(String(x.field || 'Text')), before: String(x.before || ''), after: String(x.after || '') })) }));
  Z.review = async (a) => {
    if (a.all) return ((await Z.call('review', { version_id: vid(), all_pending: a.decision === 'rejected' ? 'reject' : 'approve' })) || {}).lines || [];
    const ids = [...new Set(a.ids)], out = [];
    /* One call takes at most 200 decisions. */
    for (let i = 0; i < ids.length; i += 200) {
      const r = await Z.call('review', { version_id: vid(), decisions: ids.slice(i, i + 200).map((id) => (a.text !== undefined ? { id, decision: 'edit', edited_text: a.text } : { id, decision: DECISION[a.decision] })) });
      out.push(...((r && r.lines) || []));
    }
    return out;
  };
  const FIELD = { title: 'Title', text: 'Text' };
  Z.restore = (a) => Z.call('restore', { version_id: a.versionId }).then(Z.ver);
  Z.publish = (a) => Z.call('publish', { version_id: vid(), confirm: a.confirm ? true : undefined }).then((r) => ({ counts: r.counts || {}, where: r.appears_in || '', replaces: !!r.replaces_earlier, url: r.open_in_zime || abs(r.open_path || (a.confirm && D.links && D.links.open_path) || '') }));
  Z.newData = () => Z.call('newData', { version_id: vid() }).then((r) => ({
    since: day(r.built_at || D.builtAt), calls: r.new_calls ? r.new_calls.count : null, reason: r.reason || '', upToDate: r.up_to_date === true,
    callItems: ((r.new_calls && r.new_calls.items) || []).map((c) => ({ t: c.deal_name || 'Call', sub: ZP.fmtDate(c.date), url: abs(c.path) })),
    dealsChanged: r.deals ? (r.deals.changed || []).length : null, dealsNew: r.deals ? (Array.isArray(r.deals.new) ? r.deals.new.length : r.deals.new || 0) : 0,
    document: r.document ? !!r.document.changed : null }));
  Z.save = (data, summary) => Z.call('save', { title: String(O.title()).slice(0, 200), build_id: data.build_id, built_at: data.builtAt, change_summary: summary ? String(summary).slice(0, 300) : undefined, content: data }).then(Z.ver);
  /* The same card again: range, deal pick, product and document come from the page data, so a refresh never builds
     another card. The document of the first answer is sent again with the yes. */
  let planDoc;
  Z.build = async (a) => {
    const f = D.filter || {}, doc = D.document || {}, m = { redline: 'redline', upload: 'upload', document: 'redline' }[D.mode] || 'build';
    const args = { confirm: a.confirm ? true : undefined, outcomes: some(f.outcomes), stages: some(f.stages), mode: m, document_id: m === 'build' ? undefined : doc.id || doc.document_id || (a.confirm && planDoc) || undefined };
    if (m === 'upload' && !args.document_id) args.mode = 'redline';
    let r;
    try { r = await Z.call('build', args); } catch (e) {
      /* Several card files in Zime Documents: take the one this card was checked against, by name. */
      const hit = args.mode !== 'build' && !args.document_id && doc.name ? (e.candidates || []).filter((x) => x.document_id && (x.file_name === doc.name || x.title === doc.name)) : [];
      if (hit.length !== 1) throw e.candidates && args.mode !== 'build' ? fail({ message: 'Zime Documents holds more than one battle card file for this competitor. Refresh from your Claude chat and pick the file there' }) : e;
      r = await Z.call('build', Object.assign(args, { document_id: hit[0].document_id }));
    }
    const want = products(), got = (r.product && r.product.names) || [];
    if (want.length && typeof D.product !== 'string' && (got.length !== want.length || want.some((n) => got.indexOf(n) < 0))) throw fail({ message: 'this card is limited to ' + want.join(', ') + ' and Zime no longer finds exactly these products. Refresh from your Claude chat' });
    if (!a.confirm) planDoc = r.document_id;
    return { versionId: r.version_id, credits: r.cost ? r.cost.credits : null, available: r.cost && r.cost.credits_available != null ? r.cost.credits_available : null, deals: r.selection ? r.selection.deals : null, calls: r.selection ? r.selection.calls : null };
  };
  Z.status = (a) => Z.call('status', { version_id: a.versionId }).then((r) => ({ failed: r.status === 'failed' || r.status === 'cancelled', done: r.status === 'completed' || r.status === 'partial' }));

  /* Small parts */
  ZP.el = el; ZP.link = link; ZP.btn = btn; ZP.plural = plural; ZP.safe = safe; ZP.cap = cap; ZP.SIDES = SIDES; ZP.SRC = SRC; ZP.list = list; ZP.cut = cut; ZP.replyOf = replyOf;
  ZP.sideLabel = (k) => (SIDE[k] ? SIDE[k][1] : '');
  ZP.why = () => (wait ? 'Connecting to Zime...' : !mcp ? 'Zime is not connected in your Claude.' : viewing ? 'Go back to the current version to review.' : '');
  ZP.na = () => el('span', 'z-na', 'N/A');
  ZP.chip = (side) => el('span', 'z-chip ' + side, SIDE[side][0]);
  ZP.fmtDate = (d) => { const x = new Date(/^\d{4}-\d{2}-\d{2}$/.test(d) ? d + 'T00:00:00Z' : d); return !d || isNaN(x) ? '' : x.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' }); };
  ZP.ts = (sec) => Math.floor(sec / 60) + 'm ' + String(Math.floor(sec % 60)).padStart(2, '0') + 's';
  ZP.err = (e) => fail(e).message;
  ZP.say = (t, kind) => {
    let m = document.getElementById('z-msg');
    if (!m) { m = el('p'); m.id = 'z-msg'; m.setAttribute('role', 'status'); (document.querySelector('main') || document.body).prepend(m); }
    m.textContent = t || ''; m.className = 'z-msg' + (kind ? ' ' + kind : '');
  };
  const open = {};
  ZP.clamp = (text) => {
    const p = el('p', '', text); if (text.length <= 260) return p;
    const w = el('div'), m = el('button', 'z-more'); m.type = 'button';
    const set = (on) => { p.style.cssText = on ? '' : 'display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden'; m.textContent = on ? 'Show less' : 'Show more'; };
    set(!!open[text]); m.onclick = () => { open[text] = !open[text]; set(open[text]); }; w.append(p, m); return w;
  };
  /* The label is the time of the quote and the link opens at that same second: a "t" already in the link is set to it. */
  /* The label is the time the quote starts. The link opens the call LEAD seconds earlier, on purpose, so the lead-in is heard: the same rule as Zime's own call links. */
  const LEAD = 5;
  const callLink = (q) => { const u = String(q.callUrl), t = Math.max(0, q.sec - LEAD); return q.sec == null ? link('Open call', u) : link('Evidence ' + ZP.ts(q.sec), /[?&]t=\d+/.test(u) ? u.replace(/([?&])t=\d+/, '$1t=' + t) : u + (u.indexOf('?') < 0 ? '?' : '&') + 't=' + t); };
  ZP.quote = (q, withChip) => {
    const f = el('figure', 'z-q'), by = el('div', 'z-by'), d = deals[q.dealId];
    if (withChip && d) by.append(ZP.chip(d.outcome));
    if (q.speaker) by.append(el('span', '', q.speaker));
    if (d) by.append(link(d.name, d.url));
    if (q.date) by.append(el('span', '', ZP.fmtDate(q.date)));
    if (q.stage) by.append(el('span', '', q.stage));
    if (safe(q.callUrl) && !q.noTime) by.append(callLink(q));
    f.append(el('p', '', q.text), by); return f;
  };
  /* Each deal is a link to its Pipeline review page in Zime: the deal's own url. */
  ZP.dealItems = (ids, bare) => (ids || []).map((id) => deals[id]).filter(Boolean).map((d) => ({ t: d.name, url: d.url, sub: [!bare && SIDE[d.outcome] && SIDE[d.outcome][0], d.stage, ZP.fmtDate(d.close)].filter(Boolean).join(', ') }));
  const dealList = (items) => { const box = el('ul', 'z-list'); items.forEach((x) => { const li = el('li'); li.append(link(x.t, x.url)); if (x.sub) li.append(el('small', '', x.sub)); box.append(li); }); return box; };
  ZP.num = (n, word, list) => {
    const t = plural(n, word);
    if (!n || !list) return el('span', 'z-num', t);
    if (typeof list === 'string') { const a = el('a', 'z-num', t); a.href = list; if (safe(list)) { a.target = '_blank'; a.rel = 'noopener noreferrer'; } return a; }
    const b = el('button', 'z-num', t); let box = null; b.type = 'button'; b.setAttribute('aria-expanded', 'false');
    b.onclick = () => {
      if (box) { box.remove(); box = null; } else {
        box = dealList(typeof list === 'function' ? list() : list);
        (b.closest('.z-mr') || b).after(box);
      }
      b.setAttribute('aria-expanded', String(!!box));
    };
    return b;
  };

  /* Learning lines and review */
  ZP.lines = (sections) => (sections || D.sections).flatMap((s) => s.rows.flatMap((row) => SIDES.flatMap((side) => ((row[side] && row[side].learning) || []).map((line) => ({ line, row, side }))).concat((row.learning || []).map((line) => ({ line, row, side: null })))));
  function settle(answer) {
    const by = {}; answer.forEach((a) => { by[a.id] = a; });
    ZP.lines().forEach((x) => {
      const a = by[x.line.id], g = x.line; if (!a || !a.status) return;
      const text = a.text || g.text;
      /* Edited: Zime says so (edited on a review answer, original on a page read), or the text is no longer the one this
         page was built with. Stored in Zime, so the mark is there again after a reload. */
      const edited = a.edited === true || (a.original != null && a.original !== text) || (built[g.id] !== undefined && text !== built[g.id]) || (a.edited === undefined && a.original === undefined && !!g.edited && text === g.text);
      Object.assign(g, { status: a.status, by: a.by || '', at: a.at || '', text, edited });
    });
  }
  /* A decision on the published version is saved, and reps do not see it until Publish is pressed again. The page says so
     in one line under the heading. Zime sends the same fact as version.changedSincePublish. */
  const since = () => {
    const v = D.version || {}, s = document.getElementById('z-sub'), on = v.state === 'published' && !!v.changedSincePublish;
    let n = document.getElementById('z-chg');
    if (on && !n && s) { n = el('p', 'z-sub', 'Changes since publish. Press Publish to update what reps see.'); n.id = 'z-chg'; s.after(n); } else if (!on && n) n.remove();
  };
  /* A battle card changes for reps only by an approved line; a playbook or a learning path by any decision or edit. */
  const decided = (answer) => { const v = D.version; settle(answer); if (v && v.state === 'published' && answer.length && (!card() || answer.some((a) => a.status === 'approved'))) v.changedSincePublish = true; since(); };
  ZP.reviewAll = async (lines, decision) => {
    try { decided(await Z.review({ ids: lines.map((g) => g.id), decision })); O.render(); } catch (e) { ZP.say('Not saved. ' + ZP.err(e), 'err'); }
  };
  /* Review progress. One filter, "needs review", shared by the bar and by every section heading. It resets on reload. */
  const isOpen = (g) => (g.status || 'pending') === 'pending';
  const reviews = () => D.kind !== 'learning_path';
  const linesIn = (rows) => ZP.lines(rows ? [{ rows }] : null).map((x) => x.line);
  ZP.keep = (r) => !needs || linesIn([r]).some(isOpen);
  const setNeeds = (on) => {
    needs = on;
    /* Turned on where no row table is on screen (an overview): go to the first tab that has a row to review. */
    const s = on && !document.querySelector('#view .z-blk') && D.sections.find((x) => linesIn(x.rows).some(isOpen));
    if (s) location.hash = '#' + (s.tabKey || s.key); else O.render();
  };
  ZP.needsNote = () => { if (!needs) return ''; const n = el('div', 'z-banner', 'Showing only rows that need review.'); n.append(btn('Show all rows', 'sm', () => setNeeds(false))); return n; };
  const approveAll = (todo) => { const b = btn(todo.length === 1 ? 'Approve 1' : 'Approve all ' + todo.length, 'sm', () => ZP.reviewAll(todo, 'approved')), why = ZP.why(); b.disabled = !!why; b.title = why; return b; };
  ZP.sectionHead = (title, rows, tag) => {
    const h = el('div', 'z-sh'), tail = el('span');
    tail.style.display = 'contents'; h.append(el('h2', '', title)); if (tag) h.append(el('span', 'z-tag', tag)); h.append(tail);
    const fill = () => {
      const all = linesIn(rows), todo = all.filter(isOpen), c = el('button', 'z-cnt', (all.length - todo.length) + ' of ' + all.length + ' reviewed');
      tail.textContent = ''; if (!all.length) return;
      c.type = 'button'; c.title = needs ? 'Show all rows' : 'Show only rows that need review'; c.setAttribute('aria-pressed', String(needs)); c.onclick = () => setNeeds(!needs);
      tail.append(c); if (todo.length) tail.append(approveAll(todo));
    };
    if (rows && reviews()) { fill(); live.push(fill); }
    return h;
  };
  ZP.reviewBar = (rows) => {
    if (!reviews()) return '';
    const p = el('div', 'z-prog');
    const fill = () => {
      const all = linesIn(rows), todo = all.filter(isOpen), bar = el('div', 'bar'), i = el('i');
      i.style.width = (all.length ? Math.round((all.length - todo.length) / all.length * 100) : 0) + '%'; bar.append(i); p.textContent = '';
      p.append(el('b', '', all.length ? (all.length - todo.length) + ' of ' + plural(all.length, 'suggestion') + ' reviewed' : 'No suggestions on this ' + ZP.doc), bar);
      if (todo.length || needs) p.append(btn(needs ? 'Show all rows' : 'Needs review (' + todo.length + ')', 'sm', () => setNeeds(!needs)));
      if (todo.length) p.append(approveAll(todo));
    };
    fill(); live.push(fill); return p;
  };
  /* The hero and the deal tiles. */
  ZP.head = (h) => {
    H = h || H; const v = D.version || {}, t = String(H.title || ''), i = H.accent ? t.indexOf(H.accent) : -1, h1 = document.getElementById('z-h1');
    document.title = O.title(); document.getElementById('z-eb').textContent = H.eyebrow || ''; h1.textContent = '';
    if (i >= 0) h1.append(document.createTextNode(t.slice(0, i)), el('span', 'z-acc', H.accent), document.createTextNode(t.slice(i + H.accent.length))); else h1.textContent = t;
    if (v.state) h1.append(el('span', 'z-state ' + v.state, STATE[v.state] || v.state));
    const sub = document.getElementById('z-sub'); sub.textContent = '';
    /* A part is a text, or {text, label, url}: the text, then the label as a link. The part "\n" starts a new line; noVersion
       leaves the version number out of the line. */
    let first = true;
    [H.noVersion ? '' : v.number ? 'Version ' + v.number : ''].concat(H.sub || []).filter(Boolean).forEach((x) => {
      if (x === '\n') { if (!first) sub.append(el('br')); first = true; return; }
      if (!first) sub.append(' \u00B7 '); first = false;
      if (typeof x === 'string') sub.append(x); else sub.append(x.text || '', link(x.label, x.url));
    });
    since();
  };
  const TILES = [['Deals', '', 'Deals'], ['Won', 'won', 'Won deals'], ['Lost', 'lost', 'Lost deals']]; /* the tiles shown: [label, outcome, panel title]; '' counts every deal */
  const TILE_WORD = 'deal'; /* the word after the number ("22 deals"); '' shows the number alone */
  ZP.tiles = () => {
    const w = el('div', 'z-stats'), all = D.deals || [];
    TILES.forEach((x) => { const ids = all.filter((d) => !x[1] || d.outcome === x[1]).map((d) => d.id), t = el('div', 'z-stat ' + x[1]); t.append(el('span', 'k', x[0]), ZP.dealCount(ids.length, TILE_WORD, x[2], ids, x[1])); w.append(t); });
    return w;
  };
  /* Pipeline review with its filters in the link, the way Winbook builds it (/accounts/pipeline-review?filterValues=).
     A short list of deals is named one by one. A list too long for a link can only be told as "this competitor, closed in
     the card's dates", plus the stage categories when the data carries them (stageCategories.won / .lost). */
  const REVIEW = '/accounts/pipeline-review', MAX_URL = 4000;
  /* The stage names of one outcome, from the deal list, when a playbook or learning path carries no stageCategories.
     A battle card keeps its own links, so it gets only the data's own list. */
  const stageCats = (o) => {
    if (D.stageCategories || D.kind === 'battle_card') return (D.stageCategories || {})[o] || null;
    const names = [...new Set((D.deals || []).filter((d) => d.outcome === o && d.stage).map((d) => d.stage))];
    return names.length ? names : null;
  };
  const origin = () => {
    const b = String((D.links && D.links.base) || '').replace(/\/+$/, ''); if (safe(b)) return b;
    const u = (D.deals || []).map((d) => d.url).find(safe); return u ? u.split('/').slice(0, 3).join('/') : '';
  };
  const reviewUrl = (filters) => origin() + REVIEW + '?filterValues=' + encodeURIComponent(JSON.stringify(filters)) + '&role=all_access';
  const byCompetitor = (cats) => {
    const s = D.subject || {}, c = D.closedDeals || {};
    if (!origin() || s.type !== 'competitor' || !s.name || c.basis === 'open' || !c.closeFrom || !c.closeTo) return '';
    /* No outcome asked: every closed category, when the data names them. */
    const won = stageCats('won'), lost = stageCats('lost'), use = cats || (won && lost ? won.concat(lost) : null);
    const f = { competition_name: [s.name] }; if (use && use.length) f.deal_stage_category = use;
    f.deal_close_date = { from: c.closeFrom, to: c.closeTo };
    return reviewUrl(f);
  };
  /* The link that lists exactly these deals, or '' when no link can say that. */
  ZP.reportUrl = (ids, outcome) => {
    const found = (ids || []).map((id) => deals[id]).filter(Boolean);
    if (!origin() || !found.length) return '';
    /* Deal names repeat across years: the card's close dates keep a same-named older deal out of the list. */
    const c = D.closedDeals || {}, named = { deal_name: [...new Set(found.map((d) => d.name))] };
    if (c.basis !== 'open' && c.closeFrom && c.closeTo) named.deal_close_date = { from: c.closeFrom, to: c.closeTo };
    const own = outcome ? stageCats(outcome) : null; if (own && own.length) named.deal_stage_category = own;
    const byName = reviewUrl(named);
    if (byName.length <= MAX_URL) return byName;
    if (found.length !== (D.deals || []).filter((d) => !outcome || d.outcome === outcome).length) return '';
    const cats = outcome ? stageCats(outcome) : null;
    return outcome && !(cats && cats.length) ? '' : byCompetitor(cats);
  };
  const countLink = (t, url) => { const a = link(t, url); a.className = 'z-num'; a.title = 'Open in Pipeline review'; return a; };
  ZP.dealCount = (n, word, title, ids, outcome) => {
    const t = plural(n, word); if (!n) return el('span', 'z-num', t);
    const url = ZP.reportUrl(ids, outcome); if (url) return countLink(t, url);
    const b = el('button', 'z-num', t); b.type = 'button'; b.setAttribute('aria-haspopup', 'dialog'); b.title = 'Open the deal list'; b.onclick = () => ZP.dealsPanel(title, ids); return b;
  };
  /* What approving a line does, from its action. A learning path has no review, so its lines carry no label. */
  const ACT = { add: ['Add to your ', 1], change: ['Add to your ', 1], remove: ['Remove from your ', 1], ask: ['Ask reps to do this better', 0], do: ['Ask reps to do this', 0], dont: ['Ask reps to avoid this', 0] };
  const actOf = (g) => ACT[String((g && g.action) || '').toLowerCase().replace(/[^a-z]/g, '')];
  ZP.actionLabel = (g) => { const a = reviews() && actOf(g); return a ? a[0] + (a[1] ? ZP.doc : '') : ''; };
  ZP.review = (g) => {
    const box = el('div'); box.dataset.id = g.id;
    const label = () => { const t = ZP.actionLabel(g); return t ? el('span', 'z-la', t) : ''; };
    const send = async (change) => {
      box.querySelectorAll('button,textarea').forEach((b) => { b.disabled = true; });
      try { decided(await Z.review(Object.assign({ ids: [g.id] }, change))); draw(); live.forEach((f) => f()); } catch (e) { draw('Not saved. ' + ZP.err(e)); }
    };
    const edit = () => {
      const t = el('textarea'), a = el('div', 'z-rv'); t.value = g.text; t.maxLength = 2000; t.setAttribute('aria-label', 'Edit this line');
      a.append(btn('Save', 'sm pri', () => { const v = t.value.trim(); if (v && v !== g.text) send({ text: v }); else draw(); }), btn('Cancel', 'sm', () => draw()));
      box.textContent = ''; box.append(label(), t, a); t.focus();
    };
    function draw(note) {
      const s = g.status || 'pending', p = el('p', 'z-lt'), a = el('div', 'z-rv'), why = ZP.why();
      const add = (label, fn) => { const b = btn(label, 'sm', fn); b.disabled = !!why; b.title = why; a.append(b); };
      box.className = 'z-ln' + (ZP.actionLabel(g) && !actOf(g)[1] ? ' rep' : '') + (s === 'approved' ? ' ok' : s === 'rejected' ? ' rej' : ''); box.textContent = '';
      p.textContent = g.text; if (g.edited) p.append(el('span', 'z-tag', 'Edited'));
      if (D.kind !== 'learning_path') { if (s === 'pending') { add('Approve', () => send({ decision: 'approved' })); add('Reject', () => send({ decision: 'rejected' })); } else add('Undo', () => send({ decision: 'pending' })); }
      add('Edit', edit);
      if (note) a.append(el('span', 'z-err', note));
      box.append(label(), p, a);
    }
    box.zDraw = () => draw(); draw(); return box;
  };
  /* Row-level lines. A line whose side has no deal on the row keeps its side: it gets that side's label. */
  const topRow = (...parts) => { const m = el('div', 'z-mr'); m.append(...parts); return m; };
  ZP.learning = (c, list, label) => {
    let cur;
    (list || []).forEach((g) => {
      const k = SIDE[g.side] ? g.side : '';
      if (k !== cur) {
        cur = k;
        if (k) c.append(topRow(el('span', 'z-lh ' + k, SIDE[k][1]))); else if (label) c.append(el('span', 'z-lh', label));
      }
      c.append(ZP.review(g));
    });
  };

  /* Row grid: column 1 spans the row, columns 2 to 4 get one cell per side, so every divider is one line.
     The Won, Lost or Open chip is drawn once per side, in column 2 with the deal count. Column 3 starts with its text
     and column 4 with its label. */
  ZP.cols = (rows) => [rows.some((r) => r.source === 'doc') ? 'In your ' + ZP.doc : rows.length && rows.every((r) => r.source === 'web') ? 'From public sources' : D.kind === 'playbook' ? 'Add to your ' + ZP.doc : D.mode === 'document' ? 'Not in your ' + ZP.doc : 'Found in calls', 'What customers say', 'How reps respond', 'What Zime suggests'];
  ZP.row = (r, cols, tagged) => {
    const L = cols || ZP.cols([r]), present = sidesOf(r), e = el('div', 'z-grid z-row'); e.dataset.id = r.id;
    const cell = (col, i, side) => {
      const c = el('div', 'z-c z-c' + col + (i ? ' z-nx' : ''));
      c.dataset.l = L[col - 1]; c.style.gridRow = col === 1 ? '1 / span ' + Math.max(1, present.length) : String(i + 1);
      if (side) c.dataset.side = side;
      e.append(c); return c;
    };
    const learn = (c, list) => (list || []).forEach((g) => c.append(ZP.review(g)));
    const c1 = cell(1, 0);
    /* One tag: the check tag says where the row comes from too. */
    const src = r.source in SRC ? SRC[r.source] : r.source, tag = r.check && CHECK[r.check] ? el('span', 'z-tag ' + CHECK[r.check][1], CHECK[r.check][0]) : !tagged && src ? el('span', 'z-tag', src) : null;
    if (tag) c1.append(topRow(tag));
    c1.append(el('p', 'z-t', r.title || ''));
    if (r.text) c1.append(ZP.clamp(r.text));
    if ((r.links || []).some((l) => safe(l.url))) { const d = el('div', 'z-links'); r.links.filter((l) => safe(l.url)).forEach((l) => d.append(link(l.label || l.url.split('/')[2], l.url))); c1.append(d); }
    if (!present.length) {
      cell(2, 0).append(ZP.na()); cell(3, 0).append(ZP.na());
      const c4 = cell(4, 0); ZP.learning(c4, r.learning);
      if (!(r.learning || []).length) c4.append(ZP.na());
      return e;
    }
    present.forEach((k, i) => {
      const x = r[k], c2 = cell(2, i, k), c3 = cell(3, i, k), cust = custOf(x), reps = repsOf(x), f = x.rep && x.rep.followed;
      const last = i === present.length - 1 && (r.learning || []).length;
      /* The learning cell of a side with no lines is left out: no heading and no N/A, unless the side has quotes to show. */
      const noLines = !(x.learning || []).length, c4 = !noLines || last || cust.length ? cell(4, i, k) : null;
      /* The deal count opens the evidence panel with every deal and quote of the side. The count opens Pipeline review
         on those deals when the data gives their page; the quotes are read in the side panel only, never as a button here. */
      const n = x.deals || 0, url = n && (x.dealIds || []).length === n ? ZP.reportUrl(x.dealIds, k) : '';
      const open = (label, cls) => { const q = el('button', 'z-num' + cls, label); q.type = 'button'; q.dataset.state = 'all'; q.setAttribute('aria-haspopup', 'dialog'); q.title = 'Open the deals and evidence'; q.onclick = () => ZP.panel(r, k, 'all'); return q; };
      /* With no followed bars the count is the only way into the quotes, so it opens the panel even when it has a link. */
      const count = url && !((x.quotes || []).length && !f) ? countLink(plural(n, 'deal'), url) : n ? open(plural(n, 'deal'), '') : el('span', 'z-num', plural(n, 'deal'));
      c2.append(topRow(ZP.chip(k), count));
      /* Columns 2 and 3 show the summary. With no summary text, the first quote stands in, cut short. */
      c2.append(x.say ? ZP.clamp(x.say) : cust.length ? el('p', '', '"' + cut(cust[0].text, 160) + '"') : ZP.na());
      /* Column 3 is the rep's answer in full, with the speaker's name; N/A when no rep reply was read. */
      c3.append(x.rep && x.rep.text ? ZP.clamp(x.rep.text) : reps.length && reps[0].text ? ZP.clamp((reps[0].speaker || REP) + ': "' + reps[0].text + '"') : ZP.na());
      /* Three bars, zeros included. Each opens the evidence panel on its state. */
      if (f) {
        const fb = el('div', 'z-fb');
        FOL.forEach((s) => {
          const d = el('button', '', s[0]), t = plural(f[s[1]] || 0, 'deal');
          d.type = 'button'; d.dataset.state = s[1]; d.setAttribute('aria-haspopup', 'dialog'); d.setAttribute('aria-label', s[0] + ', ' + t + '. Open the deals and evidence');
          d.append(el('b', '', t)); d.onclick = () => ZP.panel(r, k, s[1]); fb.append(d);
        });
        c3.append(fb);
      }
      if (!c4) return;
      c4.append(topRow(el('span', 'z-lh ' + k, SIDE[k][1])));
      learn(c4, x.learning);
      if (noLines) cust.slice(0, 3).forEach((q) => c4.append(el('p', '', (q.speaker ? q.speaker + ': ' : '') + '"' + cut(q.text, 200) + '"')));
      if (last) ZP.learning(c4, r.learning);
    });
    return e;
  };
  /* The source label every row shares, or ''. It then stands once, in the table heading. */
  const oneSource = (rows) => (rows.length && rows.every((r) => r.source === rows[0].source) ? SRC[rows[0].source] || '' : '');
  ZP.oneSource = oneSource;
  ZP.rowGrid = (rows, cols) => {
    const L = cols || ZP.cols(rows), b = el('div', 'z-blk'), hd = el('div', 'z-grid z-hd');
    const one = oneSource(rows);
    L.forEach((x, i) => { const h = el('span', '', x); if (!i && one) h.append(el('span', 'z-tag', one)); hd.append(h); }); b.append(hd); rows.forEach((r) => b.append(ZP.row(r, L, !!one))); return b;
  };

  /* Tabs: the open tab is the link hash, so a reload keeps it. */
  let router = null;
  ZP.tabs = (tabs, show) => {
    const nav = document.getElementById('z-nav'); nav.textContent = '';
    tabs.forEach((t) => { const a = el('a', 'z-tab', t.label); a.href = '#' + t.key; a.dataset.k = t.key; if (t.tag) a.append(el('span', 'z-tag', t.tag)); if (t.n != null) a.append(el('span', 'z-n', String(t.n))); nav.append(a); });
    const go = (ev) => {
      let h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) { h = ''; }
      if (!tabs.some((t) => t.key === h)) h = tabs[0].key;
      nav.querySelectorAll('.z-tab').forEach((a) => { if (a.dataset.k === h) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
      /* On a narrow screen the tab bar scrolls sideways: bring the open tab into it. */
      const cur = nav.querySelector('[aria-current=page]'); if (cur) nav.scrollLeft += cur.getBoundingClientRect().left - nav.getBoundingClientRect().left - 18;
      ZP.tab = h; live = []; show(h);
      /* The review bar is on every tab: a tab that did not place it gets it at the top. */
      const v = document.getElementById('view'); if (v && reviews() && !v.querySelector('.z-prog')) v.prepend(ZP.reviewBar());
      if (ev) { const top = nav.getBoundingClientRect().top + window.scrollY; if (window.scrollY > top) window.scrollTo(0, top); }
    };
    if (router) window.removeEventListener('hashchange', router);
    router = go; window.addEventListener('hashchange', go); go();
  };
  ZP.redraw = () => { if (router) router(); };
  ZP.reload = () => { load(D); O.render(); };

  /* The one dialog */
  /* The dialog keeps the keyboard inside it and gives the focus back to the button that opened it. */
  let opener = null;
  ZP.closeModal = () => { const m = document.getElementById('z-modal'); if (!m || m.hidden) return; m.hidden = true; if (opener && opener.isConnected) opener.focus(); opener = null; };
  ZP.modal = (build, wide) => {
    let m = document.getElementById('z-modal');
    if (!m) {
      m = el('div', 'z-modal'); m.id = 'z-modal'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.setAttribute('aria-labelledby', 'z-mh'); m.hidden = true; m.append(el('div'));
      m.onclick = (e) => { if (e.target === m) ZP.closeModal(); };
      document.addEventListener('keydown', (e) => {
        if (m.hidden) return; if (e.key === 'Escape') { ZP.closeModal(); return; } if (e.key !== 'Tab') return;
        const f = [...m.querySelectorAll('button,a[href],textarea,input')].filter((x) => !x.disabled), at = f.indexOf(document.activeElement), edge = e.shiftKey ? 0 : f.length - 1;
        if (f.length && (at < 0 || at === edge)) { e.preventDefault(); f[e.shiftKey ? f.length - 1 : 0].focus(); }
      });
      document.body.append(m);
    }
    if (m.hidden) opener = document.activeElement;
    const b = m.firstChild; b.className = 'z-mbox' + (wide === 'dw' ? ' dw' : wide ? ' wide' : ''); m.classList.toggle('dw', wide === 'dw'); b.textContent = ''; build(b); m.hidden = false;
    const f = b.querySelector('button'); if (f) f.focus();
  };
  /* The evidence panel. Everything for one row and side: the deals, each a link to its Pipeline review page, and the
     quotes with the rep reply under each. A state shows its own deals when the data says which they are (splitOf). */
  const evidence = (q) => {
    const f = ZP.quote(q), rp = q.reply && q.reply.text ? q.reply : null;
    if (q.role === 'rep') f.prepend(el('span', 'z-lh', 'Rep'));
    if (rp) {
      const w = el('div', 'z-rp'), by = el('div', 'z-by'), st = FOL.find((s) => s[1] === rp.followed);
      by.append(el('span', '', rp.speaker || REP));
      if (safe(q.callUrl) && rp.sec != null) by.append(callLink(Object.assign({}, q, { sec: rp.sec })));
      if (st) by.append(el('span', 'z-tag', st[0]));
      w.append(el('span', 'z-lh', 'Rep reply'), el('p', '', rp.text), by); f.append(w);
    }
    return f;
  };
  /* A deal list in the side panel. Made for some 500 deals: 100 are drawn at a time, and a filter by name is there above 20. */
  const STEP = 100;
  ZP.dealsPanel = (title, ids) => {
    const all = ZP.dealItems(ids);
    ZP.modal((b) => {
      const hd = el('div', 'z-dh'), tw = el('div'), h = el('h3', '', title || 'Deals'), close = el('button', 'z-x', '\u00D7'), body = el('div', 'z-db'), cnt = el('span', 'z-fol', plural(all.length, 'deal')), out = el('div');
      let shown = STEP, find = null;
      h.id = 'z-mh'; close.type = 'button'; close.setAttribute('aria-label', 'Close'); close.onclick = ZP.closeModal;
      tw.append(h, topRow(cnt)); hd.append(tw, close);
      const draw = () => {
        const q = find ? find.value.trim().toLowerCase() : '', hit = q ? all.filter((x) => String(x.t).toLowerCase().indexOf(q) >= 0) : all, rest = hit.length - shown;
        cnt.textContent = q ? hit.length + ' of ' + plural(all.length, 'deal') : plural(all.length, 'deal'); out.textContent = '';
        out.append(hit.length ? dealList(hit.slice(0, shown)) : el('p', 'z-note', all.length ? 'No deal matches this name.' : 'No deals.'));
        if (rest > 0) { const m = el('button', 'z-more', 'Show ' + Math.min(STEP, rest) + ' more (' + rest + ' left)'); m.type = 'button'; m.onclick = () => { shown += STEP; draw(); const n = out.querySelector('.z-more') || close; n.focus(); }; out.append(m); }
      };
      if (all.length > 20) { find = el('input', 'z-fi'); find.type = 'search'; find.placeholder = 'Filter by deal name'; find.setAttribute('aria-label', 'Filter by deal name'); find.oninput = () => { shown = STEP; draw(); }; body.append(find); }
      const whole = byCompetitor();
      if (whole) { const p = el('p', 'z-note'); p.append(link('Open all ' + D.subject.name + ' deals in Pipeline review', whole), ' (not filtered by outcome).'); body.prepend(p); }
      body.append(out); b.append(hd, body); draw();
    }, 'dw');
  };
  ZP.panel = (r, side, state) => {
    const x = r[side] || {}, f = x.rep && x.rep.followed, split = splitOf(x), quotes = x.quotes || [];
    const tabs = [['All', 'all', x.deals || 0]].concat(f ? FOL.map((s) => [s[0], s[1], f[s[1]] || 0]) : []);
    let cur = tabs.some((t) => t[1] === state) ? state : 'all';
    ZP.modal((b) => {
      const hd = el('div', 'z-dh'), tw = el('div'), h = el('h3', '', r.title || ''), close = el('button', 'z-x', '\u00D7'), body = el('div', 'z-db'), seg = el('div', 'z-seg'), out = el('div');
      h.id = 'z-mh'; close.type = 'button'; close.setAttribute('aria-label', 'Close'); close.onclick = ZP.closeModal;
      tw.append(h, topRow(ZP.chip(side), el('span', 'z-fol', plural(x.deals || 0, 'deal')))); hd.append(tw, close);
      seg.setAttribute('role', 'group'); seg.setAttribute('aria-label', 'Show');
      const draw = () => {
        const t = tabs.find((y) => y[1] === cur), whole = cur === 'all' || !split, ids = whole ? x.dealIds || [] : split[cur], has = {}, h4 = el('h4', '', cur === 'all' ? 'All deals and evidence' : t[0]);
        ids.forEach((id) => { has[id] = 1; });
        const items = ZP.dealItems(ids, true), qs = whole ? quotes : quotes.filter((q) => has[q.dealId]);
        seg.textContent = ''; out.textContent = ''; out.dataset.state = cur;
        tabs.forEach((y) => { const s = el('button', '', y[0] + ' (' + y[2] + ')'); s.type = 'button'; s.dataset.state = y[1]; s.setAttribute('aria-pressed', String(y[1] === cur)); s.onclick = () => { cur = y[1]; draw(); seg.querySelector('[aria-pressed=true]').focus(); }; seg.append(s); });
        if (cur !== 'all') h4.append(el('small', '', plural(t[2], 'deal')));
        out.append(h4);
        if (cur !== 'all' && !split) out.append(el('p', 'z-note', 'Deals are not split by state for this row.'));
        out.append(el('span', 'z-lh', 'Deals'), items.length ? dealList(items) : el('p', 'z-note', whole ? 'No deals.' : 'No deals in this state.'));
        out.append(el('span', 'z-lh', 'Evidence'));
        if (!qs.length) out.append(el('p', 'z-note', whole ? 'No quotes.' : !ids.length ? 'No quotes.' : ids.length === 1 ? 'No quote from this deal.' : 'No quotes from these deals.'));
        qs.forEach((q) => out.append(evidence(q)));
        if (whole && x.quoteTotal > quotes.length && quotes.length) out.append(el('p', 'z-note', 'Showing ' + quotes.length + ' of ' + plural(x.quoteTotal, 'quote') + '.'));
        body.scrollTop = 0;
      };
      if (tabs.length > 1) body.append(seg);
      body.append(out); b.append(hd, body); draw();
    }, 'dw');
  };
  const head = (b, t, p) => { const h = el('h3', '', t); h.id = 'z-mh'; b.append(h); if (p) b.append(el('p', '', p)); const out = el('div'); b.append(out); return out; };
  const acts = (b, list) => { const a = el('div', 'z-acts'); list.forEach((x) => a.append(x)); b.append(a); return a; };
  const put = (out, t) => { out.textContent = ''; if (t) out.append(el('p', '', t)); };
  const copyBtn = (text, label) => { const c = btn(label, 'pri', () => { try { navigator.clipboard.writeText(text).then(() => { c.textContent = 'Copied'; }, () => { c.textContent = 'Select the text and copy it'; }); } catch (e) { c.textContent = 'Select the text and copy it'; } }); return c; };

  /* Data on screen */
  function load(d) {
    if (d !== D) { Object.keys(D).forEach((k) => { delete D[k]; }); Object.assign(D, d); }
    /* The text each learning line had when this page was built, to tell an edited line. A page read from Zime carries
       the first wording as original. */
    built = {}; ZP.lines().forEach((x) => { const g = x.line; if (g.original != null && g.original !== g.text) { built[g.id] = g.original; g.edited = true; } else if (!g.edited) built[g.id] = g.text; });
    deals = {}; (D.deals || []).forEach((x) => { deals[x.id] = x; });
    /* Zime sends deal and call links as paths when it does not know its own address. With links.base they become
       full links; without it they stay paths and are shown as text. */
    if (base()) { (D.deals || []).forEach((x) => { x.url = abs(x.url) || x.url; }); (D.sections || []).forEach((s) => (s.rows || []).forEach((r) => SIDES.forEach((k) => ((r[k] && r[k].quotes) || []).forEach((q) => { q.callUrl = abs(q.callUrl) || q.callUrl; })))); }
  }
  function banner(n) {
    let b = document.getElementById('z-banner'); if (b) b.remove(); if (!n) return;
    b = el('div', 'z-banner', 'Showing version ' + n + '.'); b.id = 'z-banner'; b.append(btn('Back to current', 'sm', () => show(null).catch((e) => ZP.say(ZP.err(e), 'err'))));
    (document.querySelector('main') || document.body).prepend(b);
  }
  async function show(versionId, note) {
    const d = await Z.get({ versionId });
    if (!d || !d.sections) throw fail({ message: 'Zime sent no page' });
    load(d); viewing = versionId; O.render(); banner(versionId && D.version ? D.version.number : 0);
    ZP.say(note || '', note ? 'ok' : '');
  }
  ZP.sync = async () => {
    if (!mcp || viewing || document.querySelector('.z-ln textarea')) return;
    const d = await Z.get({ lines: true }); if (!d || !d.sections) return;
    if (d.version && D.version && D.version.id && d.version.id !== D.version.id) { await show(null); return; }
    const mark = () => JSON.stringify([D.version, ZP.lines().map((x) => [x.line.status, x.line.by, x.line.text, !!x.line.edited])]), was = mark();
    if (d.version) D.version = d.version;
    settle(ZP.lines(d.sections).map((x) => x.line));
    if (mark() !== was) soft();
  };
  /* Draw the review state again where it stands: open quotes, open lists and the scroll place stay as they are. */
  function soft() {
    ZP.head(); document.querySelectorAll('.z-ln').forEach((b) => { if (b.zDraw && !b.querySelector('textarea')) b.zDraw(); }); live.forEach((f) => f());
    ['b-refresh', 'b-hist', 'b-publish'].forEach((id) => { const b = document.getElementById(id), why = wait || !mcp ? ZP.why() : ''; if (b) { b.disabled = !!why; b.title = why; } });
  }

  /* Version history (D23) */
  function history() {
    ZP.modal(async (b) => {
      const out = head(b, 'Version history'), box = el('div'); b.append(box); acts(b, [btn('Close', '', ZP.closeModal)]);
      put(out, 'Loading from Zime...');
      const run = async (t, fn) => { put(box, t); try { await fn(); } catch (e) { put(box, ZP.err(e)); } };
      try {
        const list = await Z.versions(); put(out, list.length ? '' : 'Zime has no versions of this ' + ZP.doc + ' yet.');
        list.forEach((v, i) => {
          const row = el('div', 'z-vrow'), m = el('div'), a = el('div', 'z-rv'), prev = list[i + 1], shown = D.version && D.version.id === v.id;
          m.append(el('div', '', v.summary || ''), el('small', '', [STATE[v.state] || v.state, v.by, ZP.fmtDate(v.at), shown ? 'shown' : ''].filter(Boolean).join(', ')));
          if (!shown) a.append(btn('View', 'sm', () => run('Loading...', async () => { await show(i ? v.id : null); ZP.closeModal(); })));
          if (prev) a.append(btn('Compare with v' + prev.number, 'sm', () => run('Comparing...', async () => {
            const d = await Z.diff({ versionId: v.id, baseId: prev.id }), w = el('div', 'z-df'); box.textContent = '';
            w.append(el('b', '', 'Version ' + prev.number + ' to version ' + v.number + ': ' + d.added.length + ' added, ' + d.removed.length + ' removed, ' + d.changed.length + ' changed, ' + d.unchanged + ' unchanged'));
            /* A changed line shows its whole text before and after, wrapped. */
            const titles = {}; D.sections.forEach((s) => s.rows.forEach((r) => { titles[r.id] = r.title; }));
            const item = (t) => {
              if (typeof t === 'string') return el('li', '', t);
              const li = el('li', 'z-ch'), name = titles[t.rowId] && t.what !== 'Title' ? titles[t.rowId] + ': ' : '';
              li.append(el('b', '', name + t.what));
              [['Before', t.before], ['After', t.after]].forEach((y) => { if (t.before === undefined && t.after === undefined) return; const p = el('p'); p.append(el('span', 'z-lh', y[0]), document.createTextNode(y[1] || 'N/A')); li.append(p); });
              return li;
            };
            [['Added', d.added], ['Removed', d.removed], ['Changed', d.changed]].forEach((x) => { if (!x[1].length) return; const ul = el('ul'); x[1].slice(0, 40).forEach((t) => ul.append(item(t))); w.append(el('div', '', x[0]), ul); });
            box.append(w);
          })));
          if (i) a.append(btn('Restore', 'sm', () => {
            put(box, 'Restore version ' + v.number + '? This makes a new version with the same content. Nothing is deleted.');
            acts(box, [btn('Restore version ' + v.number, 'pri sm', () => run('Restoring...', async () => { await Z.restore({ versionId: v.id }); await show(null, 'Restored version ' + v.number + ' as a new version.'); ZP.closeModal(); })), btn('Cancel', 'sm', () => put(box, ''))]);
          }));
          row.append(el('span', 'z-tag' + (i ? '' : ' ok'), 'v' + v.number), m, a); out.append(row);
        });
      } catch (e) { put(out, ZP.err(e)); }
    }, true);
  }

  /* Publish (D21) */
  function publish() {
    const doc = ZP.doc, whole = D.kind === 'learning_path', said = (e) => (fail(e).case === 'no_right' ? ADMIN : ZP.err(e));
    if (viewing) { ZP.say('Go back to the current version to publish.', 'err'); return; }
    ZP.modal(async (b) => {
      const out = head(b, 'Publish this ' + doc + ' to reps?'), go = btn('Publish to reps', 'pri', null), a = acts(b, [go, btn('Cancel', '', ZP.closeModal)]);
      go.disabled = true; put(out, 'Checking with Zime...');
      try {
        const pre = await Z.publish({ confirm: false }), c = Object.assign({ approved: 0, pending: 0, rejected: 0 }, pre.counts);
        put(out, whole ? 'The whole learning path is published. It has no review step.'
          : c.approved + c.pending + c.rejected === 0 ? 'Version ' + ((D.version && D.version.number) || '') + ' has no suggestions to review. Reps see the ' + doc + ' as it is.'
          : 'Version ' + ((D.version && D.version.number) || '') + ': ' + c.approved + ' approved, ' + c.pending + ' pending, ' + c.rejected + ' rejected. Reps see the ' + doc + ' with the approved lines. Pending and rejected lines are left out.');
        out.append(el('p', '', 'Reps find it in ' + (pre.where || 'Zime Documents') + '.' + (pre.replaces ? ' It replaces the one published before.' : '')));
        go.disabled = false;
        go.onclick = async () => {
          go.disabled = true; put(out, 'Publishing...');
          try {
            const r = await Z.publish({ confirm: true }); if (D.version) Object.assign(D.version, { state: 'published', changedSincePublish: false });
            put(out, 'Published. Reps now see this ' + doc + '.'); if (safe(r.url)) out.append(link('Open in Zime', r.url));
            a.textContent = ''; a.append(btn('Close', '', ZP.closeModal)); O.render();
          } catch (e) { put(out, said(e)); go.disabled = false; }
        };
      } catch (e) { put(out, said(e)); go.remove(); }
    });
  }

  /* Refresh (D20) */
  ZP.pollMs = 5000;
  function refresh() {
    const doc = ZP.doc;
    if (viewing) { ZP.say('Go back to the current version to refresh.', 'err'); return; }
    ZP.modal(async (b) => {
      const out = head(b, 'Refresh this ' + doc), a = acts(b, [btn('Close', '', ZP.closeModal)]);
      put(out, 'Checking Zime for new data...');
      try {
        const n = await Z.newData(), since = ZP.fmtDate(n.since), p = el('p', '', 'Since ' + since + ': ');
        if (n.upToDate) { put(out, 'Nothing new since ' + since + '. This ' + doc + ' is up to date.'); return; }
        out.textContent = '';
        const bits = n.dealsChanged == null ? [] : [plural(n.dealsChanged, 'deal') + ' changed', plural(n.dealsNew, 'new deal')];
        if (n.document != null) bits.push('document ' + (n.document ? 'changed' : 'unchanged'));
        if (n.calls != null) p.append(ZP.num(n.calls, 'new call', n.callItems), document.createTextNode(bits.length ? ', ' : '.'));
        if (bits.length) p.append(document.createTextNode(bits.join(', ') + '.'));
        if (n.calls != null || bits.length) out.append(p);
        if (n.calls == null) out.append(el('p', '', 'New calls cannot be counted for this subject: ' + (n.reason || 'Zime has no tag for it in call data') + '. An update still reads them.'));
        if (D.kind !== 'battle_card') {
          const cmd = 'Refresh my ' + O.title() + '. Kind: ' + D.kind + '. Version id: ' + (vid() || 'none') + '. Read only what is new since ' + n.since + ', keep the row ids, update the same page and say what changed.';
          out.append(el('p', '', 'The update runs in your Claude chat. Claude tells you the cost and waits for your yes. ' + (D.kind === 'learning_path' ? 'Rows are kept' : 'Rows and approvals are kept') + ', and the result is saved as a new version.'), el('pre', '', cmd));
          a.prepend(copyBtn(cmd, 'Copy update steps')); return;
        }
        const plan = await Z.build({ confirm: false }), short = plan.credits != null && plan.available != null && plan.available < plan.credits;
        if (short) { out.append(el('p', '', 'This update can use up to ' + plural(plan.credits, 'credit') + ' and you have ' + plan.available + ' available. Nothing was built or charged. Ask your admin for more credits.')); return; }
        out.append(el('p', '', (plan.credits != null ? 'The update uses up to ' + plural(plan.credits, 'credit') + (plan.available != null ? '. You have ' + plural(plan.available, 'credit') + ' available' : '') + '. ' : 'The update reads ' + [plan.deals != null ? plural(plan.deals, 'deal') : '', plan.calls != null ? plural(plan.calls, 'call') : ''].filter(Boolean).join(' and ') + '. The cost depends on the questions asked. ') + 'Rows and approvals are kept, and the result is saved as a new version.'));
        const go = btn('Update now', 'pri', async () => {
          go.disabled = true; put(out, 'Updating. This can take a few minutes. Keep this page open.');
          try {
            const job = await Z.build({ confirm: true }); let s = {};
            for (let i = 0; i < 240 && !s.done && !s.failed; i += 1) { await new Promise((r) => setTimeout(r, ZP.pollMs)); s = await Z.status({ versionId: job.versionId }); }
            if (!s.done || s.failed) throw fail({ message: s.failed ? 'the update failed' : 'the update is still running. Press Refresh again later' });
            await show(null); ZP.closeModal();
            const v = await Z.versions().then((l) => l.find((x) => x.id === vid()), () => null);
            ZP.say('Updated to version ' + ((D.version && D.version.number) || '') + (v && v.summary ? ': ' + v.summary : '.'), 'ok');
          } catch (e) { put(out, ZP.err(e)); go.disabled = false; }
        });
        a.prepend(go);
      } catch (e) { put(out, ZP.err(e)); }
    });
  }

  /* Export (D22): one list of blocks from the page, three writers. */
  const quoteLine = (q) => '"' + q.text + '" ' + [q.speaker, deals[q.dealId] && deals[q.dealId].name, ZP.fmtDate(q.date), q.sec != null ? 'Evidence ' + ZP.ts(q.sec) : ''].filter(Boolean).join(', ');
  /* A learning line in an export: its status, what approving it does, the text, and "(edited)". */
  ZP.exportLine = (g) => (D.kind === 'learning_path' ? '' : '[' + cap(g.status || 'pending') + '] ') + (ZP.actionLabel(g) ? ZP.actionLabel(g) + ': ' : '') + g.text + (g.edited ? ' (edited)' : '');
  ZP.rowBlocks = (sections) => {
    const B = [], add = (k, t, url) => { if (t) B.push(safe(url) ? { k, t, url } : { k, t }); };
    const learn = (label, list) => { if (!(list || []).length) return; add('p', label); list.forEach((g) => add('li', ZP.exportLine(g))); };
    /* Row-level lines: a line with a side goes under that side's label, the rest under the given one. */
    const of = (g) => (SIDE[g.side] ? g.side : '');
    const rowLearn = (label, list) => { let run = []; (list || []).concat(null).forEach((g) => { if (run.length && (!g || of(g) !== of(run[0]))) { learn(of(run[0]) ? SIDE[of(run[0])][1] : label, run); run = []; } if (g) run.push(g); }); };
    sections.forEach((s) => {
      const one = oneSource(s.rows);
      add('h2', (s.title || s.tab) + (one ? ' [' + one + ']' : ''));
      s.rows.forEach((r) => {
        const present = sidesOf(r), tags = [one ? '' : SRC[r.source], r.check && CHECK[r.check] && CHECK[r.check][0]].filter(Boolean).join(', ');
        add('h3', r.title + (tags ? ' [' + tags + ']' : '')); add('p', r.text);
        (r.links || []).forEach((l) => add('li', l.label || l.url, l.url));
        present.forEach((k, i) => {
          const x = r[k], cust = custOf(x), reps = repsOf(x);
          add('p', SIDE[k][0] + ', ' + plural(x.deals || 0, 'deal'));
          /* The summary, then the followed counts, then the quotes. With quotes and no summary the label stands alone. */
          add('p', 'What customers say' + (x.say ? ': ' + x.say : cust.length ? ':' : ': N/A')); cust.slice(0, 3).forEach((q) => add('q', quoteLine(q)));
          add('p', 'How reps respond' + (x.rep && x.rep.text ? ': ' + x.rep.text : reps.length ? ':' : ': N/A'));
          if (x.rep && x.rep.followed) FOL.forEach((s) => add('li', s[0] + ': ' + plural(x.rep.followed[s[1]] || 0, 'deal')));
          reps.slice(0, 3).forEach((q) => add('q', quoteLine(q)));
          learn(SIDE[k][1], x.learning);
          if (!(x.learning || []).length && !(i === present.length - 1 && (r.learning || []).length)) add('p', SIDE[k][1] + ': N/A');
        });
        if (!present.length) { add('p', 'What customers say: N/A'); add('p', 'How reps respond: N/A'); if (!(r.learning || []).length) add('p', 'What Zime suggests: N/A'); }
        rowLearn(present.length ? '' : 'What Zime suggests', r.learning);
      });
    });
    return B;
  };
  const toMd = (B) => B.map((b) => (b.k === 'table'
    ? [b.head, b.head.map(() => '---')].concat(b.rows).map((r) => '| ' + r.map((c) => String(c == null ? '' : c).replace(/\|/g, '\\|').replace(/\s*\n\s*/g, ' ')).join(' | ') + ' |').join('\n')
    : ({ h1: '# ', h2: '## ', h3: '### ', li: '- ', q: '> ' }[b.k] || '') + (b.url ? '[' + b.t + '](' + b.url + ')' : b.t))).join('\n\n') + '\n';
  function toDocx(B) {
    const esc = (s) => String(s == null ? '' : s).replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g, '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    const ST = { h1: { s: 40, b: 1 }, h2: { s: 30, b: 1, gap: 320 }, h3: { s: 24, b: 1, gap: 200 }, p: { s: 21 }, li: { s: 21, ind: 360, pre: '\u2022 ' }, q: { s: 20, i: 1, ind: 720 } };
    const para = (t, o) => '<w:p><w:pPr><w:spacing w:before="' + (o.gap || 0) + '" w:after="100"/>' + (o.ind ? '<w:ind w:left="' + o.ind + '"/>' : '') + '</w:pPr><w:r><w:rPr>' + (o.b ? '<w:b/>' : '') + (o.i ? '<w:i/>' : '') + '<w:sz w:val="' + o.s + '"/></w:rPr><w:t xml:space="preserve">' + esc((o.pre || '') + t) + '</w:t></w:r></w:p>';
    const edge = ['top', 'left', 'bottom', 'right', 'insideH', 'insideV'].map((k) => '<w:' + k + ' w:val="single" w:sz="4" w:space="0" w:color="999999"/>').join('');
    const table = (b) => '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/><w:tblBorders>' + edge + '</w:tblBorders></w:tblPr>'
      + [b.head].concat(b.rows).map((r, i) => '<w:tr>' + r.map((c) => '<w:tc><w:tcPr><w:tcW w:w="0" w:type="auto"/></w:tcPr>' + para(c, { s: 19, b: !i }) + '</w:tc>').join('') + '</w:tr>').join('') + '</w:tbl><w:p/>';
    const body = B.map((b) => (b.k === 'table' ? table(b) : para(b.t + (b.url ? ' (' + b.url + ')' : ''), ST[b.k] || ST.p))).join('');
    const X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', P = 'http://schemas.openxmlformats.org/';
    const files = [
      ['[Content_Types].xml', X + '<Types xmlns="' + P + 'package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>'],
      ['_rels/.rels', X + '<Relationships xmlns="' + P + 'package/2006/relationships"><Relationship Id="rId1" Type="' + P + 'officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'],
      ['word/document.xml', X + '<w:document xmlns:w="' + P + 'wordprocessingml/2006/main"><w:body>' + body + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr></w:body></w:document>'],
    ];
    /* A zip with stored (not compressed) files. */
    const T = []; for (let n = 0; n < 256; n += 1) { let c = n; for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; T[n] = c >>> 0; }
    const crc = (u) => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i += 1) c = T[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
    const enc = new TextEncoder(), parts = [], dir = []; let at = 0;
    const rec = (sig, nums, name) => { const u = new Uint8Array(4 + nums.reduce((n, x) => n + x[0], 0) + name.length), v = new DataView(u.buffer); let o = 4; v.setUint32(0, sig, true); nums.forEach((x) => { if (x[0] === 2) v.setUint16(o, x[1], true); else v.setUint32(o, x[1], true); o += x[0]; }); u.set(name, o); return u; };
    files.forEach((f) => {
      const name = enc.encode(f[0]), data = enc.encode(f[1]), sum = crc(data), mid = [[2, 20], [2, 0x0800], [2, 0], [2, 0], [2, 0x21], [4, sum], [4, data.length], [4, data.length], [2, name.length], [2, 0]];
      parts.push(rec(0x04034b50, mid, name), data);
      dir.push(rec(0x02014b50, [[2, 20]].concat(mid, [[2, 0], [2, 0], [2, 0], [4, 0], [4, at]]), name));
      at += 30 + name.length + data.length;
    });
    const dirLen = dir.reduce((n, u) => n + u.length, 0);
    const all = parts.concat(dir, [rec(0x06054b50, [[2, 0], [2, 0], [2, files.length], [2, files.length], [4, dirLen], [4, at], [2, 0]], new Uint8Array(0))]);
    const out = new Uint8Array(all.reduce((n, u) => n + u.length, 0)); let o = 0; all.forEach((u) => { out.set(u, o); o += u.length; });
    return out;
  }
  const pdfText = (v) => String(v === undefined || v === null ? '' : v).replace(/[\u2018\u2019\u2032]/g, "'").replace(/[\u201C\u201D\u2033]/g, '"').replace(/[\u2013\u2014\u2212]/g, '-').replace(/\u2026/g, '...').replace(/\u2122/g, '(TM)').replace(/[\u00A0\u2009\u202F]/g, ' ').replace(/\u2022/g, '-').replace(/[^\x09\x0A\x20-\x7E\u00A1-\u00FF]/g, '?');
  function toPdf(B) {
    const doc = new window.jspdf.jsPDF({ unit: 'pt', format: 'a4' });
    const W = doc.internal.pageSize.getWidth(), H = doc.internal.pageSize.getHeight(), M = 40, CW = W - 2 * M, TOP = 52, BOT = 44;
    const INK = [31, 41, 55], BODY = [75, 85, 99], MUTED = [107, 114, 128], LINE = [209, 213, 219], HEAD = [236, 242, 246];
    const ST = { h1: { s: 20, b: 1, c: INK }, h2: { s: 14, b: 1, c: INK, gap: 16 }, h3: { s: 10.5, b: 1, c: INK, gap: 10 }, p: { s: 9.5, c: BODY, gap: 4 }, li: { s: 9.5, c: BODY, gap: 3, i: 10, pre: '- ' }, q: { s: 9, c: MUTED, gap: 3, i: 18 } };
    let y = TOP;
    B.forEach((b) => {
      if (b.k === 'table') {
        doc.autoTable({ startY: y + 6, margin: { left: M, right: M, top: TOP, bottom: BOT }, head: [b.head.map(pdfText)], body: b.rows.map((r) => r.map(pdfText)), theme: 'grid', tableWidth: CW,
          styles: { font: 'helvetica', fontSize: 8.5, cellPadding: 6, textColor: INK, lineColor: LINE, lineWidth: 0.5, valign: 'top', overflow: 'linebreak' }, headStyles: { fillColor: HEAD, textColor: INK, fontStyle: 'bold' } });
        y = doc.lastAutoTable.finalY + 10; return;
      }
      const p = ST[b.k] || ST.p, x = M + (p.i || 0), lh = p.s * 1.38;
      doc.setFont('helvetica', p.b ? 'bold' : 'normal'); doc.setFontSize(p.s); doc.setTextColor.apply(doc, p.c);
      y += p.gap || 0;
      doc.splitTextToSize(pdfText((p.pre || '') + b.t), CW - (p.i || 0)).forEach((l) => {
        if (y + lh > H - BOT) { doc.addPage(); y = TOP; }
        doc.text(l, x, y, { baseline: 'top' }); if (b.url) doc.link(x, y, doc.getTextWidth(l), lh, { url: b.url }); y += lh;
      });
    });
    const pages = doc.internal.getNumberOfPages(), title = pdfText(O.title());
    for (let i = 1; i <= pages; i += 1) {
      doc.setPage(i); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor.apply(doc, MUTED); doc.setDrawColor.apply(doc, LINE); doc.setLineWidth(0.5);
      if (i > 1) { doc.text(title, M, 30); doc.text(cap(ZP.doc), W - M, 30, { align: 'right' }); doc.line(M, 38, W - M, 38); }
      doc.line(M, H - 30, W - M, H - 30); doc.text('Exported ' + ZP.fmtDate(new Date().toISOString()), M, H - 18); doc.text('Page ' + i + ' of ' + pages, W - M, H - 18, { align: 'right' });
    }
    return doc.output('arraybuffer');
  }
  ZP.saveFile = async (filename, data, mime) => {
    const no = () => ZP.say('Could not save ' + filename + '. Saving files is not available in this view.', 'err');
    /* Inside Claude a file is saved only through Claude: a plain download link is refused there without a sign. */
    if (window.claude && window.claude.use) {
      ZP.say('Saving ' + filename + '...'); const d = await dl; if (!d) return no();
      try { await d.save({ filename, data }); ZP.say('Saved ' + filename + '.', 'ok'); } catch (e) { if (e && e.code === 'declined') ZP.say(''); else no(); }
      return;
    }
    try { const a = el('a'); a.href = URL.createObjectURL(new Blob([data], { type: mime })); a.download = filename; document.body.append(a); a.click(); a.remove(); ZP.say('Saved ' + filename + '.', 'ok'); } catch (e) { no(); }
  };
  /* One file name rule: the page title with a hyphen for every run of other characters. */
  ZP.fileName = () => String(O.title()).replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-+|-+$/g, '') || 'page';
  ZP.exportAs = async (fmt) => {
    const name = ZP.fileName();
    try {
      if (fmt === 'md') return await ZP.saveFile(name + '.md', toMd(O.blocks()), 'text/markdown');
      if (fmt === 'docx') return await ZP.saveFile(name + '.docx', toDocx(O.blocks()).buffer, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document');
      if (!window.jspdf || !window.jspdf.jsPDF || !window.jspdf.jsPDF.API.autoTable) return ZP.say('The PDF library did not load. Reload the page and try again, or export as Word or Markdown.', 'err');
      return await ZP.saveFile(name + '.pdf', toPdf(O.blocks()), 'application/pdf');
    } catch (e) { return ZP.say('The file could not be made. Reload the page and try again.', 'err'); }
  };
  function exportOpen() {
    ZP.modal((b) => {
      head(b, 'Export this ' + ZP.doc, 'The file holds every section of the version on screen' + (D.kind === 'learning_path' ? '.' : ', with the review status of each line.'));
      b.append(el('p', '', 'The PDF shows only Latin characters. Word and Markdown keep every language.'));
      acts(b, [['PDF', 'pdf', 'pri'], ['Word', 'docx', ''], ['Markdown', 'md', '']].map((x) => btn(x[0], x[2], () => { ZP.closeModal(); ZP.exportAs(x[1]); })).concat(btn('Cancel', '', ZP.closeModal)));
    });
  }
  ZP.dialogs = { refresh, history, exportOpen, publish };

  /* Start. The page is drawn at once. Claude hands over a capability later, sometimes much later, so nothing here
     waits on a timer: each feature is switched on when its promise resolves. */
  ZP.init = (opts) => {
    O = opts; D = ZP.data = opts.data; ZP.doc = DOC[D.kind] || 'page'; load(D);
    [['b-refresh', refresh], ['b-hist', history], ['b-export', exportOpen], ['b-publish', publish]].forEach((x) => { const b = document.getElementById(x[0]); if (b) b.onclick = x[1]; });
    const c = window.claude, use = (k) => (c && c.use ? Promise.resolve().then(() => c.use(k)).catch(() => null) : Promise.resolve(null));
    wait = !!(c && c.use); O.render(); soft();
    dl = use('downloads');
    use('mcp').then(async (m) => {
      mcp = m; wait = false; soft();
      if (!mcp) { ZP.say(MSG.not_added); return; }
      try {
        if (D.kind !== 'battle_card' && D.build_id) { D.version = await Z.save(D, D.change_summary); soft(); }
        await ZP.sync();
      } catch (e) { ZP.say(ZP.err(e), 'err'); }
      document.addEventListener('visibilitychange', () => { if (!document.hidden) ZP.sync().catch(() => {}); });
    });
  };
})();
/* SHARED:END js */
const EMB = __DATA__;
const $ = (id) => document.getElementById(id), el = ZP.el;
const SIDES = ZP.SIDES, LAB = { customer: 'Buyer', rep: 'Our rep', coach: 'Coaching' };
const plural = ZP.plural, cap = ZP.cap, safe = ZP.safe, btn = ZP.btn, out = ZP.link, head = ZP.sectionHead;
const list = (v) => (Array.isArray(v) ? v : []);

/* Every name on the page comes from here: page title, publish title, Ask prompt, refresh line, Sources text.
   The seller is the company in the data. A competitor reads "<company> vs <name>"; a product or a topic has no "vs". */
function names() {
  const s = EMB.subject || {}, name = s.name || '', c = EMB.company || '';
  const title = (s.type === 'competitor' && c ? c + ' vs ' + name : name) + ' learning path';
  return { name, title,
    seller: c ? 'a seller at ' + c : 'a seller',
    about: s.type === 'competitor' ? 'deals where ' + name + ' is the competitor' : s.type === 'product' ? name + ' deals' : 'calls about ' + name };
}

/* Counts are worked out from what the page shows, never stored. */
const dealOf = (id) => list(EMB.deals).find((d) => d.id === id);
function quotes() {
  const all = [], seen = new Set();
  const add = (q) => { if (!q || !q.text) return; const k = q.callUrl + '|' + q.sec + '|' + q.text; if (!seen.has(k)) { seen.add(k); all.push(q); } };
  EMB.sections.forEach((s) => s.rows.forEach((r) => SIDES.forEach((k) => list(r[k] && r[k].quotes).forEach((q) => { add(q); if (q.reply && q.reply.text) add(ZP.replyOf(q)); }))));
  list(EMB.clips).forEach((c) => { add(c.buyer); add(c.rep); });
  list(EMB.coach).forEach((q) => add(q));
  list(EMB.scenarios).forEach((s) => list(s[4]).forEach((q) => add(q)));
  return all;
}
function calls() {
  const by = {};
  quotes().forEach((q) => { const c = by[q.callUrl] || (by[q.callUrl] = { url: q.callUrl, title: '', date: q.date || '', dealId: q.dealId, internal: q.callType === 'internal', qs: [] }); c.qs.push(q); if (!c.title && q.call) c.title = q.call; });
  return Object.values(by).sort((a, b) => (a.date < b.date ? -1 : 1));
}
/* The call opens 5 seconds before the quote, so the lead-in is heard: the same rule as the shared call link. */
const qUrl = (q) => q.callUrl + (q.sec == null ? '' : (String(q.callUrl).indexOf('?') < 0 ? '?' : '&') + 't=' + Math.max(0, q.sec - 5));
const qItem = (q) => ({ t: '"' + q.text + '"', url: qUrl(q), sub: [q.speaker, ZP.fmtDate(q.date), q.sec == null ? '' : 'Evidence ' + ZP.ts(q.sec)].filter(Boolean).join(', ') });
const qLine = (q) => '"' + q.text + '" ' + [LAB[q.role], q.speaker, (dealOf(q.dealId) || {}).name, ZP.fmtDate(q.date), q.sec == null ? '' : 'Evidence ' + ZP.ts(q.sec)].filter(Boolean).join(', ');
const qbox = (q) => { const b = el('div', 'qb ' + (q.role || '')); b.append(el('span', 'lab', LAB[q.role] || ''), ZP.quote(q, true)); return b; };
const pairs = (v, lst) => { lst.forEach(([lead, text]) => { const li = el('li'); li.append(el('b', '', lead + ' '), document.createTextNode(text)); v.append(li); }); return v; };
function scope() {
  const r = EMB.range || {}, f = EMB.filter || {}, o = list(f.outcomes), st = list(f.stages);
  return 'Built from ' + (o.length ? o.join(', ').replace(/, ([^,]*)$/, ' and $1') : 'all') + ' deals, ' + ZP.fmtDate(r.from) + ' to ' + ZP.fmtDate(r.to) + ', ' + (st.length ? 'stage at call time: ' + st.join(', ') : 'any stage') + '.'
    + (EMB.subject.type === 'topic' ? ' Zime has no tag for a topic in call data, so the counts cover only the deals whose calls were read.' : '')
    + (EMB.mode === 'document' && EMB.document && EMB.document.name ? ' Checked against ' + EMB.document.name + '.' : '');
}

/* Tabs come from the data: Deals, one tab per section, then the course tabs. */
const FIXED = { watch: 'Watch', discovery: 'Discovery', path: '30-day path', practice: 'Practice', quiz: 'Quiz', ask: 'Ask', manager: 'Manager view', sources: 'Sources' };
function tabs() {
  const doc = EMB.mode === 'document', skip = { watch: !list(EMB.clips).length, practice: !list(EMB.scenarios).length };
  return [{ key: 'deals', label: 'Deals', n: list(EMB.deals).length }].concat(
    EMB.sections.map((s) => ({ key: s.key, label: s.tab || s.title, n: s.rows.length, tag: doc && s.origin === 'calls' ? 'From calls' : '' })),
    Object.keys(FIXED).filter((k) => !skip[k]).map((k) => ({ key: k, label: FIXED[k] })));
}

const DRAW = {
  deals(v) {
    const d = list(EMB.deals), g = el('div', 'deals'), all = quotes(), of = (x) => all.filter((q) => q.dealId === x.id), bare = d.filter((x) => !of(x).length).length;
    v.append(ZP.tiles(), head('Deals'), el('p', 'z-note', scope()));
    /* A card is drawn for a deal that has a quote on the page. The others are counted, not shown. */
    d.filter((x) => of(x).length).forEach((x) => {
      const c = el('div', 'deal'), top = el('div', 'z-mr'), cnt = el('div', 'z-mr'), qs = of(x);
      const meta = [x.close ? (x.outcome === 'open' ? 'Close date ' : 'Closed ') + ZP.fmtDate(x.close) : '', x.outcome === 'open' ? x.stage : '', x.amount, x.owner].filter(Boolean).join(', ');
      top.append(ZP.chip(x.outcome)); cnt.append(ZP.num(qs.length, 'quote', () => qs.map(qItem))); c.append(top, el('h3', '', x.name));
      if (meta) c.append(el('div', 'meta', meta));
      if (x.reason) c.append(el('p', '', 'Recorded reason: ' + x.reason));
      if (x.story) c.append(el('p', '', x.story));
      c.append(cnt);
      if (safe(x.url)) { const p = el('div', 'go'); p.append(out('Open deal in Zime', x.url)); c.append(p); }
      g.append(c);
    });
    v.append(g.children.length ? g : ZP.na());
    if (bare) v.append(el('p', 'z-note', plural(bare, 'deal') + ' in this build had no quote on ' + (bare === 1 ? 'its' : 'their') + ' calls and ' + (bare === 1 ? 'is' : 'are') + ' not shown as ' + (bare === 1 ? 'a card.' : 'cards.')));
  },
  watch(v) {
    v.append(head('Watch'));
    list(EMB.clips).forEach((c) => { const card = el('div', 'card'), p = el('div', 'pair'); p.append(qbox(c.buyer), qbox(c.rep)); card.append(el('h3', '', c.title)); if (c.line) card.append(el('p', '', c.line)); card.append(p); v.append(card); });
  },
  discovery(v) {
    const ol = el('ol', 'dq'), p = el('div', 'pair');
    list(EMB.discovery).forEach((t) => ol.append(el('li', '', t))); list(EMB.coach).forEach((q) => p.append(qbox(q)));
    v.append(head('Discovery questions'), ol.children.length ? ol : ZP.na(), head('Coaching'), p.children.length ? p : ZP.na());
  },
  path(v) {
    const ctl = el('div', 'ctl'), lab = el('label', '', 'Start date'), start = el('input', 'field'), note = el('span', 'z-note', savedNote), pct = el('p'), bar = el('div', 'pbar'), fill = el('i');
    const setBar = () => { const p = pctOf(state, me); pct.textContent = p + '% of your path is complete' + (me && signed[me] ? '. Signed off by your manager.' : '.'); fill.style.width = p + '%'; };
    start.type = 'date'; start.id = 'start'; start.style.width = 'auto'; start.value = state.start; lab.htmlFor = 'start'; note.id = 'saved'; pct.setAttribute('aria-live', 'polite');
    start.onchange = () => { if (start.value) { state.start = start.value; save(); paint('path'); } };
    bar.append(fill); ctl.append(lab, start, note); v.append(head('Your 30-day path'), ctl, pct, bar);
    list(EMB.path).forEach((ph) => { v.append(head(ph.title)); list(ph.tasks).forEach((t) => {
      const id = t.id, row = el('div', 'task'), c = el('input'), body = el('div'), l = el('label', '', t.title);
      c.type = 'checkbox'; c.id = 'c-' + id; c.checked = isDone(state, id, me); c.disabled = !ready || id === 'qz' || id === 'so'; l.htmlFor = c.id;
      c.onchange = () => { state.done[id] = c.checked; setBar(); save(); };
      body.append(l, el('small', '', t.hint || ''));
      if (safe(t.url)) body.append(out('Open the recording', t.url)); else if (t.tab) { const a = el('a', '', 'Open'); a.href = '#' + t.tab; body.append(a); }
      row.append(c, body, el('span', 'due', due(t.day)));
      if (t.assignment) { const s = el('div', 'sub'), i = el('input', 'field'), m = el('small', 'z-note'); i.type = 'url'; i.disabled = !ready; i.value = state.links[id] || ''; i.placeholder = 'https:// link to your doc'; i.setAttribute('aria-label', 'Link for ' + t.title);
        i.onchange = () => { const x = i.value.trim(); if (x && !safe(x)) { m.textContent = 'Use a link that starts with https://'; return; } m.textContent = ''; state.links[id] = x; save(); }; s.append(i, m); row.append(s); }
      v.append(row); }); });
    setBar();
  },
  practice(v) {
    v.append(head('Role plays'));
    list(EMB.scenarios).forEach((s) => {
      const c = el('div', 'card'), url = plays[s[0]], ul = el('ul'), g = el('div', 'pair'); c.append(el('h3', '', s[1]), el('p', '', s[2]));
      list(s[3]).forEach((x) => ul.append(el('li', '', x))); list(s[4]).forEach((q) => g.append(qbox(q))); c.append(el('span', 'lab', 'Good looks like'), ul, g);
      c.append(safe(url) ? out('Open Zime role play', url) : el('p', 'z-note', 'Zime role play link not added yet.'));
      if (mgr && db) { const f = el('div', 'ctl'), i = el('input', 'field'), m = el('span', 'z-note'); i.type = 'url'; i.style.flex = '1'; i.value = url || ''; i.placeholder = 'https:// Zime role play link'; i.setAttribute('aria-label', 'Role play link for ' + s[1]);
        f.append(i, btn('Save link', 'lg', () => { const x = i.value.trim(); if (x && !safe(x)) { m.textContent = 'Use a link that starts with https://'; return; } const n = Object.assign({}, plays); n[s[0]] = x; db.doc('config/roleplays').set(n).catch(() => { m.textContent = 'Not saved. Try again.'; }); }), m); c.append(f); }
      v.append(c);
    });
  },
  /* Quiz: the options are shuffled for each attempt. The radio value is the option's place in the data, so the score needs no map back. */
  quiz(v, retake) {
    const QZ = list(EMB.quiz), last = state.tries[state.tries.length - 1], f = el('form');
    v.append(head('Quiz: ' + names().name), el('p', 'z-note', 'Questions and one short answer, all from the calls in this path. Your answers are saved with your progress, and the page owner and editors can see them.'));
    if (last && !retake) {
      v.append(el('p', '', 'You scored ' + score(last.a) + ' out of ' + QZ.length + '.'));
      QZ.forEach((q, i) => { if (last.a[i] !== q[2]) { const c = el('div', 'card'); c.append(el('h3', '', (i + 1) + '. ' + q[0]), el('p', '', 'Right answer: ' + q[1][q[2]])); v.append(c); } });
      v.append(btn('Take it again', 'lg', () => { v.textContent = ''; DRAW.quiz(v, true); })); return;
    }
    const order = QZ.map((q) => shuffle(q[1].length));
    QZ.forEach((q, i) => { const s = el('fieldset', 'card'); s.append(el('legend', '', (i + 1) + '. ' + q[0]));
      order[i].forEach((j) => { const l = el('label', 'opt'), x = el('input'); x.type = 'radio'; x.name = 'z' + i; x.value = j; x.required = true; l.append(x, el('span', '', q[1][j])); s.append(l); }); f.append(s); });
    const s = el('div', 'card'), l = el('label', '', EMB.quizPrompt || ''), t = el('textarea', 'field'), b = el('button', 'z-btn pri lg', 'Submit answers');
    t.id = 'zt'; l.htmlFor = 'zt'; l.style.fontWeight = '600'; t.rows = 4; t.required = true; t.maxLength = 1000; s.append(l, t); b.disabled = !ready; f.append(s, b);
    f.onsubmit = (e) => { e.preventDefault(); if (!ready) return;
      const a = QZ.map((q, i) => Number(f.querySelector('input[name="z' + i + '"]:checked').value));
      state.tries = state.tries.concat({ at: new Date().toISOString(), a, o: order.map((x) => x.join('')), text: t.value.trim() }).slice(-10); state.done.qz = true; save(); paint('quiz'); window.scrollTo(0, $('z-nav').getBoundingClientRect().top + window.scrollY); };
    v.append(f);
  },
  ask(v) {
    const n = names(), q = el('textarea', 'field'), ans = el('div', 'card'), lab = el('label', 'z-note', 'Your question'), p = el('p');
    v.append(head('Ask about ' + n.name), el('p', '', 'Claude answers only from the quotes and deals in this path, and names the call it used. Check anything important before you use it on a call.'));
    if (!sample) { v.append(el('p', 'z-note', 'Asking works when this page is open in Claude and you are signed in.')); return; }
    q.id = 'q'; q.rows = 3; q.placeholder = EMB.askPlaceholder || ''; lab.htmlFor = 'q'; ans.hidden = true; ans.style.whiteSpace = 'pre-wrap';
    const go = btn('Ask Claude', 'pri lg', () => { const x = q.value.trim(); if (!x) return; go.disabled = true; ans.hidden = false; ans.textContent = 'Thinking';
      const facts = JSON.stringify({ deals: EMB.deals, sections: EMB.sections, clips: EMB.clips, coach: EMB.coach });
      sample('You coach ' + n.seller + ' on ' + n.about + '. Answer in under 150 words using only the DATA. Quote buyers or reps word for word when useful and name the call (deal and date) you used. Do not invent results, prices or loss reasons; say when the data does not cover it. No dashes.\nDATA:\n' + facts + '\nQUESTION: ' + x, { onText: (r) => { ans.textContent = r.text; } })
        .then((r) => { ans.textContent = r.text; }, (e) => { ans.textContent = e && e.code === 'not_granted' ? 'Asking is not allowed for this page.' : 'Claude could not answer just now. Try again in a minute.'; }).then(() => { go.disabled = false; }); });
    p.append(go); v.append(lab, q, p, ans);
  },
  manager(v) {
    const box = el('div'), QZ = list(EMB.quiz), all = tasksAll();
    v.append(head('Team progress'), el('p', '', 'Visible to the page owner and editors. Sign off once you have heard a rep run the discovery questions and handle two objections.'), box);
    if (!db) { box.append(el('p', 'z-note', 'Team progress appears when reps open this page in Claude and are signed in.')); return; }
    if (!mgr) { box.append(el('p', 'z-note', 'Only the page owner and editors can see team progress.')); return; }
    if (!team.length) { box.append(el('p', 'z-note', 'No rep has saved progress yet. Share the page, and reps will appear here.')); return; }
    Promise.resolve(user.profiles(team.map((r) => r.id))).then((ps) => {
      const w = el('div', 'scroll'), tb = el('table'), hr = el('tr'); box.textContent = '';
      ['Rep', 'Progress', 'Quiz', 'Written answer', 'Assignments', 'Sign-off'].forEach((h) => hr.append(el('th', '', h))); tb.append(hr);
      team.forEach((r) => { const d = r.d, tr = el('tr'), tries = list(d.tries), lt = tries[tries.length - 1], ac = el('td'), sc = el('td'), on = !!signed[r.id];
        tr.append(el('td', '', (ps[r.id] && ps[r.id].name) || 'Someone'), el('td', 'nw', pctOf(d, r.id) + '%'), el('td', 'nw', lt && Array.isArray(lt.a) ? score(lt.a) + ' of ' + QZ.length : 'Not taken'), el('td', '', lt ? String(lt.text || '') : ''));
        all.filter((t) => t.assignment).forEach((t) => { const u = d.links && d.links[t.id]; if (safe(u)) ac.append(out(t.title, u), el('br')); }); if (!ac.childNodes.length) ac.append(ZP.na()); tr.append(ac);
        if (on) sc.append(el('p', 'ok', 'Signed off'));
        sc.append(btn(on ? 'Remove sign-off' : 'Sign off', 'sm', () => { const ref = db.doc('signoffs/' + r.id); (on ? ref.delete() : ref.set({ at: new Date().toISOString() })).catch(() => { sc.append(el('p', 'z-note', 'Not saved. Try again.')); }); }));
        tr.append(sc); tb.append(tr); });
      w.append(tb); box.append(w);
    });
  },
  sources(v) {
    const cs = calls(), n = names(), tb = el('table'), hr = el('tr'), w = el('div', 'scroll'), pub = el('ul', 'rows'), seen = {};
    v.append(head('Sources'), el('p', '', (cs.length ? plural(cs.length, 'recorded call') + ' between ' + ZP.fmtDate(cs[0].date) + ' and ' + ZP.fmtDate(cs[cs.length - 1].date) + ', read from Zime for the ' + n.title + '. ' : 'No recorded call is quoted in this path. ')
      + 'Built ' + ZP.fmtDate(EMB.builtAt) + '. ' + scope() + ' Quotes are verbatim from transcripts, including transcription errors. [...] marks text left out.'));
    ['Date', 'Call', 'Deal', 'Outcome', 'Quotes', ''].forEach((h) => hr.append(el('th', '', h))); tb.append(hr);
    cs.forEach((c) => { const d = dealOf(c.dealId), tr = el('tr'), td = [el('td', 'nw', ZP.fmtDate(c.date)), el('td', '', c.title || 'Call'), el('td'), el('td'), el('td'), el('td')];
      td[2].append(d ? (safe(d.url) ? out(d.name, d.url) : d.name) : c.internal ? 'Internal' : ZP.na()); td[3].append(d ? ZP.chip(d.outcome) : c.internal ? 'Internal coaching' : ZP.na());
      td[4].append(ZP.num(c.qs.length, 'quote', () => c.qs.map(qItem))); td[5].append(out('Open call', c.url)); td.forEach((x) => tr.append(x)); tb.append(tr); });
    w.append(tb); if (cs.length) v.append(w);
    EMB.sections.forEach((s) => s.rows.forEach((r) => list(r.links).forEach((l) => { if (safe(l.url) && !seen[l.url]) { seen[l.url] = 1; const li = el('li'); li.append(out(l.label || l.url.split('/')[2], l.url), document.createTextNode(' used in "' + r.title + '"')); pub.append(li); } })));
    if (pub.children.length) v.append(head('Public pages'), pub);
    v.append(head('Checks'), list(EMB.checks).length ? pairs(el('ul', 'rows'), EMB.checks) : ZP.na());
  },
};
function section(v, s) {
  const need = { win: 'won', lose: 'lost' }[s.key];
  v.append(head(s.title || s.tab, s.rows, EMB.mode === 'document' && s.origin === 'calls' ? 'From calls' : ''));
  if (s.rows.length) v.append(ZP.rowGrid(s.rows));
  else v.append(need && !list(EMB.deals).some((d) => d.outcome === need) ? el('p', 'z-note', 'This build has no ' + need + ' deals.') : ZP.na());
}
/* The four tabs a person types or ticks in are not redrawn by a background sync, only when their own data changes. */
const KEEP = ['path', 'practice', 'quiz', 'ask'];
let shown = '';
function paint(key) {
  const v = $('view'), s = EMB.sections.find((x) => x.key === key); v.textContent = '';
  shown = key + '|' + ((EMB.version && EMB.version.id) || '') + '|' + (EMB.build_id || '');
  if (s) section(v, s); else DRAW[key](v);
}
function show(key) {
  if (KEEP.includes(key) && shown === key + '|' + ((EMB.version && EMB.version.id) || '') + '|' + (EMB.build_id || '')) return;
  paint(key);
}
const repaint = (...keys) => { if (keys.includes(ZP.tab)) paint(ZP.tab); };
function render() {
  const n = names(), H = EMB.hero || {};
  ZP.head({ eyebrow: 'Learning path \u00B7 ' + n.name, title: H.title || n.title, accent: H.accent, sub: [H.lede] });
  ZP.tabs(tabs(), show);
}

/* Export: the whole path in page order. It never holds personal progress, answers given, or which quiz option is right. */
function blocks() {
  const n = names(), H = EMB.hero || {}, B = [], all = quotes(), cs = calls();
  const add = (k, t, url) => { if (t != null && String(t) !== '') B.push(safe(url) ? { k, t: String(t), url } : { k, t: String(t) }); };
  add('h1', n.title); add('p', H.title); add('p', H.lede); add('p', 'Built ' + ZP.fmtDate(EMB.builtAt) + '. ' + scope());
  add('h2', 'Deals');
  if (list(EMB.deals).length) B.push({ k: 'table', head: ['Deal', 'Outcome', 'Stage', 'Close date', 'Quotes'], rows: EMB.deals.map((d) => [d.name, cap(d.outcome), d.stage || '', ZP.fmtDate(d.close), String(all.filter((q) => q.dealId === d.id).length)]) }); else add('p', 'N/A');
  list(EMB.deals).forEach((d) => { if (d.story || d.reason) add('li', d.name + ': ' + [d.reason ? 'Recorded reason: ' + d.reason : '', d.story].filter(Boolean).join(' ')); });
  ZP.rowBlocks(EMB.sections).forEach((b) => B.push(b));
  if (list(EMB.clips).length) { add('h2', 'Watch'); EMB.clips.forEach((c) => { add('h3', c.title); add('p', c.line); add('q', qLine(c.buyer), qUrl(c.buyer)); add('q', qLine(c.rep), qUrl(c.rep)); }); }
  add('h2', 'Discovery questions'); list(EMB.discovery).forEach((x) => add('li', x));
  add('h2', 'Coaching'); list(EMB.coach).forEach((q) => add('q', qLine(q), qUrl(q))); if (!list(EMB.coach).length) add('p', 'N/A');
  add('h2', '30-day path'); list(EMB.path).forEach((ph) => { add('h3', ph.title); list(ph.tasks).forEach((t) => add('li', t.title + (t.day != null ? ' (day ' + t.day + ')' : '') + (t.hint ? ': ' + t.hint : ''), t.url)); });
  if (list(EMB.scenarios).length) { add('h2', 'Role plays'); EMB.scenarios.forEach((s) => { add('h3', s[1]); add('p', s[2]); list(s[3]).forEach((x) => add('li', 'Good looks like: ' + x)); list(s[4]).forEach((q) => add('q', qLine(q), qUrl(q))); }); }
  add('h2', 'Quiz'); list(EMB.quiz).forEach((q, i) => { add('h3', (i + 1) + '. ' + q[0]); q[1].forEach((o) => add('li', o)); }); add('p', EMB.quizPrompt);
  add('h2', 'Check before reps use this'); list(EMB.checks).forEach(([b, x]) => add('li', b + ' ' + x));
  add('h2', 'Calls used');
  if (cs.length) B.push({ k: 'table', head: ['Date', 'Call', 'Deal', 'Outcome', 'Quotes'], rows: cs.map((c) => { const d = dealOf(c.dealId); return [ZP.fmtDate(c.date), c.title || 'Call', d ? d.name : c.internal ? 'Internal' : '', d ? cap(d.outcome) : c.internal ? 'Internal coaching' : '', String(c.qs.length)]; }) }); else add('p', 'N/A');
  return B;
}

/* Personal progress, quiz tries, sign off and role play links stay in this page's own database. Versions and publish are in Zime. */
let state = { start: new Date().toLocaleDateString('en-CA'), done: {}, links: {}, tries: [] }, ready = false, db = null, user = null, me = null, mgr = false, signed = {}, plays = {}, team = [], sample = null, savedNote = 'Loading your progress', queue = Promise.resolve();
const tasksAll = () => list(EMB.path).flatMap((p) => list(p.tasks));
const isDone = (s, id, uid) => (id === 'so' ? !!signed[uid] : !!(s.done && s.done[id]));
const pctOf = (s, uid) => { const all = tasksAll(); return all.length ? Math.round(all.filter((t) => isDone(s, t.id, uid)).length / all.length * 100) : 0; };
const score = (a) => list(EMB.quiz).filter((q, i) => a[i] === q[2]).length;
const shuffle = (n) => { const o = Array.from({ length: n }, (x, i) => i); for (let i = n - 1; i > 0; i -= 1) { const j = Math.floor(Math.random() * (i + 1)), t = o[i]; o[i] = o[j]; o[j] = t; } return o; };
function due(d) { const x = new Date(state.start + 'T00:00:00'); if (isNaN(x) || d == null) return d == null ? '' : 'Day ' + d; x.setDate(x.getDate() + d - 1); return 'Due ' + x.toLocaleDateString(undefined, { month: 'short', day: 'numeric' }); }
const saved = (t) => { savedNote = t; const n = $('saved'); if (n) n.textContent = t; };
function save() {
  if (db && me) queue = queue.then(() => db.doc('progress/' + me).set(JSON.parse(JSON.stringify(state)))).then(() => saved('Saved. Your manager can see this.'), () => saved('Not saved. Ask the page owner for contributor access.'));
  else { try { localStorage.setItem('clp-' + EMB.slug, JSON.stringify(state)); saved('Saved in this browser only.'); } catch (e) { saved('Not saved. This browser blocks page storage.'); } }
}
function merge(d) { if (d) state = { start: d.start || state.start, done: Object.assign({}, d.done), links: Object.assign({}, d.links), tries: Array.isArray(d.tries) ? d.tries.slice(-10) : [] }; }
function local() { try { merge(JSON.parse(localStorage.getItem('clp-' + EMB.slug))); } catch (e) { /* start empty */ } db = null; ready = true; saved('Saved in this browser only.'); repaint('path', 'quiz', 'manager'); }

ZP.init({ data: EMB, render, blocks, title: () => names().title });
if (!(window.claude && window.claude.use)) local();
else {
  const use = (k) => Promise.resolve().then(() => window.claude.use(k)).catch(() => null);
  use('sample').then((s) => { sample = s || null; repaint('ask'); });
  Promise.all([use('db'), use('user')]).then(([d, u]) => {
    if (!d || !u) { local(); return; }
    db = d; user = u;
    Promise.all([user.id(), user.canEdit()]).then(([id, ed]) => {
      me = id; mgr = !!ed; if (!me) { local(); return; }
      const t = setTimeout(() => saved('Still loading. Check your connection.'), 10000);
      db.doc('progress/' + me).get().then((s) => { clearTimeout(t); if (s && s.exists) merge(s.data()); ready = true; saved('Your manager can see what you save here.'); repaint('path', 'quiz'); }, () => { clearTimeout(t); local(); });
      db.doc('config/roleplays').onSnapshot((s) => { plays = s && s.exists ? Object.assign({}, s.data()) : {}; repaint('practice'); }, () => {});
      if (mgr) {
        db.collection('progress').onSnapshot((q) => { team = q.docs.map((x) => ({ id: x.id, d: x.data() })); repaint('manager'); }, () => {});
        db.collection('signoffs').onSnapshot((q) => { signed = {}; q.docs.forEach((x) => { signed[x.id] = 1; }); repaint('manager', 'path'); }, () => {});
      } else { repaint('manager'); db.doc('signoffs/' + me).onSnapshot((s) => { signed = {}; if (s && s.exists) signed[me] = 1; repaint('path'); }, () => {}); }
    }, () => local());
  });
}
</script>
</body>
</html>

```



&nbsp;