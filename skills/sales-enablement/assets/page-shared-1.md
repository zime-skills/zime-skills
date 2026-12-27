A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```html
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
#z-nav{display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.25) transparent;padding-top:10px;padding-bottom:10px;color:#c3c6bb}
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
.z-c[data-l]:not(:empty)::before{content:attr(data-l);display:block;margin-bottom:6px;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--z-muted)}
.z-mr{height:auto;min-height:22px;flex-wrap:wrap;white-space:normal}.z-vrow{grid-template-columns:auto minmax(0,1fr)}.z-vrow .z-rv{grid-column:1/3;justify-content:flex-start}}
@media(max-width:480px){.z-tools{display:grid;grid-template-columns:1fr 1fr;width:100%}}
@media print{.z-head,.z-nav,.z-prog,.z-modal,.z-rv,.z-msg,.z-banner,.z-more,.z-sh .z-btn{display:none!important}.z-dark{background:#fff;color:#161714}.z-hero{padding-top:0}.z-sub{color:#4b5563}.z-state{border-color:#6b7280}.z-row{break-inside:avoid}}
/* The export preview: a full screen over the page with its choices on the left and the document on the right. */
.z-ex{position:fixed;inset:0;z-index:25;overflow:auto;background:var(--z-soft)}.z-ex[hidden]{display:none}
.z-exh{position:sticky;top:0;z-index:2;display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:10px 20px;background:var(--z-bg);border-bottom:1px solid var(--z-line)}.z-exh h2{margin:0 auto 0 6px;font-size:16px}.z-exh .z-msg{margin:0;font-size:12px}
.z-exb{display:grid;grid-template-columns:270px minmax(0,1fr);gap:20px;max-width:1240px;margin:0 auto;padding:20px}
.z-exa{align-self:start;position:sticky;top:72px;max-height:calc(100vh - 92px);overflow:auto;padding:16px;background:var(--z-bg);border:1px solid var(--z-line);border-radius:10px;font-size:13px}
.z-exa h3{margin:18px 0 8px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--z-muted)}.z-exa h3:first-child{margin-top:0}.z-exa p{margin:6px 0;color:var(--z-muted);font-size:12px}.z-exa .z-seg{margin:0}.z-exa label{display:flex;gap:8px;align-items:flex-start;margin:5px 0}
.z-sheet{min-width:0;padding:32px 56px 56px;background:var(--z-bg);border:1px solid var(--z-line);border-radius:4px;box-shadow:0 2px 14px rgba(0,0,0,.08)}
.z-sheet h1{margin:0 0 8px;font-size:26px;line-height:1.2}.z-sheet h2{margin:36px 0 12px;font-size:21px;color:#0a7cc4;scroll-margin-top:80px}.z-sheet h3{margin:20px 0 6px;font-size:15px}
.z-sheet p{margin:6px 0;color:var(--z-body);white-space:pre-wrap}.z-sheet ul{margin:6px 0;padding-left:20px;color:var(--z-body)}.z-sheet li{margin:6px 0;white-space:pre-wrap}.z-sheet li b{color:var(--z-ink)}.z-sheet blockquote{display:inline-block;margin:4px 0;padding-left:12px;border-left:3px solid var(--z-line);color:var(--z-muted);font-style:italic}
.z-sheet a,.z-sheet .z-exl{margin-right:6px;color:var(--z-link);text-decoration:underline}
.z-exw{overflow-x:auto}.z-sheet table{width:100%;border-collapse:collapse;margin:8px 0;font-size:12.5px}.z-sheet th{padding:7px 10px;background:#0a7cc4;border:1px solid #0a7cc4;color:#fff;text-align:left}.z-sheet td{padding:8px 10px;border:1px solid var(--z-line);vertical-align:top;color:var(--z-body);white-space:pre-wrap}.z-sheet td b{color:var(--z-ink);display:block}
.z-cover{margin:-32px -56px 28px;padding:90px 56px 80px;background:linear-gradient(135deg,#06243f,#0a7cc4 70%,#5aa832)}.z-sheet .z-cover h1,.z-sheet .z-cover p{margin:0;color:#fff;font-size:38px;font-weight:400;line-height:1.2}.z-sheet .z-cover p:last-child{margin-top:26px;font-size:16px}
.z-toc{columns:2;padding-left:20px}.z-toc button{padding:0;border:0;background:none;font:inherit;color:var(--z-link);cursor:pointer;text-align:left}
.z-sheet .z-lk{color:var(--z-link);text-decoration:underline}.z-ed{border-radius:3px;outline:none}.z-ed:hover{background:rgba(254,127,80,.1)}.z-ed:focus{box-shadow:0 0 0 2px var(--z-accent)}.z-ed.changed{background:#fff3bf;color:var(--z-ink)}.z-sheet .z-add{background:#e8f7df;color:var(--z-ink)}.z-sheet .z-add.changed{background:#fff3bf}
.z-rm{border:0;background:none;padding:0 6px;color:var(--z-muted);font-size:16px;line-height:1;cursor:pointer;opacity:0}li:hover>.z-rm,tr:hover .z-rm,.z-exq:hover>.z-rm,.z-rm:focus-visible{opacity:1}@media(hover:none){.z-rm{opacity:1}}
@media(max-width:860px){.z-exb{display:block;padding:12px}.z-exa{position:static;max-height:none;margin-bottom:12px}.z-sheet{padding:20px 16px 32px}.z-cover{margin:-20px -16px 20px;padding:48px 16px}.z-toc{columns:1}}
div.z-hd>span:only-child{display:block}
/* Side panel, after the app's battle card drawer. */
.z-modal.dw{background:rgba(15,23,42,.32)}
.z-mbox.dw{width:520px;border-left:1px solid #e2e8f0;box-shadow:-8px 0 24px rgba(15,23,42,.08);background:#fff;color:#333;font:13px/1.5 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;text-align:left;animation:zp-in .2s ease-out}
@keyframes zp-in{from{transform:translateX(24px);opacity:0}to{transform:none;opacity:1}}
@media(prefers-reduced-motion:reduce){.z-mbox.dw{animation:none}}
@media(max-width:640px){.z-mbox.dw{width:100%}}
.zp-hd{display:flex;flex-direction:column;gap:10px;padding:20px 20px 14px;border-bottom:1px solid #e5e7eb}
.zp-bar{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:32px}
.z-mbox .zp-title{margin:0;font-size:16px;line-height:22px;font-weight:600;color:#333}
.z-mbox .zp-count{margin:-4px 0 0;font-size:13px;color:#6b7280}
.zp-close{height:32px;padding:0 10px;margin-right:-10px;border:0;border-radius:8px;background:none;color:#333;font:500 13px/1 inherit;font-family:inherit;cursor:pointer}.zp-close:hover{background:#f3f4f6}
.zp-seg{display:flex;flex-wrap:wrap;gap:6px}
.zp-seg button{height:28px;padding:0 12px;border:1px solid #d1d5db;border-radius:99px;background:#fff;color:#333;font:inherit;font-size:13px;line-height:1;white-space:nowrap;cursor:pointer}
.zp-seg button:hover{background:#f3f4f6}.zp-seg button[aria-pressed=true]{background:#397978;border-color:#397978;color:#fff}
.zp-find{display:block;width:100%;height:34px;padding:0 10px;border:1px solid #d1d5db;border-radius:8px;background:#fff;color:#333;font:inherit}
.zp-body{flex:1;min-height:0;overflow-y:auto;padding:16px 20px;background:#fff}
.zp-cards{display:flex;flex-direction:column;gap:12px}
.zp-card{padding:16px;border:1px solid #e5e7eb;border-radius:10px;box-shadow:0 1px 2px rgba(0,0,0,.05);display:flex;flex-direction:column;gap:8px}
.zp-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.z-mbox a.zp-name,.zp-name{font-size:14px;font-weight:600;color:#397978;text-decoration:none}.z-mbox a.zp-name:hover{text-decoration:underline}span.zp-name{color:#333}
.z-mbox .zp-meta{margin:-6px 0 0;color:#6b7280}
.z-mbox .zp-none,.z-mbox .zp-note{margin:0;color:#6b7280}
.z-mbox .zp-empty{margin:0;padding:28px 16px;border:1px dashed #d1d5db;border-radius:10px;text-align:center;color:#6b7280}
.zp-h4{margin:0;font-size:14px;font-weight:600}
.zp-list{display:flex;flex-direction:column}
.zp-m{display:flex;flex-direction:column;gap:8px;padding:10px 0;border-top:1px solid #f3f4f6}.zp-m:first-child{padding-top:2px;border-top:0}.zp-m:last-child{padding-bottom:0}
.zp-m blockquote{margin:0;padding-left:10px;border-left:3px solid #d1d5db;color:#333;font-size:13px;line-height:20px}
.zp-by{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 12px;font-size:12px;color:#6b7280}
.z-mbox a.zp-play{margin-left:auto;color:#4b5563;font-weight:500;text-decoration:none}.z-mbox a.zp-play:hover{text-decoration:underline}
.zp-rep{display:flex;flex-direction:column;gap:6px;color:#4b5563}.z-mbox .zp-rep p{margin:0;line-height:20px}.zp-rep b{color:#333;font-weight:600}.zp-rep .zp-by{justify-content:flex-start}
.zp-badge{display:inline-flex;align-items:center;flex:none;height:20px;padding:0 8px;border:1px solid #e5e7eb;border-radius:99px;background:#f9fafb;color:#4b5563;font-size:11px;font-weight:700;line-height:1;white-space:nowrap}
.zp-badge.won{color:#15803d;background:#dcfce7;border-color:#bbf7d0}.zp-badge.loss{color:#b91c1c;background:#fef2f2;border-color:#fecaca}.zp-badge.warn{color:#a16207;background:#fef9c3;border-color:#fde68a}
.zp-more{align-self:flex-start;border:0;background:none;padding:6px 0 0;color:#397978;font:inherit;font-weight:500;cursor:pointer}
.zp-ft{padding:12px 20px;border-top:1px solid #e5e7eb}.zp-ft[hidden]{display:none}
.z-mbox a.zp-go{display:flex;align-items:center;justify-content:center;min-height:44px;padding:0 16px;border-radius:8px;background:#397978;color:#fff;font-size:14px;font-weight:600;text-align:center;text-decoration:none}.z-mbox a.zp-go:hover{background:#2f6665}
/* SHARED:END css */
@@NEXT@@
<!-- SHARED:BEGIN v1 header -->
<div class="z-dark">
<header class="wrap z-head"><span class="z-logo" aria-label="Zime"><svg xmlns="http://www.w3.org/2000/svg" viewBox="-0.4 2.1 4176.4 1390.3" width="418" height="139"><path d="M592 114l-64 8-59 13-48 15-42 17-32 16-45 26-59 41-53 47-41 44-39 52-24 39-36 72-20 55-10 33-9 40-10 73 0 94 9 65 13 58 21 63 26 58 14 25 21 35 42 58 40 44 40 36 49 37 44 28 72 36 55 20 39 11 38 8 69 10 93 0 74-10 51-12 65-22 58-26 59-35 56-41 44-40 38-43 38-50 31-51 31-63 20-56 16-60 10-65 1-40-1-82-6-52-7-33-19-67-11-31-15-33-18-35-21-35-27-40-85 0-365 366 2 18-4 21-4 9-15 17-10 9-19 6-13 2-23-5-8-3-8-6-18-19-6-21-1-15 3-16 4-11 13-15 13-11 23-7 25 1 366-365 0-85-52-35-42-23-43-20-60-21-51-13-56-10-40-3zM684 242l47 6 51 11 37 12 19 8 56 28 14 13 5 15-5 16-11 12-13 5-10 0-58-28-37-14-43-12-45-7-51-1-50 1-43 7-46 12-44 17-37 18-49 32-31 26-27 26-32 39-31 48-21 40-12 31-10 33-5 23-8 51 0 81 7 52 17 60 23 52 15 28 18 27 15 21 23 26 22 22 38 32 24 17 46 26 30 13 43 16 47 10 40 5 87-1 46-7 41-11 33-12 39-18 32-19 37-26 30-25 19-19 22-26 27-36 15-26 21-40 20-55 7-31 5-25 4-40-1-62-3-33-6-33-15-52-18-42-17-32-4-15 6-17 10-10 6-3 9-3 6 1 12 4 7 6 7 11 27 51 16 46 15 64 7 55 2 46-5 53-8 48-7 30-20 58-30 57-18 30-44 55-33 34-29 25-43 32-76 40-21 8-52 15-37 9-61 6-42 2-52-5-48-8-29-7-57-20-58-30-30-18-55-44-34-33-25-29-32-43-40-76-8-21-15-52-9-39-6-56-2-43 5-53 8-48 7-30 12-37 9-20 29-58 18-30 45-56 36-37 24-20 32-24 32-20 56-29 33-12 50-14 53-9 55-5zM665 465l25 3 33 7 18 10 8 10 4 14-4 14-8 10-11 6-12 2-25-7-27-4-54 0-29 6-27 9-20 9-20 12-32 26-28 32-14 22-8 17-9 24-7 37-1 32 2 32 7 30 12 31 15 25 16 22 26 27 22 16 27 15 31 12 31 7 33 2 36-2 30-6 41-18 34-22 17-16 17-19 12-15 12-19 9-19 8-22 7-33 1-26-1-37-5-25-5-16-1-7 3-13 7-11 11-7 14-3 13 5 12 13 6 12 7 36 4 31 1 27-8 52-4 19-12 33-17 33-7 11-29 36-13 13-15 14-25 19-30 16-34 16-25 7-30 5-28 3-21 1-52-7-21-5-31-12-34-16-12-8-36-29-13-13-14-15-18-25-21-36-12-28-6-23-6-29-3-29-1-23 8-54 4-19 12-33 12-24 12-20 20-26 23-25 39-31 37-20 27-12 33-9 29-4 29-2z" fill="#ff8255"/><path d="M1151 81l-78 79 1 158 158 1 158-157-158-2-2-158z" fill="#4a9694"/><path d="M2164 257l1 147 88 1 91-1 1-73-1-74-93-1zM2804 490l-30 3-26 6-25 9-27 13-16 12-22 17-22 23-17 21-3 1-2-8-1-79-169 1-1 540 2 118 49 1 129-1 1-41 1-353 1-20 4-21 7-21 12-25 11-14 14-13 15-10 19-8 24-7 18-1 22 1 20 4 15 6 13 9 11 11 9 12 9 22 4 13 2 22 1 29 1 404 6 1 45 1 130-1 1-52 2-342 1-24 3-21 8-24 8-17 13-19 12-11 15-10 19-9 21-4 21-2 22 2 19 4 15 6 15 9 12 12 11 15 6 14 6 21 3 24 1 35 0 343 1 49 16 2 88 0 66-1 12-1 0-390-2-89-7-39-12-36-15-31-19-24-19-18-13-10-28-15-21-9-30-8-35-5-36-2-32 1-25 4-21 5-21 9-23 11-22 16-21 17-18 18-22 26-19-30-14-18-22-20-23-14-29-12-33-8-37-5zM3842 490l-41 3-33 6-35 10-32 14-26 14-33 23-29 26-23 25-28 42-18 36-12 31-9 38-5 34-3 39 1 39 5 40 4 24 9 34 11 28 18 35 18 27 22 27 26 25 25 18 27 17 31 15 30 10 31 7 34 5 37 2 38-1 51-6 49-13 42-19 40-25 30-29 15-18 15-23 25-48 11-28 2-10-22-1-135 0-12 22-16 18-21 18-24 13-22 8-25 5-40 1-26-2-28-8-25-11-21-15-16-17-12-21-10-27-7-34-3-23 1-8 55-1 421-1 2-13-1-57-11-69-10-34-10-27-17-34-15-24-19-25-29-31-21-17-27-18-32-16-19-8-28-8-26-5-39-4zM3872 628l23 4 22 8 18 11 15 14 15 22 12 25 12 38 3 11-1 5-186 1-107-2 0-9 4-21 9-28 16-27 22-22 26-16 26-10 35-5zM1808 508l-278 1-1 68 1 66 317 3-343 384 1 137 173 1 433-1 1-34-1-101-366-2 343-386 0-118-2-19zM2165 509l-1 435 1 223 178 0 2-17 0-96-1-545-81-1z" fill="#fff"/></svg></span>
<div class="z-tools"><button class="z-btn" id="b-refresh" type="button">Refresh</button><button class="z-btn" id="b-hist" type="button">Version history</button><button class="z-btn" id="b-export" type="button">Export</button><button class="z-btn pri" id="b-publish" type="button">Publish</button></div></header>
<div class="z-hero wrap"><p class="z-eyebrow" id="z-eb"></p><h1 id="z-h1"></h1><p class="z-sub" id="z-sub"></p></div></div>
<nav class="z-dark z-nav" aria-label="Sections"><div class="wrap" id="z-nav"></div></nav>
<main class="wrap"><div id="view"></div></main>
<!-- SHARED:END header -->
@@NEXT@@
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
     ZP.chip(side)  ZP.na()           the Won, Lost, Open chip and the one empty cell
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
     ZP.shown(row)                    false for a playbook or learning path row that only repeats an earlier one
     ZP.reader(text)                  a note for the Sources tab without build talk; '' when nothing is left
     ZP.dealList(items)               the deal list component, from ZP.dealItems
     ZP.why()                         why review and the Zime buttons are off, or ''
     ZP.link(text, url)  ZP.btn(text, cls, fn)  ZP.plural(n, word)  ZP.safe(url)  ZP.cap(text)  ZP.SIDES  ZP.SRC
     ZP.list(words)                   "a, b and c"
     ZP.sideLabel(side)               "Learning from wins" | "Learning from losses" | "Learning from open deals"
     ZP.modal(build, wide)  ZP.closeModal()       the one dialog. wide: true for the wide box, 'dw' for the drawer
     ZP.redraw()                      draw the open tab again
     ZP.reload()                      read ZP.data again after it was changed in place (deals, links), then draw the page
     ZP.dialogs                       {refresh, history, exportOpen, publish}
     ZP.err(e)  ZP.say(text, kind)    the message for a failed call; the status line (kind: ok | err)
     ZP.coverBlocks, ZP.section, ZP.docRows, ZP.approved, ZP.sayable, ZP.clean, ZP.webLinks
                                      the parts of the exported document that blocks() is built from
     ZP.exportAs(fmt)                 pdf | docx | md, made from blocks(), or from the export preview while it is open
     The Export button opens a preview of blocks(): file type, sections, edits and removals, then the download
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
    too_large: 'This is too large to show here. Open it in your Claude chat.',
    nothing_approved: 'No suggestion is approved. Approve the ones you want, then publish.',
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
  /* Document tags and wording (check tags, "New", "Add to your ...") are used only when the page was checked against one. */
  const hasDoc = () => /^(document|redline|upload)$/.test(D.mode || '') || (D.sections || []).some((s) => (s.rows || []).some((r) => r.source === 'doc'));
  /* A playbook or learning path row that repeats an earlier one (same title, no new deal, quote or suggestion) is not
     drawn. Its suggestions stay tied to the lines of the row that is drawn (line.also), so one decision covers both. */
  let twins = new Set();
  const same = (t) => String(t || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const findTwins = () => {
    twins = new Set(); if (D.kind === 'battle_card') return;
    const first = new Map();
    const lines = (r) => SIDES.flatMap((k) => ((r[k] && r[k].learning) || []).map((g) => [k + ' ' + same(g.text), g])).concat((r.learning || []).map((g) => ['row ' + same(g.text), g]));
    const facts = (r) => SIDES.flatMap((k) => (r[k] ? (r[k].dealIds || []).map((i) => k + ' d ' + i).concat((r[k].quotes || []).map((q) => k + ' q ' + same(q.text))) : []));
    (D.sections || []).forEach((s) => (s.rows || []).forEach((r) => {
      const a = first.get(same(r.title)); if (!a) { first.set(same(r.title), r); return; }
      const has = new Set(facts(a)), by = new Map(lines(a));
      if (r.source === 'doc' || !facts(r).every((x) => has.has(x)) || !lines(r).every((x) => by.has(x[0]))) return;
      twins.add(r);
      /* Not enumerable: the page data that is saved to Zime stays as it was. */
      lines(r).forEach((x) => { const g = by.get(x[0]); if (!g.also) Object.defineProperty(g, 'also', { value: [], configurable: true, writable: true }); if (g.also.indexOf(x[1].id) < 0) g.also.push(x[1].id); });
    }));
  };
  const idsOf = (lines) => lines.flatMap((g) => [g.id].concat(g.also || []));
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
    get: ['kind', 'subject', 'subject_type', 'subject_id', 'version_id', 'stage', 'start_date', 'end_date', 'product', 'quotes', 'outline'],
    versions: ['kind', 'subject', 'subject_type', 'subject_id', 'stage'],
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
    changed: (r.deals && r.deals.changed) || [], dealsChanged: r.deals ? (r.deals.changed || []).length : null, dealsNew: r.deals ? (Array.isArray(r.deals.new) ? r.deals.new.length : r.deals.new || 0) : 0,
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

```



&nbsp;