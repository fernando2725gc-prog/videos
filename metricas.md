# Métricas y mejoras (registro evolutivo)

Cada lunes: números de la semana, qué se aprende y UNA cosa que se cambia para probar. Fuente: `vidiq_channel_analytics` (YouTube Analytics). Desde el 27/08/2026 YouTube cuenta la vista desde el primer fotograma: para comparar, usar `engagedViews`.

## 2026-12-11 · revisión inicial (1-11 dic, 20 créditos)

**Totales**: unas 4.400 vistas, unos 2.000 engaged, 6 suscriptores nuevos.

**Quién nos ve**
- 59 % mujeres. 25-34 años: 49 %; 35-44: 35 %; 45-54: 14 %.
- Países (vistas): México 897, EE. UU. 803 (hispanos), Argentina 333, Colombia 293, Ecuador 239, Perú 184, España 172, Venezuela 167, Chile 91.

**Qué funciona**
| Video | Tipo | Vistas | Engaged | Subs |
|---|---|---|---|---|
| Juliane: cayó 3.000 m (5NLRpKpiOVI) | Short historia | 1.200 | 592 | 1 |
| Violet: hélices del Britannic (bWi-pNVJLGw) | Short historia | 1.076 | 470 | 2 |
| Violet: el bebé del bote 16 (UVjt6Bbff1Q) | Short historia | 1.006 | 479 | 2 |
| Aire 16 grados (gNisummYl4Q) | Short cómo funciona | 322 | 100 | 0 |
| Apolo cinta (_zQc5Eioh6w) | Short historia | 146 | 50 | 0 |
| Cómo vuela un avión (XEvXf1SIH-c) | Largo cómo funciona | 130 | 79 | 1 |
| Aire acondicionado (Jpapbb5asYU) | Largo cómo funciona | 79 | 25 | 0 |
| Violet Jessop (fm0ryJyhSKQ) | Largo historia | 13 | 8 | 0 |
| Apolo 13 / Onoda | Largo historia | 2 / 2 | — | 0 |

**Tráfico de los videos largos**: videos sugeridos 165 vistas (retención 51 %, unos 5 min de media), suscriptores 139, búsqueda 4, **página principal 0**. YouTube no está mostrando los largos en el inicio: la miniatura no consigue clics en las pocas impresiones que recibe.

**Conclusiones**
1. Los Shorts con una persona en peligro y carga emocional (una niña que cae, una mujer y un bebé) multiplican por 3 a 8 a los demás.
2. Los largos retienen bien cuando alguien entra (más del 50 %), así que el cuello de botella es el clic: miniatura y título.
3. Las miniaturas antiguas repetían el mismo esquema: personaje pequeño de cuerpo entero, expresión suave y fondo oscuro. A tamaño de celular la cara no se ve.
4. El público (mujeres de 25-44 años de México, EE. UU., Argentina y Colombia) responde a historias humanas y familiares más que a lo técnico.

**Cambios aplicados**
- Miniaturas v2 (`kit/miniatura.py`): cara gigante con borde blanco de recorte, emoción extrema, fondo con luz, máximo 3-4 palabras que complementan el título, prueba de celular `_movil.jpg`, y una versión B para "Probar y comparar".
- Cueva de Tailandia (se publica el 11/12 a las 08:00): sale ya con la miniatura v2 ("9 DÍAS / A OSCURAS", cara grande con lágrimas). La versión B ("12 NIÑOS / ATRAPADOS") está en `salida/cueva-tailandia/miniatura_b.jpg`.
- `historias.md`: primero historias con protagonista mujer o carga familiar (Ada Blackjack, Hachiko).
- Títulos: empezar por la persona y la emoción o la cifra.

- 11/12: miniatura del largo de Violet Jessop (fm0ryJyhSKQ) cambiada a la v2 ("3 DESASTRES / SOBREVIVIÓ"). Antes del cambio llevaba 13 vistas y 8 engaged en 9 días. Las v2 de Apolo 13 y Onoda están en `miniaturas/`, listas por si el usuario las aprueba.

