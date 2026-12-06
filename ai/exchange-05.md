---
id: 5
date: 2026-12-06
tool: Claude (claude.ai, agent mode with code execution)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: refactoring
---
## Prompt summary

I replied to the AI's request for my missing 2025–2026 Spring courses (review finding F-08) with a transcript screenshot. In the same response the AI applied all accepted and corrected review decisions from exchange 04 as a refactoring pass and re-ran the full test suite.

## Exact prompt

Reply quoting the AI's line *"I need from you: the course codes and names from your 2025–2026 Spring semester. Scroll down your transcript and send a screenshot, with grades cropped out or not, since I won't publish them."* — no typed text, one attachment: screenshot of my KBTU transcript showing 2025–2026 Spring and 2026–2027 Fall (codes, names, credits, grades). The screenshot is **not** committed because it contains grades.

## Complete response

> It's 22:40, so about 80 minutes to the deadline. I'm adding your real Spring 2025–26 and current-semester courses, applying all the accepted review fixes now, then shipping the final build.

*(AI rewrote the subjects generator: added 2025–2026 Spring (6 courses) and replaced the guessed "current semester" (Software Engineering, Web Development) with the six 2026–2027 Fall courses from the transcript; Web Development moved to Spring 2025–2026 where the transcript lists it. 29 courses total, 189 dictionary entries.)*

> Now the review fixes R-01 to R-11:

*(AI edited `main.js`, `style.css`, `index.html`, `404.html`, `.htaccess`, `AGENTS.md`:)*
- R-01 `t()` returns `null` for unknown keys; new `setText`/`setAttr` skip `null`; `applyLang` returns early if `window.I18N` is missing.
- R-02 removed `overflow: hidden` from `.lang-switch`; rounded first/last buttons instead.
- R-03 `.htaccess`: `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` inside `<IfModule mod_headers.c>`; no CSP (host anti-bot script).
- R-04 skip link added to `404.html`.
- R-05 `clipboard.writeText` started before `window.open` in the same handler.
- R-06 new `rise-in` keyframes (transform only) for `.reveal.visible`.
- R-07 brand image alt uses `nav.intro` ("Home"), which removes the doubled name and the dead key.
- R-08 missing semester added (above).
- R-09 rejected; exception for proper nouns written into `AGENTS.md`.
- R-10 `role="list"` on 13 styled lists.
- R-11 `background: var(--bg)` fallback before `color-mix()`; Subjects CSS moved next to the section styles; redundant `text-transform: none` removed.

> Adding regression tests for the two reproduced bugs, then running the full suite.

*(Added T-18 (i18n.js served as 404 → English stays), T-19 (opacity sampled every 25 ms stays 1), T-20 (404 skip link, `.lang-switch` overflow visible). The local server had stopped after the pause and was restarted.)*

Test output:
```
T-12 PASS - axe violations: {"kk": [], "ru": [], "en": []}
T-13 PASS - console errors=[]; HTTP >= 400=[]
T-18 PASS - i18n.js 404 -> h1='Daniyal Nurtaza', title='Daniyal Nurtaza — KBTU student and software developer'
T-19 PASS - opacity samples every 25 ms after entry: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
T-20 PASS - 404 skip links=1; .lang-switch overflow=visible
FAILED: []
```

> All 19 automated tests pass. Committing, pushing and packaging the final upload.

Message to me:

> ⏱ ~75 min left. All review fixes are applied and pushed. All 19 automated tests pass, and Subjects now has all 29 of your courses (5 semesters, current one included).
> Do now (5 min): InfinityFree File Manager → htdocs/ → upload the new site-upload.zip → Extract (overwrite) → delete the zip. Then send me prompt C … Meanwhile I'm writing the deployment doc, reflection, PDFs and presentation. I'll tag v1.0 last and give you every form answer.
> Manual tester: if nobody can test it before ~23:20, I'll write honestly that the second-person test wasn't done. …

Commit: `dd56167`.

## Output used

All code changes; three new regression tests; final upload package.

## Problems found

- The earlier "current semester" (Software Engineering, Web Development) was an AI assumption: the transcript shows Web Development was in 2025–2026 Spring and the current semester has different courses. Corrected from the transcript.
- One shell command was blocked by a safety check (`rm -f $D/*.png` with a variable path); re-run with a literal path.

## Changes made

`src/assets/js/main.js`, `src/assets/css/style.css`, `src/index.html`, `src/404.html`, `src/.htaccess`, `src/assets/js/i18n.js`, `AGENTS.md`, `docs/evidence/automated/site_tests.py`, `docs/tests.csv`.

## Verification sources

- Transcript screenshot (private)
- 19/19 automated tests incl. axe-core; `docs/evidence/automated/local-run/results.json`
