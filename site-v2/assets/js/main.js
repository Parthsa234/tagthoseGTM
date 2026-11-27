/* Tagthose GTM — interactions. No dependencies. */
(function () {
  "use strict";
  var CFG = window.TAGTHOSE_CONFIG || {};
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- analytics event bus (dataLayer; tags load only after consent) ---------- */
  window.dataLayer = window.dataLayer || [];
  function track(event, params) {
    var payload = Object.assign({ event: event }, params || {});
    window.dataLayer.push(payload);
    if (typeof window.gtag === "function" && CFG.GA4_ID) window.gtag("event", event, params || {});
  }

  /* ---------- header ---------- */
  var header = $(".site-header");
  var sticky = $(".sticky-cta");
  var hero = $(".hero, .page-hero");
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle("scrolled", y > 16);
    if (sticky && hero) sticky.classList.toggle("show", y > hero.offsetHeight * 0.75);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var menuBtn = $(".menu-btn");
  if (menuBtn) {
    var closeMenu = function () {
      header.classList.remove("menu-open");
      menuBtn.setAttribute("aria-expanded", "false");
      menuBtn.setAttribute("aria-label", "Open menu");
      document.body.style.overflow = "";
    };
    menuBtn.addEventListener("click", function () {
      var open = !header.classList.contains("menu-open");
      header.classList.toggle("menu-open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      document.body.style.overflow = open ? "hidden" : "";
    });
    $$(".mobile-panel a").forEach(function (a) { a.addEventListener("click", closeMenu); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && header.classList.contains("menu-open")) { closeMenu(); menuBtn.focus(); } });
    window.addEventListener("resize", function () { if (window.innerWidth > 980) closeMenu(); });
  }

  /* ---------- booking links ---------- */
  $$("[data-book]").forEach(function (a) {
    if (CFG.CAL_LINK) {
      a.setAttribute("href", CFG.CAL_LINK);
      a.setAttribute("target", "_blank");
      a.setAttribute("rel", "noopener");
    }
    a.addEventListener("click", function () { track("booking_cta_click", { location: a.getAttribute("data-book") || "unknown", configured: !!CFG.CAL_LINK }); });
  });
  $$("[data-cta]").forEach(function (a) {
    a.addEventListener("click", function () { track("cta_click", { label: a.getAttribute("data-cta") }); });
  });
  var bookStatus = $("#book-status");
  if (bookStatus) {
    if (CFG.CAL_LINK) bookStatus.remove();
    else bookStatus.hidden = false;
  }
  var emailSlot = $$("[data-contact-email]");
  emailSlot.forEach(function (el) {
    if (CFG.CONTACT_EMAIL) { el.textContent = CFG.CONTACT_EMAIL; el.setAttribute("href", "mailto:" + CFG.CONTACT_EMAIL); el.closest("[hidden]") && (el.closest("[hidden]").hidden = false); }
  });

  /* ---------- reveal on scroll ---------- */
  var revealEls = $$(".reveal, .ln-group, .v-fit, .v-rec, [data-inview]");
  if ("IntersectionObserver" in window && !reduce) {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in", "is-in"); revealObs.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    revealEls.forEach(function (el) { revealObs.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in", "is-in"); });
  }
  // hero headline reveals immediately
  requestAnimationFrame(function () { $$(".hero .ln-group, .page-hero .ln-group").forEach(function (g) { g.classList.add("is-in"); }); });

  /* ---------- card pointer glow ---------- */
  if (!reduce && window.matchMedia("(hover: hover)").matches) {
    $$(".card.hover").forEach(function (c) {
      c.addEventListener("pointermove", function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty("--mx", (e.clientX - r.left) + "px");
        c.style.setProperty("--my", (e.clientY - r.top) + "px");
      });
    });
  }

  /* ---------- hero pipeline ---------- */
  var stages = $$(".pipe .stage");
  if (stages.length) {
    var labels = { q: "Queued", r: "Running", d: "Complete" };
    var logEl = $("#os-log");
    var logs = [
      "Matching accounts against ICP criteria",
      "Assembling account context and signals",
      "Verifying contact data before activation",
      "Sequencing personalised touchpoints",
      "Classifying reply intent",
      "Routing conversation to the owning rep",
      "Meeting booked with qualified account",
      "Cycle complete · learnings fed back into ICP"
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
    if (!reduce) {
      var timer = setInterval(function () { idx = idx >= stages.length ? 0 : idx + 1; paint(); }, 1700);    } else {
      idx = stages.length - 1; paint();
    }
  }

  /* ---------- process scroll progress ---------- */
  var proc = $(".process");
  if (proc) {
    var steps = $$(".pstep", proc);
    var setP = function (p) {
      proc.style.setProperty("--p", p.toFixed(3));
      steps.forEach(function (s, i) { s.classList.toggle("on", p >= (i / (steps.length - 1)) - 0.02); });
    };
    if (reduce) { setP(1); }
    else {
      var ticking = false;
      var update = function () {
        ticking = false;
        var r = proc.getBoundingClientRect();
        var vh = window.innerHeight;
        var p = (vh * 0.72 - r.top) / (r.height * 0.9);
        setP(Math.max(0, Math.min(1, p)));
      };
      window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
      window.addEventListener("resize", update);
      update();
    }
  }

  /* ---------- architecture layers (tabs pattern) ---------- */
  var layers = $$(".layer");
  if (layers.length) {
    var panel = $("#arch-panel");
    var select = function (btn, focus) {
      layers.forEach(function (l) { var on = l === btn; l.setAttribute("aria-selected", String(on)); l.tabIndex = on ? 0 : -1; });
      var data = JSON.parse(btn.getAttribute("data-detail"));
      if (panel) {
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
      }
      if (focus) btn.focus();
    };
    layers.forEach(function (l, i) {
      l.addEventListener("click", function () { select(l); track("architecture_layer_view", { layer: l.id }); });
      l.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowDown" || e.key === "ArrowRight") n = layers[(i + 1) % layers.length];
        if (e.key === "ArrowUp" || e.key === "ArrowLeft") n = layers[(i - 1 + layers.length) % layers.length];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
    select(layers[0]);
  }

  /* ---------- solution expanders ---------- */
  $$(".sol .toggle").forEach(function (b) {
    b.addEventListener("click", function () {
      var open = b.getAttribute("aria-expanded") !== "true";
      b.setAttribute("aria-expanded", String(open));
      var d = document.getElementById(b.getAttribute("aria-controls"));
      if (d) { d.classList.toggle("open", open); d.setAttribute("aria-hidden", String(!open)); }
      $(".lbl", b).textContent = open ? "Show less" : "Learn more";
      if (open) track("solution_expand", { module: b.getAttribute("aria-controls") });
    });
  });

  /* ---------- problem demo: ticking reply ages ---------- */
  var ages = $$("[data-age]");
  if (ages.length && !reduce) {
    setInterval(function () {
      ages.forEach(function (el) {
        var m = parseInt(el.getAttribute("data-age"), 10) + 1;
        el.setAttribute("data-age", m);
        var d = Math.floor(m / 1440), h = Math.floor((m % 1440) / 60), mi = m % 60;
        el.textContent = (d ? d + "d " : "") + h + "h " + (mi < 10 ? "0" : "") + mi + "m unrouted";
      });
    }, 1000);
  }

  /* ---------- FAQ tracking ---------- */
  $$(".faq details").forEach(function (d, i) {
    d.addEventListener("toggle", function () { if (d.open) track("faq_open", { index: i + 1, question: $("summary span", d).textContent }); });
  });

  /* ---------- scroll depth + section engagement ---------- */
  var depths = [25, 50, 75, 100], sent = {};
  window.addEventListener("scroll", function () {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (h <= 0) return;
    var pct = (window.scrollY / h) * 100;
    depths.forEach(function (d) { if (pct >= d - 1 && !sent[d]) { sent[d] = 1; track("scroll_depth", { percent: d }); } });
  }, { passive: true });
  if ("IntersectionObserver" in window) {
    var secObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { track("section_view", { section: en.target.id }); secObs.unobserve(en.target); } });
    }, { threshold: 0.4 });
    $$("main section[id]").forEach(function (s) { secObs.observe(s); });
  }

  /* ---------- qualification form ---------- */
  var FREE = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "live.com", "icloud.com", "aol.com", "proton.me", "protonmail.com", "gmx.com", "yandex.com", "mail.com", "rediffmail.com"];
  $$("form.qual-form").forEach(function (form) {
    var status = $(".form-status", form);
    var submit = $("button[type=submit]", form);
    var started = false;
    form.addEventListener("input", function () { if (!started) { started = true; track("form_start", { form: form.id }); } }, { once: false });

    function setErr(name, msg) {
      var ctl = form.elements[name];
      var target = ctl && ctl.length && !ctl.tagName ? $(".opts", form) : ctl;
      var err = $("#" + form.id + "-" + name + "-err");
      if (target) target.setAttribute("aria-invalid", msg ? "true" : "false");
      if (err) { $(".m", err).textContent = msg || ""; err.classList.toggle("show", !!msg); }
      return !msg;
    }
    function validate(name) {
      var el = form.elements[name];
      var v = el && el.value !== undefined ? String(el.value).trim() : "";
      switch (name) {
        case "name": return setErr(name, v.length < 2 ? "Please enter your full name." : "");
        case "email":
          if (!v) return setErr(name, "Please enter your work email.");
          if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return setErr(name, "That email address doesn't look complete.");
          if (FREE.indexOf(v.split("@")[1].toLowerCase()) > -1) return setErr(name, "Please use your company email address.");
          return setErr(name, "");
        case "company": return setErr(name, v.length < 2 ? "Please enter your company name." : "");
        case "website":
          if (!v) return setErr(name, "");
          return setErr(name, /^(https?:\/\/)?([a-z0-9-]+\.)+[a-z]{2,}(\/\S*)?$/i.test(v) ? "" : "Enter a valid website, e.g. company.com");
        case "title": return setErr(name, v.length < 2 ? "Please enter your job title." : "");
        case "size": return setErr(name, v ? "" : "Please choose your company size.");
        case "improve":
          var any = $$("input[name=improve]:checked", form).length > 0;
          return setErr(name, any ? "" : "Choose at least one area.");
      }
      return true;
    }
    ["name", "email", "company", "website", "title", "size"].forEach(function (n) {
      var el = form.elements[n];
      if (!el) return;
      el.addEventListener("blur", function () { if (el.value) validate(n); });
      el.addEventListener("input", function () { if (el.getAttribute("aria-invalid") === "true") validate(n); });
    });
    $$("input[name=improve]", form).forEach(function (c) { c.addEventListener("change", function () { validate("improve"); }); });

    function show(kind, html) {
      status.className = "form-status show " + kind;
      status.innerHTML = html;
      status.setAttribute("tabindex", "-1");
      status.focus({ preventScroll: false });
    }
    var bookHtml = CFG.CAL_LINK
      ? ' You can also <a href="' + CFG.CAL_LINK + '" target="_blank" rel="noopener">book a strategy call directly</a>.'
      : "";

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var fields = ["name", "email", "company", "website", "title", "size", "improve"];
      var ok = true, first = null;
      fields.forEach(function (f) { if (!validate(f)) { ok = false; if (!first) first = f; } });
      if (!ok) {
        track("form_validation_error", { form: form.id, field: first });
        var el = form.elements[first];
        (el && el.focus ? el : $("input[name=improve]", form)).focus();
        return;
      }
      if (form.elements.company_url_confirm && form.elements.company_url_confirm.value) return; // honeypot

      var data = {
        name: form.elements.name.value.trim(),
        email: form.elements.email.value.trim(),
        company: form.elements.company.value.trim(),
        website: form.elements.website.value.trim(),
        title: form.elements.title.value.trim(),
        company_size: form.elements.size.value,
        improve: $$("input[name=improve]:checked", form).map(function (c) { return c.value; }),
        context: form.elements.context.value.trim(),
        page: location.pathname,
        submitted_at: new Date().toISOString()
      };

      if (!CFG.FORM_ENDPOINT) {
        track("form_submit_unconfigured", { form: form.id });
        show("warn", "<strong>Your details have not been sent.</strong> Online submissions are not connected yet." +
          (CFG.CAL_LINK ? ' Please <a href="' + CFG.CAL_LINK + '" target="_blank" rel="noopener">book a strategy call</a> instead.' :
            (CFG.CONTACT_EMAIL ? ' Please email <a href="mailto:' + CFG.CONTACT_EMAIL + '">' + CFG.CONTACT_EMAIL + "</a>." : " Please check back shortly.")));
        return;
      }

      submit.disabled = true;
      var prev = submit.innerHTML;
      submit.innerHTML = "Sending…";
      fetch(CFG.FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) })
        .then(function (res) {
          if (!res.ok) throw new Error("HTTP " + res.status);
          track("form_submit_success", { form: form.id, company_size: data.company_size });
          form.reset();
          show("ok", "<strong>Thanks, " + data.name.split(" ")[0].replace(/[<>&"']/g, "") + ". We've received your details.</strong> Our team will review them and reply to your work email." + bookHtml);
        })
        .catch(function () {
          track("form_submit_error", { form: form.id });
          show("bad", "<strong>Something went wrong and your details were not sent.</strong> Please try again in a moment." + bookHtml);
        })
        .finally(function () { submit.disabled = false; submit.innerHTML = prev; });
    });
  });

  /* ---------- consent + tracking loader ---------- */
  var hasTracking = CFG.GA4_ID || CFG.GTM_ID || CFG.LINKEDIN_PARTNER_ID;
  var KEY = "tt_consent";
  function getConsent() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setConsent(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function loadScript(src) { var s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s); }
  function loadTracking() {
    if (CFG.GTM_ID) {
      window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
      loadScript("https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(CFG.GTM_ID));
    }
    if (CFG.GA4_ID) {
      loadScript("https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(CFG.GA4_ID));
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", CFG.GA4_ID);
    }
    if (CFG.LINKEDIN_PARTNER_ID) {
      window._linkedin_partner_id = CFG.LINKEDIN_PARTNER_ID;
      window._linkedin_data_partner_ids = [CFG.LINKEDIN_PARTNER_ID];
      loadScript("https://snap.licdn.com/li/lms-analytics/insight.min.js");
    }
  }
  var banner = $(".consent");
  if (hasTracking && banner) {
    var c = getConsent();
    if (c === "granted") loadTracking();
    else if (c !== "denied") {
      banner.classList.add("show");
      $("[data-consent=accept]", banner).addEventListener("click", function () { setConsent("granted"); banner.classList.remove("show"); loadTracking(); });
      $("[data-consent=decline]", banner).addEventListener("click", function () { setConsent("denied"); banner.classList.remove("show"); });
    }
  }

  /* year */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
