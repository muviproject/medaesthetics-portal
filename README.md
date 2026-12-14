# Med Aesthetics Miami — Portal del cliente

Espacio de trabajo para Rosanna y MuViProject. GitHub Pages, rama main, raíz.
UX actualizada el 15-nov-2026; las métricas conservan sus fechas originales.

## Generar

Python 3, sin dependencias externas: `python -B gen.py`.

`gen.py` contiene el contenido y las métricas. `ux.py`
organiza las páginas; `ux.css` y `ux.js` son compartidos. Editar las fuentes
y regenerar; no editar solamente los HTML que reemplaza el siguiente build.

## Navegación

Menú en inglés (14-dic-2026): Overview · Approvals · Calendar · Results · Library.

- Overview: `index.html` e `inicio.html`. El bloque de aprobaciones se lee en vivo de Supabase (`resumen.js`).
- Approvals (sección principal): `aprobaciones.html`. Piezas, estados y comentarios desde Supabase.
- Calendar: `calendario.html`. Vista por mes con nombre, redes y estado, leída de la misma tabla que Approvals (`calendario.js`, `calendario.css`).
- Results: `resultados.html`. Enlaza anuncios, analítica y competencia.
- Library: `biblioteca.html`. Enlaza guiones, gráficas, ofertas, encuestas, Vallure y los calendarios viejos (`calendario-noviembre.html`, `calendario-diciembre.html`) como archivo.
- Fuera del menú, pero la página sigue existiendo: `revision.html` (Para revisar) y `pendientes.html`.

## Estados y aprobaciones

Las piezas de diciembre se aprueban en `aprobaciones.html`: el estado
(pendiente / aprobada / con cambios) y los comentarios se guardan en la base
de Supabase y los ve todo el equipo. El resto de las páginas sigue con el
botón de WhatsApp, que no registra nada. No inventar aprobaciones ni
publicaciones: aprobar una pieza en el portal no la publica.
Las prioridades se definen en `ux.py` (`DECISIONS`); actualizar también las
fuentes cuando Rosanna o Daniel confirmen una decisión.

## Métricas

Son capturas fechadas, no consultas en vivo. Los anuncios usan `ADS_DATA`;
el resumen calcula el coste por contacto desde los totales de esa captura.
El informe anterior permanece desplegable como archivo. Las acciones GA4
no son citas ni ventas y no deben sumarse a los contactos de Meta.
Al actualizar las fuentes, revisar también los periodos en `ux.py`.
No hay actualización automática configurada en este repo; cualquier proceso
externo debe verificarse aparte.

## Supabase (aprobaciones)

- Proyecto `medaesthetics-portal` (organización MuViProject, región us-east-1).
- Esquema, Row Level Security y bucket: `supabase/migrations/`.
- Tablas: `piezas`, `comentarios` y `accesos` (quién entra y qué cliente ve:
  rol `admin` ve todo, rol `cliente` ve solo su cliente).
- Imágenes: bucket privado `piezas`, ruta `<cliente>/<AAAA-MM>/<archivo>`;
  se muestran con enlaces firmados que vencen en una hora.
- `supabase-config.js` lleva la URL y la clave publishable (pública por
  diseño). La service_role key nunca va en este repo.
- Login: enlace por email (sin contraseña). Un email que no está en
  `accesos` puede entrar, pero no ve ninguna pieza.

Dar acceso a alguien (SQL Editor de Supabase):

    insert into public.accesos (email, rol, cliente)
    values ('email@ejemplo.com', 'cliente', 'Med Aesthetics');

## Acceso y publicación

Las páginas generadas son estáticas y públicas en GitHub Pages: la cortina
de entrada solo se oculta si el navegador inició sesión, pero no protege su
contenido. Lo protegido de verdad (login + Row Level Security) son las
piezas, estados, comentarios e imágenes de `aprobaciones.html`. Las páginas
llevan `noindex` para que no aparezcan en buscadores. Antes de publicar:
regenerar, revisar enlaces, navegación, modal y filtros en móvil y
escritorio. El contenido social sigue requiriendo la aprobación de Rosanna.
