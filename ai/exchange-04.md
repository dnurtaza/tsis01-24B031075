---
id: 4
date: 2026-12-06
tool: Claude (claude.ai, agent mode) + independent Claude sub-agent (no chat context)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: review
---
## Prompt summary

Agentic code review: a fresh agent that had not seen the conversation reviewed the code against the requirements, security, accessibility and maintainability; then the main agent verified every finding and proposed accept / correct / reject.

## Exact prompt

```
Act as a reviewer: start a fresh agent that hasn't seen this chat, give it AGENTS.md, docs/requirements.csv and src/, and have it review the code against the requirements, security, accessibility and maintainability with numbered findings (file, severity). Then verify every finding yourself and propose accept / correct / reject for each.
```

Prompt the main agent then gave to the fresh review agent (verbatim):

```
You are an independent code reviewer. You have not seen how this project was built. Review a small static personal website (university assignment, KBTU Software Engineering TSIS #01).

Files to read (all on this machine, read them fully):
- /home/claude/tsis01-24B031075/AGENTS.md  — project scope, conventions and acceptance criteria
- /home/claude/tsis01-24B031075/docs/requirements.csv — functional/non-functional requirements, user stories, acceptance criteria (FR-xx, NFR-xx, US-xx, AC-xx)
- /home/claude/tsis01-24B031075/src/ — the website: index.html, 404.html, .htaccess, assets/css/style.css, assets/js/i18n.js, assets/js/main.js, assets/img/*.svg

Do NOT modify any file. Read-only review.

Review the code against:
1. The requirements and acceptance criteria in requirements.csv and AGENTS.md (is each one actually implemented? any gaps or contradictions?)
2. Security (HTTPS, input handling, XSS, external links, .htaccess, secrets, privacy leaks)
3. Accessibility (WCAG 2.1 AA: semantics, labels, focus, keyboard use, contrast, language attributes, motion)
4. Maintainability (structure, duplication, dead code, naming, separation of content and presentation)

Be skeptical and concrete. Only report issues you can point to in the code; do not pad the list. Include real problems even if minor, and say so when something is fine.

Output format — a numbered list of findings, each with:
- ID: F-01, F-02, ...
- File and line number(s)
- Category: requirements / security / accessibility / maintainability
- Severity: high / medium / low
- Finding: what is wrong and why (cite the requirement ID if relevant)
- Suggested fix: specific change

Then a short final section "Things checked and found OK". Keep the whole report under 900 words.
```

## Complete response

### Report of the review agent (verbatim)

## Code review: TSIS #01 personal site (`/home/claude/tsis01-24B031075/src`)

I found no high-severity issues: 3 are medium and 8 are low. I changed no files. Checks run: key parity across kk/ru/en with a Node script, WCAG contrast ratios, and greps for `innerHTML`, `eval` and `http://`.

1. **F-01** — `assets/js/main.js` 65–70, 98–112 — maintainability — **medium**
   - **Finding:** `t()` returns `""` when a key or the whole dictionary is missing. If `i18n.js` fails to load (404, blocked, syntax error), `dict = {}` and `applyLang` blanks every `[data-i18n]` element and `document.title`. That wipes the English fallback, which contradicts the "fails gracefully" claim in the header comment (lines 2–4).
   - **Suggested fix:** Return `null` when the key is missing and skip the assignment in that case. Return early from `applyLang` when `window.I18N` is undefined.

2. **F-02** — `assets/css/style.css` 57 and 93 — accessibility — **medium**
   - **Finding:** `.lang-switch { overflow: hidden }` clips the `:focus-visible` outline (3px with a 3px offset) of the KK/RU/EN buttons. The top and bottom edges are fully cut off, so keyboard focus on the language buttons is barely visible (NFR-03, WCAG 2.4.7).
   - **Suggested fix:** Remove `overflow: hidden` and round the first and last buttons instead. Alternatively, use `.lang-btn:focus-visible { outline-offset: -3px; }`.

