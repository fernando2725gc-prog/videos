# -*- coding: utf-8 -*-
# "Cómo funciona la pantalla táctil: no siente tu dedo, siente tu electricidad"
# Fuentes:
# - Salchichas en Corea del Sur (febrero de 2010, ola de frío, palitos de salchicha usados como lápiz para el iPhone sin quitarse
#   los guantes): The Register (12/02/2010), Popular Science (feb. 2010), Engadget. La cifra de ventas (+40 %) viene de un solo blog:
#   NO se usa.
# - Capacitiva proyectada: rejilla de electrodos transparentes de óxido de indio y estaño (ITO) en filas y columnas; un capacitor en
#   cada cruce; al acercar un dedo (conductor) cambia el campo eléctrico local y BAJA la capacidad mutua en ese cruce. Separación
#   típica de unos 5 mm, menor que la yema de un dedo (patentes de EE. UU. sobre paneles capacitivos, p. ej. US 9116582).
# - Frecuencia de muestreo táctil: la mayoría de teléfonos desde 120 Hz (cada 8,33 ms); algunos de videojuegos 240 Hz o más
#   (TechRadar, Beebom, YugaTech). Es distinta de la frecuencia de refresco de la imagen.
# - Agua: es conductora y la pantalla puede confundir una gota con un dedo; los fabricantes combinan autocapacidad y capacidad mutua
#   para distinguirlas (Inside Science/AIP; Universidad de Washington, RainCheck 2018; Xiaomi).
# - Historia: E. A. Johnson, Royal Radar Establishment (Malvern, Reino Unido), artículo de 1965, y en 1968 su uso para el control
#   de tráfico aéreo; Frank Beck y Bent Stumpe en el CERN: propuesta de 1972 y primera pantalla capacitiva en 1973 para la sala de
#   control del acelerador SPS (CERN Courier, CERN Bulletin); George Samuel Hurst y el "Elograph" en la Universidad de Kentucky
#   (1971), base de las pantallas resistivas (ORNL; patente CA930672A); IBM Simon (1994); Nintendo DS (2004, resistiva con lápiz);
#   FingerWorks (Wayne Westerman y John Elias), comprada por Apple en 2005; iPhone presentado en enero de 2007.
# - 3D Touch: iPhone 6s (2015), retirado desde la línea iPhone 11 (2019) a favor de "Haptic Touch".
ESCENAS = [
 ("s01", "Febrero de dos mil diez. Corea del Sur, en plena ola de frío. Según contó entonces la prensa, había gente que usaba una salchicha para manejar su iPhone. Sí: una salchicha. Así podían escribir mensajes sin quitarse los guantes."),
 ("s02", "Y aquí viene lo raro: con un guante grueso, la pantalla no reacciona. Con la uña, tampoco. Puedes apretar todo lo que quieras, y nada. Pero con una salchicha, sí funciona. Porque tu pantalla no siente la presión de tu dedo. Siente algo mucho más extraño."),
 ("s03", "Quédate hasta el final, porque te voy a explicar por qué la salchicha funciona y tu uña no, y cuál es el error que casi todos cometemos cuando la pantalla no nos hace caso."),
 ("s04", "Esto es lo que pasa realmente dentro de la pantalla de tu celular cada vez que la tocas."),
 ("s05", "Empecemos por lo que ves. Una pantalla de celular parece una sola pieza de vidrio. Pero en realidad es un sándwich de varias capas, cada una con un trabajo distinto."),
 ("s06", "Abajo está la pantalla que forma la imagen, con millones de puntos de luz. Arriba, el vidrio que protege todo. Y entre los dos, casi invisible, hay una capa que es la que de verdad siente tu dedo."),
 ("s07", "Esa capa es una rejilla. Son líneas finísimas de un material conductor y transparente, llamado óxido de indio y estaño. Unas líneas van de arriba abajo, en columnas, y otras de lado a lado, en filas. Son tan delgadas y transparentes que no las ves, aunque estén delante de la imagen."),
 ("s08", "En cada punto donde una fila se cruza con una columna se forma algo que los ingenieros llaman un capacitor: dos conductores muy cerca, separados por un aislante, que guardan un poquito de carga eléctrica entre ellos."),
 ("s09", "El celular manda pulsos eléctricos por las líneas, una tras otra, y mide cuánta carga pasa de una a otra en cada cruce. Mientras nadie toca la pantalla, esos números son siempre más o menos iguales. Es como una cuadrícula en silencio."),
 ("s10", "Ahora acerca el dedo. Tu cuerpo está hecho en gran parte de agua con sales, y eso conduce la electricidad. Cuando la yema llega al vidrio, se convierte en un tercer conductor que se mete en ese campo eléctrico y se roba una parte."),
 ("s11", "En los cruces que están justo debajo de tu dedo, la carga que pasa de una línea a otra baja un poquito. Es un cambio diminuto, pero el chip de la pantalla lo nota. Y ese es todo el secreto: la pantalla no siente tu dedo, siente cómo tu dedo desvía la electricidad."),
 ("s12", "Por eso no hace falta apretar. Basta con rozar el vidrio. De hecho, el dedo ni siquiera toca la rejilla: hay vidrio en medio. El campo eléctrico atraviesa el vidrio, y tu dedo lo altera desde fuera."),
 ("s13", "Y ahora la uña. La uña es de queratina, un material que casi no conduce la electricidad. Para la rejilla, una uña es como un trozo de plástico. Lo mismo pasa con un guante de lana o de cuero: tu dedo está ahí dentro, pero demasiado lejos y aislado."),
 ("s14", "La salchicha, en cambio, tiene agua y sal, igual que tu dedo. Conduce lo suficiente como para alterar el campo eléctrico. Para la pantalla, una salchicha se parece mucho más a un dedo que tu propia uña. Ese es el misterio resuelto."),
 ("s15", "Pero falta lo más importante: ¿cómo sabe exactamente dónde estás tocando? Las líneas de la rejilla suelen estar separadas por unos cinco milímetros, menos que el ancho de la yema de un dedo. Así que un dedo siempre cubre varios cruces a la vez."),
 ("s16", "El chip arma un pequeño mapa con todos los cruces que cambiaron, como una mancha. Unos cambiaron mucho, los del centro, y otros un poco, los de la orilla. Y calcula el centro de esa mancha. Gracias a ese cálculo, sabe dónde está tu dedo con mucha más precisión que la separación entre las líneas."),
 ("s17", "Y lo hace una y otra vez. La mayoría de los teléfonos revisan toda la rejilla al menos ciento veinte veces por segundo: una vez cada ocho milésimas de segundo. Algunos celulares pensados para videojuegos lo hacen doscientas cuarenta veces por segundo, o más."),
 ("s18", "Como cada cruce se mide por separado, la pantalla puede ver varios dedos a la vez. Por eso puedes pellizcar una foto para hacerla más grande o girarla con dos dedos. Eso se llama multitáctil."),
 ("s19", "El chip también aprende a reconocer formas. Una mancha grande y alargada en la orilla de la pantalla probablemente es la palma de tu mano o tu mejilla durante una llamada. Y en ese caso, la ignora. Es un trabajo más de programas que de vidrio."),
 ("s20", "Ahora, no todas las pantallas táctiles funcionan así. Durante muchos años, la más común era otra: la resistiva. Seguro la has usado en algún cajero, en una máquina de un banco o en consolas portátiles."),
 ("s21", "La pantalla resistiva tiene dos capas flexibles separadas por un espacio diminuto. Cuando aprietas, la capa de arriba se dobla y toca la de abajo. En ese punto se cierra el circuito, y midiendo el voltaje se calcula dónde fue."),
 ("s22", "Esa sí necesita presión. Por eso funciona con la uña, con guantes o con un lápiz de plástico. La consola Nintendo DS, de dos mil cuatro, usaba una pantalla así, con su lápiz. Pero es menos precisa, se raya más, y le cuesta mucho detectar dos dedos a la vez."),
 ("s23", "¿Y de dónde salió todo esto? La primera pantalla táctil para dedos la describió en mil novecientos sesenta y cinco un ingeniero británico, Eric Johnson, del Royal Radar Establishment, en Malvern, Inglaterra. Y en mil novecientos sesenta y ocho explicó cómo usarla en el control del tráfico aéreo."),
 ("s24", "A principios de los setenta, en el CERN, el laboratorio europeo de física de partículas, dos ingenieros, Frank Beck y Bent Stumpe, construyeron una pantalla capacitiva transparente para la sala de control de uno de sus aceleradores. La primera se fabricó en mil novecientos setenta y tres."),
 ("s25", "Más o menos al mismo tiempo, en mil novecientos setenta y uno, en la Universidad de Kentucky, en Estados Unidos, Samuel Hurst y sus estudiantes crearon un sensor táctil llamado Elograph. De esa línea de trabajo salieron las pantallas resistivas."),
 ("s26", "En mil novecientos noventa y cuatro salió a la venta el IBM Simon, considerado uno de los primeros teléfonos inteligentes. Tenía pantalla táctil, pero se usaba con un lápiz."),
 ("s27", "El gran salto llegó después. En dos mil cinco, Apple compró una pequeña empresa llamada FingerWorks, fundada por Wayne Westerman y John Elias, que fabricaba superficies multitáctiles. Y en enero de dos mil siete presentó el iPhone, con una pantalla capacitiva que se manejaba solo con los dedos. Desde entonces, casi todos los celulares funcionan así."),
 ("s28", "Ahora sí, el error más común. Muchos creemos que si la pantalla no responde, hay que apretar más fuerte. Pero en una pantalla capacitiva, apretar no sirve de nada: lo que cuenta es el contacto de la piel con el vidrio, no la fuerza."),
 ("s29", "Hubo un intento de que la pantalla midiera la fuerza. En dos mil quince, Apple añadió al iPhone seis ese una función llamada 3D Touch, con sensores extra debajo del vidrio. Pero a partir de los iPhone once, en dos mil diecinueve, la fue quitando, y la cambió por un toque largo con vibración."),
 ("s30", "Cuando la pantalla no te obedece, casi siempre es por otra cosa. Por ejemplo, el agua. El agua también conduce la electricidad. Una gota en el vidrio puede parecer un dedo, y la pantalla toca cosas sola. Con los dedos mojados, la mancha se deforma y el celular se confunde."),
 ("s31", "Los fabricantes intentan resolverlo combinando dos formas de medir: cada línea por separado y cada cruce. El agua y un dedo dejan huellas eléctricas distintas, y el programa intenta distinguirlas. Pero no siempre lo logra."),
 ("s32", "Otras veces es el frío. Con los dedos muy fríos y secos, la piel conduce peor, y el toque se nota menos. Y algunos protectores de pantalla muy gruesos alejan el dedo de la rejilla. Por eso existen guantes especiales con hilos conductores en las puntas de los dedos."),
 ("s33", "Y un dato curioso para terminar. Tu celular no es el único que te mide así. Muchos botones táctiles de elevadores, estufas eléctricas y lámparas funcionan con el mismo truco: no tienen nada que se mueva, solo sienten cómo tu cuerpo cambia un campo eléctrico."),
 ("s34", "Así que vuelve a pensar en esa salchicha en Corea del Sur. No es magia, ni un truco raro. Es la misma razón por la que tu pantalla te obedece todos los días: no siente tu peso, ni tu calor. Siente que eres un poco conductor, como cualquier cosa con agua y sal."),
 ("s35", "Y te pregunto: ¿tú qué prefieres, una pantalla táctil o los botones de antes? ¿Alguna vez tu celular tocó cosas solo, por una gota de agua? Cuéntamelo en los comentarios."),
 ("s36", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que siempre aprieta la pantalla con todas sus fuerzas. Nos vemos en el próximo video."),
]
