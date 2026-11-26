(() => {
  const header = document.querySelector('.site-header');
  const nav = document.getElementById('nav');
  const toggle = document.querySelector('.menu-toggle');

  // header-lijn bij scrollen
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 8);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // mobiel menu
  const closeMenu = () => {
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Menu openen');
    document.body.classList.remove('menu-open');
  };
  toggle.addEventListener('click', () => {
    const open = !nav.classList.contains('is-open');
    nav.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Menu sluiten' : 'Menu openen');
    document.body.classList.toggle('menu-open', open);
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMenu));
  window.matchMedia('(min-width: 961px)').addEventListener('change', e => { if (e.matches) closeMenu(); });

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const G = !reduce && window.gsap ? window.gsap : null;

  // megamenu Fotografie: klikken, en op desktop ook hoveren; zacht in- en uitfaden
  const desktop = window.matchMedia('(min-width: 961px) and (hover: hover)');
  const wide = () => window.innerWidth > 960;
  document.querySelectorAll('[data-submenu]').forEach(btn => {
    const menu = document.getElementById(btn.getAttribute('aria-controls'));
    const item = btn.parentElement;
    const parts = menu.querySelectorAll('.mega-grid > li, .mega-side');
    let timer;
    let isOpen = false;
    const set = open => {
      if (open === isOpen) return;
      isOpen = open;
      btn.setAttribute('aria-expanded', String(open));
      header.classList.toggle('mega-open', open && wide());
      if (!G) { menu.classList.toggle('is-open', open); return; }
      G.killTweensOf([menu, ...parts]);
      if (open) {
        menu.classList.add('is-open');
        if (wide()) {
          G.fromTo(menu, { autoAlpha: 0, y: -12 }, { autoAlpha: 1, y: 0, duration: 0.45, ease: 'power3.out' });
          G.fromTo(parts, { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: 0.5, stagger: 0.04, ease: 'power2.out', delay: 0.06 });
        } else {
          G.fromTo(menu, { height: 0, autoAlpha: 0 }, { height: 'auto', autoAlpha: 1, duration: 0.4, ease: 'power2.out' });
          G.fromTo(parts, { autoAlpha: 0, x: -8 }, { autoAlpha: 1, x: 0, duration: 0.35, stagger: 0.03, ease: 'power2.out', delay: 0.05 });
        }
      } else {
        const done = () => { menu.classList.remove('is-open'); G.set([menu, ...parts], { clearProps: 'all' }); };
        if (wide()) G.to(menu, { autoAlpha: 0, y: -8, duration: 0.25, ease: 'power2.in', onComplete: done });
        else G.to(menu, { height: 0, autoAlpha: 0, duration: 0.3, ease: 'power2.inOut', onComplete: done });
      }
    };
    btn.addEventListener('click', e => { e.stopPropagation(); set(desktop.matches ? true : !isOpen); });
    item.addEventListener('mouseenter', () => { if (!desktop.matches) return; clearTimeout(timer); timer = setTimeout(() => set(true), 70); });
    item.addEventListener('mouseleave', () => { if (!desktop.matches) return; clearTimeout(timer); timer = setTimeout(() => set(false), 220); });
    document.addEventListener('click', e => { if (!item.contains(e.target)) set(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen) { set(false); btn.focus(); } });
    item.addEventListener('focusout', e => { if (desktop.matches && !item.contains(e.relatedTarget)) set(false); });
  });

  // subtiele animaties met GSAP (niet bij voorkeur voor minder beweging)
  if (G && window.ScrollTrigger) {
    G.registerPlugin(window.ScrollTrigger);
    const ease = 'power2.out';

    // binnenkomst bovenaan de pagina
    const heroImg = document.querySelector('.hero-a-photo img, .hero-b-photo img, .hero-c-photo img, .page-hero-media img');
    if (heroImg) G.fromTo(heroImg, { scale: 1.07 }, { scale: 1, duration: 1.8, ease: 'power2.out', clearProps: 'transform' });
    const heroText = document.querySelectorAll('.hero-a-panel > *, .hero-b-inner > *, .hero-c-body > *, .page-hero .crumbs, .page-hero-grid > *, .about--page .about-body > *');
    if (heroText.length) G.from(heroText, { autoAlpha: 0, y: 22, duration: 0.9, stagger: 0.08, ease, delay: 0.15, clearProps: 'all' });
    const heroMedia = document.querySelectorAll('.about--page .about-media, .contact-media');
    if (heroMedia.length) G.from(heroMedia, { autoAlpha: 0, y: 30, duration: 1, ease, delay: 0.25, clearProps: 'all' });

    // rustig omhoog faden bij het scrollen, per groep een klein beetje na elkaar
    const sel = ['[data-reveal]', '.tile', '.mosaic figure', '.gallery button', '.price-card', '.price-teaser a', '.logos li', '.trio figure', '.contact-list li', '.other a', '.feature'];
    const items = [...new Set(document.querySelectorAll(sel.join(',')))].filter(el => !el.closest('.site-header') && !el.closest('.about--page') && !el.classList.contains('contact-media'));
    G.set(items, { autoAlpha: 0, y: 26 });
    window.ScrollTrigger.batch(items, {
      start: 'top 92%',
      once: true,
      onEnter: batch => {
        G.to(batch, { autoAlpha: 1, y: 0, duration: 0.9, stagger: 0.07, ease, overwrite: true, clearProps: 'transform' });
        const imgs = batch.filter(el => el.matches('.mosaic figure, .tile, .trio figure, .gallery button')).map(el => el.querySelector('img')).filter(Boolean);
        if (imgs.length) G.fromTo(imgs, { scale: 1.08 }, { scale: 1, duration: 1.4, stagger: 0.07, ease: 'power2.out', clearProps: 'transform' });
      },
    });

    // de foto in hero A beweegt heel licht mee met scrollen
    const heroA = document.querySelector('.hero-a-photo img');
    if (heroA) G.to(heroA, { yPercent: 2.5, ease: 'none', scrollTrigger: { trigger: '.hero-a', start: 'top top', end: 'bottom top', scrub: true } });

    window.addEventListener('load', () => window.ScrollTrigger.refresh());
  }

  // lightbox voor galerijen
  const dlg = document.getElementById('lightbox');
  if (dlg) {
    const img = dlg.querySelector('img');
    const count = dlg.querySelector('.lb-count');
    const buttons = [...document.querySelectorAll('.gallery button')];
    let i = 0;
    const show = n => {
      i = (n + buttons.length) % buttons.length;
      const b = buttons[i];
      img.src = b.dataset.full;
      img.alt = b.querySelector('img').alt;
      count.textContent = `${i + 1} / ${buttons.length}`;
    };
    buttons.forEach((b, n) => b.addEventListener('click', () => { show(n); dlg.showModal(); }));
    dlg.querySelector('.lb-close').addEventListener('click', () => dlg.close());
    dlg.querySelector('.lb-prev').addEventListener('click', () => show(i - 1));
    dlg.querySelector('.lb-next').addEventListener('click', () => show(i + 1));
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') show(i - 1);
      if (e.key === 'ArrowRight') show(i + 1);
    });
    let x0 = null;
    dlg.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    dlg.addEventListener('touchend', e => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }
})();
