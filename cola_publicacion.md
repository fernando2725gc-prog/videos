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
| 819cf54a-6558-4df6-bc90-e6b78b6acfe3 | Juliane: "Cayó 3.000 metros…" | falló por límite de YouTube: reintentar con publicationIds fdaccad6-5711-40c5-9aba-16ddffd993c0 tras poner publishAt nuevo |
| 07a00ac2-9e24-455c-8f1c-5bbc15f2e2e5 | Shackleton: atrapados en el hielo | |
| 9aa04be8-71cb-402e-9a12-7764916d8b00 | Juliane: la frase que la salvó | |
| c955fc9f-82d5-4af3-9cfa-d267d8918dd4 | Shackleton: 1.300 km en un bote | |
| 16d0b4b1-7e13-4969-85de-85014999750b | Juliane: 11 días sola | |
| f2f72d54-44b2-481d-b475-c43507c7db86 | Shackleton: 100 años después | |

## Programado
| Fecha | 08:00 largo | 13:00 Short | 19:00 Short |
|---|---|---|---|
