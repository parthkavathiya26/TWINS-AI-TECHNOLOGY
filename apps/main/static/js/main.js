/* Twins AI Technology — main.js (v2) */
document.addEventListener("DOMContentLoaded", function () {

  /* ---------- Header shadow on scroll ---------- */
  const header = document.querySelector(".site-header");
  const onScroll = function () {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 20);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- Mobile menu ---------- */
  const panel = document.getElementById("mobilePanel");
  const overlay = document.getElementById("menuOverlay");
  const burger = document.getElementById("hamburger");

  function setMenu(open) {
    if (!panel || !overlay || !burger) return;
    panel.classList.toggle("active", open);
    overlay.classList.toggle("active", open);
    burger.setAttribute("aria-expanded", open ? "true" : "false");
    burger.innerHTML = open ? "✕" : "☰";
    document.body.style.overflow = open ? "hidden" : "";
  }
  if (burger) burger.addEventListener("click", function () { setMenu(!panel.classList.contains("active")); });
  if (overlay) overlay.addEventListener("click", function () { setMenu(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
  document.querySelectorAll("#mobilePanel a").forEach(function (a) {
    a.addEventListener("click", function () { setMenu(false); });
  });

  /* ---------- Company accordion (mobile) ---------- */
  const ct = document.getElementById("companyToggle");
  const sub = document.getElementById("companySubmenu");
  const ci = document.getElementById("companyIcon");
  if (ct && sub) {
    const toggle = function () {
      const open = sub.style.display === "block";
      sub.style.display = open ? "none" : "block";
      if (ci) ci.textContent = open ? "+" : "−";
      ct.setAttribute("aria-expanded", open ? "false" : "true");
    };
    ct.addEventListener("click", toggle);
    ct.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
  }

  /* ---------- Fade-up on scroll ---------- */
  const fades = document.querySelectorAll(".fade-up");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("show"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    fades.forEach(function (el) { io.observe(el); });
  } else {
    fades.forEach(function (el) { el.classList.add("show"); });
  }

  /* ---------- Counters (handles "50+", "98%", "1.5k") ---------- */
  const counters = document.querySelectorAll(".counter");
  if (counters.length && "IntersectionObserver" in window) {
    const co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        const el = en.target;
        co.unobserve(el);
        const raw = (el.getAttribute("data-target") || el.textContent).trim();
        const m = raw.match(/^([^\d]*)([\d.,]+)(.*)$/);
        if (!m) { el.textContent = raw; return; }
        const prefix = m[1], suffix = m[3];
        const target = parseFloat(m[2].replace(/,/g, ""));
        if (isNaN(target)) { el.textContent = raw; return; }
        const decimals = (m[2].split(".")[1] || "").length;
        const dur = 1400, t0 = performance.now();
        (function tick(now) {
          const p = Math.min((now - t0) / dur, 1);
          const eased = 1 - Math.pow(1 - p, 3);
          el.textContent = prefix + (target * eased).toFixed(decimals) + suffix;
          if (p < 1) requestAnimationFrame(tick);
        })(t0);
      });
    }, { threshold: 0.5 });
    counters.forEach(function (c) { co.observe(c); });
  }

  /* ---------- Resume file name display ---------- */
  const resumeInput = document.getElementById("resumeInput");
  if (resumeInput) {
    resumeInput.addEventListener("change", function () {
      const display = document.getElementById("fileName");
      if (!display) return;
      const f = this.files && this.files[0];
      display.textContent = f ? "✅ Selected File: " + f.name : "";
    });
  }
});