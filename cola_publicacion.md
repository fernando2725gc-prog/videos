# Cola de publicación en YouTube (vía vidIQ)

Plan (pedido por el usuario el 2026-12-28, desde el 2026-12-29): **1 video largo TODOS los días + 2 Shorts todos los días**, en público y programados.
- Video largo: **08:00** hora de México (America/Mexico_City) del día siguiente a su producción. Lunes "cómo funciona"; martes a domingo "casos reales". Cada largo deja 2 Shorts en la cola.
- Shorts: **13:00** y **19:00** del mismo día, y desde el 2026-12-30 son **los 2 Shorts del largo de ese día** (plan de rescate). La tabla de espera de abajo queda de reserva.
- Se programan con `privacyStatus` "public" + `publishAt`: el video sube privado y YouTube lo hace público a esa hora.
- Límite: 3 subidas a YouTube al día (vidIQ gratis y canal sin verificar). Una corrida diaria = 3 subidas, nada más.

## Shorts en espera (FIFO: cada día se programan los 2 primeros y se borran de aquí)
Los Shorts nuevos se suben a la biblioteca de vidIQ (`vidiq_video_upload`), se crea su borrador
SIN publicar (`vidiq_social_post_draft_create`) y su postId se añade AL FINAL de esta lista.

| postId | Short | Nota |
|---|---|---|
| 597eb0ca-9901-42f4-aa4f-701874c51fae | Submarino: ¿cómo baja sin motor? | cinemático + gancho de pregunta + cierre en bucle (con enlace al largo) |
| 17afb642-7e18-480b-bbdb-c516ee88366c | Submarino: ¡crac! a 9.000 m (Trieste) | cinemático + gancho de pregunta + cierre en bucle (con enlace al largo) |
| 3663aa18-9f3b-46d0-a380-1719eda51842 | Submarino: un submarino en una botella | cinemático + gancho de pregunta + cierre en bucle (con enlace al largo) |
| ff7742f9-c217-4c77-969a-619876068558 | Submarino: ¿flotaba con gasolina? | cinemático + gancho de pregunta + cierre en bucle (con enlace al largo) |
| 770b1aa4-ed9a-4162-87b7-f51da00bcf67 | BTK: un disquete lo delató | caso real + gancho de pregunta (con enlace al largo NpC1STvFOGg) |
| f2f97ede-388d-4216-aa92-8587eda6d768 | BTK: la policía le mintió | caso real + gancho de pregunta (con enlace al largo NpC1STvFOGg) |
| fda64299-f192-4a94-9baa-dd406b7635a8 | BTK: ¿tus fotos dicen dónde estabas? | caso real + gancho de pregunta (con enlace al largo NpC1STvFOGg) |
| 92d4f9d5-c4fe-4a31-9a16-e8eaa5a829df | BTK: el ADN de tu familia | caso real + gancho de pregunta (con enlace al largo NpC1STvFOGg) |
| 2d184d54-a1b6-4b03-a7e5-bfe238817578 | Zodiaco: 51 años sin leerse | caso real + gancho de pregunta (con enlace al largo Dk7Ipc4tCn8) |
| a4d16d35-096b-4de2-b88b-2d168521313f | Zodiaco: la pareja que lo descifró | caso real + gancho de pregunta (con enlace al largo Dk7Ipc4tCn8) |

### Reserva: Shorts de historias (plan del 2026-12-26: solo se usan si la cola de arriba queda vacía)
Los Shorts nuevos de "cómo funciona" se añaden al final de la tabla de ARRIBA, no aquí.

| postId | Short | Nota |
|---|---|---|
| c38efd1d-faec-4134-bbbf-8a9d460429f1 | Callahan: ¿qué lo salvó tras 76 días? | gancho de pregunta + ilustración IA |
| fb799244-0f7f-41f7-825d-3be311d5c7bf | Selkirk: las ratas y los gatos | estilo cinemático + gancho de pregunta |
| 6e5f3b21-7d92-4359-9656-0223b32e5025 | Selkirk: ¿tuvo razón? | estilo cinemático + gancho de pregunta |
| 6aab7d46-77fd-4498-8192-481e1c79ec80 | Tom Neale: el muelle de seis meses | cinemático + gancho de pregunta + cierre en bucle |
| e647f48d-2bab-4aa2-aa80-715292650931 | Tom Neale: una familia naufragó en su isla | cinemático + gancho de pregunta + cierre en bucle |


