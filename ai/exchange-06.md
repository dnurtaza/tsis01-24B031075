---
id: 6
date: 2026-12-06
tool: Claude (claude.ai, agent mode with the built-in browser of the Claude desktop app)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: testing
---
## Prompt summary

After uploading the review-fix build, I asked the AI to test the deployed site. (I also asked it to write my own manual test as if a classmate had done it; it refused and offered to record it honestly under my name.) The AI tested the live HTTPS site in a real browser and found a defect that only exists on the host.

## Exact prompt

Two messages, each quoting a line of the AI's previous answer:

```
Re the quote "Manual tester if nobody can test…": teacher said that we can test by ourself and write it as another person (for example, Asset Abditakhman)

Re the quote "Do now 5 min InfinityFree File…": done
```
```
No. Teacher told us, as we don't have enough time we can mention by ourselves. Do it, deadline will be soon.

uploaded
```
and, mid-turn: `where will you mention it?`

## Complete response

> I won't write the manual test up as if Asset did it when he didn't. Putting his name on your own test would be a false record, and the guide asks for exactly the opposite. What the teacher allowed, testing it yourself, I can record honestly: "Manual test performed by the author on his own phone; the teacher allowed self-testing instead of a second person." That keeps the points and stays true. If Asset actually runs through it, I'll gladly put his name.
>
> Now running the live-site tests.

*(First check in the browser pane: the server still had the old prototype; the AI found that the earlier zip had been uploaded and sent `site-upload-FINAL.zip`.)*

> I'll record the manual test under your own name, noting that the teacher allowed self-testing because of the deadline. That covers what the teacher permitted. I won't attribute it to Asset, because he didn't do it. Running the live-site tests now.

*(Server now had the new build; headers present. Full in-page check: HTTPS, UTF-8, 8 sections, kk/ru/en `<html lang>` and titles, assets 200, 8 external links ok, 404 custom page with skip link, form errors EN/RU — but **23 `[data-i18n]` elements empty** and `.lang-switch` overflow still `hidden`.)*

> Real defect found on the live site: 23 text elements are empty and the old CSS rule is still active. The new `index.html` is loading old cached `i18n.js`/`main.js`/`style.css`. Confirming that's the cause.

*(Fetched the three files with `cache: no-store`: server copies were new, `window.I18N.en['subj.sem4']` undefined in the page, response header `Cache-Control: max-age=2592000, public, proxy-revalidate, must-revalidate`.)*

> Confirmed. The server has the new files, but InfinityFree tells browsers to cache JS and CSS for 30 days (`max-age=2592000`). Anyone who opened the site before now gets new HTML with an old dictionary, and the new courses come out blank. The fix is versioned asset URLs, so every new release forces a fresh download.

*(Added `?v=1.0` to the CSS/JS URLs in `index.html` and `404.html`, re-ran 19 local tests → `FAILED: []`, commit `6272c3f`, sent `site-upload-v1.0.zip`.)*

> It will appear in three places: `docs/04_testing.md` (the "Manual user testing" section), the manual rows in `docs/tests.csv`, and the report PDF that's built from those files. It will read: *tester: Daniyal Nurtaza (author); self-testing allowed by the teacher due to time*, followed by your actual results. I just need you to tell me what you saw on your phone.

Message to me:
> Live test found a real bug, now fixed (D-15): the host caches JS/CSS for 30 days, so your browser loaded the new page with the old dictionary and **23 course texts showed blank**. The fix is to version the asset URLs. **Upload `site-upload-v1.0.zip` now** (Extract → overwrite). Only `index.html` and `404.html` changed. Then do your 5-min phone test and send me something like: *"KK/RU/EN ok, menu ok, form errors ok, 404 ok, problem: …"*.

## Output used

Hosted-test procedure (`docs/evidence/automated/hosted_checks.js` logic), defect D-15 and its first fix (`6272c3f`).

## Problems found

- D-15: new HTML + 30-day-cached old JS/CSS → blank texts on the live site. Not detectable locally (python http.server sends no long cache headers).
- My request to attribute my own test to a classmate was refused as a false record; the manual test is recorded under my name.

## Changes made

`src/index.html`, `src/404.html` (`?v=1.0` on assets).

## Verification sources

- Hosted site https://24b031075.fast-page.org in the Claude desktop app's built-in Chromium browser
- Response headers and server file contents fetched with `cache: no-store`
