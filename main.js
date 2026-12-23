{
  const root = document.documentElement;
  root.classList.add('js');
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;

  // Light / dark mode: follows the system until the visitor picks one, then remembers it
  const themeBtn = document.querySelector('.theme-toggle');
  const metaThemes = document.querySelectorAll('meta[name="theme-color"]');
  const applyTheme = t => {
    root.dataset.theme = t;
    themeBtn.setAttribute('aria-label', t === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
    metaThemes.forEach(m => m.setAttribute('content', t === 'dark' ? '#0a0a0b' : '#f3f2ef'));
  };
  applyTheme(root.dataset.theme || 'dark');
  themeBtn.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('rr-theme', next); } catch (e) {}
  });
  matchMedia('(prefers-color-scheme: light)').addEventListener('change', e => {
    let saved = null;
    try { saved = localStorage.getItem('rr-theme'); } catch (err) {}
    if (!saved) applyTheme(e.matches ? 'light' : 'dark');
  });

  // Mobile menu
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('nav');
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }));

  // Header turns to frosted glass once you scroll past the top
  const header = document.querySelector('.site-header');
  const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 24);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Neon background: full glow in the hero, fading to a faint outline as you scroll into the content
  const hero = document.querySelector('.hero');
  let neonTick = false;
  const setNeon = () => {
    neonTick = false;
    const span = Math.max(1, (hero ? hero.offsetHeight : window.innerHeight) * 0.75);
    const k = Math.min(1, Math.max(0, 1 - window.scrollY / span));
    document.documentElement.style.setProperty('--neon-k', (k * k * (3 - 2 * k)).toFixed(3));
  };
  setNeon();
  window.addEventListener('scroll', () => { if (!neonTick) { neonTick = true; requestAnimationFrame(setNeon); } }, { passive: true });
  window.addEventListener('resize', setNeon, { passive: true });

  // Pause button for the moving background (remembered; not needed when reduced motion is on)
  const motionBtn = document.querySelector('[data-motion]');
  const setStill = off => { root.classList.toggle('still', off); motionBtn.textContent = off ? 'Play background motion' : 'Pause background motion'; };
  let still = false;
  try { still = localStorage.getItem('rr-motion') === 'off'; } catch (e) {}
  motionBtn.hidden = reduceMotion;
  setStill(still);
  motionBtn.addEventListener('click', () => {
    still = !still; setStill(still);
    try { still ? localStorage.setItem('rr-motion', 'off') : localStorage.removeItem('rr-motion'); } catch (e) {}
  });

  // Glass tabs: one pill slides behind the active tab, and to whichever tab is hovered
  document.querySelectorAll('[data-glass-tabs]').forEach(bar => {
    const pill = document.createElement('span');
    pill.className = 'glass-tabs__pill';
    pill.setAttribute('aria-hidden', 'true');
    bar.prepend(pill);
    bar.classList.add('has-pill');
    const moveTo = tab => {
      if (!tab || !tab.offsetWidth) { pill.style.opacity = '0'; return; }
      pill.style.opacity = '1';
      pill.style.width = tab.offsetWidth + 'px';
      pill.style.transform = `translateX(${tab.offsetLeft}px)`;
    };
    const rest = () => moveTo(bar.querySelector('.is-active'));
    if (finePointer && !bar.hasAttribute('data-tablist')) {
      bar.querySelectorAll('.glass-tabs__tab').forEach(t => t.addEventListener('mouseenter', () => moveTo(t)));
      bar.addEventListener('mouseleave', rest);
    }
    bar.addEventListener('tabchange', rest);
    const ro = new ResizeObserver(rest);
    ro.observe(bar); bar.querySelectorAll('.glass-tabs__tab').forEach(t => ro.observe(t));
    rest();
  });

  // The active menu tab follows the section on screen
  const navBars = document.querySelectorAll('.nav, .dock');
  const spy = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    navBars.forEach(bar => {
      bar.querySelectorAll('[data-sec]').forEach(a => {
        const on = a.dataset.sec === e.target.id;
        a.classList.toggle('is-active', on);
        on ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current');
      });
      bar.dispatchEvent(new Event('tabchange'));
    });
  }), { rootMargin: '-45% 0px -54% 0px' });
  document.querySelectorAll('main section[id]').forEach(s => spy.observe(s));

  // Service tabs: click or arrow keys. Hidden panels can still be found with the browser's search.
  document.querySelectorAll('[data-tabs]').forEach(box => {
    const bar = box.querySelector('[role="tablist"]');
    const tabs = [...box.querySelectorAll('[role="tab"]')], panels = [...box.querySelectorAll('[role="tabpanel"]')];
    const pick = (i, focus) => {
      tabs.forEach((t, n) => {
        const on = n === i;
        t.classList.toggle('is-active', on);
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        on ? panels[n].removeAttribute('hidden') : panels[n].setAttribute('hidden', 'until-found');
      });
      if (focus) tabs[i].focus({ preventScroll: true });
      bar.scrollTo({ left: tabs[i].offsetLeft - (bar.clientWidth - tabs[i].offsetWidth) / 2, behavior: reduceMotion ? 'auto' : 'smooth' });
      bar.dispatchEvent(new Event('tabchange'));
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => pick(i));
      t.addEventListener('keydown', e => {
        const to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault();
        pick((to + tabs.length) % tabs.length, true);
      });
      panels[i].addEventListener('beforematch', () => pick(i));
    });
  });

  // Hero examples: previous, next and "1 / 3"
  document.querySelectorAll('[data-feat]').forEach(box => {
    const slides = [...box.querySelectorAll('.slide')], [prev, next] = box.querySelectorAll('.feat-nav button'), count = box.querySelector('.feat-nav span');
    let at = 0;
    const go = by => {
      slides[at].hidden = true;
      at = (at + by + slides.length) % slides.length;
      slides[at].hidden = false;
      count.textContent = `${at + 1} / ${slides.length}`;
    };
    prev.addEventListener('click', () => go(-1));
    next.addEventListener('click', () => go(1));
  });

  // "Request a quote" on a service picks that service in the form
  document.querySelectorAll('[data-service]').forEach(a => a.addEventListener('click', () => {
    document.querySelector('#quote-form [name="service"]').value = a.dataset.service;
  }));

  // Split headlines into words so they can rise in one after another
  document.querySelectorAll('.split').forEach(el => {
    let i = 0;
    const wrapWords = node => {
      [...node.childNodes].forEach(child => {
        if (child.nodeType === 3) {
          const frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.append(' '); return; }
            const w = document.createElement('span'); w.className = 'w';
            const inner = document.createElement('span'); inner.textContent = part; inner.style.setProperty('--i', i++);
            w.append(inner); frag.append(w);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1) {
          wrapWords(child);
        }
      });
    };
    el.setAttribute('aria-label', el.textContent.replace(/\s+/g, ' ').trim());
    wrapWords(el);
    [...el.children].forEach(c => c.setAttribute('aria-hidden', 'true'));
  });

  // The hero headline animates in straight away
  const heroTitle = document.querySelector('.hero .split');
  requestAnimationFrame(() => requestAnimationFrame(() => heroTitle && heroTitle.classList.add('in')));

  // Reveal on scroll (fade-up blocks and split headlines)
  const items = document.querySelectorAll('.reveal, .split:not(.hero .split)');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(el => io.observe(el));
  } else {
    items.forEach(el => el.classList.add('in'));
  }

  // Magnetic buttons: pills lean toward the cursor (mouse only)
  if (finePointer && !reduceMotion) {
    document.querySelectorAll('.magnetic').forEach(btn => {
      btn.addEventListener('pointermove', e => {
        const r = btn.getBoundingClientRect();
        btn.style.setProperty('--mx', `${(e.clientX - r.left - r.width / 2) * 0.25}px`);
        btn.style.setProperty('--my', `${(e.clientY - r.top - r.height / 2) * 0.35}px`);
      });
      btn.addEventListener('pointerleave', () => {
        btn.style.setProperty('--mx', '0px');
        btn.style.setProperty('--my', '0px');
      });
    });
  }

  // Footer year
  document.getElementById('year').textContent = new Date().getFullYear();

  // Quote form: sends straight to admin@richierprojects.com via FormSubmit.
  // If that fails (offline, service down), falls back to the visitor's email app.
  const form = document.getElementById('quote-form');
  const status = document.getElementById('form-status');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const f = new FormData(form);
    if (f.get('_honey')) return;
    const subject = `Website request: ${f.get('service')} from ${f.get('name')}`;
    const btn = form.querySelector('button[type="submit"]');
    btn.disabled = true;
    status.textContent = 'Sending…';
    try {
      const res = await fetch('https://formsubmit.co/ajax/admin@richierprojects.com', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          name: f.get('name'),
          email: f.get('email'),
          phone: f.get('phone') || '-',
          service: f.get('service'),
          message: f.get('message') || '-',
          _subject: subject,
          _replyto: f.get('email'),
          _template: 'table',
          _captcha: 'false'
        })
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || String(data.success) === 'false') throw new Error(data.message || res.status);
      form.reset();
      status.textContent = 'Thank you! Your request is in our inbox. We’ll reply by email soon.';
    } catch (err) {
      status.innerHTML = 'We couldn’t send that just now, so we’ve opened your email app instead. You can also email <a href="mailto:admin@richierprojects.com">admin@richierprojects.com</a>.';
      const body = `Name: ${f.get('name')}\nEmail: ${f.get('email')}\nPhone: ${f.get('phone') || '-'}\nService: ${f.get('service')}\n\n${f.get('message') || ''}`;
      window.location.href = `mailto:admin@richierprojects.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    } finally {
      btn.disabled = false;
    }
  });
}
