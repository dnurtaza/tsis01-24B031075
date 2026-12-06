# Reflection

## What AI did well

- **Planning from the real brief.** Given the brief, the submission guide, the template and the form screenshots, Claude listed exactly what was missing (content, accounts, platform choice) in four questions instead of generating a generic site.
- **A complete first version in one pass.** One answer with my facts produced a working trilingual site that already had the graded markers (`data-testid`, `data-section`), semantic HTML, a dictionary-based language switch, a mobile menu and a validated form.
- **Real verification.** The AI wrote a 19-test Playwright suite with axe-core and ran it in a real browser, so test results in `tests.csv` are measured, not claimed. Full-page screenshots caught a defect (D-01) that reading the code had missed.
- **Agentic review with a clean context.** A fresh agent that had only `AGENTS.md`, `requirements.csv` and `src/` found 11 real issues, including a blank page if `i18n.js` fails to load (F-01) and an incomplete fix of my own earlier defect (F-06).
- **Repetitive work.** Generating 29 courses × 3 languages, diagrams, CSV tables and the PDF build was fast and consistent.

## What AI did badly

- **It filled gaps with guesses.** My subjects were first guessed from unrelated context (law courses, a circuits lab) and later the "current semester" was assumed. Both were false claims until I gave my transcript (D-04). This is the main risk of vibe coding a personal site.
- **It wrote my Kazakh.** The Kazakh text is machine-written; my own Kazakh level is A1–A2, so the translation quality is the weakest part of the site.
- **Incomplete fixes.** The first fix of D-01 still made sections blink to invisible on entry; only the independent review caught it.
- **One review suggestion was wrong and one was unsafe for this host.** The reviewer claimed a focus-radius bug that did not reproduce, and recommended a strict CSP that could block InfinityFree's own anti-bot script. Blindly applying the review would have broken the site for new visitors.
- **Environment assumptions.** Its first T-08 test depended on reaching t.me from the test machine (D-02).

## What I verified manually

- Every biographical fact against my own knowledge and my transcript (grades and GPA kept private).
- Project descriptions against the live sites (arhiteach.com, weplay.io) on 06.12.2026.
- Each of the 11 review findings by reproduction before deciding (`05_ai_review.md`).
- The hosted site over HTTPS in a real browser in all three languages and at 375 px (`06_deployment.md`, hosted rows in `tests.csv`), on my own iPhone in Safari (T-28), and by my classmate Asset Abdirakhman in a desktop browser (T-29, on the earlier build).

## Professional responsibility

I am responsible for everything published under my name, including what the AI wrote. That meant: no invented achievements or courses, no grades, phone, address or documents online, no passwords typed into the AI chat or committed, honest reporting of tests that failed, of the checkpoints that were **not** held with the teacher, and of steps that were not completed. AI saved time on code and documentation, but it does not take responsibility for correctness, privacy or honesty; I do.

## Next improvement

1. Have a fluent Kazakh speaker review every `I18N.kk` string, and fix the wording.
2. Server-render the three language versions (`/kk/`, `/ru/`, `/en/` with `hreflang`) so they work without JavaScript and are indexed by search engines.
3. Add case studies with screenshots for weplay.io, ARHI.TEACH and Smart Campus, describing my exact role.
4. Run the Playwright suite automatically on every push (GitHub Actions) and against the hosted URL after each deployment.
