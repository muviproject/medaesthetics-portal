-- Recomendación del asesor de Supabase (auth_rls_initplan): evaluar
-- auth.jwt() una vez por consulta y no una vez por fila. Mismo permiso.
alter policy "cada uno ve su propio acceso" on public.accesos
  using (email = lower((select auth.jwt()) ->> 'email'));

alter policy "comentar piezas visibles, con su propio email" on public.comentarios
  with check (
    autor = lower((select auth.jwt()) ->> 'email')
    and exists (select 1 from public.piezas p where p.id = pieza_id));
