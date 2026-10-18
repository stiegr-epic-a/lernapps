p="app.html"; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1, ("COUNT",s.count(old),old[:90])
    s=s.replace(old,new)

css = r"""
/* calculator */
body{padding-bottom:84px}
.calc-fab{position:fixed;right:18px;bottom:18px;z-index:40;width:54px;height:54px;border-radius:50%;background:var(--accent);color:var(--accent-ink);display:flex;align-items:center;justify-content:center;box-shadow:var(--shadow)}
.calc-fab svg{width:24px;height:24px}
.calc-fab[aria-expanded="true"]{background:var(--ink);color:var(--bg)}
.calc{position:fixed;right:18px;bottom:84px;z-index:41;width:300px;background:var(--surface);border:1px solid var(--line-strong);border-radius:10px;box-shadow:var(--shadow);padding:12px;display:flex;flex-direction:column;gap:8px}
.calc[hidden]{display:none}
.calc-head{display:flex;justify-content:space-between;align-items:center;font-size:.85rem}
.calc-head button{color:var(--muted);padding:4px 6px}
.calc-hist{display:flex;flex-direction:column;gap:2px;max-height:84px;overflow-y:auto;font-family:var(--mono);font-size:.76rem;color:var(--muted)}
.calc-hist button{text-align:right;padding:1px 4px;border-radius:3px}
.calc-hist button:hover{background:var(--surface-2);color:var(--ink)}
.calc-in{width:100%;border:1px solid var(--line);border-radius:6px;background:var(--surface-2);padding:8px 10px;font-family:var(--mono);font-size:1.05rem;text-align:right}
.calc-res{font-family:var(--mono);font-size:1.45rem;font-weight:600;text-align:right;min-height:1.6em;font-variant-numeric:tabular-nums;overflow-x:auto;white-space:nowrap}
.calc-res.err{font-size:.9rem;color:var(--bad);font-weight:500;font-family:var(--body)}
.calc-res.pre{color:var(--muted);font-weight:500}
.calc-keys{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.calc-keys button{height:44px;border-radius:7px;background:var(--surface-2);border:1px solid var(--line);font-family:var(--mono);font-size:1.05rem}
.calc-keys button:hover{border-color:var(--line-strong)}
.calc-keys button:active{transform:translateY(1px)}
.calc-keys .op{color:var(--accent);font-weight:600}
.calc-keys .eq{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.calc-keys .fn{font-family:var(--body);font-size:.85rem;color:var(--muted)}
.calc-keys .take{grid-column:span 2;font-family:var(--body);font-size:.88rem;font-weight:600;color:var(--accent);border-color:var(--accent-line)}
@media(max-width:560px){.calc{left:8px;right:8px;width:auto;bottom:80px}.calc-keys button{height:46px}}
/* film player */
.film{position:fixed;inset:0;z-index:60;background:rgba(10,16,22,.62);display:flex;align-items:center;justify-content:center;padding:16px}
.film[hidden]{display:none}
.film-box{width:100%;max-width:880px;max-height:100%;overflow-y:auto;background:var(--surface);border-radius:12px;box-shadow:0 20px 60px rgba(0,0,0,.35);display:flex;flex-direction:column}
.film-top{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;padding:14px 18px 10px}
.film-top b{font-family:var(--display);font-size:1.1rem}
.film-x{color:var(--muted);padding:6px}
.film-x svg{width:20px;height:20px}
.fstage{position:relative;margin:0 18px;border-radius:10px;background:var(--film-bg);color:var(--film-ink);min-height:330px;padding:18px 20px 20px;display:flex;flex-direction:column;gap:14px;overflow:hidden}
.fstage .fs-label{font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--film-mute);display:flex;justify-content:space-between}
.fs-given{display:flex;flex-wrap:wrap;gap:6px}
.fs-given span{display:inline-flex;gap:6px;align-items:baseline;padding:3px 9px;border-radius:4px;border:1px solid var(--film-line);font-size:.78rem;color:var(--film-mute);transition:all .35s}
.fs-given span b{font-family:var(--mono);color:var(--film-ink);font-weight:500}
.fstage.on-einsetzen .fs-given span.hot{border-color:var(--film-acc);color:var(--film-ink);background:var(--film-acc-soft)}
.fs-title{font-family:var(--display);font-size:1.5rem;font-weight:600;line-height:1.2;text-wrap:balance}
.fs-formel,.fs-rech{font-family:var(--mono);font-size:1.12rem;line-height:1.5;min-height:1.5em;overflow-wrap:anywhere}
.fs-formel{padding:10px 14px;border-left:3px solid var(--film-acc);background:rgba(255,255,255,.04);border-radius:4px}
.fs-rech .hotn{color:var(--film-acc);font-weight:600}
.fs-formel .ch,.fs-rech .ch{display:inline-block;white-space:pre;opacity:0;transform:translateY(8px);transition:opacity .22s ease,transform .22s ease;transition-delay:calc(var(--i) * 16ms)}
.fstage.on-formel .fs-formel .ch,.fstage.on-einsetzen .fs-rech .ch{opacity:1;transform:none}
.fs-formel-wrap,.fs-rech-wrap{display:flex;flex-direction:column;gap:4px}
.fs-mini{font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--film-mute);opacity:0;transition:opacity .3s}
.fstage.on-formel .fs-formel-wrap .fs-mini,.fstage.on-einsetzen .fs-rech-wrap .fs-mini{opacity:1}
.fs-res{align-self:flex-start;display:inline-flex;align-items:baseline;gap:10px;padding:8px 16px;border-radius:999px;background:var(--film-acc);color:var(--film-bg);font-family:var(--mono);font-size:1.25rem;font-weight:700;opacity:0;transform:scale(.6);transition:opacity .3s,transform .45s cubic-bezier(.2,1.6,.4,1)}
.fs-res small{font-family:var(--body);font-size:.75rem;font-weight:600;opacity:.8}
.fstage.on-ergebnis .fs-res{opacity:1;transform:none}
.fs-text{font-size:1.05rem;line-height:1.5;max-width:60ch;opacity:0;transition:opacity .4s}
.fstage.on-ergebnis .fs-text{opacity:1}
/* diagram */
.fd{display:flex;flex-direction:column;gap:8px;opacity:0;transition:opacity .4s .1s}
.fstage.on-ergebnis .fd{opacity:1}
.fd-row{display:grid;grid-template-columns:minmax(90px,170px) 1fr auto;gap:10px;align-items:center;font-size:.8rem}
.fd-row .l{color:var(--film-mute);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.fd-row .v{font-family:var(--mono);color:var(--film-ink);white-space:nowrap}
.fd-bar{position:relative;height:22px;border-radius:4px;background:rgba(255,255,255,.07);overflow:hidden}
.fd-bar i{position:absolute;top:0;bottom:0;left:var(--x,0);width:0;border-radius:3px;transition:width .9s cubic-bezier(.3,.8,.3,1);transition-delay:var(--d,0s)}
.fstage.on-ergebnis .fd-bar i{width:var(--w)}
.fd-bar i.base{background:var(--film-line)}
.fd-bar i.acc{background:var(--film-acc)}
.fd-bar i.t1{background:var(--film-acc)} .fd-bar i.t2{background:var(--film-acc2)} .fd-bar i.t3{background:var(--film-acc3)} .fd-bar i.t4{background:var(--film-acc4)}
.fd-bar i.cut{background:repeating-linear-gradient(135deg,rgba(255,255,255,.28) 0 5px,transparent 5px 10px);outline:1px dashed rgba(255,255,255,.45);outline-offset:-1px}
.fd-bar i.bad{background:var(--film-bad)}
.fd-bar .tick{position:absolute;top:0;bottom:0;width:1px;background:var(--film-bg);opacity:.9}
.fd-legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.78rem;color:var(--film-mute)}
.fd-legend span{display:inline-flex;align-items:center;gap:6px}
.fd-legend i{width:10px;height:10px;border-radius:2px;display:inline-block}
.fd-legend b{font-family:var(--mono);color:var(--film-ink);font-weight:500}
.fd-sum{font-size:.85rem;color:var(--film-ink)} .fd-sum b{font-family:var(--mono);color:var(--film-acc)}
@media(max-width:560px){.fd-row{grid-template-columns:1fr auto}.fd-row .fd-bar{grid-column:1/-1;grid-row:2}.fstage{margin:0 10px;padding:14px;min-height:300px}.fs-title{font-size:1.25rem}.fs-formel,.fs-rech{font-size:.98rem}}
.film-sub{margin:12px 18px 0;min-height:3.2em;font-size:1.02rem;line-height:1.5;padding:10px 14px;border-radius:8px;background:var(--surface-2);border:1px solid var(--line)}
.film-prog{display:flex;gap:4px;margin:10px 18px 0}
.film-prog i{flex:1;height:4px;border-radius:2px;background:var(--line);position:relative;overflow:hidden}
.film-prog i.done{background:var(--accent)}
.film-prog i.now::after{content:"";position:absolute;inset:0;background:var(--accent);transform-origin:left;animation:fp var(--dur,4s) linear forwards}
.film-prog i.now.paused::after{animation-play-state:paused}
@keyframes fp{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.film-ctrl{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding:12px 18px 16px}
.film-ctrl .ic{width:40px;height:40px;border-radius:50%;border:1px solid var(--line);display:inline-flex;align-items:center;justify-content:center;color:var(--ink)}
.film-ctrl .ic svg{width:18px;height:18px}
.film-ctrl .ic.main{width:48px;height:48px;background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.film-ctrl .ic:disabled{opacity:.35}
.film-ctrl .sp{margin-left:auto;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.film-ctrl select{font:inherit;font-size:.85rem;padding:6px 8px;border-radius:6px;border:1px solid var(--line);background:var(--surface);color:var(--ink)}
.film-ctrl label{display:inline-flex;align-items:center;gap:6px;font-size:.85rem;color:var(--muted)}
.film-note{margin:0 18px 12px;font-size:.8rem;color:var(--muted)}
.fbtn{display:inline-flex;align-items:center;gap:6px;color:var(--accent);font-size:.86rem;font-weight:600}
.fbtn svg{width:14px;height:14px}
.fbtn.sm{font-weight:500;font-size:.8rem;margin-left:auto}
.g-read .gs-head .fbtn.sm{margin-left:auto}
.g-filmall{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:10px 0 2px}
@media(prefers-reduced-motion:reduce){.fs-formel .ch,.fs-rech .ch{transition:none}.fd-bar i{transition:none}}
"""
rep("@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}",
    css+"@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}")

