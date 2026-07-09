'use strict';

/* ══════════════════════════════════════════════════
   ARUN KUMAR YADAV PORTFOLIO — SCRIPT.JS
   All interactive features
══════════════════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', () => {
  initNavbar();
  initHamburger();
  initTheme();
  initTyping();
  initScrollReveal();
  initCounters();
  initProjectFilter();
  initContactForm();
  initBackToTop();
  initActiveNav();
  setYear();
  initSmoothScroll();
});

/* ══ NAVBAR SCROLL ══ */
function initNavbar() {
  const nav = document.getElementById('navbar');
  if (!nav) return;
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 50);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

/* ══ HAMBURGER ══ */
function initHamburger() {
  const btn = document.getElementById('hamburger');
  const links = document.getElementById('navLinks');
  if (!btn || !links) return;

  btn.addEventListener('click', () => {
    const open = links.classList.toggle('open');
    btn.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  });

  links.querySelectorAll('a').forEach(a => {
    a.addEventListener('click', () => {
      links.classList.remove('open');
      btn.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    });
  });

  document.addEventListener('click', e => {
    if (!btn.contains(e.target) && !links.contains(e.target)) {
      links.classList.remove('open');
      btn.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }
  });
}

/* ══ THEME TOGGLE ══ */
function initTheme() {
  const btn = document.getElementById('theme-btn');
  if (!btn) return;
  const saved = localStorage.getItem('ay-theme') || 'dark';
  applyTheme(saved, btn);

  btn.addEventListener('click', () => {
    const next = document.body.classList.contains('light') ? 'dark' : 'light';
    applyTheme(next, btn);
    localStorage.setItem('ay-theme', next);
  });
}
function applyTheme(t, btn) {
  document.body.classList.toggle('light', t === 'light');
  btn.textContent = t === 'dark' ? '☀️' : '🌙';
}

/* ══ TYPING ANIMATION ══ */
function initTyping() {
  const el = document.getElementById('heroTypeText');
  if (!el) return;

  const words = [
    'Generative AI',
    'Full Stack Dev',
    'Python & ML',
    'Flutter Apps',
    'Smart Systems'
  ];

  let wi = 0, ci = 0, del = false, speed = 90;

  function tick() {
    const w = words[wi];
    el.textContent = del ? w.slice(0, ci - 1) : w.slice(0, ci + 1);
    del ? ci-- : ci++;
    speed = del ? 48 : 90;

    if (!del && ci === w.length) { del = true; speed = 1800; }
    if (del && ci === 0) { del = false; wi = (wi + 1) % words.length; speed = 400; }

    setTimeout(tick, speed);
  }
  setTimeout(tick, 800);
}

/* ══ SCROLL REVEAL ══ */
function initScrollReveal() {
  const els = document.querySelectorAll('.reveal');
  const io = new IntersectionObserver(entries => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        const siblings = [...e.target.parentElement.querySelectorAll('.reveal')];
        const idx = siblings.indexOf(e.target);
        setTimeout(() => e.target.classList.add('vis'), idx * 90);
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
  els.forEach(el => io.observe(el));
}



/* ══ ANIMATED COUNTERS ══ */
function initCounters() {
  const nums = document.querySelectorAll('.ms-num');
  if (!nums.length) return;

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const target = parseInt(e.target.getAttribute('data-target'), 10);
        count(e.target, target);
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.5 });

  nums.forEach(n => io.observe(n));
}
function count(el, target) {
  let n = 0;
  const step = Math.ceil(target / 35);
  const t = setInterval(() => {
    n = Math.min(n + step, target);
    el.textContent = n;
    if (n >= target) clearInterval(t);
  }, 40);
}

