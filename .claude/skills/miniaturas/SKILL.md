---
name: miniaturas
description: Diseñar, revisar y probar las miniaturas de "Mente en sistema" como un diseñador gráfico profesional (pycairo + Anton). Úsala SIEMPRE antes de escribir o cambiar historias/<slug>/miniatura.py, para cualquier miniatura A/B, y al revisar una miniatura ya hecha.
---

# Miniaturas de nivel profesional (Mente en sistema)

La miniatura decide la mayoría de los clics y el espectador decide en menos de un segundo, casi siempre en un celular.
YouTube elige al ganador de "Probar y comparar" por **tiempo de visualización**, no por clics: una miniatura que engaña pierde.
Base: skill `social-media-skills:thumbnail-design` (marco CLICK), adaptada a nuestro canal.

## 1. Antes de dibujar: la promesa (escríbela en un comentario al inicio de miniatura.py)
"Este video muestra [qué] revelando [el mecanismo o la pista]."
- **La miniatura MUESTRA, el título CUENTA. Nunca repiten palabras.** Ej.: título "Cómo atraparon a BTK después de 31 años | Caso real"
  + miniatura con el disquete brillando y "UN DISQUETE". Título "¿Cómo funciona un SUBMARINO? Bajaron a 11.000 METROS en 1960"
  + miniatura "SE LLENA / DE AGUA".
- Piensa 3 conceptos distintos (emoción, objeto solo, antes/después) y elige 2 para A y B. Cambia UNA variable entre A y B
  (el texto, o la cara, o el color), para saber qué funcionó.

## 2. Composición (reglas duras)
- **UN punto focal** (máximo 2 elementos héroe) que ocupe 45-65 % del ancho. Se puede recortar contra el borde: da escala.
- **Texto**: 0-4 palabras en Anton, 1.ª línea blanca y 2.ª amarilla, contorno negro grueso (ow ≥ 24), 20-30 % del cuadro,
  arriba a la izquierda. Nunca frases.
- **Contraste de LUZ, no solo de color**: objeto oscuro sobre fondo claro o al revés. Debe leerse en gris
  (prueba automática ≥ 0,20). Regla 60-30-10: 60 % fondo, 30 % objeto, 10 % acento (amarillo, cian o rojo).
- **Un elemento que dirige la mirada** (flecha roja gruesa curva o la mirada de la cara) que una el texto con la pieza clave.
  La flecha apunta a algo concreto, nunca al vacío.
- **Zonas seguras**: nada importante abajo a la derecha (duración) ni en el 15 % inferior.
- Evita que domine el rojo con blanco: es el color de la interfaz de YouTube y la miniatura se funde.
- Fondo simple: rayos o degradado, con viñeta 0,35-0,5 para que el centro brille.
- Cara: solo el `Explicador` o caras genéricas; nunca personas reales ni caras de criminales o víctimas (siluetas).

## 3. Fórmulas por formato
- **Cómo funciona (v5)**: fondo brillante (naranja en A, azul en B), objeto SÓLIDO y oscuro con la pieza clave brillando
  (cian o dorado), flecha roja, mito roto en 2 líneas. Ej.: `historias/submarino/miniatura.py`, `historias/inodoro/miniatura_v5.py`.
- **Casos reales (v6)**: fondo oscuro azul tinta con un foco cálido detrás; **silueta** negra del sospechoso (`silueta()` de
  `kit/miniatura.py`) a un lado; la **pista** que lo resolvió grande y brillando al otro (disquete, huella, hélice de ADN,
  cifrado); 2 líneas Anton (blanca + amarilla) con la pista o la cifra, que no repitan el título; opcional una cinta de
  "CASO REAL" pequeña arriba a la izquierda. B: cambia solo el texto o pon el `Explicador` en shock en lugar de la silueta.
- **Supervivencia (v3)**: lugar enorme, persona pequeña, duración gigante en amarillo.

## 4. Control de calidad (obligatorio antes de entregar)
```bash
python3 historias/<slug>/miniatura.py
python3 tools/miniatura_qa.py <slug> --texto "TEXTO DE A" --texto-b "TEXTO DE B"
```
Abre `salida/<slug>/qa_miniatura.jpg`: la miniatura dentro de un feed de YouTube (modo oscuro y claro) junto a las
anteriores del canal, a 168 px y en gris. Corrige todo aviso (contraste BAJO, zona de duración OCUPADA, REPITE el título,
más de 4 palabras) y repite. Pregúntate como diseñador: ¿se entiende en 1 segundo a 168 px? ¿destaca frente a las vecinas?
¿cumple el video lo que promete?

## 5. Entregar y probar
- `miniatura.jpg` se sube con el largo; `miniatura_b.jpg` la carga el usuario en "Probar y comparar" (Studio, gratis).
- Apunta en `mejoras.md` qué variable cambia entre A y B. Nunca inventes un CTR: solo datos reales de YouTube o vidIQ.
