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

## Casos reales: cómo los atraparon (PRUEBA desde el 2026-12-28, pedido del usuario)
Referencia que mandó el usuario: "Así murieron los asesinos en serie más buscados del mundo" (canal "Mentes de la Historia", 1,25 K suscriptores,
405 mil vistas en un mes, 28 min, figuras sencillas como las nuestras). Conclusión: lo que vende es el TEMA (casos criminales reales famosos), no el dibujo.
**Qué copiamos**: el tema y la duración larga (20-30 min). **Qué mejoramos**: cada caso se cuenta por la pieza de ciencia que lo resolvió
(o por qué no se pudo): huellas, ADN, genealogía, metadatos, cifrados, lingüística. Así seguimos siendo "cómo funciona" y ganamos el tema que busca la gente.
**Nunca** copiamos guion, frases, imágenes ni montaje de otro canal (derechos de autor + política de "contenido reutilizado" de YouTube).
Reglas: hechos verificados en fuentes oficiales (FBI, tribunales, policía, prensa seria); nada de violencia gráfica ni recreación del crimen;
víctimas con respeto (sin detalles morbosos, sin nombres de menores); nunca la cara real de un criminal ni de una víctima (siluetas o figura genérica);
no glorificar al criminal (el protagonista es la investigación); casos con proceso judicial abierto: "presunto" y presunción de inocencia.
Título (cuenta): "Cómo atraparon a BTK después de 31 años | Caso real". Miniatura (muestra, sin repetir palabras del título): silueta oscura + la pista clave brillando + 2 líneas Anton ("UN" / "DISQUETE"); fórmula v6 de `.claude/skills/miniaturas/SKILL.md`, prototipo en `historias/btk/miniatura.py`.
Shorts con `LABEL = "caso real"`.
Asesinatos (pedido del usuario el 2026-12-28): sí, pero solo casos documentados por tribunales o fuentes oficiales, centrados en la investigación; nada de detalles del crimen, de fotos de la escena ni de morbo; casos de menores, con máxima sobriedad y sin nombrar a la víctima si no es imprescindible.