**Qué medir el próximo lunes (14/12)**: vistas de la cueva (miniatura v2) frente a Atacama y Onoda (v1) en sus primeros 4 días; vistas desde la página principal de los largos; suscriptores por cada 1.000 vistas; vistas diarias de Violet después del cambio de miniatura.

**Pendiente del usuario (opcional)**: conectar la extensión de vidIQ en el navegador para leer el CTR de cada miniatura y las horas en que está conectado el público.

## Benchmarking de la competencia (2026-12-13, 20 créditos de vidIQ)

Consultas: búsqueda de canales sin rostro de historias reales en español, videos "outlier" de *historia real de supervivencia* y de *cómo funciona explicado* (canales de menos de 500 mil suscriptores), y canales parecidos al nuestro.

**Videos de supervivencia que explotaron (vistas frente a la media de su canal)**
| Video | Canal (suscr.) | Vistas | Veces su media | Duración |
|---|---|---|---|---|
| Cómo sobrevivió 8 años en una isla desierta \| Historia real de supervivencia | TELLUS (2 mil) | 630 mil | x697 | 22:52 |
| LOS ABANDONARON en una ISLA durante 15 AÑOS: Una Historia REAL de Supervivencia | LÍMITE HUMANO (846) | 510 mil | x2009 | 17:59 |
| Cómo sobrevivieron 6 adolescentes solos en una isla abandonada | TELLUS (2 mil) | 164 mil en 1 semana | x95 | 26:03 |
| Cómo OLVIDARON los PIRATAS a su COMPAÑERO 3 AÑOS en una ISLA | Ruta Pirata (3,4 mil) | 136 mil | x19 | 32:44 |
| Sobrevivir 2 Años Escondido en el Desierto (Historia Real) | Si Todo Cae (2,8 mil) | 102 mil | x18 | 21:36 |
| ¿Cómo Funciona un Aire Acondicionado? Explicado en 8 Minutos | ¿Cómo Funciona? (2,4 mil) | 364 mil | x17 | 7:25 |
| Cómo FUNCIONA REALMENTE el DINERO (Explicado Fácil) | Don Carlos Invierte (62 mil) | 89 mil | x14 | 25:49 |

**Patrones**
1. **Canales pequeños sí explotan**: varios tienen menos de 3 mil suscriptores. El tema y el empaque deciden, no el tamaño del canal.
2. **Tema ganador**: aislamiento con una duración enorme (años o meses solo en una isla, desierto, mar).
3. **Miniatura**: escena ancha y dramática del lugar con la persona pequeña; la DURACIÓN enorme ("15 AÑOS", "8 AÑOS SOLO", "15 MESES SOLOS", "2 AÑOS ESCONDIDOS"); etiqueta roja "HISTORIA REAL" arriba a la izquierda. Casi ninguna usa una cara gigante. En los explicativos gana un muñeco blanco muy parecido a nuestro Explicador, con un texto que rompe un mito ("NO CREA FRÍO") y contraste frío/caliente.
4. **Título**: "Cómo sobrevivió [duración] en [lugar] | Historia real de supervivencia", con 1-2 palabras en mayúsculas.
5. **Duración**: 18-33 min en historias (nosotros 9-10 min). En explicativos funcionan también 7-8 min.
6. **Muchos usan imágenes realistas generadas con IA** (etiqueta de IA de YouTube). Nuestro papel recortado es más distintivo; no hace falta copiarlo.

**Problema de posicionamiento**: vidIQ clasifica a "Mente en sistema" junto a canales de estoicismo y desarrollo personal (los 25 "canales parecidos" son de ese nicho). El nombre del canal no dice de qué va y YouTube no sabe a quién recomendarlo. Hay que reforzar el nicho en la descripción del canal, el banner, las listas de reproducción y las palabras clave (esto lo cambia el usuario en YouTube Studio).

