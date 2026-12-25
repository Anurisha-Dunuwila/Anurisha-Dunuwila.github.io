/* Left navigation (mobile toggle + active section), research-focus chips, portfolio filters, lightbox. */
(function () {
  "use strict";

  var header = document.getElementById("header");
  var toggle = document.querySelector(".header-toggle");
  var mobile = window.matchMedia("(max-width: 1199px)");

  // ---- mobile navigation
  function setOpen(open) {
    header.classList.toggle("header-show", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
    toggle.querySelector(".bi").className = "bi bi-" + (open ? "x" : "list");
  }
  toggle.addEventListener("click", function () { setOpen(!header.classList.contains("header-show")); });
  header.querySelectorAll(".navmenu a").forEach(function (a) {
    a.addEventListener("click", function () { if (mobile.matches) setOpen(false); });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && header.classList.contains("header-show")) setOpen(false);
  });

  // ---- highlight the nav link of the section in view; show the back-to-top button
  var links = Array.prototype.slice.call(document.querySelectorAll(".navmenu a"));
  var sections = links.map(function (a) { return document.querySelector(a.getAttribute("href")); });
  var scrollTop = document.getElementById("scroll-top");
  function onScroll() {
    var y = window.scrollY + window.innerHeight * 0.3;
    var current = 0;
    sections.forEach(function (s, i) { if (s && s.offsetTop <= y) current = i; });
    if (window.innerHeight + window.scrollY >= document.body.scrollHeight - 4) current = sections.length - 1;
    links.forEach(function (a, i) {
      a.classList.toggle("active", i === current);
      if (i === current) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
    });
    scrollTop.classList.toggle("active", window.scrollY > 120);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("load", onScroll);
  onScroll();

  // ---- research focus chips: scroll to the first project with the tag and highlight every match
  var timer;
  document.querySelectorAll(".chip[data-tag]").forEach(function (chip) {
    chip.addEventListener("click", function (e) {
      var tag = chip.getAttribute("data-tag");
      var matches = Array.prototype.filter.call(document.querySelectorAll("[data-tags]"), function (el) {
        return (" " + el.getAttribute("data-tags") + " ").indexOf(" " + tag + " ") !== -1;
      });
      if (!matches.length) return;
      e.preventDefault();
      document.querySelectorAll(".is-match").forEach(function (el) { el.classList.remove("is-match"); });
      matches.forEach(function (el) { el.classList.add("is-match"); });
      matches[0].scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
      history.replaceState(null, "", "#" + matches[0].id);
      clearTimeout(timer);
      timer = setTimeout(function () { matches.forEach(function (el) { el.classList.remove("is-match"); }); }, 4000);
    });
  });

  // ---- portfolio filters
  var filterButtons = document.querySelectorAll(".portfolio-filters button");
  filterButtons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var f = btn.getAttribute("data-filter");
      filterButtons.forEach(function (b) { b.classList.toggle("filter-active", b === btn); });
      document.querySelectorAll(".portfolio-item").forEach(function (item) {
        item.hidden = !(f === "*" || item.getAttribute("data-filter") === f);
      });
    });
  });

  // ---- lightbox: images in the same data-group can be stepped through
  var box = document.querySelector(".lightbox");
  var boxImg = box.querySelector("img");
  var boxCap = box.querySelector("figcaption");
  var group = [], index = 0;
  function visible(el) { return !el.closest("[hidden]"); }
  function show(i) {
    index = (i + group.length) % group.length;
    var el = group[index];
    var tpl = el.querySelector("template");
    var label = el.getAttribute("aria-label").replace(/^Enlarge: /, "");
    boxImg.src = el.getAttribute("data-src");
    boxImg.alt = label;
    if (tpl) boxCap.innerHTML = tpl.innerHTML; else boxCap.textContent = label;
  }
  document.querySelectorAll("[data-src][data-group]").forEach(function (el) {
    el.addEventListener("click", function () {
      var g = el.getAttribute("data-group");
      group = Array.prototype.filter.call(document.querySelectorAll('[data-group="' + g + '"]'), visible);
      box.classList.toggle("single", group.length < 2);
      show(group.indexOf(el));
      box.showModal();
    });
  });
  box.querySelector(".lb-close").addEventListener("click", function () { box.close(); });
  box.querySelector(".lb-prev").addEventListener("click", function () { show(index - 1); });
  box.querySelector(".lb-next").addEventListener("click", function () { show(index + 1); });
  box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
  box.addEventListener("keydown", function (e) {
    if (group.length < 2) return;
    if (e.key === "ArrowLeft") show(index - 1);
    if (e.key === "ArrowRight") show(index + 1);
  });
  box.addEventListener("close", function () { boxImg.removeAttribute("src"); });
})();
