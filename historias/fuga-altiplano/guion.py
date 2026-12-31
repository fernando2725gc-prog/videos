# -*- coding: utf-8 -*-
# "La fuga del Altiplano y la recaptura" (formato "Casos reales: cómo los atraparon", K12)
# Fuentes (verificadas el 2026-12-31):
# - Wikipedia ES "Joaquín Guzmán Loera" (sección "Planificación y fuga") y "Operación Cisne Negro";
#   Wikipedia EN "2016 recapture of El Chapo".
# - Rueda de prensa del comisionado Monte Alejandro Rubido (12/07/2015), recogida por CNN en Español,
#   Excélsior, Milenio, El Informador y Multimedios: medidas del hueco, el pozo, el túnel y la moto sobre rieles.
# - Declaraciones de la procuradora Arely Gómez (enero de 2016), recogidas por Expansión, La Silla Rota y AP:
#   la película biográfica y el constructor de túneles como vías que llevaron a Los Mochis.
# - El Universal, Excélsior y Expansión (julio y septiembre de 2015) sobre los funcionarios procesados.
# Datos que las fuentes dan distintos y que en el guion se dicen con cautela:
# - Longitud del túnel: la versión oficial habla de kilómetro y medio EN LÍNEA RECTA de punto a punto;
#   Rubido dijo que la longitud total excavada no estaba determinada. En el guion se dice así.
# - Anchura: "setenta a ochenta centímetros" según Rubido. Altura: un metro setenta. Se dan ambas.
# - Los mil ochocientos metros cúbicos de tierra son un CÁLCULO periodístico (Página/12), no un dato oficial:
#   en el guion se dice "una estimación de la prensa", nunca como cifra de la investigación.
# - Colonia de salida: las notas dicen "Santa Juanita" o "San Juanita". En el guion: "una casa a medio construir
#   al suroeste del penal", sin cerrar el nombre.
# - Número de funcionarios: siete órdenes de aprehensión en julio, treinta retenidos en la SEIDO, trece
#   exmandos en septiembre y un total de veinte imputados según El Universal. Se dice que las cifras cambiaron.
# - Detención final: el cuerpo de la Wikipedia en español dice "en una carretera"; la versión en inglés precisa
#   unos veinte kilómetros al sur de Los Mochis, cerca de Juan José Ríos. En el guion se dice así.
# - Extradición: 19 de enero de 2017 según la prensa; la Wikipedia en español fecha el 20. Se dicen las dos.
# Sobriedad: no se glorifica al personaje, no se usan sus frases como lema, no se detallan métodos de
# construcción más allá de lo que publicaron los medios, y no se describe violencia gráfica.
SUBS = True
PAD = 1.2

