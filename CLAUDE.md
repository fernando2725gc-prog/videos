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
- `kit/comun.py` piezas comunes: selva por capas, río, lluvia, destellos, tablero, tarjetas `card`, globos `bubble_sprite`, altímetro, calendario de días, `make_wrap`.
- `kit/explicar.py` gráficos explicativos (formato "cómo funciona"): personaje guía `Explicador` (blanco con contorno, moods `neutral happy surprised scared think angry`), fondos planos cálidos `bg_warm`, `callout` (punto + línea guía + etiqueta), `flow` (tubería con partículas, color por tramo), `heat_waves`, `cold_flakes`, corte transversal `reveal`, despiece `exploded`, `measure` y `human_silhouette` para escala, `thermometer`, `gauge`, `step_cards`. Ejemplo: `historias/demo-refrigerador/`.
- `kit/tico.py` mascota guía (Tico) para los Shorts.
- `kit/miniatura.py` `big_text`, `arrow`, `glow`, `save` para miniaturas.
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
4. **Voz**: primero `python3 tools/tts.py <slug>` (edge-tts, borrador rápido para medir la duración). Luego la voz final con **Chatterbox** (más natural, gratis, local): `bash tools/instalar_chatterbox.sh` y `/home/user/venv-chatterbox/bin/python tools/tts_chatterbox.py <slug>` en segundo plano (tarda unas 5 veces la duración del audio; sobrescribe los mp3). Mientras corre, escribe las escenas; **renderiza solo cuando Chatterbox termine**, porque la duración de cada escena sale del audio. Si Chatterbox falla, quédate con la voz de edge-tts y dilo en el resumen. La DURACIÓN TOTAL debe pasar de **8:00** (anuncios a mitad de video). Si no llega, añade escenas con **hechos reales** (no rellenes con pausas) y vuelve a ejecutar.
5. **Escenas** (`historias/<slug>/escenas.py`): una función por escena `def sNN(ctx, t, T)` dibujando en 1920x1080; al final `SCENES`, `ORDER` y `wrap = make_wrap(SCENES, ORDER)`. Reglas:
   - siempre algo en movimiento (personajes que parpadean, entradas con rebote, cámara, partículas);
   - 1 o 2 pegatinas (`sticker`) por escena con palabras clave, nunca subtítulos completos;
   - etiquetas (`tag`) con fechas y lugares reales;
   - gráficos que convenzan: mapas con hilo rojo, contadores, calendarios, sellos;
   - nada de violencia gráfica: temas delicados con sobriedad.
6. **Vista previa**: `python3 tools/preview.py <slug> 0.7` y mira `salida/<slug>/preview.jpg`. Corrige solapes, textos cortados, elementos tapados. Repite con 0.3 si hace falta.
7. **Render**: `python3 tools/render.py <slug>`, luego `python3 tools/ensamblar.py <slug>` (crea el video y `capitulos.txt`).
8. **Miniatura** (`historias/<slug>/miniatura.py`): cara grande con emoción, 2-4 palabras gigantes, flecha, mucho contraste. `python3 historias/<slug>/miniatura.py`. Revisa la imagen.
9. **Shorts** (`historias/<slug>/shorts.py`): 2 mini historias de 2-3 escenas seguidas con gancho propio y escena visual distinta para el gancho; < 60 s cada uno. `python3 tools/shorts.py <slug>`.
   - Etiqueta inferior: `LABEL = "cómo funciona"` en `shorts.py` para los explicativos (por defecto "historia real").
   - Gancho con clip opcional (prueba con Higgsfield, **solo plan gratuito**, hecho a mano en su web): si existe `historias/<slug>/ganchos/<nombre_del_short>.mp4`, se usa en lugar de la escena del gancho, recortado y con la marca "clip generado con IA". En `ganchos/PROMPTS.md` deja el prompt sugerido para cada Short. Reglas: nada de personas reales ni recreaciones de hechos reales que parezcan metraje auténtico (solo ambientes, objetos, naturaleza); 3-5 s, sin texto; en la descripción del Short añade "Gancho con video generado por IA". Compara la retención de los primeros 3 s contra los Shorts sin clip.
