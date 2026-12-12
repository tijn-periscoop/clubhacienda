// Switch Club <-> Festival met wipe-overgang, menu, reveal-on-scroll
(function () {
  const wipe = document.querySelector('.wipe');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Binnenkomst via de switch: wipe laten wegschuiven
  try {
    if (sessionStorage.getItem('ch-switch') === '1' && wipe && !reduce) {
      wipe.classList.add('enter');
    }
    sessionStorage.removeItem('ch-switch');
  } catch (e) {}

  document.querySelectorAll('.switch').forEach((sw) => {
    sw.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', (ev) => {
        if (a.classList.contains('active')) { ev.preventDefault(); return; }
        if (reduce) return;
        ev.preventDefault();
        const target = a.dataset.target;
        sw.dataset.active = target;
        sw.querySelectorAll('a').forEach((x) => x.classList.toggle('active', x === a));
        try { sessionStorage.setItem('ch-switch', '1'); } catch (e) {}
        if (wipe) {
          wipe.classList.remove('enter');
          wipe.classList.toggle('to-club', target === 'club');
          setTimeout(() => wipe.classList.add('go'), 260);
          setTimeout(() => { location.href = a.href; }, 780);
        } else {
          location.href = a.href;
        }
      });
    });
  });

  // Menu
  const menu = document.querySelector('.menu');
  document.querySelectorAll('[data-menu]').forEach((b) =>
    b.addEventListener('click', () => {
      menu.classList.toggle('open');
      document.body.style.overflow = menu.classList.contains('open') ? 'hidden' : '';
    })
  );
  menu && menu.querySelectorAll('a').forEach((a) =>
    a.addEventListener('click', () => { menu.classList.remove('open'); document.body.style.overflow = ''; })
  );

  // Reveal
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  // Newsletter (placeholder)
  document.querySelectorAll('.signup').forEach((f) =>
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      const b = f.querySelector('button');
      b.textContent = 'Thanks!';
    })
  );
})();

// CHF27-logo: één uitgerekte letter per rij, loopt door het woord
(function () {
  document.querySelectorAll('[data-chf]').forEach((el) => {
    const text = el.dataset.chf;
    const rows = parseInt(el.dataset.rows || '3', 10);
    el.innerHTML = '';
    const rowEls = [];
    for (let r = 0; r < rows; r++) {
      const row = document.createElement('div');
      row.className = 'chf-row';
      [...text].forEach((ch) => { const s = document.createElement('span'); s.textContent = ch; row.appendChild(s); });
      el.appendChild(row); rowEls.push(row);
    }
    let step = 0;
    function layout() {
      rowEls.forEach((row, r) => {
        const spans = [...row.children];
        spans.forEach((s) => { s.style.transition = 'none'; s.style.transform = ''; s.style.marginRight = ''; });
      });
      const widths = [...rowEls[0].children].map((s) => s.getBoundingClientRect().width);
      const sum = widths.reduce((a, b) => a + b, 0);
      const target = sum * 1.32;
      requestAnimationFrame(() => apply(widths, sum, target));
      el._m = { widths, sum, target };
    }
    function apply(widths, sum, target) {
      rowEls.forEach((row, r) => {
        const i = (step + r) % text.length;
        [...row.children].forEach((s, j) => {
          s.style.transition = '';
          if (j === i) {
            const k = (target - (sum - widths[j])) / widths[j];
            s.style.transform = `scaleX(${k})`;
            s.style.marginRight = `${widths[j] * (k - 1)}px`;
          } else { s.style.transform = 'scaleX(1)'; s.style.marginRight = '0px'; }
        });
      });
    }
    const go = () => { layout(); };
    (document.fonts ? document.fonts.ready : Promise.resolve()).then(go);
    window.addEventListener('resize', go);
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      setInterval(() => { step = (step + 1) % text.length; const m = el._m; if (m) apply(m.widths, m.sum, m.target); }, 650);
    }
  });
})();

