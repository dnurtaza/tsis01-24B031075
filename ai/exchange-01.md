---
id: 1
date: 2026-12-06
tool: Claude (claude.ai, agent mode with code execution)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: planning
---
## Prompt summary

Started the task by giving the AI the full assignment context without extra text: the TSIS #01 brief, the submission guide, the repository template and screenshots of the MS Teams assignment and the MS Forms answer form. The AI had to plan the work and identify missing information before generating anything.

## Exact prompt

(The message had no typed text. It consisted only of these attachments, in this order.)

1. Screenshot: MS Teams assignment "TSIS" — due today 11:59 PM, MS Forms mandatory, reference materials list
2. `Lesson 14 - Software Engineering - TSIS 01.pdf`
3. `TSIS #01 Submission Guide 1.pdf`
4. `tsis01-template 1.zip`
5. Screenshot: MS Forms questions 1–5 (Student ID, Full name, Group, Website URL, Repository URL)
6. Screenshot: MS Forms questions 6–7 (Commit SHA of v1.0, Vibe-coding platform)
7. Screenshot: MS Forms questions 8–9 (Vibe-coding project link, Test login)

## Complete response

> Deadline is today at 23:59 (about 4.5 hours from now). I'll check the template first, then lay out a plan.

*(AI extracted and listed the template: README.md, AGENTS.md, LICENSES.md, submission.json, src/, docs/01–08, requirements.csv, tests.csv, diagrams/, evidence/, ai/exchange-01…06.md, submission/.)*

> The template is the standard skeleton (empty docs, CSVs, 6 AI exchange stubs). Before I build anything I need four answers, because the site content has to be truthful and specific to you, and the integrity rules forbid invented tests and checkpoints.

Questions shown to the student (multiple-choice form):

1. **Status** — "How much of TSIS #01 have you already done?" Options: Nothing yet / Site exists (Bolt etc.) / Site + GitHub repo exist / Almost done.
2. **Platform** — "Which vibe-coding platform should generate v1? 'Claude' is an option on the form, and our exchanges here would count as real AI evidence." Options: Claude (here) (Recommended) / Bolt.new.
3. **Content** — "Site content (truthful, only what you're OK publishing): Student ID, KBTU faculty/major, previous high school + city, completed subjects, hobbies, achievements, extracurriculars, projects, future plans, public contact (email/GitHub/Telegram). Include your Kazakh name form if you want it on the site." (free text)
4. **Accounts** — "Which accounts are ready? (I can't create accounts or type passwords for you.)" Options: GitHub account / InfinityFree account / Neither yet.

## Output used

- The four-question requirements elicitation (status, platform, content, accounts).
- The decision to use Claude as the vibe-coding platform and to log this chat as AI evidence.

## Problems found

- The AI cannot create the InfinityFree account, issue SSL or type passwords; these remain manual steps for the student.
- Time constraint (≈4.5 h) means hosting SSL is the critical path.

## Changes made

- Chose "Claude (here)" as the platform; answered all four questions (see exchange 02).

## Verification sources

- `Lesson 14 - Software Engineering - TSIS 01.pdf` (tasks T1–T8, required content, definition of done)
- `TSIS #01 Submission Guide 1.pdf` (repository structure, file formats, automated-check markers, integrity rules)
