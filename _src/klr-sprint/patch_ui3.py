p="app.html"; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1, ("COUNT",s.count(old),old[:100])
    s=s.replace(old,new)

css = r"""
/* lernfassung: shared content typography */
.lfc{font-size:.98rem;line-height:1.6}
.lfc p{margin:0}
.lfc h3{font-size:1.12rem;margin:10px 0 0}
.lfc ul,.lfc ol{margin:0;padding-left:22px;display:flex;flex-direction:column;gap:3px}
.lfc ul ul,.lfc ol ol,.lfc ul ol,.lfc ol ul{margin-top:3px}
.lfc code{font-family:var(--mono);font-size:.86em;background:var(--surface-2);border:1px solid var(--line);border-radius:3px;padding:0 4px}
.lfc pre{margin:0;background:var(--surface-2);border:1px solid var(--line);border-radius:6px;padding:10px 12px;overflow-x:auto}
.lfc pre code{border:0;background:none;padding:0;font-size:.84rem;line-height:1.55}
.lfc table{border-collapse:collapse;font-size:.86rem;display:block;overflow-x:auto;max-width:100%;margin-top:4px}
.lfc th,.lfc td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
.lfc th{background:var(--surface-2);font-weight:600}
.lfc p+table,.lfc p+ul,.lfc p+ol,.lfc p+pre{margin-top:6px}
.lfb{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 14px;padding:8px 10px;margin:0 -10px;border-radius:6px;scroll-margin-top:90px;transition:background .3s}
.lfb.is-tp .lfc{color:var(--muted);font-size:.92rem}
.lfb.hl{background:var(--dm-bg);box-shadow:inset 3px 0 0 var(--dm-ink)}
.lfb.flash{animation:lfflash 1.6s ease}
@keyframes lfflash{0%{background:var(--dm-bg)}100%{background:transparent}}
.lfq{align-self:start;display:inline-flex;align-items:center;gap:6px;padding:3px 9px;border:1px solid var(--line);border-radius:999px;font-size:.74rem;color:var(--muted);background:var(--surface);white-space:nowrap;margin-top:2px}
.lfq:hover,.lfq[aria-expanded="true"]{border-color:var(--accent-line);color:var(--ink)}
.qdots{display:inline-flex;gap:2px}
.qd{width:7px;height:7px;border-radius:50%;background:var(--line-strong)}
.qd.ok{background:var(--ok)} .qd.mid{background:var(--warn)} .qd.bad{background:var(--bad)} .qd.cur{outline:2px solid var(--accent);outline-offset:1px}
.lfqlist{grid-column:1/-1;border:1px solid var(--line);border-radius:6px;background:var(--surface);overflow:hidden}
.lfqrow{display:grid;grid-template-columns:auto auto 1fr auto;gap:10px;align-items:center;width:100%;text-align:left;padding:8px 10px;font-size:.86rem;border-bottom:1px solid var(--line)}
.lfqrow:last-of-type{border-bottom:0}
button.lfqrow:hover{background:var(--surface-2)}
.lfqrow .t{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lfqrow.me{background:var(--accent-soft)}
.lfqfoot{display:flex;gap:10px;justify-content:flex-end;padding:8px 10px;background:var(--surface-2);border-top:1px solid var(--line)}
.lfsec{display:flex;justify-content:space-between;align-items:baseline;gap:12px;grid-column:1/-1}
.lfsec .lnk{white-space:nowrap}
@media(max-width:560px){.lfb{grid-template-columns:1fr}.lfq{justify-self:end}.lfqrow{grid-template-columns:auto 1fr auto}.lfqrow .badge{display:none}}
/* reader view */
.lfwrap{display:grid;grid-template-columns:230px minmax(0,1fr);gap:32px;align-items:start}
.lftoc{position:sticky;top:12px;max-height:calc(100vh - 24px);overflow-y:auto;display:flex;flex-direction:column;gap:2px;font-size:.86rem;padding-right:4px}
.lftoc .grp{font-size:.7rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600;margin:14px 0 4px}
.lftoc button{text-align:left;padding:5px 8px;border-radius:5px;color:var(--muted);display:flex;justify-content:space-between;gap:8px}
.lftoc button:hover{background:var(--surface-2);color:var(--ink)}
.lftoc button.on{background:var(--surface);color:var(--ink);box-shadow:inset 0 0 0 1px var(--line);font-weight:600}
.lftoc button .n{font-family:var(--mono);font-size:.72rem}
.lfsel{display:none;width:100%;padding:9px 10px;border:1px solid var(--line);border-radius:var(--r);background:var(--surface);font:inherit;margin-bottom:14px}
@media(max-width:860px){.lfwrap{grid-template-columns:1fr}.lftoc{display:none}.lfsel{display:block}}
.lfdoc{max-width:780px;display:flex;flex-direction:column;gap:4px}
.lfhead{display:flex;flex-direction:column;gap:10px;padding-bottom:14px;margin-bottom:8px;border-bottom:1px solid var(--line)}
.lfhead .row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.lfnav{display:flex;justify-content:space-between;gap:10px;margin-top:24px;padding-top:14px;border-top:1px solid var(--line)}
.lflegend{display:flex;gap:12px;flex-wrap:wrap;font-size:.76rem;color:var(--muted)}
.lflegend span{display:inline-flex;align-items:center;gap:5px}
/* drawer */
.lfd{position:fixed;inset:0;z-index:55;display:flex;justify-content:flex-end;background:rgba(10,16,22,.38)}
.lfd[hidden]{display:none}
.lfd-panel{width:min(580px,100%);height:100%;background:var(--bg);box-shadow:-12px 0 40px rgba(0,0,0,.25);display:flex;flex-direction:column}
.lfd-head{padding:12px 16px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:flex-start;gap:12px;background:var(--surface)}
.lfd-head .x{padding:6px;color:var(--muted)}
.lfd-head .x svg{width:20px;height:20px}
.lfd-body{overflow-y:auto;padding:14px 20px 60px;flex:1}
.lfd-foot{display:flex;justify-content:space-between;gap:8px;padding:10px 16px;border-top:1px solid var(--line);background:var(--surface)}
.qtools{display:flex;justify-content:flex-end;margin:-6px 0 6px}
.bookbtn{display:inline-flex;align-items:center;gap:6px;font-size:.84rem;font-weight:600;color:var(--accent);padding:5px 10px;border:1px solid var(--accent-line);border-radius:999px;background:var(--surface)}
.bookbtn svg{width:15px;height:15px}
.lflink{margin-top:12px;font-size:.88rem}
/* lesson picker */
.lgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px;margin-bottom:24px}
.lcard{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:14px 16px;display:flex;flex-direction:column;gap:10px}
.lcard h3{display:flex;gap:8px;align-items:baseline}
.lcard h3 .k{font-family:var(--mono);font-size:.8rem;color:var(--muted);font-weight:500}
.lcard .meta{display:flex;gap:12px;font-size:.8rem;color:var(--muted);flex-wrap:wrap}
.lcard .bar{height:6px;background:var(--line);border-radius:3px;overflow:hidden}
.lcard .bar i{display:block;height:100%;background:var(--accent)}
.lcard .acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:auto}
.lcard .acts .btn{padding:8px 12px;font-size:.88rem}
.ledger .lt .lacts{display:flex;gap:10px;margin-top:2px}
.ledger .lt .lacts button{font-size:.75rem;color:var(--accent);font-weight:600}
"""
rep("@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}",
    css+"@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}")

