# Design

## Sitemap and wireframes

| Artifact | Source | Rendered |
| --- | --- | --- |
| Sitemap | [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) | `diagrams/sitemap.png` |
| Desktop wireframe (≥ 961 px) | [`diagrams/wireframe-desktop.svg`](diagrams/wireframe-desktop.svg) | `diagrams/wireframe-desktop.png` |
| Mobile wireframe (375 px) | [`diagrams/wireframe-mobile.svg`](diagrams/wireframe-mobile.svg) | `diagrams/wireframe-mobile.png` |

## UML diagrams

| Diagram | Type | Source (editable Mermaid) |
| --- | --- | --- |
| Language switching | Sequence diagram | [`diagrams/sequence-language-switch.mmd`](diagrams/sequence-language-switch.mmd) |
| Static site structure | Component diagram (Mermaid class-diagram notation) | [`diagrams/component.mmd`](diagrams/component.mmd) |

Render: `npx @mermaid-js/mermaid-cli -i docs/diagrams/<name>.mmd -o docs/diagrams/<name>.png`.

## Architecture and page structure

Static client-side site, no build step, no runtime dependencies.

```
src/                      (uploaded 1:1 to InfinityFree htdocs/)
├── .htaccess             HTTPS redirect, UTF-8, ErrorDocument 404, no directory listing
├── index.html            all 8 sections, English fallback text
├── 404.html              trilingual not-found page
└── assets/
    ├── css/style.css     design tokens, light/dark scheme, breakpoints, motion
    ├── js/i18n.js        content dictionary: I18N.kk / .ru / .en
    ├── js/main.js        language controller, menu, reveal animation, form
    └── img/*.svg         self-made monogram images
```

Layers:

| Layer | File | Responsibility |
| --- | --- | --- |
| Structure | `index.html` | Semantic landmarks (`header`, `nav`, `main`, `section`, `footer`), `data-section` and `data-testid` markers, `data-i18n` keys |
| Content | `i18n.js` | Every visible string, alt text, aria-label, validation message, `<title>` and meta description per language |
| Presentation | `style.css` | Layout (flex/grid), responsiveness, colour scheme, focus styles, animation |
| Behaviour | `main.js` | `initialLang`, `applyLang`, `setLang`, `initMenu`, `initReveal`, `initForm` |
| Server config | `.htaccess` | Transport security and error routing on Apache |

## Navigation

- Sticky header on every page: monogram + name (link to `#intro`), section links, language buttons.
- ≤ 960 px: section links collapse into a menu toggled by `button[data-testid="menu"]` (`aria-expanded`, closes on link click or `Esc`). Language buttons stay outside the menu, so they are visible on every screen width.
- Skip link "Skip to main content" is the first focusable element.
- `scroll-padding-top` keeps anchored headings below the sticky header.
- Footer: Privacy and Back-to-top links. 404 page links back to `/`.

## Language switching

Algorithm `initialLang()` (priority order): `?lang=` URL parameter → `localStorage["site-lang"]` → `navigator.language` (`kz` mapped to `kk`) → `en`.

`applyLang(lang)`:
1. `document.documentElement.lang = lang`.
2. For each `[data-i18n]` set `textContent = I18N[lang][key]` (fallback to English key, never empty).
3. For `[data-i18n-alt]` / `[data-i18n-aria]` set `alt` / `aria-label`.
4. Set `document.title` and meta description (`data-title-key` override for 404).
5. Set `aria-pressed` on the three buttons; re-translate visible validation errors.

`setLang(lang)` = `applyLang` + store in `localStorage` (wrapped in `try/catch`) + `history.replaceState` with `?lang=` so a link can be shared in a given language. Sequence diagram: `diagrams/sequence-language-switch.mmd`.

## Storage

| Data | Where | Lifetime |
| --- | --- | --- |
| Site content | Static files in `htdocs/` (source of truth: GitHub repository) | Until redeploy |
| Language preference | Visitor's `localStorage` key `site-lang` | Until the visitor clears it |
| Contact messages | Not stored; composed in memory, copied to clipboard, sent by the visitor in Telegram | None |

No database, cookies or server-side sessions.

## Design decisions and trade-offs

| ID | Decision | Alternatives | Trade-off accepted |
| --- | --- | --- | --- |
| DD-01 | **Static HTML with English fallback text + key-based JS dictionary** for all three languages | (a) three separate HTML files per language; (b) PHP server-side i18n; (c) SPA rendering everything from JSON | + one structure for all languages, consistent terminology, instant switching, works on plain static hosting, still readable without JS. − Search engines index only the English fallback; Kazakh/Russian depend on JavaScript. |
| DD-02 | **Single page with anchored sections** instead of multiple pages | Multi-page site (education.html, projects.html …) | + one place to put language buttons and test markers, fewer HTTP requests, simple navigation on mobile. − Long page; per-section URLs are anchors, not separate pages with their own titles. |
| DD-03 | **Client-side contact form that hands off to Telegram** | PHP `mail()` (disabled on InfinityFree free plan); third-party form service (Formspree etc.) | + no server, no stored personal data, no third-party processor, no secrets. − Visitor needs Telegram and must paste the copied text; message is not delivered automatically. |
| DD-04 | **No frameworks or external assets** (system fonts, self-made SVG, vanilla JS) | Bootstrap/Tailwind, Google Fonts, icon libraries | + 57 KB total, no licensing work, no third-party requests (privacy), no build. − More hand-written CSS; fewer ready-made components. |
| DD-05 | **Reveal animation never hides content by default** (after defect D-01) | Opacity 0 until scrolled into view | + full-page screenshots, print, slow devices and graders see all content. − Animation is a short entrance effect only. |

## Reused components

None. No third-party code, CSS framework, font file, icon set or image is included. Course template files (`README.md`, `AGENTS.md`, docs skeleton) come from the KBTU TSIS #01 template. Test tooling (Playwright, axe-core) is used only on the developer machine and is not shipped; see `LICENSES.md`.
