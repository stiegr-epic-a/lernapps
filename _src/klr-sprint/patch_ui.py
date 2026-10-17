import re
p="app.html"; s=open(p).read()
def rep(old,new,count=1):
    global s
    assert s.count(old)>=1, "NOT FOUND: "+old[:80]
    s=s.replace(old,new,count)

# ---------- tokens ----------
rep("--ok:#2A7A4B; --ok-soft:#DFF1E5; --bad:#B8312F; --bad-soft:#F8E1E0; --warn:#A9701A; --warn-soft:#FBEFD9;",
    "--ok:#2A7A4B; --ok-soft:#DFF1E5; --bad:#B8312F; --bad-soft:#F8E1E0; --warn:#A9701A; --warn-soft:#FBEFD9;\n  --dm-bg:#FBF4E2; --dm-line:#E8D4A2; --dm-ink:#8A5A0B;")
s=s.replace("--ok:#5FC98A; --ok-soft:#1B3427; --bad:#F07A76; --bad-soft:#3A1F1F; --warn:#E2A94A; --warn-soft:#3A2E17;",
    "--ok:#5FC98A; --ok-soft:#1B3427; --bad:#F07A76; --bad-soft:#3A1F1F; --warn:#E2A94A; --warn-soft:#3A2E17;\n  --dm-bg:#2A2416; --dm-line:#4A3D22; --dm-ink:#E2B65A;")
assert s.count("--dm-bg:#2A2416")==2

# ---------- css ----------
css = r"""
/* help: dummies */
.dummy{margin-top:16px;border:1px solid var(--dm-line);background:var(--dm-bg);border-radius:var(--r);max-width:76ch}
.dummy summary{display:flex;align-items:center;gap:10px;padding:10px 14px;cursor:pointer;font-weight:600;font-size:.92rem;list-style:none}
.dummy summary::-webkit-details-marker{display:none}
.dummy summary::after{content:"";width:7px;height:7px;border-right:2px solid var(--dm-ink);border-bottom:2px solid var(--dm-ink);transform:rotate(45deg);transition:transform .15s;margin:0 4px 3px 6px}
.dummy[open] summary::after{transform:rotate(-135deg);margin-bottom:-3px}
.dm-ic{flex:none;width:22px;height:22px;border-radius:50%;background:var(--dm-ink);color:var(--dm-bg);display:inline-flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.78rem;font-weight:700}
.dm-note{margin-left:auto;font-weight:400;font-size:.76rem;color:var(--muted);white-space:nowrap}
.dm-body{padding:0 16px 14px 46px;display:flex;flex-direction:column;gap:8px;font-size:.95rem;line-height:1.55}
.dm-merke{padding-top:8px;border-top:1px dashed var(--dm-line)}
@media(max-width:560px){.dm-body{padding-left:16px}.dm-note{display:none}}
/* help: guided calculation */
.g-launch{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:16px;padding:12px 14px;border:1px dashed var(--accent-line);border-radius:var(--r)}
.g-btn{border-color:var(--accent);color:var(--accent);font-weight:600}
.guide{margin-top:18px;border:1px solid var(--accent-line);border-radius:var(--r);background:var(--surface-2);padding:16px 18px}
@media(max-width:560px){.guide{padding:14px 12px}}
.g-top{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}
.g-ziel{margin-top:4px;max-width:68ch}
.g-given{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.g-given span{display:inline-flex;gap:8px;align-items:baseline;padding:4px 10px;border:1px solid var(--line);border-radius:4px;background:var(--surface);font-size:.84rem}
.g-given i{font-style:normal;color:var(--muted)}
.gsteps{list-style:none;margin:18px 0 0;padding:0}
.gs{position:relative;padding:0 0 16px 40px}
.gs::before{content:"";position:absolute;left:13px;top:30px;bottom:2px;width:2px;background:var(--line)}
.gs:last-child::before{display:none}
.gs-head{display:flex;align-items:center;gap:10px;min-height:28px;flex-wrap:wrap}
.gs-n{position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;border:2px solid var(--line-strong);background:var(--surface);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.78rem;font-weight:600;color:var(--muted)}
.gs.cur .gs-n{border-color:var(--accent);color:var(--accent)}
.gs.ok .gs-n{background:var(--ok);border-color:var(--ok);color:#fff}
.gs.shown .gs-n{background:var(--warn);border-color:var(--warn);color:#fff}
.gs.ok::before{background:var(--ok)}
.gs.locked{opacity:.45}
.gs-val{margin-left:auto;font-size:.86rem;color:var(--muted)}
.gs-why{margin-top:6px;font-size:.93rem;max-width:68ch}
.gs-formel{margin-top:8px;font-family:var(--mono);font-size:.84rem;padding:8px 12px;background:var(--surface);border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:4px;overflow-x:auto;max-width:68ch}
.gs-rech{margin-top:6px;font-size:.86rem}
.gs-in{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.gs-in .in{display:flex;align-items:center;border:1px solid var(--line-strong);border-radius:var(--r);background:var(--surface);overflow:hidden;flex:1;min-width:170px;max-width:280px}
.gs-in .in.bad{border-color:var(--bad)}
.gs-in input{flex:1;min-width:0;border:0;background:none;padding:9px 12px;font-family:var(--mono);font-size:.95rem}
.gs-in .in span{padding:0 10px;font-family:var(--mono);font-size:.82rem;color:var(--muted);white-space:nowrap}
.gs-tools{display:flex;gap:16px;margin-top:8px;flex-wrap:wrap}
.lnk{color:var(--accent);font-size:.86rem;text-decoration:underline;text-underline-offset:3px}
.gs-tip{margin-top:8px;font-size:.9rem;padding:8px 12px;background:var(--dm-bg);border:1px solid var(--dm-line);border-radius:4px;max-width:68ch}
.gs-msg{margin-top:8px;font-size:.88rem}
.gs-msg.bad{color:var(--bad)}
.g-end{padding-top:14px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:10px;align-items:flex-start}
.g-fallen{font-size:.92rem}
.g-fallen ul{margin:6px 0 0;padding-left:20px}
.g-read{margin-top:16px;border:1px solid var(--line);border-radius:var(--r);background:var(--surface-2)}
.g-read summary{padding:10px 14px;cursor:pointer;font-weight:600;font-size:.92rem}
.g-read-body{padding:2px 16px 14px}
.helpnote{margin-top:8px;font-size:.85rem;color:var(--muted)}
.below{margin-top:12px}
"""
rep("@media(prefers-reduced-motion:reduce)", css+"@media(prefers-reduced-motion:reduce)")

