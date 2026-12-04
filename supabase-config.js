/* Conexión del portal con Supabase.
   Esta clave es la "publishable" (equivale a la anon key): es pública por
   diseño y puede ir en el navegador. Lo que protege los datos es el login
   y la Row Level Security de la base (supabase/migrations/).
   La service_role key NUNCA va en este repo. */
window.MAM_SUPABASE = {
  url: 'https://ygxmoxkclhdakqlqonlc.supabase.co',
  key: 'sb_publishable_AAyYO15kkq1bHpDklDPFpg_e4wO8iHb'
};