# film tokens: deliberately dark "chalkboard" stage in both themes
rep("  --dm-bg:#FBF4E2; --dm-line:#E8D4A2; --dm-ink:#8A5A0B;",
    "  --dm-bg:#FBF4E2; --dm-line:#E8D4A2; --dm-ink:#8A5A0B;\n  --film-bg:#12262A; --film-ink:#EAF4F3; --film-mute:#93B4B2; --film-line:#2E4C50; --film-acc:#F2C14E; --film-acc-soft:rgba(242,193,78,.16); --film-acc2:#5BC0C4; --film-acc3:#E58E73; --film-acc4:#A7C66B; --film-bad:#F07A76;")

# markup: calculator + film containers
rep('<div class="shell" id="app"></div>', '''<div class="shell" id="app"></div>
<button class="calc-fab" id="calcFab" type="button" aria-label="Taschenrechner" aria-expanded="false" title="Taschenrechner (Taste R)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="5" y="2.5" width="14" height="19" rx="2.5"/><rect x="8" y="5.5" width="8" height="4" rx="1"/><path d="M8.5 13h.01M12 13h.01M15.5 13h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01"/></svg></button>
<div class="calc" id="calc" hidden role="dialog" aria-label="Taschenrechner">
  <div class="calc-head"><b>Rechner</b><span class="muted small">Komma wie gewohnt, % = Prozent</span><button type="button" id="calcClose" aria-label="Rechner schließen">✕</button></div>
  <div class="calc-hist" id="calcHist"></div>
  <input class="calc-in" id="calcIn" autocomplete="off" spellcheck="false" aria-label="Rechnung" placeholder="z. B. 780 ÷ (1 − 3 %)">
  <div class="calc-res pre" id="calcRes" aria-live="polite">0</div>
  <div class="calc-keys" id="calcKeys">
    <button type="button" class="fn" data-k="C">C</button><button type="button" data-k="(">(</button><button type="button" data-k=")">)</button><button type="button" class="op" data-k="÷">÷</button>
    <button type="button" data-k="7">7</button><button type="button" data-k="8">8</button><button type="button" data-k="9">9</button><button type="button" class="op" data-k="×">×</button>
    <button type="button" data-k="4">4</button><button type="button" data-k="5">5</button><button type="button" data-k="6">6</button><button type="button" class="op" data-k="−">−</button>
    <button type="button" data-k="1">1</button><button type="button" data-k="2">2</button><button type="button" data-k="3">3</button><button type="button" class="op" data-k="+">+</button>
    <button type="button" data-k="0">0</button><button type="button" data-k=",">,</button><button type="button" class="op" data-k="%">%</button><button type="button" class="eq" data-k="=">=</button>
    <button type="button" class="fn" data-k="BS" aria-label="Löschen">⌫</button><button type="button" class="fn" data-k="ANS">Ans</button><button type="button" class="take" data-k="TAKE">Ins Feld übernehmen</button>
  </div>
</div>
<div class="film" id="film" hidden role="dialog" aria-modal="true" aria-label="Erklärvideo"></div>''')