# ---------- record with help ----------
rep("""function record(id, ratio){
  const p=prog(id); p.seen++; p.last=Date.now();
  if(ratio>=0.7){ p.ok++; p.box=Math.min(5,p.box+1); }""",
"""function record(id, ratio, help){
  const p=prog(id); p.seen++; p.last=Date.now();
  if(ratio>=0.7){ p.ok++; if(!help) p.box=Math.min(5,p.box+1); }""")

# ---------- compose: calc mode ----------
rep("""  if(mode==="blitz") return shuffle(pick(mc,12));""",
"""  if(mode==="blitz") return shuffle(pick(mc,12));
  if(mode==="calc") return shuffle(pick(all.filter(q=>q.guide),8));""")

# ---------- modes ----------
rep("""  {id:"blitz",name:"Blitz",""",
"""  {id:"calc",name:"Rechentraining",desc:"Nur Rechenaufgaben. Die App führt dich Schritt für Schritt durch den Rechenweg, jeden Zwischenwert tippst du selbst ein.",meta:"8 Aufgaben\\ngeführt"},
  {id:"blitz",name:"Blitz",""")

# ---------- intro text ----------
rep("Fragen im Stil der IU-Musterklausuren, aus beiden Kursbüchern. Was du falsch beantwortest, kommt früher wieder; was sitzt, seltener.",
    "Fragen im Stil der IU-Musterklausuren, aus beiden Kursbüchern. Jede Frage hat eine Erklärung für Dummies, jede Rechenaufgabe einen geführten Rechenweg. Was du falsch beantwortest, kommt früher wieder; was sitzt, seltener.")

# ---------- render focus ----------
rep("""  const ta=app.querySelector("textarea.ans, .field input"); if(ta && S.view==="q" && !S.sess.answers[S.sess.idx].answered) ta.focus();""",
"""  if(S.focusGin!=null){ const gi=app.querySelector('[data-gin="'+S.focusGin+'"]'); S.focusGin=null; if(gi){ gi.focus(); return; } }
  if(S.view==="q"){ const a=S.sess.answers[S.sess.idx]; if(!a.answered && !(a.guide&&a.guide.open)){ const ta=app.querySelector("textarea.ans, .field input"); if(ta) ta.focus(); } }""")

