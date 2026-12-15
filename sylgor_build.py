# -*- coding: utf-8 -*-
"""
sylgor_build.py — SYL CMS repo ici derleyici
pages/*.syl dosyalarini okur, HTML sayfalarina donusturur.
Kullanim: python sylgor_build.py
Versiyon   : 2.66
Geliştirici: Mustafa SOYLU
LinkedIn   : https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/
X (Twitter): https://x.com/mustafasoylu
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(ROOT, "pages")

def parse(src):
    blok = {"baslik": "", "metin": [], "kart": [], "stat": [], "dugme": []}
    for line in src.splitlines():
        l = line.strip()
        if not l or l.startswith("#"):
            continue
        m = re.match(r'^BASLIK\s+"?(.+?)"?$', l)
        if m:
            blok["baslik"] = m.group(1); continue
        m = re.match(r'^METIN\s+"?(.+?)"?$', l)
        if m:
            blok["metin"].append(m.group(1)); continue
        m = re.match(r'^KART\s+(.+)$', l)
        if m:
            blok["kart"].append([p.strip() for p in m.group(1).split("|")]); continue
        m = re.match(r'^STAT\s+(.+)$', l)
        if m:
            blok["stat"].append([p.strip() for p in m.group(1).split("|")]); continue
        m = re.match(r'^DUGME\s+(.+)$', l)
        if m:
            blok["dugme"].append([p.strip() for p in m.group(1).split("|")]); continue
    return blok

def html(blok, sayfa_adi):
    b = ["<h1>" + blok["baslik"] + "</h1>"]
    for m in blok["metin"]:
        b.append("<p>" + m + "</p>")
    if blok["kart"]:
        b.append('<div class="card-grid">')
        for k in blok["kart"]:
            b.append('<div class="card"><h3>' + (k[0] if k else "") + "</h3><p>" +
                     (k[1] if len(k) > 1 else "") + "</p></div>")
        b.append("</div>")
    if blok["stat"]:
        b.append('<div class="stat-grid">')
        for s in blok["stat"]:
            b.append('<div class="stat"><div class="sv">' + (s[0] if s else "") +
                     '</div><div class="sl">' + (s[1] if len(s) > 1 else "") + "</div></div>")
        b.append("</div>")
    print("sayfa:", sayfa_adi, "| baslik:", blok["baslik"],
          "| kart:", len(blok["kart"]), "| stat:", len(blok["stat"]))

def main():
    if not os.path.isdir(PAGES):
        print("pages/ klasoru bulunamadi:", PAGES); sys.exit(1)
    for ad in sorted(os.listdir(PAGES)):
        if ad.endswith(".syl"):
            with open(os.path.join(PAGES, ad), encoding="utf-8") as f:
                html(parse(f.read()), ad)

if __name__ == "__main__":
    main()
