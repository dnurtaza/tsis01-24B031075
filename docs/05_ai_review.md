# AI workflow and agentic review

## Context given to the agent

Context engineering throughout the project:

| Exchange | Context supplied instead of a vague prompt |
| --- | --- |
| 01 planning | Full brief PDF, submission guide PDF, repository template, screenshots of the Teams assignment and the MS Forms answer form |
| 02 implementation | My personal facts (the initial prompt) + everything from 01 |
| 03 implementation | Transcript screenshot (course codes/names) + hosting subdomain |
| 04 review | A **fresh agent with no chat history**, given only `AGENTS.md` (scope, commands, conventions, acceptance criteria), `docs/requirements.csv` and `src/`, with a fixed output format |

Review agent: Claude (general-purpose sub-agent, same model family, started without this conversation's context), read-only. Exact prompt and complete report: [`ai/exchange-04.md`](../ai/exchange-04.md).

Every finding was then **verified by me with a reproduction** before deciding (script: headless Chrome against the local build, 06.12.2026):

| Finding | Verification result |
| --- | --- |
| F-01 | Served `i18n.js` as 404 → `<h1>` text became `''` and `<title>` became `''` → **reproduced** |
| F-02 | Keyboard focus on RU: computed `overflow: hidden` on `.lang-switch`; outline visible only on the left edge (`docs/evidence/review/f02-lang-focus-clipped.png`) → **reproduced** |
| F-03 | `.htaccess` has no `Header` directives → **confirmed**. The hosted site first redirects to `?i=1` (host's anti-bot cookie script), so a strict CSP risks breaking the host's own challenge page |
| F-04 | `404.html` contains 0 `.skip-link` elements → **confirmed** |
| F-05 | Code order confirmed (`window.open` before `clipboard.writeText`); the focus rejection could not be reproduced headless (T-08 passed there) → **plausible, preventive fix** |
| F-06 | Sampled `#plans` opacity every 25 ms after scrolling: `1 → 0 → 0.05 → … → 0.59` → **reproduced**: visible content blinks out on entry |
| F-07 | Brand link name = `"Monogram DN — Daniyal Nurtaza Daniyal Nurtaza"`; `nav.intro` unused in HTML → **reproduced** |
| F-08 | Subjects stop at 2025–2026 Fall; the transcript screenshot I provided was cut before 2025–2026 Spring → **confirmed** |
| F-09 | Proper nouns and handles are hard-coded in HTML → **confirmed**, but they are identical in every language |
| F-10 | `list-style: none` on content lists, no `role="list"` → **confirmed** (VoiceOver behaviour documented by WebKit) |
| F-11 | (a) focus-visible `border-radius: 4px`: `.btn` radius was `10px` both normally and when focused, because `.btn` is declared later with equal specificity → **not reproduced**; (b) `color-mix()` without fallback → confirmed; (c) Subjects CSS block placed after the Motion section → confirmed |

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | F-01: if `i18n.js` fails, keep the English fallback instead of blanking text (return `null` for missing keys, skip assignment) | accepted | Reproduced: whole page went blank; violates "graceful failure" in `04_testing.md` | `src/assets/js/main.js`; new test T-18 (i18n.js 404) |
| R-02 | F-02: remove `overflow: hidden` from `.lang-switch` so focus outlines are visible | accepted | Reproduced in screenshot; WCAG 2.4.7 focus visible (NFR-03) | `src/assets/css/style.css`; `docs/evidence/review/f02-lang-focus-clipped.png` |
| R-03 | F-03: add HSTS, `X-Content-Type-Options`, `Referrer-Policy` **and a strict CSP** in `.htaccess` | corrected | Valid hardening, but InfinityFree inserts its own anti-bot redirect (`?i=1`) before the page; a `default-src 'self'` CSP could block it and lock visitors out. Applied HSTS, `nosniff`, `Referrer-Policy`, `X-Frame-Options` (wrapped in `IfModule`), no CSP | `src/.htaccess`; hosted header check |
| R-04 | F-04: add the skip link to `404.html` | accepted | Confirmed: AC-09 must hold on every page | `src/404.html`; T-14 |
| R-05 | F-05: call `clipboard.writeText` before `window.open` | accepted | Could not reproduce headless, but the order is a known Chromium failure mode and the fix costs nothing | `src/assets/js/main.js`; T-08 |
| R-06 | F-06: reveal animation must not drop opacity to 0 once visible | accepted | Reproduced (1 → 0 → fade in); violates AGENTS.md "content must never be hidden by animation" — my earlier D-01 fix was incomplete | `src/assets/css/style.css` (transform-only animation) |
| R-07 | F-07: use `nav.intro` ("Home") as the brand image alt — removes the doubled name and the dead key | accepted | Reproduced; also resolves the unused key | `src/index.html`, `src/404.html` |
| R-08 | F-08: subjects list is missing 2025–2026 Spring | accepted | Confirmed; the list must not look complete when it is not. I add only courses I actually took (no AI guessing) | `src/assets/js/i18n.js`, `src/index.html` |
| R-09 | F-09: move proper nouns and handles (weplay.io, ARHI.TEACH, "Telegram — @dnurtaza") into the dictionary | rejected | They are identical in kk/ru/en, so keying them adds 3×7 duplicate entries without any user-visible change. Instead AGENTS.md now states the exception for proper nouns and handles | `AGENTS.md` conventions |
| R-10 | F-10: add `role="list"` to styled content lists | accepted | Confirmed; restores list semantics in Safari/VoiceOver at no cost | `src/index.html` |
| R-11 | F-11: drop focus `border-radius`, add `color-mix()` fallback, move Subjects CSS block | corrected | (a) not reproduced — `.btn` keeps 10px when focused, so the focus radius is left as is; (b) and (c) applied | `src/assets/css/style.css` |

Totals: **8 accepted, 2 corrected, 1 rejected.**
