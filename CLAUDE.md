# Canal de historias reales: manual de producción

Este repositorio produce videos de YouTube de **historias reales** y de **cómo funcionan las cosas**, en estilo **papel recortado**
(objetos planos con grano y sombra, etiquetas con chincheta, pegatinas rasgadas, franjas de colores).
Idioma: español latino neutro. Público: hispanohablante (México, Colombia, España, Argentina…).

## Preparación (cada sesión nueva)
```bash
./setup.sh
```

## Estructura
- `kit/papel.py` motor (sprites con grano y sombra, fondos, focos, etiquetas `tag`, pegatinas `sticker`, sellos `stamp`, franjas, render).
- `kit/props.py` objetos (computadora, puertas, calendario, corcho, notas, lupa, avión, nubes, rayo, árboles, asientos, cabaña, personas…).
- `kit/chars.py` personajes articulados (`Char`): expresiones `neutral happy sad hurt scared surprised shout determined eyes_closed swollen`, brazos `arm_l/arm_r` en grados, `walk`, `look`, `tilt`; opciones `hair style beard hat cap scarf glasses skirt`.
- Acabado v2 (desde 2026-12-17): `make_wrap` aplica `finish()` de `kit/papel.py` (luz cálida, textura de papel, viñeta suave, color con más saturación y negros azul tinta). `make_wrap(..., look="v1")` vuelve al estilo antiguo.
- `kit/comun.py` piezas comunes: selva por capas, río, lluvia, destellos, tablero, tarjetas `card`, globos `bubble_sprite`, altímetro, calendario de días, `make_wrap`.
- `kit/explicar.py` gráficos explicativos (formato "cómo funciona"): personaje guía `Explicador` (blanco con contorno, moods `neutral happy surprised scared think angry`), fondos planos cálidos `bg_warm`, `callout` (punto + línea guía + etiqueta), `flow` (tubería con partículas, color por tramo), `heat_waves`, `cold_flakes`, corte transversal `reveal`, despiece `exploded`, `measure` y `human_silhouette` para escala, `thermometer`, `gauge`, `step_cards`. Ejemplo: `historias/demo-refrigerador/`.
- `kit/tico.py` mascota guía (Tico) para los Shorts.
- **Versión cinemática (desde 2026-12-20, pedido del usuario: "más llamativos, parecen figuras de niños")**: las escenas más fuertes (gancho, momento clave, rescate…) y las miniaturas usan ilustraciones pintadas generadas con IA (Higgsfield, **solo créditos del plan gratuito**, 0,75 por imagen, una a la vez) guardadas en `historias/<slug>/ia/<escena>.jpg` y dibujadas con `ia_bg` (Ken Burns + marca "ilustración generada con IA"); ejemplo: `historias/steven-callahan/`. Prompts: "Cinematic digital painting…, painterly texture, no text, no watermark"; nada de personas reales reconocibles (balsa cerrada, siluetas lejanas) y revisa que la imagen no contradiga los hechos (p. ej. gente de más). En la descripción: "Algunas escenas son ilustraciones generadas con IA".
- `kit/cine.py` estilo cinemático dibujado en código (desde 2026-12-21, gratis y sin créditos): `night_sky`, `skyline`, `rain`, `lightning`, `god_rays`, `blueprint`, `neon_line`/`neon_rect`/`neon_arrow`, `label`, `big_number`, `letterbox`, `ia_bg`. Con `make_wrap(SCENES, ORDER, look="cine")` (acabado oscuro, grano de película, fundido a negro). Ejemplo: `historias/rascacielos/`. Úsalo en los videos nuevos en lugar de las figuras de papel cuando el tema lo permita.
- `kit/miniatura.py` miniaturas v2: `face_cut` (cara grande recortada con borde blanco; `expr` terror/llanto/shock/alivio/decidido/duda, `explicador=True` para el guía), `cutout` (cualquier objeto como recorte de papel), `bg_burst`, `tape_text` (palabra en tira roja), `big_text`, `ring`, `arrow`, `glow`, `save_v2` (guarda y crea `_movil.jpg`). Ejemplo: `historias/cueva-tailandia/miniatura.py`.
- `historias/<slug>/` una carpeta por video: `guion.py`, `escenas.py`, `shorts.py`, `miniatura.py`, `youtube_metadata.md`.
  Ejemplos completos: `historias/juliane-koepcke/` y `historias/shackleton/` (cópialos como punto de partida).
