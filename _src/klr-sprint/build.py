"""Baut KLR Sprint: Fragen + Patches zusammenführen, prüfen, Artifact-HTML und PWA erzeugen.
Aufruf: /usr/bin/python3 build.py
"""
import json, os, glob, collections, zipfile, re
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT_PWA = os.path.join(REPO, "klr-sprint")
DIST = os.path.join(HERE, "dist"); os.makedirs(DIST, exist_ok=True)

bank = []
for c in ["BKLR01", "BKLR02"]:
    bank += json.load(open(os.path.join(HERE, f"questions_{c}.json")))
byid = {q["id"]: q for q in bank}

# ---- merge patches ----
merged = collections.Counter()
for kind in ["dummy", "guide"]:
    for f in sorted(glob.glob(os.path.join(HERE, f"patch_{kind}_*.json"))):
        d = json.load(open(f))
        for qid, val in d.items():
            if qid in byid:
                byid[qid][kind] = val; merged[kind] += 1
            else:
                print("WARN unknown id in", os.path.basename(f), qid)

# ---- lernfassung + anchors ----
LFD = json.load(open(os.path.join(HERE, "lernfassung.json")))
blk_ids = {}
for c in ["BKLR01", "BKLR02"]:
    for l, L in LFD[c].items():
        for b in L["blocks"]:
            blk_ids[b["id"]] = (c, l, b)
anchor_warn = []
for f in sorted(glob.glob(os.path.join(HERE, "patch_anchor_*.json"))):
    for qid, ids in json.load(open(f)).items():
        q = byid.get(qid)
        if not q: anchor_warn.append(f"unknown {qid}"); continue
        good = [i for i in ids if i in blk_ids]
        if len(good) != len(ids): anchor_warn.append(f"{qid}: unknown block {set(ids)-set(good)}")
        if good and (blk_ids[good[0]][2]["kind"] == "h3" or blk_ids[good[0]][2].get("tp")): anchor_warn.append(f"{qid}: primary is heading/tp")
        q["anchors"] = good; merged["anchor"] += 1
print("anchor warnings:", len(anchor_warn)); [print("  ", w) for w in anchor_warn[:20]]
lf_slim = {"general": LFD["general"], "BKLR01": LFD["BKLR01"], "BKLR02": LFD["BKLR02"]}
for part in [lf_slim["general"]] + [lf_slim[c] for c in ["BKLR01", "BKLR02"]]:
    for L in part.values():
        for b in L["blocks"]: b.pop("text", None)

# ---- merge film scripts into guide steps ----
def tol(v): return max(0.011, abs(v) * 0.005)
film_warn = []
for f in sorted(glob.glob(os.path.join(HERE, "patch_film_*.json"))):
    d = json.load(open(f))
    for qid, lst in d.items():
        q = byid.get(qid)
        if not q or "guide" not in q:
            film_warn.append(f"{qid}: no guide"); continue
        steps = q["guide"]["steps"]
        if len(lst) != len(steps):
            film_warn.append(f"{qid}: film {len(lst)} != steps {len(steps)}"); continue
        for st, fl in zip(steps, lst):
            b = fl.get("bild")
            try:
                if b and b["typ"] == "summe" and b.get("ergebnis") and abs(sum(t["wert"] for t in b["teile"]) - b["ergebnis"]["wert"]) > tol(b["ergebnis"]["wert"]): film_warn.append(f"{qid}: summe mismatch"); fl["bild"] = None
                if b and b["typ"] == "differenz" and b.get("ergebnis") and abs(b["von"]["wert"] - b["minus"]["wert"] - b["ergebnis"]["wert"]) > tol(b["ergebnis"]["wert"]): film_warn.append(f"{qid}: differenz mismatch"); fl["bild"] = None
                if b and b["typ"] == "teilen" and b.get("ergebnis") and abs(b["gesamt"]["wert"] / b["pro"]["wert"] - b["ergebnis"]["wert"]) > tol(b["ergebnis"]["wert"]): film_warn.append(f"{qid}: teilen mismatch"); fl["bild"] = None
            except Exception as e:
                film_warn.append(f"{qid}: bild error {e}"); fl["bild"] = None
            st["film"] = fl
        merged["film"] += 1
print("film warnings:", len(film_warn)); [print("  ", w) for w in film_warn[:20]]

