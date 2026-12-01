#!/usr/bin/env python3
"""Génère en/index.html et ar/index.html à partir de index.html (français).

Le texte visible est traduit avec le dictionnaire DICT déjà présent dans la
page, pour que Google indexe une vraie page par langue.
À relancer après chaque modification de index.html :
    python3 scripts/build-langs.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://algerdrive.github.io/"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")

META = {
    "en": {
        "dir": "ltr",
        "locale": "en_GB",
        "title": "Car rental at Algiers airport from €30/day – Alger Drive",
        "description": "Car rental in Algiers from €30/day: Clio 5, Geely Coolray, Hyundai Tucson. Free delivery at Houari Boumediene airport, mileage and insurance included. Book on WhatsApp: +213 558 35 74 11.",
        "og_title": "Car rental in Algiers from €30/day – free airport delivery",
        "og_description": "Coming home to Algeria? Your car is waiting at Algiers airport. Clio 5, Coolray, Tucson, mileage and insurance included. Book on WhatsApp.",
        "og_alt": "Alger Drive, car rental in Algiers",
    },
    "ar": {
        "dir": "rtl",
        "locale": "ar_DZ",
        "title": "كراء السيارات في الجزائر العاصمة ومطار الجزائر ابتداءً من 30 € لليوم – Alger Drive",
        "description": "كراء سيارات في الجزائر العاصمة ابتداءً من 30 € لليوم: كليو 5، جيلي كولراي، هيونداي توسان. توصيل مجاني إلى مطار هواري بومدين، المسافة والتأمين مشمولان. احجز عبر واتساب: 213558357411+.",
        "og_title": "كراء السيارات في الجزائر العاصمة – توصيل مجاني إلى المطار",
        "og_description": "راجع للبلاد؟ سيارتك في انتظارك بمطار الجزائر. كليو 5، كولراي، توسان، المسافة والتأمين مشمولان. احجز عبر واتساب.",
        "og_alt": "Alger Drive، كراء السيارات في الجزائر العاصمة",
    },
}


def load_dict():
    m = re.search(r"var DICT=(\{.*?\});\n", SRC, re.S)
    d = json.loads(m.group(1))
    for lang in ("en", "ar"):
        for extra in re.findall(r"Object\.assign\(DICT\.%s,(\{.*?\})\);\n" % lang, SRC, re.S):
            d[lang].update(json.loads(extra))
    return d


def sub_once(s, pattern, repl, flags=0):
    s, n = re.subn(pattern, lambda _: repl, s, count=1, flags=flags)
    assert n == 1, pattern
    return s


def attr(v):
    return v.replace("&", "&amp;").replace('"', "&quot;")


def build(lang, words):
    m = META[lang]
    url = SITE + lang + "/"
    s = SRC
    s = sub_once(s, r'<html lang="fr">', '<html lang="%s" dir="%s">' % (lang, m["dir"]))
    s = sub_once(s, r"<title>.*?</title>", "<title>%s</title>" % m["title"])
    s = sub_once(s, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % attr(m["description"]))
    s = sub_once(s, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url)
    s = sub_once(s, r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="%s">' % m["locale"])
    s = sub_once(s, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % attr(m["og_title"]))
    s = sub_once(s, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % attr(m["og_description"]))
    s = sub_once(s, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url)
    s = sub_once(s, r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="%s">' % attr(m["og_alt"]))
    # La FAQ structurée reste sur la page française, dont elle reprend le texte.
    s = sub_once(s, r',\n\{"@type":"FAQPage".*?\]\}\n\]\}</script>', '\n]}</script>', re.S)
    s = s.replace('"inLanguage":"fr"', '"inLanguage":"%s"' % lang)

    # Texte visible : seulement le HTML avant le script principal.
    cut = s.index("<script>\nvar LOGO=")
    head, body = s[:cut], s[cut:]
    start = head.index("<body>")

    def tr(mt):
        text = mt.group(2)
        return ">" + mt.group(1) + words.get(text, text) + mt.group(3) + "<"

    page = re.sub(r">(\s*)([^<>]*?\S)(\s*)<", tr, head[start:])
    return head[:start] + page + body


def main():
    d = load_dict()
    for lang in ("en", "ar"):
        out = ROOT / lang / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(build(lang, d[lang]), encoding="utf-8")
        print("écrit", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
