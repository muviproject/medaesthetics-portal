/* Portal de aprobaciones: login por email (Supabase Auth), piezas desde la
   base, cambio de estado y comentarios guardados en Supabase. Qué ve cada
   persona lo decide la Row Level Security de la base, no este archivo. */
(() => {
  'use strict';
  const app = document.getElementById('ap-app');
  if (!app) return;
  const cfg = window.MAM_SUPABASE;
  if (!window.supabase || !cfg) {
    app.textContent = 'No se pudo cargar el portal. Revisá tu conexión y volvé a abrir la página.';
    return;
  }
  const db = window.supabase.createClient(cfg.url, cfg.key, {
    // implicit: el enlace del email funciona aunque se abra en otra app o navegador.
    auth: { flowType: 'implicit', persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });

  const WHATSAPP = 'https://wa.me/18456996606?text=';
  const ESTADOS = {
    'pendiente': 'Pendiente',
    'aprobada': 'Aprobada',
    'con cambios': 'Con cambios'
  };
  const state = { email: '', acceso: null, piezas: [], comentarios: {}, imagenes: {}, filtro: 'todas', tipo: 'todos', cliente: '' };
  // Láminas de los carruseles de diciembre, en el JSON que genera gen.py desde
  // CARRUSELES_DIC (mismo contenido que la página de Carruseles). La clave es
  // la fecha (YYYY-MM-DD); el valor trae estado y láminas (null si bloqueado).
  const CARRUSELES = (() => {
    try { return JSON.parse(document.getElementById('carruseles-data')?.textContent || '{}'); }
    catch { return {}; }
  })();
  // Visor de carrusel, mismo marcado que carruseles.html: una lámina por vez
  // con swipe (scroll nativo), flechas y contador. Las flechas y el contador
  // los maneja ux.js (delegación en document), así que no hace falta init por
  // pieza. Sin láminas (bloqueado): la misma nota de estructura que en
  // Carruseles, sin copy publicable.
  function visorCarrusel(car) {
    if (!car.slides) {
      return el('div', { class: 'note ap-bloqueado' },
        el('b', {}, 'No publishable copy yet.'),
        ' This carousel is blocked until Rosanna confirms (1) the correct before/after order and (2) the patient’s written consent. The preview image in the portal shows only the structure, with a red BLOCKED banner — it must never be published as is.');
    }
    const n = car.slides.length;
    return el('div', { class: 'swipe' },
      el('ol', { class: 'slides' }, car.slides.map(([k, t, b], i) =>
        el('li', {},
          el('div', { class: 'slide-visual' }, el('b', {}, t), el('span', {}, b)),
          el('p', { class: 'slide-cap' }, `Lámina ${i + 1} de ${n} · `, el('span', { class: 'kick' }, k))))),
      el('div', { class: 'swipe-nav' },
        el('button', { type: 'button', class: 'swipe-prev', 'aria-label': 'Lámina anterior' }, '‹'),
        el('span', { class: 'swipe-count' }, `1 / ${n}`),
        el('button', { type: 'button', class: 'swipe-next', 'aria-label': 'Lámina siguiente' }, '›')));
  }
  // Tipo de pieza, por el título ("Carrusel · …", "Reel · …", "Spark Reel · …").
  // Se combina con el filtro de estado: se puede pedir, por ejemplo,
  // Pendientes + Carruseles, sin salir de esta página.
  const tipoDe = p => {
    const t = (p.titulo || '').trim();
    if (t.startsWith('Spark Reel')) return 'spark';
    if (t.startsWith('Carrusel')) return 'carrusel';
    if (t.startsWith('Reel')) return 'reel';
    return 'otro';
  };

  // ---------------------------------------------------------------- utilidades
  function el(tag, attrs, ...children) {
    const node = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v === false || v == null) continue;
      if (k === 'class') node.className = v;
      else if (k.startsWith('on')) node.addEventListener(k.slice(2), v);
      else node.setAttribute(k, v === true ? '' : v);
    }
    for (const c of children.flat()) if (c != null && c !== false) node.append(c);
    return node;
  }
  const fechaLarga = f => { const t = new Date(f + 'T12:00:00').toLocaleDateString('es', { weekday: 'long', day: 'numeric', month: 'long' }); return t.charAt(0).toUpperCase() + t.slice(1); };
  const fechaCorta = f => new Date(f + 'T12:00:00').toLocaleDateString('es', { day: 'numeric', month: 'short' });
  const hora = t => new Date(t).toLocaleString('es', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
  const autorVisible = a => a === state.email ? 'Vos' : a.split('@')[0];
  function show(...nodes) { app.replaceChildren(...nodes.filter(Boolean)); }
  function mensaje(texto, tipo) { return el('p', { class: 'ap-msg' + (tipo ? ' ' + tipo : ''), role: tipo === 'error' ? 'alert' : 'status' }, texto); }

  // ---------------------------------------------------------------- login
  function vistaLogin(aviso) {
    const input = el('input', { id: 'ap-email', type: 'email', autocomplete: 'email', inputmode: 'email', required: true, placeholder: 'tu@email.com' });
    const estado = el('div', { 'aria-live': 'polite' }, aviso ? mensaje(aviso, 'error') : null);
    const boton = el('button', { class: 'ap-btn primary', type: 'submit' }, 'Mandarme el enlace para entrar');
    const form = el('form', {
      class: 'ap-card ap-login', onsubmit: async ev => {
        ev.preventDefault();
        const email = input.value.trim().toLowerCase();
        if (!email) return;
        boton.disabled = true;
        estado.replaceChildren(mensaje('Enviando…'));
        const { error } = await db.auth.signInWithOtp({
          email, options: { emailRedirectTo: location.origin + location.pathname }
        });
        boton.disabled = false;
        if (error) {
          estado.replaceChildren(mensaje(/rate|seconds/i.test(error.message)
            ? 'Ya te mandamos un enlace hace un ratito. Esperá unos minutos y probá de nuevo.'
            : 'No pudimos mandar el enlace. Revisá el email y probá de nuevo.', 'error'));
          return;
        }
        form.replaceChildren(
          el('h2', {}, 'Revisá tu email'),
          el('p', { class: 'ap-big' }, 'Te mandamos un enlace a ', el('b', {}, email), '. Tocalo y entrás directo.'),
          el('p', { class: 'ap-help' }, 'Si no lo ves en un minuto, mirá en la carpeta de Spam o Promociones.'));
      }
    },
      el('h2', {}, 'Entrar al portal'),
      el('p', { class: 'ap-big' }, 'Escribí tu email. Te mandamos un enlace para entrar, sin contraseña.'),
      el('label', { for: 'ap-email' }, 'Tu email'), input, boton, estado);
    show(form);
    input.focus();
  }

  // ---------------------------------------------------------------- datos
  async function cargar() {
    show(mensaje('Cargando las piezas…'));
    const { data: acceso } = await db.from('accesos').select('rol, cliente').maybeSingle();
    state.acceso = acceso;
    if (!acceso) {
      show(el('div', { class: 'ap-card' },
        el('h2', {}, 'Todavía no tenés acceso'),
        el('p', { class: 'ap-big' }, 'Entraste como ', el('b', {}, state.email), ', pero ese email todavía no está habilitado. Escribile a Daniel para que lo active.'),
        barraSesion()));
      return;
    }
    const [piezas, comentarios] = await Promise.all([
      db.from('piezas').select('id, cliente, sede, red, fecha, estado, url_imagen, titulo, copy').order('fecha'),
      db.from('comentarios').select('id, pieza_id, autor, texto, creado_en').order('creado_en')
    ]);
    if (piezas.error || comentarios.error) {
      show(mensaje('No pudimos cargar las piezas. Revisá tu conexión y recargá la página.', 'error'));
      return;
    }
    state.piezas = piezas.data;
    state.comentarios = {};
    for (const c of comentarios.data) (state.comentarios[c.pieza_id] ||= []).push(c);
    const rutas = state.piezas.map(p => p.url_imagen).filter(Boolean);
    if (rutas.length) {
      const { data } = await db.storage.from('piezas').createSignedUrls(rutas, 60 * 60);
      for (const r of data || []) if (r.signedUrl) state.imagenes[r.path] = r.signedUrl;
    }
    render();
    const destino = location.hash.startsWith('#p-') && document.getElementById(location.hash.slice(1));
    if (destino) { destino.scrollIntoView({ block: 'start' }); destino.classList.add('ap-destacada'); }
  }

  // ---------------------------------------------------------------- vista principal
  function barraSesion() {
    return el('p', { class: 'ap-sesion' }, 'Entraste como ', el('b', {}, state.email), ' · ',
      el('button', { type: 'button', class: 'ap-link', onclick: salir }, 'Salir'));
  }

  function render() {
    const clientes = [...new Set(state.piezas.map(p => p.cliente))].sort();
    const visibles = state.piezas.filter(p => !state.cliente || p.cliente === state.cliente);
    const cuenta = e => visibles.filter(p => p.estado === e).length;
    const filtros = [['todas', `Todas (${visibles.length})`], ['pendiente', `Pendientes (${cuenta('pendiente')})`],
      ['con cambios', `Con cambios (${cuenta('con cambios')})`], ['aprobada', `Aprobadas (${cuenta('aprobada')})`]];
    const cuentaTipo = t => visibles.filter(p => tipoDe(p) === t).length;
    const tipos = [['todos', `Todos (${visibles.length})`], ['carrusel', `Carruseles (${cuentaTipo('carrusel')})`],
      ['reel', `Reels (${cuentaTipo('reel')})`], ['spark', `Spark Reels (${cuentaTipo('spark')})`]];
    const lista = visibles.filter(p =>
      (state.filtro === 'todas' || p.estado === state.filtro) &&
      (state.tipo === 'todos' || tipoDe(p) === state.tipo));

    const selector = state.acceso.rol === 'admin' && clientes.length > 1
      ? el('label', { class: 'ap-cliente' }, 'Cliente ',
          el('select', { onchange: ev => { state.cliente = ev.target.value; render(); } },
            el('option', { value: '' }, 'Todos'),
            clientes.map(c => el('option', { value: c, selected: c === state.cliente }, c))))
      : null;

    show(
      barraSesion(),
      selector,
      el('div', { class: 'ap-filtros', role: 'group', 'aria-label': 'Filtrar por estado' },
        filtros.map(([v, t]) => el('button', {
          type: 'button', class: 'ap-filtro', 'aria-pressed': String(state.filtro === v),
          onclick: () => { state.filtro = v; render(); }
        }, t))),
      el('div', { class: 'ap-filtros', role: 'group', 'aria-label': 'Filtrar por tipo de pieza' },
        tipos.map(([v, t]) => el('button', {
          type: 'button', class: 'ap-filtro', 'aria-pressed': String(state.tipo === v),
          onclick: () => { state.tipo = v; render(); }
        }, t))),
      lista.length ? el('div', { class: 'ap-lista' }, lista.map(tarjeta))
        : mensaje(state.piezas.length ? 'No hay piezas con estos filtros.' : 'Todavía no hay piezas cargadas.'));
  }

  function tarjeta(p) {
    const aviso = el('p', { class: 'ap-aviso', role: 'status', 'aria-live': 'polite' });
    const texto = el('textarea', { rows: 3, id: 'c-' + p.id, placeholder: 'Escribí acá tu comentario o lo que querés cambiar…' });
    const comentarios = el('ul', { class: 'ap-comentarios' }, (state.comentarios[p.id] || []).map(itemComentario));

    async function cambiarEstado(nuevo) {
      if (nuevo === p.estado) return;
      aviso.textContent = 'Guardando…';
      const { data, error } = await db.from('piezas').update({ estado: nuevo }).eq('id', p.id).select('estado');
      if (error || !data || !data.length) { aviso.textContent = 'No se pudo guardar. Probá de nuevo.'; return; }
      p.estado = data[0].estado;
      render();
      const nueva = document.getElementById('p-' + p.fecha + '-' + p.id.slice(0, 8)) || document.getElementById('p-' + p.fecha);
      if (nueva) {
        nueva.scrollIntoView({ block: 'nearest' });
        const a = nueva.querySelector('.ap-aviso');
        a.replaceChildren(nuevo === 'aprobada' ? '✓ Guardado: pieza aprobada.' : nuevo === 'con cambios' ? 'Guardado. Contanos abajo qué cambiar.' : 'Guardado: vuelve a pendiente.',
          ' ', avisarDaniel(p, nuevo === 'aprobada' ? 'aprobé' : nuevo === 'con cambios' ? 'pedí cambios en' : 'dejé pendiente'));
        if (nuevo === 'con cambios') nueva.querySelector('textarea').focus();
      }
    }

    async function comentar(ev) {
      ev.preventDefault();
      const t = texto.value.trim();
      if (!t) { texto.focus(); return; }
      aviso.textContent = 'Guardando comentario…';
      const { data, error } = await db.from('comentarios').insert({ pieza_id: p.id, texto: t }).select('id, pieza_id, autor, texto, creado_en');
      if (error || !data) { aviso.textContent = 'No se pudo guardar el comentario. Probá de nuevo.'; return; }
      (state.comentarios[p.id] ||= []).push(data[0]);
      comentarios.append(itemComentario(data[0]));
      texto.value = '';
      aviso.replaceChildren('✓ Comentario guardado.', ' ', avisarDaniel(p, 'dejé un comentario en'));
    }

    const img = p.url_imagen && state.imagenes[p.url_imagen];
    // Carrusel de diciembre: el visor swipe reemplaza la imagen del contact
    // sheet. Cualquier otra pieza con imagen sigue mostrando su imagen.
    const car = CARRUSELES[p.fecha];
    const visor = car ? visorCarrusel(car) : null;
    const idFecha = 'p-' + p.fecha;
    const repetida = state.piezas.filter(x => x.fecha === p.fecha).length > 1;
    return el('article', { class: 'ap-pieza est-' + p.estado.replace(' ', '-'), id: repetida ? idFecha + '-' + p.id.slice(0, 8) : idFecha },
      el('div', { class: 'ap-top' },
        el('span', { class: 'ap-fecha' }, fechaLarga(p.fecha)),
        el('span', { class: 'ap-estado' }, ESTADOS[p.estado] || p.estado)),
      el('h2', {}, p.titulo),
      el('p', { class: 'ap-meta' }, [p.red, p.sede, state.acceso.rol === 'admin' ? p.cliente : null].filter(Boolean).join(' · ')),
      visor || (img ? el('a', { href: img, target: '_blank', rel: 'noopener', class: 'ap-img' },
        el('img', { src: img, alt: 'Imagen de la pieza: ' + p.titulo, loading: 'lazy' })) : null),
      p.copy ? el('details', { class: 'ap-copy' }, el('summary', {}, 'Ver el texto'), el('div', {}, p.copy)) : null,
      el('div', { class: 'ap-acciones' },
        el('button', { type: 'button', class: 'ap-btn ok', 'aria-pressed': String(p.estado === 'aprobada'), onclick: () => cambiarEstado('aprobada') },
          p.estado === 'aprobada' ? '✓ Aprobada' : '✓ Aprobar'),
        el('button', { type: 'button', class: 'ap-btn cambios', 'aria-pressed': String(p.estado === 'con cambios'), onclick: () => cambiarEstado('con cambios') },
          p.estado === 'con cambios' ? 'Cambios pedidos' : 'Pedir cambios'),
        p.estado !== 'pendiente' ? el('button', { type: 'button', class: 'ap-link', onclick: () => cambiarEstado('pendiente') }, 'Volver a pendiente') : null),
      aviso,
      el('section', { class: 'ap-coment', 'aria-label': 'Comentarios' },
        el('h3', {}, 'Comentarios'),
        comentarios,
        el('form', { onsubmit: comentar },
          el('label', { for: 'c-' + p.id, class: 'ap-sr' }, 'Comentario sobre ' + p.titulo),
          texto,
          el('button', { type: 'submit', class: 'ap-btn primary' }, 'Guardar comentario'))));
  }

  function itemComentario(c) {
    return el('li', {}, el('span', { class: 'ap-autor' }, autorVisible(c.autor) + ' · ' + hora(c.creado_en)), el('p', {}, c.texto));
  }

  // Opcional: abre WhatsApp con un aviso. No se envía nada solo.
  function avisarDaniel(p, accion) {
    const msg = `Hola Daniel, ${accion} la pieza del ${fechaCorta(p.fecha)}: ${p.titulo}. Está en el portal.`;
    return el('a', { href: WHATSAPP + encodeURIComponent(msg), target: '_blank', rel: 'noopener' }, 'Avisarle a Daniel por WhatsApp');
  }

  async function salir() {
    await db.auth.signOut();
    state.email = '';
    if (location.hash) history.replaceState(null, '', location.pathname);
    vistaLogin();
  }

  // ---------------------------------------------------------------- inicio
  async function iniciar() {
    const hash = new URLSearchParams(location.hash.slice(1));
    const errorEnlace = hash.get('error_description');
    if (location.hash === '#salir') { await salir(); return; }
    const { data: { session } } = await db.auth.getSession();
    if (!session) {
      if (errorEnlace) history.replaceState(null, '', location.pathname);
      vistaLogin(errorEnlace ? 'Ese enlace ya venció o ya se usó. Pedí uno nuevo con tu email.' : '');
      return;
    }
    if (state.email) return;  // ya lo cargó onAuthStateChange
    state.email = (session.user.email || '').toLowerCase();
    cargar();
  }
  // "Salir" del menú superior, tocado estando ya en esta página.
  window.addEventListener('hashchange', () => { if (location.hash === '#salir') salir(); });
  db.auth.onAuthStateChange((evento, session) => {
    if (evento === 'SIGNED_IN' && session && !state.email) {
      state.email = (session.user.email || '').toLowerCase();
      cargar();
    }
  });
  iniciar();
})();