## Programado
| Fecha | 08:00 largo | 13:00 Short | 19:00 Short |
|---|---|---|---|
| 2026-12-03 | Violet Jessop (fm0ryJyhSKQ) | Juliane: cayó 3.000 m (5NLRpKpiOVI) | Shackleton: hielo (hUQJkBNV26Q) |
| 2026-12-04 | Aire acondicionado (Jpapbb5asYU) | Juliane: la frase (gWQnIgF_VQc) | — (Shackleton no se publicó; sigue en cola) |
| 2026-12-05 | Apolo 13 (i7Y-oUOy2lQ) | Shackleton: 1.300 km bote (0U7rd-yHn_8) | Juliane: 11 días (b5DcqjlcPBc) |
| 2026-12-06 | Cómo vuela un avión (XEvXf1SIH-c), a las 09:00 por un reinicio de la sesión | Shackleton: 100 años después (MikhhQTyrd4) | Violet: el bebé del bote 16 (UVjt6Bbff1Q) |
| 2026-12-07 | Hiroo Onoda (FJqTit_j1ok) | Violet: las hélices del Britannic (bWi-pNVJLGw) | Aire: la caja caliente (pP_FgA0RxwU) |
| 2026-12-08 | Microondas: v6YeBbau22c (08:00) | Aire 16 grados: gNisummYl4Q (13:00) | Apolo cinta: _zQc5Eioh6w (19:00) |
| 2026-12-09 | Los 33 de Atacama: UCDlDRkamKM (08:00) | Apolo frase: y1GsPilx9FA (13:00) | Avión mito: tu33ZR9-oYk (19:00) |
| 2026-12-10 | Central nuclear: _wiw58HFL9c (08:00) | Avión Gimli: vfbQYKe5aMw (13:00) | Onoda folletos: RZ9cdUQ8bWg (19:00) |
| 2026-12-11 | Cueva de Tailandia: 1sYrhe4mE1o (08:00, miniatura v2) | Onoda orden (2b83782e): no se publicó, sigue en cola | Microondas mito (e31fd191): no se publicó, sigue en cola |
| 2026-12-12 | Internet bajo el mar: x9EKky1axjQ (08:00) | — (no se programó) | — (no se programó) |
| 2026-12-13 | Ada Blackjack: qbRWOVamQlA (08:00) | Onoda orden: dac3Klzr8Rs (13:00) | Microondas mito: UPBA_vSW4fI (19:00) |
| 2026-12-14 | GPS: inOOIFAAJzA (08:00) | Microondas chocolate: Pth8m4Uh_-I (13:00) | Atacama 17 días: i4CpdW0htAc (19:00) |
| 2026-12-15 | Alvarenga: vD9SEO-E_Ys (08:00, miniatura v3 + título "Cómo sobrevivió…") | Atacama cápsula: IffO-aEQMcc (13:00) | Central nuclear nubes: fKkpwxMu0Z8 (19:00) |
| 2026-12-16 | Pantalla táctil: 3GK3EPchs4s (08:00) | Central nuclear Oklo: ePbU1BigXDQ (13:00) | Cueva 9 días: eNpzrvD9VBk (19:00) |
| 2026-12-17 | Poon Lim: mX0fEBQec6s (08:00, miniatura v3 + título "Cómo sobrevivió…") | Cueva plan: JVyO6Qd7dO0 (13:00) | Internet tiburón: Mt7aGqkA79M (19:00) |
| 2026-12-18 | Motor de un auto: r1x57MC-ecY (08:00) | Internet cables 1929: v5uSvHGUZ2A (13:00) | Ada sola: UnkabUUOoKM (19:00) |
| 2026-12-19 | Hachiko: YLwwBdfRMrw (08:00) | Ada primera pregunta: Y9IzQyzkzL0 (13:00) | GPS satélite: fN3ocixBTxU (19:00) |
| 2026-12-20 | Vacunas: 3ltU_fjEQYs (10:00, el reinicio del servidor impidió las 08:00) | GPS sin Einstein: kSQRp1QV3Ds (13:00) | Alvarenga agua: iyuIB9N5HfU (19:00) |
| 2026-12-21 | Steven Callahan: 3wk4_PR7AYA (08:00) | Alvarenga palmeras: GVjwLtit1ns (13:00) | Pantalla táctil salchicha: dJvXOf0RXYI (19:00) |
| 2026-12-22 | Rascacielos: _zXju3cYWTA (08:00, estilo cinemático) | Pantalla táctil apretar: gIgWeB1GpLU (13:00) | Poon Lim tiburón: RSut_b7Dt9A (19:00) |
| 2026-12-23 | Alexander Selkirk: 3VUXSQnF-N0 (08:00, estilo cinemático + pregunta a mitad del video) | Poon Lim barco: MWnidBCo6Xo (13:00) | Motor premium: D327AtT53qc (19:00) |
| 2026-12-24 | Pago con tarjeta: VNOCTdZLCX8 (08:00, cinemático + Shorts en bucle) | Motor no son explosiones: f93FtWZGyiM (13:00) | Hachiko vivo y estatua: yOuE9ZYfpFY (19:00) |
| 2026-12-25 | Tom Neale: ftzdAHy_W3k (08:00, subtítulos palabra a palabra en el largo) | Hachiko último deseo: 84IjQD36bqg (13:00) | Vacunas 22 niños: 0MbsJs5MwXk (19:00) |
| 2026-12-26 | Inodoro: zX77d3DxXrA (08:00, voz Jorge + miniatura "NO EMPUJA / JALA") | Vacunas gripe: 1pljNPxAcWs (13:00) | Callahan 43 días: hmN__Cw2cUg (19:00) |
| 2026-12-27 | (domingo: sin largo, plan nuevo) | Rascacielos Citicorp: yWWuMFjjN0s (13:00) | Rascacielos Taipei 101: prwALlO7RWg (19:00) |
| 2026-12-28 | Submarino: ptUSIZkXBks (08:00, gancho Trieste 1960 + miniatura v5 rediseñada "SE LLENA / DE AGUA") | Tarjeta chip: pi41qAU-fnU (13:00) | Tarjeta plancha IBM: rfc3eq_c2l8 (19:00) |
| 2026-12-28 (extra) | BTK (caso real, pedido del usuario): NpC1STvFOGg (publicado ya a las 11:32 por pedido del usuario; estaba a las 18:00) | | |
| 2026-12-29 | Zodiaco: https://youtu.be/Dk7Ipc4tCn8 (08:00) | Inodoro ¿empuja o jala?: https://youtu.be/kaMFfsmRaiQ (13:00) | Inodoro ¿por qué bajar la tapa?: https://youtu.be/5qml8maqrjY (19:00) |
| 2026-12-30 | Golden State Killer (XnPbRV44Xhc, programado 08:00, v2 con gráficos nuevos) | Short "No estaba en ninguna base" (nVYtdbT0ZXI, 13:00) | Short "¿Un hisopo en una puerta?" (_U9Q4lpFAAg, 19:00) |
| 2026-12-31 | Museo de Antropología: https://youtu.be/myqlZkdZdOI (08:00, miniatura A "ESTABAN EN / UN CLÓSET") | Short "Entraron por un ducto de aire": https://youtu.be/e6DIgxBLoeE (13:00) | Short "¿Por qué nadie las compró?": https://youtu.be/vM_ct9jxJZY (19:00) |
| 2027-01-01 | SIN PUBLICACIÓN (el worker de la sesión se reinició a mitad de la llamada de las 08:10 UTC y el largo no llegó a publicarse) | — | — |
| 2027-01-02 | La fuga del Altiplano: https://youtu.be/kVRr8UNAneE (08:00) | Short "La celda tenía cámara 24 horas": https://youtu.be/isEjRoMa7sA (13:00) | Short "¿Una moto bajo la cárcel?": https://youtu.be/iBZbnoD-d2E (19:00) |
| 2027-01-03 | El robo al Banco Río de Acassuso: borrador b5c9d8f9-8a39-4295-835d-1ad177ff3458 (rev 79f9d125) LISTO con publishAt 08:00, miniatura 827293fa; se publica a las 08:20 UTC del 2/1 con trig_01CbQPimPpzg7FogZpNs7c6o (cupo del 1/1 agotado) | Short "300 policías y adentro no había nadie": upload 304d8b35-edc1-4636-a34f-845642aef189 (13:00) | Short "¿Dos botes por debajo de la ciudad?": upload 29cff200-cf6f-49d5-aaee-c0bd1501fab2 (19:00) |

