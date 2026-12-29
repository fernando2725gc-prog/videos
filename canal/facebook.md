# Página de Facebook "La Pista Clave" (@pistaclave, platformAccountId 1579490481906351, conectada a vidIQ el 2026-12-28)

(Creada desde 2026-12-28, pedido del usuario: "empecemos con la página de Facebook")

Objetivo: repartir los mismos 2 Shorts diarios como Reels en Facebook (público adulto latinoamericano) y, si crece,
pedir la monetización (Ecuador está en la lista de países de "Contenido monetizable", por invitación).
Prueba de 2 semanas (hasta el 2027-01-11); luego se decide si se suma TikTok con una cuenta propia (nunca SABOR VITAL).

## 1. Crear la página (la crea el usuario, desde su perfil personal de Facebook)
Facebook → Menú → Páginas → **Crear nueva página**.
- **Nombre**: `Mente en sistema · Casos reales`
- **Categoría**: `Creador de contenido digital` (y si deja una segunda: `Canal de video`)
- **Biografía** (≤ 255 caracteres):
  > Casos reales contados con hechos verificados: cómo los atraparon, la pista que los delató y la ciencia que resolvió el caso. También, cómo funcionan las cosas. Historias nuevas cada día. Videos completos en YouTube: Mente en sistema.
- **Foto de perfil**: `salida/canal/facebook_perfil.jpg` (1080x1080)
- **Portada**: `salida/canal/facebook_portada.jpg` (1640x924; en la computadora se ve la franja central)
- **Botón de acción**: "Ver video" o "Más información" → enlace al canal https://www.youtube.com/@mentesistema_17
- Configuración → Profesional: activar el **modo profesional** si lo ofrece, para ver estadísticas y monetización.
El arte se regenera con `python3 canal/facebook_arte.py`.

## 2. Conectarla a vidIQ
Con `vidiq_social_account_connect` (platform `FACEBOOK_PAGES`): el usuario abre el enlace, elige la página y acepta.
Comprobar con `vidiq_social_account_list` (canPublish true). No mezclar con el TikTok de SABOR VITAL.

## 3. Qué se publica
- Los mismos 2 Shorts del día como Reels (13:00 y 19:00, hora de México), con texto corto propio de Facebook:
  1 línea de gancho + "Caso completo en YouTube: Mente en sistema" + 3 hashtags (#casosreales #historiareal #tema).
- Sin enlaces en el texto principal los primeros días (Facebook reparte menos las publicaciones con enlaces externos);
  el enlace va en el primer comentario si se puede.
- Etiqueta de IA: la narración es voz sintética; activar "Información de IA" si Facebook lo pide.
- Primero se prueba si el cupo gratis de vidIQ (3 subidas/día) deja reutilizar el archivo ya subido para YouTube.
  Si no cabe, se alternan días.

## 4. Qué medir (lunes 2027-01-04 y 2027-01-11)
Vistas de 3 s y de 1 min por Reel, seguidores nuevos, y si algún Reel pasa de 10.000 vistas.
Monetización: Meta Business Suite → Monetización (dice si la página ya es elegible o qué falta).

## Estado y plan (2026-12-28)
- Nombre real de la página: **La Pista Clave** (@pistaclave), con el logo del usuario como foto de perfil. Categorías: Creador de contenido digital, Creador de videos, Sitio web de educación.
- Los Reels reutilizan el archivo ya subido a la biblioteca de vidIQ para YouTube (`media` con el mismo uploadId): **no gasta subidas** del cupo diario.
- Primeros borradores: BTK disquete (99dd1cf3, 28/12 19:00) y BTK trampa (c6738d49, 29/12 13:00). Ritmo: 13:00 y 19:00 hora de México.
- Fase 2 (semana del 4/1, aprobada por el usuario): para Facebook, cada caso también en **serie de 3 partes verticales de 2-3 min**, cortadas del largo en los momentos de tensión, con "Parte 2 mañana" al final. Herramienta por hacer: `tools/facebook_partes.py`.
- Pendiente de decidir: cambiar el nombre del canal de YouTube a "La Pista Clave" para que coincida.
- 2026-12-28: serie BTK lista (`python3 tools/facebook.py btk`, 2:28-2:32 cada parte). Subir a la biblioteca de vidIQ **no** gastó el cupo
  (subí 3 archivos con el cupo del día ya usado en YouTube): el límite de 3 es de publicaciones en YouTube, no de subidas.
  Borradores en Facebook: Parte 1 d39d8aab (28/12), Parte 2 062f590b (29/12), Parte 3 6a22d10b (30/12), 19:00 México, pendientes de aprobación.
  Los borradores con los Shorts de 44 s (99dd1cf3, c6738d49) no se usan.
- 2026-12-29: partes rehechas con el detective 3D (Tico quitado por pedido del usuario) y **publicadas/programadas** (aprobado: "súbelo a Facebook"):
  Parte 1 d39d8aab publicada ya el 28/12 18:40 (https://www.facebook.com/reel/1064967633318516, texto con pregunta al inicio) · Parte 2 062f590b 29/12 20:00 · Parte 3 6a22d10b 30/12 20:00 (hora de México).
  Desde el 31/12: 3 partes por caso el mismo día del largo (12:00, 16:00, 20:00). Ver CLAUDE.md paso 11b.

## Estrategia para crecer (2026-12-29, el usuario: "publica cosas más interesantes en Facebook, dejo todo en tus manos para generar audiencia")
1. **Títulos de las partes con intriga**, no el nombre del caso: "¿QUIÉN ERA Z?", "51 AÑOS OCULTO", "LO DESCIFRARON" (máx. ~14 caracteres por línea).
2. **Texto**: 1.ª línea = pregunta o dato imposible (es lo único que se ve en el feed); al final, una pregunta abierta de opinión.
   Nada de cebos que Facebook castiga ("comenta SÍ", "comparte si…", "etiqueta a…").
3. **Escena completa** en la tarjeta vertical (sin recortes) y detective 3D en la esquina.
4. **Ritmo** 08:00 · 13:00 · 19:00 (México) a la par de YouTube, cola en `cola_publicacion.md`.
5. **Próximas pruebas** (una por semana, medir el lunes): a) publicación de imagen diaria "La pista del día" (un dato real del caso + pregunta) para comentarios;
   b) parte 1 más corta (60-90 s) para enganchar y partes 2-3 más largas; c) casos con más búsquedas en Latinoamérica (México, Colombia, Argentina, Ecuador).
