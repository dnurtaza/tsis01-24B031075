// Hosted-site checks, run in a real browser tab on the deployed site
// (paste into DevTools console, or run via a browser automation "evaluate").
// Returns a JSON object; each key matches a test id in docs/tests.csv.
(async () => {
  const out = {};
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"];
  out.url = location.href;
  out.https = location.protocol === "https:";
  out.charset = document.characterSet;
  out.viewport = !!document.querySelector('meta[name="viewport"]');
  out.missingSections = SECTIONS.filter((s) => !document.querySelector(`[data-section="${s}"]`));
  out.langButtons = ["kk", "ru", "en"].every((l) => document.querySelector(`[data-testid="lang-${l}"]`));
  out.menuButton = !!document.querySelector('[data-testid="menu"]');
  out.langs = {};
  for (const l of ["kk", "ru", "en"]) {
    document.querySelector(`[data-testid="lang-${l}"]`).click();
    await sleep(150);
    out.langs[l] = {
      htmlLang: document.documentElement.lang,
      title: document.title,
      emptyKeys: [...document.querySelectorAll("[data-i18n]")].filter((e) => !e.textContent.trim()).length,
      alts: [...document.images].map((i) => i.alt),
      scrollWidth: document.documentElement.scrollWidth,
      innerWidth: window.innerWidth,
    };
  }
  out.httpRefs = [...document.querySelectorAll("[src],[href]")]
    .map((e) => e.getAttribute("src") || e.getAttribute("href"))
    .filter((u) => u.startsWith("http:"));
  out.externalLinksBad = [...document.querySelectorAll('a[target="_blank"]')]
    .filter((a) => !a.href.startsWith("https://") || !a.rel.includes("noopener")).map((a) => a.href);
  // Every same-origin asset must load
  const assets = [...new Set([...document.querySelectorAll("link[href],script[src],img[src]")]
    .map((e) => e.src || e.href).filter((u) => u.startsWith(location.origin)))];
  out.assets = {};
  for (const a of assets) {
    try { const r = await fetch(a, { cache: "no-store" }); out.assets[a.replace(location.origin, "")] = r.status; }
    catch (e) { out.assets[a] = String(e); }
  }
  const nf = await fetch("/does-not-exist-check", { cache: "no-store" });
  out.notFound = { status: nf.status, isCustom404: (await nf.text()).includes('data-title-key="404.title"') };
  // Form validation (current language = en)
  document.querySelector('[data-testid="lang-en"]').click();
  document.getElementById("cf-name").value = "";
  document.getElementById("cf-message").value = "";
  document.querySelector('#contact-form button[type="submit"]').click();
  await sleep(100);
  out.formErrors = [document.getElementById("cf-name-err").textContent, document.getElementById("cf-message-err").textContent];
  document.getElementById("cf-name-err").textContent = "";
  document.getElementById("cf-message-err").textContent = "";
  return out;
})();
