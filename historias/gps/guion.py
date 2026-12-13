# -*- coding: utf-8 -*-
# "Cómo funciona el GPS: relojes en el espacio que saben dónde estás"
# Fuentes: GPS.gov, "Space Segment" (constelación base de 24 satélites en 6 planos; la Fuerza Espacial mantiene 31 operativos
#   desde hace más de una década; órbita media a unos 20.200 km; dos vueltas al día), "GPS Accuracy" (teléfonos: unos 4,9 m
#   con cielo despejado; peor cerca de edificios, puentes y árboles), "Selective Availability" (apagada en mayo de 2000 por
#   orden de Bill Clinton; con ella la precisión civil era de unos 100 m), "Timing" (telecomunicaciones, bancos y redes
#   eléctricas usan la hora del GPS); GPS.gov "Control Segment" (estaciones de monitoreo y antenas en tierra).
# Relatividad: Penn State GEOG 862 "The Satellite Clock" y Ohio State (Pogge), "Real-World Relativity: The GPS Navigation System":
#   relatividad especial -7 µs/día, general +45 µs/día, neto +38 µs/día; sin corregir, errores de unos 10 km al día;
#   los relojes se ajustan a 10,22999999543 MHz antes del lanzamiento.
# Historia: primer satélite Navstar (bloque I) en 1978; vuelo KAL 007 derribado el 1 de sept. de 1983 (269 muertos) y anuncio de
#   Reagan de abrir el GPS a uso civil (sept. 1983); capacidad operativa completa declarada en 1995.
# Señal: llega por debajo del ruido térmico (espectro ensanchado, código conocido); 1 µs de error de reloj ≈ 300 m.
ESCENAS = [
 ("s01", "Abres el mapa en tu celular y, en un par de segundos, aparece un punto azul justo donde estás. Mucha gente cree que el teléfono le avisa al satélite dónde está, y que el satélite te está viendo desde el espacio."),
 ("s02", "Pero no. Tu celular no le manda nada a ningún satélite del GPS. Esos satélites solo transmiten, como una estación de radio. Ni siquiera saben que existes. El que hace todos los cálculos es tu teléfono."),
 ("s03", "Y quédate hasta el final, porque hay un detalle que casi nadie conoce: si los ingenieros no hubieran tenido en cuenta una teoría de Albert Einstein, el GPS se equivocaría kilómetros cada día. Y el error no dejaría de crecer."),
 ("s04", "Esto es lo que pasa realmente dentro del GPS. Pieza por pieza."),
 ("s05", "Primero, la idea básica. Imagina que estás en un campo y alguien grita a lo lejos. Si supieras a qué hora gritó y a qué hora te llegó el sonido, podrías calcular a qué distancia está. El GPS hace exactamente eso. Pero con señales de radio que viajan a la velocidad de la luz."),
 ("s06", "Primera pieza: los satélites. GPS significa Sistema de Posicionamiento Global. Es un sistema de Estados Unidos, lo opera su Fuerza Espacial, y lo puede usar gratis cualquier persona del mundo."),
 ("s07", "Está diseñado para tener al menos veinticuatro satélites funcionando, repartidos en seis órbitas alrededor de la Tierra. En la práctica hay más: desde hace años, la Fuerza Espacial mantiene unos treinta y uno en operación."),
 ("s08", "Vuelan a unos veinte mil doscientos kilómetros de altura. Es unas cincuenta veces más alto que la Estación Espacial Internacional. Y cada uno le da dos vueltas completas a la Tierra cada día."),
 ("s09", "Están repartidos para que, desde casi cualquier punto del planeta y a cualquier hora, siempre haya varios por encima del horizonte. Ninguno se queda quieto sobre tu ciudad: van pasando, y otros toman su lugar."),
 ("s10", "Segunda pieza: el reloj. Cada satélite lleva relojes atómicos, de los más precisos que existen. Y todo el tiempo transmite el mismo mensaje: quién es, dónde está exactamente, y la hora exacta en que envió la señal."),
 ("s11", "¿Por qué tanta precisión? Porque la señal viaja a unos trescientos mil kilómetros por segundo. Un error de solo una millonésima de segundo en el reloj se convierte en un error de unos trescientos metros en tu posición."),
 ("s12", "Tercera pieza: el viaje de la señal. Desde el satélite hasta tu mano, la señal tarda menos de una décima de segundo. Tu teléfono compara la hora en que salió con la hora en que llegó, y con esa diferencia calcula la distancia."),
 ("s13", "Y aquí viene algo sorprendente: cuando la señal llega al suelo es extremadamente débil. Tan débil que queda por debajo del ruido de fondo de las ondas de radio. Tu teléfono la encuentra porque sabe exactamente qué patrón buscar, como reconocer una voz conocida en medio de un estadio lleno."),
 ("s14", "Cuarta pieza: la trilateración. Con un solo satélite, tu teléfono sabe a qué distancia estás de él. Pero eso solo dice que estás en algún punto de una esfera enorme a su alrededor."),
 ("s15", "Con un segundo satélite, la posición se reduce al círculo donde se cruzan las dos esferas. Con un tercero, quedan solo dos puntos posibles. Y uno de ellos suele estar en el espacio o muy lejos de la superficie, así que se descarta."),
 ("s16", "Entonces, ¿para qué un cuarto satélite? Por el reloj de tu teléfono. No es atómico, y se adelanta o se atrasa un poquito. El cuarto satélite sirve para corregir ese error. Por eso el GPS necesita al menos cuatro satélites a la vista."),
 ("s17", "Al resolver esas distancias a la vez, tu teléfono obtiene tu latitud, tu longitud y tu altura. Y de regalo, la hora exacta. Lo repite una y otra vez, por eso el punto azul se mueve contigo cuando caminas."),
 ("s18", "¿Y qué tan preciso es? Según el gobierno de Estados Unidos, un teléfono con GPS suele acertar dentro de un círculo de unos cinco metros, con el cielo despejado. Cerca de edificios altos, puentes o árboles, la precisión empeora."),
 ("s19", "Eso pasa porque la señal rebota en las paredes antes de llegar a tu teléfono. Hace un camino más largo, y el teléfono calcula una distancia equivocada. Por eso, en el centro de una ciudad, a veces el punto azul salta de una calle a otra."),
 ("s20", "Quinta pieza: el control en tierra. Una red de estaciones repartidas por el mundo vigila los satélites todo el tiempo. Revisa sus órbitas y sus relojes, y les envía correcciones para que lo que transmiten sea exacto."),
 ("s21", "Y hay una ayuda extra. Si tu teléfono tuviera que recibir todos los datos directamente de los satélites, podría tardar varios minutos en ubicarte. Por eso los celulares usan el llamado GPS asistido: reciben esa información por la red móvil, y te encuentran en segundos."),
 ("s22", "Además, tu celular no usa solo el GPS. Hoy existen otros sistemas parecidos: GLONASS, de Rusia; Galileo, de la Unión Europea; y BeiDou, de China. La mayoría de los teléfonos modernos combinan varios a la vez."),
 ("s23", "Ahora, un poco de historia. El GPS nació como un proyecto militar del Departamento de Defensa de Estados Unidos. El primer satélite del sistema se lanzó en mil novecientos setenta y ocho."),
 ("s24", "En mil novecientos ochenta y tres, un avión de pasajeros de Korean Air Lines se desvió de su ruta y entró en el espacio aéreo de la Unión Soviética. Fue derribado, y murieron doscientas sesenta y nueve personas. Poco después, el presidente Ronald Reagan anunció que el GPS estaría disponible también para uso civil."),
 ("s25", "El sistema se declaró completamente operativo en mil novecientos noventa y cinco. Pero durante años, la señal para el público tenía un error añadido a propósito, llamado disponibilidad selectiva. Con él, la precisión para los civiles era de unos cien metros."),
 ("s26", "En mayo del año dos mil, por orden del presidente Bill Clinton, ese error se apagó. De un día para otro, el GPS de todo el mundo se volvió varias veces más preciso. Y eso abrió la puerta a los navegadores de los autos y, años después, a los mapas en el celular."),
 ("s27", "Ahora, el error más común: creer que el GPS necesita Internet. No. La ubicación funciona sin datos, incluso en medio del mar o en una montaña. Lo que necesita Internet es el mapa. Si lo descargas antes, puedes ver dónde estás aunque no tengas señal."),
 ("s28", "Y otro dato que casi nadie sabe: el GPS no solo sirve para ubicarte. Su hora exacta la usan las redes de telefonía, los bancos y las redes eléctricas para mantenerse sincronizados. Si un día faltara, no solo se perderían los mapas."),
 ("s29", "Y lo prometido: Einstein. Según su teoría de la relatividad, el tiempo no pasa igual para todos. Los satélites se mueven muy rápido, a casi cuatro kilómetros por segundo, y eso hace que sus relojes vayan un poquito más lento. Unos siete microsegundos al día."),
 ("s30", "Pero también están mucho más lejos del centro de la Tierra, donde la gravedad es más débil. Y allá arriba, el tiempo corre un poco más rápido: unos cuarenta y cinco microsegundos al día. Si juntas las dos cosas, los relojes de los satélites se adelantan unos treinta y ocho microsegundos cada día."),
 ("s31", "Parece nada. Pero acuérdate: una millonésima de segundo equivale a unos trescientos metros. Treinta y ocho millonésimas son más de diez kilómetros. Sin esa corrección, el GPS acumularía errores de unos diez kilómetros cada día. Y al día siguiente, el doble."),
 ("s32", "Por eso, antes del lanzamiento, los relojes de los satélites se ajustan para que en la Tierra vayan un poquito más lento. Y así, allá arriba, marcan exactamente el ritmo correcto. Cada vez que usas un mapa en tu celular, estás usando la teoría de Einstein."),
 ("s33", "Así que la próxima vez que veas ese punto azul, piensa en el viaje: señales de radio que salen de relojes atómicos a veinte mil kilómetros de altura, llegan en una fracción de segundo, y tu teléfono hace el resto. Sin decirle nada a nadie."),
 ("s34", "Y te pregunto: ¿alguna vez el GPS te llevó por el camino equivocado? ¿O te salvó de perderte? Cuéntame tu historia en los comentarios."),
 ("s35", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que siempre pensó que los satélites lo estaban viendo. Nos vemos en el próximo video."),
]
