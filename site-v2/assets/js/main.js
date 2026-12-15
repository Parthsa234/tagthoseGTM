/* Tagthose GTM: interactions, consent, tracking and the lead form. No dependencies.
   Config comes from assets/js/config.js (generated from site.config.json by build.py). */
(function () {
  "use strict";
  var CFG = window.TAGTHOSE_CONFIG || {};
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var USE_GTM = !!CFG.GTM_ID;
  window.dataLayer = window.dataLayer || [];
  var gtag = window.gtag || function () { window.dataLayer.push(arguments); };

  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return "e" + Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
  }
  function store(kind) { try { return window[kind]; } catch (e) { return null; } }
  function sget(k) { var s = store("sessionStorage"); try { return s ? s.getItem(k) : null; } catch (e) { return null; } }
  function sset(k, v) { var s = store("sessionStorage"); try { if (s) s.setItem(k, v); } catch (e) {} }
  function lget(k) { var s = store("localStorage"); try { return s ? s.getItem(k) : null; } catch (e) { return null; } }
  function lset(k, v) { var s = store("localStorage"); try { if (s) s.setItem(k, v); } catch (e) {} }
  function consentGranted() { return lget("tt_consent") === "granted"; }

  /* =========================================================== attribution (UTM + click IDs) */
  var ATTR_KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid"];
  (function captureAttribution() {
    var q = new URLSearchParams(location.search), found = {}, any = false;
    ATTR_KEYS.forEach(function (k) { var v = q.get(k); if (v) { found[k] = v.slice(0, 300); any = true; } });
    var cur = {};
    try { cur = JSON.parse(sget("tt_attr") || "{}"); } catch (e) {}
    if (any) cur = found; // a new campaign click replaces the previous touch in this session
    if (!cur.landing_page) cur.landing_page = location.pathname + location.search;
    if (!cur.referrer && document.referrer && document.referrer.indexOf(location.host) === -1) cur.referrer = document.referrer.slice(0, 300);
    if (found.fbclid) cur.fbc = "fb.1." + Date.now() + "." + found.fbclid;
    sset("tt_attr", JSON.stringify(cur));
  })();
  function attribution() { try { return JSON.parse(sget("tt_attr") || "{}"); } catch (e) { return {}; } }
  function cookie(name) { var m = document.cookie.match(new RegExp("(?:^|; )" + name + "=([^;]*)")); return m ? decodeURIComponent(m[1]) : ""; }

  /* =========================================================== event bus
     Always pushes to dataLayer (GTM reads it). Without GTM, maps key events to gtag / fbq directly. */
  function track(event, params) {
    params = params || {};
    window.dataLayer.push(Object.assign({ event: event }, params));
    if (USE_GTM) return;
    if (CFG.GA4_ID && window.__ttGtagLoaded) gtag("event", event, params);
    if (event === "generate_lead") {
      if (CFG.GOOGLE_ADS_ID && CFG.GOOGLE_ADS_LEAD_LABEL) gtag("event", "conversion", { send_to: CFG.GOOGLE_ADS_ID + "/" + CFG.GOOGLE_ADS_LEAD_LABEL, transaction_id: params.event_id });
      if (window.fbq) window.fbq("track", "Lead", { content_name: params.form_id }, { eventID: params.event_id });
    }
    if (event === "meeting_booked") {
      if (CFG.GOOGLE_ADS_ID && CFG.GOOGLE_ADS_BOOKING_LABEL) gtag("event", "conversion", { send_to: CFG.GOOGLE_ADS_ID + "/" + CFG.GOOGLE_ADS_BOOKING_LABEL, transaction_id: params.event_id });
      if (window.fbq) window.fbq("track", "Schedule", {}, { eventID: params.event_id });
    }
  }
  window.ttTrack = track;

  /* =========================================================== tags + Consent Mode v2
     The consent default (all denied) is set inline in <head> before anything loads.
     Google tags load immediately and respect consent; the banner only updates consent. */
  function loadScript(src, cb) { var s = document.createElement("script"); s.async = true; s.src = src; if (cb) s.onload = cb; document.head.appendChild(s); return s; }
  function loadMetaPixel() {
    if (!CFG.META_PIXEL_ID || window.fbq || USE_GTM) return;
    /* Meta's base code, consent-aware */
    var n = window.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
    if (!window._fbq) window._fbq = n;
    n.push = n; n.loaded = true; n.version = "2.0"; n.queue = [];
    loadScript("https://connect.facebook.net/en_US/fbevents.js");
    window.fbq("consent", consentGranted() ? "grant" : "revoke");
    window.fbq("init", CFG.META_PIXEL_ID);
    window.fbq("track", "PageView");
  }
  function loadLinkedIn() {
    if (!CFG.LINKEDIN_PARTNER_ID || window._linkedin_data_partner_ids || USE_GTM) return;
    window._linkedin_partner_id = CFG.LINKEDIN_PARTNER_ID;
    window._linkedin_data_partner_ids = [CFG.LINKEDIN_PARTNER_ID];
    loadScript("https://snap.licdn.com/li/lms-analytics/insight.min.js");
  }
  function loadTags() {
    if (USE_GTM) {
      window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
      loadScript("https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(CFG.GTM_ID));
    } else if (CFG.GA4_ID || CFG.GOOGLE_ADS_ID) {
      loadScript("https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(CFG.GA4_ID || CFG.GOOGLE_ADS_ID));
      gtag("js", new Date());
      if (CFG.GA4_ID) gtag("config", CFG.GA4_ID);
      if (CFG.GOOGLE_ADS_ID) gtag("config", CFG.GOOGLE_ADS_ID);
      window.__ttGtagLoaded = true;
    }
    loadMetaPixel();
    if (consentGranted()) loadLinkedIn();
  }
  function setConsent(granted) {
    lset("tt_consent", granted ? "granted" : "denied");
    var v = granted ? "granted" : "denied";
    gtag("consent", "update", { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v });
    if (window.fbq) window.fbq("consent", granted ? "grant" : "revoke");
    window.dataLayer.push({ event: "consent_update", consent_state: v });
    if (granted) loadLinkedIn();
  }
  var hasTracking = CFG.GTM_ID || CFG.GA4_ID || CFG.GOOGLE_ADS_ID || CFG.META_PIXEL_ID || CFG.LINKEDIN_PARTNER_ID;
  if (hasTracking) {
    // load tags after the page is interactive so they never compete with LCP
    if (document.readyState === "complete") setTimeout(loadTags, 0);
    else window.addEventListener("load", function () { setTimeout(loadTags, 0); });
    var banner = $(".consent");
    if (banner && !lget("tt_consent")) {
      banner.hidden = false;
      banner.classList.add("show");
      $("[data-consent=accept]", banner).addEventListener("click", function () { setConsent(true); banner.hidden = true; });
      $("[data-consent=decline]", banner).addEventListener("click", function () { setConsent(false); banner.hidden = true; });
    }
  }

  /* =========================================================== header, menu, dropdown */
  var header = $(".site-header");
  var menuBtn = $(".menu-btn");
  if (menuBtn && header) {
    var closeMenu = function () {
      header.classList.remove("menu-open");
      document.body.classList.remove("menu-open");
      menuBtn.setAttribute("aria-expanded", "false");
      menuBtn.setAttribute("aria-label", "Open menu");
      document.body.style.overflow = "";
    };
    menuBtn.addEventListener("click", function () {
      var open = !header.classList.contains("menu-open");
      header.classList.toggle("menu-open", open);
      document.body.classList.toggle("menu-open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      document.body.style.overflow = open ? "hidden" : "";
    });
    $$(".mobile-panel a").forEach(function (a) { a.addEventListener("click", closeMenu); });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && header.classList.contains("menu-open")) { closeMenu(); menuBtn.focus(); } });
    window.addEventListener("resize", function () { if (window.innerWidth > 980) closeMenu(); });
  }
  $$(".has-dd").forEach(function (li) {
    var btn = $(".dd-btn", li);
    var pinned = false;
    var set = function (open) { btn.setAttribute("aria-expanded", String(open)); li.classList.toggle("open", open); if (!open) pinned = false; };
    btn.addEventListener("click", function () {
      var next = btn.getAttribute("aria-expanded") !== "true";
      pinned = next;
      set(next);
    });
    li.addEventListener("keydown", function (ev) { if (ev.key === "Escape") { set(false); btn.focus(); } });
    li.addEventListener("focusout", function (ev) { if (!li.contains(ev.relatedTarget)) set(false); });
    document.addEventListener("click", function (ev) { if (!li.contains(ev.target)) set(false); });
    if (window.matchMedia("(hover: hover)").matches) {
      li.addEventListener("mouseenter", function () { set(true); });
      li.addEventListener("mouseleave", function () { if (!pinned) set(false); });
    }
  });
  function onScrollHeader() { if (header) header.classList.toggle("scrolled", window.scrollY > 16); }
  window.addEventListener("scroll", onScrollHeader, { passive: true });
  onScrollHeader();

  /* =========================================================== CTA tracking */
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("[data-cta]");
    if (!a) return;
    track("cta_click", { cta_location: a.getAttribute("data-cta"), cta_label: a.getAttribute("data-cta-label") || (a.textContent || "").trim() });
  });

  /* =========================================================== progressive reveal
     Content is visible by default (no JS / reduced motion = fully visible). With motion allowed,
     only elements still BELOW the fold get a short (<=280ms) fade/translate when they enter. */
  var revealEls = $$(".reveal");
  /* Armed only on the first real user scroll, so crawlers, screenshot tools, anchor jumps and
     no-scroll visits always see everything. */
  if (!reduce && "IntersectionObserver" in window && revealEls.length) {
    var armed = false, below = [];
    var flush = function () { below.forEach(function (el) { el.classList.remove("pre"); }); below = []; };
    var arm = function () {
      if (armed) return; armed = true;
      var limit = window.innerHeight * 1.15;
      below = revealEls.filter(function (el) { return el.getBoundingClientRect().top > limit; });
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.remove("pre"); io.unobserve(en.target); } });
      }, { rootMargin: "0px 0px 8% 0px" });
      below.forEach(function (el) { el.classList.add("pre"); io.observe(el); });
    };
    ["wheel", "touchmove"].forEach(function (t) { window.addEventListener(t, arm, { passive: true, once: true }); });
    window.addEventListener("keydown", function (ev) { if (["ArrowDown", "PageDown", " "].indexOf(ev.key) > -1) arm(); }, { once: true });
    window.addEventListener("hashchange", flush);
    document.addEventListener("click", function (ev) { var a = ev.target.closest && ev.target.closest('a[href*="#"]'); if (a) flush(); });
  }

  /* =========================================================== hero pipeline animation */
  var stages = $$(".pipe .stage");
  if (stages.length) {
    var labels = { q: "Queued", r: "Running", d: "Complete" };
    var logEl = $("#os-log");
    var logs = [
      "Researching target industries, size, and decision-makers",
      "Detecting ICP-relevant expansion, hiring & leadership signals",
      "Running LinkedIn + email outreach under a separate neutral brand",
      "Qualifying genuine opportunities against agreed ICP criteria",
      "Passing Qualified SQLs directly to your AEs to call, book & close",
      "Cycle complete · AE feedback applied to ICP & signals"
    ];
    var idx = 0;
    var paint = function () {
      stages.forEach(function (s, i) {
        var chip = $(".chip", s);
        s.classList.toggle("done", i < idx);
        s.classList.toggle("active", i === idx);
        if (chip) chip.textContent = i < idx ? labels.d : i === idx ? labels.r : labels.q;
      });
      if (logEl) logEl.textContent = logs[idx] || "";
    };
    paint();
    // Play through once, then rest on "Complete". Endless loops pull the eye away from the headline.
    if (!reduce && window.matchMedia("(min-width: 821px)").matches) {
      var timer = setInterval(function () { if (document.hidden) return; idx++; paint(); if (idx >= stages.length) clearInterval(timer); }, 1100);
    } else { idx = stages.length; paint(); }
  }

  /* =========================================================== architecture tabs (systems page) */
  var layers = $$(".layer");
  if (layers.length) {
    var panel = $("#arch-panel");
    var select = function (btn, focus) {
      layers.forEach(function (l) { var on = l === btn; l.setAttribute("aria-selected", String(on)); l.tabIndex = on ? 0 : -1; });
      var data = JSON.parse(btn.getAttribute("data-detail"));
      $(".k", panel).textContent = data.k;
      $(".h3", panel).textContent = data.t;
      $(".d", panel).textContent = data.d;
      var ul = $(".ticks", panel);
      ul.innerHTML = "";
      data.p.forEach(function (x) {
        var li = document.createElement("li");
        li.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
        var sp = document.createElement("span"); sp.textContent = x; li.appendChild(sp); ul.appendChild(li);
      });
      if (focus) btn.focus();
    };
    layers.forEach(function (l, i) {
      l.addEventListener("click", function () { select(l); });
      l.addEventListener("keydown", function (ev) {
        var n = null;
        if (ev.key === "ArrowDown" || ev.key === "ArrowRight") n = layers[(i + 1) % layers.length];
        if (ev.key === "ArrowUp" || ev.key === "ArrowLeft") n = layers[(i - 1 + layers.length) % layers.length];
        if (n) { ev.preventDefault(); select(n, true); }
      });
    });
    select(layers[0]);
  }

  /* =========================================================== problem demo: ticking reply ages */
  var ages = $$("[data-age]");
  if (ages.length && !reduce) {
    setInterval(function () {
      if (document.hidden) return;
      ages.forEach(function (el) {
        var m = parseInt(el.getAttribute("data-age"), 10) + 1;
        el.setAttribute("data-age", m);
        var d = Math.floor(m / 1440), h = Math.floor((m % 1440) / 60), mi = m % 60;
        el.textContent = (d ? d + "d " : "") + h + "h " + (mi < 10 ? "0" : "") + mi + "m unrouted";
      });
    }, 1000);
  }

  /* =========================================================== FAQ + scroll depth */
  $$(".faq details").forEach(function (d, i) {
    d.addEventListener("toggle", function () { if (d.open) track("faq_open", { faq_index: i + 1, faq_question: $("summary span", d).textContent }); });
  });
  var sent75 = false;
  window.addEventListener("scroll", function () {
    if (sent75) return;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (h > 0 && window.scrollY / h >= 0.75) { sent75 = true; track("scroll_75", { page_path: location.pathname }); }
  }, { passive: true });

  /* =========================================================== sticky mobile CTA
     Appears once the hero has scrolled out; hides while any form/booking area is on screen. */
  var sticky = $(".sticky-cta");
  var hero = $(".hero, .page-hero, .lp-hero");
  if (sticky && "IntersectionObserver" in window) {
    var heroOut = !hero, formIn = false;
    var upd = function () { sticky.classList.toggle("show", heroOut && !formIn); };
    if (hero) new IntersectionObserver(function (en) { heroOut = !en[0].isIntersecting; upd(); }).observe(hero);
    var forms = $$("#book, .lead-form, .booking, .site-footer");
    var visible = new Set();
    var fo = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) visible.add(en.target); else visible.delete(en.target); });
      formIn = visible.size > 0; upd();
    });
    forms.forEach(function (f) { fo.observe(f); });
  }

  /* =========================================================== lead form (2 steps) + booking */
  var FREE = ["gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.uk", "hotmail.com", "outlook.com", "live.com", "msn.com", "icloud.com", "me.com", "aol.com", "proton.me", "protonmail.com", "gmx.com", "yandex.com", "mail.com", "rediffmail.com", "zoho.com"];
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var SITE_RE = /^(https?:\/\/)?([a-z0-9-]+\.)+[a-z]{2,}(\/\S*)?$/i;

  async function sha256(s) {
    if (!(window.crypto && crypto.subtle && window.TextEncoder)) return "";
    var buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s.trim().toLowerCase()));
    return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ("0" + b.toString(16)).slice(-2); }).join("");
  }

  function sendCapi(eventName, eventId, email) {
    if (!CFG.META_PIXEL_ID || !CFG.CAPI_ENDPOINT || !consentGranted()) return;
    sha256(email || "").then(function (em) {
      var body = JSON.stringify({ event_name: eventName, event_id: eventId, event_source_url: location.href,
        em: em, fbp: cookie("_fbp"), fbc: cookie("_fbc") || attribution().fbc || "", consent: "granted" });
      try { fetch(CFG.CAPI_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: body, keepalive: true }).catch(function () {}); } catch (e) {}
    });
  }

  function bookingProvider(u) { return /calendly\.com/i.test(u) ? "calendly" : (u ? "cal" : ""); }

  function mountBooking(fid, lead) {
    var wrap = document.getElementById(fid + "-booking");
    var embed = document.getElementById(fid + "-embed");
    var sub = $(".booking-sub", wrap);
    var head = $(".booking-h", wrap);
    wrap.hidden = false;
    var u = CFG.BOOKING_URL || "";
    var prov = bookingProvider(u);
    var fired = false;
    var booked = function () {
      if (fired) return; fired = true;
      var id = uuid();
      track("meeting_booked", { form_id: fid, event_id: id, booking_provider: prov });
      sendCapi("Schedule", id, lead.email);
    };
    if (lead.lowfit) {
      head.textContent = "Thanks, we've got your details";
      var res = CFG.LOW_FIT_RESOURCE_URL
        ? ' Meanwhile, <a href="' + encodeURI(CFG.LOW_FIT_RESOURCE_URL) + '" target="_blank" rel="noopener">' + (CFG.LOW_FIT_RESOURCE_LABEL || "here's a resource to get started") + "</a>."
        : "";
      sub.innerHTML = "Our system is built for teams with " + (CFG.MIN_COMPANY_SIZE || 100) + "+ employees, so a full audit may not be the best use of your time yet. We'll reply by email with honest next steps." + res;
      embed.remove();
      wrap.focus();
      return;
    }
    if (!prov) {
      head.textContent = "Thanks, we've got your details";
      sub.textContent = "We'll email you to arrange your audit" + (CFG.RESPONSE_TIME ? " within " + CFG.RESPONSE_TIME : "") + ".";
      embed.remove();
      wrap.focus();
      return;
    }
    sub.textContent = "Your details are prefilled. Pick a slot that suits you.";
    wrap.focus();
    if (prov === "calendly") {
      var url = u + (u.indexOf("?") > -1 ? "&" : "?") + "name=" + encodeURIComponent(lead.name || "") + "&email=" + encodeURIComponent(lead.email || "") + "&hide_gdpr_banner=1";
      var go = function () { window.Calendly.initInlineWidget({ url: url, parentElement: embed }); };
      if (window.Calendly) go(); else loadScript("https://assets.calendly.com/assets/external/widget.js", go);
      window.addEventListener("message", function (ev) {
        if (ev.origin.indexOf("calendly.com") > -1 && ev.data && ev.data.event === "calendly.event_scheduled") booked();
      });
    } else {
      /* Cal.com inline embed */
      var link = u.replace(/^https?:\/\/(app\.)?cal\.com\//i, "").replace(/^\/+/, "");
      (function (C, A, L) { var p = function (a, ar) { a.q.push(ar); }; var d = C.document; C.Cal = C.Cal || function () { var cal = C.Cal; var ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { var api = function () { p(api, arguments); }; var namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
      window.Cal("init", { origin: "https://cal.com" });
      window.Cal("inline", { elementOrSelector: "#" + embed.id, calLink: link, config: { name: lead.name || "", email: lead.email || "", notes: lead.goal ? "Main goal: " + lead.goal : "" } });
      window.Cal("on", { action: "bookingSuccessful", callback: booked });
      window.Cal("on", { action: "bookingSuccessfulV2", callback: booked });
    }
  }

  $$("form.lead-form").forEach(function (form) {
    var fid = form.id;
    var steps = parseInt(form.getAttribute("data-steps"), 10) || 2;
    var status = $(".form-status", form);
    var started = false;
    var warn = document.getElementById(fid + "-email-warn");

    form.addEventListener("focusin", function () { if (!started) { started = true; track("form_start", { form_id: fid }); } });

    function setErr(name, msg) {
      var el = form.elements[name];
      var target = name === "goal" ? document.getElementById(fid + "-goal-opts") : el;
      var err = document.getElementById(fid + "-" + name + "-err");
      if (target && target.setAttribute) target.setAttribute("aria-invalid", msg ? "true" : "false");
      if (err) { $(".m", err).textContent = msg || ""; err.classList.toggle("show", !!msg); }
      return !msg;
    }
    function val(name) { var el = form.elements[name]; return el && el.value !== undefined ? String(el.value).trim() : ""; }
    function validate(name) {
      var v = val(name);
      switch (name) {
        case "email":
          if (!v) return setErr(name, "Please enter your work email.");
          if (!EMAIL_RE.test(v)) return setErr(name, "That email address doesn't look complete.");
          if (warn) warn.hidden = FREE.indexOf(v.split("@")[1].toLowerCase()) === -1; // warn, never block
          return setErr(name, "");
        case "website":
          if (!v) return setErr(name, "Please enter your company website.");
          return setErr(name, SITE_RE.test(v) ? "" : "Enter a website like company.com");
        case "name": return setErr(name, v.length < 2 ? "Please enter your name." : "");
        case "role": return setErr(name, v ? "" : "Please choose your role.");
        case "size": return setErr(name, v ? "" : "Please choose your company size.");
        case "goal": return setErr(name, $("input[name=goal]:checked", form) ? "" : "Please choose your main goal.");
      }
      return true;
    }
    ["email", "website", "name", "role", "size"].forEach(function (n) {
      var el = form.elements[n];
      if (!el) return;
      el.addEventListener("blur", function () { if (el.value) validate(n); });
      el.addEventListener("input", function () { if (el.getAttribute("aria-invalid") === "true") validate(n); });
    });
    $$("input[name=goal]", form).forEach(function (r) { r.addEventListener("change", function () { validate("goal"); }); });

    function check(fields) {
      var first = null;
      fields.forEach(function (f) { if (form.elements[f] && !validate(f) && !first) first = f; });
      if (first) {
        var el = first === "goal" ? $("input[name=goal]", form) : form.elements[first];
        if (el && el.focus) el.focus();
        return false;
      }
      return true;
    }
    function show(kind, htmlStr) {
      status.className = "form-status show " + kind;
      status.innerHTML = htmlStr;
    }
    var step1 = $('[data-step="1"]', form), step2 = $('[data-step="2"]', form);
    function goStep2() {
      if (!check(["email", "website"])) return;
      track("form_step_complete", { form_id: fid, step: 1 });
      step1.hidden = true; step2.hidden = false;
      var f = step2.querySelector("input, select"); if (f) f.focus();
    }
    var next = $("[data-next]", form);
    if (steps === 2 && next) next.addEventListener("click", goStep2);
    form.addEventListener("keydown", function (ev) {
      if (steps === 2 && ev.key === "Enter" && !step1.hidden && ev.target.tagName === "INPUT") { ev.preventDefault(); goStep2(); }
    });
    var back = $("[data-back]", form);
    if (back) back.addEventListener("click", function () { step2.hidden = true; step1.hidden = false; form.elements.email.focus(); });

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (form.elements.company_url_confirm && form.elements.company_url_confirm.value) return; // honeypot
      if (steps === 1) { if (!check(["email", "website"])) return; }
      else { if (!check(["name", "role", "size", "goal"])) return; }
      track("form_step_complete", { form_id: fid, step: steps });

      var attr = attribution();
      var eventId = uuid();
      var sizeSel = form.elements.size;
      var opt = sizeSel ? sizeSel.options[sizeSel.selectedIndex] : null;
      var lowfit = !!(opt && opt.getAttribute("data-lowfit"));
      ATTR_KEYS.concat(["landing_page", "referrer"]).forEach(function (k) { if (form.elements[k]) form.elements[k].value = attr[k] || ""; });
      form.elements.event_id.value = eventId;
      var goalEl = $("input[name=goal]:checked", form);
      var lead = {
        email: val("email"), website: val("website"), name: val("name"), role: val("role"), company_size: val("size"),
        sdr_team: val("sdr_team"), goal: goalEl ? goalEl.value : "", context: val("context"), lowfit: lowfit,
        fit: lowfit ? "below_min_size" : "ok", form_id: fid, page: location.pathname, event_id: eventId,
        submitted_at: new Date().toISOString()
      };
      ATTR_KEYS.concat(["landing_page", "referrer"]).forEach(function (k) { lead[k] = attr[k] || ""; });

      var submit = $('button[type=submit]:not([hidden])', step2 && !step2.hidden ? step2 : step1);
      var finish = function (stored) {
        track("generate_lead", { form_id: fid, event_id: eventId, lead_fit: lead.fit, company_size: lead.company_size, main_goal: lead.goal, lead_stored: stored });
        sendCapi("Lead", eventId, lead.email);
        form.hidden = true;
        mountBooking(fid, lead);
      };
      if (!CFG.FORM_ENDPOINT) {
        // Honest fallback: no webhook means nothing is stored, so never pretend the request went through.
        track("generate_lead", { form_id: fid, event_id: eventId, lead_fit: lead.fit, company_size: lead.company_size, main_goal: lead.goal, lead_stored: false, fallback: CFG.CONTACT_EMAIL ? "mailto" : "none" });
        if (CFG.CONTACT_EMAIL) {
          var bodyLines = ["Hi Tagthose team,", "", "I'd like to book a 20-min pipeline audit.", "",
            "Name: " + (lead.name || ""), "Work email: " + lead.email, "Company website: " + lead.website,
            "Role: " + (lead.role || ""), "Company size: " + (lead.company_size || ""), "SDR team: " + (lead.sdr_team || ""),
            "Focus: " + (goalEl ? goalEl.parentNode.textContent.trim() : ""), "", lead.context || ""];
          var href = "mailto:" + CFG.CONTACT_EMAIL + "?subject=" + encodeURIComponent("Pipeline audit request: " + (lead.website || lead.email)) +
            "&body=" + encodeURIComponent(bodyLines.join("\n"));
          window.location.href = href;
          show("ok", "<strong>One last step: press send in your email app.</strong> We've written the email for you. " +
            'If it didn\'t open, <a href="' + href + '">open it here</a> or write to <a href="mailto:' + CFG.CONTACT_EMAIL + '">' + CFG.CONTACT_EMAIL + "</a>.");
        } else {
          show("bad", "<strong>Online booking isn't connected yet, so your details were not sent.</strong> Please try again later.");
        }
        return;
      }
      if (submit) { submit.disabled = true; submit.setAttribute("aria-busy", "true"); }
      fetch(CFG.FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(lead) })
        .then(function (res) { if (!res.ok) throw new Error("HTTP " + res.status); finish(true); })
        .catch(function () {
          show("bad", "<strong>Something went wrong and your details were not sent.</strong> Please try again in a moment" +
            (CFG.CONTACT_EMAIL ? ' or email <a href="mailto:' + CFG.CONTACT_EMAIL + '">' + CFG.CONTACT_EMAIL + "</a>" : "") + ".");
        })
        .finally(function () { if (submit) { submit.disabled = false; submit.removeAttribute("aria-busy"); } });
    });
  });

  /* =========================================================== case study sector filter */
  var csFilters = $$("[data-cs-filter]");
  if (csFilters.length) {
    var csCards = $$("[data-cs-cat]");
    csFilters.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var cat = btn.getAttribute("data-cs-filter");
        csFilters.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", String(on));
        });
        csCards.forEach(function (c) {
          c.hidden = cat !== "all" && c.getAttribute("data-cs-cat") !== cat;
        });
      });
    });
  }

  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
