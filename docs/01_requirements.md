# Requirements baseline

Full machine-readable list: [`requirements.csv`](requirements.csv) — 12 FR, 8 NFR, 8 user stories, 12 acceptance criteria, 2 iterations.

## Target audience

| Audience | What they need |
| --- | --- |
| KBTU teachers and graders | Verify education, subjects and the engineering process quickly |
| Recruiters / employers (Kazakhstan and abroad) | Skills, projects, contact links; English version |
| Classmates, school community, family | Read about activities and plans in Kazakh or Russian |
| Mobile visitors | Readable single-column layout on a 375 px phone |

## User goals

1. Read the whole site in the preferred language (kk / ru / en) and switch at any time.
2. Find education (KBTU, SITE, CSS major, previous school) in one click.
3. See real projects and open them safely (HTTPS, new tab).
4. Contact Daniyal without the site exposing a phone number or email address.
5. Understand what the site stores about the visitor.

## Scope

In scope: one public, static, trilingual personal page with sections intro, education, subjects, activities, projects, plans, contact, privacy; a trilingual 404 page; client-side contact form; HTTPS deployment on an InfinityFree free subdomain; automated and manual tests; documentation.

## Constraints

| ID | Constraint |
| --- | --- |
| C-01 | Free hosting only (InfinityFree free subdomain); no purchased host, domain or AI subscription |
| C-02 | InfinityFree free plan: static files + PHP, no outgoing `mail()`, File Manager/FTP upload |
| C-03 | Deadline 06.12.2026 23:59 (UTC+5); individual work |
| C-04 | Grading script checks `data-testid="lang-kk/ru/en"`, `data-testid="menu"`, `data-section`, `<html lang>`, meta tags, alt text, 375 px width, HTTPS |
| C-05 | Public repository: no secrets, test logins or private data in history |

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| R-01 | Free SSL on InfinityFree not issued before deadline | Medium | High | Start hosting setup first; `.htaccess` forces HTTPS only once the certificate exists |
| R-02 | Weak or wrong Kazakh translation | Medium | Medium | Native-speaker review by the author; one dictionary file for all strings |
| R-03 | AI-generated text contains invented claims | Medium | High | Every claim checked against facts supplied by the author; unknown details removed |
| R-04 | Oversharing personal data | Low | High | Public/private/omitted classification in `02_content_privacy.md` |
| R-05 | Linked external site changes or goes offline | Medium | Low | Links reviewed at launch; descriptions state current status (weplay.io = "coming soon") |
| R-06 | Free hosting downtime / suspension | Low | Medium | Source and release tag kept in GitHub; re-upload in minutes |

## Exclusions

- No authentication, admin panel or database (`has_auth: false`).
- No private photos, phone number, home address, grades, documents.
- No analytics, cookies, third-party fonts or scripts.
- No server-side email sending (blocked on the free plan).
- No blog or CMS.

## Backlog and iterations

| Rank | Item | Requirements | Priority | Iteration | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Page skeleton with 8 marked sections and semantic landmarks | FR-02…FR-08, FR-10, NFR-03 | high | 1 | Done |
| 2 | kk/ru/en dictionary and language switcher with `<html lang>` | FR-01, NFR-07, NFR-08 | high | 1 | Done |
| 3 | Responsive layout + mobile menu (375 px) | NFR-01, NFR-02 | high | 1 | Done |
| 4 | Accessibility: skip link, alt text, labels, focus, reduced motion | NFR-03 | high | 1 | Done |
| 5 | Privacy statement, no trackers | FR-10, NFR-04 | high | 1 | Done |
| 6 | Contact form with trilingual validation and Telegram hand-off | FR-09 | medium | 2 | Done |
| 7 | Language persistence (`localStorage`, `?lang=`) | FR-11 | medium | 2 | Done |
| 8 | 404 page, `.htaccess` HTTPS redirect, UTF-8 | FR-12, NFR-05 | low/high | 2 | Done |
| 9 | Fix D-01 (sections hidden until scrolled) found by automated screenshots | NFR-01 | high | 2 | Done |
| 10 | Deploy to InfinityFree over HTTPS and re-run tests on the hosted URL | NFR-05 | high | 2 | See `06_deployment.md` |

**Iteration 1** — first AI-generated version (commit `bc8a018`), accepted scope: items 1–5. The generator also produced drafts of items 6–8 in the same output; they were not counted as done in iteration 1.
**Iteration 2** — verification and correction: automated test suite (16 tests); items 6–8 accepted only after T-03, T-07, T-08 and T-14 passed; defect D-01 fix (`a49e7b9`); test-harness fix D-02; documentation; deployment.

What changed after supervision checkpoints is recorded in [`08_checkpoints.md`](08_checkpoints.md).
