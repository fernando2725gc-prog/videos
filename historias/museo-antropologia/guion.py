# -*- coding: utf-8 -*-
# "El robo del Museo Nacional de Antropología" (formato "Casos reales: cómo los atraparon", K18)
# Fuentes (verificadas el 2026-12-30):
# - Wikipedia EN "1985 National Museum of Anthropology theft" y Wikipedia ES "Robo al Museo Nacional de Antropología de México",
#   con sus referencias (BBC, The Washington Post 1989, El País, Proceso, El Universal).
# - La Nación (25/09/2024) y Milenio: 124 piezas según el catálogo oficial; el museo informó primero de 140.
# - Infobae México (25/12/2026) y Cultura Colectiva: el papel del narcotraficante detenido que dio la pista.
# Datos que las fuentes dan distintos y que en el guion se dicen con cautela:
# - Número de piezas: el museo habló primero de 140 y después corrigió a 124 (no había inventario exacto). Se dice así.
# - Hora y duración: la BBC sitúa el inicio hacia la una de la madrugada y tres horas de trabajo; el Washington Post,
#   después de las dos y media hora. En el guion: "de madrugada" y se menciona la discrepancia.
# - Vigilantes: la versión en inglés dice nueve; la española, ocho. En el guion: "ocho o nueve, según la fuente".
# - Salas: tres (EN) o cuatro (ES). En el guion: "tres salas" y se nombran las culturas sin cerrar el número.
# - Condena de Perches: ninguna de las dos páginas da los años. Solo se dice que pasó más de una década en prisión.
# - Detención de Perches: "principios de junio de 1989" (EN) o 12 de junio de 1989 (ES). Se dice "junio de 1989".
# Nada de violencia: es un robo sin víctimas mortales en el hecho. No se glorifica a los ladrones.
SUBS = True
PAD = 1.2

