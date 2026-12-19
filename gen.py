# -*- coding: utf-8 -*-
"""Genera index.html (autocontenido) + README.md del portal Med Aesthetics Miami."""
import html as H
from urllib.parse import quote

WA = "https://wa.me/18456996606?text="
def wa(msg):
    return WA + quote(msg, safe="")

def esc(s):
    return H.escape(s, quote=True)

def fb(piece, label="Enviar comentario por WhatsApp",
       placeholder="Escribí tu comentario sobre esta pieza…",
       copy_label="Copiar nota"):
    """Bloque de feedback por WhatsApp para una pieza: cajita + botones.

    El nombre de la pieza es el mismo que usa el botón de aprobar de esa
    pieza. El JS (mamFeedback) abre WhatsApp con el mensaje prellenado
    "Sobre [pieza]: [comentario]"; nada se envía solo. El botón de copiar
    (mamCopyNote) copia la nota al portapapeles. No se guarda nada en el
    navegador: las piezas de diciembre se aprueban y comentan en
    aprobaciones.html, que guarda en Supabase.
    """
    return ('<div class="fb"><textarea rows="2" placeholder="%s"></textarea>'
            '<div class="fb-row"><button type="button" class="fb-btn" data-piece="%s" onclick="mamFeedback(this)">%s</button>'
            '<button type="button" class="fb-btn ghost" data-piece="%s" onclick="mamCopyNote(this)">%s</button></div></div>'
            % (esc(placeholder), esc(piece), esc(label), esc(piece), esc(copy_label)))

NETS = {
    "IG": ("IG", "net-ig"),
    "Instagram": ("IG", "net-ig"),
    "FB": ("FB", "net-fb"),
    "Facebook": ("FB", "net-fb"),
    "TikTok": ("TK", "net-tt"),
    "YT": ("YT", "net-yt"),
    "YouTube": ("YT", "net-yt"),
}
def nets_pills(redes):
    """Convierte 'IG + FB + TikTok + YouTube' en cápsulas con el color de cada marca.

    El color se define una sola vez en el CSS (.net-ig, .net-fb, .net-tt,
    .net-yt). No cambia qué redes lleva cada pieza, solo cómo se muestran.
    """
    if not redes or redes.strip() in ("—", "-"):
        return ""
    out = []
    for tok in redes.split("+"):
        tok = tok.strip()
        if tok in NETS:
            label, cls = NETS[tok]
            out.append('<span class="net %s">%s</span>' % (cls, label))
    return '<div class="nets">%s</div>' % "".join(out) if out else ""

def pv_btn():
    """Botón 'Vista previa': abre el modal con el detalle completo de la pieza."""
    return ('<div class="pv"><button type="button" class="pv-btn" onclick="openPreview(this)">Vista previa</button></div>')

# ---------------------------------------------------------------- datos
# Scripts: n, titulo, fuente, servicio, duracion, hook, cuerpo (beats), cta, caption, aviso
SCRIPTS = [
 dict(n=1, t="Walk In Taller", f="M-13 · 7-ago-2026 (49 likes / 19 comentarios)", v="Marca / Morpheus8", d="45 s",
  h="«Confidence changes how you walk into a room.»",
  b=["Alguien se ve al espejo después de un tratamiento… y se para un poco más erguida.",
     "No se trata de parecer otra persona: es parecer vos, más levantada, más refinada, más equilibrada.",
     "Un plan construido alrededor de vos, nunca talla única."],
  c="Comment CONFIDENCE and tell us — we'll reply with the treatment we'd start with.",
  cap="Confidence has a way of changing how you walk into a room. That's the whole point of what we do — helping you feel like the most confident version of yourself. Come see us in Coral Gables or Aventura."),
 dict(n=2, t="I Just Want the Fat Gone", f="M-02 · 15-oct-2026", v="Venus Bliss Max / QuantumRF", d="45 s",
  h="«“I just want the fat gone.” I hear it every week.»",
  b=["Quitar grasa sin tensar la piel casi nunca se ve como lo imaginaste.",
     "Este equipo hace las dos cosas en una sesión: reducción de grasa y tensión de piel.",
     "El enfoque correcto depende de tu cuerpo y tus metas: por eso empezamos con una consulta."],
  c="Book a body consultation — link in bio.",
  cap="“I just want the fat gone.” That's the most common way patients ask for it — and it's only half the plan. Remove fat without tightening the skin above it and the result rarely looks the way anyone pictured."),
 dict(n=3, t="Don't Throw It Out", f="M-05 · 23-sep-2026 · Rosanna a cámara", v="Skincare / HydraFacial", d="40 s",
  h="«Before you throw this out — watch this.»",
  b=["Purging y un brote real se ven igual, pero necesitan respuestas opuestas.",
     "Purging significa que el producto está funcionando: limpia, luego calma. Un brote significa parar y reevaluar.",
     "¿No sabés cuál es? Traé el producto a tu consulta y te decimos."],
  c="Save this — and bring the product to your next visit.",
  cap="Before you throw out the product, watch this. Purging and a true breakout look similar and need opposite responses. Rosanna breaks down the difference."),
 dict(n=4, t="Tired Eyes? It's Not One Treatment", f="NF-03 No Filter · 9-oct-2026 (24 likes)", v="Relleno de ojeras / PRP", d="45 s",
  h="«Under eyes looking hollow, dark, tired?»",
  b=["La ojera no es un área de un solo tratamiento para todos.",
     "A veces es volumen (relleno). A veces es calidad de piel (PRP). A veces lo mejor es combinar.",
     "Miramos volumen, color y piel, y armamos el plan desde ahí."],
  c="DM us EYES and we'll send you what to ask at your consultation.",
  cap="Under eyes looking hollow, dark, tired? We don't look at the under eye as a one treatment fits all area. Sometimes it's filler, sometimes it's PRP, and sometimes the best result comes from combining them."),
 dict(n=5, t="Your Routine Should Change Too", f="M-09 · 15-sep-2026 · Rosanna a cámara", v="HydraFacial / Morpheus8", d="45 s",
  h="«The season changed. Your routine should too.»",
  b=["El verano deja daño solar. El otoño es cuando lo reparamos y reconstruimos colágeno.",
     "Tres cosas primero: hidratación, daño solar y colágeno. HydraFacial para la superficie, Morpheus8 para lo de abajo.",
     "El orden importa: no apilamos tratamientos, los secuenciamos."],
  c="Book your fall skin consultation — link in bio.",
  cap="The season changed. Your routine should too. Rosanna walks through what your skin actually needs going into fall, from sun damage to collagen."),
 dict(n=6, t="Snatch Your Jawline", f="MO-01 Monaco · 29-oct-2026 (21 interacciones)", v="Morpheus8", d="40 s",
  h="«Tighter skin. Smoother texture. No surgery.»",
  b=["Morpheus8 combina microneedling con radiofrecuencia: reconstruye tu colágeno desde adentro.",
     "Mandíbula, debajo del mentón, cuello: contornea el tercio inferior y suaviza líneas finas.",
     "Somos Top 10% Morpheus8 provider en EE. UU., tres años seguidos."],
  c="Book a Morpheus8 consultation — link in bio.",
  cap="If you want tighter skin, smoother texture, and sculpted definition without surgery, Morpheus8 is the treatment. From a recognized Top 10% provider in the US, 3 years in a row."),
 dict(n=7, t="Your First Visit Shouldn't Feel Intimidating", f="NF-02 No Filter · 8-oct-2026 (18 likes)", v="Consulta inicial", d="40 s",
  h="«Your first medspa visit shouldn't feel intimidating.»",
  b=["Lugar nuevo, gente nueva, alguien mirando tu piel de cerca: lo entendemos.",
     "Acá escuchamos primero, explicamos cada paso y nunca recomendamos un tratamiento que no necesitás.",
     "Si lo venís pensando… esta es tu señal."],
  c="Book your first consultation — link in bio.",
  cap="Your first MedSpa appointment shouldn't feel intimidating. The best results start with the right guidance, a personalized approach, and a team that makes you feel comfortable every step of the way."),
 dict(n=8, t="Three Clocks", f="M-11 · 28-ago-2026", v="HydraFacial / Botox / Morpheus8", d="50 s",
  h="«Your skin, your muscles, and your collagen all work on different clocks.»",
  b=["HydraFacial mantiene la superficie limpia e hidratada: mensual.",
     "Botox suaviza el movimiento: cada 3–4 meses.",
     "Morpheus8 estimula colágeno: una serie, cada 4–6 semanas."],
  c="Save this post — and book your next visit through the link in bio.",
  cap="Your skin, your muscles, and your collagen all work on different clocks. HydraFacial keeps the surface clear and hydrated on a monthly cycle. Botox softens movement for three to four months at a time. Morpheus8 stimulates collagen through a series of treatments spaced four to six weeks apart."),
 dict(n=9, t="Where Does Age Show First?", f="R7 · deck de noviembre (23-nov)", v="Morpheus8 / inyectables", d="45 s",
  h="«Where does age show first? Not where you think.»",
  b=["La mayoría mira las arrugas. Yo miro tres lugares primero.",
     "Uno: debajo de los ojos. Dos: el cuello. Tres: la mandíbula. Ahí es donde se van primero el volumen y el colágeno.",
     "La buena noticia: también son los lugares que mejor responden."],
  c="Comment AGE and tell us where you notice it first.",
  cap="Where does age show first? Rosanna shows you the three places aging appears before anywhere else — and why those are also the places that respond best."),
 dict(n=10, t="What Is PRP?", f="R5 · deck de noviembre (19-nov, Día Internacional del Hombre)", v="PRP", d="45 s",
  h="«What is PRP? Everyone asks. Almost no one explains it.»",
  b=["PRP es tu propia sangre: tomamos una muestra pequeña, concentramos las plaquetas y las ponemos donde tu piel necesita reparación.",
     "Las plaquetas llevan factores de crecimiento: no agregamos nada extraño, le decimos a tu piel que se cure sola.",
     "Funciona para calidad de piel, para cabello y, sí, también para hombres."],
  c="Book a PRP consultation — link in bio.",
  cap="What is PRP? Explained by Rosanna. PRP uses your own platelets to support skin repair, hair, and rejuvenation — for women and for men."),
 dict(n=11, t="Where Can Sculptra Go?", f="R4 · deck de noviembre (14-nov) + Monaco", v="Sculptra", d="45 s",
  h="«Where can Sculptra go? More places than you think.»",
  b=["Rostro: restaurar volumen perdido con el tiempo. No rellenar. Restaurar.",
     "Cuello: para la piel que se ve más fina cada año.",
     "Y sí: glúteos. Un levantamiento no quirúrgico. Sculptra no funciona como el relleno: estimula tu propio colágeno, los resultados se construyen gradualmente."],
  c="Book a Sculptra consultation — link in bio.",
  cap="Where can Sculptra go? Face, neck, and buttocks. Sculptra stimulates your body's own collagen for gradual, natural-looking results."),
 dict(n=12, t="Why QuantumRF?", f="M-20 · 12-jun-2026", v="QuantumRF (15% off siempre activo)", d="45 s",
  h="«Why QuantumRF? Because it does two things at once.»",
  b=["Apunta a los bolsillos de grasa y tensa la piel al mismo tiempo.",
     "Abdomen, brazos, muslos, mandíbula: un resultado más refinado y esculpido.",
     "Mínimo tiempo de recuperación y resultados que pueden durar hasta dos años."],
  c="Book a QuantumRF consultation — link in bio.",
  cap="Why QuantumRF? It targets fat pockets while tightening the skin at the same time, creating a more refined and sculpted result across the abdomen, arms, thighs, and jawline. QuantumRF 15% off."),
 dict(n=13, t="54, Refreshed, Still You", f="M-19 + M-12 · membresía", v="Membresía «More Than Beauty Club»", d="45 s",
  h="«54. Refreshed. And still completely natural.»",
  b=["La diferencia no es un tratamiento. Es la constancia.",
     "La membresía está diseñada para mantener resultados sutiles y personalizados en el tiempo: tratamientos mensuales y precios de miembro.",
     "Seguís viéndote como vos: solo más levantada, más refinada, más equilibrada."],
  c="Call us to learn more about becoming a member — (305) 356-7402.",
  cap="54, refreshed, and still completely natural. The difference is consistency. Our membership is designed to maintain subtle, personalized results over time."),
]

SCRIPTS += [
 dict(n=14, t="The Contour Edit", f="R2 · deck de noviembre (7-nov) + Q4", v="Inyectables — $200 off gastando $1,000+ (hasta 26-nov)", d="50 s",
  h="«“I don't want to look overdone.” I hear it every day.»",
  b=["Dieciséis años en antienvejecimiento me enseñaron una cosa: el mejor inyectable es el que nadie nota.",
     "Mapeamos cada jeringa a tu anatomía. Sin volumen exagerado, sin sobrecarga: solo equilibrio.",
     "Este mes, The Contour Edit: $200 off gastando $1,000 o más en inyectables, hasta el 26 de noviembre."],
  c="Book before November 26 — link in bio.",
  cap="“I don't want to look overdone.” After sixteen years in anti-aging, Rosanna knows: the best injectable is the one nobody notices. The Contour Edit — $200 off when you spend $1,000+ on injectables, until November 26."),
 dict(n=15, t="The Glow Duo", f="Estática deck 4-nov + Q4", v="HydraFacial + Aerolase — 20% off el primer dúo (hasta 26-nov)", d="40 s",
  h="«Two treatments. One glow. Twenty percent off.»",
  b=["HydraFacial limpia, extrae y rehidrata. Aerolase apunta al enrojecimiento y la textura.",
     "Juntos hacen lo que ninguno hace solo: un glow de primer plano. Por eso lo llamamos The Close-Up.",
     "20% off tu primer Glow Duo, hasta el 26 de noviembre."],
  c="Book your first Glow Duo — link in bio.",
  cap="The Glow Duo — 20% off your first HydraFacial + Aerolase. HydraFacial gently extracts, cleanses and re-hydrates; Aerolase targets redness and texture. Together: the close-up glow. Until November 26."),
 dict(n=16, t="15% Off Morpheus8", f="M-06 + M-18", v="Morpheus8", d="40 s",
  h="«Lift. Tighten. Refine. Three words. One treatment.»",
  b=["Morpheus8: microneedling más radiofrecuencia, reconstruyendo colágeno desde adentro.",
     "El nuevo Morpheus8 Burst nos da más flexibilidad: comodidad, calidad de piel, grosor, pigmentación.",
     "Somos Top 10% provider reconocido en EE. UU., tres años seguidos."],
  c="Ask about Morpheus8 series pricing — link in bio.",
  cap="Lift. Tighten. Refine. Morpheus8 from a recognized Top 10% provider in the US, 3 years in a row. Morpheus8 Burst offers greater flexibility during treatment.",
  w="El 15% del caption M-06 puede estar vencido: el Q4 trae $200 off la serie como siempre activa. Confirmar con Rosanna cuál rige antes de publicar."),
 dict(n=17, t="Results Matter", f="M-17 · 29-jun-2026 (25 likes)", v="Testimonio / marca", d="40 s",
  h="«“I not only see a difference — I want to come back.”»",
  b=["Los resultados importan. También la experiencia detrás de ellos.",
     "Un plan personalizado, cuidado continuo, un equipo que conoce tu piel, no solo tu historia clínica.",
     "Escuchar que nuestras pacientes quieren volver… por eso hacemos lo que hacemos."],
  c="Read more patient stories — link in bio.",
  cap="Results matter. So does the experience behind them. Hearing that our patients not only see a difference, but want to come back, is why we do what we do.",
  w="Requiere paciente real con consentimiento grabado; sin eso, no se graba."),
 dict(n=18, t="I Do It Too", f="MO-04 Monaco · 31-oct-2026", v="Inyectables / equipo", d="35 s",
  h="«I don't just recommend it. I do it too.»",
  b=["Precisión, técnica, atención al detalle: eso es cada procedimiento acá.",
     "Y cuando me siento yo en la silla, siento lo que sienten nuestras pacientes.",
     "Practicar lo que predicamos. Ese es el estándar."],
  c="Meet the team — link in bio.",
  cap="A little behind-the-scenes: practicing what we preach. Precision, technique, and attention to detail are at the heart of every procedure."),
 dict(n=19, t="Real Transformations (serie, parte 1)", f="MO-07/08 Monaco · 1-nov-2026", v="Marca / varios", d="45 s",
  h="«Real transformations are about confidence — not changing who you are.»",
  b=["Nos especializamos en mejoras de aspecto natural: refrescar, esculpir, levantar, rejuvenecer.",
     "Morpheus8, balance facial, contorno de mandíbula, rellenos, Sculptra, Tox.",
     "Parte uno de una serie. Siguiente: una paciente real, un plan real."],
  c="Follow for part two.",
  cap="Real transformations are about confidence, not changing who you are. At Med Aesthetics Miami, we specialize in natural-looking aesthetic enhancements designed to refresh, sculpt, lift, and rejuvenate your appearance.",
  w="La parte 2 necesita paciente real con consentimiento y antes/después verificado."),
 dict(n=20, t="Because I Wanted To", f="R6 · deck de noviembre (21-nov)", v="Retoques / Botox / HydraFacial", d="35 s",
  h="«“What's the occasion?” Nothing. I just wanted to.»",
  b=["No necesitás una boda. No necesitás un cumpleaños.",
     "Un retoque no es vanidad. Es mantenimiento, como el gimnasio o la peluquería.",
     "Si venís esperando una razón… esta es."],
  c="Book your refresh — link in bio.",
  cap="You don't need a special occasion for a refresh. Because I wanted to. Book your appointment through the link in bio."),
 dict(n=21, t="A Few Things You'll Find Here", f="R3 · deck de noviembre (12-nov)", v="Tour / Morpheus8 / inyectables", d="45 s",
  h="«A few things you'll find at Med Aesthetics Miami.»",
  b=["Primero: un equipo que escucha antes de recomendar.",
     "Segundo: Morpheus8, nuestro tratamiento más preguntado.",
     "Tercero: inyectables mapeados a tu rostro. Nunca talla única. Y el cuidado está en los detalles."],
  c="Book a visit — Coral Gables or Aventura, link in bio.",
  cap="A few things you'll find at Med Aesthetics Miami. A team that listens, Morpheus8, and injectables mapped to your face. The care is in the details."),
 dict(n=22, t="The Plate", f="R1 · deck de noviembre (2-nov)", v="Evolysse / Radiesse", d="30 s",
  h="«I have a lot on my plate right now.»",
  b=["La bandeja en cuestión: Evolysse para volumen suave, Radiesse para estructura y colágeno con el tiempo.",
     "¿Cuál agarrás primero?"],
  c="Comment EVOLYSSE or RADIESSE — we'll tell you which fits you.",
  cap="I have a lot on my plate right now. The plate in question. Which one are you picking up first?"),
 dict(n=23, t="QuantumRF Legs & Knees", f="R8 · deck de noviembre (28-nov)", v="QuantumRF corporal", d="45 s",
  h="«Legs and knees. The area nobody talks about.»",
  b=["QuantumRF tensa la piel y apunta a la grasa en la misma sesión.",
     "Paciente real, resultados reales. Individual results vary.",
     "Black Friday hasta el 30 de noviembre. La consulta la podés reservar hoy."],
  c="Book a QuantumRF consultation — link in bio.",
  cap="Before and after: QuantumRF on legs and knees. Black Friday continues until November 30. Individual results vary.",
  w="BLOQUEADO: láser y QuantumRF Black Friday a confirmar por Rosanna y orden del antes/después. Morpheus8 $1.750 CONFIRMADO 10-nov. No grabar sin eso."),
 dict(n=24, t="Last Day of Black Friday", f="R9 · deck de noviembre (30-nov)", v="Black Friday", d="30 s",
  h="«Today is the last day. That's it.»",
  b=["Black Friday termina esta noche. Láser de cuerpo completo, Morpheus8, QuantumRF: los paquetes terminan con él.",
     "Si lo venís pensando… este es el momento.",
     "Llamanos o tocá el link en bio. Antes de medianoche."],
  c="Call (305) 356-7402 — today.",
  cap="Last day of Black Friday. Packages end tonight. Call (305) 356-7402 or tap the link in bio. #blackfriday #cybermonday",
  w="BLOQUEADO: láser y QuantumRF Black Friday a confirmar por Rosanna (Morpheus8 $1.750 CONFIRMADO 10-nov). Sin los precios restantes, este reel NO se puede publicar."),
 dict(n=25, t="Glass Skin", f="SK-01 SKINNEY + LU-02 LUX (9 comentarios)", v="HydraFacial", d="35 s",
  h="«“Oh my gosh, my skin looks like glass!”»",
  b=["Ella ya se cuida la piel. Y aun así dijo eso después de un HydraFacial.",
     "Extrae suavemente, limpia y rehidrata. Eso es todo. Sin drama, sin recuperación.",
     "Tu mejor glow, en una sesión."],
  c="Book your HydraFacial — link in bio.",
  cap="Get your best glow with HydraFacial. It gently extracts, cleanses and re-hydrates the skin to leave you with perfect glass skin.",
  w="La cita «glass» es de una clienta de LUX, no de Med: debe ser una clienta real de Med o se quita la cita."),
 dict(n=26, t="Retire the Razor", f="Q4 noviembre + SK-04 + R5", v="Láser para hombres — sesión bonus (hasta 26-nov)", d="40 s",
  h="«Men need treatments too. Yes — including laser.»",
  b=["Afeitarse todos los días. Irritación. Vellos encarnados. ¿Te suena?",
     "El láser termina ese ciclo. Y este mes, una sesión bonus viene con el paquete.",
     "Misma clínica, mismo cuidado, misma discreción."],
  c="Book a men's laser consultation — link in bio.",
  cap="Men need treatments too. Retire the Razor — a bonus session with your men's laser package, until November 26. Laser Hair Removal 30% off, always on."),
]

# Calendario 10–30 nov: (dia, formato, tema, fuente, redes, nota)
CALENDAR = [
 ("mar 10 nov", "Carrusel", "«QuantumRF: Men Included» — antes/después abdomen masculino", "Deck · G-02", "IG + FB + TikTok + YouTube", "Confirmar el orden correcto del antes/después + foto real con consentimiento. Diseño borrador con las fotos pendientes ya visible en esta tarjeta.", "En FB como álbum multi-foto, en TK como carrusel de fotos (Photo Mode, desde el celular) y en YT como publicación de Comunidad con imágenes."),
 ("mié 11 nov", "Reel", "Rosanna a cámara: purging vs. breakout («Before you throw out the product…»)", "Banco · guion #3", "IG + FB + TikTok + YouTube", "Guion y video con Rosanna", "También en TK y como Short en YT."),
 ("jue 12 nov", "Reel", "«A FEW THINGS YOU'LL FIND AT MED AESTHETICS MIAMI» — Rosanna muestra tratamientos", "Deck R3 · guion #21", "IG + FB + TikTok + YouTube", "Video con Rosanna", ""),
 ("vie 13 nov", "Estática", "Tarjeta oferta siempre activa: Botox $10/unidad", "Q4 · G-05", "IG + FB + TikTok + YouTube", "Aprobar diseño de la tarjeta", "También como foto en TK y como publicación de Comunidad con imagen en YT."),
 ("sáb 14 nov", "Reel", "Sculptra — «WHERE CAN SCULPTRA GO?» (rostro, cuello, glúteos)", "Deck R4 · guion #11", "IG + FB + TikTok + YouTube", "Sin video todavía: Vallure no entregó la carpeta de noviembre; decidir si se le pide, se filma o se cambia el post", ""),
 ("dom 15 nov", "Carrusel", "Checklist «Preguntas para tu consulta» v2, con pregunta final para comentarios", "Banco · G-10", "IG + FB + TikTok + YouTube", "Contenido del checklist + CTA final", "En FB como álbum multi-foto, en TK como carrusel de fotos (Photo Mode, desde el celular) y en YT como publicación de Comunidad con imágenes."),
 ("lun 16 nov", "Reel", "Línea de tiempo de tratamientos: HydraFacial mensual, Botox 3–4 meses, Morpheus8 cada 4–6 semanas", "Banco · guion #8", "IG + FB + TikTok + YouTube", "Video y tiempos indicados", "También en TK y como Short en YT."),
 ("mar 17 nov", "Carrusel", "QuantumRF — antes/después de brazos; «individual results vary»", "Deck · G-03", "IG + FB + TikTok + YouTube", "Foto real con consentimiento", "En FB como álbum multi-foto, en TK como carrusel de fotos (Photo Mode, desde el celular) y en YT como publicación de Comunidad con imágenes."),
 ("mié 18 nov", "Reel", "Ángulo «confianza» (el de mejor rendimiento de Med: M-13)", "Banco · guion #1", "IG + FB + TikTok + YouTube", "Definir si es material nuevo de la jornada o remontaje", "También en TK y como Short en YT."),
 ("jue 19 nov", "Reel", "«What is PRP? Explained by Rosanna» — Día Internacional del Hombre", "Deck R5 · guion #10", "IG + FB + TikTok + YouTube", "Video con Rosanna", ""),
 ("vie 20 nov", "Estática", "Tarjeta oferta siempre activa: Morpheus8 $200 off la serie — solo Aventura", "Q4 · G-07", "IG + FB + TikTok + YouTube", "Diseño + aclarar «Aventura Location Only»", "También como foto en TK y como publicación de Comunidad con imagen en YT."),
 ("sáb 21 nov", "Reel", "No hace falta ocasión especial para un retoque («Because I wanted to»)", "Deck R6 · guion #20", "IG + FB + TikTok + YouTube", "Video", ""),
 ("dom 22 nov", "Carrusel", "«Retire the Razor» zona por zona (espalda, pecho, cuello, línea de barba)", "Q4 · G-12", "IG + FB + TikTok + YouTube", "Rosanna confirma sesiones por zona", "En FB como álbum multi-foto, en TK como carrusel de fotos (Photo Mode, desde el celular) y en YT como publicación de Comunidad con imágenes."),
 ("lun 23 nov", "Reel", "«Where does age show first?» — Rosanna muestra dónde se nota primero el envejecimiento", "Deck R7 · guion #9", "IG + FB + TikTok + YouTube", "Video con Rosanna", ""),
 ("mar 24 nov", "Reel", "«Why QuantumRF?» — grasa + tensión de piel en una sesión", "Banco · guion #12", "IG + FB + TikTok + YouTube", "Video y contenido", "También en TK y como Short en YT."),
 ("mié 25 nov", "Estática", "Tarjeta oferta: Glow Duo, 20% off primer HydraFacial + Aerolase — últimos días (vence 26-nov)", "Q4 · G-01", "IG + FB + TikTok + YouTube", "Diseño de la tarjeta", "También como foto en TK y como publicación de Comunidad con imagen en YT."),
 ("jue 26 nov", "Estática", "Recordatorio último día: ofertas de noviembre vencen hoy (Glow Duo, The Contour Edit, Retire the Razor)", "Q4", "IG + FB + TikTok + YouTube", "Texto y diseño. Además: apagar anuncios de noviembre en Meta Ads", "También como foto en TK y como publicación de Comunidad con imagen en YT."),
 ("vie 27 nov", "Carrusel", "«Black Friday Package Event»", "Deck · G-04", "IG + FB + TikTok + YouTube", "Morpheus8 $1.750 confirmado 10-nov; láser y QuantumRF a confirmar por Rosanna", "En FB como álbum multi-foto, en TK como carrusel de fotos (Photo Mode, desde el celular) y en YT como publicación de Comunidad con imágenes."),
 ("sáb 28 nov", "Reel", "Antes/después QuantumRF corporal (piernas/rodillas); Black Friday hasta 30-nov", "Deck R8 · guion #23", "IG + FB + TikTok + YouTube", "«NOT CONFIRMED»: precios Black Friday + foto real con consentimiento", ""),
 ("dom 29 nov", "Sin pieza definida", "—", "—", "—", "Falta definir: recordatorio Black Friday, reel de humor o no publicar", ""),
 ("lun 30 nov", "Reel", "Último día de Black Friday; incluye #cybermonday", "Deck R9 · guion #24", "IG + FB + TikTok + YouTube", "Láser y QuantumRF Black Friday a confirmar por Rosanna (Morpheus8 $1.750 confirmado 10-nov)", ""),
]