10. **Metadatos optimizados para crecer** (`historias/<slug>/youtube_metadata.md`):
    - Título de 60-90 caracteres: la emoción o cifra más fuerte al principio ("Cayó 3.000 metros…"), la palabra clave principal y, al final, "| Historia real".
    - Descripción: las 2 primeras líneas repiten el gancho (se ven sin abrir la descripción); luego resumen con palabras clave naturales, capítulos de `capitulos.txt` (empezando en 0:00), una pregunta para comentarios, "🔔 Suscríbete", fuentes y "Narración con voz sintética (IA)". Solo 3 hashtags al final.
    - 12-16 etiquetas: nombre propio, tema, "historias reales", "historia real", "supervivencia" o el género que toque.
    - Categoría Educación (27). Shorts: título corto con #shorts, descripción de 3 líneas que remite al video completo.
    - Miniatura: una sola idea, cara grande con emoción, máximo 4 palabras.
11. **Programar en YouTube** (con vidIQ; canal "Mente en sistema", `platformAccountId` `UCPYZLpeAJSx7rZg1_F7K9_A`). Sigue `cola_publicacion.md`: **1 largo + 2 Shorts al día**.
    - Subir cada archivo a la biblioteca: `vidiq_video_upload` con `localFile` (ruta absoluta, bytes exactos de `wc -c`, `video/mp4`), luego `tools/vidiq_subir.sh <ruta> <bytes> <url_firmada> video/mp4 <uploadId>`, y `vidiq_video_upload` con el `uploadId` hasta `ready`.
    - Miniatura: `vidiq_upload_image` sin imagen, `curl -X PUT --data-binary @miniatura.jpg <uploadUrl>`, y otra vez con el `transferId`.
    - Video largo: `vidiq_social_post_draft_create` (YOUTUBE, `privacyStatus` "public", `publishAt` = mañana 08:00 America/Mexico_City, p. ej. `2026-12-03T08:00:00-06:00`, `categoryId` 27, título, descripción, etiquetas, `thumbnailImageId`) y `vidiq_social_post_publish` (queda programado). El usuario autorizó de forma permanente esta publicación programada en público.
    - Shorts: crea los borradores de los Shorts nuevos (sin publicar) y añade sus postId al final de la cola. Luego programa los 2 primeros de la cola: `vidiq_social_post_draft_update` con `publishAt` 13:00 y 19:00 de mañana (`privacyStatus` "public"), `vidiq_social_post_draft_get` para la revisión, `vidiq_social_post_publish`. Bórralos de la cola y apunta la fila en "Programado".
    - Comprueba con `vidiq_social_post_status`. Si YouTube rechaza por límite (`limitReached`), deja lo que falte en la cola y dilo en el resumen.
    - Nunca uses "unlisted". Si vidIQ no está disponible, sáltate este paso y dilo en el resumen.
12. **Entregar**: envía al usuario el video, la miniatura, los 2 Shorts y los metadatos con `SendUserFile` (status `proactive`) y un aviso push si está disponible. Resume en 5 líneas qué historia es, qué quedó programado en YouTube (fecha y hora) y cualquier dato que conviene revisar.
13. **Guardar**: marca la historia como `hecha (fecha)` en `historias.md` y haz commit y push de la carpeta de la historia (sin `salida/`).

## Reglas
- Publicación: el usuario aprobó de forma permanente programar en público 1 largo (08:00) + 2 Shorts (13:00 y 19:00) al día, hora de México, según `cola_publicacion.md`. Nada fuera de ese plan.
- No uses créditos de vidIQ salvo que sea imprescindible (la voz, las animaciones y el render son gratuitos).
- Formato largo 1920x1080; Shorts 1080x1920.
