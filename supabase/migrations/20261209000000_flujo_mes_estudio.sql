-- Integración Estudio Local <-> Portal de aprobaciones (Med Aesthetics / MuViProject).
-- Retrocompatible: agrega columnas opcionales/con default para soportar el mes entero
-- (carruseles multi-lámina bilingües EN/ES, anuncios, guiones, etapa y código único).

-- ------------------------------------------------------------ 1. Extender public.piezas
alter table public.piezas
  add column if not exists codigo          text,
  add column if not exists tipo            text,
  add column if not exists etapa           text not null default 'revision_visual',
  add column if not exists estado_texto    text not null default 'pendiente',
  add column if not exists version         text,
  add column if not exists carpeta_storage text,
  add column if not exists imagenes        jsonb not null default '{}'::jsonb,
  add column if not exists copy_es         text,
  add column if not exists brief           jsonb not null default '{}'::jsonb;

alter table public.piezas drop constraint if exists piezas_etapa_check;
alter table public.piezas
  add constraint piezas_etapa_check
  check (etapa in ('texto', 'bloqueada', 'revision_visual', 'lista'));

alter table public.piezas drop constraint if exists piezas_estado_texto_check;
alter table public.piezas
  add constraint piezas_estado_texto_check
  check (estado_texto in ('pendiente', 'aprobada', 'con cambios'));

create unique index if not exists piezas_codigo_uidx
  on public.piezas (codigo)
  where codigo is not null;

-- ------------------------------------------------------------ 2. Extender public.comentarios
alter table public.comentarios
  add column if not exists lamina integer,
  add column if not exists idioma text;

-- ------------------------------------------------------------ 3. Permisos de columnas para usuarios autenticados
grant update (estado, estado_texto) on public.piezas to authenticated;
grant insert (pieza_id, texto, lamina, idioma) on public.comentarios to authenticated;

-- Política adicional: si un admin autenticado edita desde el navegador, puede actualizar filas
drop policy if exists "admin actualiza piezas" on public.piezas;
create policy "admin actualiza piezas" on public.piezas
  for update to authenticated
  using ((select privado.es_admin()))
  with check ((select privado.es_admin()));

-- ------------------------------------------------------------ 4. Storage RLS multi-lámina
-- Permite firmar todas las láminas de un carrusel dentro de carpeta_storage
drop policy if exists "ver imagenes de piezas visibles" on storage.objects;
create policy "ver imagenes de piezas visibles" on storage.objects
  for select to authenticated
  using (
    bucket_id = 'piezas'
    and exists (
      select 1 from public.piezas p
      where p.url_imagen = name
         or (p.carpeta_storage is not null and name like p.carpeta_storage || '/%')
    )
  );