rep('<div class="film" id="film" hidden role="dialog" aria-modal="true" aria-label="Erklärvideo"></div>',
    '<div class="film" id="film" hidden role="dialog" aria-modal="true" aria-label="Erklärvideo"></div>\n<div class="lfd" id="lfd" hidden role="dialog" aria-modal="true" aria-label="Lernfassung"></div>')

rep("const BANK = ", "const LF = /*__LF__*/{};\nconst BANK = ")

js = r"""
/* ---------- lernfassung ---------- */
const BOOK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/><path d="M8 7h8M8 10.5h6"/></svg>';
const LFBLK={}, LF_Q={};
["BKLR01","BKLR02"].forEach(c=>Object.entries(LF[c]||{}).forEach(([l,L])=>L.blocks.forEach((b,i)=>{ LFBLK[b.id]={c,l,i,b}; })));
function qAnchors(q){
  if(q.anchors&&q.anchors.length) return q.anchors.filter(id=>LFBLK[id]);
  const L=(LF[q.course]||{})[q.lesson]; if(!L) return [];
  const num=(String(q.topic).match(/^(\d+\.\d+)/)||[])[1]; const b=L.blocks.find(b=>b.sec===num&&b.kind!=="h3"&&!b.tp)||L.blocks.find(b=>b.kind!=="h3");
  return b?[b.id]:[];
}
BANK.forEach(q=>{ q._anch=qAnchors(q); q._anch.forEach(id=>(LF_Q[id]=LF_Q[id]||[]).push(q.id)); });
function qStatus(id){ const p=P.prog[id]; if(!p||!p.seen) return "n"; if(p.box>=4) return "ok"; if(p.box===0) return "bad"; return "mid"; }
function qDots(ids,cur){ return `<span class="qdots">${ids.slice(0,10).map(id=>`<i class="qd ${qStatus(id)==="n"?"":qStatus(id)} ${id===cur?"cur":""}"></i>`).join("")}</span>`; }
function qOrderKey(q){ const a=q._anch[0]; const i=a&&LFBLK[a]?LFBLK[a].i:999; return i*10+({mc:0,assign:1,calc:2,open:3}[q.type]||0); }
function lessonQs(c,l){ return BANK.filter(q=>q.course===c&&String(q.lesson)===String(l)).sort((a,b)=>qOrderKey(a)-qOrderKey(b)||a.id.localeCompare(b.id)); }
function secQs(c,l,sec){ const L=LF[c][l]; const ids=new Set(L.blocks.filter(b=>b.sec===sec).map(b=>b.id)); return lessonQs(c,l).filter(q=>ids.has(q._anch[0])); }
function blockQs(id){ return (LF_Q[id]||[]).map(x=>BYID[x]).filter(Boolean); }
function lfBlocksHTML(c,l,o){
  const L=LF[c][l]; const pre=o.prefix||"";
  return L.blocks.map(b=>{
    const hl=(o.hl||[]).includes(b.id);
    if(b.kind==="h3"){ const sq=secQs(c,l,b.sec); return `<div class="lfb is-h3" id="${pre}${b.id}"><div class="lfsec lfc">${b.html}${o.reader&&sq.length?`<button class="lnk" data-lfstart="sec:${c}:${l}:${b.sec}">Abschnitt üben (${sq.length})</button>`:""}</div></div>`; }
    const ids=(LF_Q[b.id]||[]);
    const open=(o.open||{})[b.id];
    let list="";
    if(open&&ids.length){
      const rows=ids.map(id=>{ const q=BYID[id]; const me=id===o.cur; const tag=`<span class="badge ${q.source==="exam"?"exam":""}">${q.type==="mc"?"MC":q.type==="calc"?"Rechnen":q.type==="assign"?"Zuordnen":"Offen"} · ${q.points} P</span>`;
        const inner=`<i class="qd ${qStatus(id)==="n"?"":qStatus(id)}"></i>${tag}<span class="t">${esc(q.question.split("\n")[0])}</span><span class="small muted">${me?"diese Frage":esc(id.split("-").slice(1).join("-"))}</span>`;
        return o.reader&&!me ? `<button class="lfqrow" data-lfone="${id}">${inner}</button>` : `<div class="lfqrow ${me?"me":""}">${inner}</div>`; }).join("");
      list=`<div class="lfqlist">${rows}${o.reader?`<div class="lfqfoot"><button class="btn p" data-lfstart="blk:${b.id}">Diese ${ids.length===1?"Frage":ids.length+" Fragen"} üben</button></div>`:""}</div>`;
    }
    return `<div class="lfb ${hl?"hl":""} ${b.tp?"is-tp":""}" id="${pre}${b.id}"><div class="lfc">${b.html}</div>${ids.length?`<button class="lfq" data-lfq="${b.id}" aria-expanded="${open?"true":"false"}" title="Fragen zu dieser Stelle">${qDots(ids,o.cur)}<span>${ids.length} ${ids.length===1?"Frage":"Fragen"}</span></button>`:""}${list}</div>`;
  }).join("");
}
function lessonTitle(c,l){ return (LF[c]&&LF[c][l]&&LF[c][l].title)||COURSES[c].lessons[l]; }

/* drawer at a question */
const LFD={open:false,c:null,l:null,q:null,openBlk:{}};
function openLFD(q, c, l){
  const live = S.view==="q" && S.sess && S.sess.qs[S.sess.idx] && S.sess.qs[S.sess.idx].id===(q&&q.id);
  if(live){ const a=S.sess.answers[S.sess.idx]; if(!a.answered) a.lfBefore=true; }
  LFD.open=true; LFD.q=q; LFD.c=c||(q&&q.course); LFD.l=l||(q&&String(q.lesson)); LFD.openBlk={}; LFD.ret=document.activeElement;
  if(q&&q._anch[0]) LFD.openBlk[q._anch[0]]=true;
  const el=document.getElementById("lfd"); el.hidden=false; document.body.style.overflow="hidden"; lfdRender(true);
}
function lfdRender(scroll){
  const el=document.getElementById("lfd"); const q=LFD.q, c=LFD.c, l=LFD.l;
  const ls=Object.keys(LF[c]||{}); const k=ls.indexOf(String(l));
  const hl = q && q.course===c && String(q.lesson)===String(l) ? q._anch : [];
  const live = q && S.view==="q" && S.sess && S.sess.qs[S.sess.idx].id===q.id && !S.sess.answers[S.sess.idx].answered;
  el.innerHTML=`<div class="lfd-panel"><div class="lfd-head"><div><div class="eyebrow">Lernfassung · ${c==="BKLR01"?"KLR I":"KLR II"} · Lektion ${esc(l)}</div><b>${esc(lessonTitle(c,l))}</b>${live?`<p class="helpnote">Vor dem Antworten nachgeschlagen: zählt als Hilfe.</p>`:""}</div><button class="x" data-lfd="close" aria-label="Lernfassung schließen">${ICON.x}</button></div>
  <div class="lfd-body" id="lfdBody">${hl.length?`<p class="helpnote" style="margin:0 0 10px">Gelb markiert: die Stelle zu dieser Frage.</p>`:""}${lfBlocksHTML(c,l,{prefix:"d-",hl,cur:q&&q.id,open:LFD.openBlk})}</div>
  <div class="lfd-foot"><button class="btn" data-lfd="go:${k>0?ls[k-1]:""}" ${k>0?"":"disabled"}>‹ Lektion ${k>0?ls[k-1]:""}</button>${hl.length?`<button class="btn q" data-lfd="jump">Zur markierten Stelle</button>`:""}<button class="btn" data-lfd="go:${k<ls.length-1?ls[k+1]:""}" ${k<ls.length-1?"":"disabled"}>Lektion ${k<ls.length-1?ls[k+1]:""} ›</button></div></div>`;
  if(scroll) lfdJump();
}
function lfdJump(){ const q=LFD.q; if(!q||!q._anch[0]) return; const t=document.getElementById("d-"+q._anch[0]); if(t){ t.scrollIntoView({block:"center"}); t.classList.add("flash"); } }
function closeLFD(){ LFD.open=false; const el=document.getElementById("lfd"); el.hidden=true; el.innerHTML=""; document.body.style.overflow=""; if(S.view==="q") render(); }
(function(){
  const el=document.getElementById("lfd");
  el.addEventListener("click",e=>{
    if(e.target===el) return closeLFD();
    const t=e.target.closest("[data-lfd],[data-lfq]"); if(!t) return;
    if(t.dataset.lfq){ LFD.openBlk[t.dataset.lfq]=!LFD.openBlk[t.dataset.lfq]; const y=document.getElementById("lfdBody").scrollTop; lfdRender(false); document.getElementById("lfdBody").scrollTop=y; return; }
    const a=t.dataset.lfd;
    if(a==="close") return closeLFD();
    if(a==="jump"){ if(LFD.q){ LFD.c=LFD.q.course; LFD.l=String(LFD.q.lesson); lfdRender(true); } return; }
    if(a.startsWith("go:")){ const l=a.slice(3); if(l){ LFD.l=l; lfdRender(false); document.getElementById("lfdBody").scrollTop=0; } }
  });
  document.addEventListener("keydown",e=>{ if(LFD.open&&e.key==="Escape"){ e.preventDefault(); e.stopPropagation(); closeLFD(); } },true);
})();

/* lesson sessions */
function lessonKey(c,l){ return c+"-"+l; }
function startLesson(c,l,resume){
  const key=lessonKey(c,l); P.lessonRun=P.lessonRun||{};
  let qs=lessonQs(c,l), offset=0;
  const run=P.lessonRun[key];
  if(resume&&run&&run.idx>0&&run.idx<run.ids.length){ qs=run.ids.map(id=>BYID[id]).filter(Boolean); offset=run.idx; qs=qs.slice(offset); }
  else { P.lessonRun[key]={ids:qs.map(q=>q.id),idx:0,t:Date.now()}; save(); }
  start("lesson",qs); S.sess.lessonKey=key; S.sess.offset=offset; S.sess.total=offset+qs.length; S.sess.lessonLabel=(c==="BKLR01"?"KLR I":"KLR II")+" · Lektion "+l; render();
}
function lessonProgress(c,l){ const qs=lessonQs(c,l); const seen=qs.filter(q=>(P.prog[q.id]||{}).seen).length; const safe=qs.filter(q=>(P.prog[q.id]||{}).box>=4).length; return {n:qs.length,seen,safe}; }
function renderLessons(){
  P.lessonRun=P.lessonRun||{};
  const card=(c,l)=>{ const pr=lessonProgress(c,l); const run=P.lessonRun[lessonKey(c,l)]; const resumable=run&&run.idx>0&&run.idx<run.ids.length;
    return `<div class="lcard"><h3><span class="k">L${l}</span>${esc(lessonTitle(c,l))}</h3><div class="meta"><span>${pr.n} Fragen</span><span>${pr.seen} bearbeitet</span><span>${pr.safe} sicher</span></div><div class="bar"><i style="width:${pr.n?Math.round(pr.safe/pr.n*100):0}%"></i></div>
      <div class="acts"><button class="btn" data-lfgo="${c}:${l}">${BOOK} Lernfassung lesen</button>${resumable?`<button class="btn p" data-lesson="${c}:${l}:resume">Weiter ab Frage ${run.idx+1}</button><button class="btn q" data-lesson="${c}:${l}:new">Neu starten</button>`:`<button class="btn p" data-lesson="${c}:${l}:new">Lektion üben</button>`}</div></div>`; };
  return `<div class="intro"><h1>Lektion für Lektion</h1><p>Erst die Lernfassung der Lektion lesen, dann alle Fragen der Lektion in der Reihenfolge des Stoffs durcharbeiten. Bei jeder Frage kannst du die passende Stelle der Lernfassung aufklappen. Wenn du abbrichst, machst du später an derselben Stelle weiter.</p></div>
    ${Object.entries(COURSES).map(([c,co])=>`<h2 style="margin:18px 0 10px">${c} · ${esc(co.name)}</h2><div class="lgrid">${Object.keys(co.lessons).map(l=>card(c,l)).join("")}</div>`).join("")}`;
}

/* reader view */
function renderReader(){
  const R=S.lf||(S.lf={c:"BKLR01",l:"1",open:{}});
  const toc=`<div class="grp">Allgemein</div><button class="${R.c==="G"&&R.l==="ueberblick"?"on":""}" data-lfgo="G:ueberblick">Überblick und Formeln</button><button class="${R.c==="G"&&R.l==="klausur"?"on":""}" data-lfgo="G:klausur">Klausurformat und Lernstrategie</button>`+
    Object.entries(COURSES).map(([c,co])=>`<div class="grp">${c==="BKLR01"?"KLR I":"KLR II"} · ${c}</div>`+Object.keys(LF[c]||{}).map(l=>{ const pr=lessonProgress(c,l); return `<button class="${R.c===c&&R.l===l?"on":""}" data-lfgo="${c}:${l}"><span>L${l} ${esc(lessonTitle(c,l))}</span><span class="n">${pr.safe}/${pr.n}</span></button>`; }).join("")).join("");
  const opts=[["G:ueberblick","Überblick und Formeln"],["G:klausur","Klausurformat"]].concat(...Object.keys(COURSES).map(c=>Object.keys(LF[c]||{}).map(l=>[c+":"+l,(c==="BKLR01"?"KLR I":"KLR II")+" · L"+l+" "+lessonTitle(c,l)])));
  const sel=`<select class="lfsel" data-lfsel aria-label="Lektion wählen">${opts.map(([v,t])=>`<option value="${v}" ${v===R.c+":"+R.l?"selected":""}>${esc(t)}</option>`).join("")}</select>`;
  let body="";
  if(R.c==="G"){ const G=LF.general[R.l]; body=`<div class="lfhead"><h1>${esc(G.title)}</h1></div>`+G.blocks.map(b=>`<div class="lfb"><div class="lfc">${b.html}</div></div>`).join(""); }
  else {
    const qs=lessonQs(R.c,R.l), pr=lessonProgress(R.c,R.l); const keys=Object.keys(LF[R.c]); const k=keys.indexOf(R.l); const run=(P.lessonRun||{})[lessonKey(R.c,R.l)]; const resumable=run&&run.idx>0&&run.idx<run.ids.length;
    body=`<div class="lfhead"><div class="eyebrow">${R.c} · Lektion ${esc(R.l)}</div><h1>${esc(lessonTitle(R.c,R.l))}</h1>
      <div class="row">${resumable?`<button class="btn p" data-lesson="${R.c}:${R.l}:resume">Lektion weiter üben ab Frage ${run.idx+1}</button>`:`<button class="btn p" data-lesson="${R.c}:${R.l}:new">Lektion üben (${qs.length} Fragen)</button>`}<span class="small muted">${pr.seen} bearbeitet · ${pr.safe} sicher</span></div>
      <div class="lflegend"><span>Fragen zu einer Stelle stehen rechts daneben:</span><span><i class="qd"></i>neu</span><span><i class="qd bad"></i>falsch</span><span><i class="qd mid"></i>unsicher</span><span><i class="qd ok"></i>sicher</span></div></div>
      ${lfBlocksHTML(R.c,R.l,{reader:true,open:R.open})}
      <div class="lfnav"><button class="btn" data-lfgo="${R.c}:${k>0?keys[k-1]:""}" ${k>0?"":"disabled"}>‹ Lektion ${k>0?keys[k-1]:""}</button><button class="btn" data-lfgo="${R.c}:${k<keys.length-1?keys[k+1]:""}" ${k<keys.length-1?"":"disabled"}>Lektion ${k<keys.length-1?keys[k+1]:""} ›</button></div>`;
  }
  return `<div class="lfwrap"><nav class="lftoc" aria-label="Inhalt der Lernfassung">${toc}</nav><div>${sel}<article class="lfdoc">${body}</article></div></div>`;
}
function lfGo(c,l,block){
  S.lf=S.lf||{open:{}}; if(!l) return; S.lf.c=c; S.lf.l=l; S.view="lf"; render();
  requestAnimationFrame(()=>{ if(block){ const t=document.getElementById(block); if(t){ t.scrollIntoView({block:"center"}); t.classList.add("flash"); return; } } window.scrollTo(0,0); });
}
"""
rep("/* ---------- state ---------- */", js+"\n/* ---------- state ---------- */")

