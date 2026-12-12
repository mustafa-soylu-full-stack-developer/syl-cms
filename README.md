# SYL CMS — Statik Icerik Yonetim Sistemi

> SYL ekosistemi ile gelistirilmis, statik ortamda tam calisan CMS

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![SYL](https://img.shields.io/badge/language-SYL-cyan.svg)](https://github.com/mustafa-soylu-full-stack-developer/syl)
[![Live Demo](https://img.shields.io/badge/demo-live-green.svg)](https://mustafa-soylu-full-stack-developer.github.io/syl-cms/)
[![No Server](https://img.shields.io/badge/server-none-blue.svg)](#{})

## Canli Demo / Live Demo

**Demo URL:** https://mustafa-soylu-full-stack-developer.github.io/syl-cms/

**On Yuz (Public):** https://mustafa-soylu-full-stack-developer.github.io/syl-cms/
**Admin Paneli:** https://mustafa-soylu-full-stack-developer.github.io/syl-cms/#admin (giris gerektirir)

### Demo Giris Bilgileri

| Kullanici | Sifre | Rol | Yetkiler |
|-----------|-------|-----|----------|
| `admin` | `syl2024` | Super Admin | Her sey + kullanici yonetimi |
| `editor` | `edit123` | Editor | Icerik + medya |
| `uye` | `uye456` | Uye | Dashboard + profil |
| `misafir` | `mis789` | Misafir | Sadece goruntuleme |

> Demo modunda veriler saklanmaz — sekme kapaninca silinir.

---

## SYL Araclari ile Neler Yapildi?

```
SylAmbar  → Veri depolama (localStorage JSON deposu)
SylSir v2 → Oturum sifreleme (AES-256-GCM)
SylOz     → Veri butunlugu (SHA-256 hash)
SylDamga  → Medya ve QR kod (opsiyonel)
SylGor    → Sayfa render (.syl → HTML5)
```

---

## Ozellikler

- Rol tabanlı yetki sistemi (Super Admin / Admin / Editor / Uye / Misafir)
- Icerik yonetimi: makale ekle, duzenle, yayinla, sil
- Medya kutuphanesi: dosya yukle, listele
- Hizmetler ve urunler yonetimi
- Iletisim formu ve mesaj yonetimi
- Kullanici profili: ad, e-posta, biyografi, sifre degistirme
- Sistem ayarlari: veri disa aktarma
- Animasyonlu 4 adimli onboarding
- 6 dil destegi (TR/EN/DE/FR/AR/JA)
- PWA — internetsiz calisir, telefona yuklenebilir
- Web Crypto API hazir (AES-256-GCM)
- 20+ ucretsiz statik platformda calisir

## Statik Platform Destegi

```
GitHub Pages  Netlify         Vercel
Cloudflare    Firebase        GitLab Pages
Surge.sh      Render Static   Deno Deploy
AWS S3        Azure Static    DigitalOcean
```

## Kurulum / Deployment

### GitHub Pages (Otomatik)
```bash
# Bu repoyu fork edin
# Settings → Pages → main branch → kök klasor
# Hazir — adres: https://kullanici.github.io/syl-cms/
```

### Netlify (Suruklop Birak)
```bash
# Repoyu klonla
git clone https://github.com/mustafa-soylu-full-stack-developer/syl-cms.git

# netlify.com → New site → index.html iceren klasoru sur-birak
# Otomatik deploy edilir
```

### Vercel
```bash
npm install -g vercel
git clone https://github.com/mustafa-soylu-full-stack-developer/syl-cms.git
cd syl-cms
vercel --prod
```

### Lokal Calistirma
```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/syl-cms.git
cd syl-cms
# Herhangi bir HTTP sunucusu ile:
python -m http.server 8080
# http://localhost:8080 adresini acin
```

---

## Teknik Mimari

```
syl-cms/
├── index.html          # Tek sayfa uygulama (SPA)
├── manifest.json       # PWA manifest
├── sw.js               # Service Worker (offline)
├── logo.png            # SYL logo
└── README.md
```

Veri akisi:
```
Giris → AES-256-GCM sifreleme → sessionStorage (demo)
     → localStorage (uretim)
     → SHA-256 hash ile butunluk dogrulama
```

---

## SYL Ekosistemi

Bu CMS, SYL programlama dilinin gercek kullanim ornegi olarak gelistirilmistir.
Tum modüller acik kaynak, ucretsiz ve MIT lisansiyla dagitilmaktadir.

| Proje | URL |
|-------|-----|
| SYL Dili | https://github.com/mustafa-soylu-full-stack-developer/syl |
| SylSir v2 | https://github.com/mustafa-soylu-full-stack-developer/sylsir |
| SylDamga v2 | https://github.com/mustafa-soylu-full-stack-developer/syldamga |
| SylAmbar | https://github.com/mustafa-soylu-full-stack-developer/sylambar |
| SylOz | https://github.com/mustafa-soylu-full-stack-developer/syloz |
| SylGor | https://github.com/mustafa-soylu-full-stack-developer/sylgor |

---

[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black.svg?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5.svg?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)

<sub>Mustafa SOYLU tarafindan insanlik adina ucretsiz gelistirilmistir. MIT lisansi.</sub>
