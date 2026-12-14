/* Progressive enhancements; never persist or infer approvals. */
(() => {
  'use strict';
  const main = document.querySelector('main');
  if (!main) return;
  main.querySelectorAll('table').forEach(table => {
    const scroll = document.createElement('div');
    scroll.className = 'ux-table-scroll';
    scroll.setAttribute('role', 'region');
    scroll.setAttribute('aria-label', 'Tabla de datos; desplaza horizontalmente si es necesario');
    scroll.tabIndex = 0;
    table.before(scroll); scroll.append(table);
  });
  document.querySelectorAll('.fb textarea').forEach(t => t.setAttribute('aria-label', 'Comentario sobre esta pieza'));
  const overlay = document.getElementById('modal-overlay');
  let returnFocus = null;
  window.openPreview = button => {
    const piece = button.closest('article') || button.closest('details');
    if (!piece || !overlay) return;
    returnFocus = button;
    const clone = piece.cloneNode(true);
    clone.querySelectorAll('[id]').forEach(el => el.removeAttribute('id'));
    clone.removeAttribute('id');
    clone.querySelectorAll('.pv').forEach(el => el.remove());
    if (clone.matches('details')) clone.open = true;
    clone.querySelectorAll('details').forEach(el => el.open = true);
    document.getElementById('modal-body').replaceChildren(clone);
    overlay.classList.add('open');
    document.body.style.overflow = 'hidden';
    main.inert = true;
    document.querySelector('.nav').inert = true;
    overlay.querySelector('.modal-close').focus();
  };
  window.closePreview = () => {
    if (!overlay || !overlay.classList.contains('open')) return;
    overlay.classList.remove('open');
    document.getElementById('modal-body').replaceChildren();
    document.body.style.overflow = '';
    main.inert = false;
    document.querySelector('.nav').inert = false;
    returnFocus?.focus();
  };
  overlay?.addEventListener('keydown', e => {
    if (e.key !== 'Tab') return;
    const focusable = [...overlay.querySelectorAll('button, a[href], textarea, input, summary')].filter(el => el.getClientRects().length && !el.disabled);
    const first = focusable[0], last = focusable.at(-1);
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last?.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first?.focus(); }
  });
  // Menú hamburguesa en celular: el botón se inyecta acá para no tocar el
  // HTML de las 18 páginas; ux.css lo muestra solo hasta 700px de ancho.
  const nav = document.querySelector('.nav');
  const navWrap = nav?.querySelector('.wrap');
  if (nav && navWrap) {
    const toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'nav-toggle';
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Abrir menú');
    toggle.innerHTML = '<span aria-hidden="true">☰</span> Menu';
    navWrap.id = 'nav-menu';
    toggle.setAttribute('aria-controls', 'nav-menu');
    nav.prepend(toggle);
    const setOpen = open => {
      nav.classList.toggle('nav-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
    };
    toggle.addEventListener('click', () => setOpen(!nav.classList.contains('nav-open')));
    navWrap.addEventListener('click', e => { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') setOpen(false); });
    window.matchMedia('(min-width: 701px)').addEventListener('change', e => { if (e.matches) setOpen(false); });
  }
  // Visor de carrusel: flechas y contador. El swipe en sí es scroll nativo
  // con scroll-snap (CSS), así funciona con el dedo y con el mouse, también
  // dentro del modal, que clona la pieza (delegación, sin init por pieza).
  const slideOffset = (track, slide) => slide.offsetLeft - track.firstElementChild.offsetLeft;
  const activeSlide = track => {
    const slides = [...track.children];
    return slides.reduce((nearest, slide, index) =>
      Math.abs(track.scrollLeft - slideOffset(track, slide)) <
        Math.abs(track.scrollLeft - slideOffset(track, slides[nearest])) ? index : nearest, 0);
  };
  const moveSlide = (track, direction) => {
    const target = track.children[activeSlide(track) + direction];
    if (!target) return;
    const behavior = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth';
    track.scrollTo({ left: slideOffset(track, target), behavior });
  };
  document.addEventListener('click', e => {
    const btn = e.target.closest('.swipe-prev, .swipe-next');
    if (!btn) return;
    const swipe = btn.closest('.swipe');
    const track = swipe?.querySelector('.slides');
    if (!track) return;
    moveSlide(track, btn.classList.contains('swipe-next') ? 1 : -1);
  });
  document.addEventListener('keydown', e => {
    if (!e.target.matches?.('.slides') || !['ArrowLeft', 'ArrowRight'].includes(e.key)) return;
    e.preventDefault();
    moveSlide(e.target, e.key === 'ArrowRight' ? 1 : -1);
  });
  document.addEventListener('scroll', e => {
    const track = e.target;
    if (!track.classList?.contains('slides')) return;
    const swipe = track.closest('.swipe');
    const count = swipe?.querySelector('.swipe-count');
    if (!count) return;
    const total = track.children.length;
    const current = `${activeSlide(track) + 1} / ${total}`;
    if (count.textContent !== current) count.textContent = current;
  }, true);
  const path = location.pathname.split('/').pop();
  if (path === 'calendario-noviembre.html' || path === 'guiones.html' || path === 'graficas.html') {
    const container = path === 'calendario-noviembre.html' ? main.querySelector('.cal') : path === 'graficas.html' ? main.querySelector('.grid') : main.querySelector('section .wrap');
    const items = [...container.children].filter(el => el.matches('article, details'));
    const controls = document.createElement('div');
    controls.className = 'ux-filters';
    controls.innerHTML = '<label>Buscar contenido<input type="search" placeholder="Tratamiento, título o fecha…" aria-label="Buscar contenido"></label><p class="ux-meta" role="status" aria-live="polite"></p>';
    if (path === 'guiones.html') items[0]?.before(controls); else container.before(controls);
    const input = controls.querySelector('input'), status = controls.querySelector('[role=status]');
    const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const empty = document.createElement('p'); empty.className = 'ux-empty'; empty.hidden = true; empty.textContent = 'No hay coincidencias. Prueba otro tratamiento o título.'; container.after(empty);
    const filter = () => {
      let visible = 0;
      items.forEach(el => { el.hidden = !norm(el.textContent).includes(norm(input.value.trim())); if (!el.hidden) visible++; });
      status.textContent = `${visible} de ${items.length} piezas`; empty.hidden = visible > 0;
    };
    input.addEventListener('input', filter); filter();
  }
})();
