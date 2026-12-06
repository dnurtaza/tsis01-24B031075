# Supervision checkpoints

**None of the five checkpoints was held with the teacher.** I did not present requirements, design, prototype, quality or launch evidence to the teacher before submission. The whole project was done on 06.12.2026. Instead of teacher feedback, each stage ended with a self-review against the brief, the submission guide and automated tests. That is recorded below so the process stays traceable, but these are **not** teacher checkpoints.

| # | Checkpoint | Held with teacher? | What I used instead | What changed after it |
| --- | --- | --- | --- | --- |
| 01 | Requirements approval: scope, public/private content, stories, criteria, backlog | No | Self-review of `01_requirements.md`, `requirements.csv` and `02_content_privacy.md` against slides 17–21 of the brief | Facebook removed from contacts (handle not verifiable); grades/GPA classified as omitted; iteration plan split into 1 (core) and 2 (form, persistence, 404, deployment) |
| 02 | Design approval: sitemap, wireframes, UML, architecture, multilingual plan | No | Self-review of `03_design.md` and `docs/diagrams/` | Wireframe SVG fixed (unescaped `&` broke the desktop file); design decision DD-05 added after defect D-01 |
| 03 | Prototype review: first local version, repository structure, risks | No | Automated test runs on the local version (`site_tests.py`, 16 tests) | D-01 fixed (content hidden by animation); D-02 test fixed; subjects replaced with my real courses (D-04) |
| 04 | Quality review: traceability, executed tests, defects, agentic review | No | Agentic review by a separate AI agent (`05_ai_review.md`) + manual tests by a classmate (T-29) and by me on iPhone Safari (T-28) (`04_testing.md`) | See accepted / corrected / rejected findings in `05_ai_review.md` |
| 05 | Launch review: public URL, final evidence, reflection, demonstration | No | Hosted-site test run (`06_deployment.md`) | See `06_deployment.md` |

I am ready to demonstrate the site and explain the code, architecture, AI-assisted decisions, security choices and limitations at the defence.
