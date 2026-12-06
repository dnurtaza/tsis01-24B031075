# Content, privacy and ethics

## Content inventory (kk, ru, en)

All strings are stored in `src/assets/js/i18n.js` (≈110 keys × 3 languages). Every key exists in all three languages — verified by test T-02.

| Block (`data-section`) | Content items | kk | ru | en | Source / owner |
| --- | --- | --- | --- | --- | --- |
| intro | Name, role, introduction, 2 buttons | ✔ | ✔ | ✔ | Text: Daniyal Nurtaza (facts), wording drafted with Claude and reviewed by the author |
| education | KBTU, SITE, CSS major, period; Gymnasium No. 3 (Pavlodar) | ✔ | ✔ | ✔ | Author |
| subjects | 17 courses grouped by semester (KBTU code, name, one-line description) + 2 current courses | ✔ | ✔ | ✔ | Author's KBTU study plan; the transcript screenshot was used privately and is **not** committed because it contains grades and GPA |
| activities | Hobbies (guitar, programming); achievements (programmer since 14, 3rd place hackathon 2023); sports (volleyball, basketball, judo, hackathons) | ✔ | ✔ | ✔ | Author |
| projects | weplay.io, ARHI.TEACH, Smart Campus, this site | ✔ | ✔ | ✔ | Author; ARHI.TEACH description checked against arhiteach.com on 06.12.2026 |
| plans | 5 plans | ✔ | ✔ | ✔ | Author |
| contact | 4 profile links, form labels, hint, 2 validation messages, 2 status messages | ✔ | ✔ | ✔ | Author's public handles |
| privacy | Privacy statement | ✔ | ✔ | ✔ | Author |
| metadata | `<title>`, meta description, aria-labels, alt texts, 404 texts | ✔ | ✔ | ✔ | Author |

Non-text assets:

| Asset | Source | Owner | License |
| --- | --- | --- | --- |
| `assets/img/avatar.svg` (DN monogram) | Created for this project | Daniyal Nurtaza | Project license (see `LICENSES.md`) |
| `assets/img/favicon.svg` | Created for this project | Daniyal Nurtaza | Project license |
| Fonts | System font stack, no files shipped | OS vendors | Not redistributed |
| Icons | None used | — | — |

No photographs of the author or of other people are published. No certificates are published.

## Public / private / omitted

| Personal detail | Class | Reason |
| --- | --- | --- |
| Full name (Daniyal Nurtaza / Нұртаза Даниял) | Public | Needed for a personal site |
| University, school, major, enrolment year (2024) | Public | Required content |
| Previous high school name and city | Public | Required content; no class/graduation details |
| Courses studied (codes and names) | Public | Required content |
| Grades, credits, GPA | Omitted | Course rule; transcript not committed |
| Hobbies, sports, achievements | Public | Required content |
| Projects and public URLs | Public | Already public sites |
| Telegram, GitHub, LinkedIn, Instagram handles | Public | Author chose them as public contact |
| Future plans | Public | Author chose to share |
| Student ID | Private | Appears only in the repository name and submission form required by the course, not on the website |
| Email address | Omitted | Telegram used instead; form does not need an email |
| Phone number, home address, date of birth | Omitted | Course rule and privacy |
| Grades, transcripts, ID documents, certificates | Omitted | Course rule |
| Personal photos | Omitted | No authenticated area exists; a monogram is used instead |
| Facebook profile | Omitted | Handle could not be verified as a valid link before launch |
| Employer / client names beyond public project URLs | Omitted | Not needed; avoids unverifiable claims |

## Permissions

- No information or photographs about other people are published, so no third-party permission was required.
- Smart Campus is a team practice project; the site describes it as course team work and links only to the author's own GitHub profile, not to a teammate's account.
- ARHI.TEACH and weplay.io are linked by their public URLs; no logos or screenshots of them are reproduced.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | Example | Control | Residual |
| --- | --- | --- | --- |
| Oversharing | Publishing phone, address, school class, photos | Classification table above; privacy section on site; repository check before tagging (`git grep` for phone/email patterns) | Low |
| Copyright | Copying images, fonts, icon packs, page designs | Only self-made SVGs; system fonts; no third-party code; design references (karpathy.ai etc.) used for ideas only | Low |
| False claims | AI inventing achievements, job titles or project roles | Every statement traced to the author's own answers; generator was given only those facts; weplay.io described honestly as "coming soon" | Low–medium: author must keep content current |
| Bias in generated text | Over-promotional wording, gendered or stereotyped phrasing, translation tone differences between languages | Neutral, factual wording; same structure in all three languages; author reviews kk and ru texts | Medium until author's native review is complete |
| Account security | Hosting/GitHub credentials leaked in repo or AI chat | Passwords never typed into the AI chat or committed; 2FA recommended on GitHub; InfinityFree password only in the password manager; repository has no `.env` or config secrets | Low |

## Contact method

Contact is via public profile links (Telegram `@dnurtaza`, GitHub, LinkedIn, Instagram) and a client-side form. The form validates name and message in the browser, composes plain text, copies it to the clipboard and opens `https://t.me/dnurtaza`. No data is sent to any server owned by the site, no email address or phone number is exposed, and nothing is stored.