ESCENAS = [
 ("s01", "Ocho de la mañana del veinticinco de diciembre de mil novecientos ochenta y cinco. Ciudad de México. Cambio de guardia en el Museo Nacional de Antropología."),
 ("s02", "Un vigilante entra a la Sala Maya y se queda quieto. Las vitrinas están abiertas. Vacías. Alguien se llevó, de madrugada, el corazón del museo más importante de México."),
 ("s03", "Y aquí viene lo que hace único a este caso: durante tres días, el museo no pudo decir cuántas piezas le faltaban. Quédate hasta el final, porque eso no fue un detalle burocrático. Fue el problema que casi hace imposible recuperarlas."),
 ("s04", "Esta es la historia real del robo más grande que ha sufrido un museo en América Latina, y de la llamada telefónica que, tres años y medio después, lo resolvió."),
 ("s05", "Antes de empezar: aquí no hubo heridos ni muertos. Lo que se perdió fue patrimonio. Objetos que llevaban mil quinientos años enterrados y que pertenecen a todos."),
 ("s06", "Vamos atrás. Mitad de mil novecientos ochenta y cinco. Dos estudiantes de veterinaria empiezan a visitar el museo. No una vez. Según la investigación posterior, unas cincuenta veces en seis meses."),
 ("s07", "Carlos Perches Treviño y Ramón Sardina García. Veinte y pocos años. Ninguno tenía antecedentes. Ninguno era arqueólogo. Y eso, más tarde, se volvería parte del problema."),
 ("s08", "En esas cincuenta visitas midieron todo. Dónde estaban las cámaras. A qué hora pasaban los vigilantes. Qué puertas quedaban abiertas. Tomaron fotos. Hicieron bocetos. Y averiguaron cuánto valía cada pieza en el mercado negro."),
 ("s09", "Encontraron una cosa que nadie había tomado en serio: un conducto de aire acondicionado que entraba al museo sin pasar por ninguna puerta."),
 ("s10", "El plan original era entrar en Año Nuevo. Lo adelantaron cuando se enteraron de que el museo iba a reparar ese aire acondicionado. Escogieron la Nochebuena."),
 ("s11", "Esa noche había ocho o nueve vigilantes en el museo, según la fuente. El edificio tiene casi cuarenta y cinco mil metros cuadrados. Y los ocho estaban juntos, en un solo punto, celebrando la Navidad."),
 ("s12", "No hubo violencia. No hubo alarmas forzadas. No hubo un solo disparo. Los ladrones simplemente saltaron la reja de Paseo de la Reforma y se metieron por el conducto."),
 ("s13", "Dentro, abrieron siete vitrinas. Trabajaron en tres salas: Maya, Mexica y las culturas de Oaxaca y la Costa del Golfo. Las fuentes discuten si tardaron treinta minutos o tres horas."),
 ("s14", "Y aquí está el primer dato que pone la piel de gallina. Perches declaró después que las puertas de las salas estaban abiertas, y que sacó las piezas con relativa facilidad."),
 ("s15", "Se llevaron la máscara funeraria de Pakal, el gobernante maya de Palenque: doscientas y tantas piezas de jade ensambladas sobre un rostro, con sus ojos de concha y obsidiana."),
 ("s16", "Se llevaron el vaso de obsidiana en forma de mono, de los mexicas. Una pieza tallada en un solo bloque de vidrio volcánico. El curador Felipe Solís calculó que en el mercado negro podía valer veintisiete millones de dólares."),
 ("s17", "Se llevaron el pectoral del dios murciélago, de Monte Albán. Un disco de oro y turquesa de la Tumba Siete. Objetos sacados del cenote sagrado de Chichén Itzá. En total, noventa y cuatro piezas eran de oro, y más de sesenta venían del templo de Palenque."),
 ("s18", "A las ocho de la mañana, el cambio de guardia descubrió las vitrinas vacías. Y empezó el segundo problema, el que de verdad define este caso."),
 ("s19", "Pregunta sencilla: ¿cuántas piezas faltan? El museo no pudo contestarla. Primero dijo ciento cuarenta. Después corrigió a ciento veinticuatro."),
 ("s20", "¿Por qué? Porque en mil novecientos ochenta y cinco el museo no tenía un inventario exacto de lo que guardaba. Ni fotos de catálogo de todo. Ni fichas con medidas y peso de cada objeto."),
 ("s21", "Y aquí está la clave que casi nadie cuenta de este caso. Si no sabes exactamente qué te robaron, no puedes avisar a las aduanas. No puedes pedirle a Interpol que lo busque. Y si una pieza aparece en una subasta en otro país, no puedes demostrar que es tuya."),
 ("s22", "El presidente Miguel de la Madrid ordenó la investigación y pidió ayuda a Interpol. La Asociación de Amigos del Museo ofreció una recompensa de cincuenta millones de pesos. Nadie la cobró nunca. Un año después, en su informe de gobierno, el presidente anunció setecientos millones de pesos para la seguridad de los museos."),
 ("s23", "La policía detuvo a los vigilantes y los interrogó. En el puesto donde estaban todos juntos había galletas y vasos con restos de licor. Pero ninguno sabía nada: simplemente no habían hecho los rondines ni habían cerrado las puertas de las salas, que era justo lo que el protocolo les pedía esa noche."),
 ("s24", "Entonces la investigación hizo lo que hacían casi todas las investigaciones de robo de arte en los años ochenta: buscar en el mundo del arte. Anticuarios. Coleccionistas. Casas de subastas en Europa y Estados Unidos."),
 ("s25", "Y durante tres años y medio, nada. Ni una pieza en el mercado. Ni un rumor firme. Ni una llamada útil a la línea de la recompensa. El caso se enfrió por completo, y en México se dio por hecho que la máscara de Pakal ya estaba en la caja fuerte de algún coleccionista al otro lado del mundo."),
 ("s26", "¿Por qué no apareció ninguna pieza? Por algo que los ladrones no habían calculado. Eran demasiado famosas."),
 ("s27", "Este es el punto que conviene entender, porque explica muchos robos de arte. Un coleccionista puede comprar en secreto una vasija anónima. Nadie compra la máscara de Pakal: la reconoce cualquiera que abra un libro de texto."),
 ("s28", "Así que las piezas que el mundo entero estaba buscando se quedaron exactamente donde habían estado desde la primera noche: dentro de una casa, en un municipio al norte de la Ciudad de México."),
 ("s29", "Mientras tanto, los dos estudiantes se fueron a Acapulco a dejar pasar el tiempo. Y ahí, en Acapulco, empieza la parte que realmente resolvió el caso."),
 ("s30", "Perches entró en contacto con gente del narcotráfico local. Una de esas personas era Salvador Gutiérrez, al que llamaban el Cabo."),
 ("s31", "Perches le ofreció las piezas. Según la versión que recogen las fuentes, dos de ellas acabaron cambiadas por cocaína."),
 ("s32", "Fíjate en lo que acaba de pasar. Las piezas no salieron por el mercado del arte, que era donde todos las buscaban. Salieron por el mercado de la droga, que era donde nadie estaba mirando."),
 ("s33", "Enero de mil novecientos ochenta y nueve. Tres años después del robo. Agentes federales detienen a Salvador Gutiérrez por un asunto que no tiene nada que ver con el museo."),
 ("s34", "En el interrogatorio, Gutiérrez ofrece algo a cambio de rebajar su condena. Dice que conoce a un muchacho que le ofreció piezas prehispánicas. Y da un nombre."),
 ("s35", "Esa frase, dicha dentro de una cárcel por alguien que buscaba un trato, es todo lo que la policía tenía. No era una prueba. Era una pista, y además una pista de las peores: la palabra de un detenido que gana algo si habla. Un juez no condena a nadie con eso."),
 ("s36", "El subprocurador Javier Coello Trejo tomó la decisión que convirtió esa pista en un caso: intervenir las líneas telefónicas de las cárceles."),
 ("s37", "Y empezó a seguir, una por una, todas las llamadas entre Gutiérrez y aquel muchacho del que había hablado."),
 ("s38", "Piénsalo un momento. Gutiérrez ya estaba detenido. Las llamadas desde una cárcel se hacen por líneas que pasan por un solo lugar. Era el punto más fácil de escuchar de toda la historia. Y nadie lo había usado en tres años."),
 ("s39", "Las llamadas llevaron a un nombre completo: Carlos Perches Treviño. Y a una dirección: la casa de sus padres, al norte de la Ciudad de México, en el municipio de Naucalpan."),
 ("s40", "Aquí la policía hizo algo que suena aburrido y que fue decisivo: no entró. Según Coello Trejo, vigilaron a Perches durante cuarenta y cinco días."),
 ("s41", "La razón es la misma que en cualquier caso de objetos robados. Si entras demasiado pronto y las piezas no están ahí, se enteran, y el botín desaparece esa misma noche. La única entrada que sirve es la que las encuentra."),
 ("s42", "Junio de mil novecientos ochenta y nueve. Tres años y medio después de aquella Nochebuena, la policía entra en la casa de Naucalpan."),
 ("s43", "No hay cofre. No hay caja fuerte. No hay sótano secreto. Hay un clóset. Y dentro del clóset, una bolsa de viaje de lona."),
 ("s44", "Dentro de la bolsa, envueltas en papel higiénico, estaban ciento once de las piezas robadas. Incluida la máscara de Pakal. El jade aguantó. Años después, entre dos mil siete y dos mil ocho, la máscara tuvo que pasar por una restauración completa."),
 ("s45", "Habían pasado tres años y medio guardadas en una bolsa deportiva, en el clóset de una casa de familia, a unos veinte kilómetros del museo del que salieron."),
 ("s46", "Con Perches cayeron otras personas: su hermano, un estadounidense y varios conocidos del círculo de Acapulco. De las ciento veinticuatro piezas del catálogo, dos se habían cambiado por droga y cuatro nunca aparecieron."),
 ("s47", "Y falta uno. Ramón Sardina García, el otro estudiante, se quedó con siete piezas y nunca fue detenido. Sigue prófugo. Hoy tendría más de sesenta años."),
 ("s48", "Carlos Perches pasó más de una década en prisión. Según la versión en inglés de este caso, fue asesinado años después de salir."),
 ("s49", "El trece de junio de mil novecientos ochenta y nueve, las piezas volvieron al museo en un acto presidido por el presidente Carlos Salinas de Gortari."),
 ("s50", "A ese acto fue Gabriel García Márquez. El escritor dijo que el caso le intrigaba tanto que iba a escribir una novela sobre él. Nunca la escribió. En dos mil dieciocho se estrenó una película, Museo, con Gael García Bernal."),
 ("s51", "Pero lo que de verdad cambió en México no fue literario. Fue administrativo, y por eso casi nadie lo cuenta."),
 ("s52", "Después del robo se instalaron alarmas y videovigilancia en el museo. Se reformó el Código Penal Federal para castigar más duro el robo de patrimonio arqueológico. Y sobre todo empezó un trabajo lento y nada espectacular: inventariar, medir y fotografiar pieza por pieza lo que guardan los museos del país. Ese trabajo sigue hoy, y es la razón por la que un robo igual sería mucho más difícil de esconder."),
 ("s53", "Y por eso vuelvo a la pregunta del principio. Lo que hizo tan peligroso este robo no fue que entraran por un conducto de aire. Fue que, durante tres días, el país no supo exactamente qué había perdido. Un objeto que nadie ha medido ni fotografiado es un objeto que, si desaparece, es muy difícil demostrar que era tuyo."),
 ("s54", "Ahora te pregunto: si Ramón Sardina sigue vivo y tiene esas siete piezas, ¿debería haber un perdón a cambio de devolverlas, o no se negocia con el patrimonio? Escribe perdón o no se negocia en los comentarios, y cuéntame desde qué país nos ves."),
 ("s55", "Si este caso te atrapó, aquí a la izquierda tienes cómo atraparon a BTK, el asesino que cayó por el rastro que dejó un disquete que él mismo mandó. Y a la derecha, el que YouTube eligió para ti. Suscríbete en el círculo de arriba para no perderte el siguiente caso."),
]