## Cola de Facebook (página La Pista Clave, 08:00 · 13:00 · 19:00 México, a la par de YouTube)
Desde el 29/12: a las 19:00 el caso del día (un solo video); a las 08:00 y 13:00, éxitos de YouTube consolidados en un solo video vertical. Desde el 03/01, 3 pilares: 08:00 cómo funciona (en la biblioteca de vidIQ ya están microondas 0826436b, internet bajo el mar a46c5d95 y motor a0c51fa2), 13:00 historia real, 19:00 caso real.
| Fecha | 08:00 | 13:00 | 19:00 |
|---|---|---|---|
| 2026-12-28 | — | — | BTK Parte 1 (publicada 18:40: https://www.facebook.com/reel/1064967633318516) |
| 2026-12-29 | Zodiaco Parte 1 (7318a3f4) · extra: Central nuclear publicada al momento (https://www.facebook.com/reel/1056070657572664) | Zodiaco Parte 2 (e852885c) | BTK Parte 2 (062f590b) |
| 2026-12-30 | Zodiaco Parte 3 (53ba780c) | Inodoro, cómo funciona (0b707a0e) | BTK Parte 3 (6a22d10b) |
| 2026-12-31 | Violet Jessop (6c385781) | Steven Callahan (ff802e93) | Golden State (511045ae, programado; video v2 con gráficos nuevos, publicationId e2bdf442) |
| 2027-01-01 | Poon Lim (32ee29d6) | Hachiko (46a2e72b) | Museo de Antropología: PROGRAMADO (postId b656ef5d-1f70-43f3-873e-1d0594f13c09, publicationId dcc27ea7) |
| 2027-01-02 | Tom Neale (f8fbf05a) | Ada Blackjack (d9e30cf1) | La fuga del Altiplano: borrador 91997465 RECHAZADO (la página perdió la conexión con vidIQ, `connectionActive: false`); video subido 477409c2 |
| 2027-01-03 | (pendiente) | (pendiente) | El robo al Banco Río: video subido 20bc3a2c-1e5c-44b3-b0f3-8ace4f0a60c8, SIN borrador (la página sigue con `connectionActive: false`; solo el usuario puede reconectarla) |
