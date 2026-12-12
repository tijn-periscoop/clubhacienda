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
      setInterval(() => { step = (step + 1) % text.length; const m = el._m; if (m) apply(m.widths, m.sum, m.target); }, 1600);
    }
  });
})();