ESCENAS = [
 ("s01", "Ocho y cincuenta y dos de la noche del once de julio de dos mil quince. Penal del Altiplano, Estado de México. Una cámara graba a un preso que camina hacia la regadera de su celda."),
 ("s02", "Es la última imagen que existe de él dentro de la cárcel de máxima seguridad más vigilada de México. Cuando los custodios entran, la celda está vacía."),
 ("s03", "Y aquí está lo que hace único a este caso. El hombre que construyó un túnel de kilómetro y medio para salir no cayó por un túnel. Quédate hasta el final, porque lo delataron dos cosas que él mismo buscó."),
 ("s04", "Esta es la historia real de la fuga mejor planeada de la historia de México, y de los ciento ochenta y un días que tardaron en encontrarlo."),
 ("s05", "Antes de empezar, una advertencia. Este video no va de admirar a nadie. Va de ingeniería, de vigilancia y de un error de cálculo. Al final del video vas a ver cuál fue."),
 ("s06", "Centro Federal de Readaptación Social número uno. Almoloya de Juárez. Muros de concreto, sensores, perros, trescientas cámaras. Hasta esa noche, nadie se había escapado de ahí."),
 ("s07", "Porque no era la primera vez. El diecinueve de enero de dos mil uno se había escapado del penal de Puente Grande, en Jalisco. La versión que quedó en el expediente es que salió escondido en un carro de lavandería."),
 ("s08", "Por aquella fuga quedaron implicados quince funcionarios del penal. Fíjate en el patrón, porque se va a repetir: la puerta no se abre sola."),
 ("s09", "Estuvo trece años prófugo. Lo detuvieron el veintidós de febrero de dos mil catorce, en un departamento de Mazatlán, sin que se disparara un solo tiro."),
 ("s10", "Estados Unidos ya había pedido su extradición. En México se dijo entonces que el trámite llevaría años, y lo mandaron al Altiplano, la cárcel construida precisamente para que de ahí no saliera nadie."),
 ("s11", "Trece meses después, salió de ahí."),
 ("s12", "El preso estaba en la estancia veinte del pasillo dos. Tenía una cámara apuntando a su celda las veinticuatro horas. Y un brazalete en el tobillo que avisaba si se movía."),
 ("s13", "Pero había un detalle de arquitectura. En la zona de la regadera, un murito pequeño tapaba la vista de la cámara. Un rectángulo de piso que nadie veía nunca."),
 ("s14", "Era por pudor. Un preso tiene derecho a bañarse sin que lo graben. Ese derecho creó un punto ciego de menos de dos metros cuadrados."),
 ("s15", "Y justo ahí, exactamente ahí, apareció después el agujero."),
 ("s16", "Cincuenta centímetros por cincuenta. Metro y medio de hondo. Debajo, un pozo vertical de unos diez metros con una escalera de obra."),
 ("s17", "Y al final del pozo, un túnel. Metro setenta de alto. Entre setenta y ochenta centímetros de ancho. Lo bastante para caminar ligeramente encorvado."),
 ("s18", "Tenía alumbrado eléctrico. Tenía tubería de pevecé, probablemente para llevar aire. Y tenía rieles, como los de una mina."),
 ("s19", "Sobre esos rieles, una motocicleta adaptada. Según el comisionado de seguridad de entonces, servía para sacar la tierra de la excavación y meter las herramientas."),
 ("s20", "Una moto de dos tiempos convertida en locomotora, bajo una cárcel de máxima seguridad, durante meses, sin que nadie arriba oyera nada raro."),
 ("s21", "El túnel salía a kilómetro y medio en línea recta, en una casa a medio construir al suroeste del penal. Una obra negra cualquiera, en un terreno comprado a nombre de otros."),
 ("s22", "Ojo con esta cifra, porque se repite mal. Kilómetro y medio es la distancia en línea recta de punto a punto. El comisionado dijo que la longitud total excavada no estaba determinada."),
 ("s23", "Y hay otro número que circula mucho. La prensa calculó que para abrir ese túnel hubo que sacar más de mil ochocientos metros cúbicos de tierra. Es una estimación periodística, no un dato de la investigación."),
 ("s24", "Aun siendo una estimación, da una idea. Mil ochocientos metros cúbicos son unos doscientos camiones de volteo. Doscientos camiones de tierra que salieron de una casa en obra negra sin que nadie preguntara."),
 ("s25", "Y esa es la primera conclusión incómoda del caso. Para que un túnel así exista no basta con dinero. Hace falta que mucha gente mire para otro lado."),
 ("s26", "Lo que pasó después lo cuentan los expedientes. En julio de dos mil quince, un juez libró siete órdenes de aprehensión contra funcionarios del penal."),
 ("s27", "Treinta custodios y directivos quedaron retenidos para declarar. En septiembre detuvieron a trece exmandos más. El Universal contó veinte imputados, entre ellos dos del Cisen."),
 ("s28", "Las cifras cambiaron varias veces, así que no te quedes con una sola. Quédate con los cargos. La más alta era la excoordinadora general de los penales federales. Debajo, el director del Altiplano."),
 ("s29", "Tres custodios y el jefe de supervisores del centro de control recibieron formal prisión por evasión de reo. Es decir, por el delito de dejar escapar a alguien."),
 ("s30", "Mientras tanto, él estaba afuera. Y empezó la búsqueda más cara de la historia reciente de México."),
 ("s31", "Y conste que el túnel en sí no era nuevo. Esa organización llevaba años perforando túneles para pasar droga bajo la frontera. Lo nuevo fue apuntar uno hacia adentro, contra una cárcel."),
 ("s32", "Aquí es donde la historia cambia de género. Porque el error no estuvo en el túnel. El túnel funcionó perfectamente. El error fue otro."),
 ("s33", "Octubre de dos mil quince. Tres meses después de la fuga. Las fuerzas federales lo localizan en la zona de Tamazula, en Durango, pegado a la sierra de Sinaloa."),
 ("s34", "Hay un operativo. Él escapa, pero escapa herido. El gabinete de seguridad lo confirmó y negó que hubiera habido un enfrentamiento. Se le fue de las manos por muy poco."),
 ("s35", "Y la pregunta es: después de tres meses sin rastro, ¿cómo supieron de pronto en qué cerro de Durango estaba?"),
 ("s36", "La respuesta la dio la propia procuradora general en enero de dos mil dieciséis, y es casi increíble. Él quería que hicieran una película sobre su vida."),
 ("s37", "Para eso, a través de sus abogados, buscó contacto con actrices y con productores. La procuradora dijo que ese fue uno de los aspectos que permitieron ubicarlo. No dio nombres."),
 ("s38", "Piénsalo un segundo. Había construido kilómetro y medio de túnel para que nadie supiera dónde estaba. Y luego abrió una línea de comunicación con gente del cine para que el mundo supiera quién era."),
 ("s39", "Cada mensaje, cada intermediario, cada viaje de alguien a la sierra es un punto en un mapa. Y la inteligencia de comunicaciones vive exactamente de eso: de los puntos, no de las palabras."),
 ("s40", "Pero todavía faltaba una pieza, y es la que cierra el círculo del principio."),
 ("s41", "La misma procuradora contó que uno de los principales constructores de túneles de su organización llevó a las autoridades hasta una colonia de Los Mochis, en Sinaloa."),
 ("s42", "Léelo otra vez. El hombre que sabía hacer túneles fue el que señaló la casa. Lo que lo sacó del penal fue, al final, lo que lo metió en una celda peor."),
 ("s43", "A principios de diciembre de dos mil quince había llegado, además, una denuncia anónima. Hombres armados y encapuchados en el fraccionamiento Las Palmas, en Los Mochis."),
 ("s44", "La Armada, la procuraduría y otras corporaciones montaron operativos de inteligencia en la zona. Vigilaron esa casa cerca de un mes."),
 ("s45", "Vieron movimientos raros. Vieron llegar un vehículo. Y decidieron que ya no podían esperar más."),
 ("s46", "Y aquí conviene decir una cosa: la versión oficial que dieron los funcionarios mexicanos es que el objetivo original del operativo no era él, sino un jefe de sicarios de la organización, y que lo encontraron a él también. Esa es la versión que quedó registrada."),
 ("s47", "Ocho de enero de dos mil dieciséis. Cuatro de la mañana. Operación Cisne Negro."),
 ("s48", "Diecisiete marinos de fuerzas especiales entran a la casa. Derriban la puerta con un mazo. Dentro hay once personas armadas."),
 ("s49", "El tiroteo dura minutos. Mueren cinco de los agresores. Un marino resulta herido. Hay detenidos. No voy a entrar en más detalles de esa parte."),
 ("s50", "Y mientras eso pasa en la planta baja, él no está peleando. Está bajando."),
 ("s51", "La casa tenía un túnel escondido que conectaba con el alcantarillado de la ciudad. Otra vez un túnel. Otra vez por abajo."),
 ("s52", "Pero esa madrugada había llovido. El agua del drenaje subió. Y los dos hombres que iban por ahí tuvieron que salir a la calle, empapados, a plena luz."),
 ("s53", "Roban un auto a punta de pistola. Suben a la carretera. Y a los pocos minutos, una patrulla de la Policía Federal los para."),
 ("s54", "La versión en inglés del expediente precisa el punto: unos veinte kilómetros al sur de Los Mochis, cerca de Juan José Ríos. Los agentes no sabían a quién acababan de detener."),
 ("s55", "Los llevaron a un motel de las afueras a esperar refuerzos, porque eran cuatro policías y les habían avisado que venía gente en camino. Esperaron ahí hasta que llegó la Marina."),
 ("s56", "Ciento ochenta y un días después del once de julio, el hombre más buscado de México estaba sentado en el cuarto de un motel de carretera."),
 ("s57", "Y un día después de la captura, la revista Rolling Stone publicó la entrevista que el actor Sean Penn le había hecho en la sierra. El proyecto de película no solo lo delató. Además se publicó tarde."),
 ("s58", "El diecinueve de enero de dos mil diecisiete lo entregaron a Estados Unidos. Algunas fuentes fechan la extradición el veinte. El juicio empezó el cinco de noviembre de dos mil dieciocho, en Brooklyn."),
 ("s59", "El doce de febrero de dos mil diecinueve fue declarado culpable de los diez delitos. El diecisiete de julio lo sentenciaron a cadena perpetua más treinta años. Hoy está en la prisión de máxima seguridad de Florence, Colorado, en Estados Unidos. No hay túnel debajo."),
 ("s60", "Así que volvamos a la pregunta del principio. ¿Cuál fue el error de cálculo? Él resolvió el problema físico. Kilómetro y medio de roca, diez metros de profundidad, un punto ciego de dos metros cuadrados. Eso lo resolvió."),
 ("s61", "Lo que no resolvió es que un plan solo es secreto mientras nadie necesite contarlo. El constructor habló. Los intermediarios del cine dejaron rastro. Y ningún túnel protege de eso."),
 ("s62", "Por eso en este canal lo contamos así: el dinero compra ingeniería, compra silencio y compra tiempo. Lo que nunca ha podido comprar es que la gente no hable."),
 ("s63", "Y ahí te dejo la pregunta. Después de todo esto, ¿qué falló más en el Altiplano: la tecnología o las personas? Había trescientas cámaras y un brazalete, y aun así alguien cavó debajo durante meses."),
 ("s64", "Escribe en los comentarios \"tecnología\" o \"personas\", y cuéntame desde qué país nos ves. Leo todos los comentarios la primera hora."),
 ("s65", "Si este caso te atrapó, aquí a la izquierda tienes el robo del Museo Nacional de Antropología, donde ciento once piezas aparecieron en el clóset de una casa a veinte kilómetros del museo. Y a la derecha, el que YouTube eligió para ti. Suscríbete en el círculo de arriba para no perderte el siguiente caso."),
]