3. **F-03** — `.htaccess` 7–11 — security — **medium**
   - **Finding:** The file redirects to HTTPS but sends no `Strict-Transport-Security` header, so the first request and any downgraded request can still use HTTP (NFR-05: "served only over HTTPS"). There are also no `X-Content-Type-Options`, `Referrer-Policy`, CSP or `frame-ancestors` headers.
   - **Suggested fix:** Inside `<IfModule mod_headers.c>`, add:
     - `Header always set Strict-Transport-Security "max-age=31536000"`
     - `X-Content-Type-Options nosniff`
     - `Referrer-Policy strict-origin-when-cross-origin`
     - `Content-Security-Policy "default-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'none'"`

4. **F-04** — `404.html` 14–15 — accessibility / requirements — **low**
   - **Finding:** The 404 page has no skip link, although `<main id="main">` exists. NFR-03 and AC-09 ("Given the page is loaded…") are only met on `index.html`.
   - **Suggested fix:** Copy line 16 of `index.html` into `404.html`.

5. **F-05** — `main.js` 226–229 — requirements — **low**
   - **Finding:** `window.open()` runs before `navigator.clipboard.writeText()`. When the new tab takes focus, Chromium can reject the write with "Document is not focused". The site then silently falls back to manual copy, so the "copies it" promise in AC-08/FR-09 is unreliable. Separately, `window.open` does not apply noreferrer, unlike the links (AGENTS.md line 28).
   - **Suggested fix:** Call `writeText` first, synchronously in the same handler, then `window.open`.

6. **F-06** — `style.css` 251 — accessibility — **low**
   - **Finding:** A `.reveal` section is fully visible until it intersects the viewport. Adding `.visible` then starts `float-in` with `both` fill, so the section jumps to `opacity: 0` and fades back in. Content is briefly hidden after being shown, which breaks AGENTS.md line 26 ("content must never be hidden by animation") and contradicts the comment on lines 249–250.
   - **Suggested fix:** Animate only `transform` (no opacity), or use the standard pattern of hiding before JS reveals while keeping the no-JS fallback.

7. **F-07** — `index.html` 21–22; `i18n.js` 18 — accessibility / maintainability — **low**
   - **Finding:** The brand link's accessible name is "Monogram DN — Daniyal Nurtaza Daniyal Nurtaza" (alt plus visible text, so the name is read twice).
   - The no-JS fallback alt is `"DN"`, while `404.html` line 18 uses the full text.
   - The key `nav.intro` is defined in all three languages but never used (dead key). The Home and Privacy sections are absent from the main nav (NFR-02).
   - **Suggested fix:** Use `data-i18n-alt="nav.intro"` (alt "Home") on the brand image, which keeps the alt non-empty and removes the duplicate name. Optionally add Privacy to the nav.

8. **F-08** — `index.html` 114–126 — requirements — **low**
   - **Finding:** The Subjects timeline jumps from "2025–2026 · Fall" to "2026–2027 · Current". The 2025–2026 Spring semester is missing (FR-04 portfolio completeness).
   - **Suggested fix:** Add that semester's courses, using facts from the author only, or state that the list is a selection.

9. **F-09** — `index.html` 174, 179, 218–221 — maintainability — **low**
   - **Finding:** Some visible strings bypass the dictionary: "weplay.io", "ARHI.TEACH", and "Telegram — @dnurtaza" and the other link labels. AGENTS.md line 23 says *every* user-visible string is a key. These are proper nouns, so the impact is nil, but the rule is violated as written.
   - **Suggested fix:** Either key them or document a "proper nouns / handles" exception in AGENTS.md.

10. **F-10** — `style.css` 177, 186, 198, 205, 218, 262 — accessibility — **low**
    - **Finding:** `list-style: none` on content lists makes Safari/VoiceOver drop list semantics (item counts are not announced).
    - **Suggested fix:** Add `role="list"` to those `<ul>`/`<ol>` elements in the HTML.

11. **F-11** — `style.css` 57, 74 — maintainability — **low**
    - **Finding:** The global `:focus-visible` sets `border-radius: 4px`, which changes the shape of focused `.btn` and `.link-list a` elements (normally 10px). The header uses `color-mix()` with no fallback, so older Safari (before 16.2) renders a transparent sticky header over text. The Subjects CSS block is appended after the Motion section, and `text-transform: none` on line 261 is redundant.
    - **Suggested fix:**
      - Drop `border-radius` from the focus rule.
      - Add `background: var(--bg);` before the `color-mix` line.
      - Move the Subjects block next to the other section styles.

