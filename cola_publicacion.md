# Cola de publicación en YouTube (vía vidIQ)

Plan diario (aprobado por el usuario): **1 video largo + 2 Shorts al día**, en público y programados.
- Video largo: **08:00** hora de México (America/Mexico_City) del día siguiente a su producción.
- Shorts: **13:00** y **19:00** del mismo día.
- Se programan con `privacyStatus` "public" + `publishAt`: el video sube privado y YouTube lo hace público a esa hora.
- Límite: 3 subidas a YouTube al día (vidIQ gratis y canal sin verificar). Una corrida diaria = 3 subidas, nada más.

## Shorts en espera (FIFO: cada día se programan los 2 primeros y se borran de aquí)
Los Shorts nuevos se suben a la biblioteca de vidIQ (`vidiq_video_upload`), se crea su borrador
SIN publicar (`vidiq_social_post_draft_create`) y su postId se añade AL FINAL de esta lista.

| postId | Short | Nota |
|---|---|---|
| 341e4e69-922b-4692-b6c2-4cab19f0c3e7 | Aire acondicionado: el error de los 16 grados | |
| c70bd0c5-0a1e-473c-b7b9-1a7671ece699 | Apolo 13: la cinta adhesiva | |
| 02a7e66e-4004-487a-8e9d-c806bb8446f2 | Apolo 13: la frase que nunca se dijo | |
| 7b3ae020-c3f8-41e9-bda0-74ea1056e7af | Avión: el mito del mismo tiempo | |
| ae1aa347-3085-4839-8921-1308888fdaae | Avión: el planeador de Gimli | |
| 5b9f2d03-8fec-453b-97eb-644ca3ee31bf | Onoda: la guerra terminó y él no lo creyó | |
| 2b83782e-ef1c-4f11-87b5-92307b19e052 | Onoda: la orden que lo detuvo | |
| e31fd191-01b7-4a6b-9f00-9d9f40572114 | Microondas: el mito de adentro hacia afuera | |
| 5deeaeba-0684-49ae-988d-3ef9c0876756 | Microondas: la velocidad de la luz con chocolate | |

## Programado
| Fecha | 08:00 largo | 13:00 Short | 19:00 Short |
|---|---|---|---|
| 2026-12-03 | Violet Jessop (fm0ryJyhSKQ) | Juliane: cayó 3.000 m (5NLRpKpiOVI) | Shackleton: hielo (hUQJkBNV26Q) |
| 2026-12-04 | Aire acondicionado (Jpapbb5asYU) | Juliane: la frase (gWQnIgF_VQc) | — (Shackleton no se publicó; sigue en cola) |
| 2026-12-05 | Apolo 13 (i7Y-oUOy2lQ) | Shackleton: 1.300 km bote (0U7rd-yHn_8) | Juliane: 11 días (b5DcqjlcPBc) |
| 2026-12-06 | Cómo vuela un avión (XEvXf1SIH-c), a las 09:00 por un reinicio de la sesión | Shackleton: 100 años después (MikhhQTyrd4) | Violet: el bebé del bote 16 (UVjt6Bbff1Q) |
| 2026-12-07 | Hiroo Onoda (FJqTit_j1ok) | Violet: las hélices del Britannic (bWi-pNVJLGw) | Aire: la caja caliente (pP_FgA0RxwU) |
| 2026-12-08 | Microondas (borrador 0743c34f, se publica tras reiniciar el límite a las 02:00) | 341e4e69 (pendiente) | c70bd0c5 (pendiente) |
