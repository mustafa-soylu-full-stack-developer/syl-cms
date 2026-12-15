# -*- coding: utf-8 -*-
"""
install.py — SYL CMS yerel kurulumu
Depoyu indirir/acar, dosyalari dogrular ve derleme komutunu hazirlar.
Kullanim: python install.py
Versiyon   : 2.66
Geliştirici: Mustafa SOYLU
LinkedIn   : https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/
X (Twitter): https://x.com/mustafasoylu
"""
import os, sys, json, urllib.request, zipfile, io

USER = "mustafa-soylu-full-stack-developer"
REPO = "syl-cms"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)))
Hedef = os.path.join(ROOT, "syl-cms-local")
ZIP_URL = "https://github.com/%s/%s/archive/refs/heads/main.zip" % (USER, REPO)

def main():
    print("SYL CMS kurulumu basliyor...")
    print("Kaynak:", ZIP_URL)
    with urllib.request.urlopen(ZIP_URL, timeout=120) as r:
        data = r.read()
    zf = zipfile.ZipFile(io.BytesIO(data))
    zf.extractall(Hedef)
    print("Klasor:", Hedef)
    inner = os.path.join(Hedef, REPO + "-main")
    pages = os.path.join(inner, "pages")
    say = len([f for f in os.listdir(pages) if f.endswith(".syl")]) if os.path.isdir(pages) else 0
    print("pages/*.syl sayisi:", say)
    print("Sonraki adim: cd", inner, "&& python sylgor_build.py")

if __name__ == "__main__":
    main()