# help includes lernfassung lookup
rep("function usedHelp(a){ return !!(a && (a.dummyBefore || (a.guide && a.guide.usedSolution))); }",
    "function usedHelp(a){ return !!(a && (a.dummyBefore || a.lfBefore || (a.guide && a.guide.usedSolution))); }")

# modes: lesson card first after sprint
rep("""  {id:"calc",name:"Rechentraining",""",
    """  {id:"lesson",name:"Lektion für Lektion",desc:"Eine Lektion komplett durcharbeiten, in der Reihenfolge der Lernfassung. Die passende Stelle der Lernfassung ist bei jeder Frage aufklappbar.",meta:"alle Fragen\\neiner Lektion"},
  {id:"calc",name:"Rechentraining",""")

# render root: new views
rep("""  app.innerHTML = header() + ({home:renderHome,q:renderQ,grade:renderGrade,result:renderResult,cards:renderCards,catalog:renderCatalog}[S.view])();""",
    """  app.innerHTML = header() + ({home:renderHome,q:renderQ,grade:renderGrade,result:renderResult,cards:renderCards,catalog:renderCatalog,lessons:renderLessons,lf:renderReader}[S.view])();""")
rep("""      <button data-go="catalog" class="${S.view==="catalog"?"on":""}">Katalog</button>""",
    """      <button data-go="lessons" class="${S.view==="lessons"?"on":""}">Lektionen</button>
      <button data-go="lf" class="${S.view==="lf"?"on":""}">Lernfassung</button>
      <button data-go="catalog" class="${S.view==="catalog"?"on":""}">Katalog</button>""")

