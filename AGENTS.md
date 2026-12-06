# Agent instructions

Instructions for any AI coding agent (Claude, Cursor, Copilot, etc.) working in this repository.

## Scope

- Static trilingual personal website in `src/` for Daniyal Nurtaza (KBTU, TSIS #01).
- Allowed: HTML, CSS, vanilla JavaScript, Apache `.htaccess`. No frameworks, build tools, external fonts, CDNs, analytics or trackers.
- Out of scope: authentication, databases, server-side email, storing visitor data.
- Never invent biographical facts. Only use facts present in `src/assets/js/i18n.js` or given explicitly by the author. If a fact is missing, ask; do not fill gaps.

## Commands

```bash
python3 -m http.server 8765 --directory src                       # local preview
python3 docs/evidence/automated/site_tests.py http://localhost:8765 /tmp/out [axe.min.js] [chrome-path]   # 16 browser tests
npx @mermaid-js/mermaid-cli -i docs/diagrams/<name>.mmd -o docs/diagrams/<name>.png      # render diagrams
git tag v1.0 && git push origin v1.0                              # release (only once, at submission)
```

## Conventions

- **Texts:** every user-visible string, `alt`, `aria-label`, validation message, `<title>` and meta description is a key in `I18N.kk`, `I18N.ru` and `I18N.en` (`src/assets/js/i18n.js`). Add the key to all three languages in the same commit. HTML holds the English text as a no-JS fallback and the key in `data-i18n`, `data-i18n-alt` or `data-i18n-aria`. Exception: proper nouns and handles that are identical in every language (weplay.io, ARHI.TEACH, "Telegram — @dnurtaza") stay in the HTML.
- **Required markers (graded by script, do not rename):** `data-testid="lang-kk|lang-ru|lang-en"` on every page; `data-testid="menu"` on the mobile menu button; `data-section` = `intro, education, subjects, activities, projects, plans, contact, privacy`.
- **HTML:** `<meta charset="utf-8">`, viewport meta, meaningful `<title>`, semantic landmarks, one `h1`, every `img` has `alt`.
- **CSS:** design tokens in `:root`; mobile must work at 375 px without horizontal scrolling; respect `prefers-reduced-motion`; content must never be hidden by animation.
- **JS:** no `innerHTML` with user input; wrap `localStorage` in `try/catch`; no global variables except `window.I18N`.
- **Links:** external links `https://` only, `target="_blank" rel="noopener noreferrer"`, plus the translated "(opens in a new tab)" hint.
- **Security/privacy:** no secrets, passwords, test logins, phone numbers, addresses, grades or documents in the repository or its history.
- **Commits:** small, meaningful, imperative mood ("Fix …", "Add …"); author is the student.

## Acceptance criteria

The change is done only when all of these hold (full list: `docs/requirements.csv`, tests: `docs/tests.csv`):

- AC-01 Selecting KK / RU / EN translates every text, title and alt text and sets `<html lang>`.
- AC-02 Language survives reload.
- AC-03 Education reachable from navigation with KBTU, SITE, major, previous school.
- AC-04 No horizontal scrolling at 375 px in any language.
- AC-05 Mobile menu opens, closes after choosing a section; language buttons stay visible.
- AC-06 External links use HTTPS and `rel=noopener`.
- AC-07 Form errors appear in the current language with `aria-invalid`.
- AC-08 Valid form composes plain text and opens `https://t.me/dnurtaza`.
- AC-09 First Tab focuses a visible skip link.
- AC-10 Every image has translated, non-empty alt text.
- AC-11 Privacy section explains storage in every language.
- AC-12 Unknown URLs show the trilingual 404 page.
- `site_tests.py` reports `FAILED: []` and axe-core reports 0 WCAG 2.1 AA violations.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