**Cambios aplicados**
- `kit/miniatura.py`: fórmula v3 (`corner_tag` y escena ancha + duración), ejemplo en `historias/ada-blackjack/miniatura_v3.py`. En historias de aislamiento la v3 es la versión A y la cara gigante (v2) la B.
- `CLAUDE.md`: patrones de título, objetivo de 12-15 min en historias y la miniatura v3.
- `historias.md`: primero las historias con duración de aislamiento (Alvarenga, 438 días a la deriva desde Chiapas; Poon Lim; Hachiko; Callahan; Selkirk; Tom Neale).
- Voz: muestras para elegir en `salida/voces/comparar_voces.mp4` (edge-tts, gratis). Sin cambio hasta que el usuario elija.

## Auditoría del canal con vidIQ (2026-12-13, 10 créditos)

- **Bloqueo principal**: YouTube clasifica el canal como "Lecciones bíblicas" (vecinos: estoicismo y desarrollo cristiano) por los videos subidos antes del 1/12. Los 22 suscriptores y casi todas las vistas de Shorts (1.200-1.300 por Short) vienen de ese contenido. Por eso las historias se muestran a un público que no hace clic.
- Largos (11/11-10/12): 657 vistas, duración media 4:43 (43,7 %). Fuentes: sugeridos 61 %, inicio y suscripciones 21 %, búsqueda casi nada.
- **En nuestro canal los explicativos rinden más que las historias**: avión 148 vistas (retención final 42 %, mejor que el 53 % de videos parecidos), aire acondicionado 97, central nuclear 18, microondas 13. Historias: 2-13 vistas, con salidas en los primeros segundos (Apolo 13: 0:03 de media, Shackleton 0:16, Onoda 0:38), aunque son muestras muy pequeñas.
- Shackleton está subido dos veces (YGjw4jpCXqI y LdFpEottbPg).
- Seis Shorts del 1/12 llevan el hashtag mal escrito `#datoscurisos`.
- Ajustes para hacer en YouTube Studio: `canal_youtube.md` (descripción, palabras clave, ocultar en privado lo de Biblia y estoicismo, duplicado, hashtag, listas, tráiler).
- vidIQ no permite cambiar la descripción del canal ni crear listas; lo hace el usuario a mano.

## Revisión semanal (lunes 2026-12-14, semana 7-13/12, 20 créditos)

**Top de la semana (vistas / vistas con interacción)**
| Video | Tipo | Vistas | Engaged | Media |
|---|---|---|---|---|
| Violet: las hélices del Britannic (bWi-pNVJLGw) | Short | 1.091 | 478 | 0:18 |
| Aire a 16 grados (gNisummYl4Q) | Short | 1.008 | 444 | 0:24 |
| Avión: Gimli (vfbQYKe5aMw) | Short | 959 | 496 | 0:27 |
| Avión: el mito (tu33ZR9-oYk) | Short | 954 | 457 | 0:24 |
| Apolo: la cinta (_zQc5Eioh6w) | Short | 598 | 195 | 0:20 |
| Apolo: la frase (y1GsPilx9FA) | Short | 591 | 240 | 0:18 |
| Onoda: los folletos (RZ9cdUQ8bWg) | Short | 549 | 200 | 0:23 |
| Aire acondicionado (Jpapbb5asYU) | largo | 56 | 18 | 3:27 |
| Cómo vuela un avión (XEvXf1SIH-c) | largo | 50 | 17 | 5:55 |
| Shackleton (YGjw4jpCXqI) | largo | 33 | 18 | 1:26 |
| Microondas (v6YeBbau22c) | largo | 15 | 7 | 5:11 |
| Atacama (UCDlDRkamKM) / Central nuclear (_wiw58HFL9c) | largo | 7 / 7 | 4 / 5 | 2:27 / 2:39 |
| Onoda (FJqTit_j1ok) | largo | 4 | 3 | 6:06 |
La cueva de Tailandia (miniatura v2, 11/12), Internet bajo el mar (12/12) y Ada Blackjack (13/12) no entran en el top 25 (menos de 2 vistas cada uno en sus primeros días).

**Tráfico de los largos (180 vistas)**: suscripciones 113 (retención 28 %), videos sugeridos 47 (retención 51 %, 4:35 de media), canal 10, búsqueda 3, **página principal 0**.