// Festival hero: alles boven de cursor wordt horizontaal motion-blurred
(function () {
  const hero = document.querySelector('[data-mblur]');
  if (!hero) return;
  const layer = hero.querySelector('.blur-layer');
  const base = hero.querySelector('.v-base');
  const blur = hero.querySelector('.v-blur');
  // video's synchroon houden
  setInterval(() => { if (base && blur && Math.abs(base.currentTime - blur.currentTime) > 0.12) blur.currentTime = base.currentTime; }, 500);
  const canHover = window.matchMedia('(hover: hover)').matches;
  let target = canHover ? 0 : 50, cur = 0;
  if (canHover) {
    hero.addEventListener('mousemove', (e) => {
      const r = hero.getBoundingClientRect();
      target = Math.max(0, Math.min(100, ((e.clientY - r.top) / r.height) * 100));
    });
    hero.addEventListener('mouseenter', (e) => { const r = hero.getBoundingClientRect(); target = ((e.clientY - r.top) / r.height) * 100; });
    hero.addEventListener('mouseleave', () => { target = 0; });
  }
  (function tick() {
    cur += (target - cur) * 0.12;
    layer.style.clipPath = `inset(0 0 ${100 - cur}% 0)`;
    requestAnimationFrame(tick);
  })();
})();

// Last editions: filter + cursor-preview
(function () {
  const list = document.querySelector('.ed-list');
  if (!list) return;
  const btns = document.querySelectorAll('.filters button');
  const count = document.querySelector('.filters .count');
  function apply(city) {
    let n = 0;
    list.querySelectorAll('.ed').forEach((r) => { const show = city === 'all' || r.dataset.city === city; r.classList.toggle('hide', !show); if (show) n++; });
    list.querySelectorAll('.ed-year').forEach((y) => {
      let el = y.nextElementSibling, any = false;
      while (el && !el.classList.contains('ed-year')) { if (!el.classList.contains('hide')) any = true; el = el.nextElementSibling; }
      y.style.display = any ? '' : 'none';
    });
    if (count) count.textContent = n + ' editions';
  }
  btns.forEach((b) => b.addEventListener('click', () => { btns.forEach((x) => x.classList.toggle('on', x === b)); apply(b.dataset.city); }));
  apply('all');
  const prev = document.querySelector('.cursor-preview');
  const img = prev && prev.querySelector('img');
  if (!prev) return;
  list.querySelectorAll('.ed').forEach((r) => {
    r.addEventListener('mouseenter', () => { img.src = r.dataset.img; prev.classList.add('on'); });
    r.addEventListener('mouseleave', () => prev.classList.remove('on'));
  });
  window.addEventListener('mousemove', (e) => { prev.style.left = e.clientX + 'px'; prev.style.top = e.clientY + 'px'; });
})();

// YouTube: pas tonen als de video draait (verbergt de YouTube-titel bij het laden)
document.querySelectorAll('[data-yt] iframe').forEach((f) => {
  f.addEventListener('load', () => setTimeout(() => f.parentElement.classList.add('ready'), 2200));
});

// Day / night + klok (Europe/Amsterdam)
(function () {
  const root = document.documentElement;
  const btns = document.querySelectorAll('[data-theme-toggle]');
  function label() {
    const night = root.dataset.theme === 'dark';
    btns.forEach((b) => { b.setAttribute('aria-label', night ? 'Switch to day mode' : 'Switch to night mode'); b.title = night ? 'Day' : 'Night'; });
  }
  if (!root.dataset.theme) root.dataset.theme = 'light';
  label();
  btns.forEach((b) => b.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('ch-theme', root.dataset.theme); } catch (e) {}
    label();
  }));
  const clocks = document.querySelectorAll('[data-clock]');
  function tick() {
    const now = new Date();
    const t = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', hourCycle: 'h23', timeZone: 'Europe/Amsterdam' }).format(now);
    let off = 'UTC+1';
    try {
      const p = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Amsterdam', timeZoneName: 'shortOffset' }).formatToParts(now).find((x) => x.type === 'timeZoneName');
      if (p) off = p.value.replace('GMT', 'UTC');
    } catch (e) {}
    clocks.forEach((c) => { c.textContent = t + ' ' + off; });
  }
  tick(); setInterval(tick, 10000);
})();