# ---------- start: init guide state ----------
rep("""    answers: questions.map(q=>({qid:q.id, given:null, pts:null, max:q.points, answered:false, graded:false, kp:null}))};""",
"""    answers: questions.map(q=>({qid:q.id, given:null, pts:null, max:q.points, answered:false, graded:false, kp:null,
      guide: (mode==="calc"&&q.guide)?{open:true,cur:0,inputs:{},st:{},tip:{},usedSolution:false}:null}))};""")

# ---------- renderQ: insert help blocks ----------
rep("""  let fb="";
  if(a.answered && s.immediate) fb=feedbackBlock(q,a);""",
"""  const helpOK = s.mode!=="exam";
  const dummy = helpOK ? dummyBlock(q,a,"live") : "";
  const guide = (helpOK && q.guide && !a.answered) ? guideLive(q,a) : "";
  let fb="";
  if(a.answered && s.immediate) fb=feedbackBlock(q,a);""")
rep("""  return rail()+sbar(m.name)+`<div class="card">${qHead(q,s.idx,s.qs.length)}<div class="qtext">${esc(q.question)}</div>${body}${fb}${actions}</div>`;""",
"""  return rail()+sbar(m.name)+`<div class="card">${qHead(q,s.idx,s.qs.length)}<div class="qtext">${esc(q.question)}</div>${dummy}${body}${guide}${fb}${actions}</div>`;""")

# ---------- feedback: help note + guide read ----------
rep("""  let inner=`<div class="fb ${cls}"><h3>${title}${a.graded?`<span class="num">${fmt(a.pts,a.pts%1?1:0)} / ${a.max} P</span>`:""}</h3><div class="exp">${esc(q.explanation||"")}</div></div>`;
  if(q.type==="open"||q.type==="calc") inner+=modelBlock(q,a);
  return inner;""",
"""  const helped = usedHelp(a);
  let inner=`<div class="fb ${cls}"><h3>${title}${a.graded?`<span class="num">${fmt(a.pts,a.pts%1?1:0)} / ${a.max} P</span>`:""}</h3><div class="exp">${esc(q.explanation||"")}</div>${helped&&r!=null&&r>=0.7?`<p class="helpnote">Mit Hilfe gelöst: Die Frage bleibt in ihrem Fach und kommt bald wieder, bis du sie ohne Hilfe kannst.</p>`:""}</div>`;
  if(q.type==="open"||q.type==="calc") inner+=modelBlock(q,a);
  if(q.guide) inner+=guideRead(q, r!=null && r<0.99);
  return inner;""")

# ---------- answering: pass help ----------
rep("""  if(s.immediate){ record(q.id,a.pts/a.max); save(); render(); } else next();
}
function submit(){""","""  if(s.immediate){ record(q.id,a.pts/a.max,usedHelp(a)); save(); render(); } else next();
}
function submit(){""")
rep("""  if(s.immediate){ if(a.graded) record(q.id,a.pts/a.max); save(); render(); } else next();""",
    """  if(s.immediate){ if(a.graded) record(q.id,a.pts/a.max,usedHelp(a)); save(); render(); } else next();""")
rep("""  if(needsSelfGrade(q)&&!a.graded){ a.pts=kpSum(q,a.kp||[]); a.graded=true; record(q.id,a.pts/a.max); save(); }""",
    """  if(needsSelfGrade(q)&&!a.graded){ a.pts=kpSum(q,a.kp||[]); a.graded=true; record(q.id,a.pts/a.max,usedHelp(a)); save(); }""")

# ---------- grade view (exam deferred) ----------
rep("""<div class="qtext">${esc(q.question)}</div>${q.given?`<div class="given">${esc(q.given)}</div>`:""}${modelBlock(q,a)}<div class="actions"><button class="btn p" data-act="gradenext">""",
    """<div class="qtext">${esc(q.question)}</div>${q.given?`<div class="given">${esc(q.given)}</div>`:""}${modelBlock(q,a)}${guideRead(q,false)}${dummyBlock(q,null,"ro")}<div class="actions"><button class="btn p" data-act="gradenext">""")