# ledger rows: quick actions
rep("""<span class="lt"><b>Lektion ${l}</b><span>${esc(name)}</span></span></label></td>""",
    """<span class="lt"><b>Lektion ${l}</b><span>${esc(name)}</span><span class="lacts"><button type="button" data-lfgo="${c}:${l}">Lesen</button><button type="button" data-lesson="${c}:${l}:resume">Üben</button></span></span></label></td>""")

# question header: offset-aware numbering + lernfassung button
rep("""function qHead(q,i,n){
  return `<div class="eyebrow"><span>Frage ${i+1} von ${n}</span>""",
    """function qHead(q,i,n){
  const s=S.sess; if(s&&s.offset&&s.qs[i]===q){ i+=s.offset; n=s.total; }
  return `<div class="eyebrow"><span>Frage ${i+1} von ${n}</span>""")
rep("""  return rail()+sbar(m.name)+`<div class="card">${qHead(q,s.idx,s.qs.length)}""",
    """  const book = helpOK && q._anch.length ? `<div class="qtools"><button class="bookbtn" data-lfopen="${q.id}">${BOOK} Lernfassung ${esc(String(q.topic).split(" ")[0])}</button></div>` : "";
  return rail()+sbar(s.lessonLabel?s.lessonLabel:m.name)+`<div class="card">${book}${qHead(q,s.idx,s.qs.length)}""")