**Público**: hombres 61 %, mujeres 39 % (antes 59 % mujeres: el público de los Shorts de ciencia es más masculino). 25-34 años 40 %, 35-44 años 26 %. Países: México 1.479, EE. UU. 974, Argentina 566, Colombia 390, España 364, Perú 333.

**Conclusiones**
1. Los Shorts funcionan (unos 550-1.100 vistas cada uno) y los explicativos (aire, avión) rinden igual que las historias más emotivas.
2. Los largos casi no se distribuyen: el 63 % de sus vistas vienen de suscriptores (el público antiguo de Biblia y estoicismo, que abandona pronto) y la página principal sigue en 0. Cuando YouTube los sugiere, retienen bien (51 %).
3. La miniatura v2 (cara gigante) no cambió nada en la cueva: el problema es de distribución y de nicho del canal, no solo de miniatura.

**Cambio de esta semana (uno)**: miniatura v3 (escena ancha + duración enorme + "HISTORIA REAL") y título "Cómo sobrevivió [duración]… | Historia real de supervivencia" en Alvarenga (15/12). Medir el próximo lunes: vistas e impresiones de Alvarenga en 4 días frente a la cueva, Ada y Atacama. Lo que más ayudaría (lo hace el usuario en Studio): `canal_youtube.md`, sobre todo dejar en privado los videos de Biblia y estoicismo, y enlazar cada Short a su video largo ("Video relacionado").

## Revisión semanal (lunes 2026-12-21, semana 14-20/12, 20 créditos)

**Shorts (vistas / con interacción / % visto)**
| Short | Formato | Vistas | Engaged | % visto |
|---|---|---|---|---|
| Central nuclear Oklo (ePbU1BigXDQ, 16/12) | cómo funciona | 1.154 | 602 | 51 % |
| Internet: los cables de 1929 (v5uSvHGUZ2A, 18/12) | cómo funciona | 978 | 534 | 52 % |
| Microondas: chocolate (Pth8m4Uh_-I, 14/12) | cómo funciona | 871 | 389 | 91 % |
| Ada: sola en la isla (UnkabUUOoKM, 18/12) | historia | 843 | 458 | 84 % |
| Microondas: el mito (UPBA_vSW4fI, 13/12) | cómo funciona | 618 | 318 | 32 % |
| Alvarenga, Onoda, Cueva (x2), Poon Lim, Atacama (15-17/12) | historia | 64-116 | 20-44 | 28-91 % |

**Largos**: casi nada (pantalla táctil 14, aire 9, motor 7, Shackleton 6, avión 5, Alvarenga 5, Poon Lim 4, microondas 4). Tráfico de los largos (videoOnDemand): búsqueda 81 vistas pero 5 s de media (no se quedan), sugeridos 37 (39 % visto, 4:14 de media), suscriptores 12, **página principal 0**.

**Público**: hombres 71 %, mujeres 29 %. 25-34 años 31 %, 35-44 años 23 %, 45-54 años 15 %. Países: México 1.422, Argentina 558, EE. UU. 548, España 356, Perú 300, Chile 286, Colombia 270, Venezuela 156.

**Conclusiones**
1. Los Shorts de "cómo funciona" con un dato histórico sorprendente (un reactor nuclear natural de hace 2.000 millones de años, los cables de 1929) son los que más se reparten: 1.000+ vistas. Los Shorts de supervivencia en el mar (Alvarenga, Poon Lim, cueva, Atacama) se quedaron en unas 100.
2. La miniatura v3 (escena ancha + duración) no movió los largos: Alvarenga 5 vistas y Poon Lim 4. Los largos siguen sin salir en la página principal. El único tráfico que retiene es el de "sugeridos" (39 %).
3. El público se volvió más masculino (71 %) y algo mayor (45+ = 33 %), como el de los canales de ciencia.

**Cambio de esta semana (uno)**: los "cómo funciona" llevan un **gancho histórico real** (un suceso con fecha y lugar que explica el porqué técnico, como Oklo o los cables de 1929), en el largo y en los dos Shorts. Empieza con el rascacielos (22/12): el Citicorp Center de 1978. Medir el próximo lunes: vistas de los Shorts del rascacielos frente a la media de los de supervivencia (~100) y de los de ciencia (~900).

