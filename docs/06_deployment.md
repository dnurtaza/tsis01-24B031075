# Deployment and launch

## Hosting platform

| Item | Value |
| --- | --- |
| Platform | InfinityFree (free plan) — Apache with `.htaccess`, File Manager / FTP upload |
| Public URL | https://24b031075.fast-page.org |
| Subdomain | `24b031075.fast-page.org` (free InfinityFree subdomain, no purchased domain) |
| TLS | Automatic SSL for InfinityFree subdomains (the control panel states: "Subdomains have SSL automatically enabled"); HTTP → HTTPS 301 in `.htaccess` |
| Source of truth | GitHub https://github.com/dnurtaza/tsis01-24B031075, release tag `v1.0` |
| Cost | 0 (no paid hosting, domain or AI subscription) |

## Deployment steps

1. InfinityFree account → create hosting account with free subdomain `24b031075.fast-page.org`.
2. Package `src/` contents: `cd src && zip -r ../site-upload.zip .` (includes hidden `.htaccess`).
3. Control panel → Online File Manager → `htdocs/` → delete the default placeholder file → upload `site-upload.zip` → Extract → delete the zip.
4. Open `https://24b031075.fast-page.org` → check in a real browser (see checks below).
5. Release: `git tag -a v1.0 -m "TSIS #01 release" && git push origin v1.0`; the commit SHA of `v1.0` is submitted in the form.

Deployments made: prototype build (≈20:00, before the review) and final build after review fixes (commit `dd56167`, ≈22:50).

## Environment variables and secrets

None. The site is static: no API keys, database credentials or tokens exist. Hosting and GitHub passwords are kept only in the password manager and were never typed into the AI chat or committed. The public repository contains no `.env` or config secrets.

## Domain and HTTPS

- Free subdomain only; DNS is managed by InfinityFree.
- Certificate issued automatically for the subdomain.
- `.htaccess` forces HTTPS (checks `HTTPS` and `X-Forwarded-Proto`) and sets HSTS, `nosniff`, `Referrer-Policy`, `X-Frame-Options` (review R-03).
- All assets are same-origin relative paths; all external links are `https://`.

## Launch checks

Run in a real browser (built-in Chromium browser of the Claude desktop app) against the public URL with [`evidence/automated/hosted_checks.js`](evidence/automated/hosted_checks.js); results in `tests.csv` (hosted tests) and `evidence/deployed/`.

See the hosted test rows in `tests.csv` (T-21 onwards).

## Rollback

The hosted files are a 1:1 copy of `src/` at a tagged commit. To roll back: `git checkout <previous-tag-or-commit> -- src/`, zip `src/`, upload and extract over `htdocs/` (≈3 minutes). GitHub keeps every earlier version.

## Monitoring

- Manual: open the URL in all three languages after each upload; re-run `hosted_checks.js` in the browser console.
- InfinityFree control panel shows daily hits and account status (free plan limits, suspension notices).
- Known host behaviour: first-time visitors may be redirected once to `?i=1` by the host's anti-bot cookie check; automated non-browser clients without JavaScript can be blocked by it.

## Maintenance

| Task | How |
| --- | --- |
| Update text | Edit `src/assets/js/i18n.js` (all three languages in one commit) and the English fallback in `index.html`; run `site_tests.py`; redeploy |
| Add a semester | Add the courses to the dictionary and the `semester-grid` block; keep grades private |
| Keep links working | Re-check external links each semester (weplay.io is still "coming soon") |
| Translation review | Ask a fluent Kazakh speaker to review `I18N.kk` before major updates |
| Dependencies | None to update (no frameworks); test tools only on the developer machine |
