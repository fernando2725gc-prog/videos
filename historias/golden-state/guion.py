# -*- coding: utf-8 -*-
# "Golden State Killer: la genealogía genética" (formato "Casos reales: cómo los atraparon", K03)
# Fuentes (verificadas el 2026-12-29):
# - NPR (25 y 26/04/2018; 27/04/2018 "In Hunt For Golden State Killer, Investigators Uploaded His DNA To Genealogy Site"):
#   detención de Joseph James DeAngelo, de 72 años, el 24 de abril de 2018 en su casa de Citrus Heights; ex policía;
#   los crímenes abarcan de 1976 a 1986 en varios condados de California; uso de GEDmatch y de ADN desechado.
# - CBS Sacramento / NBC News / AP (abril de 2018): primer ataque el 18 de junio de 1976 en Rancho Cordova; "East Area Rapist"
#   en Sacramento (1976-1979); primeros homicidios conocidos: Brian y Katie Maggiore, febrero de 1978, Rancho Cordova;
#   frase de la fiscal Anne Marie Schubert: "sabíamos que buscábamos una aguja en un pajar, pero sabíamos que la aguja estaba ahí".
# - Ciudad de Auburn (boletín oficial) y CBS: DeAngelo fue policía en Exeter (1973-1976) y en Auburn (1976-1979);
#   el 21 de julio de 1979 fue citado por intento de robo en una tienda de Citrus Heights (un martillo y un repelente para perros)
#   y fue despedido ese mismo año (el boletín de la ciudad dice el 27 de agosto; otras fuentes dicen octubre).
# - Wikipedia "Barbara Rae-Venter" + STAT News (28/08/2018) + ABA Journal: genealogista genética y abogada de patentes jubilada;
#   Paul Holes la contactó en marzo de 2017; subieron el perfil de ADN de la escena a bases genealógicas, encontraron parientes
#   lejanos y construyeron un árbol hacia atrás hasta tatarabuelos y luego hacia adelante.
# - Holes (Contra Costa): en 2001 el ADN unió al "East Area Rapist" del norte con el "Original Night Stalker" del sur.
# - Michelle McNamara: escritora que popularizó el nombre "Golden State Killer" (hacia 2011); murió el 21 de abril de 2016;
#   su libro "I'll Be Gone in the Dark" se publicó el 27 de febrero de 2018, terminado por Patton Oswalt, Paul Haynes y Billy Jensen.
# - FBI: en 2016, 40 años después del primer ataque, ofreció una recompensa de 50.000 dólares.
# - AP (28/04/2018): en marzo de 2017 un juez de Oregón ordenó tomar una muestra de ADN a un hombre de 73 años en una residencia,
#   por un marcador genético poco común; era una pista falsa. Su familia ayudó después a descartar ramas del árbol.
# - Órdenes judiciales desselladas (CNN, SF Chronicle, BuzzFeed News, 02/06/2018): el 18 de abril de 2018 la policía tomó una muestra
#   de la manija de la puerta de su auto mientras compraba en una tienda Hobby Lobby de Roseville; después, de un pañuelo tirado a la
#   basura de su casa. El laboratorio del condado de Sacramento confirmó la coincidencia.
# - PBS NewsHour / NBC News / ABC7 (21/08/2020): se declaró culpable en junio de 2020 de 13 homicidios y 13 cargos relacionados con
#   secuestro; el 21 de agosto de 2020 el juez Michael Bowman lo condenó a cadena perpetua sin libertad condicional; admitió además
#   decenas de agresiones ya prescritas. La fiscalía buscó la pena de muerte y aceptó el acuerdo por la moratoria en California,
#   la pandemia y la edad del acusado y de las víctimas y testigos.
# Reglas: NADA de detalles de los ataques ni de las agresiones sexuales; no se nombran víctimas salvo los Maggiore (homicidio
# documentado); el protagonista es el método científico; no se glorifica al culpable; condenado, así que no hace falta "presunto".
SUBS = True
PAD = 1.2
ESCENAS = [
 ("s01", "Dieciocho de abril de dos mil dieciocho. Estacionamiento de una tienda de manualidades en Roseville, California. Un hombre de setenta y dos años entra a comprar. Mientras tanto, afuera, alguien se acerca a su auto y pasa un hisopo por la manija de la puerta."),
 ("s02", "Ese gesto de dos segundos cerró una cacería de cuarenta y dos años. Porque en esa manija había células de piel. Y en esas células, el ADN que la policía de California llevaba buscando desde mil novecientos setenta y seis."),
 ("s03", "Quédate hasta el final, porque te voy a explicar la técnica exacta que lo encontró: no fue una base de datos policial, sino un árbol genealógico. Y te voy a contar el error que casi hace que la policía acusara al hombre equivocado."),
 ("s04", "Esta es la historia real de cómo atraparon al asesino de Golden State. No la historia de un criminal, sino la de una técnica nueva: la genealogía genética, que hoy ha resuelto cientos de casos fríos en todo el mundo."),
 ("s05", "Antes de empezar, algo importante. Detrás de este caso hay personas reales, muchas de ellas vivas. No vamos a describir los ataques ni a nombrar a las víctimas. Vamos a contar la investigación."),
 ("s06", "Todo empieza el dieciocho de junio de mil novecientos setenta y seis, en Rancho Cordova, un suburbio al este de Sacramento. Una mujer es atacada de madrugada en su propia casa. La policía no lo sabe todavía, pero es el primero de una serie larguísima."),
 ("s07", "En los años siguientes se repite el mismo patrón en el este del condado de Sacramento. La prensa local le pone un nombre: el violador del área este. En inglés, East Area Rapist."),
 ("s08", "El modo de actuar era siempre parecido, y hablaba de alguien metódico: entraba de noche en casas que había estudiado antes, conocía las salidas, y en algunos casos había estado merodeando el barrio durante semanas."),
 ("s09", "En febrero de mil novecientos setenta y ocho, en ese mismo Rancho Cordova, mueren a tiros Brian y Katie Maggiore, un matrimonio joven, mientras paseaban a su perro. Son los primeros homicidios que la policía relacionó con el caso."),
 ("s10", "Y después, en mil novecientos setenta y nueve, los ataques en Sacramento se detienen. Simplemente paran. Durante años, nadie supo por qué."),
 ("s11", "Mientras tanto, a seiscientos kilómetros al sur, en el condado de Orange y en Santa Bárbara, aparece otra serie: asaltos nocturnos en casas que terminan en homicidio. A ese desconocido lo llaman el acosador nocturno original."),
 ("s12", "Nadie relacionó las dos series. Eran dos partes del estado, dos policías distintas, dos expedientes distintos. Y en los años setenta y ochenta no existía ninguna herramienta que pudiera unirlos."),
 ("s13", "El último homicidio atribuido a esta serie ocurre en mil novecientos ochenta y seis. Y después, silencio. El rastro se enfría durante quince años."),
 ("s14", "Y aquí entra la ciencia por primera vez. En dos mil uno, el criminalista Paul Holes, de la fiscalía del condado de Contra Costa, compara el perfil de ADN del caso del norte con el del caso del sur."),
 ("s15", "Coinciden. El violador del área este y el acosador nocturno original eran el mismo hombre. Un solo criminal había actuado durante diez años, en diez condados distintos, y nadie lo había visto como un solo caso."),
 ("s16", "Fue un avance enorme… y una frustración enorme. Porque ahora tenían el ADN completo del culpable, pero ese ADN no coincidía con nadie en las bases de datos policiales."),
 ("s17", "Y aquí hay que entender cómo funcionan esas bases. La base del FBI se llama CODIS, y guarda perfiles de personas detenidas o condenadas. Si el culpable nunca fue fichado por un delito grave, su perfil simplemente no está ahí."),
 ("s18", "Además, CODIS no guarda tu genoma. Guarda unos veinte marcadores: veinte puntos del ADN que sirven para identificar a una persona, pero que no dicen casi nada sobre su familia ni sobre su aspecto."),
 ("s19", "Eso convierte a CODIS en una cerradura perfecta y una llave inútil: o la persona está dentro, o no tienes nada. Durante diecisiete años, el ADN del caso estuvo ahí, esperando a alguien que nunca entró en el sistema."),
 ("s20", "Mientras tanto, el caso se hacía famoso. Hacia dos mil once, una escritora llamada Michelle McNamara, que investigaba crímenes sin resolver, le puso el nombre con el que hoy lo conocemos: el asesino de Golden State, el asesino del estado dorado."),
 ("s21", "McNamara se obsesionó. Pasó años cruzando mapas, expedientes y foros de internet. Murió en dos mil dieciséis, sin ver el final. Su libro se publicó en febrero de dos mil dieciocho, terminado por su esposo y por dos investigadores."),
 ("s22", "Ese mismo dos mil dieciséis, al cumplirse cuarenta años del primer ataque, el FBI ofreció una recompensa de cincuenta mil dólares. Nadie la cobró. Y entonces llegó la idea que cambió todo."),
 ("s23", "Antes de seguir, cuéntame en los comentarios: ¿subirías tu ADN a una página de genealogía para buscar a tus parientes? Escribe sí o no. Al final del video vas a entender por qué esa pregunta importa tanto."),
 ("s24", "En marzo de dos mil diecisiete, Paul Holes llamó a una mujer llamada Barbara Rae-Venter. No era policía. Era abogada de patentes jubilada y genealogista genética: ayudaba a personas adoptadas a encontrar a su familia biológica."),
 ("s25", "Y ahí está la clave de todo este caso. La genealogía genética no busca al culpable. Busca a sus primos. Y es una diferencia enorme, porque cambia por completo las probabilidades."),
 ("s26", "Te lo explico. Tú heredas la mitad de tu ADN de tu madre y la mitad de tu padre. Con un hermano compartes alrededor de la mitad. Con un primo hermano, alrededor de un octavo. Con un primo tercero, menos del uno por ciento."),
 ("s27", "Ese uno por ciento parece poquísimo. Pero no está repartido al azar: aparece en trozos largos y continuos del cromosoma. Y esos trozos largos solo se explican de una manera: un antepasado común."),
 ("s28", "Y aquí está el truco estadístico. Una persona puede no estar en ninguna base de datos. Pero esa misma persona tiene cientos de primos terceros y cuartos que ni siquiera conoce. Basta con que uno solo se haya hecho una prueba de ADN por curiosidad."),
 ("s29", "Eso era justo lo que estaba pasando en esos años. Millones de personas se habían comprado un kit de saliva para saber de dónde venían sus bisabuelos, y muchas subían su resultado a páginas públicas para encontrar parientes."),
 ("s30", "El equipo usó una de esas páginas públicas, llamada GEDmatch, donde cualquiera puede subir su perfil. Subieron el perfil de ADN de la escena del crimen, como si fuera el de una persona cualquiera buscando familia."),
 ("s31", "El resultado no fue un nombre. Fue una lista de desconocidos que compartían pequeños trozos de ADN con el culpable: parientes lejanos, repartidos por todo el país, que no tenían ni idea de nada."),
 ("s32", "Y ahí empezó el trabajo de verdad. Rae-Venter tuvo que construir hacia atrás el árbol de esos desconocidos, generación por generación, hasta encontrar la pareja de tatarabuelos de la que todos descendían."),
 ("s33", "Imagina la escala: un árbol que empieza en el siglo diecinueve y que, bajando hacia el presente, se abre en cientos y cientos de descendientes. Censos, actas de matrimonio, obituarios, registros de iglesias. Meses de trabajo."),
 ("s34", "Después tocaba podar ese árbol. ¿Quién de todos esos descendientes era hombre? ¿Quién tenía la edad correcta en mil novecientos setenta y seis? ¿Quién vivía en California, cerca de Sacramento, en esos años exactos?"),
 ("s35", "Y aquí está el error que te prometí. En marzo de dos mil diecisiete, siguiendo una rama equivocada, los investigadores consiguieron que un juez de Oregón ordenara tomar una muestra de ADN a un hombre de setenta y tres años que vivía en una residencia."),
 ("s36", "No era él. Era una pista falsa, basada en un marcador genético poco común. Según contó su hija a la agencia AP, la familia se enteró después, cuando el FBI la llamó para ayudar a dibujar el árbol familiar."),
 ("s37", "Y lo más interesante es lo que dijo esa hija: aunque fue angustiante, sirvió para descartar a toda esa rama de la familia. En este método, equivocarse también es avanzar. Cada rama que se cae reduce el bosque."),
 ("s38", "Hasta que el árbol se cerró sobre un solo nombre. Un hombre de setenta y dos años, que vivía en Citrus Heights, un suburbio tranquilo de Sacramento. Se llamaba Joseph James DeAngelo."),
 ("s39", "Y cuando miraron su pasado, apareció el detalle que lo explicaba todo. DeAngelo había sido policía. Agente en Exeter, entre mil novecientos setenta y tres y mil novecientos setenta y seis. Y después en Auburn, hasta mil novecientos setenta y nueve."),
 ("s40", "Un policía sabe cómo se investiga una escena. Sabe qué deja rastro y qué no. Sabe cómo se patrulla un barrio, a qué hora pasa la ronda, y cómo se mueve alguien que no quiere llamar la atención."),
 ("s41", "Y hay un dato que encaja con el final de los ataques en Sacramento. El veintiuno de julio de mil novecientos setenta y nueve, siendo policía fuera de servicio, fue sorprendido intentando robar en una tienda un martillo y un bote de repelente para perros. Lo despidieron ese mismo año."),
 ("s42", "Pero un árbol genealógico no es una prueba. Un parecido estadístico no condena a nadie. La policía necesitaba el ADN de ese hombre, directo, sin pedírselo, porque pedírselo habría sido avisarlo."),
 ("s43", "Por eso lo vigilaron durante días. Y por eso aquel dieciocho de abril, cuando entró a la tienda de manualidades, un investigador se acercó a su auto y pasó un hisopo por la manija de la puerta. Lo que dejamos al tocar algo también es ADN."),
 ("s44", "Dos días después, el laboratorio del condado de Sacramento dio el resultado: coincidía con el perfil del caso. Para estar completamente seguros, volvieron y recogieron un pañuelo que él mismo había tirado a la basura de su casa."),
 ("s45", "La segunda prueba confirmó la primera. El veinticuatro de abril de dos mil dieciocho, Joseph James DeAngelo fue detenido en su casa, sin resistencia. Tenía setenta y dos años y llevaba casi cuarenta libre."),
 ("s46", "La fiscal del condado de Sacramento, Anne Marie Schubert, lo resumió en una frase que se hizo famosa: sabíamos que buscábamos una aguja en un pajar, pero también sabíamos que la aguja estaba ahí."),
 ("s47", "En junio de dos mil veinte se declaró culpable de trece homicidios y de trece cargos relacionados con secuestro. En el mismo acuerdo admitió además decenas de agresiones que ya habían prescrito, es decir, por las que ya no se le podía juzgar."),
 ("s48", "Ese acuerdo tuvo un precio. La fiscalía buscaba la pena de muerte y renunció a ella, por la moratoria de ejecuciones en California, por la pandemia y porque el acusado, las víctimas y los testigos ya eran mayores. A cambio, las víctimas por fin oyeron un reconocimiento de los hechos."),
 ("s49", "El veintiuno de agosto de dos mil veinte, el juez Michael Bowman lo condenó a cadena perpetua sin posibilidad de libertad condicional. Durante días, decenas de sobrevivientes hablaron ante el tribunal. Ese fue, para muchas, la verdadera sentencia."),
 ("s50", "Y ahora, lo que de verdad cambió este caso. La técnica no se quedó aquí. Desde dos mil dieciocho, la genealogía genética ha identificado a sospechosos en cientos de casos fríos, y también ha puesto nombre a cuerpos que llevaban décadas sin identificar."),
 ("s51", "Por eso vuelvo a la pregunta del principio. Nadie de la familia de DeAngelo subió su ADN para atraparlo. Fueron parientes lejanos que solo querían saber de dónde venían sus apellidos. Cuando tú te haces una prueba de ADN, no entregas solo tu información: entregas también una parte de la de toda tu familia."),
 ("s52", "Ese debate sigue abierto. Hoy las páginas genealógicas piden permiso explícito para que la policía pueda buscar en ellas, y hay normas sobre qué delitos permiten usar la técnica. Es el precio que estamos discutiendo entre privacidad y casos resueltos."),
 ("s53", "Volvamos a ese estacionamiento de Roseville. Un hombre entra a comprar. Afuera, un hisopo recorre la manija de una puerta. Durante cuarenta y dos años, lo único que la policía tuvo de él fue su ADN. Y al final, fue su ADN el que habló… pero en boca de sus primos."),
 ("s54", "Ahora te pregunto: ¿te parece bien que la policía busque en bases de ADN públicas para resolver casos como este, o es demasiado? Escribe sí o no en los comentarios, y cuéntame desde qué país nos ves."),
 ("s55", "Si este caso te atrapó, aquí a la izquierda tienes cómo atraparon a BTK, el asesino que cayó por el archivo de un disquete que él mismo mandó. Y a la derecha, el que YouTube eligió para ti. Suscríbete en el círculo de arriba para no perderte el siguiente caso."),
]