6. **Métricas cada lunes**: vistas de 3 s y de 1 min, seguidores nuevos y comentarios por publicación (`vidiq_facebook_my_post_analytics` si no gasta créditos; si no, Meta Business Suite → Estadísticas).
- 2026-12-29: serie del Zodiaco subida (4c37f640, a767a1c2, a6b09b12) y programada: 7318a3f4 (29/12 08:00), e852885c (29/12 13:00), 53ba780c (30/12 08:00). BTK 2 y 3 movidas a las 19:00.
- 2026-12-29: disposición "fb" en tools/shorts.py (título en y 375-505, escena completa, subtítulos en y 1290): se ve entera con el recorte 4:5 del feed y con los botones de los Reels.
  Re-subidas y cambiadas en las publicaciones programadas: Zodiaco 1-3 (5fa8d108, a70dae9f, ee113335) y BTK 2-3 (0232dc62, 47ae345d). La BTK Parte 1 ya publicada se queda con el diseño viejo.

## Un solo video por historia (2026-12-29, el usuario: "publica en Facebook videos de YouTube que hayan pegado… en un solo video todo, consolidemos lo que se pueda")
- Cada caso nuevo: 1 video vertical de 3-4 min (ya no 3 partes). BTK y Zodiaco se quedan en partes porque ya estaban programados.
- Éxitos de YouTube consolidados (1 video cada uno, disposición "fb"): Poon Lim (Short 899 vistas), Hachiko (857), motor premium (756, 74 % visto),
  Oklo / central nuclear (1.154), cables de 1929 / Internet bajo el mar (978), microondas chocolate (871, 91 %), Ada Blackjack (843, 84-111 %).
- Siguientes candidatos: pantalla táctil (661), Violet Jessop (1.092), avión (177 en largo), aire acondicionado (138), Tom Neale (329 min), Callahan (220 min).

### Éxitos de YouTube consolidados (29/12, un solo video de 3-4 min, LAYOUT "fb")
| Video | Media vidIQ | postId | Cuándo (México) |
|---|---|---|---|
| Central nuclear | d644562f | fb240aef | publicado 29/12: https://www.facebook.com/reel/1056070657572664 |
| Ada Blackjack | 745754b7 | d9e30cf1 | 30/12 13:00 |
| ~~Microondas~~ → Violet Jessop | 21a6465d | 6c385781 | 31/12 08:00 |
| ~~Internet bajo el mar~~ → Steven Callahan | acad32c8 | ff802e93 | 31/12 13:00 |
| Poon Lim | d27543db | 32ee29d6 | 01/01 08:00 |
| Hachiko | 1adb93a2 | 46a2e72b | 01/01 13:00 |
| ~~Motor~~ → Tom Neale | 0488b0af | f8fbf05a | 02/01 08:00 |
Plan de rescate (29/12): la página solo publica casos reales e historias reales; los "cómo funciona" se cambiaron. Siguientes historias para 08:00/13:00: Selkirk, Onoda, Shackleton, Juliane Koepcke, Alvarenga, mineros de Atacama, cueva de Tailandia.
