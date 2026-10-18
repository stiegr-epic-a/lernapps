"""Gemeinsame Helfer fuer die Film-Drehbuecher (patch_film_BKLR01.json)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_DIR = os.path.join(HERE, "parts")


def r2(x):
    return round(float(x) + 0.0, 2)


def _item(label, wert, einheit=None):
    d = {"label": label, "wert": r2(wert)}
    if einheit is not None and einheit != "€":
        d["einheit"] = einheit
    return d


def F(worum, formel, einsetzen, ergebnis, bild=None):
    return {"worum": worum, "formel": formel, "einsetzen": einsetzen,
            "ergebnis": ergebnis, "bild": bild}


def T(worum, ergebnis, bild=None):
    """Rein textlicher Schritt (wert null)."""
    return F(worum, "", "", ergebnis, bild)


def anteil(bl, bw, tl, tw, e=None):
    return {"typ": "anteil", "basis": _item(bl, bw, e), "teil": _item(tl, tw, e)}


def summe(teile, el, ew, e=None, ee=None):
    return {"typ": "summe", "teile": [_item(l, w, e) for l, w in teile],
            "ergebnis": _item(el, ew, ee if ee is not None else e)}


def differenz(vl, vw, ml, mw, el, ew, e=None):
    return {"typ": "differenz", "von": _item(vl, vw, e), "minus": _item(ml, mw, e),
            "ergebnis": _item(el, ew, e)}


def teilen(gl, gw, ge, pl, pw, pe, el, ew, ee):
    return {"typ": "teilen", "gesamt": _item(gl, gw, ge), "pro": _item(pl, pw, pe),
            "ergebnis": _item(el, ew, ee)}


def vergleich(al, aw, bl, bw, el=None, ew=None, e=None):
    d = {"typ": "vergleich", "a": _item(al, aw, e), "b": _item(bl, bw, e)}
    if el is not None:
        d["ergebnis"] = _item(el, ew, e)
    return d


def save(name, data):
    os.makedirs(OUT_DIR, exist_ok=True)
    p = os.path.join(OUT_DIR, name + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("geschrieben:", p, "qids:", len(data), "steps:", sum(len(v) for v in data.values()))