# Calendario diciembre 2026: (dia, formato, tema, fuente, redes, nota, adapt)
# Fuente: med-calendario-diciembre-2026.xlsx (entregado 29-nov-2026).
# 31 días, 31 piezas: 14 videos principales + 8 Spark Reels + 9 carruseles.
# Las 3 ofertas de diciembre del Q4 (Midnight Kiss, Already Snatched,
# Drop a Hint) NO tienen pieza con fecha en este calendario todavía.
CALENDAR_DIC = [
 ("mar 1 dic", "Reel", "Botox en acción: así se ve una sesión real en Med", "Material ya filmado", "IG + FB + TikTok + YouTube", "Editar el clip de Rosanna aplicando Botox a la paciente 1. Texto en pantalla + música. No hace falta filmar nada nuevo.", ""),
 ("mié 2 dic", "Carrusel", "Botox sin miedo: dónde va y cuánto dura", "Reciclado de noviembre — pieza de Botox", "IG + FB + TikTok + YouTube", "5–7 láminas: frente, líneas 11, patas de gallo, duración y cuidados. Última lámina con letra chica de Florida (Estatuto 456.062, opción A ya aprobada). Sin precio en la imagen; precio y CTA en el caption.", ""),
 ("jue 3 dic", "Reel", "Depilación láser indolora, en vivo", "Reciclado de noviembre — «Retire the Razor»", "IG + FB + TikTok + YouTube", "Editar el clip de la empleada haciendo láser. Gancho: «¿Duele? Mirá esto.» Texto en pantalla sobre el procedimiento.", ""),
 ("vie 4 dic", "Spark Reel", "Cuenta regresiva de fiestas: tu piel todavía está a tiempo", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Spark Reel de 7–12 s: foto de la clínica o de un tratamiento + cuenta regresiva a Navidad + CTA reservar. La misma chispa se reusa el 28-dic, versión Año Nuevo.", ""),
 ("sáb 5 dic", "Reel", "Botox, paciente 2: el detalle que hace la diferencia", "Material ya filmado", "IG + FB + TikTok + YouTube", "Segundo clip de Rosanna aplicando Botox (segunda mujer). Otro ángulo: detalle de inyección + explicación en texto en pantalla. No repetir el mismo plano del 1-dic.", ""),
 ("dom 6 dic", "Carrusel", "Guía para regalar bienestar: Gift Card y tratamientos para regalar", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Láminas para ella, para él y Gift Card: cómo comprarla y CTA. Confirmar con Rosanna el monto y la vigencia de la Gift Card antes de publicar. A CONFIRMAR POR ROSANNA", ""),
 ("lun 7 dic", "Spark Reel", "Lo que dicen nuestras clientas: reseña destacada", "Evergreen — Spark Reel", "IG + FB + TikTok + YouTube", "Spark Reel de 10 s: reseña real (texto) sobre B-roll de la clínica. Usar solo reseñas públicas y reales, sin inventar testimonios. Si no hay reseña lista, usar una frase de agradecimiento de la comunidad.", ""),
 ("mar 8 dic", "Reel", "Rosanna: el miedo a quedar «overfilled» con inyectables", "Reciclado de noviembre — reel del 7-nov no publicado", "IG + FB + TikTok + YouTube", "Guion a cámara de Rosanna: resultado natural vs. sobrecargado. Filmar en la jornada de esta semana. PRIORIDAD 1 de la jornada de filmación.", ""),
 ("mié 9 dic", "Carrusel", "QuantumRF: Men Included — antes/después de abdomen", "Reciclado de noviembre — carrusel del 10-nov", "IG + FB + TikTok + YouTube", "Carrusel con antes/después masculino. Confirmar el orden correcto del antes/después y el consentimiento antes de armarlo. Bloqueado hasta esa confirmación de Rosanna. A CONFIRMAR POR ROSANNA", ""),
 ("jue 10 dic", "Reel", "Rosanna: ¿dónde se nota primero la edad?", "Reciclado de noviembre — reel del 23-nov no publicado", "IG + FB + TikTok + YouTube", "Rosanna muestra cuello, contorno de ojos y manos. Filmar en la jornada de esta semana, en el mismo bloque que el del 8-dic.", ""),
 ("vie 11 dic", "Spark Reel", "3 errores antes de tu cita de Botox", "Evergreen — Spark Reel", "IG + FB + TikTok + YouTube", "Spark Reel de texto animado sobre el B-roll de Botox ya filmado: sin alcohol, sin maquillaje, avisar medicación. Texto orientativo: validar los 3 tips con Rosanna. A CONFIRMAR POR ROSANNA", ""),
 ("sáb 12 dic", "Reel", "Sculptra: ¿dónde puede ir? Rostro, cuello y más", "Reciclado de noviembre — reel del 14-nov no publicado", "IG + FB + TikTok + YouTube", "Rosanna a cámara explicando las zonas. Filmar en la jornada de esta semana.", ""),
 ("dom 13 dic", "Carrusel", "Holiday Glow Timeline: 3, 2 y 1 semana antes de las fiestas", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Cronograma: qué tratamiento conviene según cuánto falta para Navidad o Año Nuevo. Sin prometer resultados en plazos no confirmados. Validar los plazos con Rosanna. A CONFIRMAR POR ROSANNA", ""),
 ("lun 14 dic", "Spark Reel", "«I have a lot on my plate» — versión Spark Reel", "Reciclado de noviembre — reel del 2-nov no publicado", "IG + FB + TikTok + YouTube", "Versión Spark Reel: foto de la bandeja o de los productos + texto de la tendencia. Si hay clip en la jornada, se reemplaza por la versión filmada. No usar fotos de pacientes como decoración.", ""),
 ("mar 15 dic", "Reel", "Láser en invierno: por qué esta es la mejor época para empezar", "Material ya filmado", "IG + FB + TikTok + YouTube", "Reeditar el material de láser ya filmado con otro enfoque: época ideal, menos sol, llegar lista al verano. Planos distintos a los del 3-dic.", ""),
 ("mié 16 dic", "Carrusel", "QuantumRF en brazos: antes/después", "Reciclado de noviembre — carrusel del 17-nov", "IG + FB + TikTok + YouTube", "Carrusel antes/después de brazos con «individual results vary». Confirmar consentimiento y orden. Bloqueado hasta el consentimiento. A CONFIRMAR POR ROSANNA", ""),
 ("jue 17 dic", "Reel", "Rosanna explica: ¿qué es el PRP?", "Reciclado de noviembre — reel del 19-nov no publicado", "IG + FB + TikTok + YouTube", "Explicación simple a cámara. Filmar en la jornada de esta semana, en el mismo bloque que Sculptra.", ""),
 ("vie 18 dic", "Spark Reel", "Antes/después en 7 segundos", "Evergreen — Spark Reel", "IG + FB + TikTok + YouTube", "Spark Reel: foto antes → después + nombre del tratamiento. Solo con material con consentimiento confirmado. Si no hay consentimiento, reemplazar por un tip de cuidado de piel.", ""),
 ("sáb 19 dic", "Reel", "Tratamiento corporal en abdomen — pieza con el clip ya filmado", "Material ya filmado — condicional", "IG + FB + TikTok + YouTube", "Material ya filmado: mujer con tratamiento en la panza, tratamiento SIN IDENTIFICAR. Primero averiguar qué es (¿QuantumRF? ¿Morpheus8 corporal? ¿otro?) y recién ahí titular y editar. NO publicar ni titular hasta identificarlo. Plan B: compilación de mejores momentos de Botox + láser ya filmados.", ""),
 ("dom 20 dic", "Carrusel", "Glow Duo y The Contour Edit, explicados simple", "Reciclado de noviembre — estática del 4-nov no publicada", "IG + FB + TikTok + YouTube", "Qué incluye cada paquete, para quién es y CTA. Actualizar las condiciones y el precio a diciembre con Rosanna; no reutilizar precios vencidos de noviembre. A CONFIRMAR POR ROSANNA", ""),
 ("lun 21 dic", "Spark Reel", "¿Duele la depilación láser? Respuesta en 8 segundos", "Evergreen — Spark Reel", "IG + FB + TikTok + YouTube", "Spark Reel con el clip de láser ya filmado + texto: «indolora» + invitación a probarla. Reuso de material, plano distinto.", ""),
 ("mar 22 dic", "Reel", "Rosanna: un retoque no necesita una ocasión especial — «Because I wanted to»", "Reciclado de noviembre — reel del 21-nov no publicado", "IG + FB + TikTok + YouTube", "Rosanna a cámara, tono cercano, versión fiestas. Filmar en la jornada de esta semana; puede filmarse junto al del 8-dic.", ""),
 ("mié 23 dic", "Carrusel", "Antes de Navidad: últimos cupos y horarios especiales", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Láminas con horarios de la semana de Navidad y CTA reservar. Confirmar los horarios del 24 y 25-dic con Rosanna. A CONFIRMAR POR ROSANNA", ""),
 ("jue 24 dic", "Reel", "A few things you'll find at Med Aesthetics Miami", "Reciclado de noviembre — reel del 12-nov no publicado", "IG + FB + TikTok + YouTube", "Rosanna muestra la clínica y los tratamientos (Morpheus8, inyectables, láser). Filmar en la jornada de esta semana; publicar temprano por Nochebuena. Ideal filmarlo como recorrido en la misma jornada.", ""),
 ("vie 25 dic", "Spark Reel", "Merry Christmas — gracias por ser parte de Med", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Spark Reel de 10 s de saludo: foto de la clínica o del equipo + texto de agradecimiento. Sin venta agresiva el 25-dic. Programable con anticipación.", ""),
 ("sáb 26 dic", "Reel", "Después de las fiestas: cómo recupera tu piel", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Rosanna a cámara con 3 cuidados post-fiestas, o versión B-roll si no llega la filmación. Se filma anticipado en la jornada de esta semana, con guion de cierre. Guion anticipado: se filma a principios de diciembre, se publica el 26.", ""),
 ("dom 27 dic", "Carrusel", "Propósitos de piel 2027: tu plan por trimestres", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Plan simple por trimestre (sin promesas médicas no validadas) + CTA consulta de enero. Validar con Rosanna. A CONFIRMAR POR ROSANNA", ""),
 ("lun 28 dic", "Spark Reel", "Faltan 3 días para Año Nuevo: último llamado Glow", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Misma chispa de cuenta regresiva del 4-dic, versión Año Nuevo + CTA. Reusa la chispa de cuenta regresiva del 4-dic.", ""),
 ("mar 29 dic", "Reel", "Pieza con la persona ya filmada aún sin identificar", "Material ya filmado — condicional", "IG + FB + TikTok + YouTube", "Material ya filmado: otra persona sin identificar. Identificar persona y tratamiento antes de guionar. NO publicar hasta identificar. Plan B si no se identifica: compilación «Lo mejor de diciembre» con Botox + láser ya filmados. El Plan B no depende de nadie.", ""),
 ("mié 30 dic", "Carrusel", "Lo mejor de 2026 en Med: 16 años junto a ustedes", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Recap: fundada en 2010, 16 años, agradecimiento a la comunidad (línea del Small Business Saturday del 29-nov). Sin fotos de pacientes sin consentimiento.", ""),
 ("jue 31 dic", "Reel", "Rosanna cierra el año: gracias + tu Glow Up 2027 empieza en enero", "Nuevo — diciembre", "IG + FB + TikTok + YouTube", "Rosanna a cámara: agradecimiento + invitación a reservar en enero. Filmar anticipado en la jornada de esta semana, con guion de cierre. Última pieza del año. Dejarla filmada en la jornada.", ""),
]

# Piezas gráficas G-01..G-15: (id, pieza, tipo, fecha, falta)
GRAPHICS = [
 ("G-01", "Estática-resumen ofertas noviembre (Glow Duo + The Contour Edit + Retire the Razor)", "Tipo 2 · Tarjeta de oferta", "Deck 4-nov — a decidir: recuperar o seguir desde el 10-nov", "Decisión de Daniel/Rosanna: ¿se recupera el 4-nov o se descarta?"),
 ("G-02", "Carrusel «QuantumRF: Men Included» (antes/después abdomen masculino)", "Tipo 1 · Antes / después", "Mar 10-nov", "Confirmar el orden del antes/después + foto real con consentimiento. Diseño borrador con las fotos pendientes ya visible en esta tarjeta."),
 ("G-03", "Carrusel QuantumRF antes/después de brazos", "Tipo 1 · Antes / después", "Mar 17-nov", "Foto real con consentimiento + «individual results vary»"),
 ("G-04", "Carrusel «Black Friday Package Event»", "Tipo 2 · Tarjeta de oferta", "Vie 27-nov", "Carrusel v6 visible (nombres en Great Vibes, logo limpio). Morpheus8 $1.750 confirmado; láser $999 y QuantumRF $2.500/$3.000 a confirmar por Rosanna."),
 ("G-05", "Tarjeta oferta siempre activa — Botox $10/unidad", "Tipo 2 · Tarjeta de oferta", "Rotación", "v7 con logo limpio y precio en Fira Bold dorado — pendiente de aprobación de Rosanna. (La v6 quedó descartada.)"),
 ("G-06", "Tarjeta oferta siempre activa — Láser 30% off", "Tipo 2 · Tarjeta de oferta", "Rotación", "Aprobación del diseño"),
 ("G-07", "Tarjeta oferta siempre activa — Morpheus8 $200 off la serie", "Tipo 2 · Tarjeta de oferta", "Rotación", "Aclarar «Aventura Location Only»"),
 ("G-08", "Tarjeta oferta siempre activa — QuantumRF 15% off", "Tipo 2 · Tarjeta de oferta", "Rotación", "Aprobación del diseño"),
 ("G-09", "Tarjeta oferta siempre activa — Rejuvenecimiento vaginal 30% off", "Tipo 2 · Tarjeta de oferta", "Rotación", "Aprobación de Rosanna (tema sensible: tono y foto)"),
 ("G-10", "Carrusel checklist «Preguntas para tu consulta» v2", "Tipo 3 · Checklist «guardable»", "Dom 15-nov", "Revisión del contenido + CTA final"),
 ("G-11", "Carrusel «Tu preparación para fotos de fiestas» (Glow Duo)", "Tipo 3 · Checklist «guardable»", "Semana 16–22 nov", "Rosanna confirma los tiempos antes del evento"),
 ("G-12", "Carrusel «Retire the Razor» zona por zona", "Tipo 5 · Educativo de tratamiento", "Dom 22-nov", "Rosanna confirma sesiones por zona"),
 ("G-13", "Foto testimonial con cita (formato VIO)", "Tipo 4 · Testimonial", "Sin fecha — a definir", "Falta testimonio real + consentimiento escrito"),
 ("G-14", "Estática credencial Top 10% Morpheus8 + 3 sedes", "Tipo 7 · Credencial", "Rotación", "Arte oficial del sello InMode (si existe)"),
 ("G-15", "Estática «para dos / regalo» (formato LUX)", "Tipo 6 · Para dos / regalo", "Sin fecha — NO producir en noviembre", "Confirmar si Med ofrece algo «para dos» o gift cards en noviembre"),
]

# Ofertas: (grupo, nombre, detalle, vigencia, confirmar?)
OFFERS = [
 ("Siempre activas", "Láser depilación", "30% off", "Siempre", False),
 ("Siempre activas", "Rejuvenecimiento vaginal", "30% off", "Siempre", False),
 ("Siempre activas", "Botox", "$10 / unidad", "Siempre", False),
 ("Siempre activas", "Morpheus8 (serie)", "$200 off la serie — solo sede Aventura", "Siempre", False),
 ("Siempre activas", "QuantumRF", "15% off", "Siempre", False),
 ("Noviembre · 1–26 nov", "Glow Duo — HydraFacial + Aerolase", "20% off el primer Glow Duo", "Hasta 26-nov", False),
 ("Noviembre · 1–26 nov", "The Contour Edit — Inyectables", "$200 off gastando $1,000+ en inyectables", "Hasta 26-nov", False),
 ("Noviembre · 1–26 nov", "Retire the Razor — Láser para hombres", "Sesión bonus con paquete de láser para hombres", "Hasta 26-nov", False),
 ("Black Friday · 27–30 nov", "Láser cuerpo completo", "$999 + sesión bonus", "27–30 nov", True),
 ("Black Friday · 27–30 nov", "Morpheus8 (paquete de 3)", "$1,750", "27–30 nov", False),
 ("Black Friday · 27–30 nov", "QuantumRF", "$2,500 cara / $3,000 cuerpo", "27–30 nov", True),
 ("Diciembre", "Lip Filler «The Midnight Kiss»", "15% off", "Reservar antes del 10-dic", False),
 ("Diciembre", "QuantumRF «New Year, Already Snatched»", "HydraFacial de regalo con la serie", "Diciembre", False),
 ("Diciembre", "Gift Cards «Drop a Hint»", "$250 + $50 bonus", "Diciembre", False),
]

PENDIENTES = [
 "Orden del antes/después del carrusel del 10-nov (lo pidió Rosanna; el set auditado 14-nov está listo, falta el consentimiento escrito de las pacientes).",
 "Precios del Black Friday 27–30 nov: Morpheus8 $1.750 CONFIRMADO 10-nov; láser $999 y QuantumRF $2.500/$3.000 a confirmar.",
 "Máquina de láser del Black Friday: confirmar con Rosanna (Soprano, Motus, Apogee o Candela) + foto real de la máquina de láser y del QuantumRF.",
 "Video Black Friday: concepto flip cancelado 14-nov; decidir formato (determinista con stills, plantilla de After Effects o re-pensar).",
 "Reel Sculptra del 14-nov: sin video (Vallure no entregó la carpeta); decidir si se le pide, se filma o se cambia el post.",
 "Posts del 2, 4 y 7-nov: recuperar o seguir desde el 10-nov.",
 "Fecha de la jornada de filmación mensual (los reels del 11, 12, 16, 18, 19, 21, 23 y 24-nov la necesitan).",
 "Fotos reales con consentimiento para los antes/después del 10, 17 y 28-nov (las fotos llegaron 13-nov; falta el consentimiento escrito).",
 "Accesos para publicar: Meta Business y Ads CONFIRMADOS; página de Facebook de Med sin asignar a Daniel; TikTok sin aceptar; Pinterest vence ~17-nov; Instagram de Med sin vincular.",
 "Láminas 2+ de los carruseles de Instagram (80 imágenes): bloqueado — solo Daniel puede desbloquearlo con su passkey o pasando las URLs.",
 "Anuncios: quién apagó las 9 campañas viejas y quién creó «New Leads Campaign 13th Nov» (13-nov); nombres de los 4 leads (verificación con llave de acceso en Business Suite); presupuesto de los avisos nuevos (Botox y Black Friday).",
 "Canva Pro: revisar qué cobraron (la facturación muestra Trial hasta 14-dic-2026, no el anual $144). Logo con velo en la lámina 5 del carrusel de Canva: reemplazar por el limpio.",
 "Morpheus8: el caption M-06 ofrece 15% off, el Q4 trae $200 off la serie — confirmar cuál rige.",
 "Dom 29-nov: sin pieza definida (recordatorio Black Friday, reel de humor o no publicar).",
]

# Encuestas compañeras — PROPUESTAS, no están en el calendario.
# Cada una acompaña a una pieza y Daniel elige cuáles hacer.
# Plataformas: IG Stories (sticker) + YT Comunidad (encuesta) + FB Story
# (si la Página tiene el sticker) o voto en comentarios — FB no tiene
# encuesta nativa en el feed de la Página.
# (dia, pieza, pregunta, opciones)
POLLS = [
 ("lun 23 nov", "«Where does age show first?»", "¿Dónde se te nota primero la edad?", "Ojos · Cuello · Manos · Mandíbula"),
 ("mar 24 nov", "«Why QuantumRF?»", "¿Qué te molesta más?", "Grasa localizada · Flacidez · Las dos"),
 ("dom 15 nov", "Checklist «Preguntas para tu consulta»", "¿Qué te frena para agendar tu consulta?", "El precio · No sé qué necesito · Miedo a las agujas"),
 ("dom 22 nov", "«Retire the Razor» zona por zona", "¿Cada cuánto te afeitás?", "Todos los días · 2–3 veces por semana · 1 vez por semana"),
 ("sáb 21 nov", "«Because I wanted to» (retoque)", "¿Te harías un retoque solo porque querés?", "Sí, sin dudarlo · Lo pensaría · No"),
]

# Contenido de Vallure Agency capturado 10-nov-2026 (ver
# files/med-aesthetics-materiales/inventario-anuncios-vallure.md).
# Anuncios: solo lo visible en la Biblioteca de Anuncios de Meta
# (la cuenta no está habilitada para Ads MCP: sin acceso por API a
# las 49 campañas). Posts: instagram-cli, 29-may a 29-oct-2026.
# Los visuales no se pudieron descargar desde acá (la Biblioteca
# devuelve 403 al lector e instagram-cli no expone las imágenes):
# cada tarjeta lleva el link al original para ver el visual.
VALLURE_ADS = [{'id': '1637228915112035', 't': '20% Off Your First Glow Duo', 'created': '02-Nov-2026', 'delivered': '02-Nov-2026', 'url': 'https://www.facebook.com/ads/library/?id=1637228915112035'}, {'id': '1418799620433816', 't': 'Retire the Razor', 'created': '02-Nov-2026', 'delivered': '02-Nov-2026', 'url': 'https://www.facebook.com/ads/library/?id=1418799620433816'}, {'id': '29938989115703523', 't': '$200 Off Injectables Over $1,000', 'created': '02-Nov-2026', 'delivered': '02-Nov-2026', 'url': 'https://www.facebook.com/ads/library/?id=29938989115703523'}, {'id': '1110600241902009', 't': 'Collagen Remodeling at Depth', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=1110600241902009'}, {'id': '1813848329933005', 't': 'Your Next Step', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=1813848329933005'}, {'id': '1701651291522946', 't': '30% Off Laser Hair Removal', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=1701651291522946'}, {'id': '1409901974621249', 't': 'Your Private Consultation Awaits', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=1409901974621249'}, {'id': '1135573822142037', 't': '$10 Per Unit, Every Visit', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=1135573822142037'}, {'id': '1081251601475776', 't': 'Help Your Skin Keep Up', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=1081251601475776'}, {'id': '2069998683635946', 't': 'Your Exclusive Offer Is Here', 'created': '19-Oct-2026', 'delivered': '19-Oct-2026', 'url': 'https://www.facebook.com/ads/library/?id=2069998683635946'}]

VALLURE_POSTS = [{'date': '2026-10-29', 'type': 'carousel', 'likes': 11, 'comments': 0, 'cap': 'Save this before your next aesthetic appointment.\n\nA consultation is your chance to understand not only what a treatment does, but why it may or may not make sense for you.\n\nA few questions worth asking:\nWhat concern are we actually treating?\nWhy are you recommending this treatment?\nWhat should I realistically expect afterward?\nAre there other options I should consider?\nWhat does the treatment timeline look like?\n\nBring your questions. A personalized plan should make sense to you.\n\nConsultations are available at Coral Gables and Aventura through the link in bio.\n\n#medaestheticsmiami #aestheticconsultation #miamimedspa #skincareeducation #coralgables #aventura', 'url': 'https://www.instagram.com/p/DfF0o0fAEtf/'}, {'date': '2026-10-24', 'type': 'carousel', 'likes': 4, 'comments': 0, 'cap': 'Laser hair removal is a series, not a one-appointment fix.\n\nBecause hair grows in cycles, treatments are spaced over time. Starting in fall can give you room to build a consistent plan before warmer months return, without framing smooth skin as something you have to achieve.\n\nA consultation helps determine the right areas, timing, and expectations for you. Available in Coral Gables and Aventura through the link in bio.\n\n#medaestheticsmiami #laserhairremoval #miamibeauty #coralgables #aventura', 'url': 'https://www.instagram.com/p/De48dyojiMq/'}, {'date': '2026-10-22', 'type': 'video', 'likes': 22, 'comments': 2, 'cap': '#miamimedspa #breastcancerawareness', 'url': 'https://www.instagram.com/reel/De0mQlWxHtE/'}, {'date': '2026-10-22', 'type': 'image', 'likes': 3, 'comments': 0, 'cap': 'The goal is subtle, sharp, and natural.\n\nThe “Brotox” Breakdown: Botox for men can be approached with the goal of looking refreshed, not altered. Treatment is personalized around facial movement, anatomy, and the areas each patient wants to address, with a focus on maintaining natural expression.\n\nCurious what that could look like for you? Book a consultation at Coral Gables or Aventura through the link in bio.\n\n#medaestheticsmiami #brotox #botoxformen #botoxmiami #mensaesthetics #miamimedspa', 'url': 'https://www.instagram.com/p/Dezr9_yFbot/'}, {'date': '2026-10-18', 'type': 'carousel', 'likes': 7, 'comments': 2, 'cap': 'QuantumRF and Morpheus8 both use bipolar radiofrequency energy, with Morpheus8 treating at a shallower depth.\n\nQuantumRF is selected when the plan needs deeper contouring support, including laxity and localized fat in the treated area. \n\nMorpheus8 combines microneedling with radiofrequency to support texture, firmness, and resurfacing.\n\nThe right choice depends on your anatomy, concern, and recovery preferences. Start with a consultation through the link in bio.\n\n#medaestheticsmiami #quantumrf #morpheus8 #skintightening #miamiaesthetics #coralgables #aventura', 'url': 'https://www.instagram.com/p/DepLIJUG3s4/'}, {'date': '2026-10-15', 'type': 'video', 'likes': 6, 'comments': 1, 'cap': '"I just want the fat gone."\n\nThat is the most common way patients ask for this, and it is only half the plan. Remove fat without tightening the skin above it and the result rarely looks the way anyone pictured. This device does both in one session, which is exactly why we love it for our patients.\n\nThe right approach still depends on your body and your goals, so start with a consultation. Link in bio.\n\n#medaestheticsmiami #bodycontouring #venusblissmax #miamimedspa #coralgables #aventura', 'url': 'https://www.instagram.com/reel/DehqfjcArPi/'}, {'date': '2026-10-12', 'type': 'image', 'likes': 9, 'comments': 1, 'cap': 'Miami is shaped by the cultures, stories, and communities that call it home, and so is our team.\n\nA large part of the Med Aesthetics Miami family is Hispanic and Latino, from our providers to our front desk, and that shows up in how we care for \npatients every day. It is in the language we speak with you, the way we explain a treatment plan, and the way people feel when they walk through the door.\n\nIn recognition of Hispanic Heritage Month, we are proud of our team and of the community we get to serve.\n\n#medaestheticsmiami #hispanicheritagemonth #miami #coralgables #aventura', 'url': 'https://www.instagram.com/p/DeaXdvnmCEE/'}, {'date': '2026-10-11', 'type': 'image', 'likes': 4, 'comments': 1, 'cap': "Subtle, natural, and nobody's business but yours.\n\nMore men are walking through our doors than ever, and the conversation looks different than people expect.\n\nHair restoration is the one we get asked about most, usually by men in their twenties and thirties who noticed something changing and want to act while there is still something to work with. That timing matters more than almost anything else, because these treatments work with the follicles you still have.\n\nThe rest of it is body contouring, laser, skin, and the occasional neuromodulator, all with the same idea.\n\nConsultations are available in Coral Gables and Aventura through the link in bio.\n\n#medaestheticsmiami #mensaesthetics #hairrestoration #prphair #miamimedspa #coralgables #aventura", 'url': 'https://www.instagram.com/p/DeXJexjGV2n/'}, {'date': '2026-10-08', 'type': 'carousel', 'likes': 11, 'comments': 2, 'cap': 'Real results deserve context.\n\nMorpheus8 combines microneedling with radiofrequency energy to help improve skin texture and firmness. This Morpheus8 before-and-after shows one patient’s results, but no two treatment plans look exactly the same. Every plan starts with your individual concerns, anatomy, and goals.\n\nCurious if Morpheus8 could be right for you? Rosanna has been recognized by InMode as a top 10% percent Morpheus8 provider three years running. Book a consultation through the link in bio.\n\n#medaestheticsmiami #beforeandafter\n#miamimedspa #coralgables #aventura', 'url': 'https://www.instagram.com/p/DePo2l5DAz6/'}, {'date': '2026-10-07', 'type': 'video', 'likes': 28, 'comments': 1, 'cap': 'Too many choices …#medspa #miami #aventura #booknow #miamiskincare', 'url': 'https://www.instagram.com/reel/DeOQvtuxs4O/'}, {'date': '2026-10-06', 'type': 'image', 'likes': 5, 'comments': 2, 'cap': 'October is Breast Cancer Awareness Month.\n\nBehind the statistics are patients, families, and people in our own community who have been through it or are going through it now. Some of them are people we have the privilege of caring for.\n\nAwareness matters, but so does support, and that looks different for everyone. Sometimes it is a ride to an appointment, a meal dropped off, or simply asking how someone is really doing. Sometimes it is helping someone feel more like themselves again afterward, whether that means scarring, changes in skin texture, or hair that is growing back differently.\n\nIf you are in the middle of it, or standing beside someone who is, we see you.\n\n#medaestheticsmiami #breastcancerawareness #miami #coralgables #aventura', 'url': 'https://www.instagram.com/p/DeKYeV6AH-P/'}, {'date': '2026-10-04', 'type': 'video', 'likes': 4, 'comments': 1, 'cap': 'You can usually tell within the first few minutes whether a place takes your care seriously.\n\nIt shows up in everything from how the rooms are kept to the energy of your providers.\n\nThe care is in the details.\n\nConsultations are available in Coral Gables and Aventura through the link in bio.\n\n#medaestheticsmiami #behindthescenes #miamimedspa #coralgables #aventura', 'url': 'https://www.instagram.com/reel/DeFIJOSkqyJ/'}, {'date': '2026-10-02', 'type': 'image', 'likes': 4, 'comments': 0, 'cap': "Miami's back, and so is your best skin. ✨\n\nThis October, we're welcoming the season with two limited-time offers:\n\nThe Homecoming | PRP + Microneedling for $419\nThe easiest way to reset after summer. Smoother texture, a fresh glow, and skin that feels like yours again.\n\nJawline Season | QuantumRF + a complimentary microcurrent session with your treatment\nOne treatment for a more defined jawline and a tighter under-chin, addressing both laxity and localized fat in the treated area.\n\nBoth offers are available this month only at our Aventura and Coral Gables locations.\n\nCall us or tap the link in bio to book your consultation.\n\n#medaestheticsmiami #miamimedspa #coralgablesmedspa #aventuramedspa #quantumrf #microneedling", 'url': 'https://www.instagram.com/p/DeAML3vlXZ5/'}, {'date': '2026-09-27', 'type': 'image', 'likes': 1, 'comments': 1, 'cap': 'Hair is easier to keep than it is to get back. That’s the reason to start early.\n\nPRP uses your own platelets to support the hair follicles you still have. Both locations.\n\nConsultations through the link in bio.\n\n#medaestheticsmiami #miamimedspa #miamiaesthetics\n#coralgables #aventura #confidencestartshere\n#medmedmiami', 'url': 'https://www.instagram.com/p/Ddy_fq_D1Lg/'}, {'date': '2026-09-25', 'type': 'image', 'likes': 2, 'comments': 0, 'cap': 'Your jawline is still there. Morpheus8 just brings it back.\n\nMorpheus8 over a series, from a top 10% provider in the US three years running. 15% off this month.\n\nLink in bio to book.\n\n#medaestheticsmiami #miamimedspa #miamiaesthetics\n#coralgables #aventura #confidencestartshere\n#medmedmiami #morpheus8 #beforeandafter #skinresults', 'url': 'https://www.instagram.com/p/Ddt2CSbm9Pk/'}, {'date': '2026-09-23', 'type': 'video', 'likes': 19, 'comments': 4, 'cap': 'Before you throw out the product, watch this. ☝️\n\nPurging and a true breakout look similar and need opposite responses. Rosanna breaks down the difference.\n\nConsultations through the link in bio.\n\n#medaestheticsmiami #miamimedspa #miamiaesthetics\n#coralgables #aventura #skincare', 'url': 'https://www.instagram.com/reel/DdosminDK5a/'}, {'date': '2026-09-21', 'type': 'video', 'likes': 8, 'comments': 6, 'cap': 'Lift. Tighten. Refine.\n15% off your Morpheus8 series this month from a recognized top 10% provider in the US, 3 years in a row.\n\nBoth locations. Link in bio.\n\n#medaestheticsmiami #miamimedspa #miamiaesthetics\n#coralgables #aventura #confidencestartshere\n#medmedmiami #morpheus8 #skintightening', 'url': 'https://www.instagram.com/reel/DdjjA8vjrio/'}, {'date': '2026-09-20', 'type': 'video', 'likes': 12, 'comments': 3, 'cap': '#medspa #miamimedspa', 'url': 'https://www.instagram.com/reel/DdhrzP8xXfB/'}, {'date': '2026-09-20', 'type': 'video', 'likes': 5, 'comments': 0, 'cap': '#medspa #miamimedspa', 'url': 'https://www.instagram.com/reel/DdhrisrRmcK/'}, {'date': '2026-09-19', 'type': 'carousel', 'likes': 7, 'comments': 2, 'cap': 'You did the hard part. Your skin is still catching up.\n\nSkin rebuilds slower than weight comes off. That gap is where laxity and softened definition show up, and it happens whether the change came from lifestyle, GLP-1 medications, or both. It is a collagen timeline, not a discipline problem.\n\nQuantumRF works on both layers at once. It stimulates collagen beneath the surface to tighten lax areas, and the same radiofrequency energy reduces the volume of fat in the treated area, so the contour underneath changes along with the skin over it.\n\nOur team would love to help you build a plan. Link in bio.\n\n#medaestheticsmiami #miamimedspa\n#miamiaesthetics #coralgables #aventura\n#confidencestartshere #medmedmiami #quantumrf\n#skintightening', 'url': 'https://www.instagram.com/p/DdeZM8LF2IL/'}, {'date': '2026-09-17', 'type': 'image', 'likes': 6, 'comments': 2, 'cap': 'Her collagen, just woken up ✨\n\nSculptra, over a series. Real patient, real results.\nConsultations through the link in bio.\n\n#medaestheticsmiami #miamimedspa #miamiaesthetics\n#coralgables #aventura #confidencestartshere\n#medmedmiami #sculptra #beforeandafter #skinresults', 'url': 'https://www.instagram.com/p/DdZPwdbHSau/'}, {'date': '2026-09-16', 'type': 'image', 'likes': 4, 'comments': 1, 'cap': 'Este septiembre, te invitamos a empezar de nuevo. El sol de verano deja su huella, y este es el momento perfecto para tratarla.\n\nEste mes tenemos 20% de descuento en Chemical Peels con facial express de cortesia incluido, ademas de 20% de descuento en nuestro paquete de rejuvenecimiento laser Clean Slate. Visita ambas ubicaciones en Coral Gables y Aventura. El enlace esta en el perfil para reservar tu cita.\n\nFeliz Mes de la Herencia Hispana de parte de todo el equipo de Med Aesthetics Miami. Estamos aqui para ti. 💛\n\n#miamiaesthetics #confidencestartshere\n#hispanicheritagemonth #skinlove', 'url': 'https://www.instagram.com/p/DdWrDKCj0N0/'}, {'date': '2026-09-15', 'type': 'video', 'likes': 22, 'comments': 3, 'cap': 'The season changed. Your routine should too.\n\nRosanna walks through what your skin actually needs going into fall, from sun damage to collagen.\n\nConsultations through the link in bio.\n\n#medaestheticsmiami #miamimedspa #miamiaesthetics\n#coralgables #aventura #confidencestartshere #medmedmiami\n#fallskin #skintips', 'url': 'https://www.instagram.com/reel/DdUGXlcEi-i/'}, {'date': '2026-08-31', 'type': 'video', 'likes': 5, 'comments': 2, 'cap': 'Watching a treatment in action is a reminder that aesthetic medicine is both a science and an art.\n\nEvery movement is intentional. Every recommendation is personalized.\n\nAt Med Aesthetics Miami, our experienced team focuses on creating natural-looking results through thoughtful treatment plans built around each patient’s individual needs.\n\nClick the link in our bio to schedule your consultation.\n\n#medaestheticsmiami #medspa #patientcare #miamimedspa', 'url': 'https://www.instagram.com/reel/DctQehKDqNp/'}, {'date': '2026-08-28', 'type': 'video', 'likes': 13, 'comments': 3, 'cap': 'Your skin, your muscles, and your collagen all work on different clocks.\n\nHydraFacial keeps the surface clear and hydrated on a monthly cycle. Botox softens movement for three to four months at a time.\n\nMorpheus8 stimulates collagen through a series of treatments spaced four to six weeks apart.\n\nHere at Med Aesthetics Miami, our team breaks down the timing so you always know when you are due. Save this post and book your next visit through the link in our bio.\n\n#treatmenttimeline #morpheus8 #medaestheticsmiami #miamimedspa #skintreatments', 'url': 'https://www.instagram.com/reel/DclbC9igeUm/'}, {'date': '2026-08-26', 'type': 'image', 'likes': 4, 'comments': 3, 'cap': 'If your Botox has been fine but never quite what you pictured, that gap is worth paying attention to.\n\nThis patient had been getting Botox for three years before coming to Med Aesthetics Miami. After just one appointment, her sisters started asking what she had done differently.\n\nThe difference comes from the assessment. Rosanna and our team take the time to understand your anatomy and build a treatment plan around what your face actually needs, with the goal of creating natural-looking results that still feel like you.\n\nThere is still time to book Botox with a complimentary express facial before the month ends. Click the link in our bio to book your consultation.\n\n#naturalresults #botox #medaestheticsmiami #patienttestimonial #injectables', 'url': 'https://www.instagram.com/p/DcgfNLBDqj7/'}, {'date': '2026-08-20', 'type': 'video', 'likes': 17, 'comments': 4, 'cap': 'Our favorite patients are the ones who are ready to invest in themselves.\n\nGreat results start with a plan built around you. At Med Aesthetics Miami, our team takes the time to understand your goals and recommend treatments based on what will help you achieve them, never a one-size-fits-all approach.\n\nOur membership makes it easier to stay consistent with your care while enjoying exclusive member pricing throughout the year.\n\nCall us to learn more about becoming a member.\n\n#miamimedspa #miamiaesthetics #healthyskin #miamiskincare #agebeautifully', 'url': 'https://www.instagram.com/reel/DcRJZ2_AYI1/'}, {'date': '2026-08-16', 'type': 'image', 'likes': 5, 'comments': 4, 'cap': 'Visible surface veins are extremely common, and they are also one of the simplest concerns we treat. \n\nSclerotherapy works by collapsing those veins so your body can clear them naturally, which leaves the skin looking smooth and even again. \n\nMost patients see steady improvement over a few weeks with very little interruption to their routine. Book a consultation and let us handle the detail you have been covering up.\n\n#miamimedspa #spiderveintreatment #legveins #veintreatment #medaestheticsmiami', 'url': 'https://www.instagram.com/p/DcGvN4CjqN_/'}, {'date': '2026-08-12', 'type': 'image', 'likes': 9, 'comments': 0, 'cap': 'If you’re hoping to see firmer, more sculpted skin by the holidays, August is a great time to begin planning your treatment series.\n\nCollagen remodeling takes time. Starting your Morpheus8 Burst series now gives your skin the opportunity to build and improve gradually, so you’re well on your way to seeing results as the holiday season approaches.\n\nThis month, enjoy 15% off your Morpheus8 Burst series with Rosanna, a leading Morpheus8 provider. Her experience helps ensure every treatment is tailored to your goals.\n\nIf holiday-ready skin is part of your plan, now is the time to get started. Contact us today to reserve your series.\n\n#morpheus8burst #morpheus8 #medaestheticsmiami #skintightening #miamimedspa #nationalwellnessmonth', 'url': 'https://www.instagram.com/p/Db8cIm2Dnp-/'}, {'date': '2026-08-07', 'type': 'video', 'likes': 49, 'comments': 19, 'cap': 'Confidence has a way of changing how you walk into a room, and giving our patients that feeling is the favorite part of what we do. \n\nThere is nothing quite like watching someone catch their reflection and stand a little taller after a treatment. That is the whole point of the work, helping you feel like the most confident version of yourself. \n\nCome see us in Coral Gables or Aventura and walk out feeling like a whole new you.\n\n#medaestheticsmiami #loveisland #confidencestartshere #miamimedspa #selfcare', 'url': 'https://www.instagram.com/reel/DbvrU0_isP2/'}, {'date': '2026-08-06', 'type': 'video', 'likes': 8, 'comments': 1, 'cap': '', 'url': 'https://www.instagram.com/reel/DbtjDe0h-jS/'}, {'date': '2026-08-04', 'type': 'image', 'likes': 9, 'comments': 1, 'cap': 'Feeling like you look tired even when you are well rested is one of the most common things we hear, and it happens to be one of the easiest things to soften.\n\nThis August, every Botox treatment comes with a complimentary express facial, so you walk out refreshed and glowing in the very same visit. National Wellness Month is a good reminder that caring for how you look is part of caring for how you feel. \n\nBook your Tox and Glow appointment in Coral Gables or Aventura and treat it as the self-investment it is. \n\nClick the link in our bio or call our office for more details.\n\n#botoxmiami #toxandglow #medaestheticsmiami #medmiami #nationalwellnessmonth', 'url': 'https://www.instagram.com/p/DbobEephg4b/'}, {'date': '2026-07-30', 'type': 'image', 'likes': 8, 'comments': 2, 'cap': 'Seeing the exact results you asked for, and feeling genuinely looked after the whole way through. That is the bar we hold ourselves to. \n\nJust a few weeks into QuantumRF after weight loss, this patient is already seeing the skin tightening they wanted and planning their next areas. What stood out to them as much as the results was the care, from working through pricing together to a follow-up text the week after just to check on recovery. \n\nReal results, and a team that follows through. If that is what you have been looking for, click the link in our bio to schedule a consultation.\n\n#quantumrf #skintightening #patientlove #patienttestimonial #medspa', 'url': 'https://www.instagram.com/p/Dba9v15jKmO/'}, {'date': '2026-07-21', 'type': 'image', 'likes': 10, 'comments': 1, 'cap': "The fear we hear most about injectables is looking overdone, frozen, or a little like someone else entirely. Here's the truth: that isn't the injectable, it's the technique. Done well, injectables soften what bothers you while keeping every expression, every smile, and everything that makes you look like you.\n\nAfter sixteen years and thousands of treatments, we've built our reputation on delivering refined, natural looking results. It's not about doing less. It's about knowing exactly what each patient needs to look refreshed, balanced, and still completely like themselves. That's the standard we hold ourselves to every day.\n\nIf you've been curious but cautious, this is the right way to start. Book a consultation, and call us to learn more about our membership options.\n\n#miamimedspa #injectables #naturalresults #radiantskin", 'url': 'https://www.instagram.com/p/DbDrvKFjq4n/'}, {'date': '2026-07-15', 'type': 'video', 'likes': 19, 'comments': 3, 'cap': 'Clean beauty gets talked about like it is only what you put on your skin. The bigger question is whether your routine actually does anything. \n\nReal, lasting results come from treatments backed by science and a provider who knows how to use them well. On National Clean Beauty Day, choose effective and intentional over trendy. \n\nYour skin can tell the difference.\n\n#cleanbeautyday #miamiskincare #cleanbeauty #skinlove #medaestheticsmiami', 'url': 'https://www.instagram.com/reel/Da0_BWmgB2A/'}, {'date': '2026-07-14', 'type': 'image', 'likes': 7, 'comments': 6, 'cap': "Sometimes the skin needs a little help keeping up, whether that's after weight loss, after pregnancy, or simply from life lived fully in the Miami sun.\n\nLoose skin and loss of firmness don't always respond to diet and exercise alone. That's where QuantumRF comes in. By delivering controlled radiofrequency energy beneath the skin's surface, QuantumRF helps tighten, smooth, and support collagen remodeling from within.\n\nThe result? Firmer, more refined skin that still looks completely like you.\n\nFor a limited time, enjoy 15% off a QuantumRF treatment series and take the next step toward your skin-tightening goals.\n\nCall for details or click the link in our bio to schedule your consultation.\n\n#miamimedspa #morpheus8burst #skintightening #bodycontouring #fatreduction", 'url': 'https://www.instagram.com/p/Dax-1ekDon5/'}, {'date': '2026-07-13', 'type': 'carousel', 'likes': 3, 'comments': 0, 'cap': "Summer is hard on your skin, even when it looks easy. Sun, salt, sweat, and SPF all leave their mark by mid-July.\n\nA HydraFacial is one of the easiest ways to hit reset. Deeply cleansing, hydrating, and refreshing your skin in a single treatment, with no downtime and an instant glow you'll actually notice.\n\nFor a limited time, enjoy 20% off your first HydraFacial treatment and see why it's one of our favorite summer skin essentials.\n\nCall for details or click the link in our bio to learn more.\n\n#miamiskincare #medspa #hydrafacial #skinglow #loveyourskinday", 'url': 'https://www.instagram.com/p/DavFgpYjkVa/'}, {'date': '2026-07-10', 'type': 'image', 'likes': 6, 'comments': 0, 'cap': 'Most men notice it before they ever mention it - a little more scalp in the morning light or a hairline that has quietly moved back. Here is what often goes unsaid: the earlier you address thinning hair, the more you have to work with. \n\nPRP Hair Restoration uses your own platelets to stimulate growth and strengthen the hair you still have, with no surgery and no downtime. This month we are making the first step an easy one, with a free consultation and 15% off a series. \n\nCall for details or click the link in our bio to book.\n\n#prphairrestoration #hairrestoration #hairlosstreatment #miamimedspa #confidencestartshere', 'url': 'https://www.instagram.com/p/DanXPO_jnOP/'}, {'date': '2026-07-08', 'type': 'video', 'likes': 16, 'comments': 1, 'cap': 'Loving your skin has very little to do with how many products sit on your shelf. After sixteen years in practice, the patients with the healthiest skin are the ones following a plan built for their skin, not the internet’s. \n\nOn National #loveyourskinday, here is your reminder that the best routine is the one made for you, and one you stay consistent with. Our membership makes that simple, with monthly treatments and member pricing so caring for your skin stays effortless all year. \n\nBook a consultation through the link in our bio, and ask us about our membership options.\n\n#miamiskincare #aestheticexpert #skinlove #skinroutine', 'url': 'https://www.instagram.com/reel/DaiYeZqu79v/'}, {'date': '2026-07-05', 'type': 'carousel', 'likes': 7, 'comments': 2, 'cap': "Summer in Miami asks a lot of your skin and your confidence.\n\nThis July, we're making it easier to feel like your best self in every outfit, every photo, and every moment by the water.\n\nWhether you're looking to restore your glow with a HydraFacial or address loose, less-defined skin with QuantumRF, our July specials were designed with summer confidence in mind.\n\n✨ Hello, Glow: 20% off your first HydraFacial treatment\n✨ The Snapback: 15% off a QuantumRF treatment series\n\nTwo ways to invest in yourself, available for a limited time.\n\nCall for details or click the link in our bio to learn more and book your consultation.\n\n#medaestheticsmiami #confidencestartshere #quantumrf #hydrafacial #miamimedspa", 'url': 'https://www.instagram.com/p/Daal_yaDrdN/'}, {'date': '2026-07-03', 'type': 'image', 'likes': 5, 'comments': 0, 'cap': 'Long weekend plans should not come with a side of skin stress. \n\nWhether you are poolside, on a rooftop, or somewhere with a great breeze, your glow is the one accessory that goes with everything. \n\nHappy Fourth from all of us in Miami. Come see us when you are ready to turn the glow all the way up.\n\n#miamisummer #fourthofjuly #miamimedspa #confidencestartshere', 'url': 'https://www.instagram.com/p/DaVcdz1jpO1/'}, {'date': '2026-06-29', 'type': 'video', 'likes': 25, 'comments': 1, 'cap': 'Results matter. So does the experience behind them.\n\nHearing that our patients not only see a difference, but want to come back, is why we do what we do. Through personalized treatment plans, ongoing care, and membership options designed to support your journey, we’re committed to helping you feel confident every step of the way.\n\nThank you for trusting our team and allowing us to be part of your journey.\n\n#medaestheticsmiami #patienttestimonial #realresults #morpheus8 #skinrejuvenation', 'url': 'https://www.instagram.com/reel/DaLdzy8DWZz/'}, {'date': '2026-06-27', 'type': 'video', 'likes': 25, 'comments': 2, 'cap': 'Meet a more personalized approach to skin rejuvenation.\n\nMorpheus8 Burst, powered by Ignite technology, offers greater flexibility during treatment, allowing us to better tailor treatments based on concerns like comfort level, skin quality, thickness, hyperpigmentation, and more.\n\nClick the link in our bio to learn more.\n\n#morpheus8burst #morpheus8 #rfmicroneedling #skinrejuvenation #skintexture', 'url': 'https://www.instagram.com/reel/DaGgdAgp6GI/'}, {'date': '2026-06-18', 'type': 'image', 'likes': 11, 'comments': 3, 'cap': "Adult acne doesn't always end after your teenage years.\n\nBy combining Morpheus8 Burst + Aerolase, we're able to address active acne while supporting smoother-looking skin and improved overall skin quality over time.\n\nThis treatment approach is designed to target concerns below the surface, helping reduce the appearance of breakouts and acne-related imperfections while promoting healthier-looking skin.\n\nReal results begin with a personalized consultation. Click the link in our bio to learn more.\n\n#medaestheticsmiami #morpheus8 #aerolase #acnetreatment #acnescars #skinrejuvenation", 'url': 'https://www.instagram.com/p/DZu0WObDoox/'}, {'date': '2026-06-15', 'type': 'image', 'likes': 11, 'comments': 0, 'cap': "Looking for a Father's Day gift beyond the expected?\n\nThis year, skip the tie and give Dad something designed with him in mind. Gift cards are available for filler treatments that help restore volume, enhance facial structure, and maintain natural-looking results.\n\nWhether he's interested in refreshing his appearance or simply exploring his options, our team is here to create a personalized treatment plan tailored to his goals.\n\n#medaestheticsmiami #fathersday #filler #mensaesthetics #giftideas", 'url': 'https://www.instagram.com/p/DZm_HYZDqVd/'}, {'date': '2026-06-12', 'type': 'video', 'likes': 12, 'comments': 2, 'cap': '54, refreshed, and still completely natural.\n\nThe difference is consistency. Our membership is designed to maintain subtle, personalized results over time so you continue to look like yourself, just more lifted, refined, and balanced.\n\nFrom monthly treatments to exclusive savings on injectables and laser services, it is a long term approach to aging gracefully, not chasing quick fixes.\n\nReady to explore our membership options? Call our office to learn more.\n\n#miamimedspa #injectables #antiaging #gracefulaging', 'url': 'https://www.instagram.com/reel/DZftRP5x9kk/'}, {'date': '2026-06-04', 'type': 'carousel', 'likes': 11, 'comments': 0, 'cap': "This month, we're celebrating the dads, husbands, brothers, and men who deserve to invest in themselves.\n\nEnjoy 15% off Men's Botox throughout June and discover a personalized approach to looking refreshed while maintaining natural-looking results.\n\nWhether you're treating yourself or searching for a thoughtful Father's Day gift, our team is here to help you find the right treatment plan for your goals.\n\nOffer valid through June 30. Call our office or book your consultation through the link in our bio.\n\n#medaestheticsmiami #mensbotox #brotox #fathersday #botox", 'url': 'https://www.instagram.com/p/DZLTmQvjoMD/'}, {'date': '2026-06-01', 'type': 'carousel', 'likes': 8, 'comments': 0, 'cap': 'Meet your summer shape. Venus Bliss Max goes beyond fat reduction to help contour and refine with a treatment designed for full-body results. \n\nFor a limited time, receive 20% off your package at our Aventura location. Call us to claim this offer (305-356-7402).\n\n#medaestheticsmiami #venusblissmax #bodycontouring #bodysculpting #fatreduction', 'url': 'https://www.instagram.com/p/DZDXppSDqq4/'}, {'date': '2026-05-29', 'type': 'video', 'likes': 12, 'comments': 4, 'cap': 'Why QuantumRF?\xa0\n\nIt targets fat pockets while tightening the skin at the same time, creating a more refined and sculpted result across areas like the abdomen, arms, thighs, and jawline.\n\nWith minimal downtime and results that can last up to two years, it is a strong alternative for those not looking for surgery.\n\nCall us or visit the link in bio for more information.\n\n#quantumrf #bodysculpting #bodycontouring #skintightening #fatreduction', 'url': 'https://www.instagram.com/reel/DY7wP6YR6Gi/'}]

# ---------------------------------------------------------------- render
CSS = """
:root{--gold:#e3b533;--gray:#606163;--ink:#2b2b2b;--light:#f2f9ff;--cream:#ecf0e4;--brown:#4b3618;--white:#fff}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;color:var(--ink);background:#faf8f2;line-height:1.55;overflow-x:hidden}
.brand{font-family:Georgia,'Times New Roman',serif}
.wrap{max-width:1060px;margin:0 auto;padding:0 20px}
/* ---------- login ---------- */
#gate{position:fixed;inset:0;z-index:100;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#4b3618 0%,#606163 55%,#e3b533 130%);padding:20px}
#gate.hidden{display:none}
.gate-card{background:#fff;border-radius:14px;max-width:420px;width:100%;padding:34px 30px;box-shadow:0 20px 60px rgba(0,0,0,.35);text-align:center}
.gate-card h1{font-family:Georgia,serif;color:var(--brown);font-size:26px;font-weight:400;letter-spacing:1px}
.gate-card .sub{color:var(--gray);font-size:14px;margin:6px 0 22px}
.gate-card label{display:block;text-align:left;font-size:13px;color:var(--gray);margin:12px 0 4px}
.gate-card input{width:100%;padding:11px 12px;border:1px solid #d8d2c4;border-radius:8px;font-size:15px}
.gate-card input:focus{outline:2px solid var(--gold)}
.btn{display:inline-block;background:var(--gold);color:#fff;border:0;border-radius:8px;padding:12px 22px;font-size:15px;font-weight:700;cursor:pointer;text-decoration:none}
.btn:hover{background:#cfa12a}
.btn-ghost{background:#fff;color:var(--brown);border:1.5px solid var(--gold)}
#gate-err{color:#b3261e;font-size:13px;min-height:18px;margin-top:10px}
.gate-note{font-size:12px;color:#999;margin-top:16px}
/* ---------- hero ---------- */
.hero{position:relative;color:#fff;overflow:hidden;background:linear-gradient(120deg,#4b3618 0%,#606163 60%,#8a7a3a 100%)}
.hero-media{position:absolute;inset:0}
.hero-media img{width:100%;height:100%;object-fit:cover;display:block}
.hero-media::after{content:"";position:absolute;inset:0;background:linear-gradient(120deg,rgba(75,54,24,.88),rgba(96,97,99,.72) 60%,rgba(227,181,51,.45))}
.hero-inner{position:relative;padding:64px 0 54px}
.hero-eyebrow{letter-spacing:3px;font-size:12px;text-transform:uppercase;color:var(--gold)}
.hero h1{font-family:Georgia,serif;font-weight:400;font-size:44px;line-height:1.15;margin:12px 0 10px;max-width:640px}
.hero p.lede{font-size:18px;max-width:620px;color:#f4efe2}
.hero-cta{margin-top:22px;display:flex;gap:12px;flex-wrap:wrap}
.hero-cta .btn-ghost{color:#fff;border-color:#fff;background:transparent}
.seals{display:flex;gap:10px;flex-wrap:wrap;margin-top:28px}
.seal{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:7px 14px;font-size:13px}
/* ---------- sections ---------- */
section{padding:44px 0}
section h2{font-family:Georgia,serif;font-weight:400;font-size:30px;color:var(--brown);margin-bottom:6px}
section .intro{color:var(--gray);margin-bottom:22px;max-width:760px}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:26px}
.why div{background:#fff;border:1px solid #e8e2d2;border-radius:12px;padding:18px}
.why b{color:var(--gold);font-size:22px;font-family:Georgia,serif;display:block}
.why h3{font-size:16px;margin:4px 0}
.why p{font-size:14px;color:var(--gray)}
.badge{display:inline-block;font-size:11px;font-weight:700;letter-spacing:1px;text-transform:uppercase;border-radius:999px;padding:3px 10px;background:var(--cream);color:var(--brown)}
.badge.warn{background:#fdeecb;color:#8a6d00}
.badge.gold{background:var(--gold);color:#fff}
.badge.gray{background:#e9e9e9;color:var(--gray)}
.badge.block{background:#fce8e6;color:#a50e0e}
/* ---------- Anuncios en simple ---------- */
.verdict{display:inline-block;font-size:15px;font-weight:800;letter-spacing:1px;border-radius:999px;padding:6px 14px;margin:8px 0}
.verdict.good{background:#e2f3e5;color:#1d6b2f}
.verdict.mid{background:#fdf6e0;color:#8a6d00}
.verdict.bad{background:#fde8e8;color:#a12020}
.verdict.none{background:#e9e9e9;color:#606163}
.paused{display:inline-block;font-size:13px;font-weight:700;background:#e9e9e9;color:#606163;border-radius:999px;padding:4px 12px;margin:4px 0}
.adnums{font-size:14px;line-height:1.7;margin:8px 0}
.adnums b{color:var(--brown)}
.adrec{font-size:14px;background:var(--light);border-left:3px solid var(--gold);border-radius:8px;padding:10px 12px;margin-top:10px}
.adrec b{color:var(--brown)}
.sumbox{background:#fdf6e0;border:1.5px solid var(--gold);border-radius:12px;padding:16px 20px;margin-bottom:20px;font-size:15px;line-height:1.7}
.sumbox .big{font-family:Georgia,serif;font-size:22px;color:var(--brown);line-height:1.3}
.sumbox b{color:var(--brown)}
.sub{font-family:Georgia,serif;font-size:22px;color:var(--brown);margin:28px 0 8px}
.minitable{width:100%;border-collapse:collapse;font-size:13px;margin:10px 0}
.minitable th,.minitable td{border-bottom:1px solid #e8e2d2;padding:6px 8px;text-align:left}
.minitable th{color:var(--gray)}
.glos{font-size:14px;line-height:1.8}
.glos b{color:var(--brown)}
/* calendar */
.cal{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.day{background:#fff;border:1px solid #e8e2d2;border-radius:12px;padding:18px}
.day .d{font-family:Georgia,serif;font-size:19px;color:var(--brown)}
.day .fmt{font-size:13px;color:var(--gray);margin:2px 0 8px}
.day p{font-size:14px}
.day .note{font-size:13px;color:#8a6d00;background:#fdf6e0;border-radius:8px;padding:8px 10px;margin-top:10px}
.day .adapt{font-size:13px;color:#2b2b2b;background:#f2f9ff;border-left:3px solid var(--gold);border-radius:8px;padding:8px 10px;margin-top:10px}
.thumbs{display:flex;gap:8px;margin:12px 0}.thumbs img{width:32%;height:auto;border-radius:10px;border:2px solid var(--gold);display:block}.thumbs.one img{width:100%}
.rule{background:#fdf6e0;border:1.5px solid var(--gold);border-radius:12px;padding:14px 18px;font-size:15px;margin-bottom:20px}
.day .nets{font-size:12px;color:var(--gray);margin-top:8px}
.day.empty{background:var(--cream);border-style:dashed}
/* scripts */
details{background:#fff;border:1px solid #e8e2d2;border-radius:12px;margin-bottom:12px;padding:16px 18px}
details summary{cursor:pointer;font-family:Georgia,serif;font-size:19px;color:var(--brown);list-style:none}
details summary::-webkit-details-marker{display:none}
details summary .n{color:var(--gold);font-weight:700;margin-right:8px}
details .meta{font-size:13px;color:var(--gray);margin:6px 0 10px}
details .lbl{font-size:11px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:var(--gray);margin-top:12px}
details .hook{font-family:Georgia,serif;font-size:18px;color:var(--brown)}
details ul{margin:6px 0 6px 20px;font-size:14px}
details .cap{font-size:13px;color:var(--gray);background:var(--light);border-radius:8px;padding:10px 12px;margin-top:8px}
.warnbox{font-size:13px;color:#8a6d00;background:#fdf6e0;border-radius:8px;padding:8px 10px;margin-top:10px}
/* graphics + offers */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.card{background:#fff;border:1px solid #e8e2d2;border-radius:12px;padding:18px}
.card h3{font-family:Georgia,serif;font-weight:400;font-size:18px;color:var(--brown);margin:6px 0}
.card p{font-size:14px}
.card .price{font-family:Georgia,serif;font-size:22px;color:var(--brown);margin:6px 0}
.card .vig{font-size:12px;color:var(--gray)}
.card .need{font-size:13px;color:#8a6d00;background:#fdf6e0;border-radius:8px;padding:8px 10px;margin-top:10px}
.approve{margin-top:12px}
.approve a{display:inline-block;background:#25D366;color:#fff;font-weight:700;font-size:13px;border-radius:999px;padding:8px 16px;text-decoration:none}
.approve a:hover{background:#1da851}
/* feedback por WhatsApp */
.fb{margin-top:10px}
.fb textarea{width:100%;padding:10px 12px;border:1px solid #d8d2c4;border-radius:8px;font-size:14px;font-family:inherit;resize:vertical;min-height:56px}
.fb textarea:focus{outline:2px solid var(--gold)}
.fb-btn{display:inline-block;margin-top:8px;background:#fff;color:var(--brown);border:1.5px solid var(--gold);border-radius:999px;padding:8px 16px;font-size:13px;font-weight:700;cursor:pointer;font-family:inherit}
.fb-btn:hover{background:#fdf6e0}
.fb-row{display:flex;gap:8px;flex-wrap:wrap}
.fb-btn.ghost{background:#fff;color:var(--gray);border-color:#c9c2b2}
.fb-btn.ghost:hover{background:#f4f1ea}
/* carruseles de diciembre */
.sheet{margin:12px 0 0}
.sheet img{width:100%;height:auto;display:block;border-radius:12px;border:1px solid #e8e2d2}
/* Visor de carrusel: una lámina por vez, como en el celular — swipe con el
   dedo (o scroll) y flechas. Vale en escritorio y en celular, y ahorra el
   largo de la lista vertical. La etiqueta de arriba (kick) ya NO va sobre la
   imagen: queda en el texto escrito debajo de cada lámina (.slide-cap). */
.swipe{margin:12px 0 0}
.slides{margin:0;padding:0;list-style:none;display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;-webkit-overflow-scrolling:touch;padding-bottom:6px;scrollbar-width:thin}
.slides li{flex:0 0 100%;scroll-snap-align:start;scroll-snap-stop:always;min-width:0}
.slide-visual{min-height:300px;border-radius:14px;padding:28px 22px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:linear-gradient(150deg,#4b3618,#606163 55%,#8a6d2b 85%,#e3b533);color:#fff}
.slide-visual b{display:block;font-family:Georgia,serif;font-weight:400;font-size:26px;line-height:1.25;color:#fff;margin:0}
.slide-visual span{font-size:16px;line-height:1.5;color:#f4efe2}
.slide-cap{margin:10px 2px 0;font-size:13px;color:var(--gray)}
.slide-cap .kick{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);font-weight:700}
.swipe-nav{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:6px}
.swipe-nav button{width:44px;height:44px;border-radius:50%;border:1.5px solid var(--gray);background:#fff;color:var(--brown);font-size:24px;line-height:1;cursor:pointer;flex-shrink:0}
.swipe-nav button:hover{border-color:var(--gold);background:#fdf6e0}
.swipe-count{font-size:14px;font-weight:700;color:var(--brown);white-space:nowrap}
/* Escritorio: dos columnas por carrusel — el visor a la izquierda y todo el
   texto y las acciones (caption, lo que falta, aprobar, comentarios) a la
   derecha. En celular se apila: visor arriba, texto y acciones abajo. Solo
   aplica a los artículos que tienen visor (carruseles); el calendario no
   tiene .slides y queda como estaba. En el modal, siempre una columna. */
@media(min-width:900px){
  .day:has(> .swipe){display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);column-gap:28px;align-items:start}
  .day:has(> .swipe) > .badge,.day:has(> .swipe) > .d,.day:has(> .swipe) > .fmt,.day:has(> .swipe) > p:first-of-type{grid-column:1 / -1}
  .day:has(> .swipe) > .swipe{grid-column:1;grid-row:2}
  .day:has(> .swipe) > .vig,.day:has(> .swipe) > .note,.day:has(> .swipe) > .need,.day:has(> .swipe) > .approve,.day:has(> .swipe) > .fb,.day:has(> .swipe) > .pv{grid-column:2}
}
.modal .day{display:block}
.day .need{font-size:13px;color:#8a6d00;background:#fdf6e0;border-radius:8px;padding:8px 10px;margin-top:10px}
.day .need ul{margin:6px 0 0 18px}
.day .need.blocked{border:1px solid #e8b4b0;background:#fdeceb;color:#8c1d18}
.day .need.blocked b{color:#8c1d18}
.band{position:relative;overflow:hidden;border-radius:12px;min-height:120px;display:flex;align-items:center;justify-content:center;background:linear-gradient(120deg,#4b3618,#606163 60%,#e3b533);margin:8px 0 22px}
.band img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.band span{position:relative;color:#fff;font-family:Georgia,serif;font-size:22px;text-align:center;padding:20px}
/* pendientes */
.pend{background:#fff;border:1px solid #e8e2d2;border-radius:12px;padding:22px}
.pend li{margin:8px 0 8px 20px;font-size:14px}
footer{background:var(--brown);color:#e8dfc8;padding:30px 0;text-align:center;font-size:13px}
footer a{color:var(--gold)}
.topbar{background:var(--brown);color:#fff;font-size:13px;padding:10px 0}
.topbar .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
.topbar a{color:var(--gold);text-decoration:none}
/* redes: cápsulas con el color de cada marca (definido una vez acá) */
.nets{display:flex;flex-wrap:nowrap;gap:6px;margin-top:8px}
.net{display:inline-flex;align-items:center;border-radius:999px;padding:3px 11px;font-size:11px;font-weight:700;letter-spacing:.4px;color:#fff;white-space:nowrap}
.net-ig{background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888)}
.net-fb{background:#1877F2}
.net-tt{background:#010101;border:1.5px solid #25F4EE;box-shadow:inset 0 -2px 0 #FE2C55}
.net-yt{background:#FF0000}
/* botón vista previa */
.pv{margin-top:10px}
.pv-btn{display:inline-block;background:#fff;color:var(--brown);border:1.5px solid var(--gray);border-radius:999px;padding:8px 16px;font-size:13px;font-weight:700;cursor:pointer;font-family:inherit}
.pv-btn:hover{border-color:var(--gold);background:#fdf6e0}
/* modal de vista previa */
.modal-overlay{position:fixed;inset:0;z-index:200;display:none;align-items:center;justify-content:center;background:rgba(43,43,43,.65);padding:16px}
.modal-overlay.open{display:flex}
.modal{position:relative;background:#fff;border-radius:14px;max-width:640px;width:100%;max-height:88vh;overflow-y:auto;padding:26px 24px 22px;box-shadow:0 24px 70px rgba(0,0,0,.4)}
/* La X queda fija (sticky) mientras se hace scroll dentro del popup: antes
   era absolute y desaparecía al bajar, y en el celular no se podía cerrar.
   Además hay un botón grande "Cerrar" al final del popup. */
.modal-close{position:sticky;top:10px;float:right;margin:0 0 8px 8px;width:44px;height:44px;border:0;border-radius:50%;background:var(--cream);color:var(--brown);font-size:28px;line-height:1;cursor:pointer;z-index:2}
.modal-close:hover{background:var(--gold);color:#fff}
.modal-close-bottom{display:block;width:100%;margin-top:18px;padding:12px 16px;border:1.5px solid var(--brown);border-radius:999px;background:#fff;color:var(--brown);font-size:15px;font-weight:700;cursor:pointer;font-family:inherit}
.modal-close-bottom:hover{background:var(--brown);color:#fff}
.modal .day,.modal .card{border:0;padding:0}
.modal details{border:0;padding:0;margin:0}
.modal .approve,.modal .fb{margin-top:14px}
@media(max-width:640px){
  .hero h1{font-size:32px}
  section h2{font-size:25px}
  .hero-inner{padding:44px 20px 38px}
  .modal-overlay{padding:8px}
  .modal{width:94vw;max-height:90vh;padding:22px 16px 18px;border-radius:16px}
  .modal-close{width:48px;height:48px;font-size:30px;top:8px;right:8px}
  .approve a,.fb-btn,.pv-btn{display:block;text-align:center;margin-top:8px}
  .fb-row{flex-direction:column}
  .fb textarea{font-size:16px}
}
/* ---------- menú superior (siempre visible) ---------- */
.nav{position:sticky;top:0;z-index:60;background:var(--brown);border-bottom:3px solid var(--gold)}
.nav .wrap{display:flex;gap:2px;overflow-x:auto;white-space:nowrap;padding-top:0;padding-bottom:0}
.nav a{color:#e8dfc8;text-decoration:none;font-size:14px;font-weight:600;padding:12px 13px;flex-shrink:0}
.nav a:hover{color:#fff}
.nav a.active{background:var(--gold);color:#fff}
"""

# Diseños visuales (mockups borrador) por pieza: se muestran en la tarjeta
# del calendario y en la pieza gráfica, y por tanto también en «Vista previa»
# (el modal clona la tarjeta). Clave = día del calendario o id de pieza.
IMGS = {
 "mar 10 nov": ["carousel-10nov-1.png", "carousel-10nov-2.png", "carousel-10nov-3.png"],
 "G-02": ["carousel-10nov-1.png", "carousel-10nov-2.png", "carousel-10nov-3.png"],
 "G-04": ["black-friday-v6-1-portada.png", "black-friday-v6-2-laser.png", "black-friday-v6-3-morpheus8.png", "black-friday-v6-4-quantumrf.png", "black-friday-v6-5-cierre.png"],
 "vie 27 nov": ["black-friday-v6-1-portada.png", "black-friday-v6-2-laser.png", "black-friday-v6-3-morpheus8.png", "black-friday-v6-4-quantumrf.png", "black-friday-v6-5-cierre.png"],
 "G-05": ["botox-g05-v7-1080x1350.png"],
}

# Capturas de página de Vallure (10-nov-2026): 1a página del PDF de
# captura de cada pieza, 900 px, en assets/vallure/. Clave = id de la
# tarjeta en vallure_rows() (vallure-ad-01..10, vallure-org-01..49).
for _i in range(1, 11):
    IMGS["vallure-ad-%02d" % _i] = ["vallure/vallure-ad-%02d.jpg" % _i]
for _i in range(1, 50):
    IMGS["vallure-org-%02d" % _i] = ["vallure/vallure-org-%02d.jpg" % _i]


def portal_link(fecha, label="Aprobar o pedir cambios en el portal"):
    """Enlace a la pieza en aprobaciones.html (estado y comentarios en Supabase)."""
    return '<div class="approve"><a href="aprobaciones.html#p-%s">%s</a></div>' % (fecha, esc(label))

def cal_rows(rows=None, portal=False):
    """portal=True (diciembre): se aprueba y comenta en aprobaciones.html."""
    if rows is None:
        rows = CALENDAR
    out = []
    for dia, fmt, tema, fuente, redes, nota, adapt in rows:
        empty = " empty" if dia.startswith("dom 29") else ""
        warn = "A CONFIRMAR POR ROSANNA" in nota or "PRECIOS" in nota
        piece = "la pieza del " + dia + ": " + tema
        msg = "Hola Daniel, apruebo " + piece
        thumbs = ('<div class="thumbs">%s</div>' % "".join(
            '<img src="assets/%s" alt="Diseño borrador del carrusel">' % f for f in IMGS[dia])) if dia in IMGS else ""
        out.append(
            '<article class="day%s"><span class="badge%s">%s</span> '
            '<div class="d">%s</div><div class="fmt">%s · %s</div><p>%s</p>'
            '%s%s%s%s'
            '%s%s%s</article>' % (
                empty, " warn" if warn else "", esc(fmt), esc(dia), esc(fmt), esc(fuente), esc(tema),
                nets_pills(redes),
                ('<div class="note">%s</div>' % esc(nota)) if nota and nota != "—" else "",
                ('<div class="adapt">Adaptación: %s</div>' % esc(adapt)) if adapt else "",
                thumbs,
                portal_link("2026-12-%02d" % int(dia.split()[1])) if portal else
                '<div class="approve"><a href="%s" target="_blank" rel="noopener">Aprobar por WhatsApp</a></div>' % wa(msg),
                pv_btn(), "" if portal else fb(piece)))
    return "\n".join(out)

# ---------------------------------------------------------------- carruseles de diciembre
# Copy textual de copy-carruseles-diciembre-2026.md (skill
# med-carruseles-diciembre). Todo en inglés, como va a publicarse.
# Estados: ready (listo, solo falta la aprobación Q7), draft (borrador,
# faltan datos de Rosanna Q1/Q3/Q5/Q6), blocked (sin consentimiento
# escrito: la skill se niega a generarlos y acá solo se muestra la
# estructura con banner BLOCKED, nunca como publicables).
# "slides": lista de (kicker, titular, cuerpo). "need": pedido a Rosanna.
CARRUSELES_DIC = [
 dict(date="2026-12-06", dia="dom 6 dic", title="The Gift of Feeling Good", status="draft",
  desc="Holiday gift guide: for her, for him, and the Med Gift Card.",
  slides=[("HOLIDAY GIFT GUIDE", "The Gift of Feeling Good", "A gift guide from Med Aesthetics Miami - for her, for him, and for anyone who deserves a little glow."),
   ("FOR HER", "For Her", "A glow she will love: a facial, Botox, or a treatment of her choice."),
   ("FOR HIM", "For Him", "Yes, men get treatments too. Laser, skin care, and subtle refreshers - no fuss."),
   ("GIFT CARD", "The Med Gift Card", "Give [CONFIRM: gift card amount with Rosanna] and let them choose their treatment. [CONFIRM: validity and terms.]"),
   ("HOW IT WORKS", "How to Buy One", "Buy in either location or call us - we will help you pick the right one."),
   ("GIVE GLOW", "Give Glow This Year", "The gift they will actually use. Call for details.")],
  caption="The gift of feeling good. 🎁\n\nFor her, for him, and for anyone who deserves a little glow - swipe for the guide.\n\nGift Card [CONFIRM: amount and terms with Rosanna]\n📍 Coral Gables & Aventura\n📞 305-356-7402\nDM us 'GIFT' and we'll help you pick the right one.",
  tags="#GiftGuide #HolidayGift #GiveGlow #MedAestheticsMiami #MedSpaMiami #MiamiMedSpa #CoralGables #Aventura #SelfCareMiami",
  need=["Q1 — Gift Card: the exact amount (the December offer says $250 + $50 bonus — what does the bonus mean exactly?), how long it is valid and its terms, and whether clients can buy it only in person or also by phone."]),
 dict(date="2026-12-10", dia="jue 10 dic", title="E8 · Problem → Treatment", status="draft",
  desc="Problem → Treatment (men's QuantumRF angle) — replacement for the blocked before/after slot.",
  slides=[("E8", "LET'S TALK MEN'S AESTHETICS.", ""),
   ("E8", "CONCERNED ABOUT UNDER-CHIN FULLNESS?", ""),
   ("E8", "Ask us about QuantumRF.", "[CONFIRM] focus and area."),
   ("E8", "START WITH A CONSULTATION.", "Call or DM.")],
  caption="",
  tags="",
  need=["Q — Men's angle: please confirm the focus and area for QuantumRF (the design says '[CONFIRM] focus and area.')."]),
 dict(date="2026-12-13", dia="dom 13 dic", title="Your Holiday Glow Timeline", status="draft",
  desc="Holiday glow timeline: 3 weeks, 2 weeks, 1 week before the holidays.",
  slides=[("HOLIDAY GLOW", "YOUR HOLIDAY GLOW TIMELINE.", ""),
   ("HOLIDAY GLOW", "START WITH YOUR EVENT DATE.", ""),
   ("HOLIDAY GLOW", "ASK ABOUT DOWNTIME.", ""),
   ("HOLIDAY GLOW", "BUILD A PLAN THAT FITS YOUR CALENDAR.", "[CONFIRM] Any specific timing. Call or DM.")],
  caption="Your holiday glow timeline. ✨\n\nThree weeks, two weeks, one week - what to do when, so you walk into the holidays glowing.\n\n📍 Coral Gables & Aventura\n📞 305-356-7402\nDM us 'GLOW' and we'll build your timeline together.",
  tags="#HolidayGlow #GlowUp #MedAestheticsMiami #MedSpaMiami #MiamiMedSpa #CoralGables #Aventura #SelfCareMiami",
  need=["Q3 — Timeline: which treatments go in each week (3 weeks, 2 weeks, 1 week before the holidays)?",
   "Q3 — What is already too late to start before Christmas? We will not promise any timeframe you have not confirmed."]),
 dict(date="2026-12-15", dia="mar 15 dic", title="E1 · Morpheus8: Myth or Fact?", status="draft",
  desc="Morpheus8: myth or fact? A short quiz to clear up the confusion.",
  slides=[("E1", "MORPHEUS8: MYTH OR FACT?", ""),
   ("E1", "It's the same as regular microneedling.", ""),
   ("E1", "MYTH.", "It combines microneedling with radiofrequency."),
   ("E1", "Every appointment follows the same plan.", "Ask how we plan your visit. [CONFIRM] final clinical wording. Call or DM.")],
  caption="",
  tags="",
  need=["Q — Clinical wording: please confirm the final clinical wording for slide 4 ('Every appointment follows the same plan.')."]),
 dict(date="2026-12-19", dia="sáb 19 dic", title="Navidad · Gratitud", status="draft",
  desc="Christmas gratitude carousel: 'This Christmas, we're grateful for you.'",
  slides=[("NAVIDAD", "THIS CHRISTMAS,", ""),
   ("NAVIDAD", "WE'RE GRATEFUL FOR YOU.", ""),
   ("NAVIDAD", "MERRY CHRISTMAS FROM MED AESTHETICS MIAMI.", "")],
  caption="",
  tags="",
  need=["Approval only — no content questions open."]),
 dict(date="2026-12-20", dia="dom 20 dic", title="Glow Duo & Contour Edit", status="draft",
  desc="Glow Duo and The Contour Edit, explained simply.",
  slides=[("DEC 20", "GLOW DUO & CONTOUR EDIT.", ""),
   ("GLOW DUO", "GLOW DUO.", "[CONFIRM inclusions and price]"),
   ("GLOW DUO", "THE CONTOUR EDIT.", "[CONFIRM inclusions and price]"),
   ("GLOW DUO", "OFFER DETAILS.", "Call or DM. CALL FOR DETAILS. [CONFIRM dates, locations and terms]")],
  caption="Two favorites, explained simply. ✨\n\nGlow Duo and The Contour Edit - what they are, who they are for, and how to choose.\n\n[CONFIRM: December prices and inclusions with Rosanna]\n📍 Coral Gables & Aventura\n📞 305-356-7402\nDM us and we'll help you decide.",
  tags="#GlowDuo #ContourEdit #HydraFacial #MedAestheticsMiami #MedSpaMiami #MiamiMedSpa #CoralGables #Aventura",
  need=["Q5 — Glow Duo: what does it include in December, and what is the price?",
   "Q5 — The Contour Edit: what does it include in December, and what is the price? (We will not reuse November prices.)",
   "Q5 — Offer details: dates, locations and terms?"]),
 dict(date="2026-12-22", dia="mar 22 dic", title="Holiday Hours", status="draft",
  desc="Christmas week hours in Coral Gables and Aventura — confirm before publishing.",
  slides=[("HOLIDAY HOURS", "CHRISTMAS WEEK HOURS.", ""),
   ("HOLIDAY HOURS", "CORAL GABLES.", "[CONFIRM Dec. 24–25 hours]"),
   ("HOLIDAY HOURS", "AVENTURA.", "[CONFIRM Dec. 24–25 hours]"),
   ("HOLIDAY HOURS", "Call or DM for appointment availability.", "[CONFIRM] spots if announced.")],
  caption="",
  tags="",
  need=["Q6 — Holiday hours: opening hours on December 24 and 25, in Coral Gables and in Aventura?",
   "Q6 — Which treatments can still be done that week?"]),
 dict(date="2026-12-26", dia="sáb 26 dic", title="E3 · QuantumRF or Morpheus8?", status="draft",
  desc="QuantumRF or Morpheus8? Two treatments, different questions.",
  slides=[("E3", "QUANTUMRF OR MORPHEUS8?", ""),
   ("E3", "TWO TREATMENTS. DIFFERENT QUESTIONS.", ""),
   ("E3", "What area concerns you? What downtime fits your life?", ""),
   ("E3", "Bring your questions to a consultation.", "Call or DM.")],
  caption="",
  tags="",
  need=["Approval only — no content questions open."]),
 dict(date="2026-12-27", dia="dom 27 dic", title="2027 Skin Resolutions", status="draft",
  desc="2027 skin resolutions: sunscreen, one goal, a plan you can follow.",
  slides=[("SKIN RESOLUTIONS", "2027 SKIN RESOLUTIONS.", ""),
   ("SKIN RESOLUTIONS", "MAKE SUNSCREEN A DAILY HABIT.", ""),
   ("SKIN RESOLUTIONS", "CHOOSE ONE SKIN GOAL.", ""),
   ("SKIN RESOLUTIONS", "ASK FOR A PLAN YOU CAN FOLLOW.", "Save this for January.")],
  caption="Your 2027 skin plan. ✨\n\nOne plan, four quarters. Simple steps for skin you will love all year - swipe for the plan.\n\n📍 Coral Gables & Aventura\n📞 305-356-7402\nDM us '2027' and we'll book your January consultation.",
  tags="#SkinGoals #NewYearGlow #2027 #MedAestheticsMiami #MedSpaMiami #MiamiMedSpa #CoralGables #Aventura",
  need=["Approval only — no content questions open."]),
 dict(date="2026-12-31", dia="jue 31 dic", title="The Best of 2026", status="draft",
  desc="The best of 2026: sixteen years with you — thank you.",
  slides=[("BEST OF 2026", "THE BEST OF 2026.", "[NEEDS REAL PHOTO]"),
   ("BEST OF 2026", "THREE QUESTIONS TO TAKE INTO 2027.", "[NEEDS REAL PHOTO]"),
   ("BEST OF 2026", "What do I want to change? What can I realistically schedule? What should I ask at my consultation?", "[NEEDS REAL PHOTO]"),
   ("BEST OF 2026", "Thank you for trusting us.", "[NEEDS REAL PHOTO]")],
  caption="",
  tags="",
  need=["Production note: the images in this carousel are illustrative, not real photos of the clinic — marked '[NEEDS REAL PHOTO]'. A real photo is needed before publishing.",
   "Approval only — no other content questions open."]),
 dict(date="2027-01-02", dia="sáb 2 ene", title="P3 · TIGHTEN. LIFT. GLOW.", status="draft",
  desc="Panoramic Morpheus8: 'TIGHTEN. LIFT. GLOW.'",
  slides=[("P3", "TIGHTEN.", ""),
   ("P3", "LIFT.", ""),
   ("P3", "GLOW.", "Morpheus8 consultations. Call or DM. [CONFIRM] headline and results wording per slide.")],
  caption="",
  tags="",
  need=["Q — Headline and results wording per slide: please confirm ('TIGHTEN. LIFT. GLOW.' + Morpheus8 consultations)."]),
 dict(date="2027-01-05", dia="mar 5 ene", title="P1 · Your Best Lips Start Here", status="draft",
  desc="Panoramic: one continuous image, the syringe as the line. 'Your best lips start here.'",
  slides=[("P1", "YOUR BEST", ""),
   ("P1", "LIPS", ""),
   ("P1", "START HERE.", "Lip filler consultations. Call or DM.")],
  caption="",
  tags="",
  need=["Approval only — no content questions open. (The panoramic image is generated; the text goes in Canva.)"]),
 dict(date="2027-01-07", dia="jue 7 ene", title="P2 · AFRAID?", status="draft",
  desc="Panoramic: the fear of Botox, from 'AFRAID?' to 'RELAX.' — the syringe approaches, then disappears.",
  slides=[("P2", "AFRAID?", "Why Botox scares so many people."),
   ("P2", "FROZEN?", "\"The biggest fear about Botox is to be frozen.\""),
   ("P2", "LET'S TALK MOVEMENT.", "Tell us what you want to keep."),
   ("P2", "RELAX.", "Start with a conversation. Call or DM.")],
  caption="",
  tags="",
  need=["Approval only — no content questions open. (Quote in slide 2 is Rosanna's exact words from the 3-Dec interview.)"]),
 dict(date="2027-01-09", dia="sáb 9 ene", title="C2 · Why Experience Matters", status="draft",
  desc="Why experience matters: Med Aesthetics Miami, founded in 2010. Meet Rosanna.",
  slides=[("C2", "WHY EXPERIENCE MATTERS.", "[NEEDS REAL PHOTO]"),
   ("C2", "MED AESTHETICS MIAMI, FOUNDED IN 2010.", "[NEEDS REAL PHOTO]"),
   ("C2", "MEET ROSANNA BERMEJO, MSN, APRN.", "Call or DM. [NEEDS REAL PHOTO]")],
  caption="",
  tags="",
  need=["Production note: the images in this carousel are illustrative, not real photos of the clinic — marked '[NEEDS REAL PHOTO]'. A real photo is needed before publishing.",
   "Q — Please confirm the copy is right (founded 2010, Rosanna's credentials)."]),
 dict(date="2027-01-10", dia="dom 10 ene", title="C1 · In Rosanna's Words", status="draft",
  desc="In Rosanna's words: 'Just start. Take a little step.'",
  slides=[("C1", "IN ROSANNA'S WORDS.", ""),
   ("C1", "\"Just start. Take a little step.\"", ""),
   ("C1", "WHAT'S YOUR FIRST STEP?", "Call or DM.")],
  caption="",
  tags="",
  need=["Production note: the images in this carousel are illustrative — a real photo is needed before publishing (the '[NEEDS REAL PHOTO]' mark is only in the production notes, not printed on the slides).",
   "Q — Please confirm the quote ('Just start. Take a little step.') is right."]),
]

def carruseles_rows():
    out = []
    for c in CARRUSELES_DIC:
        if c["status"] == "ready":
            badge = '<span class="badge">🟢 Ready</span>'
        elif c["status"] == "draft":
            badge = '<span class="badge warn">🟡 Draft — needs data</span>'
        else:
            badge = '<span class="badge block">🔴 Blocked — needs consent</span>'
        if c["slides"]:
            n = len(c["slides"])
            slides = ('<div class="swipe"><ol class="slides">%s</ol>'
                      '<div class="swipe-nav"><button type="button" class="swipe-prev" aria-label="Lámina anterior">‹</button>'
                      '<span class="swipe-count">1 / %d</span>'
                      '<button type="button" class="swipe-next" aria-label="Lámina siguiente">›</button></div></div>' % (
                          "".join(
                              '<li><div class="slide-visual"><b>%s</b><span>%s</span></div>'
                              '<p class="slide-cap">Lámina %d de %d · <span class="kick">%s</span></p></li>'
                              % (esc(t), esc(b), i + 1, n, esc(k))
                              for i, (k, t, b) in enumerate(c["slides"])), n))
            closing = '<p class="vig">Closing slide: logo + “Believe in you! Embrace your beauty.” · Coral Gables • Aventura</p>'
            cap = ('<div class="note"><b>Caption (Instagram):</b><br>%s<br><span class="vig">%s</span></div>'
                   % ("<br>".join(esc(l) for l in c["caption"].split("\n")), esc(c["tags"])))
        else:
            slides = ('<div class="note"><b>No publishable copy yet.</b> This carousel is blocked until Rosanna confirms '
                      '(1) the correct before/after order and (2) the patient’s written consent. '
                      'The preview image in the portal shows only the structure, with a red BLOCKED banner — it must never be published as is.</div>')
            closing = ""
            cap = ""
        need_cls = "need blocked" if c["status"] == "blocked" else "need"
        need = ('<div class="%s"><b>What we need from you, Rosanna:</b><ul>%s</ul>%s</div>' % (
            need_cls, "".join("<li>%s</li>" % esc(n) for n in c["need"]),
            ("<br>" + esc(c["plan_b"])) if c.get("plan_b") else ""))
        approve = portal_link(c["date"], "Ver la imagen, aprobar o comentar en el portal")
        out.append(
            '<article class="day">%s<div class="d">%s</div><div class="fmt">Carousel · %s</div><p>%s</p>'
            '%s%s%s%s%s%s</article>' % (
                badge, esc(c["dia"]), esc(c["title"]), esc(c["desc"]),
                slides, closing, cap, need, approve, pv_btn()))
    return "\n".join(out)

def poll_rows():
    out = []
    for dia, pieza, preg, opc in POLLS:
        out.append("<li><b>%s — %s</b><br>Pregunta: «%s»<br>Opciones: %s</li>" % (esc(dia), esc(pieza), esc(preg), esc(opc)))
    return "\n".join(out)

def script_blocks():
    out = []
    for s in SCRIPTS:
        beats = "".join("<li>%s</li>" % esc(b) for b in s["b"])
        warn = ('<div class="warnbox">%s</div>' % esc(s["w"])) if s.get("w") else ""
        piece = "el guion #%d: %s" % (s["n"], s["t"])
        msg = "Hola Daniel, apruebo " + piece
        out.append(
            '<details><summary><span class="n">#%d</span>%s</summary>'
            '<div class="meta">%s · %s · %s · %s</div>'
            '<div class="lbl">Hook (0–3 s)</div><div class="hook">%s</div>'
            '<div class="lbl">Cuerpo</div><ul>%s</ul>'
            '<div class="lbl">CTA único</div><p>%s</p>'
            '<div class="cap"><b>Caption:</b> %s</div>%s'
            '<div class="approve"><a href="%s" target="_blank" rel="noopener">Aprobar guion por WhatsApp</a></div>%s%s</details>' % (
                s["n"], esc(s["t"]), esc(s["f"]), esc(s["v"]), esc(s["d"]), "Inglés",
                esc(s["h"]), beats, esc(s["c"]), esc(s["cap"]), warn, wa(msg), pv_btn(), fb(piece)))
    return "\n".join(out)

def graphic_cards():
    out = []
    for gid, pieza, tipo, fecha, falta in GRAPHICS:
        und = "SIN DEFINIR" in fecha or "NO producir" in fecha
        piece = "la pieza %s: %s" % (gid, pieza)
        msg = "Hola Daniel, apruebo " + piece
        thumbs = ('<div class="thumbs">%s</div>' % "".join(
            '<img src="assets/%s" alt="Diseño borrador de la pieza">' % f for f in IMGS[gid])) if gid in IMGS else ""
        out.append(
            '<article class="card"><span class="badge%s">%s</span>'
            '<h3>%s</h3><p>%s</p>%s<p class="vig">%s</p>'
            '<div class="need">Falta: %s</div>'
            '<div class="approve"><a href="%s" target="_blank" rel="noopener">Aprobar por WhatsApp</a></div>%s%s</article>' % (
                " warn" if und else "", esc(gid), esc(pieza), esc(tipo), thumbs, esc(fecha), esc(falta), wa(msg), pv_btn(), fb(piece)))
    return "\n".join(out)

def offer_cards():
    out = []
    for grupo, nombre, detalle, vig, confirmar in OFFERS:
        piece = "la oferta: %s — %s" % (nombre, detalle)
        msg = "Hola Daniel, apruebo " + piece
        out.append(
            '<article class="card"><span class="badge%s">%s</span>'
            '<h3>%s</h3><div class="price">%s</div><p class="vig">Vigencia: %s</p>%s'
            '<div class="approve"><a href="%s" target="_blank" rel="noopener">Aprobar por WhatsApp</a></div>%s%s</article>' % (
                " warn" if confirmar else " gold", esc(grupo), esc(nombre), esc(detalle), esc(vig),
                '<div class="need">Precio A CONFIRMAR POR ROSANNA — no usar sin su confirmación.</div>' if confirmar else "",
                wa(msg), pv_btn(), fb(piece)))
    return "\n".join(out)


# ---------------------------------------------------------------- anuncios
# Métricas reales de Ads Manager, leídas el 19-dic-2026 (rango 19-nov al
# 18-dic-2026, cuenta 140482630498719). Se guardan también en JSON
# (../med-aesthetics-materiales/anuncios-metricas-2026-12-19.json) para
# que la actualización diaria reuse el formato. NO inventar números:
# si un dato no está, va None (se muestra "—").
# Fotos: la imagen de cada aviso en la Biblioteca, ya en assets/vallure/
# (vallure-ad-01..10). El mapeo título→archivo sale de VALLURE_ADS:
# ad-01 Glow Duo, ad-02 Retire the Razor, ad-03 $200 Off Injectables,
# ad-04 Collagen Remodeling, ad-05 Your Next Step (Lift. Tighten.
# Rebuild.), ad-06 video láser 30% off, ad-07 Your Private Consultation,
# ad-08 $10 Per Unit, ad-09 Help Your Skin Keep Up, ad-10 Your Exclusive
# Offer. El aviso «$200 Off Injectables» NO tiene Ad NN identificado:
# no se asigna a ningún aviso. Warm Ad 32 no tiene foto en assets.
ADS_DATA = {
 "actualizado": "19-dic-2026",
 "rango": "19-nov al 18-dic-2026",
 "cuenta_id": "140482630498719",
 "campanas_total": 50, "entregando": 1, "encendidas": 10, "apagadas": 40,
 "gasto_total": 982.06, "leads_total": 16,
 "campanas": [
  dict(nombre="Vallure - Prospecting + Retargeting - Website | CBO",
       estado="APAGADA EN VISTA (interruptor apagado, entrega Desactivado, con 5 cambios sin publicar; hoy 19-dic lleva $0 a las ~8:20 a. m., a diferencia de ayer, que a esa hora ya llevaba $6,33)", presupuesto_dia=33, gasto=971.51,
       impresiones=9007, alcance=1621, frecuencia=5.56, clics=437,
       cpm=107.86, leads=16, costo_lead=60.72,
       conjuntos=[
          dict(nombre="Cold Men 25+", gasto=0, impresiones=0, leads=0),
          dict(nombre="Warm+Retargeting", gasto=971.51, impresiones=9007, leads=16),
          dict(nombre="Cold Website", gasto=0, impresiones=0, leads=0)],
       avisos=[
          dict(ad="Ad 23", t="Lift. Tighten. Rebuild.", d="Morpheus8 $200 off la serie, solo Aventura (foto: rostro de mujer, mano con guante).", img="vallure-ad-05.jpg", v="VA BIEN", vc="good",
               seen=8382, reach=1556, clicks=404, ctr="4,82%", cpc=2.24, spend=905.65, leads=15,
               rec="Dejarlo corriendo y darle más presupuesto: es uno de los dos avisos de la CBO que traen clientes potenciales (5 en este periodo, 15 resultados: 10 de los resultados no son clientes potenciales). Hacer 2–3 variantes con la misma idea (otra foto, otro texto) para que no se canse. Ojo: la CBO aparece apagada en la vista y hoy no gastó nada."),
          dict(ad="Ad 39", t="20% Off Your First Glow Duo", d="HydraFacial + Aerolase (foto: perfil de mujer, piel luminosa).", img="vallure-ad-01.jpg", v="SIN DATOS", vc="none",
               pausado="18-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="CAMBIO DE VEREDICTO (19-dic): pasó de 🔴 a SIN DATOS — su gasto residual salió de la ventana y en este periodo no se mostró ni una vez (sigue pausado desde el 18-nov). No es que el aviso mejorara de un día para otro; es la ventana la que se movió. Antes de volver a encenderlo hay que revisar la página de ofertas: la gente hacía clic y no dejaba sus datos."),
          dict(ad="Ad 38", t="$10 Per Unit, Every Visit", d="Neuromoduladores (foto: mujer con ojos cerrados, guantes negros).", img="vallure-ad-08.jpg", v="SIN DATOS", vc="none",
               pausado="18-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez (sigue pausado desde el 18-nov). No es que el aviso empeorara de un día para otro; es la ventana la que se movió."),
          dict(ad="Ad 33", t="Collagen Remodeling at Depth", d="Morpheus8, Top 10% InMode (foto: mujer recibiendo Morpheus8 en la frente).", img="vallure-ad-04.jpg", v="SIN DATOS", vc="none",
               pausado="18-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez (sigue pausado desde el 18-nov). No es que el aviso empeorara de un día para otro; es la ventana la que se movió."),
          dict(ad="Ad 21", t="Your Exclusive Offer Is Here", d="Láser 30% off (foto: mujer, láser en la mejilla).", img="vallure-ad-10.jpg", v="SIN DATOS", vc="none",
               pausado="18-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez (sigue pausado desde el 18-nov). No es que el aviso empeorara de un día para otro; es la ventana la que se movió."),
          dict(ad="Ad 41", t="Ad 41 (creatividad sin identificar)", d="En Ads Manager no quedó registrada qué imagen lleva este aviso.", img=None, v="SIN DATOS", vc="none",
               pausado="18-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez (sigue pausado desde el 18-nov). No es que el aviso empeorara de un día para otro; es la ventana la que se movió."),
          dict(ad="Black Friday 2026 – Carousel", t="Black Friday — carrusel de ofertas", d="Carrusel Black Friday: Morpheus8, láser y QuantumRF (las 4 tarjetas aprobadas).", img=None, v="VA BIEN", vc="good",
               pausado="4-dic", seen=203, reach=126, clicks=21, ctr="10,34%", cpc=1.05, spend=21.95, leads=1,
               rec="Trajo clientes potenciales: empezó el 17-nov (el que publicó Daniel) y en esta ventana gastó $21,95 con 21 clics a $1,05 (CTR 10,34%): 1 resultado y 2 clientes potenciales (la columna de clientes potenciales marca uno más que los resultados). Es el segundo aviso que convierte, junto al Ad 23. Daniel lo pausó el 4-dic a las 6:30 a. m., junto con los otros dos avisos Black Friday (Gold Friday terminó el 30-nov): ya no gasta más, pero sus 2 clientes potenciales quedan en el periodo."),
          dict(ad="Morpheus8 Black Friday — 3 Sessions $1,500", t="Morpheus8 Black Friday: 3 sesiones por $1,500", d="Morpheus8 Black Friday: 3 sesiones por $1,500.", img=None, v="VA MAL", vc="bad",
               pausado="4-dic", seen=208, reach=109, clicks=4, ctr="1,92%", cpc=4.55, spend=18.18, leads=0,
               rec="CAMBIO DE VEREDICTO (19-dic): pasó de 🟡 a 🔴 — ahora tiene el clic más caro de la CBO ($4,55, CTR 1,92%) y 0 clientes potenciales: lleva $18,18 con 4 clics (Meta reexpresó los clics; ayer marcaba 13). Muestra chica (208 veces visto) y ya está pausado desde el 4-dic: no gasta más."),
          dict(ad="QuantumRF Black Friday — Save up to $1,000", t="QuantumRF Black Friday: ahorra hasta $1,000", d="QuantumRF Black Friday: ahorra hasta $1,000.", img=None, v="REGULAR", vc="mid",
               pausado="4-dic", seen=214, reach=125, clicks=8, ctr="3,74%", cpc=3.22, spend=25.73, leads=0,
               rec="Lleva $25,73 con 8 clics a $3,22 (CTR 3,74%) y 0 clientes potenciales (Meta reexpresó los clics; ayer marcaba 10). Muestra mínima (214 veces visto): no se puede sacar una conclusión. Daniel lo pausó el 4-dic a las 6:30 a. m. (Gold Friday terminó el 30-nov): ya no gasta más."),
          dict(ad="Ad 40", t="Retire the Razor", d="Láser para hombres (foto: torso de hombre con afeitadora).", img="vallure-ad-02.jpg", v="SIN DATOS", vc="none",
               pausado="12-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez y sigue con 0 clientes potenciales. Ya está pausado desde el 12-nov."),
          dict(ad="Ad 20", t="Your Private Consultation Awaits", d="Rejuvenecimiento vaginal 30% off (foto: torso inferior de mujer, ropa interior blanca).", img="vallure-ad-07.jpg", v="SIN DATOS", vc="none",
               pausado="12-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez y sigue con 0 clientes potenciales. Ya está pausado desde el 12-nov."),
          dict(ad="Ad 30", t="Help Your Skin Keep Up", d="QuantumRF 15% off (foto: abdomen de mujer, «the snapback»).", img="vallure-ad-09.jpg", v="SIN DATOS", vc="none",
               pausado="12-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez y sigue con 0 clientes potenciales. Ya está pausado desde el 12-nov. Ojo: esta misma creatividad trajo 1 cliente potencial en Prospecting el 15-oct ($90,09), pero ese día quedó fuera de la ventana de 30 días — en la CBO el problema es el público, no solo la imagen."),
          dict(ad="Ad 34 Video", t="Video de láser (15 s)", d="Video del tratamiento de láser.", img="vallure-ad-06.jpg", img_note="Foto por confirmar: parece ser el video «30% Off Laser Hair Removal» de la Biblioteca, pero no está verificado que sea este aviso.", v="SIN DATOS",
               vc="none", pausado="12-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En este periodo no se mostró ni una vez. Ya está pausado desde el 12-nov. No concluir que el video no funciona: el mismo video rindió mejor en la campaña Warm (CTR 16,67% en una ventana anterior). Probar el video de la Warm en la CBO antes de apagarlo."),
       ],
       pausados_con_gasto=[
],
       pausados_sin_gasto=["Ad 36 Row 41", "Ad 3", "Ad 2", "Ad 36", "Ad 7 Carousel", "Ad 37", "Ad 32", "Ad 1 Video", "Ad 4", "Ad 28", "Ad 27", "Ad 35", "Ad 37 Row 42"]),
  dict(nombre="Vallure - Warm + Retargeting - Website",
       estado="APAGADA", presupuesto_dia=None, desde="14-ago-2026",
       gasto=0, impresiones=0, alcance=0, frecuencia=None,
       clics=0, cpm=None, leads=None, costo_lead=None,
       conjuntos=[
],
       avisos=[
          dict(ad="Ad 20", t="Your Private Consultation Awaits", d="Rejuvenecimiento vaginal 30% off (foto: torso inferior de mujer, ropa interior blanca). Misma creatividad que el Ad 20 de la CBO.", img="vallure-ad-07.jpg", v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su único cliente potencial era del 18-oct ($0,51) y ese día quedó fuera de la ventana de 30 días; en esta ventana no se mostró ni una vez (tampoco en la anterior): es la ventana la que se movió (salió el 19-oct). No es que dejara de funcionar; la campaña está apagada."),
          dict(ad="Ad 34 Video", t="Video de láser (15 s)", d="Video del tratamiento de láser.", img="vallure-ad-06.jpg", img_note="Foto por confirmar: parece ser el video «30% Off Laser Hair Removal» de la Biblioteca, pero no está verificado que sea este aviso.", v="SIN DATOS",
               vc="none", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="En esta ventana no se mostró ni una vez (tampoco en la anterior): es la ventana la que se movió (salió el 19-oct, campaña apagada)."),
          dict(ad="Ad 27", t="Ad 27 (creatividad sin identificar)", d="En Ads Manager no quedó registrada qué imagen lleva este aviso.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (1 vez, $0,19); en esta ventana no se mostró ni una vez: es la ventana la que se movió (salió el 19-oct). Sin conclusión."),
          dict(ad="Ad 35", t="Ad 35 (creatividad sin identificar)", d="En Ads Manager no quedó registrada qué imagen lleva este aviso.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (1 vez, $0,02); en esta ventana no se mostró ni una vez: es la ventana la que se movió. Sin conclusión."),
          dict(ad="Ad 33", t="Collagen Remodeling at Depth", d="Morpheus8, Top 10% InMode (foto: mujer recibiendo Morpheus8 en la frente).", img="vallure-ad-04.jpg", v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (1 vez, $0,01); en esta ventana no se mostró ni una vez: es la ventana la que se movió. Sin conclusión."),
          dict(ad="Ad 23", t="Lift. Tighten. Rebuild.", d="Morpheus8 $200 off la serie, solo Aventura (foto: rostro de mujer, mano con guante).", img="vallure-ad-05.jpg", v="SIN DATOS", vc="none",
               pausado="12-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (1 vez, $0,08); en esta ventana no se mostró ni una vez: es la ventana la que se movió. En la CBO sí convierte; acá el público es distinto."),
          dict(ad="Ad 32", t="Firmer Skin, Face and Body", d="QuantumRF (foto: abdomen pellizcando piel flácida, «The weight went. The skin didn't.»).", img=None, v="SIN DATOS", vc="none",
               pausado="12-nov", seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (24 veces, $2,56, con 1 clic a $2,56); en esta no se mostró ni una vez: es la ventana la que se movió (salió el 19-oct). Sin conclusión."),
          dict(ad="Ad 38", t="$10 Per Unit, Every Visit", d="Neuromoduladores (foto: mujer con ojos cerrados, guantes negros).", img="vallure-ad-08.jpg", v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (5 veces, $0,62); en esta no se mostró ni una vez: es la ventana la que se movió. Sin conclusión."),
          dict(ad="Ad 28", t="Ad 28 (sin datos)", d="Estaba apagado y no se mostró ni una vez en el periodo.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="No hay nada que decidir."),
          dict(ad="Ad 37", t="Ad 37 (sin datos)", d="Estaba apagado y no se mostró ni una vez en el periodo.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="No hay nada que decidir."),
       ],
       pausados_con_gasto=[
],
       pausados_sin_gasto=[]),
  dict(nombre="Vallure - Prospecting - Website",
       estado="APAGADA", presupuesto_dia=30, gasto=0,
       impresiones=0, alcance=0, frecuencia=None, clics=0,
       cpm=None, leads=None, costo_lead=None,
       conjuntos=[
],
       avisos=[
          dict(ad="Ad 30", t="Help Your Skin Keep Up", d="QuantumRF 15% off (foto: abdomen de mujer, «the snapback»). Misma creatividad que el Ad 30 de la CBO.", img="vallure-ad-09.jpg", v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su único cliente potencial era del 15-oct ($90,09), día que quedó fuera de la ventana de 30 días; en esta ventana no se mostró ni una vez: es la ventana la que se movió (salió el 19-oct, campaña apagada). No es que dejara de funcionar de un día para otro."),
          dict(ad="Ad 36 Row 41", t="Ad 36 (creatividad sin identificar)", d="Estaba apagado y no se mostró ni una vez en el periodo.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="No hay nada que decidir."),
          dict(ad="Ad 21", t="Your Exclusive Offer Is Here", d="Láser 30% off (foto: mujer, láser en la mejilla). Misma creatividad que el Ad 21 de la CBO.", img="vallure-ad-10.jpg", v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (7 veces, $1,55); en esta no se mostró ni una vez: es la ventana la que se movió (salió el 19-oct). Sin conclusión."),
          dict(ad="Ad 37 Row 42", t="Ad 37 (creatividad sin identificar)", d="Estaba apagado y no se mostró ni una vez en el periodo.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="No hay nada que decidir."),
          dict(ad="Ad 1 Video", t="Ad 1 (video sin identificar)", d="En Ads Manager no quedó registrada qué video lleva este aviso.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (4 veces, $0,17); en esta no se mostró ni una vez: es la ventana la que se movió. Sin conclusión."),
          dict(ad="Ad 2 Video", t="Ad 2 (video sin identificar)", d="En Ads Manager no quedó registrada qué video lleva este aviso.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="Su última aparición fue el 28-oct (4 veces con CTR 25,00% y clic a $0,89); en esta no se mostró ni una vez: es la ventana la que se movió (salió el 19-oct). Sin conclusión."),
          dict(ad="Ad 4", t="Ad 4 (creatividad sin identificar)", d="Estaba apagado y no se mostró ni una vez en el periodo.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="No hay nada que decidir."),
          dict(ad="Ad 7 Carousel", t="Ad 7 (sin datos)", d="Estaba apagado y no se mostró ni una vez en el periodo.", img=None, v="SIN DATOS", vc="none",
               seen=0, reach=0, clicks=0, ctr=None, cpc=None, spend=0, leads=0, sin_datos=True,
               rec="No hay nada que decidir."),
       ],
       pausados_con_gasto=[
],
       pausados_sin_gasto=[],
       nota="Resultados y Clientes potenciales muestran — en esta ventana: la campaña está apagada y no se mostró ni una vez (gasto $0). Su único cliente potencial, el Ad 30 (QuantumRF, $90,09), era del 15-oct, día que quedó fuera de la ventana de 30 días. No afirmar 0 leads históricos, solo que en esta ventana no hay."),
 ],
}

def _th(x):
    """Miles con punto: 3505 -> '3.505'."""
    return f"{x:,}".replace(",", ".")

def _money(x):
    """Pesos con coma decimal: 408.85 -> '$408,85'."""
    return "$%s" % (f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

def _ad_card(a):
    img = ('<div class="thumbs one"><img src="assets/vallure/%s" alt="Imagen del aviso"></div>' % a["img"]) if a.get("img") else ""
    note = ""
    if a.get("img_note"):
        note = '<div class="need">%s</div>' % esc(a["img_note"])
    elif not a.get("img"):
        note = '<div class="need">Foto por confirmar.</div>'
    paused = ""
    if a.get("pausado"):
        paused = '<div><span class="paused">⏸ Pausado el %s</span></div>' % esc(a["pausado"])
    if a.get("sin_datos"):
        nums = "Sin datos: estaba apagado y no se mostró ni una vez en el periodo."
    else:
        ctr = a["ctr"] if a.get("ctr") else "—"
        cpc = _money(a["cpc"]) if a.get("cpc") is not None else "—"
        nums = ("Lo vieron <b>%s personas</b> · Se mostró <b>%s veces</b><br>"
                "Hicieron clic <b>%s</b> · De cada 100 veces que se mostró, hicieron clic <b>%s</b><br>"
                "Cada clic costó <b>%s</b> · Gasto total <b>%s</b> · Clientes potenciales: <b>%s</b>" % (
                    _th(a["reach"]), _th(a["seen"]), a["clicks"], ctr, cpc, _money(a["spend"]), a["leads"]))
    return ('<article class="card"><span class="badge gold">%s</span>'
            '<h3>%s</h3><p>%s</p>%s%s'
            '<div><span class="verdict %s">%s %s</span></div>%s'
            '<div class="adnums">%s</div>'
            '<div class="adrec"><b>Qué hacer:</b> %s</div></article>' % (
                esc(a["ad"]), esc(a["t"]), esc(a["d"]), img, note,
                a["vc"], "🟢" if a["vc"] == "good" else ("🟡" if a["vc"] == "mid" else ("🔴" if a["vc"] == "bad" else "⚪")), esc(a["v"]), paused,
                nums, esc(a["rec"])))

def anuncios_rows():
    d = ADS_DATA
    cbo, warm, prosp = d["campanas"]
    out = []
    out.append(
        '<div class="sumbox"><div class="big">Solo 1 de 50 campañas está entregando anuncios, y ya no es la CBO: es la nueva «Contour Edit». En 30 días se gastaron $982,06 y llegaron 7 clientes potenciales (16 resultados en total).</div>'
        '<p style="margin-top:10px">Actualizado: <b>19-dic-2026</b> · Datos del <b>19-nov al 18-dic-2026</b> · Cuenta publicitaria Med Aesthetics Miami (140482630498719).</p>'
        '<p>De las 50 campañas, <b>solo «Contour Edit - Aventura Warm Test - Dec 2026» está entregando anuncios</b> (varias viejas conservan el interruptor encendido pero con fecha final pasada y $0, así que no entregan). '
        'Contour Edit (nueva, encendida): $10,55 y 0 clientes potenciales en esta ventana · CBO (apagada en la vista): $971,51 y 7 clientes potenciales (16 resultados) · Warm (apagada): $0 en esta ventana · Prospecting (apagada): $0 en esta ventana.</p>'
        '<p style="margin-top:10px"><b>⚠️ Ojo (19-dic):</b> apareció una campaña nueva, <b>«Contour Edit - Aventura Warm Test - Dec 2026»</b>, encendida y entregando ($10,55 en el rango con 1 solo clic a $10,55 y 0 clientes potenciales; hoy lleva $7,12). La CBO sigue con el interruptor <b>apagado</b> y <b>5 cambios sin publicar</b>, y hoy lleva <b>$0</b> (ayer a esta hora ya llevaba $6,33): hoy no está entregando. Revisar «Revisar y publicar» antes de publicar nada.</p></div>')
    out.append(
        '<div class="rule"><b>12-nov-2026:</b> presupuesto de la CBO bajado de $45 a $33 por día (tope ~$1.000/mes, por decisión de Rosanna) y los 8 avisos 🔴 VA MAL pausados. '
        'Quedan prendidos el Ad 23 (el único que trae clientes potenciales) y los 🟡 REGULAR.</div>'
    '<div class="rule"><b>13-nov-2026:</b> sin cambios de veredicto, solo se movieron los números. Apareció una campaña nueva, «New Leads Campaign 13th Nov», apagada y sin gasto (conjunto Instagram November Offers, $20/día). No se tocó nada.</div>'
    '<div class="rule"><b>14-nov-2026:</b> sin cambios de veredicto en los avisos que ya tenían tarjeta. Las 9 campañas viejas prendidas sin entrega aparecieron apagadas: ahora solo el CBO tiene el interruptor encendido. Por primera vez se vio el desglose de Prospecting: su único cliente potencial vino del Ad 30 (QuantumRF, $90,09). No se tocó nada.</div>'
    '<div class="rule"><b>15-nov-2026:</b> el Ad 30 de Prospecting pasó de 🟢 a 🔴: su único cliente potencial era del 15-oct y ese día quedó fuera de la ventana de 30 días, así que en este periodo muestra 0 (gastó $72,44, lo más de Prospecting). No es que el aviso dejara de funcionar de un día para otro; es la ventana la que se movió. El Ad 28 de la Warm quedó sin datos (tampoco se mostró en esta ventana). Sin cambios en la CBO: el Ad 23 sigue 🟢 con 3 resultados. Corrección: «Instagram Post: Morpheus8 - 12 Nov Offer» no existe como campaña ni como anuncio en la cuenta. No se tocó nada.</div>'
    '<div class="rule"><b>16-nov-2026:</b> el Ad 37 de Prospecting pasó de 🔴 a 🟡: su clic caro de $8,26 quedó fuera de la ventana de 30 días y ahora muestra $0,85 (11 veces visto, sin conclusión). Las 9 campañas viejas completadas muestran el interruptor encendido otra vez (el 14 y 15-nov aparecían apagadas), pero siguen en $0 y no entregan: no cambia nada. Sin cambios de veredicto en la CBO ni en la Warm: el Ad 23 sigue 🟢 con 3 resultados (2 clientes potenciales). Hoy 16-nov la CBO lleva $8,84 gastados, sin clientes potenciales. No se tocó nada.</div>'
    '<div class="rule"><b>17-nov-2026:</b> el Ad 7 de Prospecting pasó de 🟡 a SIN DATOS: en esta ventana no se mostró ni una vez (campaña apagada, $0). Sin cambios de veredicto en la CBO ni en la Warm: el Ad 23 sigue 🟢 con 2 clientes potenciales (3 resultados) y el Ad 20 de la Warm sigue 🟢 con 1 ($0,51). El Ad 39 de la CBO registró 1 resultado que no es cliente potencial: sigue 🟡. Hoy 17-nov la CBO lleva $5,90 gastados, sin clientes potenciales. No se tocó nada.</div>'
    '<div class="rule"><b>18-nov-2026:</b> la ventana se movió un día (salió el 18-oct): la Warm cayó de $24,88 a $3,46 y perdió su único cliente potencial en ventana (Ad 20, $0,51) → el Ad 20 pasó de 🟢 a SIN DATOS; el Ad 34 Video y el Ad 35 de la Warm también quedaron SIN DATOS, y el Ad 23, el Ad 32 y el Ad 38 de la Warm pasaron de 🔴 a 🟡 (muestra mínima, sin conclusión). Prospecting cayó de $60,25 a $17,28: el Ad 21 pasó de 🔴 a 🟡 y el Ad 36, el Ad 37 y el Ad 4 quedaron SIN DATOS. Son efectos de la ventana en campañas apagadas, no cambios de rendimiento. Nuevo aviso en la CBO: «Black Friday 2026 – Carousel» (publicado el 17-nov) ya gasta: $6,36, 2 clics a $3,18, 0 clientes potenciales (🟡, muestra chica). Sin cambios en la CBO: el Ad 23 sigue 🟢 con 2 clientes potenciales (3 resultados). Total en ventana: 2 clientes potenciales (4 resultados). Las campañas viejas completadas vuelven a mostrar el interruptor apagado (eran 10 encendidas, hoy 3): siguen en $0 y no entregan. Hoy 18-nov la CBO lleva $3,42 gastados, sin clientes potenciales. No se tocó nada.</div>'
    '<div class="rule"><b>19-nov-2026:</b> la ventana se movió un día (salió el 19-oct): la Warm cayó de $3,46 a $0 y Prospecting de $17,28 a $0; todos sus avisos quedaron SIN DATOS (efecto de la ventana en campañas apagadas, no cambio de rendimiento). Sin cambios de veredicto en la CBO: el Ad 23 sigue 🟢 y ahora trae 3 clientes potenciales (4 resultados). El carrusel Black Friday lleva $10,97 con 8 clics a $1,37 (CTR 4,82%), todavía 0 clientes potenciales (🟡, muestra chica). Total en ventana: 3 clientes potenciales (5 resultados). Encendidas: 2 (la CBO y «Vallure - 4th of July Promotion», sin entrega). Hoy 19-nov la CBO lleva $3,52 gastados, sin clientes potenciales. No se tocó nada.</div>'
    '<div class="rule"><b>20-nov-2026:</b> la ventana se movió un día (salió el 20-oct): la CBO cayó de $1.299,75 a $1.284,45; Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Sin cambios de veredicto: el Ad 23 sigue 🟢 con 3 clientes potenciales (4 resultados). El carrusel Black Friday lleva $16,73 con 8 clics a $2,09 (CTR 3,49%), todavía 0 clientes potenciales (🟡, muestra chica). Total en ventana: 3 clientes potenciales (5 resultados). Encendidas: 3 (la CBO y dos campañas viejas completadas de 2025 — «Vallure - 4th of July Promotion» e «Instagram Post: Lip Filler Model Contest» — con el interruptor encendido pero sin entrega; el conteo venía fluctuando 3 → 2 → 3, es el interruptor de campañas completadas, no un cambio real). Corrección: el presupuesto de la Warm NO es $17/día; en Ads Manager es «Con el presupuesto del conjunto de anuncios / No compartido». Hoy 20-nov la CBO lleva $6,99 gastados, sin clientes potenciales. No se tocó nada.</div>'
    '<div class="rule"><b>21-nov-2026:</b> la ventana se movió un día (salió el 21-oct): la CBO cayó de $1.284,45 a $1.275,49; Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Sin cambios de veredicto: el Ad 23 sigue 🟢 con 3 clientes potenciales (ahora 5 resultados: el resultado nuevo no es un cliente potencial). El carrusel Black Friday lleva $18,41 con 10 clics a $1,84 (CTR 4,05%), todavía 0 clientes potenciales (🟡, muestra chica). Total en ventana: 3 clientes potenciales (6 resultados). Encendidas: 10 (la CBO y 9 campañas viejas completadas con el interruptor encendido pero sin entrega; el conteo venía fluctuando 3 → 10, es el interruptor de campañas completadas, no un cambio real — el 18-nov ya había marcado 10). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 21-nov la CBO lleva $1,53 gastados, sin clientes potenciales. No se tocó nada.</div>'
    '<div class="rule"><b>22-nov-2026:</b> la ventana se movió un día (salió el 22-oct): la CBO cayó de $1.275,49 a $1.232,13 y los resultados subieron de 6 a 7 (Ad 23: 5 → 6). Se agregó la columna «Clientes potenciales» a la vista de Ads Manager para verificar el desglose directo: de los 7 resultados, 3 son clientes potenciales (todos del Ad 23); el resultado nuevo del Ad 23, el del Ad 39 y el del conjunto Cold Website no son clientes potenciales. Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Sin cambios de veredicto: el Ad 23 sigue 🟢 con 3 clientes potenciales (6 resultados). El carrusel Black Friday lleva $18,44 con 10 clics a $1,84 (CTR 4,02%), todavía 0 clientes potenciales (🟡, muestra chica). Total en ventana: 3 clientes potenciales (7 resultados). Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. El Ad 1 Video de la CBO quedó en $0,00. Hoy 22-nov la CBO lleva $12,07 gastados, 1 resultado. No se tocó nada.</div>'
    '<div class="rule"><b>23-nov-2026:</b> la ventana se movió un día (salió el 23-oct): la CBO subió de $1.232,13 a $1.253,63 y los resultados subieron de 7 a 8. El Ad 23 trajo el 4.º cliente potencial del periodo (7 resultados, 4 clientes potenciales): sigue 🟢 y es el único aviso que convierte. Sin cambios de veredicto en los demás: el carrusel Black Friday lleva $19,10 con 10 clics a $1,91 (CTR 3,95%), todavía 0 clientes potenciales (🟡, muestra chica). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Corrección: los 5 avisos pausados el 18-nov (Ad 39, Ad 38, Ad 33, Ad 21, Ad 41) ahora muestran el badge de pausado; los únicos encendidos son el Ad 23 y el carrusel Black Friday. El Ad 4 quedó en $0,00 y salió de pausados con gasto. Hoy 23-nov la CBO lleva $12,10 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>24-nov-2026:</b> la ventana se movió un día (salió el 24-oct): la CBO subió de $1.253,63 a $1.274,39 y los resultados se mantienen en 8 (Ad 23: 7 resultados, 4 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 y es el único aviso que convierte. El carrusel Black Friday lleva $20,23 con 13 clics a $1,56 (CTR 4,78%), todavía 0 clientes potenciales (🟡, muestra chica). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. El Ad 4 quedó en $0,00 y sigue en pausados sin gasto. Hoy 24-nov la CBO lleva $11,55 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>25-nov-2026:</b> la ventana se movió un día (salió el 25-oct): la CBO bajó de $1.274,39 a $1.248,43 y los resultados subieron de 8 a 9. El Ad 23 trajo el 5.º cliente potencial del periodo (8 resultados, 5 clientes potenciales): sigue 🟢 y es el único aviso que convierte. Sin cambios de veredicto en los demás: el carrusel Black Friday lleva $22,22 con 14 clics a $1,59 (CTR 4,62%), todavía 0 clientes potenciales (🟡, muestra chica). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Nuevo aviso en la CBO, creado por Daniel el 24-nov 18:50: «Morpheus8 Black Friday — 3 Sessions $1,500», apagado y en $0 — el precio de $1,500 es el confirmado por Rosanna el 16-nov (el $1,750 que figura en el portal es el valor del 10-nov, anterior a la corrección). El Ad 4 quedó en $0,00 y sigue en pausados sin gasto. Hoy 25-nov la CBO lleva $7,17 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>26-nov-2026:</b> la ventana se movió un día (salió el 26-oct): la CBO bajó de $1.248,43 a $1.233,84 y los resultados se mantienen en 9 (Ad 23: 8 resultados, 5 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 y es el único aviso que convierte. El carrusel Black Friday lleva $23,03 con 14 clics a $1,65 (CTR 4,47%), todavía 0 clientes potenciales (🟡, muestra chica). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. El Ad 28 salió de pausados con gasto (quedó en $0,00 en esta ventana) y «Morpheus8 Black Friday — 3 Sessions $1,500» sigue apagado y en $0. Hoy 26-nov la CBO lleva $7,11 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>27-nov-2026:</b> la ventana se movió un día (salió el 27-oct): la CBO bajó de $1.233,84 a $1.213,80 y los resultados bajaron de 9 a 8 (Ad 23: de 8 a 7 resultados; el resultado que salió no era un cliente potencial, siguen 5). Sin cambios de veredicto: el Ad 23 sigue 🟢 y es el único aviso que convierte. El carrusel Black Friday lleva $23,59 con 14 clics a $1,69 (CTR 4,40%), todavía 0 clientes potenciales (🟡, muestra chica). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Nuevo aviso creado hoy 27-nov: «QuantumRF Black Friday — Save up to $1,000», apagado y en $0 (Daniel lo prende él desde Ads Manager). «Morpheus8 Black Friday — 3 Sessions $1,500» sigue apagado y en $0. Hoy 27-nov la CBO lleva $3,63 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>28-nov-2026:</b> la ventana se movió un día (salió el 28-oct): la CBO bajó de $1.213,80 a $1.192,06 y los resultados siguen en 8 (Ad 23: 7 resultados, 5 clientes potenciales, verificados hoy con la columna «Clientes potenciales»). Sin cambios de veredicto en los avisos viejos: el Ad 23 sigue 🟢 y es el único aviso que convierte. El carrusel Black Friday lleva $23,68 con 14 clics a $1,69 (CTR 4,39%), todavía 0 clientes potenciales (🟡, muestra chica). Nuevo: los dos avisos Black Friday ya están encendidos y gastando — «Morpheus8 Black Friday — 3 Sessions $1,500» $5,35 (6 clics a $0,89, CTR 11,11%) y «QuantumRF Black Friday — Save up to $1,000» $2,40 (1 clic a $2,40), ambos 0 clientes potenciales (🟡, muestra chica); se apagan el 30-nov. Ad 27 y Ad 35 quedaron en $0 en esta ventana (su gasto salió del rango). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Hoy 28-nov la CBO lleva $3,07 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>29-nov-2026:</b> la ventana se movió un día (salió el 29-oct): la CBO bajó de $1.192,06 a $1.169,94 y los resultados siguen en 8 (Ad 23: 7 resultados, 5 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 y es el único aviso que convierte. El carrusel Black Friday sigue en $23,68 con 14 clics a $1,69 (CTR 4,39%), todavía 0 clientes potenciales (🟡, muestra chica). Los dos avisos Black Friday nuevos siguen gastando: «Morpheus8 Black Friday — 3 Sessions $1,500» $8,14 (6 clics a $1,36, CTR 6,67%) y «QuantumRF Black Friday — Save up to $1,000» $4,37 (2 clics a $2,19, CTR 4,44%), ambos 0 clientes potenciales (🟡, muestra chica); se apagan mañana 30-nov. El Ad 37 Row 42 quedó en $0,29 (su gasto del 29-oct salió del rango). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 29-nov la CBO lleva $11,80 gastados, 0 resultados. No se tocó nada.</div>'
    '<div class="rule"><b>30-nov-2026:</b> la ventana se movió un día (salió el 30-oct): la CBO bajó de $1.169,94 a $1.163,01 y los resultados subieron de 8 a 10 (Ad 23: 9 resultados, 5 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 y es el único aviso que convierte. El carrusel Black Friday sigue en $23,68 con 14 clics a $1,69 (CTR 4,39%), todavía 0 clientes potenciales (🟡, muestra chica). Los dos avisos Black Friday nuevos siguen gastando: «Morpheus8 Black Friday — 3 Sessions $1,500» $10,91 (9 clics a $1,21, CTR 8,11%) y «QuantumRF Black Friday — Save up to $1,000» $8,00 (4 clics a $2,00, CTR 5,56%), ambos 0 clientes potenciales (🟡, muestra chica); hoy 30-nov termina Gold Friday y se apagan hoy, pero a las 8:41 seguían encendidos. El Ad 37 Row 42 quedó en $0 (su gasto de $0,29 salió del rango). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 30-nov la CBO lleva $12,09 gastados, 1 resultado. No se tocó nada.</div>'
    '<div class="rule"><b>1-dic-2026:</b> la ventana se movió un día (salió el 31-oct): la CBO subió de $1.163,01 a $1.168,85 y los resultados subieron de 10 a 11. CAMBIO DE VEREDICTO: el carrusel Black Friday pasó de 🟡 a 🟢 — trajo su primer cliente potencial (1 resultado, $31,06, 17 clics a $1,83, CTR 4,80%): es el segundo aviso que convierte, junto al Ad 23 (🟢, 9 resultados, 5 clientes potenciales). Los tres avisos Black Friday siguen ENCENDIDOS el 1-dic a las 8:24 — Gold Friday terminó el 30-nov y no se apagaron: «Morpheus8 Black Friday — 3 Sessions $1,500» $13,61 (10 clics a $1,36, CTR 7,14%) y «QuantumRF Black Friday — Save up to $1,000» $12,07 (6 clics a $2,01, CTR 6,00%), ambos 0 clientes potenciales (🟡, muestra chica). El Ad 38 bajó de $70,50 a $54,74 (6 clics menos: salió el 31-oct de la ventana) y sigue 🟡. Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 1-dic la CBO lleva $6,46 gastados, 1 clic del Ad 23, 0 resultados; los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>2-dic-2026:</b> la ventana se movió un día (salió el 1-nov): la CBO bajó de $1.168,85 a $1.145,24 y los resultados se mantienen en 11, pero los clientes potenciales subieron de 6 a 7 (el carrusel Black Friday ahora marca 2). CAMBIO DE VEREDICTO: el Ad 20 pasó de 🔴 a 🟡 — el clic más barato de todos ($1,31) y el mejor CTR (9,30%), aunque sigue con 0 clientes potenciales y ya está pausado desde el 12-nov; su gasto bajó de $15,18 a $5,22 porque el 1-nov salió de la ventana. El Ad 38 también cayó fuerte ($54,74 a $14,15: $40,59 eran del 1-nov) y ahora tiene el clic a $1,77 con CTR 5,56% (sigue 🟡). El Ad 30 quedó en $1,54 sin un solo clic (sigue 🔴). El Ad 23 sigue 🟢 con 5 clientes potenciales (9 resultados). El carrusel Black Friday sigue 🟢 ($32,73, 20 clics a $1,64, CTR 5,49%, 1 resultado y 2 clientes potenciales). Los tres avisos Black Friday siguen ENCENDIDOS el 2-dic — Gold Friday terminó el 30-nov y no se apagaron: «Morpheus8 Black Friday — 3 Sessions $1,500» $14,63 (11 clics a $1,33, CTR 6,75%) y «QuantumRF Black Friday — Save up to $1,000» $17,22 (6 clics a $2,87, CTR 4,20%), ambos 0 clientes potenciales (🟡, muestra chica). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 2-dic la CBO lleva $24,58 gastados a las 8:32 (Ad 23: $22,54, 2 clics, 0 resultados) — mucho más que lo habitual a esa hora; los avisos Black Friday llevan $2,04 hoy (QuantumRF $1,36 y Morpheus8 $0,68). No se tocó nada.</div>'
    '<div class="rule"><b>3-dic-2026:</b> la ventana se movió un día (salió el 2-nov): la CBO bajó de $1.145,24 a $1.137,89 y los resultados se mantienen en 11 (7 clientes potenciales: 5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). CAMBIO DE VEREDICTO: el Ad 20 pasó de 🟡 a 🔴 — sus 4 clics eran del 2-nov; ahora muestra $3,41 sin un solo clic y 0 clientes potenciales (sigue pausado desde el 12-nov). El Ad 38 cayó de $14,15 a $6,13 y ahora tiene el clic a $1,53 con CTR 5,48% (sigue 🟡). El Ad 23 sigue 🟢 con 5 clientes potenciales (9 resultados). El carrusel Black Friday sigue 🟢 ($32,73, 20 clics a $1,64, CTR 5,49%, 1 resultado y 2 clientes potenciales). Los tres avisos Black Friday siguen ENCENDIDOS el 3-dic — Gold Friday terminó el 30-nov y no se apagaron: «Morpheus8 Black Friday — 3 Sessions $1,500» $17,50 (12 clics a $1,46, CTR 6,03%) y «QuantumRF Black Friday — Save up to $1,000» $22,02 (8 clics a $2,75, CTR 4,08%), ambos 0 clientes potenciales (🟡, muestra chica). Aclaración: el aviso de QuantumRF se llama «Save up to $1,000» (la primera lectura de hoy lo trajo como «3 Sessions $1,500»; la segunda lectura lo corrigió con el mismo gasto y alcance). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 9 (eran 10: una campaña vieja completada muestra el interruptor apagado; es la fluctuación conocida del interruptor, no un cambio real). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 3-dic la CBO lleva $15,42 gastados a la mañana (Ad 23: $12,45; QuantumRF Black Friday: $2,97), 0 resultados; el carrusel y Morpheus8 Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>4-dic-2026:</b> la ventana se movió un día (salió el 3-nov): la CBO bajó de $1.137,89 a $1.136,12 y los resultados se mantienen en 11 (7 clientes potenciales: 5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). Sin cambios de veredicto: el Ad 23 sigue 🟢 con 5 clientes potenciales (9 resultados) y el carrusel Black Friday sigue 🟢 ($32,92, 20 clics a $1,65, CTR 5,42%, 1 resultado y 2 clientes potenciales). LOS TRES AVISOS BLACK FRIDAY YA ESTÁN PAUSADOS: Daniel los pausó hoy 4-dic a las 6:29–6:30 a. m. (historial de cambios de cada aviso) — «Morpheus8 Black Friday — 3 Sessions $1,500» $18,18 (13 clics a $1,40, CTR 6,25%) y «QuantumRF Black Friday — Save up to $1,000» $25,66 (10 clics a $2,57, CTR 4,74%), ambos 0 clientes potenciales (🟡, muestra chica). El Ad 38 cayó de $6,13 a $4,73 y ahora tiene el clic a $2,37 con CTR 3,17% (sigue 🟡). El Ad 20 quedó en $0,76 sin un solo clic (sigue 🔴). Total de campañas: 48 (eran 49: una campaña apagada ya no aparece en la lista; no se identificó cuál). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 9 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 4-dic la CBO lleva $4,28 gastados a la mañana (Ad 23: $4,21; QuantumRF Black Friday: $0,07 antes de la pausa), 0 resultados; el carrusel y Morpheus8 Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>5-dic-2026:</b> la ventana se movió un día (salió el 4-nov): la CBO bajó de $1.136,12 a $1.112,00 y los resultados se mantienen en 11 (7 clientes potenciales: 5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). Sin cambios de veredicto: el Ad 23 sigue 🟢 con 5 clientes potenciales (9 resultados) y el carrusel Black Friday sigue 🟢 (2 clientes potenciales). El Ad 40 cayó de $123,65 a $104,34 (sigue 🔴, 0 clientes potenciales). El Ad 38 cayó de $4,73 a $4,72 y ahora tiene el clic a $2,36 con CTR 3,23% (sigue 🟡). El Ad 20 quedó en $0,41 sin un solo clic (sigue 🔴). El Ad 34 Video cayó de $1,48 a $1,10 (CTR 3,45%, sigue 🔴). Total de campañas: 49 (eran 48: la campaña apagada que faltaba ayer volvió a aparecer en la lista; no se identificó cuál). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (eran 9: una campaña vieja completada muestra el interruptor encendido otra vez; es la fluctuación conocida del interruptor, no un cambio real). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 5-dic la CBO lleva $2,47 gastados a la mañana (Ad 23: $2,47, 1 resultado y 1 cliente potencial); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>6-dic-2026:</b> la ventana se movió un día (salió el 5-nov): la CBO bajó de $1.112,00 a $1.074,43 y los resultados subieron de 11 a 12: el Ad 23 trajo su 6.º cliente potencial del periodo (10 resultados, 6 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 y el carrusel Black Friday sigue 🟢 (2 clientes potenciales). El Ad 40 cayó de $104,34 a $86,32 (sigue 🔴, 0 clientes potenciales). El Ad 39 cayó de $81,92 a $79,47 y ahora tiene el clic a $2,41 con CTR 3,56% (sigue 🟡). El Ad 38 cayó de $4,72 a $4,56 y ahora tiene el clic a $2,28 con CTR 3,28% (sigue 🟡). El Ad 41 cayó de $5,43 a $1,48: el clic caro salió de la ventana y ahora tiene 1 clic a $1,48 con CTR 4,55% (sigue 🟡). El Ad 33 cayó de $40,60 a $39,37 (clic a $3,28, CTR 3,73%, sigue 🟡). El Ad 20 quedó en $0,41 sin un solo clic (sigue 🔴). El Ad 30 quedó en $1,32 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 6-dic la CBO lleva $11,36 gastados a las 8:21 a. m. (Ad 23: $11,36, 2 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>7-dic-2026:</b> la ventana se movió un día (salió el 6-nov): la CBO SUBIÓ de $1.074,43 a $1.084,42 (+$9,99) porque el 6-dic fue un día fuerte del Ad 23 (+$22,80, 2 clics más, sin resultados nuevos); los resultados se mantienen en 12 (8 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 con 6 clientes potenciales (10 resultados) y el carrusel Black Friday sigue 🟢 (2 clientes potenciales). Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 40 cayó de $86,32 a $76,34 (sigue 🔴, 0 clientes potenciales; ahora 20 clics a $3,82, CTR 2,15%). El Ad 39 cayó de $79,47 a $77,23 y ahora tiene el clic a $2,34 con CTR 3,70% (sigue 🟡). El Ad 38 cayó de $4,56 a $4,04 y ahora tiene el clic a $2,02 con CTR 3,70% (sigue 🟡). El Ad 33 quedó en $39,37 (clic a $3,28, CTR 3,73%, sigue 🟡). El Ad 20 quedó en $0,34 sin un solo clic (sigue 🔴). El Ad 30 quedó en $1,32 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 7-dic la CBO lleva $17,94 gastados a las 8:25 a. m. (Ad 23: $17,94, 7 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>8-dic-2026:</b> la ventana se movió un día (salió el 7-nov): la CBO SUBIÓ de $1.084,42 a $1.104,29 (+$19,87); el Ad 23 subió de $803,56 a $837,47 (+$33,91, 18 clics más) y trajo 1 resultado nuevo que sí es cliente potencial: ahora trae 7 (11 resultados). Los resultados subieron de 12 a 13 (9 clientes potenciales). Sin cambios de veredicto: el Ad 23 sigue 🟢 con 7 clientes potenciales (11 resultados) y el carrusel Black Friday sigue 🟢 (2 clientes potenciales). Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 40 cayó de $76,34 a $67,10 (sigue 🔴, 0 clientes potenciales; ahora 16 clics a $4,19, CTR 1,87% — el clic más caro). El Ad 39 cayó de $77,23 a $73,54 y ahora tiene el clic a $2,30 con CTR 3,70% (sigue 🟡). El Ad 38 quedó en $4,04 (clic a $2,02, CTR 3,70%, sigue 🟡). El Ad 33 quedó en $39,37 (clic a $3,28, CTR 3,73%, sigue 🟡). El Ad 41 cayó de $1,48 a $1,39 (1 clic a $1,39, CTR 4,76%, sigue 🟡). El Ad 20 cayó de $0,34 a $0,21 sin un solo clic (sigue 🔴). El Ad 30 cayó de $1,32 a $0,43 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 8-dic la CBO lleva $6,47 gastados a las 8:22 a. m. (Ad 23: $6,47, 0 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>9-dic-2026:</b> la ventana se movió un día (salió el 8-nov): la CBO BAJÓ de $1.104,29 a $1.081,95 (-$22,34); el Ad 23 subió de $837,47 a $838,70 (+$1,23, pero 14 clics menos y 1 resultado menos: ahora trae 5 clientes potenciales, 10 resultados). Los resultados bajaron de 13 a 12 (7 clientes potenciales: 5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con el desglose de Resultados). Sin cambios de veredicto: el Ad 23 sigue 🟢 con 5 clientes potenciales (10 resultados) y el carrusel Black Friday sigue 🟢 (2 clientes potenciales). Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 40 cayó de $67,10 a $48,89 (sigue 🔴, 0 clientes potenciales; ahora 9 clics a $5,43, CTR 1,32% — el clic más caro). El Ad 39 cayó de $73,54 a $68,38 y ahora tiene el clic a $2,21 con CTR 3,78% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $4,04 (clic a $2,02, CTR 3,70%, sigue 🟡). El Ad 33 quedó en $39,37 (clic a $3,28, CTR 3,73%, sigue 🟡). El Ad 41 cayó de $1,39 a $1,31 (1 clic a $1,31, CTR 5,26%, sigue 🟡). El Ad 20 cayó de $0,21 a $0,09 sin un solo clic (sigue 🔴). El Ad 30 quedó en $0,43 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 9-dic la CBO lleva $4,89 gastados a las 8:22 a. m. (Ad 23: $4,89, 2 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>10-dic-2026:</b> la ventana se movió un día (salió el 9-nov): la CBO BAJÓ de $1.081,95 a $1.063,40 (-$18,55); el Ad 23 bajó de $838,70 a $834,38 (377 clics, 10 resultados, 5 clientes potenciales: sigue 🟢). Los resultados se mantienen en 12 (7 clientes potenciales: 5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con el desglose de Resultados). CAMBIO DE VEREDICTO: el Ad 20 pasó de 🔴 a SIN DATOS — sus $0,09 eran del 9-nov y ese día salió de la ventana; en este periodo no se muestra ni una vez (sigue pausado desde el 12-nov). Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 40 cayó de $48,89 a $38,11 (sigue 🔴, 0 clientes potenciales; ahora 8 clics a $4,76, CTR 1,40% — el clic más caro). El Ad 39 cayó de $68,38 a $65,20 y ahora tiene el clic a $2,17 con CTR 3,80% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $4,04 (clic a $2,02, CTR 3,70%, sigue 🟡). El Ad 33 quedó en $39,37 (clic a $3,28, CTR 3,73%, sigue 🟡). El Ad 41 cayó de $1,31 a $1,22 (1 clic a $1,22, CTR 5,88%, sigue 🟡). El Ad 21 quedó en $2,79 (2 clics a $1,40, CTR 4,55%, sigue 🟡). El Ad 30 cayó de $0,43 a $0,36 sin un solo clic (sigue 🔴). El Ad 34 Video sigue en $1,10 (CTR 3,45%, sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 10-dic la CBO lleva $5,29 gastados a las 8:30 a. m. (Ad 23: $5,29, 3 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>11-dic-2026:</b> la ventana se movió un día (salió el 10-nov): la CBO BAJÓ de $1.063,40 a $1.043,59 (-$19,81); el Ad 23 SUBIÓ de $834,38 a $853,14 (+$18,76, 382 clics, 10 resultados, 5 clientes potenciales: sigue 🟢). Los resultados se mantienen en 12 (7 clientes potenciales: 5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con el desglose de Resultados). Sin cambios de veredicto. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 40 cayó de $38,11 a $25,74 (sigue 🔴, 0 clientes potenciales; ahora solo 3 clics a $8,58, CTR 0,83% — el clic más caro por lejos). El Ad 39 cayó de $65,20 a $57,42 y ahora tiene el clic a $2,05 con CTR 3,94% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $4,04 (clic a $2,02, CTR 3,70%, sigue 🟡). El Ad 33 cayó de $39,37 a $22,34 (clic a $3,19, CTR 3,15%, sigue 🟡). El Ad 41 quedó en $1,22 (1 clic a $1,22, CTR 5,88%, sigue 🟡). El Ad 21 quedó en $2,75 (2 clics a $1,38, CTR 4,65%, sigue 🟡). El Ad 30 cayó de $0,36 a $0,08 sin un solo clic (sigue 🔴). El Ad 34 Video cayó de $1,10 a $0,03 (1 sola vez visto, sin clics, sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 11-dic la CBO lleva $3,14 gastados a las 8:32 a. m. (Ad 23: $3,14, 2 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>12-dic-2026:</b> la ventana se movió un día (salió el 11-nov): la CBO BAJÓ de $1.043,59 a $1.025,56 (-$18,03); el Ad 23 SUBIÓ de $853,14 a $866,59 (+$13,45, 394 clics, 12 resultados, 5 clientes potenciales: sigue 🟢). Los resultados subieron de 12 a 14 (los 2 nuevos son del Ad 23 y no son clientes potenciales); los clientes potenciales se mantienen en 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con el desglose de Resultados). CAMBIO DE VEREDICTO: el Ad 21 pasó de 🟡 a 🔴 — sus 2 clics eran del 11-nov y ese día salió de la ventana; ahora muestra $2,10 sin un solo clic (sigue pausado desde el 18-nov). Sin otros cambios de veredicto. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 40 cayó de $25,74 a $13,61 (sigue 🔴, 0 clientes potenciales; ahora solo 2 clics a $6,81, CTR 1,39% — el clic más caro por lejos). El Ad 39 cayó de $57,42 a $52,14 y ahora tiene el clic a $2,74 con CTR 2,98% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $4,00 (clic a $2,00, CTR 4,00%, sigue 🟡). El Ad 33 cayó de $22,34 a $8,97 (clic a $2,24, CTR 4,76%, sigue 🟡). El Ad 41 quedó en $1,22 (1 clic a $1,22, CTR 5,88%, sigue 🟡). El Ad 30 cayó de $0,08 a $0,07 sin un solo clic (sigue 🔴). El Ad 34 Video quedó en $0,03 (1 sola vez visto, sin clics, sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 12-dic la CBO lleva $1,02 gastados a las 8:20 a. m. (Ad 23: $1,02, 0 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>13-dic-2026:</b> la ventana se movió un día (salió el 12-nov): la CBO BAJÓ de $1.025,56 a $982,97 (-$42,59); el Ad 23 BAJÓ de $866,59 a $849,22 (-$17,37, 395 clics, 12 resultados, 5 clientes potenciales: sigue 🟢). Los resultados se mantienen en 14 y los clientes potenciales en 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). CAMBIOS DE VEREDICTO (todos por la ventana, no por rendimiento — los avisos siguen pausados): el Ad 33 pasó de 🟡 a 🔴 (sus 4 clics eran del 12-nov; ahora $3,99 sin un solo clic); el Ad 40, el Ad 30 y el Ad 34 Video pasaron de 🔴 a SIN DATOS (su gasto residual era del 12-nov y salió de la ventana; ahora $0 sin mostrarse). Sin otros cambios de veredicto. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 39 bajó de $52,14 a $45,95 y ahora tiene el clic a $2,55 con CTR 3,42% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $4,00 (clic a $2,00, CTR 4,00%, sigue 🟡). El Ad 41 quedó en $1,22 (1 clic a $1,22, CTR 5,88%, sigue 🟡). El Ad 21 bajó de $2,10 a $1,76 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. En Ads Manager se ven 5 cambios sin publicar («Revisar y publicar (5)»); no se tocó nada. Hoy 13-dic la CBO lleva $17,09 gastados a las 8:22 a. m. (Ad 23: $17,09, 6 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>14-dic-2026:</b> la ventana se movió un día (salió el 13-nov): la CBO SUBIÓ de $982,97 a $993,77 (+$10,80); el Ad 23 SUBIÓ de $849,22 a $873,57 (+$24,35, 407 clics, 13 resultados, 5 clientes potenciales: sigue 🟢). Los resultados subieron de 14 a 15 (el nuevo es del Ad 23 y no es un cliente potencial); los clientes potenciales se mantienen en 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados con la columna «Clientes potenciales»). CAMBIO DE VEREDICTO: el Ad 41 pasó de 🟡 a 🔴 (su único clic salió de la ventana; ahora $0,61 sin un solo clic, sigue pausado desde el 18-nov). Sin otros cambios de veredicto. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 39 bajó de $45,95 a $34,52 y ahora tiene el clic a $2,66 con CTR 3,35% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $3,94 (clic a $1,97, CTR 4,17%, sigue 🟡). El Ad 33 bajó a $3,52 sin un solo clic (sigue 🔴). El Ad 21 bajó de $1,76 a $0,78 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. En Ads Manager se ven 5 cambios sin publicar («Revisar y publicar (5)»); no se tocó nada. Hoy 14-dic la CBO lleva $0,00 gastados a las 8:18 a. m. (Ad 23: $0,00, sin impresiones); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>15-dic-2026:</b> la ventana se movió un día (salió el 14-nov): la CBO SUBIÓ de $993,77 a $995,30 (+$1,53); el Ad 23 SUBIÓ de $873,57 a $879,96 (+$6,39, 403 clics, 13 resultados, 5 clientes potenciales: sigue 🟢). Los resultados se mantienen en 15 y los clientes potenciales en 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). Sin cambios de veredicto: el Ad 23 y el carrusel Black Friday siguen 🟢; el Ad 41 sigue 🔴. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 39 bajó de $34,52 a $32,15 y ahora tiene el clic a $2,92 con CTR 3,28% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 quedó en $3,94 (clic a $1,97, CTR 4,17%, sigue 🟡). El Ad 33 bajó de $3,52 a $1,11 sin un solo clic (sigue 🔴). El Ad 21 bajó de $0,78 a $0,70 sin un solo clic (sigue 🔴). El Ad 41 quedó en $0,61 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. En Ads Manager se ven 5 cambios sin publicar («Revisar y publicar (5)»); no se tocó nada. Hoy 15-dic la CBO lleva $4,06 gastados a las 8:19 a. m. (Ad 23: $4,06, 20 veces visto, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>16-dic-2026:</b> la ventana se movió un día (salió el 15-nov): la CBO BAJÓ de $995,30 a $989,15 (-$6,15); el Ad 23 SUBIÓ de $879,96 a $884,91 (+$4,95, 407 clics, 13 resultados, 5 clientes potenciales: sigue 🟢). Los resultados se mantienen en 15 y los clientes potenciales en 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). Sin cambios de veredicto: el Ad 23 y el carrusel Black Friday siguen 🟢; el Ad 41 sigue 🔴. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92, Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica). El Ad 39 bajó de $32,15 a $23,19 y ahora tiene el clic a $2,58 con CTR 3,64% (sigue 🟡; su único resultado es una llamada, no un cliente potencial). El Ad 38 bajó de $3,94 a $3,01 (clic a $1,51, CTR 5,00%, sigue 🟡). El Ad 33 bajó de $1,11 a $0,75 sin un solo clic (sigue 🔴). El Ad 21 bajó de $0,70 a $0,08 sin un solo clic (sigue 🔴). El Ad 41 bajó de $0,61 a $0,38 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. En Ads Manager se ven 5 cambios sin publicar («Revisar y publicar (5)»); no se tocó nada. Hoy 16-dic la CBO lleva $12,80 gastados a las 8:21 a. m. (Ad 23: $12,80, 68 veces visto, 3 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>17-dic-2026:</b> la ventana se movió un día (salió el 16-nov): la CBO BAJÓ de $989,15 a $983,28 (-$5,87); el Ad 23 SUBIÓ de $884,91 a $892,38 (+$7,47, 404 clics, 13 resultados, 5 clientes potenciales: sigue 🟢). Los resultados bajaron de 15 a 14 (el que salió era del Ad 39, una llamada, no un cliente potencial); los clientes potenciales se mantienen en 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). CAMBIOS DE VEREDICTO: el Ad 39 pasó de 🟡 a 🔴 (ahora tiene el clic más caro, $4,32, CTR 2,44%, $12,96, 0 resultados, sigue pausado desde el 18-nov) y el Ad 21 pasó de 🔴 a SIN DATOS (su gasto residual salió de la ventana; $0 y sin mostrarse). Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $32,92 (17 clics a $1,94, CTR 4,61%, 2 clientes potenciales, sigue 🟢), Morpheus8 $18,18 (17 clics a $1,07, CTR 8,17%) y QuantumRF $25,73 (8 clics a $3,22, CTR 3,74%), los dos últimos 0 clientes potenciales (🟡, muestra chica; Meta reexpresó los clics de los tres). El Ad 38 bajó de $3,01 a $0,34 (1 clic a $0,34, CTR 10,00%, sigue 🟡). El Ad 33 bajó de $0,75 a $0,49 sin un solo clic (sigue 🔴). El Ad 41 bajó de $0,38 a $0,28 sin un solo clic (sigue 🔴). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Encendidas: 10 (igual que ayer). Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. En Ads Manager se ven 5 cambios sin publicar («Revisar y publicar (5)»); no se tocó nada. Hoy 17-dic la CBO lleva $9,65 gastados a las 8:19 a. m. (Ad 23: $9,65, 77 veces visto, 2 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>18-dic-2026:</b> la ventana se movió un día (salió el 17-nov): la CBO SUBIÓ de $983,28 a $988,04 (+$4,76); el Ad 23 SUBIÓ de $892,38 a $916,20 (+$23,82, 411 clics, 16 resultados, 6 clientes potenciales: trajo 1 cliente potencial nuevo, sigue 🟢). Los resultados subieron de 14 a 17 y los clientes potenciales de 7 a 8 (6 del Ad 23 y 2 del carrusel Black Friday, verificados hoy con la columna «Clientes potenciales»). ⚠️ ALERTA DE ESTADO: la CBO aparece con el interruptor APAGADO y entrega «Desactivado» (encendidas: 9, eran 10) y los 3 conjuntos llevan la etiqueta «Cambios sin publicar» («Revisar y publicar (5)», no se tocó nada); sin embargo hoy 18-dic la CBO ya gastó $6,33 (todo del Ad 23), así que probablemente el apagado es un borrador sin publicar y la campaña sigue entregando en la práctica (no verificado: no se abrió «Revisar y publicar»). CAMBIOS DE VEREDICTO (por la ventana, avisos pausados desde el 18-nov): el Ad 38 pasó de 🟡 a SIN DATOS y el Ad 33 y el Ad 41 pasaron de 🔴 a SIN DATOS (su gasto residual salió de la ventana; $0 y sin mostrarse). El Ad 39 sigue 🔴: bajó de $12,96 a $1,37 y se mostró 15 veces sin un solo clic. Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $26,56 (18 clics a $1,48, CTR 6,38%, 2 clientes potenciales, sigue 🟢), Morpheus8 $18,18 (13 clics a $1,40, CTR 6,25%) y QuantumRF $25,73 (10 clics a $2,57, CTR 4,67%), los dos últimos 0 clientes potenciales (🟡, muestra chica; Meta reexpresó los clics). Total de campañas: 49 (igual que ayer). Warm y Prospecting siguen en $0 con todos sus avisos SIN DATOS. Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 18-dic la CBO lleva $6,33 gastados a las 8:19 a. m. (Ad 23: $6,33, 71 veces visto, 2 clics, 0 resultados); los avisos Black Friday llevan $0 hoy. No se tocó nada.</div>'
    '<div class="rule"><b>19-dic-2026:</b> NOVEDAD: apareció una campaña nueva, «Contour Edit - Aventura Warm Test - Dec 2026», encendida y entregando (es la única que entrega): $10,55 en el rango, 152 veces vista, 121 personas, 1 solo clic a $10,55 (CTR 0,66%) y 0 clientes potenciales (muestra mínima, sin conclusión); hoy 19-dic lleva $7,12 con 101 impresiones a las ~8:20 a. m. Total de campañas: 50 (ayer 49); encendidas 10, apagadas 40. La ventana se movió un día (salió el 18-nov): la CBO BAJÓ de $988,04 a $971,51 (-$16,53) y el Ad 23 bajó de $916,20 a $905,65 (404 clics, 15 resultados, 5 clientes potenciales, sigue 🟢). Los resultados bajaron de 17 a 16 y los clientes potenciales de 8 a 7 (5 del Ad 23 y 2 del carrusel Black Friday, verificados hoy). ⚠️ ESTADO CBO: sigue con el interruptor APAGADO, entrega «Desactivado» y 5 cambios sin publicar (no se abrió «Revisar y publicar» ni se tocó nada), y hoy lleva $0,00 sin impresiones a las ~8:20 a. m. (ayer a esa hora llevaba $6,33): hoy no está entregando en la práctica. CAMBIOS DE VEREDICTO: el Ad 39 pasó de 🔴 a SIN DATOS (su gasto residual salió de la ventana; $0 y sin mostrarse, pausado desde el 18-nov) y el Morpheus8 Black Friday pasó de 🟡 a 🔴 (ahora tiene el clic más caro de la CBO, $4,55, CTR 1,92%, 4 clics y 0 clientes potenciales; Meta reexpresó los clics). Los tres avisos Black Friday siguen pausados desde el 4-dic: carrusel $21,95 (21 clics a $1,05, CTR 10,34%, 2 clientes potenciales, sigue 🟢), Morpheus8 $18,18 y QuantumRF $25,73 (8 clics a $3,22, CTR 3,74%, sigue 🟡). Warm y Prospecting siguen en $0. Sin reactivación: no existe ninguna campaña «Morpheus8 - 12 Nov Offer» y «Instagram Post: Morpheus8 (Get Offer)» sigue apagada en $0. Hoy 19-dic la CBO y el Ad 23 llevan $0,00 y los avisos Black Friday $0,00. No se tocó nada.</div>')
    # --- Contour Edit (nueva, la que entrega)
    out.append('<h3 class="sub">Campaña nueva que está entregando: «Contour Edit - Aventura Warm Test - Dec 2026»</h3>')
    out.append(
        '<div class="sumbox">Encendida y entregando (la única de las 50) · Presupuesto por conjunto (no compartido) · Gastó <b>$10,55</b> en el rango · Se mostró <b>152 veces</b> · La vieron <b>121 personas</b> distintas · '
        'Cada persona la vio <b>~1,26 veces</b> · <b>1 clic</b> a <b>$10,55</b> (CTR 0,66%) · Cada 1.000 veces que se mostró costó <b>$69,41</b> · <b>0 resultados (0 clientes potenciales)</b>.'
        '<p style="margin-top:10px">Es una prueba nueva (vista por primera vez el 19-dic) y la muestra es mínima: todavía no se puede sacar una conclusión, pero el único clic costó $10,55. Hoy 19-dic lleva $7,12 con 101 impresiones. El detalle por aviso de esta campaña no se leyó hoy.</p></div>')
    # --- CBO (apagada en la vista)
    out.append('<h3 class="sub">Campaña principal, apagada en la vista: «Vallure - Prospecting + Retargeting - Website | CBO»</h3>')
    out.append(
        '<div class="sumbox">Interruptor apagado en la vista de Ads Manager, con 5 cambios sin publicar, y hoy lleva $0 (ayer a esta hora llevaba $6,33): hoy no está entregando · <b>$33 por día</b> · Gastó <b>$971,51</b> · Se mostró <b>9.007 veces</b> · La vieron <b>1.621 personas</b> distintas · '
        'Cada persona la vio <b>~5,56 veces</b> · <b>437 clics</b> · Cada 1.000 veces que se mostró costó <b>$107,86</b> · <b>16 resultados (7 clientes potenciales)</b> · Cada cliente potencial costó <b>$138,79</b>.'
        '<p style="margin-top:10px">Por público: <b>Cold Men 25+:</b> $0 · 0 veces · 0 clientes potenciales · '
        '<b>Warm+Retargeting:</b> $971,51 · 9.007 veces · 16 resultados (7 clientes potenciales) · '
        '<b>Cold Website:</b> $0 · 0 veces · 0 resultados.</p>'
        '<p style="margin-top:6px">De sus 13 avisos: <b>2 van bien, 1 regular, 1 va mal, 9 sin datos</b>.</p></div>')
    out.append('<div class="grid">%s</div>' % "\n".join(_ad_card(a) for a in cbo["avisos"]))
    out.append('<h3 class="sub">Avisos pausados de la CBO que gastaron algo en el periodo</h3>')
    out.append('<p class="intro">Ya están pausados; gastaron esto antes de apagarse. No hace falta hacer nada con ellos.</p>')
    rows = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
        esc(p["ad"]), _th(p["seen"]), p["clicks"], _money(p["spend"])) for p in cbo["pausados_con_gasto"])
    out.append('<table class="minitable"><tr><th>Aviso</th><th>Veces que se mostró</th><th>Clics</th><th>Gasto</th></tr>%s</table>' % rows)
    out.append('<p class="intro">Pausados y sin gasto en el periodo (no tienen tarjeta porque no se mostraron ni gastaron nada): %s.</p>' % esc(", ".join(cbo["pausados_sin_gasto"])))
    # --- Warm (apagada)
    out.append('<h3 class="sub">Campaña apagada: «Vallure - Warm + Retargeting - Website»</h3>')
    out.append(
        '<div class="sumbox">Apagada · Presupuesto por conjunto (no compartido) · desde el 14-ago-2026 · Gastó <b>$0</b> · No se mostró ni una vez en esta ventana · '
        '<b>0 clientes potenciales en esta ventana</b> (su actividad era del 19-oct, fuera de los 30 días).'
        '<p style="margin-top:6px">De sus 10 avisos: <b>0 van bien, 0 regular, 0 van mal, 10 sin datos</b>.</p></div>')
    out.append('<div class="grid">%s</div>' % "\n".join(_ad_card(a) for a in warm["avisos"]))
    # --- Prospecting (apagada, con gasto)
    out.append('<h3 class="sub">Campaña apagada con gasto: «Vallure - Prospecting - Website»</h3>')
    out.append(
        '<div class="sumbox">Apagada · Gastó <b>$0</b> en el periodo · No se mostró ni una vez. En esta ventana trajo <b>0 clientes potenciales</b>: su único cliente potencial, el Ad 30 (QuantumRF «Help Your Skin Keep Up», $90,09), era del 15-oct, día que quedó fuera de los 30 días.</div>')
    # --- Recomendaciones
    out.append('<h3 class="sub">Qué hay que mejorar (recomendaciones reales)</h3>')
    out.append(
        '<div class="pend"><ol style="margin:0;padding-left:22px;line-height:1.8;font-size:15px">'
        '<li><b>El Ad 23 sigue siendo el que más convierte (5 clientes potenciales, 15 resultados) y ahora el carrusel Black Friday también trae clientes potenciales (2): cuidarlos, hacer variantes, darles más presupuesto.</b> El Ad 20 de la Warm traía 1 ($0,51), pero era del 18-oct y ese día quedó fuera de la ventana de 30 días. El Ad 30 de Prospecting traía 1, pero era del 15-oct y ese día quedó fuera de la ventana de 30 días: en este periodo no muestra ninguno. Antes de apagar nada, hay que tener 2–3 variantes del Ad 23 listas.</li>'
        '<li><b>Los avisos con clics pero sin clientes potenciales (el QuantumRF Black Friday) apuntan a la página de destino, no a la imagen.</b> La gente hace clic y después no deja sus datos: hay que revisar la página de ofertas y qué pasa después del clic (¿el formulario es largo? ¿pide demasiados datos? ¿carga lento en el celular?).</li>'
        '<li><b>Nadie sabe si los 7 clientes potenciales se hicieron clientes de verdad.</b> Preguntar en cada consulta cómo llegaron («¿nos viste en Instagram/Facebook?») y anotarlo: sin eso no se sabe si los $982,06 volvieron.</li>'
        '<li><b>El público de hombres no convierte ($0 en esta ventana; su gasto era del 12-nov y salió del rango).</b> Pausar el conjunto Cold Men 25+ o cambiar la oferta para hombres.</li>'
        '<li><b>Solo la nueva «Contour Edit» está entregando anuncios</b> ($10,55 en el rango, 1 clic a $10,55, 0 clientes potenciales; hoy $7,12): vigilarla unos días antes de concluir, la muestra es mínima. La CBO, que es la que trae los clientes potenciales, hoy no gastó nada.</li>'
        '<li><b>El video no se mostró ni una vez en la CBO en esta ventana ($0, sin un solo clic); en la Warm tampoco se mostró ni una vez en esta ventana</b> (en la anterior tenía CTR 16,67% con solo 12 vistas). Probar el video de la Warm en la CBO antes de concluir que el video no funciona.</li>'
        '<li><b>⚠️ Revisar los 5 cambios sin publicar antes de publicar nada:</b> la CBO aparece con el interruptor apagado en la vista y hoy lleva $0 (ayer a esta hora llevaba $6,33). Si ese apagado queda publicado, se detiene la campaña que trae los clientes potenciales.</li>'
        '<li><b>El Ad 39 pasó a SIN DATOS</b> (su gasto residual salió de la ventana; sigue pausado desde el 18-nov). No volver a encenderlo sin revisar antes la página de destino: la gente hacía clic y no dejaba sus datos.</li>'
        '<li><b>Black Friday: el carrusel ya trajo clientes potenciales</b> ($21,95 en esta ventana, 21 clics, 2 clientes potenciales) y es el segundo aviso que convierte. <b>Daniel pausó los tres avisos Black Friday el 4-dic a las 6:29–6:30 a. m.</b> (Gold Friday terminó el 30-nov): ya no gastan. Precios: Morpheus8 $1.500 confirmado el 16-nov; láser $999 y QuantumRF $2.500/$3.000 a confirmar por Rosanna.</li>'
        '<li><b>Frecuencia 5,56: la gente ve los avisos ~6 veces en 30 días.</b> Vigilar fatiga y refrescar la creatividad cuando la misma gente vea los mismos avisos muchas veces.</li>'
        '</ol></div>')
    # --- Glosario + fuente
    out.append('<h3 class="sub">Qué significa cada palabra</h3>')
    out.append(
        '<div class="glos"><b>Impresiones</b> = veces que se mostró el aviso. · '
        '<b>Alcance</b> = personas distintas que lo vieron. · '
        '<b>Clic</b> = alguien tocó el aviso. · '
        '<b>CTR</b> = de cada 100 veces que se mostró, cuántas veces hicieron clic. · '
        '<b>CPC</b> = lo que costó cada clic. · '
        '<b>Cliente potencial</b> = alguien que dejó sus datos (en Ads Manager se llama «lead»).</div>')
    out.append('<p class="intro" style="margin-top:18px">Datos leídos en Ads Manager el 19-dic-2026. Próxima actualización: diaria.</p>')
    return "\n".join(out)


def vallure_rows():
    """Tarjetas del contenido de Vallure: 10 anuncios + 49 posts orgánicos.

    Cada tarjeta lleva su visual embebido (captura de la página original,
    1a página del PDF, 900 px, en assets/vallure/ — vía IMGS), su texto
    (titular del anuncio o caption completo del post), su link al original
    (Biblioteca de Anuncios / Instagram) y los botones de aprobar + vista
    previa + feedback de siempre. Como la Vista previa clona la tarjeta,
    el visual se ve también en el preview.
    """
    out = []
    for i, a in enumerate(VALLURE_ADS, 1):
        key = "vallure-ad-%02d" % i
        thumbs = ('<div class="thumbs one">%s</div>' % "".join(
            '<img src="assets/%s" alt="Captura del anuncio de Vallure">' % f for f in IMGS[key])) if key in IMGS else ""
        piece = "el anuncio de Vallure: %s" % a["t"]
        msg = "Hola Daniel, apruebo " + piece
        out.append(
            '<article class="card"><span class="badge gold">Anuncio Meta Ads</span>'
            '<h3>%s</h3><p>Creado %s · en la Biblioteca de Anuncios de Meta.</p>'
            '<p>El texto completo y el visual del anuncio se ven en el link de abajo.</p>'
            '<p><a href="%s" target="_blank" rel="noopener">Ver el anuncio en la Biblioteca de Anuncios ↗</a></p>%s'
            '<div class="approve"><a href="%s" target="_blank" rel="noopener">Aprobar por WhatsApp</a></div>%s%s</article>' % (
                esc(a["t"]), esc(a["created"]), esc(a["url"]), thumbs, wa(msg), pv_btn(), fb(piece)))
    for i, p in enumerate(VALLURE_POSTS, 1):
        key = "vallure-org-%02d" % i
        thumbs = ('<div class="thumbs one">%s</div>' % "".join(
            '<img src="assets/%s" alt="Captura del post de Vallure">' % f for f in IMGS[key])) if key in IMGS else ""
        piece = "el post orgánico del %s: %s" % (p["date"], p["cap"][:60])
        msg = "Hola Daniel, apruebo " + piece
        cap_html = esc(p["cap"]).replace("\n", "<br>")
        likes = p["likes"] if p["likes"] is not None else "—"
        coms = p["comments"] if p["comments"] is not None else "—"
        out.append(
            '<article class="card"><span class="badge gray">Post orgánico · IG</span>'
            '<h3>%s · %s</h3><div class="cap">%s</div>'
            '<p class="vig">%s likes · %s comentarios</p>'
            '<p><a href="%s" target="_blank" rel="noopener">Ver la publicación en Instagram ↗</a></p>%s'
            '<div class="approve"><a href="%s" target="_blank" rel="noopener">Aprobar por WhatsApp</a></div>%s%s</article>' % (
                esc(p["date"]), esc(p["type"]), cap_html, likes, coms, esc(p["url"]), thumbs, wa(msg), pv_btn(), fb(piece)))
    return "\n".join(out)

TPL = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Med Aesthetics Miami — Portal del cliente · MuViProject</title>
<style>__CSS__</style>
</head>
<body>

<div id="gate">
  <div class="gate-card">
    <div class="brand" style="color:#e3b533;font-size:15px;letter-spacing:2px">MED AESTHETICS MIAMI</div>
    <h1>Portal del cliente</h1>
    <div class="sub">MuViProject · Contenido en revisión — nada se publica sin la aprobación de Rosanna</div>
    <p style="margin:0 0 18px;font-size:16px">Para entrar, usá tu email: te mandamos un enlace y listo, sin contraseña.</p>
    <a class="btn" href="aprobaciones.html" style="display:block;font-size:17px">Entrar con mi email</a>
    <div class="gate-note">Acceso para Rosanna y el equipo de Med Aesthetics Miami.<br>¿Problemas para entrar? Escribinos por WhatsApp al (845) 699-6606.</div>
  </div>
</div>
<script>
(function(){
  // Cortina visual: se oculta si este navegador ya inició sesión en el
  // portal (Supabase Auth). El contenido de estas páginas es estático y
  // público en GitHub Pages; lo que sí queda protegido por login y Row
  // Level Security son las piezas, estados, comentarios e imágenes de
  // aprobaciones.html.
  var gate = document.getElementById('gate');
  var conSesion = false;
  try { conSesion = !!localStorage.getItem('sb-ygxmoxkclhdakqlqonlc-auth-token'); } catch(e){}
  if (conSesion || location.pathname.indexOf('aprobaciones.html') !== -1) gate.classList.add('hidden');
})();
</script>

<div class="topbar"><div class="wrap"><span>Med Aesthetics Miami · Portal del cliente — MuViProject</span><span><a href="aprobaciones.html#salir">Salir</a></span></div></div>
__NAV__

<!-- PAGE:INICIO-START -->
<header class="hero">
  <div class="hero-media"><img src="assets/hero.png" alt="" onerror="this.remove()"></div>
  <div class="wrap hero-inner">
    <div class="hero-eyebrow">Med Aesthetics Miami · Coral Gables · Aventura · Lauderdale-By-The-Sea</div>
    <h1 class="brand">Look and Feel Your Best.<br>Believe in you! Embrace your beauty.</h1>
    <p class="lede">Todo el contenido de noviembre y diciembre en un solo lugar: calendario de publicaciones, guiones de reels y piezas gráficas. Cada pieza está en borrador y se publica solo con la aprobación de Rosanna.</p>
    <div class="hero-cta">
      <a class="btn" href="index.html">Ver calendario de noviembre</a>
      <a class="btn" href="calendario-diciembre.html">Ver calendario de diciembre</a>
      <a class="btn btn-ghost" href="tel:+13053567402">Call (305) 356-7402</a>
    </div>
    <div class="seals">
      <span class="seal">Top 10% Morpheus8 Provider (InMode)</span>
      <span class="seal">3 sedes en el sur de Florida</span>
      <span class="seal">Planes personalizados para mujeres y hombres</span>
      <span class="seal">Planes de pago para calificados</span>
    </div>
  </div>
</header>

<section><div class="wrap">
  <h2>Por qué Med Aesthetics Miami</h2>
  <div class="why">
    <div><b>01</b><h3>Top-rated experts</h3><p>Equipo médico y estético con la credencial Top 10% Morpheus8 tres años seguidos.</p></div>
    <div><b>02</b><h3>Luxury, personalized experience</h3><p>Planes a medida, nunca un molde único: cada tratamiento se arma alrededor de cada paciente.</p></div>
    <div><b>03</b><h3>Cutting-edge treatments</h3><p>Morpheus8, QuantumRF, Sculptra, PRP, HydraFacial y láser de última generación.</p></div>
  </div>
</div></section>
<!-- PAGE:INICIO-END -->
<!-- PAGE:CAL-START -->
<section id="calendario" style="background:#fff"><div class="wrap">
  <h2>Calendario · 10 al 30 de noviembre de 2026</h2>
  <div class="rule"><b>Regla de publicación:</b> cada pieza se adapta y se publica en <b>todas las plataformas que aceptan su formato</b> — los reels como Reels y Shorts, los carruseles como carrusel de fotos, las estáticas como foto o publicación de Comunidad. Nada queda en una sola red pudiendo ir a más.</div>
  <p class="intro">21 días, día por día. Todas las piezas salen en <span class="net net-ig">IG</span> <span class="net net-fb">FB</span> <span class="net net-tt">TK</span> <span class="net net-yt">YT</span>, adaptadas a cada formato (ver la nota «Adaptación» en cada tarjeta). Todas las piezas están en estado <b>Borrador</b>. Los posts del 2, 4 y 7-nov nunca salieron y quedan a decidir: recuperar o seguir desde el 10-nov.</p>
  <div class="cal">__CALENDAR__</div>
</div></section>

<!-- PAGE:CAL-END -->
<!-- PAGE:CALDIC-START -->
<section id="calendario-dic" style="background:#fff"><div class="wrap">
  <h2>Calendario · Diciembre 2026</h2>
  <div class="rule"><b>Regla de publicación:</b> cada pieza se adapta y se publica en <b>todas las plataformas que aceptan su formato</b> — los reels como Reels y Shorts, los carruseles como carrusel de fotos, las estáticas como foto o publicación de Comunidad. Nada queda en una sola red pudiendo ir a más.</div>
  <p class="intro">31 días, día por día: 14 videos principales, 8 Spark Reels y 9 carruseles. Todas las piezas salen en <span class="net net-ig">IG</span> <span class="net net-fb">FB</span> <span class="net net-tt">TK</span> <span class="net net-yt">YT</span>, adaptadas a cada formato (ver la nota «Adaptación» en cada tarjeta). Todas las piezas están en estado <b>Borrador</b>. Ojo: 8 videos dependen de la jornada de filmación de esta semana con Rosanna; las piezas del 19 y 29-dic no se publican hasta identificar el tratamiento filmado; y los antes/después del 9 y 16-dic necesitan el consentimiento de las pacientes.</p>
  <div class="cal">__CALENDAR_DIC__</div>
</div></section>

<!-- PAGE:CALDIC-END -->
<!-- PAGE:CARRUSELES-START -->
<section id="carruseles-dic" style="background:#fff"><div class="wrap">
  <h2>Carousels · December 2026 — drafts for your approval</h2>
  <p class="intro">Hi Rosanna! These are the <b>9 December carousels, in draft</b>, for you to approve the <b>words</b> (the copy) while we finish the photos. The grey boxes that say <b>PHOTO</b> are placeholders — the real photos are still being prepared. <b>3 are ready</b> (Dec 2 — already past its date, Dec 27, Dec 30), <b>4 are drafts</b> waiting for your answers (Dec 6, 13, 20, 23) and <b>2 are blocked</b> (Dec 9 and 16) until we have the before/after order and the patient's written consent. <b>Nothing here is published</b> — everything goes live only with your OK and Daniel's.</p>
  <div class="rule"><b>How to review:</b> read the slides and the caption under each carousel. If something is wrong or missing, write it in the <b>note box</b> under that carousel — your note stays saved on this device, even if you close the page. Then tap <b>“Send note by WhatsApp”</b> and it will reach Daniel. For the 3 ready ones, you can also tap <b>“Approve this carousel by WhatsApp”</b>.</div>
  <div class="rule"><b>One question for all 9 (Q0):</b> our brand guide says the tagline is <b>“Believe in you! Embrace your beauty.”</b> and the website says <b>“Believe in You and Embrace Yourself.”</b> Which exact wording do you want on the closing slide of every carousel? Please tell us in any note box below.</div>
  <div class="cal">__CARRUSELES__</div>
</div></section>

<!-- PAGE:CARRUSELES-END -->
<!-- PAGE:VALLURE-START -->
<section style="background:#fff"><div class="wrap">
  <h2>Contenido de Vallure — para aprobar</h2>
  <p class="intro">Todo lo que hizo Vallure Agency y está publicado o corriendo: <b>10 anuncios de Meta Ads</b> (lo visible en la Biblioteca de Anuncios) y <b>49 posteos orgánicos de Instagram</b> (29-may a 29-oct-2026, el último post fue el 29-oct). Cada tarjeta muestra su visual (captura de la página original) y el link al original, y los botones de siempre: aprobar por WhatsApp, Vista previa y enviar comentario. <b>Ojo:</b> los visuales son capturas de página, no los archivos originales: en los carruseles se ve solo la 1ª lámina y en los reels un fotograma; 3 reels (22-oct, 23-sep y 27-jun) salieron con el fotograma en negro porque el video no cargó en la captura — se ven abriendo el link de la tarjeta. Si un anuncio o post no te gusta, pedí el cambio en esa misma tarjeta.</p>
  <div class="grid">__VALLURE__</div>
</div></section>

<!-- PAGE:VALLURE-END -->
<!-- PAGE:ANUNCIOS-START -->
<section style="background:#fff"><div class="wrap">
  <h2>Anuncios en simple</h2>
  <p class="intro">Los anuncios de Meta Ads explicados en palabras simples, para decidir sin saber de anuncios: qué aviso va bien, cuál va mal y qué hacer con cada uno. Los números son reales, leídos en Ads Manager, y se actualizan una vez por día.</p>
  __ANUNCIOS__
</div></section>

<!-- PAGE:ANUNCIOS-END -->
<!-- PAGE:ANALITICA-START -->
<section style="background:#fff"><div class="wrap">
  <h2>Analítica web: qué pasa en medaestheticsmiami.com</h2>
  <p class="intro">Los números reales de la web, leídos en Google Analytics el 14-nov-2026 (datos hasta el 13-nov). En palabras simples: cuánta gente entra, de dónde viene y qué hace. La web está recibiendo datos sin problema.</p>

  <div class="sumbox"><div class="big">En los últimos 90 días entraron 13.068 personas y se registraron 3.623 acciones de reserva o contacto en la web.</div>
  <p style="margin-top:10px">La mayoría de esas acciones son reservas iniciadas en las páginas de citas. Ojo: son acciones en la web, no citas confirmadas en la clínica. Y la última semana viene en baja: menos visitas y menos reservas que la semana anterior.</p></div>

  <h3 class="sub">Los números, en dos ventanas</h3>
  <table class="minitable"><tr><th></th><th>Últimos 90 días (16-ago al 13-nov)</th><th>Últimos 30 días (15-oct al 13-nov)</th></tr>
  <tr><td><b>Personas que entraron</b></td><td>13.068</td><td>4.841</td></tr>
  <tr><td><b>Visitas (sesiones)</b></td><td>14.831</td><td>5.414</td></tr>
  <tr><td><b>Páginas vistas</b></td><td>23.001</td><td>7.874</td></tr>
  <tr><td><b>Acciones de reserva o contacto</b></td><td>3.623</td><td>1.295</td></tr>
  <tr><td><b>Tiempo medio por visita</b></td><td>1 min 40 s</td><td>1 min 22 s</td></tr>
  </table>
  <p>Últimos 7 días (cifras redondeadas por Google): visitas en baja, −25% frente a la semana anterior, y acciones de reserva −41%.</p>

  <h3 class="sub">¿De dónde viene la gente? (90 días)</h3>
  <table class="minitable"><tr><th>Fuente</th><th>Visitas</th><th>Qué tan bien responde</th></tr>
  <tr><td><b>Directo</b> (escriben la dirección o la tienen guardada)</td><td>7.098 (48%)</td><td>Bajo: se queda 8 segundos en promedio</td></tr>
  <tr><td><b>Búsqueda en Google (orgánica)</b></td><td>4.305 (29%)</td><td><b>La mejor:</b> se queda 50 segundos y genera la mayor cantidad de reservas (1.348)</td></tr>
  <tr><td><b>Google Ads (pago por búsqueda)</b></td><td>1.498 (10%)</td><td>Buena: 38 segundos, 694 reservas</td></tr>
  <tr><td><b>Redes sociales pagas</b></td><td>971 (7%)</td><td>Bajo: 14 segundos, 66 reservas</td></tr>
  <tr><td><b>Redes sociales orgánicas</b></td><td>282 (2%)</td><td>22 reservas</td></tr>
  </table>
  <p>La búsqueda en Google es la que trae la gente que más se queda y más reserva. El tráfico directo es el más grande en número pero el que menos se queda.</p>

  <h3 class="sub">Las 5 páginas más vistas (90 días)</h3>
  <table class="minitable"><tr><th>Página</th><th>Vistas</th></tr>
  <tr><td><b>Inicio</b> (medaestheticsmiami.com)</td><td>5.990</td></tr>
  <tr><td><b>Ofertas</b> (/offer/)</td><td>1.199</td></tr>
  <tr><td><b>Citas</b> (/appointments/)</td><td>821</td></tr>
  <tr><td><b>Citas Coral Gables</b></td><td>658</td></tr>
  <tr><td><b>Contacto</b> (/contact/)</td><td>608</td></tr>
  </table>
  <p>Las páginas de citas concentran las reservas: más de la mitad de las acciones (53,6%) ocurren en /appointments/.</p>

  <h3 class="sub">Qué no dice este informe</h3>
  <p>Google Analytics no tiene cargados los datos de «clientes potenciales» (leads): ese informe está en cero porque no está configurado, no porque no haya contactos. Las 3.623 acciones son el dato real que tenemos de reservas y contactos iniciados en la web. Tampoco dice cuántas de esas reservas se concretaron en citas en la clínica: eso solo se cruza con la agenda de cada sede.</p>
  <p><i>Fuente: Google Analytics 4, propiedad Med Aesthetics Miami (G-YNXV7N67NZ). Lectura del 14-nov-2026, solo lectura, sin cambiar nada.</i></p>
</div></section>

<!-- PAGE:ANALITICA-END -->
<!-- PAGE:COMPETENCIA-START -->
<section style="background:#fff"><div class="wrap">
  <h2>Competencia: en qué nivel estamos</h2>
  <p class="intro">La competencia medida en Instagram: primero Miami (semana 26-oct al 1-nov-2026) y después todo Estados Unidos (top 10 por interacción, 10-nov-2026). La idea no es mirar seguidores: es mirar quién logra que la gente responda. La advertencia de abajo dice qué números son de verdad y cuáles son estimados.</p>

  <div class="sumbox"><div class="big">En Miami, Med tiene el mejor engagement de las cuentas comparables: 0,115%. Pero es MUY bajo: todas están por debajo de 0,12%.</div>
  <p style="margin-top:10px">Y ojo: Med lo es con <b>1 solo post</b> en la semana (carrusel educativo del 29-oct: 11 likes, 0 comentarios). Primero por muestra mínima, no por fortaleza. <b>La brecha no es calidad por post: es cadencia (1 post por semana), idioma (Med publica 100% en inglés, en Miami) y formato (sin gancho repetible).</b> Eso es lo que hay que mejorar.</p></div>

  <h3 class="sub">Miami · semana 26-oct al 1-nov-2026</h3>
  <table class="minitable"><tr><th>Cuenta</th><th>Seguidores</th><th>Posts en la semana</th><th>Interacción</th></tr>
  <tr><td><b><a href="https://www.instagram.com/medaestheticsmiami/" target="_blank">@medaestheticsmiami</a> (Med)</b></td><td>9.564</td><td>1</td><td><b>0,115%</b></td></tr>
  <tr><td><a href="https://www.instagram.com/nofiltermiami/" target="_blank">@nofiltermiami</a></td><td>23.868</td><td>3</td><td>0,092% (ventana 5–11 oct)</td></tr>
  <tr><td><a href="https://www.instagram.com/viomedspa.aventura/" target="_blank">@viomedspa.aventura</a></td><td>4.265</td><td>1</td><td>0,070%</td></tr>
  <tr><td><a href="https://www.instagram.com/monaco.medspa/" target="_blank">@monaco.medspa</a></td><td>28.446</td><td>8</td><td>0,036%</td></tr>
  <tr><td><a href="https://www.instagram.com/skinneymedspa/" target="_blank">@skinneymedspa</a></td><td>57.488</td><td>6</td><td>no calculable (sin likes)</td></tr></table>
  <p class="intro">No Filter no publicó nada esa semana (se usó la semana 5–11 oct). LUX estrenó cuenta nueva con 7,65%, pero sobre 340 seguidores: no comparable. Las cuentas con más nombre en Miami son <a href="https://www.instagram.com/monaco.medspa/" target="_blank">Monaco</a>, <a href="https://www.instagram.com/luxmedspabrickell/" target="_blank">LUX</a>, <a href="https://www.instagram.com/skinneymedspa/" target="_blank">SKINNEY</a>, <a href="https://www.instagram.com/nofiltermiami/" target="_blank">No Filter</a> y Beauty Fix (las dos últimas, nombradas por Rosanna), <a href="https://www.instagram.com/viomedspa.aventura/" target="_blank">VIO</a>, <a href="https://www.instagram.com/hochsteinmedspa/" target="_blank">Hochstein</a>, Miami Skin Spa, Plénitude y SkinSpirit.</p>

  <div class="sumbox" style="border-color:#a12020;background:#fde8e8"><div class="big" style="color:#a12020">⚠️ Advertencia honesta: solo 2 de las 10 tienen la mediana medida de verdad.</div>
  <p style="margin-top:10px"><b><a href="https://www.instagram.com/skinologymedspa/" target="_blank">@skinologymedspa</a> (0,498%) y <a href="https://www.instagram.com/theprivatesuitela/" target="_blank">@theprivatesuitela</a> (0,209%)</b> son medición directa con instagram-cli. Las otras 8 son <b>ESTIMADOS de Flinque</b> (promedios de snapshots viejos, de abr-2025 a may-2026): la medición directa se cortó por el límite de ritmo de Instagram. <b>Hay que volver a medirlas antes de afirmar esos números como definitivos.</b> Cuando se re-mida, el orden puede cambiar — sobre todo entre los puestos 1–6, donde los promedios están inflados por likes sin comentarios.</p></div>

  <h3 class="sub">Top 10 nacional por interacción (10-nov-2026)</h3>
  <p class="intro">Ordenado por interacción mediana por post — (likes + comentarios) / seguidores — no por seguidores. Cuentas vivas, mínimo 4–5 posts, EE.UU. + Miami. La vara era estar por encima de Med (0,115%).</p>
  <table class="minitable"><tr><th>#</th><th>Cuenta</th><th>Seguidores</th><th>Interacción</th><th>Dato</th></tr>
  <tr><td>1</td><td><a href="https://www.instagram.com/skinconserv/" target="_blank">@skinconserv</a> (Grapevine TX)</td><td>16.598</td><td><b>3,35%</b></td><td>estimado*</td></tr>
  <tr><td>2</td><td><a href="https://www.instagram.com/kbeautylab808/" target="_blank">@kbeautylab808</a> (Hawái/Seattle)</td><td>62.743</td><td><b>3,11%</b></td><td>estimado*</td></tr>
  <tr><td>3</td><td><a href="https://www.instagram.com/beautybeyondaesthetics1/" target="_blank">@beautybeyondaesthetics1</a> (Lakeland FL)</td><td>48.907</td><td><b>2,34%</b></td><td>estimado*</td></tr>
  <tr><td>4</td><td><a href="https://www.instagram.com/skinholics.miami/" target="_blank">@skinholics.miami</a> (Doral, Miami)</td><td>21.270</td><td><b>2,14%</b></td><td>estimado*</td></tr>
  <tr><td>5</td><td><a href="https://www.instagram.com/kumimedspa/" target="_blank">@kumimedspa</a> (Houston TX)</td><td>10.884</td><td><b>1,55%</b></td><td>estimado*</td></tr>
  <tr><td>6</td><td><a href="https://www.instagram.com/beautybybel.rn/" target="_blank">@beautybybel.rn</a> (Bay Area CA)</td><td>9.548</td><td><b>1,47%</b></td><td>estimado*</td></tr>
  <tr><td>7</td><td><a href="https://www.instagram.com/skinologymedspa/" target="_blank">@skinologymedspa</a> (NYC/LA/Miami/Dallas/Atlanta)</td><td>101.683</td><td><b>0,498%</b></td><td><b>medido ✓</b></td></tr>
  <tr><td>8</td><td><a href="https://www.instagram.com/skinelixerspa_miami/" target="_blank">@skinelixerspa_miami</a> (Miami)</td><td>13.785</td><td><b>0,49%</b></td><td>estimado*</td></tr>
  <tr><td>9</td><td><a href="https://www.instagram.com/theprivatesuitela/" target="_blank">@theprivatesuitela</a> (LA)</td><td>152.893</td><td><b>0,209%</b></td><td><b>medido ✓</b></td></tr>
  <tr><td>10</td><td><a href="https://www.instagram.com/bleuspany/" target="_blank">@bleuspany</a> (Nueva York)</td><td>136.244</td><td><b>0,16%</b></td><td>estimado* limítrofe</td></tr></table>
  <p class="intro">* = estimado (promedio Flinque, snapshot viejo) · ✓ = medido de verdad (mediana con instagram-cli). Med: 0,115% — por debajo de las 10 de esta lista.</p>

  <h3 class="sub">Qué significa cada palabra</h3>
  <div class="glos"><b>Interacción mediana por post</b> = (likes + comentarios) / seguidores, la del post del medio, no el promedio (el promedio lo infla un viral). · <b>* = estimado:</b> promedio de Flinque, snapshot viejo. · <b>✓ = medido de verdad:</b> mediana con instagram-cli. · <b>Cadencia</b> = cuántos posts por semana. · <b>DM keyword</b> = la gente escribe una palabra por mensaje directo ("MORPHEUS", "CUELLO") y eso abre la conversación para reservar.</div>
  <p class="intro" style="margin-top:18px">Datos del 10-nov-2026. Nivel A: instagram-cli (cuenta musadaniel), solo lectura, perfiles públicos. Nivel B: Flinque, fichas públicas. Próximo paso: re-medición con CLI para confirmar los puestos 1–6, 8 y 10.</p>

  <h3 class="sub">Actualización semanal</h3>
  <p class="intro">Este análisis se actualiza <b>una vez por semana</b>: cada semana se vuelven a medir estas cuentas desde sus perfiles públicos de Instagram — interacción mediana por post, es decir, (likes + comentarios) / seguidores del post del medio, no el promedio — y con eso se actualizan el ranking y la fecha de última actualización. <b>Última medición: 10-nov-2026.</b></p>
</div></section>
<!-- PAGE:COMPETENCIA-END -->
<!-- PAGE:POLLS-START -->
<section><div class="wrap">
  <h2>Encuestas compañeras · propuestas (sin programar)</h2>
  <p class="intro">Estas encuestas NO están en el calendario: son ideas para acompañar una pieza, y Daniel elige cuáles hacer. Cada una iría en IG Stories (sticker de encuesta) y en YT Comunidad (encuesta). En FB no hay encuesta nativa en el feed de la Página: iría como Story con sticker (si la Página lo tiene) o con voto en comentarios.</p>
  <div class="pend"><ul>__POLLS__</ul></div>
</div></section>

<!-- PAGE:POLLS-END -->
<!-- PAGE:SCRIPTS-START -->
<section><div class="wrap">
  <h2>Banco de scripts · 26 reels</h2>
  <p class="intro">Guiones rankeados con el método Kallaway (hook 0–3 s, cuerpo por beats, un solo CTA). Están escritos en inglés, como el material fuente. Hacé clic en cada uno para ver el hook, el cuerpo, el CTA y el caption.</p>
  __SCRIPTS__
</div></section>

<!-- PAGE:SCRIPTS-END -->
<!-- PAGE:GRAPHICS-START -->
<section style="background:#fff"><div class="wrap">
  <h2>Piezas gráficas · 15 productos</h2>
  <p class="intro">Clasificación por tipo, con lo que falta para producir cada una. Antes/después y testimoniales solo con fotos reales y consentimiento. Ninguna pieza se produce con fotos generadas ni de stock.</p>
  <div class="band"><img src="assets/flatlay.png" alt="" onerror="this.remove()"><span>«More offers to explore» — las ofertas, en tarjetas</span></div>
  <div class="grid">__GRAPHICS__</div>
</div></section>

<!-- PAGE:GRAPHICS-END -->
<!-- PAGE:OFFERS-START -->
<section><div class="wrap">
  <h2>Ofertas vigentes · Q4 2026</h2>
  <p class="intro">Solo las ofertas verificadas del documento Q4. Las de Black Friday (27–30 nov) están <b>a confirmar por Rosanna</b>: no se usan sus precios hasta que ella los confirme. Antes se llamaba Gold Friday (nombre inventado por Vallure); desde el 12-nov es Black Friday por decisión de Daniel — Rosanna no estaba convencida del nombre.</p>
  <div class="band"><img src="assets/texture.png" alt="" onerror="this.remove()"><span>«Ready to Claim This Month's Offer? Call (305) 356-7402»</span></div>
  <div class="grid">__OFFERS__</div>
  <p class="intro" style="margin-top:18px">Diciembre (Lip Filler «The Midnight Kiss» 15% off · QuantumRF «New Year, Already Snatched» · Gift Cards «Drop a Hint» $250 + $50 bonus): ver el <a href="calendario-diciembre.html">calendario de diciembre</a> en esta misma página. Ojo: estas 3 ofertas todavía no tienen pieza con fecha en el calendario; la de Lip Filler hay que reservarla antes del 10-dic.</p>
</div></section>

<!-- PAGE:OFFERS-END -->
<!-- PAGE:PEND-START -->
<section style="background:#fff"><div class="wrap">
  <h2>Pendientes de confirmación</h2>
  <p class="intro">Lo que todavía necesita una decisión de Rosanna (o de Daniel) antes de producir o publicar:</p>
  <div class="pend"><ul>__PENDIENTES__</ul></div>
</div></section>
<!-- PAGE:PEND-END -->

<footer>
  <div class="wrap">
    <p><b>Borradores — nada se publica sin la aprobación de Rosanna.</b></p>
    <p style="margin-top:8px">Med Aesthetics Miami · (305) 356-7402 · info@medaestheticsmiami.com<br>Portal preparado por <a href="https://muviproject.com">MuViProject</a> · Noviembre 2026</p>
  </div>
</footer>
<div id="modal-overlay" class="modal-overlay" onclick="if(event.target===this)closePreview()">
  <div class="modal" role="dialog" aria-modal="true" aria-label="Vista previa">
    <button type="button" class="modal-close" onclick="closePreview()" aria-label="Cerrar">×</button>
    <div id="modal-body"></div>
    <button type="button" class="modal-close-bottom" onclick="closePreview()">Cerrar ✕</button>
  </div>
</div>
<script>
/* Vista previa: clona la pieza en el modal, con su botón de aprobar y su
   cajita de feedback. Cierra con la X, con clic fuera del popup, o con
   Escape. Mientras está abierto, el fondo no hace scroll. */
var _pvScroll = 0;
function openPreview(btn){
  var piece = btn.closest('article, details');
  if(!piece) return;
  var clone = piece.cloneNode(true);
  var pv = clone.querySelector('.pv');
  if(pv) pv.remove();
  if(clone.tagName === 'DETAILS') clone.setAttribute('open', '');
  var body = document.getElementById('modal-body');
  body.innerHTML = '';
  body.appendChild(clone);
  document.getElementById('modal-overlay').classList.add('open');
  _pvScroll = window.scrollY || 0;
  document.body.style.overflow = 'hidden';
  var c = document.querySelector('.modal-close');
  if(c) c.focus();
}
function closePreview(){
  document.getElementById('modal-overlay').classList.remove('open');
  document.getElementById('modal-body').innerHTML = '';
  document.body.style.overflow = '';
  window.scrollTo(0, _pvScroll);
}
document.addEventListener('keydown', function(ev){
  if(ev.key === 'Escape') closePreview();
});
</script>
<script>
/* Feedback por WhatsApp: abre WhatsApp con "Sobre [pieza]: [comentario]".
   No envía nada solo: el mensaje se manda solo si Rosanna pulsa Enviar
   en WhatsApp. Si la cajita está vacía, no abre nada. */
function mamFeedback(btn){
  var box = btn.closest ? btn.closest('.fb') : btn.parentElement;
  var ta = box ? box.querySelector('textarea') : null;
  var txt = ta ? ta.value.trim() : '';
  if (!txt) { alert('Escribí tu comentario sobre esta pieza antes de enviarlo.'); if (ta) ta.focus(); return; }
  var piece = btn.getAttribute('data-piece') || 'esta pieza';
  var url = 'https://wa.me/18456996606?text=' + encodeURIComponent('Sobre ' + piece + ': ' + txt);
  window.open(url, '_blank');
}
/* Copiar la nota al portapapeles (sin enviar nada). */
function mamCopyNote(btn){
  var box = btn.closest ? btn.closest('.fb') : btn.parentElement;
  var ta = box ? box.querySelector('textarea') : null;
  var txt = ta ? ta.value : '';
  if (!txt.trim()) { alert('Escribí tu nota primero.'); if (ta) ta.focus(); return; }
  function done(){ var old = btn.textContent; btn.textContent = 'Copied ✓'; setTimeout(function(){ btn.textContent = old; }, 1800); }
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(done, function(){ mamCopyFallback(txt); done(); });
  } else { mamCopyFallback(txt); done(); }
}
function mamCopyFallback(txt){
  var tmp = document.createElement('textarea');
  tmp.value = txt; tmp.style.position = 'fixed'; tmp.style.opacity = '0';
  document.body.appendChild(tmp); tmp.select();
  try { document.execCommand('copy'); } catch (e) {}
  document.body.removeChild(tmp);
}
</script>
</body>
</html>
"""

# Páginas del portal: (archivo, título, etiqueta del menú, sección del TPL).
# La landing es index.html (Calendario), la que se abre al entrar al portal.
# Para agregar una página nueva, agregar una línea acá + su sección en el
# TPL con los marcadores <!-- PAGE:X-START --> / <!-- PAGE:X-END -->.
PAGES = [
    ("inicio.html", "Inicio", "Inicio", "INICIO"),
    ("index.html", "Calendario · 10–30 nov", "Calendario", "CAL"),
    ("calendario-diciembre.html", "Calendario · Diciembre", "Diciembre", "CALDIC"),
    ("carruseles.html", "Carruseles · Diciembre", "Carruseles", "CARRUSELES"),
    ("guiones.html", "Guiones · 26 reels", "Guiones", "SCRIPTS"),
    ("graficas.html", "Piezas gráficas · 15", "Gráficas", "GRAPHICS"),
    ("ofertas.html", "Ofertas · Q4 2026", "Ofertas", "OFFERS"),
    ("vallure.html", "Contenido de Vallure", "Vallure", "VALLURE"),
    ("anuncios.html", "Anuncios en simple", "Anuncios", "ANUNCIOS"),
    ("analitica.html", "Analítica web", "Analítica", "ANALITICA"),
    ("competencia.html", "Competencia", "Competencia", "COMPETENCIA"),
    ("encuestas.html", "Encuestas compañeras", "Encuestas", "POLLS"),
    ("pendientes.html", "Pendientes de confirmación", "Pendientes", "PEND"),
]

def nav(active_file):
    """Menú superior: mismo en todas las páginas, con la activa marcada."""
    links = []
    for fname, _title, label, _sec in PAGES:
        cls = ' class="active"' if fname == active_file else ""
        links.append('<a href="%s"%s>%s</a>' % (fname, cls, label))
    return '<nav class="nav"><div class="wrap">%s</div></nav>' % "".join(links)

def _page_section(tpl, name):
    start = tpl.index("<!-- PAGE:%s-START -->" % name) + len("<!-- PAGE:%s-START -->" % name)
    end = tpl.index("<!-- PAGE:%s-END -->" % name)
    return tpl[start:end]

def _fill(tpl):
    out = tpl.replace("__CSS__", CSS)
    out = out.replace("__CALENDAR__", cal_rows())
    out = out.replace("__CALENDAR_DIC__", cal_rows(CALENDAR_DIC, portal=True))
    out = out.replace("__CARRUSELES__", carruseles_rows())
    out = out.replace("__VALLURE__", vallure_rows())
    out = out.replace("__ANUNCIOS__", anuncios_rows())
    out = out.replace("__POLLS__", poll_rows())
    out = out.replace("__SCRIPTS__", script_blocks())
    out = out.replace("__GRAPHICS__", graphic_cards())
    out = out.replace("__OFFERS__", offer_cards())
    out = out.replace("__PENDIENTES__", "".join("<li>%s</li>" % esc(p) for p in PENDIENTES))
    return out

def _build_legacy():
    """Genera las 10 páginas: mismo head (puerta + menú) y mismo pie en todas."""
    head_end = TPL.index("<!-- PAGE:INICIO-START -->")
    head = TPL[:head_end]
    foot_start = TPL.index("<!-- PAGE:PEND-END -->") + len("<!-- PAGE:PEND-END -->")
    foot = TPL[foot_start:]
    pages = {}
    for fname, title, _label, sec in PAGES:
        page = head + _page_section(TPL, sec) + foot
        page = page.replace("__NAV__", nav(fname))
        page = page.replace(
            "<title>Med Aesthetics Miami — Portal del cliente · MuViProject</title>",
            "<title>Med Aesthetics Miami — %s · Portal del cliente</title>" % title)
        pages[fname] = _fill(page)
    return pages

def build():
    """Keep the source content and apply the shared client experience."""
    from ux import enhance
    return enhance(_build_legacy(), globals())

README = """# Med Aesthetics Miami — Portal del cliente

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
"""

if __name__ == "__main__":
    import os
    base = os.path.dirname(os.path.abspath(__file__))
    pages = build()
    for fname, html in pages.items():
        with open(os.path.join(base, fname), "w", encoding="utf-8") as f:
            f.write(html)
    with open(os.path.join(base, "README.md"), "w", encoding="utf-8") as f:
        f.write(README)
    print("OK: %d páginas + README.md generados: %s" % (len(pages), ", ".join(sorted(pages))))
