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
| f2f72d54-44b2-481d-b475-c43507c7db86 | Shackleton: 100 años después | |
| 3ab58dda-924d-4949-a459-1945e2c20882 | Violet: el bebé del bote 16 | |
| fb366ea4-2801-4312-9ed3-7520eb778b9a | Violet: las hélices del Britannic | |
| 390473f7-fcc9-44cc-90a4-b811476d5bb0 | Aire acondicionado: la caja caliente | |
| 341e4e69-922b-4692-b6c2-4cab19f0c3e7 | Aire acondicionado: el error de los 16 grados | |
| c70bd0c5-0a1e-473c-b7b9-1a7671ece699 | Apolo 13: la cinta adhesiva | |
| 02a7e66e-4004-487a-8e9d-c806bb8446f2 | Apolo 13: la frase que nunca se dijo | |

## Programado
| Fecha | 08:00 largo | 13:00 Short | 19:00 Short |
|---|---|---|---|
| 2026-12-03 | Violet Jessop (fm0ryJyhSKQ) | Juliane: cayó 3.000 m (5NLRpKpiOVI) | Shackleton: hielo (hUQJkBNV26Q) |
| 2026-12-04 | Aire acondicionado (Jpapbb5asYU) | Juliane: la frase (gWQnIgF_VQc) | — (Shackleton no se publicó; sigue en cola) |
| 2026-12-05 | Apolo 13 (i7Y-oUOy2lQ) | Shackleton: 1.300 km bote (0U7rd-yHn_8) | Juliane: 11 días (b5DcqjlcPBc) |