## Things checked and found OK
- **XSS / input handling:** no `innerHTML`, `eval` or `document.write`. The composed form text goes only through `textContent` and textarea `.value`. `?lang=` is whitelisted against `SUPPORTED`.
- **localStorage:** every access is wrapped in `try/catch`. The only global is `window.I18N`, because `main.js` is wrapped in an IIFE.
- **Dictionary:** kk, ru and en have identical key sets. Every `data-i18n`, `data-i18n-alt` and `data-i18n-aria` key used in either HTML file exists. `<title>`, the meta description, alt, `aria-label`, and errors already on screen are re-translated on a language switch. `<html lang>` is updated (AC-01, AC-10, NFR-08).
- **External links:** all use `https://`, `target="_blank" rel="noopener noreferrer"` and the translated sr-only hint (AC-06). There are no `http://` assets, CDNs, fonts or trackers.
- **Weight:** the site totals 68.7 KB uncompressed (NFR-06).
- **Form (AC-07):** `aria-invalid`, `aria-describedby`, polite live errors, focus moves to the first invalid field, and errors are re-translated on a language switch.
- **Contrast (light):** accent on background is 5.24:1, accent on the alternate background 4.76:1, white on accent 5.47:1, error 6.57:1, muted text 5.97:1.
- **Contrast (dark):** all checked pairs are at least 6.6:1.
- **Input focus:** the border changes to the accent colour.
- **Reduced motion:** respected in both CSS and JS.
- **Skip link** on `index.html` appears on focus. **Mobile menu** has `aria-expanded`/`aria-controls`, closes on link click and Escape, and the language buttons stay outside it (AC-05). Hiding the brand name at 420 px and below keeps the 375 px header within width.
- **.htaccess:** the HTTPS redirect handles the proxy's `X-Forwarded-Proto` without looping. `Options -Indexes` and `ErrorDocument` are present. `404.html` correctly uses root-absolute asset paths.
- **Privacy text:** states no cookies or analytics and localStorage-only storage in all three languages (AC-11). No phone numbers, emails, addresses or secrets were found in `src/` or the repo docs.

### Verification by the main agent and proposed decisions

The main agent reproduced each finding in headless Chrome against the local build (results and the full decision table: `docs/05_ai_review.md`):

- F-01 reproduced (i18n.js served as 404 → empty `<h1>` and title).
- F-02 reproduced (screenshot `docs/evidence/review/f02-lang-focus-clipped.png`).
- F-03 confirmed; strict CSP judged risky because InfinityFree inserts its own anti-bot redirect (`?i=1`).
- F-04 confirmed (0 skip links on 404).
- F-05 not reproducible headless; plausible.
- F-06 reproduced (opacity sampled 1 → 0 → 0.05 … 0.59 within 275 ms).
- F-07 reproduced (doubled accessible name).
- F-08 confirmed (my transcript screenshot was cut before 2025–2026 Spring).
- F-09 confirmed but no user-visible effect.
- F-10 confirmed.
- F-11: the radius part was not reproduced (`.btn` stays 10px when focused, because `.btn` is declared later with equal specificity); the `color-mix()` fallback and CSS ordering parts were confirmed.

Proposed: **accept** F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-10. **Correct** F-03 (security headers yes, strict CSP no) and F-11 (apply only the reproduced parts). **Reject** F-09 (proper nouns identical in all languages; document the exception in AGENTS.md instead). F-08 needs my real 2025–2026 Spring course list, with no guessing.

## Output used

The finding list and the decision table (8 accepted, 2 corrected, 1 rejected) → applied in exchange 05 (refactoring).

## Problems found

- One claim of the reviewer (F-11 focus radius) was wrong when tested; one fix (strict CSP) was unsafe for this host. Both show why findings must be verified, not applied blindly.
- My earlier D-01 fix was incomplete (F-06).

## Changes made

Decisions recorded in `docs/05_ai_review.md`; code changes follow in exchange 05.

## Verification sources

- Reproduction script output (headless Chrome, local build, 06.12.2026)
- `docs/evidence/review/f02-lang-focus-clipped.png`
- WCAG 2.1 SC 2.4.7 Focus Visible; MDN `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`