- `tools/` comandos. Todo lo generado va a `salida/<slug>/` (no se sube a git).

## Flujo para un video nuevo
1. **Elegir** en `historias.md`, alternando formatos: si el último video hecho fue una historia real, toma el primer tema `pendiente` de "Cómo funcionan las cosas"; si no, la primera historia `pendiente`.
   - Para "cómo funciona" la estructura del guion cambia: s01-s02 dato sorprendente o mito que se rompe; s03 adelanto; s04 "Esto es lo que pasa realmente dentro de…"; luego pieza por pieza (una escena por componente, con corte transversal, flechas de flujo y etiquetas), comparaciones de escala, un error común, un dato curioso final, pregunta a la audiencia y el cierre fijo ("Si te gustó este video…"). Gráficos con `kit/explicar.py`.
2. **Investigar y verificar** los hechos (fechas, cifras, nombres) con fuentes fiables. Si algo es dudoso o solo lo cuenta una persona, dilo así en el guion ("según contó…") o déjalo fuera. **Nunca inventes cifras ni citas.**
3. **Guion** (`historias/<slug>/guion.py`): lista `ESCENAS = [("s01", "texto"), ...]`, 25-30 escenas. Números escritos en letra para la voz ("mil novecientos quince"). Estructura obligatoria:
   - s01-s02: empezar en el momento más intenso, con fecha y lugar.
   - s03: adelanto pendiente ("quédate hasta el final porque…") que se resuelve cerca del final.
   - s04: "Esta es la historia real de…".
   - desarrollo cronológico con detalles concretos y algún giro;
   - lección o paradoja; regreso a la escena inicial; pregunta a la audiencia que divida opiniones;
   - cierre fijo: "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que… Nos vemos en la próxima historia."
4. **Voz** (cambiada el 2026-12-25, pedido del usuario: "la voz más humana, así captamos atención"): `python3 tools/tts.py <slug>` usa edge-tts `en-US-AndrewMultilingualNeural` (habla español con entonación natural), velocidad -3 %, tono -2 Hz, con un acabado ligero `pulir()` de `tools/_base.py` (calidez, compresión suave, volumen parejo; no cambia la duración ni los tiempos de los subtítulos). La voz anterior (Jorge) se puede fijar en un guion con `VOZ = "es-MX-JorgeNeural"`. **No uses Chatterbox** ni clones voces de otros (p. ej. voces de la biblioteca de ElevenLabs: son de personas reales); ElevenLabs gratis no permite uso comercial. Los ganchos y el cierre de los Shorts salen con la misma voz desde `tools/shorts.py`. La DURACIÓN TOTAL debe pasar de **8:00** (anuncios a mitad de video); objetivo **12-15 min** en las historias (los videos de supervivencia que más explotan en español duran 18-33 min), siempre con hechos reales. Si no llega, añade escenas con **hechos reales** (no rellenes con pausas) y vuelve a ejecutar.
5. **Escenas** (`historias/<slug>/escenas.py`): una función por escena `def sNN(ctx, t, T)` dibujando en 1920x1080; al final `SCENES`, `ORDER` y `wrap = make_wrap(SCENES, ORDER)`. Reglas:
   - siempre algo en movimiento (personajes que parpadean, entradas con rebote, cámara, partículas);
   - 1 o 2 pegatinas (`sticker`) por escena con palabras clave, nunca subtítulos completos;
   - etiquetas (`tag`) con fechas y lugares reales;
   - gráficos que convenzan: mapas con hilo rojo, contadores, calendarios, sellos;
   - nada de violencia gráfica: temas delicados con sobriedad.
