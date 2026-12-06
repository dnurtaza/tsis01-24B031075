---
id: 7
date: 2026-12-06
tool: Claude (claude.ai, agent mode with the built-in browser of the Claude desktop app)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: debugging
---
## Prompt summary

After uploading the versioned-asset build I confirmed the upload; the AI re-tested the live site, found that the HTML page itself was still served from a 30-day cache, fixed it, and completed the hosted test run on desktop and at 375 px.

## Exact prompt

Quoting the AI's line *"After that, do your phone test and send the results: KK/RU/EN, menu → Projects, the form empty and then filled, and https://24b031075.fast-page.org/abc."*:

```
OK

uploaded
```

## Complete response

*(Navigated to `/?lang=en` and ran the in-page checks: 19 courses, old alt texts, `.lang-switch` overflow `hidden`, no `?v=1.0` link — the prototype page.)*

> The page I navigated to came from the browser cache (it's the prototype). Checking the server copy directly.

*(Fetched `/index.html` with `cache: no-store`: `?v=1.0` present, 29 course codes, `Last-Modified` 17:53:29 GMT, `Cache-Control: max-age=2592000, public, proxy-revalidate`.)*

> The server has the correct v1.0 build. But `index.html` itself is also sent with a 30-day cache, so returning visitors keep getting stale HTML. That's the second half of D-15. I'll add a no-cache rule for HTML to `.htaccess`, then test on a fresh URL.

```apache
  # HTML must be revalidated on every visit; versioned CSS/JS (?v=) may stay cached (D-15)
  <FilesMatch "\.html$">
    Header set Cache-Control "no-cache"
  </FilesMatch>
```
*(Commit `560b5cf`; sent `site-upload-v1.0b.zip`.)*

> Now the full live-site check on an uncached URL, desktop first:

*(Result: `?v=1.0` assets all 200; 29 courses; 8 sections; kk/ru/en `<html lang>`, titles, alt "Басты бет/Главная/Home", 0 empty texts; 0 http refs; 8/8 external links https+noopener; `/abc` 404 custom page with skip link; HSTS, nosniff, Referrer-Policy, X-Frame-Options present; form errors EN → KK translated, aria-invalid=true; `.lang-switch` overflow visible.)*

> Everything passes on desktop. Now 375 px mobile:

*(Viewport 375×812: scrollWidth 375/375 in kk, ru, en; language buttons visible; menu display none → block, aria-expanded=true → tap Projects → none, Projects in view; screenshot saved.)*

> Mobile passes. Saving the evidence and resetting the viewport.

> Live-site tests pass on desktop and mobile. Writing the results into `tests.csv`, the test and deployment docs, and exchange 06.

## Output used

`.htaccess` no-cache rule; hosted test results T-21…T-27; `docs/evidence/deployed/`.

## Problems found

- Navigating the browser to the site initially returned a cached old page — a test-environment trap; checks were repeated on a fresh URL and with `cache: no-store`.
- Whether InfinityFree honours `Header set Cache-Control` for HTML had to be re-checked after the last upload: verified 22:57 — `/` now returns `Cache-Control: no-cache`.

## Changes made

`src/.htaccess` (commit `560b5cf`); `docs/tests.csv`, `docs/04_testing.md`, `docs/06_deployment.md`, `docs/evidence/deployed/hosted-results.md`.

## Verification sources

- Hosted site in a real Chromium browser (desktop and 375×812 emulation)
- `docs/evidence/deployed/hosted-mobile-375-projects.jpg`