# feedback: link to lernfassung (no penalty after answering)
rep("""  if(q.guide) inner+=guideRead(q, r!=null && r<0.99);
  return inner;""",
    """  if(q.guide) inner+=guideRead(q, r!=null && r<0.99);
  if(q._anch.length) inner+=`<p class="lflink"><button class="fbtn" data-lfopen="${q.id}">${BOOK} In der Lernfassung nachlesen: ${esc(q.topic)}</button></p>`;
  return inner;""")
# review + grade + cards: link
rep("""${body}${fb}${model}${guideRead(q,a.pts<a.max)}</div>`;""",
    """${body}${fb}${model}${guideRead(q,a.pts<a.max)}${q._anch.length?`<p class="lflink"><button class="fbtn" data-lfopen="${q.id}">${BOOK} In der Lernfassung nachlesen</button></p>`:""}</div>`;""")
rep("""  ${c.flip?`<div class="below">${dummyBlock(q,null,"ro")}${guideRead(q,false)}</div>`:""}""",
    """  ${c.flip?`<div class="below">${dummyBlock(q,null,"ro")}${guideRead(q,false)}${q._anch.length?`<p class="lflink"><button class="fbtn" data-lfopen="${q.id}">${BOOK} In der Lernfassung nachlesen</button></p>`:""}</div>`:""}""")

