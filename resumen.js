/* Resumen (Overview): estado de las aprobaciones en vivo, leído de la misma
   tabla de Supabase que Approvals y Calendar. Solo lectura. */
(() => {
  'use strict';
  const app = document.getElementById('resumen-app');
  if (!app) return;
  const cfg = window.MAM_SUPABASE;
  if (!window.supabase || !cfg) { app.textContent = 'No se pudo cargar el resumen. Revisa la conexión y vuelve a abrir la página.'; return; }
  const db = window.supabase.createClient(cfg.url, cfg.key, {
    auth: { flowType: 'implicit', persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });
  const MARCA = /\[(?:CONFIRMAR|CONFIRM|NEEDS REAL PHOTO)\b[^\]]*\]/i;
  const MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];

  function el(tag, attrs, ...kids) {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) if (v != null && v !== false) n.setAttribute(k, v);
    for (const k of kids.flat(Infinity)) if (k != null && k !== false) n.append(k.nodeType ? k : String(k));
    return n;
  }
  const nombreDe = p => String(p.titulo || 'Sin título')
    .replace(/^(carrusel|reel|spark reel|imagen fija|anuncio)\s*·\s*/i, '').replace(/^[A-Z]\d{1,2}\s*·\s*/, '').trim();
  const fechaCorta = f => { const [, m, d] = f.split('-').map(Number); return `${d} ${MESES[m - 1]}`; };
  const hoyISO = () => { const d = new Date(); return new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };
  const enlaceDe = p => 'aprobaciones.html#p-' + encodeURIComponent(p.codigo || p.fecha);

  async function cargar() {
    const { data, error } = await db.from('piezas').select('id, codigo, fecha, titulo, estado, copy').order('fecha');
    if (error) { app.replaceChildren(el('p', { class: 'ux-meta', role: 'alert' }, 'No se pudieron leer las aprobaciones. Recarga la página.')); return; }
    const hoy = hoyISO(), en7 = new Date(Date.now() + 7 * 864e5).toISOString().slice(0, 10);
    const futuras = (data || []).filter(p => (p.fecha || '') >= hoy);
    const n = e => futuras.filter(p => (p.estado || 'pendiente') === e).length;
    const conPreguntas = futuras.filter(p => MARCA.test(p.copy || '')).length;
    const semana = futuras.filter(p => p.fecha <= en7);
    app.replaceChildren(
      el('div', { class: 'ux-stats' },
        el('div', {}, el('span', {}, 'Por revisar'), el('strong', {}, String(n('pendiente')))),
        el('div', {}, el('span', {}, 'Con cambios pedidos'), el('strong', {}, String(n('con cambios')))),
        el('div', {}, el('span', {}, 'Aprobadas'), el('strong', {}, String(n('aprobada'))))),
      conPreguntas ? el('p', { class: 'ux-callout' }, `${conPreguntas} piezas tienen preguntas para ti (precios, ofertas o datos por confirmar). Las ves en cada pieza, en “Needs your answer”.`) : null,
      el('h3', { class: 'rs-titulo' }, 'Próximos 7 días'),
      semana.length
        ? el('ul', { class: 'rs-lista' }, semana.map(p => el('li', {},
            el('a', { href: enlaceDe(p) }, el('b', {}, fechaCorta(p.fecha)), ' · ', nombreDe(p)))))
        : el('p', { class: 'ux-meta' }, 'No hay piezas en los próximos 7 días.'),
      el('p', { class: 'ux-meta' }, 'Se lee en vivo de Approvals: lo que apruebes o comentes allí se ve aquí al recargar.'));
  }

  (async () => {
    const { data: { session } } = await db.auth.getSession();
    if (!session) {
      app.replaceChildren(el('p', {}, 'Entra en ', el('a', { href: 'aprobaciones.html' }, 'Approvals'), ' con tu email para ver aquí el estado de tus piezas.'));
      return;
    }
    cargar();
  })();
})();
