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