/* ══ PROJECT FILTER ══ */
function initProjectFilter() {
  const btns = document.querySelectorAll('.pf-btn');
  const items = document.querySelectorAll('.proj-item');
  if (!btns.length) return;

  btns.forEach(btn => {
    btn.addEventListener('click', () => {
      btns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const filter = btn.getAttribute('data-filter');

      items.forEach((item, i) => {
        const cat = item.getAttribute('data-cat');
        const show = filter === 'all' || cat === filter;

        if (show) {
          item.classList.remove('hidden');
          item.style.opacity = '0';
          item.style.transform = 'translateY(16px)';
          item.style.transition = 'opacity 0.38s ease, transform 0.38s ease';
          setTimeout(() => {
            item.style.opacity = '1';
            item.style.transform = 'none';
          }, i * 70);
        } else {
          item.classList.add('hidden');
        }
      });
    });
  });
}

/* ══ CONTACT FORM ══ */
function initContactForm() {
  const form = document.getElementById('contactForm');
  if (!form) return;

  const F = {
    name:    { el: document.getElementById('cfName'),    err: document.getElementById('cfNameErr') },
    email:   { el: document.getElementById('cfEmail'),   err: document.getElementById('cfEmailErr') },
    subject: { el: document.getElementById('cfSubject'), err: document.getElementById('cfSubjectErr') },
    message: { el: document.getElementById('cfMsg'),     err: document.getElementById('cfMsgErr') }
  };

  const success = document.getElementById('cfSuccess');
  const sendBtn = document.getElementById('cfSendBtn');
  const loader  = document.getElementById('cfLoader');

  Object.keys(F).forEach(k => {
    const { el, err } = F[k];
    if (el) {
      el.addEventListener('input',  () => { if (err) err.textContent = ''; el.style.borderColor = ''; });
      el.addEventListener('blur',   () => validate(k, F));
    }
  });

  form.addEventListener('submit', async e => {
    e.preventDefault();
    let ok = true;
    Object.keys(F).forEach(k => { if (!validate(k, F)) ok = false; });
    if (!ok) return;

    sendBtn.disabled = true;
    loader.classList.add('show');
    sendBtn.querySelector('i').style.display = 'none';

    await new Promise(r => setTimeout(r, 1600));

    loader.classList.remove('show');
    sendBtn.querySelector('i').style.display = '';
    sendBtn.disabled = false;
    form.reset();

    if (success) {
      success.classList.add('show');
      setTimeout(() => success.classList.remove('show'), 5000);
    }
  });
}

function validate(k, F) {
  const { el, err } = F[k];
  if (!el || !err) return true;
  const v = el.value.trim();
  let msg = '';

  if (k === 'name')    { if (!v) msg = 'Name required.'; else if (v.length < 2) msg = 'At least 2 chars.'; }
  if (k === 'email')   { if (!v) msg = 'Email required.'; else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) msg = 'Invalid email.'; }
  if (k === 'subject') { if (!v) msg = 'Subject required.'; }
  if (k === 'message') { if (!v) msg = 'Message required.'; else if (v.length < 10) msg = 'At least 10 chars.'; }

  err.textContent = msg;
  el.style.borderColor = msg ? '#f87171' : '';
  return !msg;
}

/* ══ BACK TO TOP ══ */
function initBackToTop() {
  const btn = document.getElementById('btt');
  if (!btn) return;
  window.addEventListener('scroll', () => btn.classList.toggle('show', window.scrollY > 400), { passive: true });
  btn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
}

/* ══ ACTIVE NAV LINK ══ */
function initActiveNav() {
  const sections = document.querySelectorAll('section[id]');
  const links = document.querySelectorAll('.nav-links a');
  if (!sections.length) return;

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const id = e.target.id;
        links.forEach(l => {
          l.style.color = l.getAttribute('href') === `#${id}` ? 'var(--a1)' : '';
        });
      }
    });
  }, { threshold: 0.45 });

  sections.forEach(s => io.observe(s));
}

/* ══ SMOOTH SCROLL ══ */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const tgt = document.querySelector(a.getAttribute('href'));
      if (tgt) {
        e.preventDefault();
        const top = tgt.getBoundingClientRect().top + window.scrollY - 80;
        window.scrollTo({ top, behavior: 'smooth' });
      }
    });
  });
}

/* ══ FOOTER YEAR ══ */
function setYear() {
  const el = document.getElementById('ftYear');
  if (el) el.textContent = new Date().getFullYear();
}