# Lista de historias

Estados: `pendiente`, `hecha (fecha)`. La sesión automática toma la primera `pendiente`.

Orden ajustado el 2026-12-11 por las métricas (`metricas.md`): el público es 59 % mujeres de 25-44 años y los Shorts que más funcionaron fueron los de Juliane y Violet. Van primero historias con protagonista mujer o con mucha carga emocional familiar (Ada Blackjack, Hachiko).

Orden ajustado otra vez el 2026-12-13 por el benchmarking (`metricas.md`): en español explotan las historias de **aislamiento con una duración enorme** ("8 años solo en una isla", "15 meses solos"). Van primero las que tienen esa cifra (días o años a la deriva o aislado), con preferencia por las ligadas a México o Latinoamérica.

| # | Historia | Gancho | Estado |
|---|---|---|---|
| 1 | Juliane Koepcke (1971) | Cayó 3.000 m sobre el Amazonas y sobrevivió 11 días sola | hecha (2026-12-01) |
| 2 | Shackleton y el Endurance (1914-1916) | 28 hombres atrapados en la Antártida y volvieron todos | hecha (2026-12-01) |
| 3 | Violet Jessop | Sobrevivió al Titanic, al Britannic y al choque del Olympic | hecha (2026-12-02) |
| 4 | Apolo 13 (1970) | "Houston, tenemos un problema": volver a casa en un módulo para dos | hecha (2026-12-04) |
| 5 | Hiroo Onoda | Siguió luchando 29 años en una guerra que ya había terminado (tratar con sobriedad: hubo víctimas civiles) | hecha (2026-12-06) |
| 6 | Los mineros de Atacama (2010) | 33 mineros bajo tierra durante 69 días | hecha (2026-12-08) |
| 7 | Los niños de la cueva de Tailandia (2018) | 12 niños y su entrenador atrapados en una cueva inundada | hecha (2026-12-10) |
| 13 | Ada Blackjack (1921-1923) | Sola en una isla del Ártico durante dos años | hecha (2026-12-12) |
| 21 | José Salvador Alvarenga (2012-2014) | Salió a pescar desde la costa de Chiapas y pasó unos 438 días a la deriva hasta las islas Marshall (verificar cifras) | hecha (2026-12-14) |
| 9 | Poon Lim (1942-1943) | 133 días solo en una balsa en el océano | hecha (2026-12-16) |
| 12 | Hachiko | El perro que esperó a su dueño casi 10 años | hecha (2026-12-18) |
| 19 | Steven Callahan (1982) | 76 días a la deriva en el Atlántico | hecha (2026-12-20) |
| 22 | Alexander Selkirk (1704-1709) | Más de 4 años solo en una isla del Pacífico chileno: el Robinson Crusoe real (verificar) | hecha (2026-12-22) |
| 23 | Tom Neale (1952-1977) | Eligió vivir solo en un atolón del Pacífico, Suwarrow, durante años (verificar periodos) | hecha (2026-12-24) |
| 8 | Aron Ralston (2003) | 127 horas atrapado en un cañón | pendiente |
| 10 | Los Andes, vuelo 571 (1972) | 72 días en la cordillera (tratar con mucho respeto) | pendiente |
| 11 | Wojtek, el oso soldado | Un oso que se alistó en el ejército polaco | pendiente |
| 14 | Tsutomu Yamaguchi | Sobrevivió a Hiroshima y Nagasaki | pendiente |
| 15 | Mauro Prosperi (1994) | Perdido 9 días en el desierto del Sahara | pendiente |
| 16 | La fuga de Alcatraz (1962) | Tres presos que desaparecieron en una balsa de impermeables | pendiente |
| 17 | Harrison Okene (2013) | 60 horas en una burbuja de aire dentro de un barco hundido | pendiente |
| 18 | Ernest Hemingway y sus dos accidentes aéreos (1954) | Leyó su propio obituario | pendiente |
| 20 | Henri Charrière, "Papillon" | ¿Cuánto fue real? (verificar mucho: historia muy discutida) | pendiente |

## Cómo funcionan las cosas (formato explicativo, `kit/explicar.py`)