6. **Vista previa**: `python3 tools/preview.py <slug> 0.7` y mira `salida/<slug>/preview.jpg`. Corrige solapes, textos cortados, elementos tapados. Repite con 0.3 si hace falta.
7. **Render**: `python3 tools/render.py <slug>`, luego `python3 tools/ensamblar.py <slug>` (crea el video y `capitulos.txt`).
   - **Subtítulos palabra a palabra en el largo** (desde 2026-12-24, referencia del usuario: canal "Hola, Humano"): `tools/tts.py` guarda los tiempos de cada palabra (`audio/sNN.json`) y `tools/ensamblar.py` quema subtítulos de 3 palabras en Anton, abajo al centro, con la palabra que suena en amarillo (`tools/subtitulos.py`). Por eso en las escenas no van pegatinas ni etiquetas por debajo de y≈880 (ver el envoltorio de `sticker`/`tag` en `historias/tom-neale/escenas.py`). `SUBS = False` en `guion.py` los quita. Si un video viejo no tiene los `.json`, se ensambla sin subtítulos.
8. **Miniatura** (`historias/<slug>/miniatura.py`). Es lo que más pesa para crecer: dedícale tiempo.
   - **Fórmula v3 (desde el 2026-12-13, benchmarking en `metricas.md`) = versión A en historias de aislamiento o supervivencia**: escena ANCHA y dramática del lugar (isla, mar, hielo, desierto, cueva) con la persona pequeña y sola, luz detrás; la **duración** como texto enorme en amarillo ("438 DÍAS", "2 AÑOS") + 1-2 palabras en blanco ("A LA DERIVA", "SOLA"); `corner_tag(c)` con "HISTORIA REAL" arriba a la izquierda. Ejemplo: `historias/ada-blackjack/miniatura_v3.py`. La v2 (cara gigante, abajo) pasa a ser la versión B para "Probar y comparar".
   - **Cómo funciona**: texto que rompe un mito en amarillo ("NO CREA FRÍO") + el `Explicador` con cara de sorpresa + contraste de colores (frío/caliente) y flecha roja del flujo.
   - **Fórmula v4 (desde el 2026-12-24, referencia del usuario: canal "Hola, Humano", 4 K suscriptores y 2 K vistas en 16 h)**: imagen FOTORREALISTA dramática generada con IA (persona genérica con emoción fuerte + el objeto clave brillando, luz roja/azul, espacio oscuro a la derecha) y encima 2-3 palabras en letra condensada **Anton** enorme: 1.ª línea blanca, 2.ª-3.ª en amarillo, contorno negro grueso, sin etiqueta de esquina. Ejemplo: `historias/tarjeta-bancaria/miniatura_v4.py`. Imagen: `mcp__Canva__generate-image` (cuota gratuita de IA de Canva, se agota rápido) → para bajarla en 1920x1080: añadir página 1920x1080 en el diseño de trabajo DAHepIx6qOg con `set_background(media_id)` y `export-design` png. Nunca personas reales reconocibles. Si no hay cuota, misma composición con el estilo cinemático en código, pero siempre con Anton (no Lilita).
   - Fórmula v2 (versión B, o A en historias sin una duración que contar):
   - **Cara gigante**: `face_cut` con R 230-270 (la cabeza ocupa ~45 % del alto), emoción extrema (terror, llanto, shock) y mirando hacia el objeto o el texto. Prohibido el personaje pequeño de cuerpo entero.
   - Si la protagonista es mujer o niña, su cara (el público es 59 % mujeres de 25-44 años).
   - **Un objeto clave** grande en el otro lado (con `cutout` o el prop de la historia), con `ring` o `arrow` rojo.
   - **Máximo 3-4 palabras**, que NO repitan el título: una cifra o palabra en amarillo (`big_text`) + una palabra de tensión en tira roja (`tape_text`).
   - Fondo con luz detrás de la cara (`glow` o `bg_burst`); nada importante abajo a la derecha (ahí va la duración).
   - Haz **dos versiones**: `miniatura.jpg` (la que se sube) y `miniatura_b.jpg` (otra emoción o texto, para "Probar y comparar" de YouTube Studio, que el usuario carga a mano).
   - `python3 historias/<slug>/miniatura.py` y revisa `miniatura_movil.jpg`: a 168 px de ancho debe entenderse la emoción y leerse el texto.
