"""Baut patch_film_BKLR01.json aus den Lektionsskripten und validiert es.

Aufruf:  /usr/bin/python3 film_src/build_film.py
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import film_L2, film_L3, film_L4, film_L5  # noqa: E402

GUIDE = os.path.join(ROOT, "patch_guide_BKLR01.json")
OUT = os.path.join(ROOT, "patch_film_BKLR01.json")

TEXT_FIELDS = ("worum", "formel", "einsetzen", "ergebnis")
LIMITS = {"worum": 35, "formel": 25, "einsetzen": 30, "ergebnis": 35}
FORBIDDEN = set("·/×−=→%€()*+≈Σ↔²³[]{}<>#_`|–—…")
ABBREV = re.compile(r"\b(MEK|MGK|FEK|FGK|HK|SK|SEK|VwGK|VtGK|VwVt|GK|kv|Kf|Kv|AfA|MwSt|BAB|GuV|Pkw|PKW|RE|kWh|hl|kg|ggf|bzw|ca|inkl|usw|evtl|Nr|GKV|UKV|IBL|z\.\s?B|d\.\s?h|u\.\s?a)\b")
TOL_ABS, TOL_REL = 0.011, 0.005
BILD_TYPES = {"anteil", "summe", "differenz", "teilen", "vergleich"}


def de(x, d):
    s = f"{abs(x):,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def close(a, b):
    return abs(a - b) <= max(TOL_ABS, TOL_REL * max(abs(a), abs(b)))


def num_in(text, numstr):
    return re.search(r"(?<![\d.,])" + re.escape(numstr) + r"(?![\d]|,\d)", text) is not None


def check_item(it, where, errs, need_label=True):
    if not isinstance(it, dict):
        errs.append(f"{where}: kein Objekt")
        return None
    if need_label:
        lab = it.get("label")
        if not isinstance(lab, str) or not lab:
            errs.append(f"{where}: label fehlt")
        elif len(lab) > 28:
            errs.append(f"{where}: label zu lang ({len(lab)}): {lab}")
    w = it.get("wert")
    if not isinstance(w, (int, float)) or isinstance(w, bool):
        errs.append(f"{where}: wert keine Zahl")
        return None
    if "einheit" in it and not isinstance(it["einheit"], str):
        errs.append(f"{where}: einheit kein String")
    return float(w)


def check_bild(b, where, errs):
    t = b.get("typ")
    if t not in BILD_TYPES:
        errs.append(f"{where}: unbekannter typ {t}")
        return
    if t == "anteil":
        bw = check_item(b.get("basis"), where + ".basis", errs)
        tw = check_item(b.get("teil"), where + ".teil", errs)
        if bw is not None and tw is not None and bw > 0 and tw > 0 and tw > bw + TOL_ABS:
            errs.append(f"{where}: anteil teil {tw} > basis {bw}")
    elif t == "summe":
        teile = b.get("teile") or []
        if len(teile) < 2:
            errs.append(f"{where}: summe braucht >= 2 teile")
        ws = [check_item(x, f"{where}.teile[{i}]", errs) for i, x in enumerate(teile)]
        ew = check_item(b.get("ergebnis"), where + ".ergebnis", errs)
        if None not in ws and ew is not None and not close(sum(ws), ew):
            errs.append(f"{where}: summe {sum(ws)} != {ew}")
    elif t == "differenz":
        v = check_item(b.get("von"), where + ".von", errs)
        m = check_item(b.get("minus"), where + ".minus", errs)
        e = check_item(b.get("ergebnis"), where + ".ergebnis", errs)
        if None not in (v, m, e) and not close(v - m, e):
            errs.append(f"{where}: differenz {v}-{m} != {e}")
    elif t == "teilen":
        g = check_item(b.get("gesamt"), where + ".gesamt", errs)
        p = check_item(b.get("pro"), where + ".pro", errs)
        e = check_item(b.get("ergebnis"), where + ".ergebnis", errs)
        if None not in (g, p, e):
            if p == 0 or not close(g / p, e):
                errs.append(f"{where}: teilen {g}/{p} != {e}")
    elif t == "vergleich":
        a = check_item(b.get("a"), where + ".a", errs)
        c = check_item(b.get("b"), where + ".b", errs)
        if "ergebnis" in b and b["ergebnis"] is not None:
            e = check_item(b["ergebnis"], where + ".ergebnis", errs)
            if None not in (a, c, e) and not close(a - c, e):
                errs.append(f"{where}: vergleich {a}-{c} != {e}")


def main():
    guide = json.load(open(GUIDE, encoding="utf-8"))
    film = {}
    for mod in (film_L2, film_L3, film_L4, film_L5):
        for k, v in mod.D.items():
            if k in film:
                raise SystemExit(f"doppelte qid {k}")
            film[k] = v
    # Reihenfolge wie im Guide
    out = {q: film[q] for q in guide if q in film}

    errs, warns = [], []
    for q in guide:
        if q not in film:
            errs.append(f"{q}: fehlt")
            continue
        steps, fs = guide[q]["steps"], film[q]
        if len(steps) != len(fs):
            errs.append(f"{q}: {len(fs)} Film-Steps, Guide hat {len(steps)}")
            continue
        for i, (gs, f) in enumerate(zip(steps, fs)):
            where = f"{q}[{i}]"
            if set(f) != set(TEXT_FIELDS) | {"bild"}:
                errs.append(f"{where}: Felder {sorted(f)}")
            for fld in TEXT_FIELDS:
                txt = f.get(fld)
                if not isinstance(txt, str):
                    errs.append(f"{where}.{fld}: kein String")
                    continue
                bad = sorted(set(txt) & FORBIDDEN)
                if bad:
                    errs.append(f"{where}.{fld}: verbotene Zeichen {bad}")
                if any(ord(c) > 0x2000 and c not in "„“‚‘" for c in txt):
                    errs.append(f"{where}.{fld}: Sonderzeichen {[c for c in txt if ord(c) > 0x2000]}")
                m = ABBREV.search(txt)
                if m:
                    errs.append(f"{where}.{fld}: Abkürzung '{m.group(0)}'")
                n = len(txt.split())
                if n > LIMITS[fld]:
                    errs.append(f"{where}.{fld}: {n} Wörter > {LIMITS[fld]}")
                if re.search(r"\d+\.\d{1,2}(?!\d)", txt) and not re.search(r"\d{1,3}(\.\d{3})+", txt):
                    warns.append(f"{where}.{fld}: evtl. englische Dezimalschreibweise")
            wert = gs["wert"]
            if not f["worum"] or not f["ergebnis"]:
                errs.append(f"{where}: worum/ergebnis leer")
            if wert is not None:
                if not f["formel"] or not f["einsetzen"]:
                    errs.append(f"{where}: formel/einsetzen leer trotz wert")
                cands = [de(wert, 2)]
                if float(wert).is_integer():
                    cands.append(de(wert, 0))
                if not any(num_in(f["ergebnis"], c) for c in cands):
                    errs.append(f"{where}: ergebnis enthält {cands} nicht: {f['ergebnis']}")
            else:
                if f["formel"] or f["einsetzen"]:
                    warns.append(f"{where}: Textschritt (wert null) mit gesprochener Formel")
            b = f["bild"]
            if b is not None:
                if not isinstance(b, dict):
                    errs.append(f"{where}: bild kein Objekt")
                else:
                    check_bild(b, where + ".bild", errs)

    total = sum(len(v) for v in out.values())
    with_b = [s["bild"]["typ"] for v in out.values() for s in v if s["bild"]]
    print(f"qids: {len(out)} / Guide {len(guide)}")
    print(f"Steps: {total} / Guide {sum(len(g['steps']) for g in guide.values())}")
    print(f"mit Bild: {len(with_b)} ({100 * len(with_b) / total:.1f} %)")
    print("Bildtypen:", dict(collections.Counter(with_b).most_common()))
    calc_steps = sum(1 for q in guide for s in guide[q]["steps"] if s["wert"] is not None)
    calc_b = sum(1 for q in guide for s, f in zip(guide[q]["steps"], out.get(q, [])) if s["wert"] is not None and f["bild"])
    print(f"Rechenschritte (wert != null): {calc_steps}, davon mit Bild: {calc_b} ({100 * calc_b / calc_steps:.1f} %)")
    for w in warns:
        print("WARN", w)
    for e in errs:
        print("FEHLER", e)
    print("Fehler:", len(errs), "Warnungen:", len(warns))
    if errs:
        raise SystemExit(1)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("geschrieben:", OUT)


if __name__ == "__main__":
    main()
