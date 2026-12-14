/* Calendar: month view of every post, read from the same Supabase table as
   Approvals (piezas). Only the post name, where it goes and its status; no
   images. Each post links to its card in Approvals. Read-only. */
(() => {
  'use strict';
  const app = document.getElementById('mc-app');
  if (!app) return;
  const cfg = window.MAM_SUPABASE;
  if (!window.supabase || !cfg) { app.textContent = 'The calendar couldn’t load. Check your connection and reload the page.'; return; }
  const db = window.supabase.createClient(cfg.url, cfg.key, {
    auth: { flowType: 'implicit', persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });

  const MESES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const DIAS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const ESTADOS = { 'pendiente': 'To review', 'aprobada': 'Approved', 'con cambios': 'Changes requested' };
  const TIPOS = { carrusel: 'Carousel', reel: 'Reel', spark: 'Spark Reel', imagen: 'Image', anuncio: 'Image' };
  // YouTube: Shorts for videos, Community posts for images and carousels (up to 10).
  const REDES = [[/instagram|\big\b/i, 'Instagram'], [/facebook|\bfb\b/i, 'Facebook'], [/tiktok/i, 'TikTok'],
    [/youtube\s*(comunidad|community)/i, 'YouTube Community'], [/youtube\s*shorts/i, 'YouTube Shorts'],
    [/youtube(?!\s*(comunidad|community|shorts))|\byt\b/i, 'YouTube']];

  function el(tag, attrs, ...kids) {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v == null || v === false) continue;
      if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else n.setAttribute(k, v === true ? '' : v);
    }
    for (const k of kids.flat(Infinity)) if (k != null && k !== false) n.append(k.nodeType ? k : String(k));
    return n;
  }
  const tipoDe = p => {
    const t = String(p.tipo || '').toLowerCase(), titulo = String(p.titulo || '').trim().toLowerCase();
    if (/spark/.test(t) || titulo.startsWith('spark reel')) return 'spark';
    if (t === 'reel' || titulo.startsWith('reel')) return 'reel';
    if (t === 'anuncio' || titulo.startsWith('imagen fija')) return 'imagen';
    return 'carrusel';
  };
  // "Carrusel · E1 · Morpheus8: Myth or Fact?" -> "Morpheus8: Myth or Fact?"
  const nombreDe = p => String(p.titulo || 'Untitled')
    .replace(/^(carrusel|reel|spark reel|imagen fija|anuncio)\s*·\s*/i, '')
    .replace(/^[A-Z]\d{1,2}\s*·\s*/, '').trim();
  const redesDe = p => { const r = String(p.red || ''); const out = REDES.filter(([re]) => re.test(r)).map(([, n]) => n); return out.length ? out : (r ? [r] : []); };
  const enlaceDe = p => 'aprobaciones.html#p-' + encodeURIComponent(p.codigo || p.fecha);
  const claveMes = f => f.slice(0, 7);
  const hoyISO = () => { const d = new Date(); return new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };

  const state = { piezas: [], mes: null };

  function item(p) {
    const est = p.estado || 'pendiente';
    return el('li', { class: 'mc-item est-' + est.replace(/\s+/g, '-') },
      el('a', { href: enlaceDe(p) },
        el('span', { class: 'mc-tipo' }, TIPOS[tipoDe(p)]),
        el('span', { class: 'mc-nombre' }, nombreDe(p)),
        el('span', { class: 'mc-redes' }, redesDe(p).join(' · ')),
        el('span', { class: 'mc-estado' }, ESTADOS[est] || est)));
  }

  function render() {
    const meses = [...new Set(state.piezas.map(p => claveMes(p.fecha)))].sort();
    if (!meses.length) { app.replaceChildren(el('p', { class: 'ux-meta' }, 'No posts yet.')); return; }
    if (!state.mes || !meses.includes(state.mes)) {
      const actual = claveMes(hoyISO());
      state.mes = meses.includes(actual) ? actual : (meses.find(m => m > actual) || meses[meses.length - 1]);
    }
    const i = meses.indexOf(state.mes);
    const [y, m] = state.mes.split('-').map(Number);
    const delMes = state.piezas.filter(p => claveMes(p.fecha) === state.mes);
    const porDia = {};
    for (const p of delMes) (porDia[p.fecha] ||= []).push(p);
    const cuenta = e => delMes.filter(p => (p.estado || 'pendiente') === e).length;

    const ir = d => { state.mes = meses[i + d]; render(); app.querySelector('.mc-mes h2')?.focus(); };
    const cabecera = el('div', { class: 'mc-mes' },
      el('button', { type: 'button', class: 'mc-flecha', 'aria-label': 'Previous month', disabled: i === 0, onclick: () => ir(-1) }, '‹'),
      el('h2', { tabindex: '-1' }, `${MESES[m - 1]} ${y}`),
      el('button', { type: 'button', class: 'mc-flecha', 'aria-label': 'Next month', disabled: i === meses.length - 1, onclick: () => ir(1) }, '›'));
    const resumen = el('p', { class: 'mc-resumen' },
      `${delMes.length} posts · ${cuenta('pendiente')} to review · ${cuenta('con cambios')} with changes requested · ${cuenta('aprobada')} approved`);

    // Grid Monday–Sunday. On a phone it becomes a list of the days that have posts.
    const primero = new Date(y, m - 1, 1), dias = new Date(y, m, 0).getDate();
    const hueco = (primero.getDay() + 6) % 7, hoy = hoyISO();
    const celdas = [];
    for (let k = 0; k < hueco; k++) celdas.push(el('div', { class: 'mc-dia vacio', 'aria-hidden': 'true' }));
    for (let d = 1; d <= dias; d++) {
      const f = `${state.mes}-${String(d).padStart(2, '0')}`, lista = porDia[f] || [];
      const fecha = new Date(y, m - 1, d);
      celdas.push(el('div', { class: 'mc-dia' + (lista.length ? '' : ' libre') + (f === hoy ? ' hoy' : ''), role: 'listitem' },
        el('p', { class: 'mc-num' },
          el('span', { class: 'mc-sem' }, DIAS[(fecha.getDay() + 6) % 7] + ' '), String(d)),
        lista.length ? el('ul', {}, lista.map(item)) : null));
    }
    app.replaceChildren(cabecera, resumen,
      el('div', { class: 'mc-semana', 'aria-hidden': 'true' }, DIAS.map(d => el('span', {}, d))),
      el('div', { class: 'mc-grilla', role: 'list', 'aria-label': `Posts in ${MESES[m - 1]} ${y}` }, celdas));
  }

  async function cargar() {
    const { data, error } = await db.from('piezas').select('id, codigo, fecha, titulo, red, tipo, estado').order('fecha');
    if (error) { app.replaceChildren(el('p', { class: 'ux-meta', role: 'alert' }, 'We couldn’t load the calendar. Reload the page.')); return; }
    state.piezas = (data || []).filter(p => /^\d{4}-\d{2}-\d{2}$/.test(p.fecha || ''));
    render();
  }

  async function iniciar() {
    const { data: { session } } = await db.auth.getSession();
    if (!session) {
      app.replaceChildren(el('div', { class: 'mc-login' },
        el('p', {}, 'Sign in to see the calendar. It shows the same posts as Approvals.'),
        el('a', { class: 'ux-button primary', href: 'aprobaciones.html' }, 'Sign in on Approvals')));
      return;
    }
    cargar();
  }
  iniciar();
})();