9. **Shorts** (`historias/<slug>/shorts.py`): 2 mini historias de 2-3 escenas seguidas con gancho propio y escena visual distinta para el gancho; < 60 s cada uno. `python3 tools/shorts.py <slug>`.
   - Subtítulos palabra a palabra (desde 2026-12-20): `tools/shorts.py` los genera solos con los tiempos de edge-tts (grupos de 3 palabras, la que suena en amarillo). No pongas pegatinas en la franja y=1400-1560 de los Shorts.
   - Etiqueta inferior: `LABEL = "cómo funciona"` en `shorts.py` para los explicativos (por defecto "historia real").
   - Gancho con clip opcional (prueba con Higgsfield, **solo plan gratuito**, hecho a mano en su web): si existe `historias/<slug>/ganchos/<nombre_del_short>.mp4`, se usa en lugar de la escena del gancho, recortado y con la marca "clip generado con IA". En `ganchos/PROMPTS.md` deja el prompt sugerido para cada Short. Reglas: nada de personas reales ni recreaciones de hechos reales que parezcan metraje auténtico (solo ambientes, objetos, naturaleza); 3-5 s, sin texto; en la descripción del Short añade "Gancho con video generado por IA". Compara la retención de los primeros 3 s contra los Shorts sin clip.
10. **Metadatos optimizados para crecer** (`historias/<slug>/youtube_metadata.md`):
    - Título de 60-90 caracteres: la emoción o cifra más fuerte al principio ("Cayó 3.000 metros…"), la palabra clave principal y, al final, "| Historia real".
    - Descripción: las 2 primeras líneas repiten el gancho (se ven sin abrir la descripción); luego resumen con palabras clave naturales, capítulos de `capitulos.txt` (empezando en 0:00), una pregunta para comentarios, "🔔 Suscríbete", fuentes y "Narración con voz sintética (IA)". Solo 3 hashtags al final.
    - Etiquetas (fórmula v2, desde el 2026-12-18): 16-22 etiquetas, máximo 500 caracteres en total, en este orden:
      1) la palabra clave exacta y sus variantes de escritura (con y sin tilde, errores comunes: "Hachikō", "Hachiko", "hachico");
      2) 5-7 frases tal como la gente las busca: "historia de X", "X historia real", "la verdadera historia de X", "qué le pasó a X", "cómo sobrevivió X" / "cómo funciona X", "X explicado";
      3) película, serie o libro relacionado si existe ("Siempre a tu lado");
      4) género: "historias reales", "historia real", "historias de supervivencia" o "cómo funcionan las cosas", "documental en español";
      5) el nombre del canal: "Mente en sistema".
      Las etiquetas pesan poco en las recomendaciones: lo que más pesa es el título, la miniatura y las 2 primeras líneas de la descripción. No pongas etiquetas que no tengan que ver con el video.
    - **Mira también** (gratis, más tiempo de sesión): en la descripción del largo, justo después de los capítulos, añade "▶️ Mira también:" con 2 enlaces `https://youtu.be/<ID>` a largos ya publicados del mismo formato (los ID están en la tabla "Programado" de `cola_publicacion.md`).
    - **Comentario fijado**: en `youtube_metadata.md` deja una sección "## Comentario para fijar" con una pregunta corta que divida opiniones (la misma del final del video). El usuario lo publica y lo fija desde Studio (vidIQ no lo hace gratis).
    - Categoría Educación (27). Shorts: título corto con #shorts, descripción de 3 líneas que remite al video completo, con el enlace `https://youtu.be/<ID del largo>` en cuanto el largo tenga ID, y 3 hashtags (#shorts + tema + #historiasreales o #comofunciona).
    - Miniatura: una sola idea, cara grande con emoción, máximo 4 palabras.
    - Título: empieza por la persona y la emoción o la cifra ("Una niña de 17 años cayó 3.000 metros…"), no por el nombre del lugar. Título y miniatura se complementan: lo que dice uno no lo repite la otra.
    - Patrones que más explotan en español (benchmarking 2026-12-13): "Cómo sobrevivió 8 años en una isla desierta | Historia real de supervivencia", "LOS ABANDONARON en una ISLA durante 15 AÑOS: Una Historia REAL…", "¿Cómo funciona un aire acondicionado? Explicado en 8 minutos". Usa "Cómo sobrevivió…" + duración + lugar, 1-2 palabras clave en MAYÚSCULAS y termina en "| Historia real de supervivencia" cuando aplique. En los explicativos: "¿Cómo funciona X? Explicado en N minutos" o "Cómo FUNCIONA REALMENTE X".
