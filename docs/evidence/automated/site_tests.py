"""
Automated browser tests for the TSIS #01 site.

Usage:
    python3 site_tests.py <base-url> <output-dir> [path/to/axe.min.js]

Example (local):  python3 -m http.server 8765 --directory src
                  python3 site_tests.py http://localhost:8765 out
Example (hosted): python3 site_tests.py https://<subdomain> out-hosted

Requires: pip install playwright && playwright install chromium
Each test id matches docs/tests.csv. Results are written to <output-dir>/results.json.
"""
import json
import sys
from datetime import date

from playwright.sync_api import sync_playwright

BASE, OUT = sys.argv[1].rstrip("/"), sys.argv[2]
AXE = sys.argv[3] if len(sys.argv) > 3 else None
CHROME = None  # set to a browser path if Playwright's bundled Chromium is unavailable
if len(sys.argv) > 4:
    CHROME = sys.argv[4]

SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
results = []


def record(test_id, ok, actual, evidence=""):
    results.append({"test_id": test_id, "result": "PASS" if ok else "FAIL",
                    "actual": actual, "evidence": evidence, "date": str(date.today())})
    print(test_id, "PASS" if ok else "FAIL", "-", actual)


with sync_playwright() as p:
    kw = {"args": ["--no-sandbox"]}
    if CHROME:
        kw["executable_path"] = CHROME
    browser = p.chromium.launch(**kw)

    # ---------- Desktop ----------
    ctx = browser.new_context(viewport={"width": 1366, "height": 900})
    page = ctx.new_page()
    errors, bad = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    page.goto(BASE + "/")
    page.wait_for_load_state("networkidle")

    # T-01 / AC-01: Kazakh switch
    page.click('[data-testid="lang-kk"]')
    lang = page.get_attribute("html", "lang")
    title = page.title()
    record("T-01", lang == "kk" and "Даниял" in title,
           f"html lang={lang}; title={title}", f"{OUT}/desktop-kk.png")
    page.screenshot(path=f"{OUT}/desktop-kk.png", full_page=True)

    # T-02 / AC-01: Russian + English switch, all dictionary keys present, no empty strings
    texts = {}
    for L in ["ru", "en"]:
        page.click(f'[data-testid="lang-{L}"]')
        texts[L] = (page.get_attribute("html", "lang"), page.title())
        page.screenshot(path=f"{OUT}/desktop-{L}.png", full_page=True)
    missing = page.evaluate("""() => {
        const keys = [...document.querySelectorAll('[data-i18n],[data-i18n-alt],[data-i18n-aria]')]
          .map(e => e.dataset.i18n || e.dataset.i18nAlt || e.dataset.i18nAria);
        const out = {};
        for (const L of ['kk','ru','en']) out[L] = keys.filter(k => !(k in I18N[L]) || !I18N[L][k].trim());
        return out; }""")
    ok = texts["ru"][0] == "ru" and texts["en"][0] == "en" and not any(missing.values())
    record("T-02", ok, f"{texts}; missing keys={missing}", f"{OUT}/desktop-ru.png")

    # T-03 / AC-02: persistence after reload
    page.click('[data-testid="lang-ru"]')
    page.reload()
    page.wait_for_load_state("networkidle")
    lang = page.get_attribute("html", "lang")
    record("T-03", lang == "ru", f"after reload html lang={lang}; url={page.url}")

    # T-04 / AC-03: education via navigation
    page.click('[data-testid="lang-en"]')
    page.click('#main-nav a[href="#education"]')
    page.wait_for_timeout(600)
    edu = page.inner_text('[data-section="education"]')
    ok = all(s in edu for s in ["KBTU", "SITE", "Computer Systems and Software", "Gymnasium No. 3"])
    inview = page.evaluate("() => { const r = document.getElementById('education').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; }")
    record("T-04", ok and inview, f"education text found={ok}; section in viewport={inview}")

    # T-05: all required data-section markers + meta tags
    miss = [s for s in SECTIONS if page.locator(f'[data-section="{s}"]').count() == 0]
    charset = page.locator("meta[charset]").get_attribute("charset")
    vp = page.locator('meta[name="viewport"]').count()
    record("T-05", not miss and charset.lower() == "utf-8" and vp == 1,
           f"missing sections={miss}; charset={charset}; viewport tags={vp}")

    # T-06 / AC-06: external links use HTTPS and open in a new tab safely
    links = page.eval_on_selector_all('a[target="_blank"]',
                                      "els => els.map(e => [e.href, e.rel])")
    bad_links = [l for l in links if not l[0].startswith("https://") or "noopener" not in l[1]]
    http_assets = page.eval_on_selector_all("[src],[href]",
        "els => els.map(e => e.getAttribute('src') || e.getAttribute('href')).filter(u => u.startsWith('http:'))")
    record("T-06", not bad_links and not http_assets,
           f"{len(links)} external links; non-https or missing noopener={bad_links}; http assets={http_assets}")

    # T-07 / AC-07: validation messages in current language, re-translated on switch
    page.click('#contact-form button[type="submit"]')
    en_err = page.text_content("#cf-name-err")
    page.click('[data-testid="lang-kk"]')
    kk_err = page.text_content("#cf-name-err")
    page.fill("#cf-name", "A")
    page.fill("#cf-message", "short")
    page.click('#contact-form button[type="submit"]')
    msg_err = page.text_content("#cf-message-err")
    invalid = page.get_attribute("#cf-name", "aria-invalid")
    ok = bool(en_err) and bool(kk_err) and en_err != kk_err and bool(msg_err) and invalid == "true"
    record("T-07", ok, f"en='{en_err}'; kk='{kk_err}'; message err='{msg_err}'; aria-invalid={invalid}")

    # T-08 / AC-08: valid submit composes text-only message and opens Telegram
    page.click('[data-testid="lang-en"]')
    ctx.grant_permissions(["clipboard-read", "clipboard-write"], origin=BASE)
    page.fill("#cf-name", "<b>Tester</b>")
    page.fill("#cf-message", "Hello, this is an automated test message.")
    # The requested URL is checked (not the final one) so the test does not
    # depend on t.me being reachable from the test machine.
    requested = []
    ctx.on("request", lambda r: requested.append(r.url) if "t.me" in r.url else None)
    with ctx.expect_page(timeout=5000) as popup_info:
        page.click('#contact-form button[type="submit"]')
    popup = popup_info.value
    page.wait_for_timeout(1500)
    popup_url = requested[0] if requested else popup.url
    popup.close()
    page.wait_for_timeout(500)
    status = page.text_content("#form-status")
    injected = page.locator("#contact-form b").count()
    ok = "t.me/dnurtaza" in popup_url and bool(status) and injected == 0
    record("T-08", ok, f"popup={popup_url}; status='{status}'; injected <b> elements={injected}")

    # T-09 / AC-09: skip link is first focusable and targets main
    page.goto(BASE + "/?lang=en")
    page.wait_for_load_state("networkidle")
    page.keyboard.press("Tab")
    focused = page.evaluate("() => [document.activeElement.className, document.activeElement.getAttribute('href')]")
    box = page.locator(".skip-link").bounding_box()
    record("T-09", focused == ["skip-link", "#main"] and box and box["y"] >= 0,
           f"focused={focused}; skip link y={box['y'] if box else None}")

    # T-10 / AC-10: every image has non-empty, translated alt text
    alts = {}
    for L in ["kk", "ru", "en"]:
        page.click(f'[data-testid="lang-{L}"]')
        alts[L] = page.eval_on_selector_all("img", "els => els.map(e => e.getAttribute('alt') || '')")
    ok = all(a.strip() for v in alts.values() for a in v) and alts["kk"] != alts["en"]
    record("T-10", ok, json.dumps(alts, ensure_ascii=False))

    # T-11 / AC-11: privacy statement present in all languages
    priv = {}
    for L in ["kk", "ru", "en"]:
        page.click(f'[data-testid="lang-{L}"]')
        priv[L] = "localStorage" in page.inner_text('[data-section="privacy"]')
    record("T-11", all(priv.values()), f"privacy text mentions localStorage: {priv}")

    # T-12: automated accessibility scan (axe-core, WCAG 2.1 A/AA)
    if AXE:
        a11y = {}
        for L in ["kk", "ru", "en"]:
            page.click(f'[data-testid="lang-{L}"]')
            page.add_script_tag(path=AXE)
            r = page.evaluate("""async () => { const r = await axe.run(document,
                {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}});
                return r.violations.map(v => v.id + ' (' + v.impact + ', ' + v.nodes.length + ')'); }""")
            a11y[L] = r
        record("T-12", not any(a11y.values()), f"axe violations: {json.dumps(a11y)}")

    # T-13: no console errors, no failed requests
    record("T-13", not errors and not bad, f"console errors={errors}; HTTP >= 400={bad}")

    # T-14 / AC-12: 404 page
    r = page.goto(BASE + "/does-not-exist-" + str(date.today()))
    status = r.status if r else None
    if status == 404 and "Page not found" not in page.content():
        pass
    page2 = ctx.new_page()
    page2.goto(BASE + "/404.html")
    page2.wait_for_load_state("networkidle")
    page2.click('[data-testid="lang-ru"]')
    ok = page2.get_attribute("html", "lang") == "ru" and page2.locator('a[href="/"]').count() > 0
    record("T-14", ok, f"unknown URL status={status}; 404.html lang switch -> {page2.get_attribute('html','lang')}; title={page2.title()}")
    ctx.close()

    # T-18 (review R-01): if i18n.js fails to load, English fallback stays visible
    ctx = browser.new_context(viewport={"width": 1366, "height": 900})
    pg = ctx.new_page()
    pg.route("**/i18n.js", lambda r: r.fulfill(status=404, body=""))
    pg.goto(BASE + "/?lang=kk")
    pg.wait_for_load_state("networkidle")
    h1, ttl = pg.text_content("h1"), pg.title()
    record("T-18", h1.strip() != "" and ttl.strip() != "", f"i18n.js 404 -> h1='{h1}', title='{ttl}'")
    # T-19 (review R-06): a section never drops below full opacity when revealed
    pg.unroute("**/i18n.js")
    pg.goto(BASE + "/?lang=en")
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.getElementById('plans').scrollIntoView({behavior:'instant'})")
    samples = pg.evaluate("""async () => { const e = document.getElementById('plans'); const o = [];
        for (let i = 0; i < 12; i++) { o.push(parseFloat(getComputedStyle(e).opacity)); await new Promise(r => setTimeout(r, 25)); }
        return o; }""")
    record("T-19", min(samples) == 1.0, f"opacity samples every 25 ms after entry: {samples}")
    # T-20 (review R-02/R-04): 404 page has a skip link; language switch no longer clips focus
    pg.goto(BASE + "/404.html")
    skip = pg.locator(".skip-link").count()
    pg.goto(BASE + "/?lang=en")
    ov = pg.eval_on_selector(".lang-switch", "e => getComputedStyle(e).overflow")
    record("T-20", skip == 1 and ov == "visible", f"404 skip links={skip}; .lang-switch overflow={ov}")
    ctx.close()

    # ---------- Mobile 375 px ----------
    ctx = browser.new_context(viewport={"width": 375, "height": 812}, device_scale_factor=2,
                              is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.goto(BASE + "/")
    page.wait_for_load_state("networkidle")
    widths = {}
    for L in ["kk", "ru", "en"]:
        page.click(f'[data-testid="lang-{L}"]')
        widths[L] = page.evaluate("() => [document.documentElement.scrollWidth, innerWidth]")
        page.screenshot(path=f"{OUT}/mobile-{L}.png", full_page=True)
    # T-15 / AC-04
    record("T-15", all(w[0] <= w[1] for w in widths.values()),
           f"scrollWidth vs innerWidth: {widths}", f"{OUT}/mobile-kk.png")
    # T-16 / AC-05
    page.click('[data-testid="menu"]')
    opened = page.is_visible('#main-nav a[href="#projects"]')
    page.screenshot(path=f"{OUT}/mobile-menu-open.png")
    page.click('#main-nav a[href="#projects"]')
    page.wait_for_timeout(900)
    closed = not page.is_visible('#main-nav a[href="#projects"]')
    inview = page.evaluate("() => { const r = document.getElementById('projects').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; }")
    lang_visible = page.is_visible('[data-testid="lang-kk"]')
    record("T-16", opened and closed and inview and lang_visible,
           f"menu opened={opened}; closed after tap={closed}; projects in view={inview}; lang buttons visible={lang_visible}",
           f"{OUT}/mobile-menu-open.png")
    ctx.close()
    browser.close()

with open(f"{OUT}/results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
print("FAILED:", [r["test_id"] for r in results if r["result"] == "FAIL"])
