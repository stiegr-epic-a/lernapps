"""Zerlegt lernfassung.md in Bloecke mit festen IDs und rendert HTML.
Ausgabe: lernfassung.json  { "general": {...}, "BKLR01": {lesson: {...}}, "BKLR02": {...} }
Block-ID: A<lektion>-<nr> (KLR I) bzw. B<lektion>-<nr> (KLR II), G-<nr> fuer allgemeine Teile.
"""
import re, json, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, "lernfassung.md")).read().replace("\r\n", "\n")

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t

def plain(t):
    t = re.sub(r"[`*]", "", t)
    return re.sub(r"\s+", " ", t).strip()

def render_list(lines):
    # lines: raw list lines incl. nested (indent >= 2 spaces)
    out = []; stack = []
    for ln in lines:
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ln)
        if not m:
            if out: out[-1] = out[-1][:-5] + " " + inline(ln.strip()) + "</li>"
            continue
        ind = len(m.group(1).replace("\t", "    ")); kind = "ol" if m.group(2)[0].isdigit() else "ul"
        while stack and stack[-1][0] > ind:
            out.append(f"</{stack.pop()[1]}></li>") if False else out.append(f"</{stack.pop()[1]}>")
        if not stack or stack[-1][0] < ind:
            stack.append((ind, kind)); out.append(f"<{kind}>")
        out.append(f"<li>{inline(m.group(3))}</li>")
    while stack: out.append(f"</{stack.pop()[1]}>")
    return "".join(out)

def render_table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    head, body = rows[0], [r for r in rows[2:]]
    h = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
    h += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
    return h + "</tbody></table>"

# --- split into blocks ---
lines = md.split("\n")
blocks = []; i = 0
while i < len(lines):
    ln = lines[i]
    if not ln.strip(): i += 1; continue
    if ln.startswith("```"):
        j = i + 1; buf = []
        while j < len(lines) and not lines[j].startswith("```"): buf.append(lines[j]); j += 1
        blocks.append(("code", "\n".join(buf))); i = j + 1; continue
    if ln.startswith("#"):
        lvl = len(ln) - len(ln.lstrip("#")); blocks.append((f"h{lvl}", ln.lstrip("#").strip())); i += 1; continue
    if ln.lstrip().startswith("|"):
        buf = []
        while i < len(lines) and lines[i].lstrip().startswith("|"): buf.append(lines[i]); i += 1
        blocks.append(("table", buf)); continue
    if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
        buf = []
        while i < len(lines) and lines[i].strip() and (re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]) or lines[i].startswith("  ")):
            buf.append(lines[i]); i += 1
        blocks.append(("list", buf)); continue
    buf = []
    while i < len(lines) and lines[i].strip() and not lines[i].startswith("#") and not lines[i].lstrip().startswith("|") and not lines[i].startswith("```") and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
        buf.append(lines[i]); i += 1
    blocks.append(("p", " ".join(x.strip() for x in buf)))

# merge short lead-in paragraphs ("Prinzipien (Olfert):") with the following list/table/code
merged = []
for kind, content in blocks:
    if merged and kind in ("list", "table", "code") and merged[-1][0] == "p" and isinstance(merged[-1][1], str) \
       and plain(merged[-1][1]).endswith(":") and len(plain(merged[-1][1])) < 140 and not plain(merged[-1][1]).startswith("Typische"):
        lead = merged.pop()[1]
        merged.append(("lead+" + kind, (lead, content)))
    else:
        merged.append((kind, content))
blocks = merged

out = {"general": {"ueberblick": {"title": "Überblick", "blocks": []}, "klausur": {"title": "Klausurformat und Lernstrategie", "blocks": []}},
       "BKLR01": {}, "BKLR02": {}}
course = None; lesson = None; sec = ""; target = None; prefix = "G"; counters = {}
for kind, content in blocks:
    if kind == "h1": continue
    if kind == "p" and isinstance(content, str) and re.match(r"^\w{3} \d+, \d{4} · @", content): continue  # byline
    if kind == "h2":
        t = content
        if t.startswith("Überblick"): target = out["general"]["ueberblick"]; prefix = "G"; course = None; continue
        if t.startswith("Klausurformat"): target = out["general"]["klausur"]; prefix = "G"; course = None; continue
        if t.startswith("Teil A"): course = "BKLR01"; continue
        if t.startswith("Teil B"): course = "BKLR02"; continue
        m = re.match(r"Lektion (\d+)\s*[–-]\s*(.*)", t)
        if m and course:
            lesson = m.group(1); sec = ""
            target = out[course].setdefault(lesson, {"title": m.group(2).strip(), "blocks": []})
            prefix = ("A" if course == "BKLR01" else "B") + lesson; continue
        continue
    if target is None: continue
    if kind == "h3":
        m = re.match(r"(\d+\.\d+)\s+(.*)", content); sec = m.group(1) if m else content
    counters[prefix] = counters.get(prefix, 0) + 1
    bid = f"{prefix}-{counters[prefix]:03d}"
    if kind == "h3": h = f"<h3>{inline(content)}</h3>"; txt = content
    elif kind == "p": h = f"<p>{inline(content)}</p>"; txt = plain(content)
    elif kind == "list": h = render_list(content); txt = plain(" | ".join(re.sub(r"^\s*([-*]|\d+\.)\s+", "", l) for l in content))
    elif kind == "table": h = render_table(content); txt = plain(" | ".join(content))
    elif kind == "code": h = f"<pre><code>{html.escape(content)}</code></pre>"; txt = content
    elif kind.startswith("lead+"):
        lead, inner = content; sub = kind[5:]
        ih = render_list(inner) if sub == "list" else render_table(inner) if sub == "table" else f"<pre><code>{html.escape(inner)}</code></pre>"
        it = plain(" | ".join(re.sub(r"^\s*([-*]|\d+\.)\s+", "", l) for l in inner)) if sub in ("list", "table") else inner
        h = f"<p>{inline(lead)}</p>" + ih; txt = plain(lead) + " " + it; kind = sub
    else: continue
    tp = "typ" if (kind == "p" and plain(content).startswith("Typische Prüfungsfragen")) else ""
    target["blocks"].append({"id": bid, "sec": sec, "kind": "h3" if kind == "h3" else kind, "html": h, "text": txt, **({"tp": 1} if tp else {})})
# mark the list right after "Typische Prüfungsfragen" as tp too
for c in ["BKLR01", "BKLR02"]:
    for L in out[c].values():
        b = L["blocks"]
        for k in range(len(b) - 1):
            if b[k].get("tp") and b[k + 1]["kind"] == "list": b[k + 1]["tp"] = 1
json.dump(out, open(os.path.join(HERE, "lernfassung.json"), "w"), ensure_ascii=False, indent=1)
for c in ["BKLR01", "BKLR02"]:
    print(c, {l: len(v["blocks"]) for l, v in out[c].items()})
print("general", {k: len(v["blocks"]) for k, v in out["general"].items()})