11. **Programar en YouTube** (con vidIQ; canal "Mente en sistema", `platformAccountId` `UCPYZLpeAJSx7rZg1_F7K9_A`). Sigue `cola_publicacion.md`: **1 largo + 2 Shorts al día**.
    - Subir cada archivo a la biblioteca: `vidiq_video_upload` con `localFile` (ruta absoluta, bytes exactos de `wc -c`, `video/mp4`), luego `tools/vidiq_subir.sh <ruta> <bytes> <url_firmada> video/mp4 <uploadId>`, y `vidiq_video_upload` con el `uploadId` hasta `ready`.
    - Miniatura: `vidiq_upload_image` sin imagen, `curl -X PUT --data-binary @miniatura.jpg <uploadUrl>`, y otra vez con el `transferId`.
    - Video largo: `vidiq_social_post_draft_create` (YOUTUBE, `privacyStatus` "public", `publishAt` = mañana 08:00 America/Mexico_City, p. ej. `2026-12-03T08:00:00-06:00`, `categoryId` 27, título, descripción, etiquetas, `thumbnailImageId`) y `vidiq_social_post_publish` (queda programado). El usuario autorizó de forma permanente esta publicación programada en público.
    - Shorts: crea los borradores de los Shorts nuevos (sin publicar) y añade sus postId al final de la cola. Luego programa los 2 primeros de la cola: `vidiq_social_post_draft_update` con `publishAt` 13:00 y 19:00 de mañana (`privacyStatus` "public"), `vidiq_social_post_draft_get` para la revisión, `vidiq_social_post_publish`. Bórralos de la cola y apunta la fila en "Programado".
    - Comprueba con `vidiq_social_post_status`. Si YouTube rechaza por límite (`limitReached`), deja lo que falte en la cola y dilo en el resumen.
    - Nunca uses "unlisted". Si vidIQ no está disponible, sáltate este paso y dilo en el resumen.
12. **Entregar**: envía al usuario el video, la miniatura, los 2 Shorts y los metadatos con `SendUserFile` (status `proactive`) y un aviso push si está disponible. Resume en 5 líneas qué historia es, qué quedó programado en YouTube (fecha y hora) y cualquier dato que conviene revisar.
12b. **Mejora diaria** (pedido del usuario el 2026-12-18: "mejorar diariamente todo, más alcance"): en cada corrida aplica UNA mejora concreta y nueva sobre la del día anterior y apúntala en `mejoras.md` (fecha, qué cambió, en qué video, qué medir el lunes). Ideas en rotación: gancho de los primeros 5 s más directo; miniatura con más contraste o texto más corto; título con otra cifra o emoción; Short con gancho de pregunta; llamada a comentar más concreta; pantalla final; nuevos temas que pidan los comentarios. Sin gastar créditos de vidIQ fuera de las subidas y de los lunes.
13. **Métricas (los lunes)**: antes de producir, revisa la semana con `vidiq_channel_analytics` (máximo 4 llamadas, 20 créditos: `top_videos`, `traffic_sources` con `creatorContentType==videoOnDemand`, `audience_demographics`, `audience_geography`). Apunta los números y la conclusión en `metricas.md` y ajusta UNA cosa de la fórmula (miniatura, título o tema) para probarla esa semana. Si el usuario tiene conectada la extensión de vidIQ, añade `vidiq_channel_analytics_extended` con `thumbnail_ctr`.
14. **Guardar**: marca la historia como `hecha (fecha)` en `historias.md` y haz commit y push de la carpeta de la historia (sin `salida/`).

## Reglas
- Publicación: el usuario aprobó de forma permanente programar en público 1 largo (08:00) + 2 Shorts (13:00 y 19:00) al día, hora de México, según `cola_publicacion.md`. Nada fuera de ese plan.
- No uses créditos de vidIQ salvo que sea imprescindible (la voz, las animaciones y el render son gratuitos). Excepción: la revisión de métricas de los lunes (máximo 20 créditos; el plan tiene 150 al mes).
- Formato largo 1920x1080; Shorts 1080x1920.
