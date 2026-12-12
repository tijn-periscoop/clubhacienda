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