# ---------- review ----------
rep("""  document.getElementById("review").innerHTML=`<div class="card" style="margin-top:16px">${qHead(q,i,s.qs.length)}<div class="qtext">${esc(q.question)}</div>${q.given?`<div class="given">${esc(q.given)}</div>`:""}${body}${fb}${model}</div>`;""",
    """  document.getElementById("review").innerHTML=`<div class="card" style="margin-top:16px">${qHead(q,i,s.qs.length)}<div class="qtext">${esc(q.question)}</div>${dummyBlock(q,null,"ro")}${q.given?`<div class="given">${esc(q.given)}</div>`:""}${body}${fb}${model}${guideRead(q,a.pts<a.max)}</div>`;""")

# ---------- cards: help below the card on the back side ----------
rep("""  ${c.flip?`<div class="rate"><button class="r0" data-rate="0">""",
    """  ${c.flip?`<div class="below">${dummyBlock(q,null,"ro")}${guideRead(q,false)}</div>`:""}
  ${c.flip?`<div class="rate"><button class="r0" data-rate="0">""")

# ---------- catalog chips ----------
rep("""  let list=BANK.filter(q=>S.catFilter==="all"||q.course===S.catFilter||(S.catFilter==="due"&&isDue(q.id)&&(P.prog[q.id]||{}).seen)||(S.catFilter==="weak"&&P.prog[q.id]&&P.prog[q.id].bad>0));""",
    """  let list=BANK.filter(q=>S.catFilter==="all"||q.course===S.catFilter||(S.catFilter==="exam"&&q.source==="exam")||(S.catFilter==="calc"&&q.guide)||(S.catFilter==="due"&&isDue(q.id)&&(P.prog[q.id]||{}).seen)||(S.catFilter==="weak"&&P.prog[q.id]&&P.prog[q.id].bad>0));""")
rep("""[["all","Alle"],["BKLR01","KLR I"],["BKLR02","KLR II"],["due","Fällig"],["weak","Mit Fehlern"]]""",
    """[["all","Alle"],["BKLR01","KLR I"],["BKLR02","KLR II"],["exam","Musterklausur"],["calc","Rechnen"],["due","Fällig"],["weak","Mit Fehlern"]]""")