| # | Caso | La ciencia que lo explica | Estado | Gancho (fecha y lugar) |
|---|---|---|---|---|
| K01 | BTK (Wichita, Kansas) | Metadatos de un archivo de Word | hecha (2026-12-28, publicado el lunes por pedido del usuario) | 25 de febrero de 2005: lo detienen tras mandar un disquete a la televisora KSAT; dentro, el archivo decía "Christ Lutheran Church" y "Dennis" |
| K02 | El asesino del Zodiaco | Criptografía: cifrados de sustitución | hecha (2026-12-28, sale el 29/12 08:00) | Diciembre de 2020: tres aficionados (Oranchak, Blake, Van Eycke) descifran el mensaje "340" enviado en 1969; el Zodiaco sigue sin identificarse |
| K03 | Golden State Killer | Genealogía genética (bases de ADN públicas) | hecha (2026-12-30) | 24 de abril de 2018: detienen a Joseph James DeAngelo, 40 años después, gracias al ADN de parientes lejanos en GEDmatch |
| K18 | El robo del Museo Nacional de Antropología (México) | Inventarios, catálogo y la pista de un informante | hecha (2026-12-31) | Nochebuena de 1985: dos estudiantes de veterinaria se llevan 124 piezas (catálogo oficial; se denunciaron 140); el 10 de junio de 1989 recuperan 111 en Ciudad Satélite. Carlos Perches, condenado; Ramón Sardina, prófugo (decir "según las fuentes"). Fuentes: La Nación, N+, Trafficking Culture |
| K12 | La fuga de "El Chapo" del Altiplano | Cómo se cava un túnel de 1,5 km | hecha (2027-01-02) | 11 de julio de 2015, Almoloya (Edomex); recapturado en Los Mochis en enero de 2016 (sobriedad, sin glorificar) |
| K19 | El robo del siglo: Banco Río de Acassuso (Argentina) | Cámaras de respaldo y un túnel al desagüe | hecha (2027-01-03) | 13 de enero de 2006, San Isidro: escapan por un túnel con un botín que la mayoría de fuentes sitúa en unos 19 millones de dólares; borraron las cintas, pero el banco tenía otro sistema de grabación; la esposa de uno de ellos lo denunció. Sin glorificar (no usar sus frases como lema) |
| K06 | Unabomber | Lingüística forense | pendiente | Septiembre de 1995: se publica su manifiesto; su hermano reconoce frases; 3 de abril de 1996: detenido en una cabaña de Montana |
| K20 | El mayor robo de diamantes (Amberes) | ADN en la basura: un sándwich a medio comer | pendiente | 15-16 de febrero de 2003, Antwerp Diamond Center: una denuncia por basura tirada junto a la autopista E19 llevó a la policía a la bolsa con restos y ADN; Leonardo Notarbartolo condenado a 10 años; el botín (entre 20 y más de 100 millones de dólares según la fuente) nunca apareció entero |
| K10 | El gran robo del tren | Huellas dactilares (el tablero de Monopoly) | pendiente | 8 de agosto de 1963, Buckinghamshire (Inglaterra): unos 2,6 millones de libras; los delató su escondite en Leatherslade Farm |
| K08 | Fuga de Alcatraz | Cómo escaparon (cabezas de papel maché, balsa de impermeables) | pendiente | Noche del 11 de junio de 1962: Frank Morris y los hermanos Anglin desaparecen (sin víctimas) |
| K07 | D. B. Cooper | Paracaídas, rescate y números de serie | pendiente | 24 de noviembre de 1971: secuestra un avión con 200.000 dólares y salta; en 1980 un niño encuentra 5.800 dólares en el río Columbia (sin víctimas) |
| K09 | El robo de la Mona Lisa | Seguridad de museos y huellas de 1911 | pendiente | 21 de agosto de 1911, Louvre: Vincenzo Peruggia se la lleva bajo la ropa; aparece en Florencia en 1913 (sin víctimas) |
| K04 | Colin Pitchfork (Leicestershire) | La huella genética de ADN | pendiente | 1984: Alec Jeffreys descubre la huella genética; 1988: primera condena del mundo con ADN |
| K13 | Ötzi, el asesinato más antiguo resuelto | Rayos X y forense de 5.300 años | pendiente | 19 de septiembre de 1991, Alpes de Ötztal: dos excursionistas lo encuentran en el hielo; en 2001 una radiografía revela una punta de flecha en su hombro (sin víctimas actuales: tema muy seguro) |
| K14 | El caso del doctor Crippen | El telégrafo sin hilos (Marconi) | pendiente | Julio de 1910: el capitán del barco Montrose avisa por radio a Scotland Yard; el inspector Dew lo alcanza en un barco más rápido y lo detiene en Canadá, el primer criminal atrapado gracias a la radio |
| K05 | Jack el Destripador | Por qué no lo atraparon: sin huellas ni forense | pendiente | Otoño de 1888, Whitechapel (Londres); Scotland Yard no tuvo oficina de huellas dactilares hasta 1901; final: el estudio de ADN de 2019 sobre un chal, muy discutido (contarlo como debate, no como solución) |
| K15 | El secuestro del bebé Lindbergh | Billetes marcados y análisis de la madera | pendiente | 1 de marzo de 1932, Hopewell (Nueva Jersey); en 1934 lo delatan un certificado de oro y la madera de la escalera, rastreada por el experto Arthur Koehler (víctima un bebé: máxima sobriedad) |
| K16 | El juicio de O. J. Simpson | ADN en un juicio: por qué no bastó | pendiente | Junio de 1994, Los Ángeles; absuelto el 3 de octubre de 1995 y declarado responsable en un juicio civil en 1997 (decir siempre "absuelto en lo penal") |
| K17 | El asesinato de John F. Kennedy | Balística y la película de Zapruder | pendiente | 22 de noviembre de 1963, Dallas; Comisión Warren (1964) y comité de la Cámara (1979); solo hechos oficiales, las teorías se mencionan como teorías |
| K11 | Robo de las joyas del Louvre | Seguridad, ADN y cámaras | pendiente | 19 de octubre de 2025: robo de joyas de la corona en la galería de Apolo en unos 7 minutos (proceso abierto: "presuntos", verificar estado judicial) |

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
| C25 | Las huellas dactilares | Por qué no hay dos iguales y cómo se comparan | pendiente | Necochea (Argentina), 1892: Juan Vucetich compara una huella de sangre en una puerta y resuelve el primer caso del mundo por huellas (sin detalles del crimen: había menores) |
| C26 | El detector de mentiras (polígrafo) | No detecta mentiras: mide nervios | pendiente | Aldrich Ames, espía de la KGB dentro de la CIA, pasó el polígrafo en 1986 y en 1991; lo detuvieron en 1994 |
| C27 | La caja negra de un avión | Por qué sobrevive a todo y cómo se encuentra | pendiente | Air France 447 (junio de 2009): las grabadoras aparecieron en mayo de 2011 a unos 3.900 m de profundidad (sobriedad: solo la técnica) |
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