js = r"""
/* ---------- calculator ---------- */
const Calc={ans:0, hist:[], target:null};
function cTok(src){
  const out=[]; let i=0; src=src.replace(/\s+/g,"");
  while(i<src.length){
    const c=src[i];
    const m=src.slice(i).match(/^(\d[\d.]*(,\d*)?|,\d+)/);
    if(m){ let t=m[0]; let v;
      if(t.includes(",")) v=parseFloat(t.replace(/\./g,"").replace(",","."));
      else if(/^\d{1,3}(\.\d{3})+$/.test(t)) v=parseFloat(t.replace(/\./g,""));
      else v=parseFloat(t);
      if(isNaN(v)) throw new Error("Zahl nicht lesbar");
      out.push({t:"n",v}); i+=t.length; continue; }
    if(/^ans/i.test(src.slice(i))){ out.push({t:"n",v:Calc.ans}); i+=3; continue; }
    const map={"+":"+","-":"-","−":"-","–":"-","*":"*","×":"*","x":"*","X":"*","·":"*","/":"/","÷":"/",":":"/","(":"(",")":")","%":"%"};
    if(map[c]){ out.push({t:map[c]}); i++; continue; }
    throw new Error("Unbekanntes Zeichen „"+c+"“");
  }
  return out;
}
function cEval(src){
  const tk=cTok(src); let p=0;
  const peek=()=>tk[p]&&tk[p].t, eat=t=>{ if(peek()===t){p++;return true;} return false; };
  function expr(){ let v=term(); for(;;){ if(eat("+")) v+=term(); else if(eat("-")) v-=term(); else return v; } }
  function term(){ let v=fac(); for(;;){ if(eat("*")) v*=fac(); else if(eat("/")){ const d=fac(); if(d===0) throw new Error("Division durch null"); v/=d; } else return v; } }
  function fac(){ if(eat("-")) return -fac(); if(eat("+")) return fac(); let v=prim(); while(eat("%")) v/=100; return v; }
  function prim(){ const t=tk[p]; if(!t) throw new Error("Rechnung unvollständig");
    if(t.t==="n"){ p++; return t.v; }
    if(eat("(")){ const v=expr(); if(!eat(")")) throw new Error("Klammer fehlt"); return v; }
    throw new Error("Rechnung unvollständig"); }
  if(!tk.length) return null;
  const v=expr(); if(p<tk.length) throw new Error("Rechnung unvollständig");
  return v;
}
function cShow(v){ if(v==null||!isFinite(v)) return "–"; const r=Math.round(v*1e6)/1e6; return r.toLocaleString("de-DE",{maximumFractionDigits:6}); }
function cPlain(v){ const r=Math.round(v*1e8)/1e8; return String(r).replace(".",","); }
function cTake(v){ if(Number.isInteger(v)) return fmt(v,0); return Math.abs(v)<1 ? fmtVal(Math.round(v*1e4)/1e4) : fmt(Math.round(v*100)/100,2); }
function calcPreview(){
  const inp=document.getElementById("calcIn"), res=document.getElementById("calcRes");
  try{ const v=cEval(inp.value); res.className="calc-res pre"; res.textContent = v==null ? cShow(Calc.ans) : "= "+cShow(v); }
  catch(e){ res.className="calc-res pre"; res.textContent="…"; }
}
function calcEquals(){
  const inp=document.getElementById("calcIn"), res=document.getElementById("calcRes");
  try{ const v=cEval(inp.value); if(v==null) return;
    Calc.ans=v; Calc.hist.unshift({e:inp.value,v}); Calc.hist=Calc.hist.slice(0,6);
    res.className="calc-res"; res.textContent=cShow(v); inp.value=cPlain(v); calcHist(); }
  catch(e){ res.className="calc-res err"; res.textContent=e.message; }
}
function calcHist(){ document.getElementById("calcHist").innerHTML=Calc.hist.map((h,i)=>`<button type="button" data-hist="${i}" title="Ergebnis einsetzen">${esc(h.e)} = ${esc(cShow(h.v))}</button>`).join(""); }
function calcIns(t){
  const inp=document.getElementById("calcIn"); const a=inp.selectionStart??inp.value.length, b=inp.selectionEnd??inp.value.length;
  inp.value=inp.value.slice(0,a)+t+inp.value.slice(b); const c=a+t.length; inp.setSelectionRange(c,c); calcPreview();
}
function calcKey(k){
  const inp=document.getElementById("calcIn");
  if(k==="=") return calcEquals();
  if(k==="C"){ inp.value=""; calcPreview(); return; }
  if(k==="BS"){ const a=inp.selectionStart??inp.value.length, b=inp.selectionEnd??a; if(a!==b){ inp.value=inp.value.slice(0,a)+inp.value.slice(b); inp.setSelectionRange(a,a);} else if(a>0){ inp.value=inp.value.slice(0,a-1)+inp.value.slice(a); inp.setSelectionRange(a-1,a-1);} calcPreview(); return; }
  if(k==="ANS"){ calcIns("Ans"); return; }
  if(k==="TAKE") return calcTakeOut();
  const pad = /[+−×÷]/.test(k) ? " "+k+" " : k==="%" ? " %" : k;
  calcIns(pad);
}
function calcTakeOut(){
  let v=Calc.ans; try{ const cur=cEval(document.getElementById("calcIn").value); if(cur!=null) v=cur; }catch(e){}
  const t=Calc.target && document.body.contains(Calc.target) ? Calc.target : null;
  if(!t||t.disabled){ toast("Tippe zuerst in ein Antwort- oder Schrittfeld"); return; }
  t.value=cTake(v); t.dispatchEvent(new Event("input",{bubbles:true})); t.focus(); toast("Übernommen: "+t.value);
}
function calcToggle(open){
  const c=document.getElementById("calc"), f=document.getElementById("calcFab");
  const o = open==null ? c.hidden : open; c.hidden=!o; f.setAttribute("aria-expanded",String(o));
  if(o){ calcPreview(); if(!matchMedia("(pointer:coarse)").matches) document.getElementById("calcIn").focus(); }
}
(function(){
  const inp=document.getElementById("calcIn");
  if(matchMedia("(pointer:coarse)").matches) inp.setAttribute("inputmode","none");
  document.getElementById("calcFab").addEventListener("click",()=>calcToggle());
  document.getElementById("calcClose").addEventListener("click",()=>calcToggle(false));
  document.getElementById("calcKeys").addEventListener("click",e=>{ const b=e.target.closest("[data-k]"); if(!b) return; e.preventDefault(); calcKey(b.dataset.k); if(!matchMedia("(pointer:coarse)").matches && b.dataset.k!=="TAKE") inp.focus(); });
  document.getElementById("calcKeys").addEventListener("mousedown",e=>{ if(e.target.closest("[data-k]")) e.preventDefault(); });
  document.getElementById("calcHist").addEventListener("click",e=>{ const b=e.target.closest("[data-hist]"); if(!b) return; calcIns(cPlain(Calc.hist[+b.dataset.hist].v)); });
  inp.addEventListener("input",calcPreview);
  inp.addEventListener("keydown",e=>{ e.stopPropagation(); if(e.key==="Enter"){ e.preventDefault(); calcEquals(); } else if(e.key==="Escape"){ calcToggle(false); } });
  document.addEventListener("focusin",e=>{ const t=e.target; if(t.matches && t.matches("[data-gin],[data-calc]")) Calc.target=t; });
})();

/* ---------- film: audiovisual step explanation ---------- */
const Voice={ok:("speechSynthesis" in window), voice:null};
function pickVoice(){
  if(!Voice.ok) return; const vs=speechSynthesis.getVoices().filter(v=>/^de(-|_|$)/i.test(v.lang)); if(!vs.length){ Voice.voice=null; return; }
  const pref=["Anna (Premium)","Anna (Enhanced)","Anna (Erweitert)","Petra (Premium)","Petra","Google Deutsch","Microsoft Katja","Microsoft Conrad","Helena","Anna"];
  Voice.voice = pref.map(n=>vs.find(v=>v.name.indexOf(n)===0)).find(Boolean) || vs.find(v=>/de-DE/i.test(v.lang)) || vs[0];
}
if(Voice.ok){ pickVoice(); try{ speechSynthesis.addEventListener("voiceschanged",pickVoice); }catch(e){ speechSynthesis.onvoiceschanged=pickVoice; } }
const F={open:false,q:null,steps:[],si:0,sc:0,playing:false,auto:false,stop:null,scenes:[],ret:null};
function fSettings(){ P.film=P.film||{rate:1,mute:false}; return P.film; }
function speakify(t){
  return String(t||"").replace(/€\s*\/\s*Stück/g," Euro pro Stück").replace(/€\s*\/\s*h\b/g," Euro pro Stunde").replace(/€/g," Euro")
    .replace(/\s[·×*]\s/g," mal ").replace(/\s[\/÷:]\s/g," geteilt durch ").replace(/\s[−-]\s/g," minus ").replace(/\s\+\s/g," plus ").replace(/\s=\s/g," gleich ")
    .replace(/→/g,", also ").replace(/%/g," Prozent").replace(/[()]/g," ").replace(/\s{2,}/g," ").trim();
}
function fScenes(st){
  const f=st.film||{}; const sc=[];
  sc.push({k:"worum",label:"Worum es geht",text:f.worum||st.warum});
  if(st.formel && (f.formel||st.wert!=null)) sc.push({k:"formel",label:"Die Formel",text:f.formel||("Die Formel lautet: "+speakify(st.formel))});
  if(st.wert!=null) sc.push({k:"einsetzen",label:"Zahlen einsetzen",text:f.einsetzen||("Eingesetzt: "+speakify(st.rechnung))});
  sc.push({k:"ergebnis",label:st.wert!=null?"Ergebnis":"Kernaussage",text:f.ergebnis||(st.wert!=null?("Das Ergebnis ist "+fmtVal(st.wert)+" "+speakify(st.einheit||"")+"."):speakify(st.rechnung))});
  return sc;
}
function numIn(s){ const m=String(s).match(/-?\d[\d.]*(,\d+)?/); return m?parseNum(m[0]):NaN; }
function charSpans(text, hotNums){
  let i=0; const parts=[]; const re=/\d[\d.]*(,\d+)?/g; let last=0, m;
  const push=(str,hot)=>{ for(const ch of str){ parts.push(`<span class="ch${hot?" hotn":""}" style="--i:${i++}">${ch===" "?" ":esc(ch)}</span>`); } };
  while((m=re.exec(text))){ push(text.slice(last,m.index),false); const v=parseNum(m[0]); push(m[0], hotNums.some(h=>Math.abs(h-v)<1e-6)); last=m.index+m[0].length; }
  push(text.slice(last),false); return parts.join("");
}
function fU(v,u){ const val=fmtVal(v); u=u==null?"€":u; return u? (u==="%"? val+" %" : val+" "+u) : val; }
function bildHTML(b){
  if(!b||!b.typ) return "";
  const L=x=>esc(x.label||""), V=x=>esc(fU(x.wert,x.einheit));
  const pct=(a,m)=>Math.max(0,Math.min(100,Math.abs(a)/(Math.abs(m)||1)*100)).toFixed(2)+"%";
  try{
  if(b.typ==="anteil"){ const m=Math.abs(b.basis.wert);
    return `<div class="fd"><div class="fd-row"><span class="l">${L(b.basis)}</span><div class="fd-bar"><i class="base" style="--w:100%"></i><i class="acc" style="--w:${pct(b.teil.wert,m)};--d:.5s"></i></div><span class="v">${V(b.basis)}</span></div><div class="fd-legend"><span><i style="background:var(--film-acc)"></i>${L(b.teil)}: <b>${V(b.teil)}</b></span><span>Anteil: <b>${fmtVal(Math.round(Math.abs(b.teil.wert)/(m||1)*10000)/100)} %</b></span></div></div>`; }
  if(b.typ==="summe"){ const tot=b.teile.reduce((a,x)=>a+Math.abs(x.wert),0)||1; let x=0;
    const segs=b.teile.map((t,i)=>{ const w=Math.abs(t.wert)/tot*100; const h=`<i class="t${i%4+1}" style="--x:${x.toFixed(2)}%;--w:${w.toFixed(2)}%;--d:${(i*0.45).toFixed(2)}s"></i>`; x+=w; return h; }).join("");
    return `<div class="fd"><div class="fd-row"><span class="l">${L(b.ergebnis||{label:"Summe"})}</span><div class="fd-bar">${segs}</div><span class="v">${b.ergebnis?V(b.ergebnis):""}</span></div><div class="fd-legend">${b.teile.map((t,i)=>`<span><i style="background:var(--film-acc${i%4?i%4+1:""})"></i>${L(t)} <b>${V(t)}</b></span>`).join("")}</div></div>`; }
  if(b.typ==="differenz"){ const von=b.von.wert, mi=b.minus.wert, er=b.ergebnis?b.ergebnis.wert:von-mi;
    if(von<0||mi<0||er<0){ return bildHTML({typ:"vergleich",a:b.von,b:b.minus,ergebnis:b.ergebnis}); }
    const m=Math.abs(von)||1;
    return `<div class="fd"><div class="fd-row"><span class="l">${L(b.von)}</span><div class="fd-bar"><i class="acc" style="--w:${pct(er,m)};--d:.2s"></i><i class="cut" style="--x:${pct(er,m)};--w:${pct(mi,m)};--d:.2s"></i></div><span class="v">${V(b.von)}</span></div><div class="fd-legend"><span><i style="background:var(--film-acc)"></i>${L(b.ergebnis||{label:"Rest"})}: <b>${b.ergebnis?V(b.ergebnis):fU(er)}</b></span><span><i style="background:repeating-linear-gradient(135deg,#9bb 0 3px,transparent 3px 6px)"></i>abgezogen: ${L(b.minus)} <b>${V(b.minus)}</b></span></div></div>`; }
  if(b.typ==="teilen"){ const n=Math.abs(b.ergebnis?b.ergebnis.wert:0); const k = (n>=2&&n<=24&&Math.abs(n-Math.round(n))<1e-6)?Math.round(n):12;
    const ticks=Array.from({length:k-1},(_,i)=>`<span class="tick" style="left:${((i+1)/k*100).toFixed(2)}%"></span>`).join("");
    return `<div class="fd"><div class="fd-row"><span class="l">${L(b.gesamt)}</span><div class="fd-bar"><i class="base" style="--w:100%"></i><i class="acc" style="--w:${(100/k).toFixed(2)}%;--d:.6s"></i>${ticks}</div><span class="v">${V(b.gesamt)}</span></div><div class="fd-legend"><span>geteilt durch ${L(b.pro)} <b>${V(b.pro)}</b></span>${b.ergebnis?`<span><i style="background:var(--film-acc)"></i>${L(b.ergebnis)}: <b>${V(b.ergebnis)}</b></span>`:""}</div></div>`; }
  if(b.typ==="vergleich"){ const a=b.a.wert, c=b.b.wert, m=Math.max(Math.abs(a),Math.abs(c))||1;
    return `<div class="fd"><div class="fd-row"><span class="l">${L(b.a)}</span><div class="fd-bar"><i class="t2" style="--w:${pct(a,m)}"></i></div><span class="v">${V(b.a)}</span></div><div class="fd-row"><span class="l">${L(b.b)}</span><div class="fd-bar"><i class="t3" style="--w:${pct(c,m)};--d:.35s"></i></div><span class="v">${V(b.b)}</span></div>${b.ergebnis?`<div class="fd-sum">Unterschied, ${L(b.ergebnis)}: <b>${V(b.ergebnis)}</b></div>`:""}</div>`; }
  }catch(e){ return ""; }
  return "";
}
function fStage(){
  const st=F.steps[F.si], G=F.q.guide;
  const hot = st.wert!=null ? (G.gegeben||[]).map(g=>numIn(g.wert)).filter(v=>!isNaN(v)) : [];
  const used = [];
  (st.rechnung||"").replace(/\d[\d.]*(,\d+)?/g,m=>{ used.push(parseNum(m)); return m; });
  const chips=(G.gegeben||[]).map(g=>{ const v=numIn(g.wert); const isHot=!isNaN(v)&&used.some(u=>Math.abs(u-v)<1e-6); return `<span class="${isHot?"hot":""}">${esc(g.label)} <b>${esc(g.wert)}</b></span>`; }).join("");
  const film=st.film||{};
  const resText = st.wert!=null ? `<div class="fs-res">${esc(fU(st.wert,st.einheit||""))}<small>${esc(st.titel)}</small></div>` : `<div class="fs-text">${esc(st.rechnung)}</div>`;
  return `<div class="fs-label"><span>Schritt ${F.si+1} von ${F.steps.length}</span><span id="fsScene"></span></div>
    ${chips?`<div class="fs-given">${chips}</div>`:""}
    <div class="fs-title">${esc(st.titel)}</div>
    ${st.formel?`<div class="fs-formel-wrap"><span class="fs-mini">Formel</span><div class="fs-formel">${charSpans(st.formel,[])}</div></div>`:""}
    ${st.wert!=null&&st.rechnung?`<div class="fs-rech-wrap"><span class="fs-mini">Eingesetzt</span><div class="fs-rech">${charSpans(st.rechnung,hot)}</div></div>`:""}
    ${resText}
    ${bildHTML(film.bild)}`;
}
const ICON={
  play:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg>',
  pause:'<svg viewBox="0 0 24 24" fill="currentColor"><rect x="6.5" y="5" width="4" height="14" rx="1"/><rect x="13.5" y="5" width="4" height="14" rx="1"/></svg>',
  prev:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 5h2v14H7zM20 5.5v13L10 12z"/></svg>',
  next:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M15 5h2v14h-2zM4 5.5v13L14 12z"/></svg>',
  replay:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4h4"/></svg>',
  x:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  film:'<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="11" opacity=".18"/><path d="M9.5 7.5v9l7-4.5z"/></svg>'
};
function fShell(){
  const S_=fSettings(); const st=F.steps[F.si];
  const novoice = !Voice.ok || (speechSynthesis.getVoices().length && !Voice.voice);
  return `<div class="film-box"><div class="film-top"><div><div class="eyebrow">Erklärvideo · ${esc(F.q.course)} · ${esc(F.q.id)}</div><b>${esc(F.q.guide.ziel||"Rechenweg")}</b></div><button class="film-x" data-fa="close" aria-label="Erklärvideo schließen">${ICON.x}</button></div>
  <div class="fstage" id="fstage">${fStage()}</div>
  <div class="film-prog" id="fprog"></div>
  <div class="film-sub" id="fsub" aria-live="polite"></div>
  <div class="film-ctrl">
    <button class="ic" data-fa="prevstep" aria-label="Vorheriger Schritt" ${F.si===0?"disabled":""}>${ICON.prev}</button>
    <button class="ic main" data-fa="toggle" id="fplay" aria-label="Abspielen oder anhalten">${F.playing?ICON.pause:ICON.play}</button>
    <button class="ic" data-fa="replay" aria-label="Schritt von vorn">${ICON.replay}</button>
    <button class="ic" data-fa="nextstep" aria-label="Nächster Schritt" ${F.si>=F.steps.length-1?"disabled":""}>${ICON.next}</button>
    <div class="sp">
      <label><input type="checkbox" data-fa="auto" ${F.auto?"checked":""}> alle Schritte</label>
      <label><input type="checkbox" data-fa="mute" ${S_.mute?"checked":""}> ohne Ton</label>
      <select data-fa="rate" aria-label="Sprechtempo">${[[0.85,"langsam"],[1,"normal"],[1.2,"schnell"]].map(([v,l])=>`<option value="${v}" ${S_.rate==v?"selected":""}>${l}</option>`).join("")}</select>
    </div>
  </div>
  ${novoice?`<p class="film-note">Auf diesem Gerät ist keine deutsche Stimme verfügbar. Die Untertitel laufen trotzdem mit.</p>`:""}
  </div>`;
}
function fRender(){ document.getElementById("film").innerHTML=fShell(); fProg(); }
function fProg(){
  const el=document.getElementById("fprog"); if(!el) return;
  el.innerHTML=F.scenes.map((s,i)=>`<i class="${i<F.sc?"done":i===F.sc?"now"+(F.playing?"":" paused"):""}" ${i===F.sc?`style="--dur:${F.dur||4000}ms"`:""}></i>`).join("");
}
function fApplyScene(){
  const stage=document.getElementById("fstage"); if(!stage) return;
  const order=F.scenes.map(s=>s.k); const reached=order.slice(0,F.sc+1);
  ["worum","formel","einsetzen","ergebnis"].forEach(k=>stage.classList.toggle("on-"+k, reached.includes(k)));
  const sc=F.scenes[F.sc]; document.getElementById("fsScene").textContent=sc.label;
  document.getElementById("fsub").textContent=sc.text;
}
function fSay(text,done){
  const S_=fSettings(); const words=String(text).split(/\s+/).length; const est=Math.max(1800, words/(2.5*S_.rate)*1000);
  F.dur=est; let fin=false, t=null;
  const end=()=>{ if(fin) return; fin=true; clearTimeout(t); done(); };
  if(Voice.ok && !S_.mute){
    try{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(text); u.lang="de-DE"; if(Voice.voice) u.voice=Voice.voice; u.rate=S_.rate; u.onend=end; u.onerror=end; speechSynthesis.speak(u); t=setTimeout(end, est*2+4000); }
    catch(e){ t=setTimeout(end,est); }
  } else t=setTimeout(end,est);
  return ()=>{ fin=true; clearTimeout(t); if(Voice.ok) try{ speechSynthesis.cancel(); }catch(e){} };
}
function fStop(){ if(F.stop){ F.stop(); F.stop=null; } }
function fPlayScene(){
  fStop(); fApplyScene(); const sc=F.scenes[F.sc];
  if(!F.playing){ fProg(); return; }
  const myStep=F.si, mySc=F.sc;
  F.stop=fSay(sc.text,()=>{
    if(!F.open||!F.playing||F.si!==myStep||F.sc!==mySc) return;
    if(F.sc<F.scenes.length-1){ setTimeout(()=>{ if(F.open&&F.playing&&F.si===myStep&&F.sc===mySc){ F.sc++; fPlayScene(); } }, 350); }
    else if(F.auto && F.si<F.steps.length-1){ setTimeout(()=>{ if(F.open&&F.playing&&F.si===myStep){ fGoStep(F.si+1,true); } }, 900); }
    else { F.playing=false; fSyncPlay(); fProg(); }
  });
  fProg();
}
function fSyncPlay(){ const b=document.getElementById("fplay"); if(b) b.innerHTML=F.playing?ICON.pause:ICON.play; }
function fGoStep(i,play){
  fStop(); F.si=i; F.sc=0; F.scenes=fScenes(F.steps[i]); F.playing=!!play; fRender();
  requestAnimationFrame(()=>requestAnimationFrame(()=>fPlayScene()));
}
function openFilm(qid,i,auto){
  const q=BYID[qid]; if(!q||!q.guide) return;
  if(S.view==="q"&&S.sess){ const cq=S.sess.qs[S.sess.idx], a=S.sess.answers[S.sess.idx];
    if(cq.id===qid && !a.answered){ const g=gState(a); const notDone = auto ? q.guide.steps.some((st,k)=>!gDone(g.st[k])) : !gDone(g.st[i]); if(notDone) g.usedSolution=true; } }
  F.open=true; F.q=q; F.steps=q.guide.steps; F.auto=!!auto; F.ret=document.activeElement;
  const el=document.getElementById("film"); el.hidden=false; document.body.style.overflow="hidden";
  fGoStep(i,true);
  setTimeout(()=>{ const b=document.getElementById("fplay"); if(b) b.focus(); },50);
}
function closeFilm(){
  fStop(); F.open=false; F.playing=false; const el=document.getElementById("film"); el.hidden=true; el.innerHTML=""; document.body.style.overflow="";
  if(S.view==="q") render(); else if(F.ret&&F.ret.focus) try{F.ret.focus();}catch(e){}
}
function filmAct(a,el){
  if(a==="close") return closeFilm();
  if(a==="toggle"){ if(F.playing){ F.playing=false; fStop(); fSyncPlay(); fProg(); } else { F.playing=true; fSyncPlay(); if(F.sc>=F.scenes.length-1 && !F.auto) F.sc=0; fPlayScene(); } return; }
  if(a==="replay") return fGoStep(F.si,true);
  if(a==="prevstep"&&F.si>0) return fGoStep(F.si-1,true);
  if(a==="nextstep"&&F.si<F.steps.length-1) return fGoStep(F.si+1,true);
}
(function(){
  const el=document.getElementById("film");
  el.addEventListener("click",e=>{ if(e.target===el) return closeFilm(); const b=e.target.closest("[data-fa]"); if(!b||b.tagName==="INPUT"||b.tagName==="SELECT") return; filmAct(b.dataset.fa,b); });
  el.addEventListener("change",e=>{ const t=e.target, S_=fSettings();
    if(t.dataset.fa==="auto") F.auto=t.checked;
    if(t.dataset.fa==="mute"){ S_.mute=t.checked; save(); if(F.playing) fPlayScene(); }
    if(t.dataset.fa==="rate"){ S_.rate=+t.value; save(); if(F.playing) fPlayScene(); } });
  document.addEventListener("keydown",e=>{
    if(!F.open) return;
    if(e.key==="Escape"){ e.preventDefault(); e.stopPropagation(); closeFilm(); return; }
    if(/INPUT|SELECT/.test(e.target.tagName)) { e.stopPropagation(); return; }
    if(e.key===" "){ e.preventDefault(); e.stopPropagation(); filmAct("toggle"); return; }
    if(e.key==="ArrowRight"){ e.preventDefault(); e.stopPropagation(); filmAct("nextstep"); return; }
    if(e.key==="ArrowLeft"){ e.preventDefault(); e.stopPropagation(); filmAct("prevstep"); return; }
    if(e.key==="Tab"){ const f=[...el.querySelectorAll("button,input,select")].filter(x=>!x.disabled); if(!f.length) return; const i=f.indexOf(document.activeElement); if(e.shiftKey&&i<=0){ e.preventDefault(); f[f.length-1].focus(); } else if(!e.shiftKey&&i===f.length-1){ e.preventDefault(); f[0].focus(); } return; }
    e.stopPropagation();
  },true);
})();
function filmBtn(qid,i,label,small){ return `<button type="button" class="fbtn${small?" sm":""}" data-film="${qid}:${i}">${ICON.film}${esc(label)}</button>`; }
"""
rep("/* ---------- state ---------- */", js+"\n/* ---------- state ---------- */")

