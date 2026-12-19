/* Komodo & Ko. — site behaviour */
(function () {
  "use strict";
  var nav = document.querySelector(".nav");
  var finePointer = matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* Motion: sections and cards glide up into place as they reach the screen.
     Only movement, never hidden: text is always readable. Things already on screen
     when the page opens are left alone so nothing jumps. */
  (function () {
    if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var sel = [".sec-head", ".ed", ".svc-card", ".why h2", ".why-grid > div", ".about > *", ".cta > div",
               ".item", ".prose section", ".days li", ".options > div", ".svc-intro > *", ".enq-side", ".facts", ".f-grid > div"];
    var els = Array.prototype.slice.call(document.querySelectorAll(sel.join(",")));
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.08 });
    els.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < innerHeight && r.bottom > 0) return;            // already visible: leave it
      var sibs = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty("--rv", String(Math.min(sibs, 5)));
      el.classList.add(el.matches(".svc-card, .days li") ? "rv-x" : "rv", "rv");
      io.observe(el);
    });
    /* switch the glide on only after the starting position is set, so nothing shifts on load */
    requestAnimationFrame(function () { requestAnimationFrame(function () {
      els.forEach(function (el) { if (el.classList.contains("rv")) el.classList.add("rv-on"); });
    }); });
  })();

  /* Nav background once the page scrolls past the hero */
  var hero = document.getElementById("hero");
  function navState() {
    if (!nav) return;
    var limit = hero ? hero.offsetHeight - nav.offsetHeight : 60;
    nav.classList.toggle("solid", window.scrollY > limit);
  }
  navState();
  addEventListener("scroll", navState, { passive: true });
  addEventListener("resize", navState);
  addEventListener("load", navState);

  /* Dropdowns: hover on desktop, click/tap everywhere */
  var items = Array.prototype.slice.call(document.querySelectorAll(".menu > li.has-dd"));
  var closeTimer = null;
  function setOpen(li, open) {
    items.forEach(function (o) {
      var on = open && o === li;
      o.classList.toggle("open", on);
      var b = o.querySelector(".menu-btn");
      if (b) b.setAttribute("aria-expanded", on ? "true" : "false");
    });
    if (nav) nav.classList.toggle("open-dd", !!open);
  }
  items.forEach(function (li) {
    var btn = li.querySelector(".menu-btn");
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      setOpen(li, !li.classList.contains("open"));
    });
    if (finePointer) {
      li.addEventListener("mouseenter", function () { clearTimeout(closeTimer); setOpen(li, true); });
      li.addEventListener("mouseleave", function () { closeTimer = setTimeout(function () { setOpen(null, false); }, 180); });
    }
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".menu")) setOpen(null, false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { setOpen(null, false); document.body.classList.remove("menu-open"); }
  });

  /* Package pickers: a <select> that jumps straight to the chosen duration's page */
  document.querySelectorAll("select[data-nav]").forEach(function (sel) {
    sel.addEventListener("change", function () { if (sel.value) window.location.href = sel.value; });
  });

  /* Destination regions: open the one named in the URL hash, and keep the hash
     in sync as guests open and close them so the link stays shareable */
  var regions = Array.prototype.slice.call(document.querySelectorAll("details.region"));
  if (regions.length) {
    var fromHash = document.getElementById(location.hash.slice(1));
    if (fromHash && fromHash.matches("details.region")) {
      fromHash.setAttribute("open", "");
      requestAnimationFrame(function () { fromHash.scrollIntoView({ block: "start" }); });
    }
    regions.forEach(function (r) {
      r.addEventListener("toggle", function () {
        if (r.open) history.replaceState(null, "", "#" + r.id);
      });
    });
  }

  /* Mobile drawer */
  var burger = document.querySelector(".burger");
  var drawer = document.querySelector(".drawer");
  if (burger && drawer) {
    burger.addEventListener("click", function () {
      document.body.classList.add("menu-open");
      burger.setAttribute("aria-expanded", "true");
      var c = drawer.querySelector(".drawer-close"); if (c) c.focus();
    });
    drawer.querySelector(".drawer-close").addEventListener("click", function () {
      document.body.classList.remove("menu-open");
      burger.setAttribute("aria-expanded", "false");
      burger.focus();
    });
  }

  /* Card tilt */
  if (finePointer && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.querySelectorAll("[data-tilt]").forEach(function (c) {
      c.addEventListener("pointermove", function (e) {
        var r = c.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        c.style.transform = "perspective(1000px) rotateY(" + (x * 6).toFixed(2) + "deg) rotateX(" + (-y * 6).toFixed(2) + "deg)";
      });
      c.addEventListener("pointerleave", function () { c.style.transform = ""; });
    });
  }

  /* Horizontal rails (services, packages, destinations): each rail's own
     prev/next buttons live in its section, scoped so multiple rails on one
     page don't fight over the same buttons. */
  Array.prototype.slice.call(document.querySelectorAll(".rail")).forEach(function (rail) {
    var scope = rail.closest("section") || rail.parentElement || document;
    var btns = Array.prototype.slice.call(scope.querySelectorAll("[data-rail]"));
    if (!btns.length) return;
    function step() { var c = rail.firstElementChild; return c ? c.getBoundingClientRect().width + 28 : 300; }
    function update() {
      var max = rail.scrollWidth - rail.clientWidth - 4;
      btns.forEach(function (b) {
        var dir = +b.getAttribute("data-rail");
        b.disabled = dir < 0 ? rail.scrollLeft <= 4 : rail.scrollLeft >= max;
      });
    }
    btns.forEach(function (b) {
      b.addEventListener("click", function () { rail.scrollBy({ left: +b.getAttribute("data-rail") * step(), behavior: "smooth" }); });
    });
    rail.addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    update();
  });

  /* Table of contents highlight */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          tocLinks.forEach(function (a) { a.classList.toggle("on", a.getAttribute("href") === "#" + en.target.id); });
        }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    document.querySelectorAll(".prose section[id]").forEach(function (s) { io.observe(s); });
  }

  /* Boat charter page: sticky tab nav highlight (same pattern as the TOC above) */
  var boatTabs = Array.prototype.slice.call(document.querySelectorAll(".boat-tabs a"));
  if (boatTabs.length && "IntersectionObserver" in window) {
    var bio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          boatTabs.forEach(function (a) { a.classList.toggle("on", a.getAttribute("href") === "#" + en.target.id); });
        }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    document.querySelectorAll(".boat-dark section[id]").forEach(function (s) { bio.observe(s); });
  }

  /* Boat charter page: Private/Sharing inclusion-exclusion toggle */
  document.querySelectorAll(".contract-toggle").forEach(function (toggle) {
    var btns = Array.prototype.slice.call(toggle.querySelectorAll(".contract-toggle-btn"));
    var panels = Array.prototype.slice.call(toggle.parentNode.querySelectorAll(".contract-panel"));
    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var key = btn.getAttribute("data-contract");
        btns.forEach(function (b) { b.classList.toggle("on", b === btn); });
        panels.forEach(function (p) { p.hidden = p.getAttribute("data-contract-panel") !== key; });
      });
    });
  });

  /* Cabin photo sliders */
  document.querySelectorAll(".cabin-slider").forEach(function (slider) {
    var slides = Array.prototype.slice.call(slider.querySelectorAll(".cabin-slide"));
    var dots = Array.prototype.slice.call(slider.querySelectorAll(".cabin-dot"));
    var current = 0;
    function show(i) {
      current = (i + slides.length) % slides.length;
      slides.forEach(function (s, j) { s.classList.toggle("on", j === current); });
      dots.forEach(function (d, j) { d.classList.toggle("on", j === current); });
    }
    var prev = slider.querySelector(".cabin-arrow.prev"), next = slider.querySelector(".cabin-arrow.next");
    if (prev) prev.addEventListener("click", function () { show(current - 1); });
    if (next) next.addEventListener("click", function () { show(current + 1); });
    dots.forEach(function (d, j) { d.addEventListener("click", function () { show(j); }); });
  });

  /* Boat gallery: reveal the rest of the photos on click instead of showing them all at once */
  document.querySelectorAll(".gallery-more-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var grid = btn.previousElementSibling;
      grid.querySelectorAll(".gallery-item.more").forEach(function (el) { el.classList.remove("more"); });
      btn.remove();
    });
  });

  /* Boat FAQ: reveal the rest of the questions on click instead of showing them all at once */
  document.querySelectorAll(".faq-more-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var list = btn.previousElementSibling;
      list.querySelectorAll(".boat-faq-item.more").forEach(function (el) { el.classList.remove("more"); });
      btn.remove();
    });
  });

  /* Boat facilities: reveal the rest of each equipment list on click instead of showing it all at once */
  document.querySelectorAll(".fac-more-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var groups = btn.previousElementSibling;
      groups.querySelectorAll(".fac-item.more").forEach(function (el) { el.classList.remove("more"); });
      btn.remove();
    });
  });

  /* Enquiry form */
  var form = document.getElementById("enquiry-form");
  if (form) {
    var cfg = JSON.parse(form.getAttribute("data-cfg"));
    /* direct children only: the budget/service pickers below build their own visible
       controls a level deeper, and combine the result into a hidden field here instead
       of submitting their pieces as fields of their own */
    var fields = Array.prototype.slice.call(form.querySelectorAll(".field > input, .field > textarea"));
    var trap = form.elements.website;   // hidden spam trap: people never see or fill it

    /* Budget: a dropdown of ranges, plus a "write your own" option that reveals a
       text input — both feed the hidden field that actually gets validated and sent. */
    (function () {
      var sel = document.getElementById("f-budget-select"), other = document.getElementById("f-budget-other");
      var hidden = document.getElementById("f-budget");
      if (!sel || !other || !hidden) return;
      function sync() {
        var isOther = sel.value === "other";
        other.hidden = !isOther;
        hidden.value = isOther ? other.value.trim() : sel.value;
        if (hidden.closest(".field").classList.contains("bad")) check(hidden);
      }
      sel.addEventListener("change", sync);
      other.addEventListener("input", sync);
    })();

    /* Service: a checklist so guests can pick several, plus a free-text field under it
       to explain or specify further — both feed the hidden field that actually gets
       validated and sent. */
    (function () {
      var list = form.querySelector(".check-list");
      var detail = document.getElementById("f-service-detail");
      var hidden = document.getElementById("f-service");
      if (!list || !hidden) return;
      function sync() {
        var vals = Array.prototype.slice.call(list.querySelectorAll("input[type=checkbox]:checked")).map(function (c) { return c.value; });
        var text = detail ? detail.value.trim() : "";
        if (text) vals.push(text);
        hidden.value = text ? vals.join(", ") : "";   // the explanation is the required part; ticking boxes alone isn't enough
        if (hidden.closest(".field").classList.contains("bad")) check(hidden);
      }
      list.addEventListener("change", sync);
      if (detail) detail.addEventListener("input", sync);
    })();

    /* Save a copy of the enquiry to the Google Sheet (and email the team) before
       opening WhatsApp or the email app. Fire-and-forget: it never blocks the guest. */
    function saveEnquiry(channel) {
      if (!cfg.endpoint) return;
      var data = { channel: channel, lang: cfg.lang, page: location.href, website: trap ? trap.value : "" };
      fields.forEach(function (el) { data[el.name] = el.value.trim(); });
      try {
        fetch(cfg.endpoint, {
          method: "POST", mode: "no-cors", keepalive: true,
          headers: { "Content-Type": "text/plain;charset=utf-8" },
          body: JSON.stringify(data)
        }).catch(function () {});
      } catch (e) { /* never stop the guest from reaching us */ }
    }

    function check(el) {
      var v = el.value.trim(), msg = "";
      if (!v) { if (el.required) msg = cfg.err.required; }
      else if (el.name === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) msg = cfg.err.email;
      else if (el.name === "phone" && v.replace(/\D/g, "").length < 8) msg = cfg.err.phone;
      else if (el.name === "guests" && !(parseInt(v, 10) >= 1)) msg = cfg.err.guests;
      var f = el.closest(".field");
      f.classList.toggle("bad", !!msg);
      f.querySelector(".err").textContent = msg;
      el.setAttribute("aria-invalid", msg ? "true" : "false");
      return !msg;
    }
    fields.forEach(function (el) {
      el.addEventListener("blur", function () { if (el.value.trim()) check(el); });
      el.addEventListener("input", function () { if (el.closest(".field").classList.contains("bad")) check(el); });
    });

    function message() {
      var lines = [cfg.intro];
      fields.forEach(function (el) {
        var v = el.value.trim();
        if (!v && !el.required) return;
        lines.push(cfg.labels[el.name] + ": " + v);
      });
      return lines.join("\n\n");   // a blank line between each field, so it's easy to read on WhatsApp/email
    }

    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.querySelectorAll("[data-send]").forEach(function (b) {
      b.addEventListener("click", function () {
        var ok = true, first = null;
        fields.forEach(function (el) { if (!check(el)) { ok = false; first = first || el; } });
        if (!ok) { first.focus(); return; }
        var text = message();
        saveEnquiry(b.getAttribute("data-send"));
        if (b.getAttribute("data-send") === "wa") {
          window.open("https://wa.me/" + cfg.wa + "?text=" + encodeURIComponent(text), "_blank", "noopener");
        } else {
          var name = form.elements.name.value.trim();
          window.location.href = "mailto:" + cfg.email + "?subject=" + encodeURIComponent(cfg.subject + " " + name) +
            "&body=" + encodeURIComponent(text);
        }
        var okBox = form.querySelector(".form-ok");
        okBox.classList.add("show");
      });
    });
  }
})();
