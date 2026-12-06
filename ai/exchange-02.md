---
id: 2
date: 2026-12-06
tool: Claude (claude.ai, agent mode with code execution)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: implementation
---
## Prompt summary

Answers to the planning questions with all personal facts for the site. This is the initial prompt from which the first version of the website was generated (also saved in `docs/evidence/initial-prompt.md`).

## Exact prompt

- How much of TSIS #01 have you already done? → **Nothing yet**
- Which vibe-coding platform should generate v1? → **Claude (here) (Recommended)**
- Site content → **ID 24B031075, Faculty: SITE, Major: CSS, Previous school: Gymnasium No. 3 for Gifted Children of Pavlodar, Hobbies: playing guitar, programming, volleyball, basketball, judo. Achievements: Started working as a programmer since 14 years old, Took 3rd place in a Hackaton in 2023. Projects: Projects: weplay.io, https://arhiteach.com/, Smart Campus (from our exercises). Future plans: to buy an apartment after graduation, to work abroad, to have a dream physic, buy my parents a house. Public contacts: dnurtaza (github, telegram and linkedin), @nurtaza_daniyal (instagram, facebook).  Kazakh name: Нұртаза Даниял. What should I mention as subjects and extracurriculars?**
- Which accounts are ready? → **GitHub account**

## Complete response

Text message from the AI:

> Plan for the next ~4 h (I start building the site now):
>
> **You, in parallel, now:**
> 1. **GitHub:** create an **empty public** repo `dnurtaza/tsis01-24B031075` (no README, no .gitignore). Tell me when done and I'll push regular commits under your name (no Claude co-author line).
> 2. **InfinityFree:** sign up at infinityfree.com → create a hosting account with a **free subdomain** (e.g. `daniyal-nurtaza.free.nf` or similar) → in the control panel, issue the **free SSL certificate** for it. SSL can take a while, so it's the critical path. Send me the subdomain. You type the passwords yourself; never send them to me.
> 3. **Manual test partner:** the guide requires testing with ≥1 other person (Asset or anyone). Around 21:30 I'll give you a 5-minute checklist for them.
>
> **Subjects / extracurriculars (my draft, correct me):**
> - *Subjects:* Software Engineering (AI-driven), Web Development, Electrical Circuits lab (NI ELVIS III / Multisim), Political Science, Theory of State and Law, History of State and Law of Foreign Countries, Legal Rhetoric, English, Kazakh. Tell me any first-year courses you finished (Programming Principles, Calculus, Discrete Math, etc.) and I'll add them.
> - *Extracurriculars:* hackathon (3rd place, 2023), volleyball, basketball, judo, guitar, freelance/commercial programming since age 14.
>
> **One integrity note:** the guide says only real tests, real AI exchanges and real checkpoints. So I'll log *this* chat as the AI evidence (Claude is on the form list). Automated tests run for real here in a headless browser. For the teacher checkpoints, I'll write only what you tell me actually happened.
>
> Contact section: GitHub / Telegram / LinkedIn `dnurtaza`, Instagram/Facebook `@nurtaza_daniyal`. I'll skip email unless you give me one to publish.

Generated code (first usable output), saved unchanged in `docs/evidence/first-output/` and committed as `bc8a018`:

| File | Content |
| --- | --- |
| `index.html` | 8 sections with `data-section`, header with `data-testid` language buttons and menu button, skip link, contact form, footer |
| `404.html` | Trilingual not-found page |
| `assets/js/i18n.js` | Dictionary `I18N.kk/ru/en` with all texts, alt texts, aria-labels, validation messages, titles |
| `assets/js/main.js` | `initialLang`, `applyLang`, `setLang`, mobile menu, scroll reveal, form validation and Telegram hand-off |
| `assets/css/style.css` | Design tokens, light/dark, responsive breakpoints, reduced motion |
| `assets/img/avatar.svg`, `favicon.svg` | DN monogram |
| `.htaccess` | HTTPS redirect, UTF-8, ErrorDocument 404, `Options -Indexes` |

The AI also checked the two project URLs before writing their descriptions: weplay.io showed only a "Coming soon" page, arhiteach.com is an online school of architecture/design/3D visualization, so the descriptions were written to match.

## Output used

All generated files were used as version 1 (iteration 1).

## Problems found

- Draft subject list was partly wrong: it was guessed from other chats and included courses that are not in my KBTU study plan (law courses, circuits lab). Corrected in exchange 03.
- Facebook username `nurtaza_daniyal` contains an underscore, which Facebook usernames do not allow, so the link could not be verified → Facebook omitted.
- Enrolment year "2024" was derived from the Student ID prefix `24B`; confirmed as correct by me.
- D-01 (found later by automated screenshots): sections below the fold stayed at opacity 0 until scrolled into view.
- `window.open(..., "noopener")` returns `null`, so popup-blocker detection in the form would always fall back to manual mode; fixed before the first commit.

## Changes made

- Facebook link removed; LinkedIn, Telegram, GitHub, Instagram kept.
- D-01 fixed in `a49e7b9` (animation plays on entry only; content never hidden).
- Subjects replaced in exchange 03.

## Verification sources

- Automated test suite `docs/evidence/automated/site_tests.py` (16 tests) — all PASS after fixes, see `docs/tests.csv`
- https://arhiteach.com/ and https://weplay.io (checked 06.12.2026)
- My own facts (name, school, plans)