# ---------- help functions ----------
helpers = r"""
/* ---------- help: dummies + guided calculation ---------- */
function usedHelp(a){ return !!(a && (a.dummyBefore || (a.guide && a.guide.usedSolution))); }
function fmtVal(v){
  if(v==null||isNaN(v)) return "–";
  if(Number.isInteger(v)) return fmt(v,0);
  for(let d=2; d<=4; d++){ if(Math.abs(Math.round(v*10**d)/10**d - v) < 1e-9) return fmt(v,d); }
  return fmt(v,4);
}
function gClose(x,b){ if(isNaN(x)||b==null) return false; const tol = Math.abs(b)<1 ? Math.max(0.0006, Math.abs(b)*0.01) : Math.max(0.011, Math.abs(b)*0.005); return Math.abs(x-b)<=tol; }
function dummyBlock(q,a,ctx){
  const d=q.dummy; if(!d) return "";
  const open = ctx==="live" && a && a.dummyOpen;
  const note = ctx==="live" && a && !a.answered ? "zählt als Hilfe" : "";
  return `<details class="dummy" data-dummy="${ctx}" ${open?"open":""}><summary><span class="dm-ic" aria-hidden="true">?</span><span>Für Dummies erklärt</span>${note?`<span class="dm-note">${note}</span>`:""}</summary><div class="dm-body">${d.kurz?`<p>${esc(d.kurz)}</p>`:""}${d.bild?`<p><b>Stell dir vor:</b> ${esc(d.bild)}</p>`:""}${d.merke?`<p class="dm-merke"><b>Merke:</b> ${esc(d.merke)}</p>`:""}</div></details>`;
}
function gState(a){ return a.guide || (a.guide={open:false,cur:0,inputs:{},st:{},tip:{},usedSolution:false}); }
function gDone(st){ return st==="ok"||st==="shown"; }
function givenChips(G){ return G.gegeben&&G.gegeben.length ? `<div class="g-given">${G.gegeben.map(x=>`<span><i>${esc(x.label)}</i><b class="num">${esc(x.wert)}</b></span>`).join("")}</div>` : ""; }
function guideLive(q,a){
  const G=q.guide, g=gState(a);
  if(!g.open) return `<div class="g-launch"><button class="btn g-btn" data-act="g-open">Schritt für Schritt rechnen</button><span class="small muted">Die App führt dich durch jeden Zwischenschritt, du tippst die Werte selbst ein.</span></div>`;
  const steps=G.steps.map((st,i)=>{
    const state=g.st[i], done=gDone(state), cur=(i===g.cur && !done), locked=(!done && i>g.cur);
    const cls = done ? (state==="ok"?"ok":"shown") : cur ? "cur" : locked ? "locked" : "";
    let h=`<div class="gs-head"><span class="gs-n">${i+1}</span><b>${esc(st.titel)}</b>${done&&st.wert!=null?`<span class="gs-val num">${fmtVal(st.wert)} ${esc(st.einheit||"")}</span>`:""}</div>`;
    if(cur){
      h+=`<p class="gs-why">${esc(st.warum)}</p>${st.formel?`<div class="gs-formel">${esc(st.formel)}</div>`:""}`;
      if(st.wert!=null){
        h+=`<div class="gs-in"><div class="in ${state==="bad"||state==="sign"?"bad":""}"><input data-gin="${i}" inputmode="decimal" autocomplete="off" placeholder="Zwischenergebnis" value="${esc(g.inputs[i]||"")}" aria-label="${esc(st.titel)}"><span>${esc(st.einheit||"")}</span></div><button class="btn p" data-act="g-check" data-i="${i}">Prüfen</button></div>`;
        if(state==="bad") h+=`<p class="gs-msg bad">Noch nicht richtig. ${g.tip[i]?"Rechne mit dem Tipp nochmal oder lass dir die Rechnung zeigen.":"Hol dir einen Tipp oder prüfe die Formel."}</p>`;
        if(state==="sign") h+=`<p class="gs-msg bad">Der Betrag stimmt, aber das Vorzeichen nicht. Plus oder minus macht hier einen Unterschied.</p>`;
      } else {
        h+=`<div class="gs-rech">${esc(st.rechnung)}</div><div class="gs-in"><button class="btn p" data-act="g-next" data-i="${i}">Verstanden, weiter</button></div>`;
      }
      h+=`<div class="gs-tools">${st.tipp&&!g.tip[i]?`<button class="lnk" data-act="g-tip" data-i="${i}">Tipp anzeigen</button>`:""}${st.wert!=null?`<button class="lnk" data-act="g-show" data-i="${i}">Rechnung dieses Schritts zeigen</button>`:""}</div>${g.tip[i]&&st.tipp?`<p class="gs-tip"><b>Tipp:</b> ${esc(st.tipp)}</p>`:""}`;
    } else if(done){
      h+=`<div class="gs-rech num">${esc(st.rechnung)}</div>`;
    }
    return `<li class="gs ${cls}">${h}</li>`;
  }).join("");
  const finished = G.steps.every((st,i)=>gDone(g.st[i]));
  let end="";
  if(finished){
    end=`<div class="g-end"><p><b>Geschafft.</b> ${q.type==="mc"?"Wähle jetzt oben die passende Antwort.":needsSelfGrade(q)?"Schreib jetzt deine Lösung ins Antwortfeld.":"Trag die Ergebnisse jetzt in die Antwortfelder ein."}</p>${q.type==="calc"&&!needsSelfGrade(q)?`<button class="btn" data-act="g-fill">Werte in die Antwortfelder übernehmen</button>`:""}${G.fallen&&G.fallen.length?`<div class="g-fallen"><b>Typische Fallen</b><ul>${G.fallen.map(f=>`<li>${esc(f)}</li>`).join("")}</ul></div>`:""}${G.probe?`<p class="small"><b>Probe:</b> ${esc(G.probe)}</p>`:""}</div>`;
  }
  return `<div class="guide"><div class="g-top"><div><div class="eyebrow">Schritt für Schritt</div><p class="g-ziel"><b>Gesucht:</b> ${esc(G.ziel)}</p></div><button class="lnk" data-act="g-close">Einklappen</button></div>${givenChips(G)}<ol class="gsteps">${steps}</ol>${end}</div>`;
}
function guideRead(q,open){
  const G=q.guide; if(!G) return "";
  return `<details class="g-read" ${open?"open":""}><summary>Rechenweg Schritt für Schritt erklärt</summary><div class="g-read-body"><p class="g-ziel"><b>Gesucht:</b> ${esc(G.ziel)}</p>${givenChips(G)}<ol class="gsteps">${G.steps.map((st,i)=>`<li class="gs ok"><div class="gs-head"><span class="gs-n">${i+1}</span><b>${esc(st.titel)}</b></div><p class="gs-why">${esc(st.warum)}</p>${st.formel?`<div class="gs-formel">${esc(st.formel)}</div>`:""}<div class="gs-rech num">${esc(st.rechnung)}</div></li>`).join("")}</ol>${G.fallen&&G.fallen.length?`<div class="g-fallen"><b>Typische Fallen</b><ul>${G.fallen.map(f=>`<li>${esc(f)}</li>`).join("")}</ul></div>`:""}${G.probe?`<p class="small" style="margin-top:8px"><b>Probe:</b> ${esc(G.probe)}</p>`:""}</div></details>`;
}
function gAdvance(g,G){ const n=G.steps.findIndex((st,i)=>!gDone(g.st[i])); g.cur = n<0 ? G.steps.length : n; return g.cur; }
function guideAct(act,i){
  const s=S.sess, q=s.qs[s.idx], a=s.answers[s.idx], G=q.guide; if(!G||a.answered) return;
  const g=gState(a);
  if(act==="g-open"){ g.open=true; gAdvance(g,G); S.focusGin=g.cur; }
  else if(act==="g-close"){ g.open=false; }
  else if(act==="g-tip"){ g.tip[i]=true; S.focusGin=i; }
  else if(act==="g-show"){ g.st[i]="shown"; g.usedSolution=true; S.focusGin=gAdvance(g,G); }
  else if(act==="g-next"){ g.st[i]="ok"; S.focusGin=gAdvance(g,G); }
  else if(act==="g-check"){
    const st=G.steps[i]; let v=parseNum(g.inputs[i]);
    if(isNaN(v)){ toast("Bitte eine Zahl eingeben"); S.focusGin=i; render(); return; }
    let ok=gClose(v,st.wert);
    if(!ok && st.einheit==="%" && Math.abs(st.wert)>=1 && gClose(v*100,st.wert)) ok=true;
    if(ok){ g.st[i]="ok"; S.focusGin=gAdvance(g,G); }
    else if(gClose(-v,st.wert) && st.wert!==0){ g.st[i]="sign"; S.focusGin=i; }
    else { g.st[i]="bad"; S.focusGin=i; }
  }
  else if(act==="g-fill"){
    const subs=(q.subResults&&q.subResults.length)?q.subResults:[{value:q.numeric}];
    a.given=a.given||subs.map(()=>"");
    subs.forEach((sr,j)=>{ const k=G.steps.findIndex((st,ii)=>st.wert!=null&&gDone(g.st[ii])&&gClose(st.wert,sr.value)); if(k>=0) a.given[j]=fmtVal(sr.value); });
    toast("Werte übernommen");
  }
  render();
}
"""
rep("/* ---------- state ---------- */", helpers+"\n/* ---------- state ---------- */")