# persist lesson progress in next() and clear on finish
rep("""function next(){
  const s=S.sess; if(s.immediate) confirmKp();""",
    """function next(){
  const s=S.sess; if(s.immediate) confirmKp();
  if(s.lessonKey&&P.lessonRun&&P.lessonRun[s.lessonKey]){ P.lessonRun[s.lessonKey].idx=(s.offset||0)+s.idx+1; P.lessonRun[s.lessonKey].t=Date.now(); save(); }""")
rep("""  P.hist.push({t:Date.now(),mode:s.mode,pts,max,pct,n:s.qs.length,secs:Math.round((Date.now()-s.t0)/1000)});""",
    """  P.hist.push({t:Date.now(),mode:s.mode,pts,max,pct,n:s.qs.length,secs:Math.round((Date.now()-s.t0)/1000)});
  if(s.lessonKey&&P.lessonRun) delete P.lessonRun[s.lessonKey];""")

# result: lesson-aware buttons
rep("""<button class="btn" data-act="again">Nochmal ${MODES.find(m=>m.id===s.mode).name}</button><button class="btn q" data-go="home">Zur Übersicht</button>""",
    """${s.lessonKey?`<button class="btn" data-lfgo="${s.lessonKey.split("-")[0]}:${s.lessonKey.split("-")[1]}">${BOOK} Lernfassung der Lektion</button><button class="btn q" data-go="lessons">Zu den Lektionen</button>`:`<button class="btn" data-act="again">Nochmal ${MODES.find(m=>m.id===s.mode).name}</button>${S.returnLF?`<button class="btn q" data-act="backlf">Zurück zur Lernfassung</button>`:`<button class="btn q" data-go="home">Zur Übersicht</button>`}`}""")