# ---- validate ----
errs = []
for q in bank:
    for k in ["id","course","lesson","topic","type","points","source","question","explanation"]:
        if k not in q: errs.append(f"{q.get('id')} missing {k}")
    t = q["type"]
    if t == "mc" and (len(q.get("options", [])) != 4 or not 0 <= q.get("answer", -1) <= 3):
        errs.append(q["id"] + " bad mc")
    if "dummy" in q:
        d = q["dummy"]
        if not all(d.get(k) for k in ["kurz", "bild", "merke"]): errs.append(q["id"] + " dummy incomplete")
    if "guide" in q:
        G = q["guide"]
        if not G.get("steps"): errs.append(q["id"] + " guide without steps")
        for i, st in enumerate(G.get("steps", [])):
            for k in ["titel", "warum", "rechnung"]:
                if not st.get(k): errs.append(f"{q['id']} step {i+1} missing {k}")
            if st.get("wert") is not None and not isinstance(st["wert"], (int, float)):
                errs.append(f"{q['id']} step {i+1} wert not numeric")
        if t == "calc" and q.get("subResults"):
            vals = [st.get("wert") for st in G["steps"] if st.get("wert") is not None]
            for sr in q["subResults"]:
                if not any(abs(v - sr["value"]) <= max(0.011, abs(sr["value"]) * 0.005) for v in vals):
                    errs.append(f"{q['id']} subResult {sr['label']}={sr['value']} not in guide")
print("merged:", dict(merged))
print("anchored:", sum(1 for q in bank if q.get("anchors")), "/", len(bank))
print("dummy coverage:", sum(1 for q in bank if "dummy" in q), "/", len(bank))
print("guide count:", sum(1 for q in bank if "guide" in q))
print("film steps:", sum(1 for q in bank if "guide" in q for st in q["guide"]["steps"] if "film" in st), "/", sum(len(q["guide"]["steps"]) for q in bank if "guide" in q))
print("errors:", len(errs)); [print("  ", e) for e in errs[:40]]

# ---- build ----
app = open(os.path.join(HERE, "app.html")).read()
js = json.dumps(bank, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
assert "/*__BANK__*/[]" in app
app = app.replace("/*__BANK__*/[]", js)
assert "/*__LF__*/{}" in app
app = app.replace("/*__LF__*/{}", json.dumps(lf_slim, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
artifact = '<meta charset="utf-8">\n' + app
open(os.path.join(DIST, "klr-sprint.html"), "w").write(artifact)

PWA_HEAD = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0E6B6F">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="KLR Sprint">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
"""
cut = app.index("</style>") + len("</style>")
pwa = (PWA_HEAD + app[:cut] + "\n</head>\n<body>\n" + app[cut:].lstrip() +
       '\n<script>\nif("serviceWorker" in navigator && location.protocol.startsWith("http")){\n'
       '  window.addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));\n}\n</script>\n</body>\n</html>\n')
open(os.path.join(OUT_PWA, "index.html"), "w").write(pwa)

version = "klr-sprint-" + str(abs(hash(js)) % 10**8)
SW = """const CACHE="%s";
const SHELL=["./","./index.html","./manifest.webmanifest","./icon-192.png","./icon-512.png","./apple-touch-icon.png"];
self.addEventListener("install",e=>{ e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting())); });
self.addEventListener("activate",e=>{ e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())); });
self.addEventListener("fetch",e=>{
  const req=e.request; if(req.method!=="GET") return;
  const u=new URL(req.url);
  const isFont=u.hostname.endsWith("googleapis.com")||u.hostname.endsWith("gstatic.com");
  if(!(u.origin===location.origin||isFont)) return;
  const isPage=req.mode==="navigate"||u.pathname.endsWith("/")||u.pathname.endsWith("index.html");
  if(isPage){
    // Netz zuerst: neue Fragen kommen an, offline greift der Cache
    e.respondWith(fetch(req).then(res=>{ const cp=res.clone(); caches.open(CACHE).then(c=>c.put(req,cp)); return res; })
      .catch(()=>caches.match(req).then(h=>h||caches.match("./index.html"))));
    return;
  }
  e.respondWith(caches.match(req).then(hit=>hit||fetch(req).then(res=>{ if(res&&(res.ok||res.type==="opaque")){ const cp=res.clone(); caches.open(CACHE).then(c=>c.put(req,cp)); } return res; })));
});
""" % version
open(os.path.join(OUT_PWA, "sw.js"), "w").write(SW)

zp = os.path.join(DIST, "klr-sprint-pwa.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT_PWA)):
        z.write(os.path.join(OUT_PWA, f), "klr-sprint/" + f)
print("artifact:", os.path.getsize(os.path.join(DIST, "klr-sprint.html")), "bytes")
print("pwa:", os.path.getsize(os.path.join(OUT_PWA, "index.html")), "bytes; zip", os.path.getsize(zp))
