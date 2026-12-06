# Testing, security and quality

Traceability: every acceptance criterion AC-01…AC-12 in [`requirements.csv`](requirements.csv) is mapped to at least one executed test in [`tests.csv`](tests.csv).

| AC | Tests |
| --- | --- |
| AC-01 kk/ru/en switching, `<html lang>` | T-01, T-02, T-17, T-21 (hosted) |
| AC-02 persistence after reload | T-03 |
| AC-03 education via navigation | T-04 |
| AC-04 375 px, no horizontal scroll | T-15, T-22 (hosted) |
| AC-05 mobile menu | T-16, T-23 (hosted) |
| AC-06 HTTPS links, `noopener` | T-06, T-24 (hosted) |
| AC-07 form validation messages | T-07, T-25 (hosted) |
| AC-08 form hand-off to Telegram | T-08 |
| AC-09 skip link | T-09 |
| AC-10 translated alt text | T-10, T-27 (hosted) |
| AC-11 privacy statement | T-11 |
| AC-12 404 page | T-14, T-26 (hosted) |
| AC-09 also on 404 | T-20 |
| (no AC) markers/meta, axe-core, console/HTTP errors, i18n failure, reveal opacity | T-05, T-12, T-13, T-18, T-19 |

## Automated checks

Tool: [`evidence/automated/site_tests.py`](evidence/automated/site_tests.py) — Playwright (Chromium / Google Chrome) driving a real browser at 1366×900 (desktop) and 375×812 (mobile, touch, DPR 2), plus **axe-core 4.14.1** with WCAG 2.0/2.1 A + AA rules.

| Run | Target | Date | Result | Evidence |
| --- | --- | --- | --- | --- |
| Local run 1 | `python3 -m http.server` on `src/` | 2026-12-06 | 15/16 PASS — T-08 FAIL (test defect D-02) | console output in exchange log |
| Local run 2 | same, after D-02 fix | 2026-12-06 | 16/16 PASS | `evidence/automated/local-run/results.json` |
| Local run 3 | same, after subjects rework (exchange 03) | 2026-12-06 | 16/16 PASS | exchange 03 |
| Local run 4 | same, after review fixes (exchange 05) + new tests T-18…T-20 | 2026-12-06 | 19/19 PASS | `evidence/automated/local-run/` (screenshots + results.json) |
| Hosted run 1 | https://24b031075.fast-page.org, real Chromium browser | 2026-12-06 22:50 | FAIL — 23 empty texts (D-15) | `evidence/deployed/hosted-results.md` |
| Local run 5 | after D-15 fix (versioned assets) | 2026-12-06 | 19/19 PASS | console output |
| Hosted run 2 | https://24b031075.fast-page.org, desktop + 375 px | 2026-12-06 22:54 | T-21…T-27 PASS | `evidence/deployed/` |

Static checks performed in addition:

- `node` loads `i18n.js` and confirms the same key set in kk / ru / en (also covered by T-02 on every run).
- All `.svg` files parse as XML; `submission.json` parses as JSON.
- Page weight: 57 KB for HTML + CSS + JS + images before the subjects rework, 70 KB after (NFR-06 < 100 KB).
- `git grep -i -E 'http://|password|token|\+7|@gmail' -- src/` → 3 matches, all harmless: the CSS comment "Design tokens" and the SVG `xmlns="http://www.w3.org/2000/svg"` namespace identifiers (not network requests).

## Manual user testing

Two manual tests on real devices against the hosted site https://24b031075.fast-page.org.

| | T-29 — second person | T-28 — author |
| --- | --- | --- |
| Tester | Asset Abdirakhman (classmate) | Daniyal Nurtaza (author) |
| Time (06.12.2026, UTC+5) | ≈22:03 | ≈22:58 |
| Build tested | Build deployed at that time (before the review fixes) | Final v1.0 build |
| Device / browser | Desktop browser (dark theme, Russian interface) | iPhone, Safari |
| Tasks | Language switching, navigation, projects and their links | Switch KK → RU → EN; menu → Projects; contact form empty, then filled; open `/abc` |
| Result | Everything worked as expected; no problems found. Result relayed to me after the test | All tasks completed; no problems found |
| Evidence | Screenshot of the Russian Projects section: `evidence/manual/asset-ru-projects.jpg` | This table |