## Calificación pedida por el usuario (sábado 2026-12-26, 28/11-25/12, 5 créditos)

- Top 40 videos: unas 19.600 vistas en 4 semanas, **26 suscriptores** y **4 comentarios**. Conversión muy baja (~1 suscriptor por cada 750 vistas).
- **Shorts**: techo de ~600-1.200 vistas cada uno (YouTube los prueba y no los empuja más). Mejores: 5NLRpKpiOVI 1.201, Oklo 1.158, Violet 1.092, Ada 1.059 (111 % visto), cables 1929 1.058. Los de 13-25 s retienen 40-60 %; solo Ada (111 %) y microondas chocolate (91 %) pasan del 90 %.
- **Largos**: casi sin distribución. Avión 177, aire acondicionado 138, BqvtWlJfFoY 113, Onoda 81, Shackleton 62, microondas 60, Callahan 50; todos los demás (Selkirk, rascacielos, tarjeta, Hachiko, Tom Neale…) por debajo de 50. Cuando alguien entra, se queda: 3-7 min de media y 38-58 % visto, que está bien.
- Conclusión: el problema no es la retención sino la **distribución** (YouTube no muestra los largos) y la **conversión** (los Shorts no llevan a suscribirse ni a los largos).

## Revisión semanal (lunes 2026-12-28, semana 21-27/12, 10 créditos: solo quedan 11 hasta el 7/1)

**Top de la semana (vistas / con interacción / min vistos / % visto / suscriptores)**
| Video | Tipo | Vistas | Engaged | Min | % visto | Subs |
|---|---|---|---|---|---|---|
| Poon Lim tiburón (RSut_b7Dt9A) | Short historia | 899 | 440 | 164 | 41 % | 1 |
| Hachiko vivo y estatua (yOuE9ZYfpFY) | Short historia | 857 | 367 | 124 | 37 % | 1 |
| Motor premium (D327AtT53qc) | Short cómo funciona | 756 | 330 | 224 | 74 % | 2 |
| Pantalla táctil apretar (gIgWeB1GpLU) | Short cómo funciona | 661 | 291 | 83 | 30 % | 1 |
| Pantalla táctil salchicha (dJvXOf0RXYI) | Short cómo funciona | 390 | 134 | 59 | 44 % | 0 |
| Tom Neale (ftzdAHy_W3k) | largo | 56 | 33 | **329** | 42 % | 1 |
| Steven Callahan (3wk4_PR7AYA) | largo | 50 | 39 | **220** | 38 % | 0 |

**Fuentes de tráfico (todo el canal)**: feed de Shorts 4.564 vistas (22 s de media); sugeridos 120 vistas pero **649 min** (5:17 de media, 42 %); búsqueda 89 (37 s); suscriptores 23; **del Short al largo (SHORTS_CONTENT_LINKS) solo 2 vistas**; página principal 0.

**Conclusiones**
1. Los Shorts siguen en su techo de 400-900 vistas, ahora también los de historias con un dato fuerte (Poon Lim, Hachiko). El que más retiene es el de motor premium (74 %).
2. Los largos tienen pocas vistas, pero quien entra desde "sugeridos" se queda más de 5 minutos: Tom Neale dio más minutos que cualquier Short.
3. El puente Short → largo no funciona: 4.564 vistas de Shorts dejaron solo 2 vistas en los largos. El enlace de la descripción del Short casi no se ve.

**Cambio de esta semana (uno)**: conectar cada Short con su largo con la función **"Video relacionado"** de YouTube Studio (el enlace aparece encima del título del Short y se puede tocar). vidIQ no puede ponerlo: lo hace el usuario al publicarse cada Short (lista en `relacionados.md`). Además, la última frase de cada Short dice el tema del largo ("el caso completo del Zodiaco está en mi canal"). Medir el lunes 2027-01-04: vistas desde SHORTS_CONTENT_LINKS (hoy 2) y vistas de los largos BTK y Zodiaco.