# --- buttons in live guide: current step tools + done steps + header ---
rep("""      h+=`<div class="gs-tools">${st.tipp&&!g.tip[i]?`<button class="lnk" data-act="g-tip" data-i="${i}">Tipp anzeigen</button>`:""}${st.wert!=null?`<button class="lnk" data-act="g-show" data-i="${i}">Rechnung dieses Schritts zeigen</button>`:""}</div>""",
    """      h+=`<div class="gs-tools">${st.tipp&&!g.tip[i]?`<button class="lnk" data-act="g-tip" data-i="${i}">Tipp anzeigen</button>`:""}${filmBtn(q.id,i,"Erklärvideo ansehen")}${st.wert!=null?`<button class="lnk" data-act="g-show" data-i="${i}">Rechnung dieses Schritts zeigen</button>`:""}</div>""")
rep("""    let h=`<div class="gs-head"><span class="gs-n">${i+1}</span><b>${esc(st.titel)}</b>${done&&st.wert!=null?`<span class="gs-val num">${fmtVal(st.wert)} ${esc(st.einheit||"")}</span>`:""}</div>`;""",
    """    let h=`<div class="gs-head"><span class="gs-n">${i+1}</span><b>${esc(st.titel)}</b>${done&&st.wert!=null?`<span class="gs-val num">${fmtVal(st.wert)} ${esc(st.einheit||"")}</span>`:""}${done?filmBtn(q.id,i,"Video",true):""}</div>`;""")