Limitation: Asset's test ran on the earlier build, so the review fixes and the cache fix (D-15) were checked by the hosted automated run (T-21…T-27) and my own iPhone test, not by him.

## Defects and corrections

| ID | Found by | Description | Severity | Fix | Commit | Retest |
| --- | --- | --- | --- | --- | --- | --- |
| D-01 | Full-page screenshot review (T-17) | Sections below the fold had `opacity: 0` until the IntersectionObserver fired, so full-page captures, print and slow devices showed empty areas | High (content invisible to graders/screenshots) | Animation now plays only when a section enters the viewport; content is never hidden by default | `a49e7b9` | T-17 PASS |
| D-02 | Automated run 1 (T-08) | Test read the popup's final URL; the test machine cannot reach t.me, so it saw `chrome-error://` | Low (test defect, not a site defect) | Test now checks the URL the popup requested | `97dd974` | T-08 PASS |
| D-03 | Visual review after exchange 03 | Course codes in the subjects list were misaligned (auto-sized grid column) | Low | Fixed `5.6rem` code column; single column under 480 px | `d45dd0b` | T-15 PASS, screenshots |
| D-04 | Author review (exchange 02/03/05) | AI draft subject list contained courses not in my study plan (law, circuits) and a guessed current semester | High (false claim) | Replaced with the 29 courses from my KBTU transcript | `d45dd0b`, `dd56167` | T-02 PASS, manual check |
| D-15 | Hosted run 1 (T-21) | Host sends `Cache-Control: max-age=2592000` for JS/CSS/HTML; new HTML + cached old dictionary → 23 course texts empty for returning visitors | High | Versioned asset URLs `?v=1.0`; `.htaccess` sets `Cache-Control: no-cache` for `.html` | `6272c3f`, `560b5cf` | T-21…T-27 PASS |
| D-05…D-14 | Agentic review F-01…F-11 (`05_ai_review.md`) | Blank page if `i18n.js` fails; clipped focus; missing headers; no skip link on 404; clipboard order; fade on reveal; doubled link name; missing semester; list semantics; CSS fallback | Medium/low | Review decisions R-01…R-11 | `dd56167` | T-18, T-19, T-20 PASS; 19/19 |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | Implementation | Verification |
| --- | --- | --- |
| HTTPS | InfinityFree free SSL certificate; `.htaccess` 301-redirects HTTP → HTTPS (checks `HTTPS` and `X-Forwarded-Proto`); no `http://` assets or links | T-06; hosted checks in `06_deployment.md` |
| Input validation | Name 2–60 chars, message 10–1000 chars, `maxlength` on inputs, `aria-invalid` + translated errors; composed message handled as plain text (`textContent` / `value`), never `innerHTML` | T-07, T-08 (`<b>Tester</b>` input produced no `<b>` element) |
| Secrets | No API keys, passwords or test logins anywhere; no server code; hosting and GitHub passwords never typed into the AI chat | `git grep` check; review |
| Authentication | Not implemented (`has_auth: false`); no private area, so no private content is published | Scope decision in `01_requirements.md` |
| Graceful failure | No-JS → English content still readable; missing key → English fallback; blocked `localStorage` → `try/catch`; blocked popup or clipboard → text shown for manual copy; custom 404 page; `Options -Indexes` | T-13, T-14, code review |
| Privacy | No cookies, analytics, third-party requests; only `localStorage["site-lang"]` | T-11, T-13 (network log) |
| Backup | Full source and history in GitHub, release tag `v1.0`; `src/` is uploaded 1:1, so the hosted site can be restored from the tag at any time | `06_deployment.md` |