Plan del 2026-12-26: es el único formato (las historias están en pausa). Desde el 2026-12-27 (idea del usuario: "situaciones pasadas que generaron tendencia"), cada tema se ancla a un **suceso pasado que fue viral o noticia mundial** (columna "Suceso viral"), que va en el título, la miniatura y los primeros 30 s, y luego se explica la tecnología. Reglas: verificar fecha, lugar y cifras con fuentes fiables; nada de rumores ni chismes; nunca fotos de personas reales; si hubo víctimas, sobriedad total (sin recreaciones de las víctimas ni de sus últimos momentos) y centrarse en la física o la técnica.

| # | Tema | Gancho | Estado | Suceso viral |
|---|---|---|---|---|
| C1 | El refrigerador | No produce frío: saca el calor de adentro y lo tira afuera | demo (2026-12-01) |
| C2 | El aire acondicionado | Por qué afuera sale aire caliente | hecha (2026-12-03) |
| C3 | Un avión de 400 toneladas | Cómo se sostiene en el aire | hecha (2026-12-05) |
| C4 | El microondas | Cómo calienta la comida sin fuego | hecha (2026-12-07) |
| C5 | Una central nuclear | Al final, todo es para hervir agua | hecha (2026-12-09) |
| C6 | Internet bajo el mar | Los cables submarinos que cruzan océanos | hecha (2026-12-11) |
| C7 | El GPS | Relojes en el espacio que saben dónde estás | hecha (2026-12-13) |
| C8 | La pantalla táctil | Cómo sabe dónde está tu dedo | hecha (2026-12-15) |
| C9 | El motor de un auto | Miles de explosiones por minuto | hecha (2026-12-17) |
| C10 | Las vacunas | Cómo entrenan a tu cuerpo | hecha (2026-12-19) |
| C11 | Un rascacielos | Por qué no se cae con el viento ni con un terremoto | hecha (2026-12-21) |
| C12 | La tarjeta bancaria | Qué pasa en los dos segundos que tarda un pago | hecha (2026-12-23) |
| C13 | El inodoro | El sifón que funciona sin ninguna pieza móvil | hecha (2026-12-25) |
| C14 | Un submarino | Cómo baja y sube a voluntad | hecha (2026-12-27) | Sumergible Titan, junio de 2023 (implosión cerca del Titanic; con sobriedad, solo la física de la presión) + contrapunto del batiscafo Trieste en la fosa de las Marianas, 1960 |
| C15 | El ascensor | Por qué es casi imposible que caiga | pendiente | Betty Lou Oliver sobrevivió a la caída de un ascensor del Empire State en 1945, tras el choque de un bombardero B-25 + la demostración del freno de Otis en Nueva York, 1854 |
| C16 | La batería del celular | Iones que viajan de un lado a otro | pendiente | Galaxy Note 7: el retiro mundial de 2016 por baterías que se incendiaban |
| C17 | Cómo vemos los colores | El color lo inventa tu cerebro | pendiente | "El vestido" azul y negro o blanco y dorado, febrero de 2015 |
| C18 | Cómo oímos | El cerebro elige qué escuchar | pendiente | "Yanny o Laurel", mayo de 2018 |
| C19 | Un portacontenedores | Un edificio flotante de 400 metros | pendiente | Ever Given atascado en el canal de Suez, marzo de 2021 |
| C20 | La red eléctrica | La luz se produce en el mismo segundo en que se gasta | pendiente | Apagón de Texas, febrero de 2021 |
| C21 | Cómo funciona internet por dentro (DNS y rutas) | Una agenda de direcciones mundial | pendiente | Caída de Facebook, WhatsApp e Instagram, 4 de octubre de 2021 |
| C22 | Las actualizaciones de software | Por qué un archivo puede tumbar millones de computadoras | pendiente | Fallo de CrowdStrike, julio de 2024 (aeropuertos y bancos) |
| C23 | La resonancia en los puentes | Un viento suave puede destruir un puente | pendiente | Puente de Tacoma Narrows, 1940 (el video que se hizo famoso) |
| C24 | La realidad aumentada y el GPS del celular | Cómo el teléfono sabe hacia dónde miras | pendiente | Fiebre de Pokémon GO, julio de 2016 |
