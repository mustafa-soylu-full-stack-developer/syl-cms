# SYL CMS — Statik Sitede Admin Paneli & Backend

> Sunucu olmadan, 25+ ücretsiz platformda tam çalışan içerik yönetim sistemi.
> Built with SYL ecosystem by Mustafa SOYLU · MIT License

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![SYL](https://img.shields.io/badge/built%20with-SYL%20ecosystem-cyan.svg)](https://github.com/mustafa-soylu-full-stack-developer/syl)
[![Platforms](https://img.shields.io/badge/platforms-25%2B-blue.svg)](https://mustafa-soylu-full-stack-developer.github.io/syl-cms/platformlar.html)
[![No Server](https://img.shields.io/badge/server-none%20required-green.svg)](#{})
[![Demo](https://img.shields.io/badge/demo-live-brightgreen.svg)](https://mustafa-soylu-full-stack-developer.github.io/syl-cms/)

## Canli Demo / Live Demo

**Demo:** https://mustafa-soylu-full-stack-developer.github.io/syl-cms/
**Platform Desteği:** https://mustafa-soylu-full-stack-developer.github.io/syl-cms/platformlar.html

| Kullanici | Sifre | Rol |
|-----------|-------|-----|
| `admin` | `syl2024` | Super Admin |
| `editor` | `edit123` | Editor |
| `uye` | `uye456` | Uye |
| `misafir` | `mis789` | Misafir |

---

## Statik Sitede Admin Paneli Nasil Calisir?

> **Turkce:** Geleneksel yaklaşımda admin paneli için PHP + MySQL + sunucu gerekir.
> SYL CMS bunu tersine cevirir: sunucu olmadan, ucretsiz statik platformlarda tam calisan admin paneli.

> **English:** Traditional admin panels need PHP + MySQL + a server.
> SYL CMS reverses this: a fully functional admin panel on free static platforms, without any server.

### Teknik Mimari / Technical Architecture

```
SylAmbar  → JSON belge veritabani (localStorage)
SylSir v2 → AES-256-GCM sifreleme (Web Crypto API)
SylOz     → SHA-256 veri butunlugu
SylGor    → .syl → HTML5 sayfa render
Service Worker → Offline / PWA
```

---

## 25+ Desteklenen Platform / Supported Platforms

Hic sunucu olmadan, bu platformlarin herhangi birinde calistirin:

| Platform | URL | Hiz | Deploy |
|----------|-----|-----|--------|
| **GitHub Pages** | `kullanici.github.io` | Hizli | `git push` |
| **Netlify** | `site.netlify.app` | Cok Hizli | `netlify deploy` |
| **Vercel** | `site.vercel.app` | Cok Hizli | `vercel --prod` |
| **Cloudflare Pages** | `site.pages.dev` | En Hizli | GitHub bagla |
| **Firebase Hosting** | `site.web.app` | Hizli | `firebase deploy` |
| **Render** | `site.onrender.com` | Hizli | Git push |
| **Surge.sh** | `site.surge.sh` | Hizli | `surge` |
| **GitLab Pages** | `user.gitlab.io` | Orta | CI/CD |
| **Kinsta** | `site.kinsta.app` | Cok Hizli | GitHub bagla |
| **Railway** | `site.up.railway.app` | Hizli | Git push |
| **Deno Deploy** | `site.deno.dev` | Cok Hizli | GitHub Actions |
| **Azure Static** | `site.azurestaticapps.net` | Hizli | GitHub Actions |
| **AWS Amplify** | `id.cloudfront.net` | En Hizli | Console |
| **DigitalOcean** | `site.ondigitalocean.app` | Hizli | GitHub bagla |
| **Fleek (IPFS)** | `site.on.fleek.co` | Hizli | Dashboard |
| + 10 daha fazla... | | | |

[Tum platformlari goster →](https://mustafa-soylu-full-stack-developer.github.io/syl-cms/platformlar.html)

---

## Netlify'da Kurulum / Install on Netlify

```bash
# 1. Repoyu klonla
git clone https://github.com/mustafa-soylu-full-stack-developer/syl-cms.git
cd syl-cms

# 2. Netlify CLI ile deploy
npm install -g netlify-cli
netlify deploy --prod --dir .

# Admin paneli hazir:
# https://site-adiniz.netlify.app
# Giris: admin / syl2024
```

## Vercel'de Kurulum / Install on Vercel

```bash
npm install -g vercel
git clone https://github.com/mustafa-soylu-full-stack-developer/syl-cms.git
cd syl-cms
vercel --prod
# Admin: https://site-adiniz.vercel.app
```

## GitHub Pages'ta Kurulum

```bash
# 1. Bu repoyu fork edin
# 2. Settings → Pages → main branch → kök klasör
# 3. https://kullanici-adiniz.github.io/syl-cms hazır
```

## Lokal Calistirma / Local Run

```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/syl-cms.git
cd syl-cms
python -m http.server 8080
# http://localhost:8080 — admin/syl2024
```

---

## Ozellikler / Features

### Turkce
- Rol tabanlı yetki: Super Admin, Admin, Editor, Uye, Misafir
- Icerik yonetimi: makale ekle, duzenle, yayinla, sil
- Medya kutuphanesi, hizmetler, urunler, iletisim formu
- 25+ ucretsiz statik platformda calısır
- AES-256-GCM sifreleme (SylSir v2)
- SHA-256 butunluk kontrolu (SylOz)
- Animasyonlu onboarding, 6 dil destegi
- PWA — internetsiz calisir, telefona yuklenebilir

### English
- Role-based access: Super Admin, Admin, Editor, Member, Guest
- Content management: add, edit, publish, delete articles
- Media library, services, products, contact form
- Works on 25+ free static platforms
- AES-256-GCM encryption (SylSir v2)
- SHA-256 integrity check (SylOz)
- Animated onboarding, 6 language support
- PWA — works offline, installable on phone

---

## SYL Ekosistemi / SYL Ecosystem

Bu CMS tamamen SYL programlama dili araclariyla gelistirilmistir:

| Arac | Kullanim | Site |
|------|----------|------|
| [SYL](https://github.com/mustafa-soylu-full-stack-developer/syl) | Programlama dili | [syl site](https://mustafa-soylu-full-stack-developer.github.io/syl/) |
| [SylAmbar](https://github.com/mustafa-soylu-full-stack-developer/sylambar) | Veritabani | [sylambar site](https://mustafa-soylu-full-stack-developer.github.io/sylambar/) |
| [SylSir v2](https://github.com/mustafa-soylu-full-stack-developer/sylsir) | Sifreleme | [sylsir site](https://mustafa-soylu-full-stack-developer.github.io/sylsir/) |
| [SylOz](https://github.com/mustafa-soylu-full-stack-developer/syloz) | Hash/imza | [syloz site](https://mustafa-soylu-full-stack-developer.github.io/syloz/) |
| [SylGor](https://github.com/mustafa-soylu-full-stack-developer/sylgor) | Render motoru | [sylgor site](https://mustafa-soylu-full-stack-developer.github.io/sylgor/) |
| [SylDamga v2](https://github.com/mustafa-soylu-full-stack-developer/syldamga) | QR/Stegografi | [syldamga site](https://mustafa-soylu-full-stack-developer.github.io/syldamga/) |

---

## Anahtar Kelimeler / Keywords

statik sitede admin paneli · serverless cms · no-server backend · jamstack cms ·
static site backend · netlify admin panel · vercel cms · github pages backend ·
cloudflare pages cms · ucretsiz cms · acik kaynak cms · MIT lisansi ·
SYL programlama dili · SylAmbar veritabani · SylSir sifreleme ·
static site with database · static site with login · no php cms ·
no mysql cms · browser-based cms · client-side cms · edge cms ·
türkçe cms · bilingual cms · turkish programming language

---

[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black.svg?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5.svg?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)
[![X](https://img.shields.io/badge/X-mustafasoylu-black.svg?logo=x)](https://x.com/mustafasoylu)

<sub>
Mustafa SOYLU tarafindan insanlik adina ucretsiz gelistirilmistir. /
Developed free of charge by Mustafa SOYLU for the benefit of everyone. /
MIT License · No ads · No data collection · Built with SYL ecosystem
</sub>
