/* Richie-R Projects: interactions. Plain JS, no build step. */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduceMQ = window.matchMedia('(prefers-reduced-motion: reduce)');
  var darkMQ = window.matchMedia('(prefers-color-scheme: dark)');
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var reduced = reduceMQ.matches;
  var STORAGE_KEY = 'rr-theme';

  /* ------------------------------------------------------------------
     Theme: follows the system by default. The toggle stores an override
     only when it differs from the system; toggling back clears it.
  ------------------------------------------------------------------ */
  var meta = document.querySelector('meta[name="color-scheme"]');
  var toggle = document.querySelector('[data-theme-toggle]');

  function stored() { try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; } }
  function systemTheme() { return darkMQ.matches ? 'dark' : 'light'; }
  function currentTheme() { return root.getAttribute('data-theme') || systemTheme(); }

  function applyTheme(value) { // value: 'light' | 'dark' | null (system)
    if (value) { root.setAttribute('data-theme', value); meta.content = value; }
    else { root.removeAttribute('data-theme'); meta.content = 'light dark'; }
    syncToggle();
  }
  function syncToggle() {
    if (!toggle) return;
    var next = currentTheme() === 'dark' ? 'light' : 'dark';
    toggle.setAttribute('aria-label', 'Switch to ' + next + ' theme');
  }

  function setTheme(target) {
    var override = target === systemTheme() ? null : target;
    try {
      if (override) localStorage.setItem(STORAGE_KEY, override);
      else localStorage.removeItem(STORAGE_KEY);
    } catch (e) { /* storage blocked: still apply for this visit */ }
    applyTheme(override);
  }

  if (toggle) {
    syncToggle();
    toggle.addEventListener('click', function (e) {
      var target = currentTheme() === 'dark' ? 'light' : 'dark';

      if (reduced) { setTheme(target); return; }

      if (document.startViewTransition) {
        var r = toggle.getBoundingClientRect();
        var x = r.left + r.width / 2, y = r.top + r.height / 2;
        var radius = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
        var vt = document.startViewTransition(function () { setTheme(target); });
        vt.ready.then(function () {
          root.animate(
            { clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + radius + 'px at ' + x + 'px ' + y + 'px)'] },
            { duration: 750, easing: 'cubic-bezier(.7,0,.3,1)', pseudoElement: '::view-transition-new(root)' }
          );
        }).catch(function () {});
      } else {
        root.classList.add('theme-fade');
        setTheme(target);
        setTimeout(function () { root.classList.remove('theme-fade'); }, 550);
      }
    });
  }
  // Keep the toggle label right if the system changes, and stay in sync across tabs.
  darkMQ.addEventListener('change', syncToggle);
  window.addEventListener('storage', function (e) {
    if (e.key === STORAGE_KEY) applyTheme(e.newValue === 'light' || e.newValue === 'dark' ? e.newValue : null);
  });

  /* ------------------------------------------------------------------
     Smooth scrolling (Lenis). Skipped for reduced motion.
  ------------------------------------------------------------------ */
  var lenis = null;
  if (!reduced && typeof window.Lenis === 'function') {
    lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true, wheelMultiplier: 1 });
    var raf = function (t) { lenis.raf(t); requestAnimationFrame(raf); };
    requestAnimationFrame(raf);
  }

  var NAV_OFFSET = 0; // sections carry scroll-margin-top, which Lenis already honours
  function scrollToTarget(target) {
    if (lenis) lenis.scrollTo(target, { offset: target === 0 ? 0 : NAV_OFFSET, duration: 1.3 });
    else if (target === 0) window.scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' });
    else target.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' });
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    if (id.length < 2 && id !== '#') return;
    var target = (id === '#' || id === '#top') ? 0 : document.querySelector(id);
    if (target === null) return;
    e.preventDefault();
    closeMenu();
    scrollToTarget(target);
    if (target !== 0) {
      history.replaceState(null, '', id);
      var focusEl = target.matches('section, article') ? target : null;
      if (focusEl) { focusEl.setAttribute('tabindex', '-1'); focusEl.focus({ preventScroll: true }); }
    }
  });

  /* ------------------------------------------------------------------
     Nav: blurred background after scrolling, hide on scroll down.
  ------------------------------------------------------------------ */
  var nav = document.querySelector('.nav');
  var fab = document.querySelector('.wa-fab');
  var lastY = window.scrollY, ticking = false;
  function onScrollNav() {
    var y = window.scrollY;
    nav.classList.toggle('is-scrolled', y > 24);
    if (fab) fab.classList.toggle('is-visible', y > window.innerHeight * 0.6);
    if (!root.classList.contains('menu-open')) {
      var hide = y > 480 && y > lastY + 4;
      var show = y < lastY - 4 || y < 480;
      if (hide) nav.classList.add('is-hidden');
      else if (show) nav.classList.remove('is-hidden');
    }
    lastY = y;
    ticking = false;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScrollNav); }
  }, { passive: true });
  onScrollNav();
  // Never hide the nav while keyboard focus is in it.
  nav.addEventListener('focusin', function () { nav.classList.remove('is-hidden'); });

  // Active section link
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav__links a'));
  if ('IntersectionObserver' in window) {
    var secObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        navLinks.forEach(function (l) {
          var on = l.getAttribute('href') === '#' + en.target.id;
          l.classList.toggle('is-active', on);
          if (on) l.setAttribute('aria-current', 'true'); else l.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    ['about', 'services', 'approach', 'work', 'contact'].forEach(function (id) {
      var el = document.getElementById(id); if (el) secObs.observe(el);
    });
  }

  /* ------------------------------------------------------------------
     Mobile menu
  ------------------------------------------------------------------ */
  var menuBtn = document.querySelector('.menu-toggle');
  var menu = document.getElementById('mobile-menu');
  var menuTimer;
  function openMenu() {
    clearTimeout(menuTimer);
    menu.hidden = false;
    root.classList.add('menu-open');
    if (lenis) lenis.stop();
    menuBtn.setAttribute('aria-expanded', 'true');
    menuBtn.setAttribute('aria-label', 'Close menu');
    nav.classList.remove('is-hidden');
    requestAnimationFrame(function () { requestAnimationFrame(function () { menu.classList.add('is-open'); }); });
    var first = menu.querySelector('a'); if (first) first.focus({ preventScroll: true });
  }
  function closeMenu() {
    if (!menu || menu.hidden) return;
    menu.classList.remove('is-open');
    root.classList.remove('menu-open');
    if (lenis) lenis.start();
    menuBtn.setAttribute('aria-expanded', 'false');
    menuBtn.setAttribute('aria-label', 'Open menu');
    menuTimer = setTimeout(function () { menu.hidden = true; }, 450);
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () { menu.hidden ? openMenu() : closeMenu(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !menu.hidden) { closeMenu(); menuBtn.focus(); }
    });
    // Keep Tab focus inside the open menu + nav bar
    document.addEventListener('focusin', function (e) {
      if (menu.hidden) return;
      if (!menu.contains(e.target) && !nav.contains(e.target)) menuBtn.focus();
    });
    window.matchMedia('(min-width: 960px)').addEventListener('change', function (m) { if (m.matches) closeMenu(); });
  }

  /* ------------------------------------------------------------------
     Reveal on scroll (fade/slide + line-by-line headings)
  ------------------------------------------------------------------ */
  var revealEls = document.querySelectorAll('.reveal, .display, .hero__title, .banner__title');
  if (!reduced && 'IntersectionObserver' in window) {
    var revObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); revObs.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) { revObs.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  }

  // Hero entrance
  requestAnimationFrame(function () { document.querySelector('.hero').classList.add('is-loaded'); });

  /* ------------------------------------------------------------------
     Approach statement: words light up as it scrolls through view.
  ------------------------------------------------------------------ */
  var statement = document.querySelector('[data-scrub]');
  if (statement && !reduced) {
    var words = [];
    var wrapWords = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var s = document.createElement('span'); s.className = 'w'; s.textContent = part;
            words.push(s); frag.appendChild(s);
          });
          node.replaceChild(frag, child);
        } else if (child.nodeType === 1) { wrapWords(child); }
      });
    };
    wrapWords(statement);
    statement.classList.add('is-scrub');
    var lit = -1, sTick = false;
    var updateScrub = function () {
      sTick = false;
      var r = statement.getBoundingClientRect();
      var vh = window.innerHeight;
      var p = (vh * 0.88 - r.top) / (r.height + vh * 0.38);
      p = Math.max(0, Math.min(1, p));
      var n = Math.round(p * words.length);
      if (n === lit) return;
      for (var i = 0; i < words.length; i++) words[i].classList.toggle('on', i < n);
      lit = n;
    };
    window.addEventListener('scroll', function () { if (!sTick) { sTick = true; requestAnimationFrame(updateScrub); } }, { passive: true });
    window.addEventListener('resize', updateScrub);
    updateScrub();
  }

  /* ------------------------------------------------------------------
     Parallax fallback for browsers without scroll-driven animations.
  ------------------------------------------------------------------ */
  var nativeSDA = window.CSS && CSS.supports && CSS.supports('(animation-timeline: view()) and (animation-range: entry)');
  if (!reduced && !nativeSDA) {
    var pItems = [];
    document.querySelectorAll('.work-card__media img').forEach(function (img) { pItems.push({ el: img, kind: 'view', on: false }); });
    var heroMedia = document.querySelector('.hero__media');
    if (heroMedia) pItems.push({ el: heroMedia, kind: 'hero', on: true });
    if ('IntersectionObserver' in window) {
      var pObs = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { pItems.forEach(function (it) { if (it.el === en.target) it.on = en.isIntersecting; }); });
      }, { rootMargin: '10% 0px' });
      pItems.forEach(function (it) { if (it.kind === 'view') pObs.observe(it.el); });
    }
    var pTick = false;
    var updateParallax = function () {
      pTick = false;
      var vh = window.innerHeight;
      pItems.forEach(function (it) {
        if (!it.on) return;
        if (it.kind === 'hero') {
          var p = Math.min(window.scrollY / vh, 1);
          it.el.style.translate = '0 ' + (p * 12).toFixed(2) + '%';
        } else {
          var r = it.el.parentNode.getBoundingClientRect();
          var t = (r.top + r.height) / (vh + r.height); // 1 -> 0 as it scrolls up
          it.el.style.translate = '0 ' + ((0.5 - t) * 12).toFixed(2) + '%';
        }
      });
    };
    window.addEventListener('scroll', function () { if (!pTick) { pTick = true; requestAnimationFrame(updateParallax); } }, { passive: true });
    updateParallax();
  }

  /* ------------------------------------------------------------------
     Magnetic buttons + card spotlight (fine pointers only)
  ------------------------------------------------------------------ */
  if (finePointer && !reduced) {
    document.querySelectorAll('.magnetic').forEach(function (el) {
      var icon = el.querySelector('.btn__icon');
      var frame = null;
      el.addEventListener('pointermove', function (e) {
        if (frame) return;
        frame = requestAnimationFrame(function () {
          frame = null;
          var r = el.getBoundingClientRect();
          var dx = e.clientX - (r.left + r.width / 2);
          var dy = e.clientY - (r.top + r.height / 2);
          el.style.transition = 'transform .25s cubic-bezier(.19,1,.22,1), background-color .35s, color .35s, border-color .35s, box-shadow .45s';
          el.style.transform = 'translate3d(' + (dx * 0.18).toFixed(1) + 'px,' + (dy * 0.28).toFixed(1) + 'px,0)';
          if (icon) icon.style.translate = (dx * 0.1).toFixed(1) + 'px ' + (dy * 0.14).toFixed(1) + 'px';
        });
      });
      el.addEventListener('pointerleave', function () {
        if (frame) { cancelAnimationFrame(frame); frame = null; }
        el.style.transition = 'transform .8s cubic-bezier(.19,1,.22,1), background-color .35s, color .35s, border-color .35s, box-shadow .45s';
        el.style.transform = '';
        if (icon) icon.style.translate = '';
      });
    });

    document.querySelectorAll('.svc-card, .vm__card').forEach(function (card) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    });
  }

  /* ------------------------------------------------------------------
     Quote form: opens WhatsApp or the visitor's email app, prefilled.
  ------------------------------------------------------------------ */
  var form = document.getElementById('quote-form');
  if (form) {
    var status = form.querySelector('.quote__status');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var via = (e.submitter && e.submitter.value) || 'whatsapp';
      var invalid = Array.prototype.filter.call(form.querySelectorAll('[required]'), function (f) { return !f.value.trim(); });
      form.querySelectorAll('.is-invalid').forEach(function (f) { f.classList.remove('is-invalid'); f.removeAttribute('aria-invalid'); });
      var emailField = form.elements.email;
      if (emailField.value && !emailField.checkValidity()) invalid.push(emailField);
      if (invalid.length) {
        invalid.forEach(function (f) { f.classList.add('is-invalid'); f.setAttribute('aria-invalid', 'true'); });
        status.textContent = 'Please fill in your name, phone number and project details' + (invalid.indexOf(emailField) > -1 ? ', and check your email address.' : '.');
        invalid[0].focus();
        return;
      }
      var d = form.elements;
      var msg = "Hi Richie-R Projects, I'd like a quote.\n\n" +
        'Name: ' + d.name.value.trim() + '\n' +
        'Phone: ' + d.phone.value.trim() + '\n' +
        (d.email.value.trim() ? 'Email: ' + d.email.value.trim() + '\n' : '') +
        'Service: ' + d.service.value + '\n\n' +
        'Project details:\n' + d.message.value.trim();

      if (via === 'email') {
        status.textContent = 'Opening your email app…';
        window.location.href = 'mailto:Hlubi.rrc@gmail.com?subject=' + encodeURIComponent('Quote request: ' + d.service.value) + '&body=' + encodeURIComponent(msg);
      } else {
        status.textContent = 'Opening WhatsApp…';
        window.open('https://wa.me/27731560260?text=' + encodeURIComponent(msg), '_blank', 'noopener');
      }
    });
    form.addEventListener('input', function (e) {
      if (e.target.classList.contains('is-invalid') && e.target.value.trim()) {
        e.target.classList.remove('is-invalid'); e.target.removeAttribute('aria-invalid');
      }
    });
  }

  /* Footer year */
  var yr = document.querySelector('[data-year]');
  if (yr) yr.textContent = new Date().getFullYear();
})();