rep("""<p class="g-ziel"><b>Gesucht:</b> ${esc(G.ziel)}</p></div><button class="lnk" data-act="g-close">Einklappen</button></div>${givenChips(G)}<ol class="gsteps">${steps}</ol>${end}</div>`;""",
    """<p class="g-ziel"><b>Gesucht:</b> ${esc(G.ziel)}</p></div><button class="lnk" data-act="g-close">Einklappen</button></div>${givenChips(G)}<p class="helpnote">Bei jedem Schritt gibt es ein Erklärvideo mit Sprecher. Es zeigt die Lösung und zählt deshalb als Hilfe.</p><ol class="gsteps">${steps}</ol>${end}</div>`;""")
# read-only guide: whole film + per step
rep("""<div class="g-read-body"><p class="g-ziel"><b>Gesucht:</b> ${esc(G.ziel)}</p>${givenChips(G)}<ol class="gsteps">${G.steps.map((st,i)=>`<li class="gs ok"><div class="gs-head"><span class="gs-n">${i+1}</span><b>${esc(st.titel)}</b></div>""",
    """<div class="g-read-body"><p class="g-ziel"><b>Gesucht:</b> ${esc(G.ziel)}</p>${givenChips(G)}<div class="g-filmall"><button type="button" class="btn g-btn" data-film="${q.id}:0:all">${ICON.film} Ganzen Rechenweg als Video</button><span class="small muted">mit Sprecher und Untertiteln</span></div><ol class="gsteps">${G.steps.map((st,i)=>`<li class="gs ok"><div class="gs-head"><span class="gs-n">${i+1}</span><b>${esc(st.titel)}</b>${filmBtn(q.id,i,"Video",true)}</div>""")

# click handling for film buttons + R shortcut
rep("""document.addEventListener("click",e=>{
  const t=e.target.closest("[data-go],[data-mode],[data-mc],[data-as],[data-act],[data-review],[data-rate],[data-cf],[data-single]");""",
"""document.addEventListener("click",e=>{
  const fb=e.target.closest("[data-film]");
  if(fb){ e.preventDefault(); e.stopPropagation(); const [qid,i,all]=fb.dataset.film.split(":"); openFilm(qid,+i,all==="all"); return; }
  const t=e.target.closest("[data-go],[data-mode],[data-mc],[data-as],[data-act],[data-review],[data-rate],[data-cf],[data-single]");""")
rep("""  if(S.view==="q" && e.target.dataset && e.target.dataset.gin!=null && e.key==="Enter"){""",
"""  if((e.key==="r"||e.key==="R") && !e.metaKey && !e.ctrlKey && !e.altKey && !/TEXTAREA|INPUT|SELECT/.test(e.target.tagName)){ e.preventDefault(); calcToggle(); return; }
  if(S.view==="q" && e.target.dataset && e.target.dataset.gin!=null && e.key==="Enter"){""")
open(p,"w").write(s); print("ok",len(s))
