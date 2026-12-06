/*
 * main.js — language switching, mobile menu, scroll reveal, contact form.
 * No external dependencies. Fails gracefully: without JavaScript the page
 * stays readable in English.
 */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var STORAGE_KEY = "site-lang";
  var dict = window.I18N || {};

  // Returns the string for a key, falling back to English; null when the key is
  // unknown so callers keep the existing (English) text instead of blanking it.
  function t(lang, key) {
    var table = dict[lang] || {};
    if (Object.prototype.hasOwnProperty.call(table, key)) return table[key];
    if (dict.en && Object.prototype.hasOwnProperty.call(dict.en, key)) return dict.en[key];
    return null;
  }

  function setText(el, value) { if (value !== null) el.textContent = value; }
  function setAttr(el, name, value) { if (value !== null) el.setAttribute(name, value); }

  function readStoredLang() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function storeLang(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked: ignore */ }
  }

  function initialLang() {
    var params = new URLSearchParams(window.location.search);
    var fromUrl = params.get("lang");
    if (SUPPORTED.indexOf(fromUrl) !== -1) return fromUrl;
    var stored = readStoredLang();
    if (SUPPORTED.indexOf(stored) !== -1) return stored;
    var nav = (navigator.language || "").slice(0, 2).toLowerCase();
    if (nav === "kz") nav = "kk";
    return SUPPORTED.indexOf(nav) !== -1 ? nav : "en";
  }

  var currentLang = "en";

  function applyLang(lang) {
    if (SUPPORTED.indexOf(lang) === -1) lang = "en";
    if (!window.I18N) return; // dictionary failed to load: keep the English fallback
    currentLang = lang;
    document.documentElement.setAttribute("lang", lang);

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      setText(el, t(lang, el.getAttribute("data-i18n")));
    });
    document.querySelectorAll("[data-i18n-alt]").forEach(function (el) {
      setAttr(el, "alt", t(lang, el.getAttribute("data-i18n-alt")));
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      setAttr(el, "aria-label", t(lang, el.getAttribute("data-i18n-aria")));
    });

    var titleKey = document.body.getAttribute("data-title-key") || "meta.title";
    var descKey = document.body.getAttribute("data-desc-key") || "meta.description";
    var title = t(lang, titleKey);
    if (title !== null) document.title = title;
    var desc = document.querySelector('meta[name="description"]');
    if (desc) setAttr(desc, "content", t(lang, descKey));

    document.querySelectorAll(".lang-btn").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === lang ? "true" : "false");
    });

    // Re-translate any visible validation messages.
    document.querySelectorAll(".field-error[data-err-key]").forEach(function (el) {
      setText(el, t(lang, el.getAttribute("data-err-key")));
    });
  }

  function setLang(lang) {
    applyLang(lang);
    storeLang(lang);
    try {
      var url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState(null, "", url.pathname + url.search + url.hash);
    } catch (e) { /* old browser: ignore */ }
  }

  /* ---------- Mobile menu ---------- */
  function initMenu() {
    var btn = document.querySelector(".menu-btn");
    var nav = document.getElementById("main-nav");
    if (!btn || !nav) return;
    function close() {
      btn.setAttribute("aria-expanded", "false");
      nav.classList.remove("open");
    }
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      nav.classList.toggle("open", !open);
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) close();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") close();
    });
  }

  /* ---------- Scroll reveal (respects reduced motion) ---------- */
  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("visible"); });
      return;
    }
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Contact form: validate, compose, hand off to Telegram ---------- */
  function initForm() {
    var form = document.getElementById("contact-form");
    if (!form) return;
    var nameInput = document.getElementById("cf-name");
    var msgInput = document.getElementById("cf-message");
    var nameErr = document.getElementById("cf-name-err");
    var msgErr = document.getElementById("cf-message-err");
    var status = document.getElementById("form-status");
    var output = document.getElementById("form-output");

    function setError(input, errEl, key) {
      if (key) {
        errEl.setAttribute("data-err-key", key);
        errEl.textContent = t(currentLang, key) || "";
        input.setAttribute("aria-invalid", "true");
      } else {
        errEl.removeAttribute("data-err-key");
        errEl.textContent = "";
        input.removeAttribute("aria-invalid");
      }
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      status.textContent = "";
      output.hidden = true;

      var name = nameInput.value.trim();
      var msg = msgInput.value.trim();
      var nameBad = name.length < 2 || name.length > 60;
      var msgBad = msg.length < 10 || msg.length > 1000;

      setError(nameInput, nameErr, nameBad ? "form.err.name" : null);
      setError(msgInput, msgErr, msgBad ? "form.err.message" : null);
      if (nameBad) { nameInput.focus(); return; }
      if (msgBad) { msgInput.focus(); return; }

      // Text only — never inserted as HTML, so no markup injection is possible.
      var text = (t(currentLang, "form.greeting") || "Hello!") + " " + name + ".\n\n" + msg;

      function manual() {
        status.textContent = t(currentLang, "form.okManual");
        output.value = text;
        output.hidden = false;
        output.select();
      }

      // Start the clipboard write while this document still has focus, then open
      // Telegram in the same click handler (keeps the user activation for the popup).
      var copy = (navigator.clipboard && window.isSecureContext)
        ? navigator.clipboard.writeText(text) : null;
      // "noopener" in the features string makes window.open return null,
      // so the opener link is cut manually to keep popup-blocker detection.
      var tg = window.open("https://t.me/dnurtaza", "_blank");
      if (tg) { try { tg.opener = null; } catch (err) { /* ignore */ } }
      if (copy) {
        copy.then(function () {
          status.textContent = t(currentLang, "form.ok");
          if (!tg) manual();
        }, manual);
      } else {
        manual();
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    applyLang(initialLang());
    document.querySelectorAll(".lang-btn").forEach(function (btn) {
      btn.addEventListener("click", function () { setLang(btn.getAttribute("data-lang")); });
    });
    initMenu();
    initReveal();
    initForm();
  });
})();
