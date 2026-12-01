# Canal de historias reales: manual de producción

Este repositorio produce videos de YouTube de **historias reales** en estilo **papel recortado**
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
- `kit/tico.py` mascota guía (Tico) para los Shorts.
- `kit/miniatura.py` `big_text`, `arrow`, `glow`, `save` para miniaturas.
- `historias/<slug>/` una carpeta por video: `guion.py`, `escenas.py`, `shorts.py`, `miniatura.py`, `youtube_metadata.md`.
  Ejemplos completos: `historias/juliane-koepcke/` y `historias/shackleton/` (cópialos como punto de partida).
- `tools/` comandos. Todo lo generado va a `salida/<slug>/` (no se sube a git).

## Flujo para un video nuevo
1. **Elegir** la primera historia con estado `pendiente` en `historias.md`.
2. **Investigar y verificar** los hechos (fechas, cifras, nombres) con fuentes fiables. Si algo es dudoso o solo lo cuenta una persona, dilo así en el guion ("según contó…") o déjalo fuera. **Nunca inventes cifras ni citas.**
3. **Guion** (`historias/<slug>/guion.py`): lista `ESCENAS = [("s01", "texto"), ...]`, 25-30 escenas. Números escritos en letra para la voz ("mil novecientos quince"). Estructura obligatoria:
   - s01-s02: empezar en el momento más intenso, con fecha y lugar.
   - s03: adelanto pendiente ("quédate hasta el final porque…") que se resuelve cerca del final.
   - s04: "Esta es la historia real de…".
   - desarrollo cronológico con detalles concretos y algún giro;
   - lección o paradoja; regreso a la escena inicial; pregunta a la audiencia que divida opiniones;
   - cierre fijo: "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que… Nos vemos en la próxima historia."
4. **Voz**: `python3 tools/tts.py <slug>`. La DURACIÓN TOTAL debe pasar de **8:00** (anuncios a mitad de video). Si no llega, añade escenas con **hechos reales** (no rellenes con pausas) y vuelve a ejecutar.
5. **Escenas** (`historias/<slug>/escenas.py`): una función por escena `def sNN(ctx, t, T)` dibujando en 1920x1080; al final `SCENES`, `ORDER` y `wrap = make_wrap(SCENES, ORDER)`. Reglas:
   - siempre algo en movimiento (personajes que parpadean, entradas con rebote, cámara, partículas);
   - 1 o 2 pegatinas (`sticker`) por escena con palabras clave, nunca subtítulos completos;
   - etiquetas (`tag`) con fechas y lugares reales;
   - gráficos que convenzan: mapas con hilo rojo, contadores, calendarios, sellos;
   - nada de violencia gráfica: temas delicados con sobriedad.
6. **Vista previa**: `python3 tools/preview.py <slug> 0.7` y mira `salida/<slug>/preview.jpg`. Corrige solapes, textos cortados, elementos tapados. Repite con 0.3 si hace falta.
7. **Render**: `python3 tools/render.py <slug>`, luego `python3 tools/ensamblar.py <slug>` (crea el video y `capitulos.txt`).
8. **Miniatura** (`historias/<slug>/miniatura.py`): cara grande con emoción, 2-4 palabras gigantes, flecha, mucho contraste. `python3 historias/<slug>/miniatura.py`. Revisa la imagen.
9. **Shorts** (`historias/<slug>/shorts.py`): 3 mini historias de 2-3 escenas seguidas con gancho propio y escena visual distinta para el gancho; < 60 s cada uno. `python3 tools/shorts.py <slug>`.
10. **Metadatos**: `historias/<slug>/youtube_metadata.md` (3 títulos, descripción, capítulos de `capitulos.txt`, etiquetas, fuentes, aviso de voz IA) y guía de publicación de los Shorts.
11. **Entregar**: envía al usuario el video, la miniatura, los 3 Shorts y los metadatos con `SendUserFile` (status `proactive`) y un aviso push si está disponible. Resume en 5 líneas qué historia es y cualquier dato que conviene revisar.
12. **Guardar**: marca la historia como `hecha (fecha)` en `historias.md` y haz commit y push de la carpeta de la historia (sin `salida/`).

## Reglas
- El usuario revisa antes de publicar: **no subas nada a YouTube**.
- No uses créditos de vidIQ salvo que sea imprescindible (la voz, las animaciones y el render son gratuitos).
- Formato largo 1920x1080; Shorts 1080x1920.
