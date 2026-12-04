-- Portal de aprobaciones de Med Aesthetics (MuViProject).
-- Tablas de piezas y comentarios, lista de accesos, Row Level Security y
-- bucket privado de imágenes. Este archivo no lleva emails ni claves:
-- los accesos se cargan aparte (ver README, sección "Supabase").

-- ------------------------------------------------------------ accesos
-- Quién puede entrar y qué ve. rol 'admin' ve todos los clientes;
-- rol 'cliente' ve solo las piezas de su cliente. Un email que no está
-- acá puede iniciar sesión, pero la base no le muestra nada.
create table public.accesos (
  email   text primary key check (email = lower(email)),
  rol     text not null check (rol in ('admin', 'cliente')),
  cliente text,
  check (rol = 'admin' or cliente is not null)
);

-- ------------------------------------------------------------ piezas
create table public.piezas (
  id             uuid primary key default gen_random_uuid(),
  cliente        text not null,
  sede           text,
  red            text,
  fecha          date not null,
  estado         text not null default 'pendiente'
                 check (estado in ('pendiente', 'aprobada', 'con cambios')),
  url_imagen     text,  -- ruta dentro del bucket privado "piezas"
  titulo         text not null,
  copy           text,
  actualizado_en timestamptz not null default now()
);
create index piezas_cliente_fecha_idx on public.piezas (cliente, fecha);
create index piezas_url_imagen_idx on public.piezas (url_imagen);

-- ------------------------------------------------------------ comentarios
create table public.comentarios (
  id        uuid primary key default gen_random_uuid(),
  pieza_id  uuid not null references public.piezas (id) on delete cascade,
  autor     text not null default lower(auth.jwt() ->> 'email'),
  texto     text not null check (length(btrim(texto)) between 1 and 4000),
  creado_en timestamptz not null default now()
);
create index comentarios_pieza_idx on public.comentarios (pieza_id, creado_en);

-- ------------------------------------------------------------ funciones de acceso
-- En un esquema que la API no expone. security definer para poder leer
-- "accesos" sin abrir esa tabla.
create schema if not exists privado;

create function privado.es_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from public.accesos a
    where a.email = lower(coalesce(auth.jwt() ->> 'email', ''))
      and a.rol = 'admin');
$$;

create function privado.puede_ver(p_cliente text) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from public.accesos a
    where a.email = lower(coalesce(auth.jwt() ->> 'email', ''))
      and (a.rol = 'admin' or a.cliente = p_cliente));
$$;

revoke all on schema privado from public;
grant usage on schema privado to authenticated;
revoke execute on all functions in schema privado from public, anon;
grant execute on all functions in schema privado to authenticated;

-- Fecha de último cambio de estado.
create function privado.tocar_actualizado() returns trigger
language plpgsql set search_path = '' as $$
begin
  new.actualizado_en := now();
  return new;
end;
$$;
create trigger piezas_actualizado before update on public.piezas
  for each row execute function privado.tocar_actualizado();

-- ------------------------------------------------------------ permisos de tabla
-- anon (sin sesión) no toca nada. authenticated: lo mínimo; las
-- políticas de abajo deciden qué filas.
revoke all on public.accesos, public.piezas, public.comentarios from anon, authenticated;

grant select on public.accesos to authenticated;
grant select, insert, delete on public.piezas to authenticated;
grant update (estado) on public.piezas to authenticated;   -- desde el portal solo cambia el estado
grant select on public.comentarios to authenticated;
grant insert (pieza_id, texto) on public.comentarios to authenticated;  -- autor lo pone la base

-- ------------------------------------------------------------ Row Level Security
alter table public.accesos     enable row level security;
alter table public.piezas      enable row level security;
alter table public.comentarios enable row level security;

create policy "cada uno ve su propio acceso" on public.accesos
  for select to authenticated
  using (email = lower(auth.jwt() ->> 'email'));

create policy "ver piezas de su cliente" on public.piezas
  for select to authenticated
  using ((select privado.puede_ver(cliente)));

create policy "cambiar estado de piezas de su cliente" on public.piezas
  for update to authenticated
  using ((select privado.puede_ver(cliente)))
  with check ((select privado.puede_ver(cliente)));

create policy "admin crea piezas" on public.piezas
  for insert to authenticated
  with check ((select privado.es_admin()));

create policy "admin borra piezas" on public.piezas
  for delete to authenticated
  using ((select privado.es_admin()));

create policy "ver comentarios de piezas visibles" on public.comentarios
  for select to authenticated
  using (exists (select 1 from public.piezas p where p.id = pieza_id));

create policy "comentar piezas visibles, con su propio email" on public.comentarios
  for insert to authenticated
  with check (
    autor = lower(auth.jwt() ->> 'email')
    and exists (select 1 from public.piezas p where p.id = pieza_id));

-- ------------------------------------------------------------ Storage (imágenes)
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('piezas', 'piezas', false, 10485760, array['image/png', 'image/jpeg', 'image/webp']);

-- Una imagen se ve solo si pertenece a una pieza que el usuario puede ver.
create policy "ver imagenes de piezas visibles" on storage.objects
  for select to authenticated
  using (bucket_id = 'piezas'
         and exists (select 1 from public.piezas p where p.url_imagen = name));

create policy "admin sube imagenes" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'piezas' and (select privado.es_admin()));

create policy "admin reemplaza imagenes" on storage.objects
  for update to authenticated
  using (bucket_id = 'piezas' and (select privado.es_admin()));

create policy "admin borra imagenes" on storage.objects
  for delete to authenticated
  using (bucket_id = 'piezas' and (select privado.es_admin()));
