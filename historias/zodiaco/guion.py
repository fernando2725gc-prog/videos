# -*- coding: utf-8 -*-
# "El código del Zodiaco: 51 años para descifrarlo | Caso real" (formato "Casos reales: cómo los atraparon", K02)
# Fuentes (verificadas el 2026-12-28):
# - Wikipedia, "Zodiac Killer" (con sus citas): ataques confirmados (20/12/1968 Lake Herman Road, Benicia; 4-5/7/1969 Blue Rock
#   Springs, Vallejo; 27/9/1969 Lake Berryessa, Napa; 11/10/1969 Presidio Heights, San Francisco): 5 muertos y 2 sobrevivientes.
#   Cartas del 31/7/1969 al San Francisco Chronicle, al San Francisco Examiner y al Vallejo Times-Herald, cada una con un tercio del
#   cifrado de 408 símbolos y la exigencia de publicarlo en portada; el Chronicle publica su parte el 2/8/1969. El matrimonio Harden
#   (Salinas) lo descifra esa misma semana usando la palabra "kill" como pista; el texto tiene faltas de ortografía y dice que no dará
#   su nombre. Tarjeta del 8/11/1969 al Chronicle con el cifrado de 340. Z13 ("My name is", 20/4/1970) y Z32 (26/6/1970, mapa del
#   monte Diablo) sin resolver. Arthur Leigh Allen: único sospechoso nombrado por la policía, nunca acusado, murió en 1992; el ADN
#   parcial de 2002 (sellos y sobres, laboratorio de la policía de San Francisco) no coincidió con él. 2018: la policía de Vallejo
#   intenta la genealogía genética, sin resultado. El caso sigue abierto (FBI, Departamento de Justicia de California, Vallejo,
#   Napa, Solano; San Francisco lo reactivó en 2007). Película "Zodiac" (David Fincher, 2007), basada en los libros de Robert Graysmith.
# - ABC7 News, Salon, Rolling Stone, The Register (diciembre de 2020); Popular Science; Virginia Tech News, "The new cryptographers"
#   (abril de 2021); Schneier on Security (12/12/2020); artículo de Oranchak, Blake y Van Eycke (arXiv 2403.17350, 2024):
#   David Oranchak (EE. UU.), Sam Blake (Australia) y Jarl Van Eycke (Bélgica, autor de AZdecrypt); Blake generó unas 650.000
#   reordenaciones y AZdecrypt las probó; el 3/12/2020 aparecen frases legibles; dividieron el texto en tres secciones leídas en
#   diagonal (transposición + sustitución homofónica); el 5/12/2020 lo presentan al FBI, que confirma la solución y dice que el caso
#   sigue siendo una investigación abierta. El texto: "I hope you are having lots of fun in trying to catch me", niega ser el que
#   llamó a un programa de televisión y dice que no teme a la cámara de gas porque lo mandará "al paraíso" antes (con faltas).
# Reglas: sin detalles de los ataques; víctimas adultas con nombre y edad, menores sin nombre; Allen nunca fue acusado y se dice así.
SUBS = True
PAD = 1.2
ESCENAS = [
 ("s01", "Uno de agosto de mil novecientos sesenta y nueve. San Francisco, California. A tres periódicos llegan, el mismo día, tres sobres casi idénticos. Dentro hay una carta… y una hoja llena de símbolos extraños: triángulos, círculos, letras al revés."),
 ("s02", "Cada sobre trae solo un tercio de un código. Juntos suman cuatrocientos ocho símbolos. El remitente exige que lo publiquen en portada. Dice que ahí está su identidad. Pero el segundo código que mandaría después iba a resistir cincuenta y un años… y lo romperían tres aficionados con una computadora."),
 ("s03", "Quédate hasta el final, porque te voy a mostrar el truco exacto que escondía ese código, qué decía cuando por fin se leyó… y por qué, aun así, el caso sigue abierto hoy."),
 ("s04", "Esta es la historia real del asesino del Zodiaco. No la historia de un criminal, sino la de un acertijo: cómo la criptografía resolvió sus mensajes, y por qué no bastó para atraparlo."),
 ("s05", "Antes de empezar, algo importante. Hablamos de personas reales. La policía le atribuye con certeza cinco muertes y dos sobrevivientes en el norte de California. No vamos a describir los ataques. Vamos a contar la investigación."),
 ("s06", "Todo empieza el veinte de diciembre de mil novecientos sesenta y ocho, en un camino rural junto al lago Herman, en Benicia. Dos adolescentes, de diecisiete y dieciséis años, pierden la vida. No hay testigos. Y durante meses, nadie lo relaciona con nada más."),
 ("s07", "El cuatro de julio de mil novecientos sesenta y nueve, en el parque Blue Rock Springs de Vallejo, muere Darlene Ferrin, de veintidós años. Su acompañante, Michael Mageau, de diecinueve, sobrevive."),
 ("s08", "Esa misma madrugada, un hombre llama por teléfono a la policía de Vallejo. Se atribuye el ataque… y también el del lago Herman. La policía tiene una voz, pero no tiene un nombre."),
 ("s09", "Cuatro semanas después llegan las tres cartas. Una al San Francisco Chronicle, otra al San Francisco Examiner, otra al Vallejo Times-Herald. En cada una, un fragmento del código. Si no lo publican en portada, amenaza con volver a atacar."),
 ("s10", "El dos de agosto, el Chronicle publica su parte. De pronto, miles de lectores se sientan en la mesa de la cocina con lápiz y papel. Según la prensa de la época, también lo intentan especialistas del gobierno, incluido el FBI."),
 ("s11", "Para entender el reto, hay que entender qué es un cifrado de sustitución. Es la idea más vieja de los códigos secretos: cada letra se cambia por un símbolo. Donde va la A, pones un triángulo. Donde va la B, un círculo. Y así con todas."),
 ("s12", "Ese tipo de código tiene un punto débil famoso: la frecuencia. En inglés, la letra que más se repite es la E. Si en un mensaje largo un símbolo aparece muchísimo más que los demás, probablemente es la E. Y a partir de ahí, se tira del hilo."),
 ("s13", "Pero el autor del código de cuatrocientos ocho conocía ese truco. Usó varios símbolos distintos para las letras más comunes. La E podía aparecer como cuatro o cinco signos diferentes. Eso se llama sustitución homofónica, y borra la pista de la frecuencia."),
 ("s14", "Y aquí aparece el primer giro. No lo rompe ninguna agencia. Lo rompe un matrimonio de Salinas, California: Donald y Bettye Harden. No eran criptógrafos. Eran simplemente buenos con los acertijos."),
 ("s15", "Bettye tuvo una intuición psicológica. Pensó que alguien así hablaría de sí mismo, y que en el texto aparecería la palabra inglesa kill, matar, con dos eles seguidas. Buscaron un patrón de símbolos que encajara… y encajó."),
 ("s16", "En menos de una semana desde que se publicó, el código estaba leído. Lo comprobaron, se lo entregaron al periódico, y el mensaje se hizo público. Dos aficionados le habían ganado a todo el mundo."),
 ("s17", "¿Y qué decía? Nada que ayudara a encontrarlo. Estaba lleno de faltas de ortografía, hablaba de una vieja historia de cacería humana, y en un momento lo dejaba claro: no iba a dar su nombre. La promesa de la carta era mentira."),
 ("s18", "Hasta hoy se discute si esas faltas eran descuido o una forma de despistar. Lo que sí estaba claro es que el autor disfrutaba de la atención. Y en una nueva carta, ese mismo mes, se presentó por primera vez con un nombre: el Zodiaco. Firmaba con un círculo atravesado por una cruz."),
 ("s19", "El veintisiete de septiembre de mil novecientos sesenta y nueve, en el lago Berryessa, en el condado de Napa, hay un nuevo ataque. Cecelia Shepard, de veintidós años, muere dos días después. Bryan Hartnell, de veinte, sobrevive."),
 ("s20", "El once de octubre, en el barrio de Presidio Heights, en San Francisco, muere Paul Stine, de veintinueve años, taxista. Días después, el Chronicle recibe una carta con una prueba que solo el autor podía tener. Ya no hay duda: es el mismo hombre."),
 ("s21", "La policía de San Francisco difunde un retrato hablado. El caso ya ocupa cuatro jurisdicciones distintas: Benicia, Vallejo, Napa y San Francisco. Cada una con sus expedientes, sus pruebas y sus detectives."),
 ("s22", "Y entonces, el ocho de noviembre de mil novecientos sesenta y nueve, llega al Chronicle una tarjeta. Dentro, un nuevo código: trescientos cuarenta símbolos. El que se conocería para siempre como el Z340."),
 ("s23", "Todos hicieron lo lógico: probar la clave del primer código. No funcionó. Probaron frecuencias, palabras clave, la palabra kill. Nada. Pasaron los meses, los años, las décadas. El Z340 se convirtió en uno de los códigos sin resolver más famosos del mundo."),
 ("s24", "¿Por qué era tan difícil? Porque no bastaba con sustituir. El Z340 tenía una segunda capa: una transposición. Es decir, además de cambiar las letras por símbolos, el autor había cambiado el orden en que había que leerlos."),
 ("s25", "Imagina que escribes una frase en una cuadrícula, fila por fila, y luego la copias en otro orden, saltando en diagonal. Aunque supieras qué letra es cada símbolo, leyendo de izquierda a derecha solo verías una sopa de letras sin sentido."),
 ("s26", "Mientras el código seguía cerrado, el Zodiaco siguió escribiendo. El veinte de abril de mil novecientos setenta mandó un mensaje que empezaba: mi nombre es… y seguían solo trece símbolos. En junio, otro de treinta y dos, con un mapa del monte Diablo."),
 ("s27", "Esos dos siguen sin resolverse. El de trece símbolos es tan corto que admite cientos de nombres posibles. Ha habido propuestas, pero ninguna confirmada. Es como intentar adivinar una contraseña con media pista."),
 ("s28", "Las cartas también apuntaron a la prensa. En octubre de mil novecientos setenta, Paul Avery, reportero del Chronicle que cubría el caso, recibió una tarjeta amenazante. Siguió publicando."),
 ("s29", "En la policía de San Francisco, el detective Dave Toschi se volvió la cara pública del caso. Se revisaron muchísimos sospechosos, se compararon caligrafías y huellas parciales. Ninguna pista cerró el círculo."),
 ("s30", "Hubo un solo hombre al que la policía nombró públicamente como sospechoso: Arthur Leigh Allen. Importante: nunca fue acusado. Murió en mil novecientos noventa y dos. Y años después, las pruebas de ADN disponibles no coincidieron con él."),
 ("s31", "¿Por qué no lo atraparon en aquella época? Porque en mil novecientos sesenta y nueve no existían las bases de datos de ADN, ni las cámaras en cada esquina, ni los registros digitales. Y las pistas estaban repartidas entre varias policías que no compartían todo en tiempo real."),
 ("s32", "Las cartas que la policía considera auténticas se fueron apagando en los años setenta. El Zodiaco desapareció. Y su historia pasó a los libros: Robert Graysmith, dibujante del Chronicle, escribió sobre el caso, y en dos mil siete el director David Fincher lo llevó al cine con la película Zodiac."),
 ("s33", "La ciencia lo siguió intentando. En dos mil dos, el laboratorio de la policía de San Francisco obtuvo un perfil parcial de ADN de la saliva de sellos y sobres. Pero ni siquiera hay certeza de que ese ADN sea del autor de las cartas."),
 ("s34", "En dos mil dieciocho, la policía de Vallejo probó la genealogía genética: comparar el ADN con bases públicas de familias. Ese mismo año, esa técnica había atrapado al asesino de Golden State, cuarenta años después. Con el Zodiaco, no hubo un resultado definitivo."),
 ("s35", "Y ahora sí, volvamos al código. Diciembre de dos mil veinte. Tres aficionados que nunca se habían visto en persona trabajan juntos por internet: David Oranchak, en Estados Unidos; Sam Blake, matemático, en Australia; y Jarl Van Eycke, programador, en Bélgica."),
 ("s36", "Van Eycke había creado un programa llamado AZdecrypt, que prueba claves a toda velocidad y mide qué tanto se parece el resultado a un texto real en inglés. Blake se encargó de la otra mitad del problema: el orden de lectura."),
 ("s37", "Blake generó unas seiscientas cincuenta mil formas distintas de reordenar los símbolos. Y el programa de Van Eycke las fue probando una por una. Es el tipo de trabajo que en mil novecientos sesenta y nueve habría llevado vidas enteras."),
 ("s38", "El tres de diciembre de dos mil veinte, en la pantalla de Oranchak aparece algo que no es basura. Una frase completa: espero que te estés divirtiendo mucho tratando de atraparme. Después de cincuenta y un años, el Z340 empezaba a hablar."),
 ("s39", "Este era el truco: el mensaje estaba dividido en tres bloques, y cada bloque se leía en diagonal, saltando casillas en un patrón fijo. El autor, además, cometió algún error al copiarlo, lo que lo hacía todavía más difícil."),
 ("s40", "El cinco de diciembre, el equipo presentó su solución al FBI, a su unidad de registros criptográficos. El FBI confirmó que el código había sido resuelto por ciudadanos particulares… y recordó que el caso sigue siendo una investigación abierta."),
 ("s41", "¿Y qué decía el mensaje? Se burlaba de la policía, negaba ser un hombre que había llamado a un programa de televisión, y decía no temerle a la cámara de gas. Con faltas de ortografía, otra vez. Y, otra vez, sin su nombre."),
 ("s42", "Esa es la respuesta que te prometí al principio. El código más difícil del caso se rompió con matemáticas, programación y paciencia. Pero lo que escondía no era una identidad: era más de lo mismo. El acertijo estaba resuelto. El caso, no."),
 ("s43", "Y esa es la paradoja del Zodiaco. Quería que todo el mundo intentara descifrarlo, y lo consiguió: medio siglo de gente obsesionada con sus símbolos. Pero la única pista que de verdad importaba, la que lo habría delatado, nunca la escribió."),
 ("s44", "Hoy el caso sigue abierto para el FBI, el Departamento de Justicia de California y las policías de la zona. Si algún día se resuelve, lo más probable es que no sea por un código, sino por el ADN, como pasó con tantos casos fríos."),
 ("s45", "Volvamos a aquel uno de agosto de mil novecientos sesenta y nueve. Tres sobres, tres periódicos, cuatrocientos ocho símbolos. Un hombre que creía que nadie podría leerlo. Lo leyó un matrimonio de Salinas en días… y su segundo código, tres desconocidos, medio siglo después."),
 ("s46", "Ahora te pregunto a ti: ¿los periódicos hicieron bien en publicar sus códigos en portada, o le dieron justo la atención que buscaba? Escribe bien o mal en los comentarios, y cuéntame desde qué país nos ves."),
 ("s47", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien a quien le encanten los acertijos. Nos vemos en la próxima historia."),
]
