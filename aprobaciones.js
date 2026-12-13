/* Portal de aprobaciones: login por email (Supabase Auth), piezas desde la
   base, cambio de estado y comentarios guardados en Supabase. Las piezas que
   sube el estudio (MuVi Designer) traen sus láminas en EN y ES (columna
   imagenes) y los comentarios guardan lámina e idioma. Qué ve cada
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
  const tipoInicial = new URLSearchParams(location.search).get('tipo');
  const state = {
    email: '', acceso: null, piezas: [], comentarios: {}, imagenes: {}, filtro: 'todas',
    tipo: ['carrusel', 'reel', 'spark'].includes(tipoInicial) ? tipoInicial : 'todos',
    cliente: '', borradores: new Map(), aviso: '', idiomas: {},
  };
  // Láminas de los carruseles de diciembre, en el JSON que genera gen.py desde
  // CARRUSELES_DIC (mismo contenido que la página de Carruseles). La clave es
  // la fecha (YYYY-MM-DD); el valor trae estado y láminas (null si bloqueado).
  const CARRUSELES = (() => {
    try { return JSON.parse(document.getElementById('carruseles-data')?.textContent || '{}'); }
    catch { return {}; }
  })();
  const prefijoImagenFija = /^imagen fija\s*·\s*/i;
  function laminaVisual(titulo, cuerpo) {
    return el('div', { class: 'slide-visual' }, el('b', {}, titulo), el('span', {}, cuerpo));
  }

  function visorCarrusel(car, id) {
    const n = car.slides.length;
    const trackId = 'laminas-' + id;
    return el('div', { class: 'swipe', role: 'group', 'aria-label': 'Láminas de ' + car.title },
      el('p', { class: 'swipe-hint' }, 'Deslizá de lado o usá los botones para recorrer las láminas.'),
      el('ol', { id: trackId, class: 'slides', tabindex: '0', 'aria-label': 'Láminas del carrusel' }, car.slides.map(([k, t, b], i) =>
        el('li', {},
          laminaVisual(t, b),
          el('p', { class: 'slide-cap' }, `Lámina ${i + 1} de ${n} · `, el('span', { class: 'kick' }, k))))),
      el('div', { class: 'swipe-nav' },
        el('button', { type: 'button', class: 'swipe-prev', 'aria-label': 'Lámina anterior', 'aria-controls': trackId }, '‹'),
        el('span', { class: 'swipe-count', 'aria-live': 'polite' }, `1 / ${n}`),
        el('button', { type: 'button', class: 'swipe-next', 'aria-label': 'Lámina siguiente', 'aria-controls': trackId }, '›')));
  }
  function vistaImagenFija(p) {
    const titulo = (p.titulo || '').trim();
    if (!prefijoImagenFija.test(titulo)) return null;
    return el('div', { class: 'ap-fija' },
      el('p', { class: 'swipe-hint' }, 'Simulación del texto'),
      laminaVisual(titulo.replace(prefijoImagenFija, ''), p.copy || ''));
  }

  // Tipo de pieza, por el título ("Carrusel · …", "Reel · …", "Spark Reel · …").
  // Se combina con el filtro de estado: se puede pedir, por ejemplo,
  // Pendientes + Carruseles, sin salir de esta página.
  const tipoDe = p => {
    if (p.tipo === 'spark-reel' || p.tipo === 'spark') return 'spark';
    if (p.tipo === 'carrusel' || p.tipo === 'reel') return p.tipo;
    const t = (p.titulo || '').trim().toLowerCase();
    if (t.startsWith('spark reel')) return 'spark';
    if (t.startsWith('carrusel')) return 'carrusel';
    if (t.startsWith('reel')) return 'reel';
    return 'otro';
  };
  const isMed = p => /^med aesthetics( miami)?$/i.test((p.cliente || '').trim());
  const carouselFor = p => {
    const car = CARRUSELES[p.fecha];
    const matches = row => row.fecha === p.fecha && tipoDe(row) === 'carrusel' && isMed(row);
    if (!car || !matches(p)) return null;
    const candidates = state.piezas.filter(matches);
    if (candidates.length === 1) return car;
    const title = (p.titulo || '').replace(/^carrusel\s*[·:–—-]?\s*/i, '').trim();
    return title.toLowerCase() === car.title.toLowerCase() ? car : null;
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
  const autorVisible = a => a === state.email ? 'Vos' : (a || 'Equipo').split('@')[0];
  const esErrorColumna = err => err && (err.code === '42703' || /column/i.test(err.message || ''));

  // Láminas reales subidas por el estudio: { en: [rutas], es: [rutas] } ya firmadas.
  function imagenesDe(p) {
    const en = Array.isArray(p.imagenes?.en) ? p.imagenes.en.filter(r => state.imagenes[r]) : [];
    const es = Array.isArray(p.imagenes?.es) ? p.imagenes.es.filter(r => state.imagenes[r]) : [];
    return { en, es, hay: en.length > 0 || es.length > 0 };
  }
  const idiomaDe = (p, imgs) => {
    const v = state.idiomas[p.id];
    if (v === 'es' && imgs.es.length) return 'es';
    if (v === 'en' && imgs.en.length) return 'en';
    return imgs.en.length ? 'en' : 'es';
  };

  // Visor de láminas con imágenes reales (mismo deslizador que los carruseles de texto).
  function visorImagenes(p, imgs) {
    const lang = idiomaDe(p, imgs);
    const lista = lang === 'es' ? imgs.es : imgs.en;
    const n = lista.length;
    const trackId = 'laminas-' + p.id;
    const idiomas = imgs.en.length && imgs.es.length
      ? el('div', { class: 'ap-langs', role: 'group', 'aria-label': 'Idioma de las láminas' },
          [['en', 'English'], ['es', 'Español']].map(([code, lbl]) => el('button', {
            type: 'button', class: 'ap-lang-btn', 'aria-pressed': String(lang === code),
            onclick: () => { state.idiomas[p.id] = code; render(); document.getElementById(cardId(p))?.scrollIntoView({ block: 'nearest' }); }
          }, lbl)))
      : null;
    if (n === 1) {
      const url = state.imagenes[lista[0]];
      return el('div', { class: 'ap-visor' }, idiomas,
        el('a', { href: url, target: '_blank', rel: 'noopener', class: 'ap-img' },
          el('img', { src: url, alt: 'Imagen de la pieza: ' + p.titulo, loading: 'lazy' })));
    }
    return el('div', { class: 'ap-visor' }, idiomas,
      el('div', { class: 'swipe', role: 'group', 'aria-label': 'Láminas de ' + p.titulo },
        el('p', { class: 'swipe-hint' }, 'Deslizá de lado o usá los botones para recorrer las láminas.'),
        el('ol', { id: trackId, class: 'slides', tabindex: '0', 'aria-label': 'Láminas del carrusel' }, lista.map((ruta, i) =>
          el('li', {},
            el('a', { href: state.imagenes[ruta], target: '_blank', rel: 'noopener', class: 'ap-img' },
              el('img', { src: state.imagenes[ruta], alt: `${p.titulo} · lámina ${i + 1} de ${n}`, loading: 'lazy' })),
            el('p', { class: 'slide-cap' }, `Lámina ${i + 1} de ${n}`)))),
        el('div', { class: 'swipe-nav' },
          el('button', { type: 'button', class: 'swipe-prev', 'aria-label': 'Lámina anterior', 'aria-controls': trackId }, '‹'),
          el('span', { class: 'swipe-count', 'aria-live': 'polite' }, `1 / ${n}`),
          el('button', { type: 'button', class: 'swipe-next', 'aria-label': 'Lámina siguiente', 'aria-controls': trackId }, '›'))));
  }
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
    let [piezas, comentarios] = await Promise.all([
      db.from('piezas').select('id, codigo, cliente, sede, red, fecha, tipo, estado, version, url_imagen, imagenes, titulo, copy, copy_es, brief').order('fecha'),
      db.from('comentarios').select('id, pieza_id, autor, texto, lamina, idioma, creado_en').order('creado_en')
    ]);
    // Si la base todavía no tiene las columnas nuevas, se carga como antes.
    if (esErrorColumna(piezas.error)) piezas = await db.from('piezas').select('id, cliente, sede, red, fecha, estado, url_imagen, titulo, copy').order('fecha');
    if (esErrorColumna(comentarios.error)) comentarios = await db.from('comentarios').select('id, pieza_id, autor, texto, creado_en').order('creado_en');
    if (piezas.error || comentarios.error) {
      show(mensaje('No pudimos cargar las piezas. Revisá tu conexión y recargá la página.', 'error'));
      return;
    }
    state.piezas = piezas.data;
    state.comentarios = {};
    for (const c of comentarios.data) (state.comentarios[c.pieza_id] ||= []).push(c);
    const rutas = new Set();
    for (const p of state.piezas) {
      if (p.url_imagen) rutas.add(p.url_imagen);
      for (const lang of ['en', 'es']) for (const r of (Array.isArray(p.imagenes?.[lang]) ? p.imagenes[lang] : [])) if (r) rutas.add(r);
    }
    const todas = [...rutas];
    for (let i = 0; i < todas.length; i += 80) {
      const { data } = await db.storage.from('piezas').createSignedUrls(todas.slice(i, i + 80), 60 * 60);
      for (const r of data || []) if (r.signedUrl) state.imagenes[r.path] = r.signedUrl;
    }
    render();
    const anchor = location.hash.slice(1);
    const date = /^p-\d{4}-\d{2}-\d{2}$/.test(anchor) ? anchor.slice(2) : '';
    const matching = date && state.piezas.filter(p => p.fecha === date && (state.tipo === 'todos' || tipoDe(p) === state.tipo));
    const porCodigo = anchor.startsWith('p-') && state.piezas.find(p => p.codigo && p.codigo === decodeURIComponent(anchor.slice(2)));
    const destino = anchor.startsWith('p-') && (document.getElementById(anchor)
      || (porCodigo && document.getElementById(cardId(porCodigo)))
      || (matching.length === 1 && document.getElementById(cardId(matching[0]))));
    if (destino) { destino.scrollIntoView({ block: 'start' }); destino.classList.add('ap-destacada'); }
  }

  // ---------------------------------------------------------------- vista principal
  function barraSesion() {
    return el('p', { class: 'ap-sesion' }, 'Entraste como ', el('b', {}, state.email), ' · ',
      el('button', { type: 'button', class: 'ap-link', onclick: salir }, 'Salir'));
  }

  const cardId = p => 'p-' + p.fecha + (state.piezas.some(row => row !== p && row.fecha === p.fecha) ? '-' + p.id.slice(0, 8) : '');
  function render(focusFilter) {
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
          'data-filter': 'estado-' + v,
          onclick: () => { state.filtro = v; state.aviso = ''; render('estado-' + v); }
        }, t))),
      el('div', { class: 'ap-filtros', role: 'group', 'aria-label': 'Filtrar por tipo de pieza' },
        tipos.map(([v, t]) => el('button', {
          type: 'button', class: 'ap-filtro', 'aria-pressed': String(state.tipo === v),
          'data-filter': 'tipo-' + v,
          onclick: () => { state.tipo = v; state.aviso = ''; render('tipo-' + v); }
        }, t))),
      el('p', { class: 'ap-feed-status', role: 'status', tabindex: '-1', hidden: !state.aviso }, state.aviso),
      lista.length ? el('div', { class: 'ap-lista' }, lista.map(tarjeta))
        : mensaje(state.piezas.length ? 'No hay piezas con estos filtros.' : 'Todavía no hay piezas cargadas.'));
    if (focusFilter) [...app.querySelectorAll('[data-filter]')].find(button => button.dataset.filter === focusFilter)?.focus();
  }

  function tarjeta(p) {
    const aviso = el('p', { class: 'ap-aviso', role: 'status', 'aria-live': 'polite' });
    const texto = el('textarea', { rows: 3, id: 'c-' + p.id, placeholder: 'Escribí acá tu comentario o lo que querés cambiar…',
      oninput: () => state.borradores.set(p.id, texto.value) });
    texto.value = state.borradores.get(p.id) || '';
    const comentarios = el('ul', { class: 'ap-comentarios' }, (state.comentarios[p.id] || []).map(itemComentario));

    async function cambiarEstado(nuevo) {
      if (nuevo === p.estado) {
        if (nuevo === 'con cambios') texto.focus();
        return;
      }
      const card = aviso.closest('article');
      const track = card.querySelector('.slides');
      const activeSlide = Number(card.querySelector('.swipe-count')?.textContent.split(' / ')[0] || 1) - 1;
      const actions = [...card.querySelectorAll('.ap-acciones button')];
      actions.forEach(button => { button.disabled = true; });
      aviso.textContent = 'Guardando…';
      const { data, error } = await db.from('piezas').update({ estado: nuevo }).eq('id', p.id).select('estado');
      if (error || !data?.length) {
        actions.forEach(button => { button.disabled = button.dataset.blocked === 'true'; });
        aviso.textContent = 'No se pudo guardar. Probá de nuevo.';
        return;
      }
      p.estado = data[0].estado;
      const mensajeGuardado = nuevo === 'aprobada' ? 'Pieza aprobada.' : nuevo === 'con cambios' ? 'Cambios solicitados. Agregá el detalle en Comentarios.' : 'La pieza volvió a pendiente.';
      if (nuevo === 'con cambios' && state.filtro !== 'todas') state.filtro = 'con cambios';
      const sigueVisible = state.filtro === 'todas' || state.filtro === p.estado;
      state.aviso = sigueVisible ? '' : mensajeGuardado;
      render();
      const nueva = document.getElementById(cardId(p));
      if (nueva) {
        if (track && activeSlide) {
          const newTrack = nueva.querySelector('.slides');
          const slide = newTrack?.children[activeSlide];
          if (slide) newTrack.scrollTo({left: slide.offsetLeft - newTrack.firstElementChild.offsetLeft, behavior: 'instant'});
        }
        nueva.scrollIntoView({ block: 'nearest' });
        const a = nueva.querySelector('.ap-aviso');
        a.replaceChildren(mensajeGuardado,
          ' ', avisarDaniel(p, nuevo === 'aprobada' ? 'aprobé' : nuevo === 'con cambios' ? 'pedí cambios en' : 'dejé pendiente'));
        if (nuevo === 'con cambios') nueva.querySelector('textarea').focus();
        else nueva.querySelector('.ap-acciones .ap-btn').focus({preventScroll: true});
      } else app.querySelector('.ap-feed-status').focus();
    }

    async function comentar(ev) {
      ev.preventDefault();
      const t = texto.value.trim();
      if (!t) { texto.focus(); return; }
      aviso.textContent = 'Guardando comentario…';
      const payload = { pieza_id: p.id, texto: t };
      if (imgs.hay) {
        const card = aviso.closest('article');
        payload.lamina = Number(card?.querySelector('.swipe-count')?.textContent.split(' / ')[0] || 1);
        payload.idioma = idiomaDe(p, imgs);
      }
      let { data, error } = await db.from('comentarios').insert(payload).select('id, pieza_id, autor, texto, lamina, idioma, creado_en');
      if (esErrorColumna(error)) ({ data, error } = await db.from('comentarios').insert({ pieza_id: p.id, texto: t }).select('id, pieza_id, autor, texto, creado_en'));
      if (error || !data?.length) { aviso.textContent = 'No se pudo guardar el comentario. Probá de nuevo.'; return; }
      (state.comentarios[p.id] ||= []).push(data[0]);
      comentarios.append(itemComentario(data[0]));
      texto.value = '';
      state.borradores.delete(p.id);
      aviso.replaceChildren('✓ Comentario guardado.', ' ', avisarDaniel(p, 'dejé un comentario en'));
    }

    const img = p.url_imagen && state.imagenes[p.url_imagen];
    const imgs = imagenesDe(p);
    const car = imgs.hay ? null : carouselFor(p);
    const bloqueado = car?.status === 'blocked';
    const visor = car?.slides?.length ? visorCarrusel(car, p.id) : null;
    const copyBase = imgs.hay && idiomaDe(p, imgs) === 'es' && p.copy_es ? p.copy_es : p.copy;
    const copy = copyBase || [car?.caption, car?.tags].filter(Boolean).join('\n\n');
    const preguntas = Array.isArray(p.brief?.preguntas) ? p.brief.preguntas : [];
    return el('article', { class: 'ap-pieza est-' + p.estado.replace(' ', '-'), id: cardId(p) },
      el('div', { class: 'ap-top' },
        el('span', { class: 'ap-fecha' }, fechaLarga(p.fecha)),
        el('span', { class: 'ap-estado' }, ESTADOS[p.estado] || p.estado)),
      el('h2', {}, p.titulo),
      el('p', { class: 'ap-meta' }, [p.red, p.sede, p.version ? 'Versión ' + p.version.replace(/^v/, '') : null, state.acceso.rol === 'admin' ? p.cliente : null].filter(Boolean).join(' · ')),
      preguntas.length ? el('div', { class: 'ap-preguntas', role: 'note' },
        el('strong', {}, 'Preguntas para vos:'), el('ul', {}, preguntas.map(q => el('li', {}, q)))) : null,
      (imgs.hay ? visorImagenes(p, imgs) : null) || visor || vistaImagenFija(p) || (!bloqueado && img ? el('a', { href: img, target: '_blank', rel: 'noopener', class: 'ap-img' },
        el('img', { src: img, alt: 'Imagen de la pieza: ' + p.titulo, loading: 'lazy' })) : null),
      bloqueado ? el('p', { class: 'note' }, 'Este carrusel requiere confirmar el orden de las fotos y el consentimiento antes de aprobarlo.') : null,
      !bloqueado && copy ? el('details', { class: 'ap-copy' }, el('summary', {}, 'Ver el texto'), el('div', {}, copy)) : null,
      car?.need?.length ? el('details', { class: 'ap-copy' }, el('summary', {}, 'Qué necesitamos revisar'),
        el('div', {}, car.need.join('\n') + (car.plan_b ? '\n' + car.plan_b : ''))) : null,
      el('div', { class: 'ap-acciones' },
        el('button', { type: 'button', class: 'ap-btn ok', 'aria-pressed': String(p.estado === 'aprobada'),
          disabled: bloqueado, 'data-blocked': String(bloqueado), onclick: () => cambiarEstado('aprobada') },
          p.estado === 'aprobada' ? '✓ Aprobada' : '✓ Aprobar'),
        el('button', { type: 'button', class: 'ap-btn cambios', 'aria-pressed': String(p.estado === 'con cambios'), onclick: () => cambiarEstado('con cambios') },
          p.estado === 'con cambios' ? 'Cambios pedidos' : 'Pedir cambios'),
        p.estado !== 'pendiente' ? el('button', { type: 'button', class: 'ap-link', onclick: () => cambiarEstado('pendiente') }, 'Volver a pendiente') : null),
      aviso,
      el('section', { class: 'ap-coment', 'aria-label': 'Comentarios' },
        el('h3', {}, 'Comentarios'),
        comentarios,
        el('form', { onsubmit: comentar },
          el('label', { for: 'c-' + p.id }, 'Tu comentario'),
          texto,
          el('button', { type: 'submit', class: 'ap-btn primary' }, 'Guardar comentario'))));
  }

  function itemComentario(c) {
    const ref = c.lamina ? ` · Lámina ${c.lamina}${c.idioma ? ' · ' + c.idioma.toUpperCase() : ''}` : '';
    return el('li', {}, el('span', { class: 'ap-autor' }, autorVisible(c.autor) + ' · ' + hora(c.creado_en) + ref), el('p', {}, c.texto));
  }

  // Opcional: abre WhatsApp con un aviso. No se envía nada solo.
  function avisarDaniel(p, accion) {
    const msg = `Hola Daniel, ${accion} la pieza del ${fechaCorta(p.fecha)}: ${p.titulo}. Está en el portal.`;
    return el('a', { href: WHATSAPP + encodeURIComponent(msg), target: '_blank', rel: 'noopener' }, 'Avisarle a Daniel por WhatsApp');
  }

  async function salir() {
    await db.auth.signOut();
    state.email = '';
    state.borradores.clear();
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
