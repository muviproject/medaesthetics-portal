-- El estudio sube piezas con upsert por código (PostgREST on_conflict=codigo),
-- que no funciona con un índice único parcial. Una restricción única normal
-- sigue permitiendo varias filas con codigo NULL.
drop index if exists public.piezas_codigo_uidx;
alter table public.piezas add constraint piezas_codigo_key unique (codigo);