# click routing
rep("""  const fb=e.target.closest("[data-film]");""",
    """  const lb=e.target.closest("[data-lfopen],[data-lfgo],[data-lesson],[data-lfq],[data-lfstart],[data-lfone]");
  if(lb && !lb.closest("#lfd")){
    e.preventDefault();
    if(lb.dataset.lfopen){ openLFD(BYID[lb.dataset.lfopen]); return; }
    if(lb.dataset.lfgo){ const [c,l]=lb.dataset.lfgo.split(":"); if(l){ if(S.sess&&(S.view==="q"||S.view==="grade")&&!confirm("Runde abbrechen?")) return; stopTimer(); S.sess=S.view==="result"?S.sess:S.sess; lfGo(c,l); } return; }
    if(lb.dataset.lesson){ const [c,l,mode]=lb.dataset.lesson.split(":"); startLesson(c,l,mode==="resume"); return; }
    if(lb.dataset.lfq){ S.lf.open[lb.dataset.lfq]=!S.lf.open[lb.dataset.lfq]; const y=window.scrollY; render(); window.scrollTo(0,y); return; }
    if(lb.dataset.lfstart){ const p=lb.dataset.lfstart.split(":"); let qs=[]; let anchor=null;
      if(p[0]==="blk"){ qs=blockQs(p[1]); anchor=p[1]; } else if(p[0]==="sec"){ qs=secQs(p[1],p[2],p[3]); }
      if(qs.length){ S.returnLF={c:S.lf.c,l:S.lf.l,block:anchor}; start("lesson",qs); S.sess.lessonLabel=(S.lf.c==="BKLR01"?"KLR I":"KLR II")+" · Lektion "+S.lf.l; render(); } return; }
    if(lb.dataset.lfone){ S.returnLF={c:S.lf.c,l:S.lf.l,block:BYID[lb.dataset.lfone]._anch[0]}; start("lesson",[BYID[lb.dataset.lfone]]); S.sess.lessonLabel="Einzelfrage aus der Lernfassung"; render(); return; }
  }
  const fb=e.target.closest("[data-film]");""")