# ---------- events ----------
rep("""  const act=t.dataset.act;
  if(act==="submit") submit();""","""  const act=t.dataset.act;
  if(act&&act.startsWith("g-")){ guideAct(act, t.dataset.i!=null?+t.dataset.i:null); return; }
  if(act==="submit") submit();""")
rep("""document.addEventListener("input",e=>{
  const t=e.target;""","""document.addEventListener("toggle",e=>{
  const d=e.target; if(!d||d.tagName!=="DETAILS"||d.dataset.dummy!=="live"||S.view!=="q"||!S.sess) return;
  const a=S.sess.answers[S.sess.idx]; a.dummyOpen=d.open; if(d.open&&!a.answered) a.dummyBefore=true;
},true);
document.addEventListener("input",e=>{
  const t=e.target;
  if(t.dataset.gin!=null){ const a=S.sess.answers[S.sess.idx]; gState(a).inputs[+t.dataset.gin]=t.value; return; }""")
rep("""  if(S.view==="q"){
    const q=S.sess.qs[S.sess.idx], a=S.sess.answers[S.sess.idx]; const inText=/TEXTAREA|INPUT/.test(e.target.tagName);""",
"""  if(S.view==="q" && e.target.dataset && e.target.dataset.gin!=null && e.key==="Enter"){ e.preventDefault(); guideAct("g-check",+e.target.dataset.gin); return; }
  if(S.view==="q"){
    const q=S.sess.qs[S.sess.idx], a=S.sess.answers[S.sess.idx]; const inText=/TEXTAREA|INPUT|SUMMARY/.test(e.target.tagName);""")

open(p,"w").write(s); print("patched OK", len(s))