## Diagnóstico pedido por el usuario (2026-12-28): por qué tenemos muchos videos y pocas vistas
Con los datos del 11/12 al 27/12 (sin gastar créditos: queda 1).
1. **YouTube no sabe de qué es el canal.** Empezó con Biblia y estoicismo, luego supervivencia, luego "cómo funciona" y ahora casos reales; el nombre "Mente en sistema" no lo aclara. Cada cambio de tema reinicia el público al que YouTube prueba los videos. Pendiente del usuario desde el 13/12: `canal_youtube.md` (ocultar Biblia y estoicismo, descripción y palabras clave).
2. **Los largos no reciben impresiones**: página principal 0 vistas en todas las revisiones. Sin CTR no sabemos si es la miniatura o que casi no hay impresiones (falta la pestaña "Alcance" de Studio o la extensión de vidIQ).
3. **Los Shorts no llevan a nada**: 4.564 vistas de Shorts → 2 vistas de largos y ~1 suscriptor por cada 750 vistas. Muchos Shorts eran de temas sueltos sin un largo del mismo público.
4. **Cuando alguien entra, se queda** (sugeridos: 5:17 de media, 42 %). El contenido retiene; el fallo está antes del clic.
5. **Cambiamos demasiado y demasiado seguido** (estilo de dibujo, nicho, fórmula de miniatura cada semana): ningún cambio llega a medirse.
Decisión propuesta: casos reales como nicho principal durante 4 semanas sin cambiar el formato (salvo miniaturas por Probar y comparar), el canal limpio y enfocado en ese tema, cada Short enlazado a su largo, y medir con el CTR de Studio.

## Análisis de audiencia de ambos canales (martes 2026-12-29, pedido del usuario, 15 créditos: quedan 6)

**YouTube, edad y género (15-28/12)**: hombres 65 %, mujeres 35 %. 25-34 años 32 %, 35-44 años 28 %, 45-54 años 17 %, 55-64 años 12 %, 65+ 8 %, menores de 25 solo 3 %. **El 37 % tiene 45 años o más.** Países (última medición, 14-20/12): México, Argentina, EE. UU. (hispanos), España, Perú, Chile, Colombia.

**Facebook (La Pista Clave, 1 día)**: 1 seguidor. Reels: BTK parte 1, 283 vistas y 254 personas alcanzadas en ~15 h (1 reacción); **central nuclear, 228 vistas y 214 personas en ~4 h** (2 reacciones); Zodiaco parte 1, 92 vistas en ~2 h. Sin comentarios ni compartidos todavía.

**Conclusiones**
1. El público real son **hombres latinos de 25 a 54 años, sobre todo de México**: les interesan los robos y fugas famosos, la tecnología que hay detrás (motores, aviones, energía) y los casos de su propio país, más que las historias lejanas de supervivencia en el mar (Alvarenga, Poon Lim: ~100 vistas por Short).
2. Lo que mejor funciona en las dos plataformas es la **curiosidad con un suceso real** (Oklo, los cables de 1929, el chocolate en el microondas, la gasolina premium). En Facebook, el explicativo de la central nuclear sacó unas 3 veces más vistas por hora que el caso BTK.
3. Facebook ya reparte los Reels a gente que no sigue la página (200-250 personas por Reel el primer día): el problema no es el alcance inicial sino convertirlo en seguidores (1).

**Cambios (uno por canal)**
- YouTube: los casos de **México y Latinoamérica** pasan al frente de la cola (Museo de Antropología 1985, fuga del Chapo 2015, robo del Banco Río 2006) y los lunes de "cómo funciona" pasan a ser **la ciencia que atrapa criminales** (huellas dactilares con el caso de Vucetich en Argentina, el polígrafo, la caja negra), para que los dos formatos hablen del mismo tema y YouTube entienda el canal.
- Facebook: 3 pilares por horario (08:00 cómo funciona con suceso real, 13:00 historia real, 19:00 caso real) y el inodoro el 30/12 a las 13:00.
- Medir el lunes 2027-01-04: vistas por hora de cada Reel según el pilar; seguidores nuevos de la página.