rep("""  if(t.dataset.mode){ if(t.dataset.mode==="cards"){""",
    """  if(t.dataset.mode==="lesson"){ S.view="lessons"; render(); window.scrollTo(0,0); return; }
  if(t.dataset.mode){ if(t.dataset.mode==="cards"){""")
rep("""  else if(act==="again") start(S.sess.mode);""",
    """  else if(act==="again") start(S.sess.mode);
  else if(act==="backlf"){ const r=S.returnLF; S.returnLF=null; lfGo(r.c,r.l,r.block); }""")
rep("""  if(t.dataset.go){ if(S.sess&&(S.view==="q"||S.view==="grade")&&!confirm("Runde abbrechen? Der Fortschritt dieser Runde geht verloren.")) return; S.view=t.dataset.go; S.cards=null; stopTimer(); render(); return; }""",
    """  if(t.dataset.go){ if(S.sess&&(S.view==="q"||S.view==="grade")&&!confirm(S.sess.lessonKey?"Lektion unterbrechen? Du machst später an dieser Frage weiter.":"Runde abbrechen? Der Fortschritt dieser Runde geht verloren.")) return; S.view=t.dataset.go; S.cards=null; S.returnLF=null; stopTimer(); render(); window.scrollTo(0,0); return; }""")
rep("""  else if(act==="abort"){ if(confirm("Runde abbrechen?")){""",
    """  else if(act==="abort"){ if(confirm(S.sess.lessonKey?"Lektion unterbrechen? Du machst später an dieser Frage weiter.":"Runde abbrechen?")){""")
# select change in reader
rep("""  if(t.dataset.sel){ P.sel[t.dataset.sel]=t.checked; save(); render(); return; }""",
    """  if(t.dataset.sel){ P.sel[t.dataset.sel]=t.checked; save(); render(); return; }
  if(t.dataset.lfsel!=null){ const [c,l]=t.value.split(":"); lfGo(c,l); return; }""")
open(p,"w").write(s); print("ok",len(s))
