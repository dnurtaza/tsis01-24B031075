# Hosted-site test run — https://24b031075.fast-page.org

Date: 2026-12-06, ≈22:54–22:55 (UTC+5). Browser: built-in Chromium browser pane of the Claude desktop app on my computer.
Script: `docs/evidence/automated/hosted_checks.js` logic, executed in the page (results below are the raw values returned).

## Before fix D-15 (build of 22:47, cached assets)
- 23 `[data-i18n]` elements empty in every language; `.lang-switch` overflow `hidden` (old CSS); `window.I18N.en['subj.sem4']` undefined.
- Server copies were new (`subj.sem4`, `setText`, `rise-in` present) but sent with `Cache-Control: max-age=2592000` → browser kept old JS/CSS.

## After fix D-15 (v1.0 build, uncached URL `/?lang=en&fresh=1`)
- protocol `https:`; charset `UTF-8`; all 8 `data-section` present; 29 courses rendered
- kk/ru/en: `<html lang>` = kk/ru/en; translated titles; 0 empty texts; translated alt texts (Home / Басты бет / Главная)
- assets: style.css?v=1.0, i18n.js?v=1.0, main.js?v=1.0, avatar.svg, favicon.svg → all 200
- 8 external links, all https + noopener; 0 `http:` references
- `/abc` → status 404, custom trilingual page, skip link present
- headers: HSTS `max-age=31536000`, `nosniff`, `strict-origin-when-cross-origin`, `X-Frame-Options: DENY`
- form (EN, empty): "Please enter your name (2–60 characters)." + `aria-invalid=true`; after KK switch: "Атыңызды енгізіңіз (2–60 таңба)."
- language stored in localStorage (`site-lang`)
- `.lang-switch` overflow `visible` (focus outline not clipped)

## Mobile 375 × 812 (emulated, URL `/?lang=kk&fresh=2`)
- scrollWidth/innerWidth: kk 375/375, ru 375/375, en 375/375 (no horizontal scroll)
- language buttons visible; nav hidden → menu click → `display:block`, `aria-expanded=true` → tap Projects → nav hidden, Projects in view
- screenshot: `hosted-mobile-375-projects.jpg`
