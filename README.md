# TSIS #01 personal website

Trilingual (Kazakh / Russian / English) personal website built through a documented vibe-coding workflow for the KBTU Software Engineering course (Teacher-Supervised Individual Study #01).

## Student

| | |
| --- | --- |
| Name | Daniyal Nurtaza (Нұртаза Даниял) |
| Student ID | 24B031075 |
| Group | Tue, 16 - 19 |
| Programme | KBTU, School of Information Technology and Engineering — Computer Systems and Software |

## Links

| | |
| --- | --- |
| Website (HTTPS) | see `submission.json` → `site_url` |
| Repository | https://github.com/dnurtaza/tsis01-24b031075 |
| Release | tag `v1.0` |
| Vibe-coding platform | Claude (claude.ai) — no public share link |

## Scope

One static page with eight sections (`intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`), a trilingual 404 page, client-side contact form (Telegram hand-off), no authentication, no database, no cookies or analytics. Requirements: `docs/01_requirements.md`, `docs/requirements.csv`.

## How to run

No build step and no runtime dependencies.

```bash
# local preview
python3 -m http.server 8765 --directory src
# open http://localhost:8765/?lang=kk   (or ru / en)
```

Automated tests (developer machine only):

```bash
pip install playwright && playwright install chromium
npm install axe-core@4            # optional, enables accessibility test T-12
python3 docs/evidence/automated/site_tests.py http://localhost:8765 /tmp/out node_modules/axe-core/axe.min.js
# against the hosted site:
python3 docs/evidence/automated/site_tests.py https://<site_url> /tmp/out-hosted node_modules/axe-core/axe.min.js
```

Deploy: upload the **contents** of `src/` (including the hidden `.htaccess`) to `htdocs/` in the InfinityFree File Manager or via FTP. Details: `docs/06_deployment.md`.

## Repository map

| Path | Content |
| --- | --- |
| `src/` | Website exactly as uploaded to `htdocs/` |
| `src/assets/js/i18n.js` | All texts in kk / ru / en |
| `src/assets/js/main.js` | Language switching, menu, animation, contact form |
| `docs/01_requirements.md` … `08_checkpoints.md` | T1–T8 documentation |
| `docs/requirements.csv`, `docs/tests.csv` | Requirements baseline and traceability / test results |
| `docs/diagrams/` | Mermaid sources (sitemap, sequence, component), wireframes (SVG + PNG) |
| `docs/evidence/` | Initial prompt, first AI output snapshot, test runs, screenshots |
| `ai/exchange-NN.md` | AI exchanges (exact prompts and complete responses) |
| `submission/` | Report PDF, source links, AI evidence PDF, demo info, presentation |
| `AGENTS.md` | Instructions for AI coding agents |
| `LICENSES.md` | Sources and licenses |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
