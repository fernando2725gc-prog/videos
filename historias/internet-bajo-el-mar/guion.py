# -*- coding: utf-8 -*-
# "Cómo funciona Internet bajo el mar: los cables submarinos que cruzan océanos"
# Fuentes: TeleGeography (mapa 2025: 597 sistemas activos o en construcción; ~570 en servicio en feb. 2025;
#   ~1,4 millones de km en servicio a inicios de 2024; mythbusting 2023: "más del 99 % del tráfico intercontinental" es cierto,
#   aunque no se puede calcular con precisión); ICPC (150-200 averías al año, 70-80 % por pesca y anclas; mordidas de tiburón
#   cocodrilo en Canarias, 1985-1987; ninguna avería por peces entre 2007 y 2014, según TeleGeography con datos del ICPC);
#   Britannica / textos técnicos (repetidores cada ~50-60 km, alimentados desde tierra con hasta ~15 kV; cable de aguas profundas
#   de ~17-25 mm; blindado y enterrado ~1 m cerca de la costa, ligero en el fondo a partir de ~1.000 m);
#   IEEE Spectrum / PBS / History (1858: mensaje de 98 palabras de la reina Victoria, unas 17 horas; el cable falló en unas tres
#   semanas; 1866: Great Eastern, Heart's Content, 27 de julio); Microsoft (MAREA, 6.600 km, Virginia Beach-Bilbao, terminado
#   en sept. 2017, operado por Telxius; 160 Tbps de diseño inicial); Google (Curie llega a Valparaíso en abril de 2019, unos
#   10.000 km hasta Los Ángeles; Firmina anunciado en 2021, de la costa este de EE. UU. a Las Toninas, Argentina, primero capaz
#   de funcionar alimentado desde un solo extremo); NPR / SBS (Tonga, 15 ene. 2022: cable de 827 km cortado, unos 38 días sin
#   Internet, el barco Reliance reemplazó 92 km); Heezen y Ewing 1952 (Grand Banks, 18 nov. 1929: cortes en secuencia durante
#   unas 13 horas; corriente de turbidez de unos 60-100 km/h).
ESCENAS = [
 ("s01", "Ahora mismo, este video está llegando a tu pantalla. Y casi todo el mundo cree que Internet viaja por el aire, rebotando en satélites que dan vueltas alrededor de la Tierra."),
 ("s02", "Pero no. Si el video viene de otro continente, lo más probable es que haya cruzado el océano por el fondo del mar. Por un cable más o menos del grosor de una manguera de jardín, tirado sobre el lecho marino, a kilómetros de profundidad."),
 ("s03", "Y quédate hasta el final, porque en mil novecientos veintinueve un terremoto cortó los cables del Atlántico uno por uno, durante horas. Y esos cortes revelaron algo que nadie había visto nunca en el fondo del océano."),
 ("s04", "Esto es lo que pasa realmente dentro de Internet bajo el mar. Pieza por pieza."),
 ("s05", "Primero, la escala. Según la empresa TeleGeography, que hace el mapa más conocido de estos cables, hay alrededor de quinientos setenta cables submarinos en servicio en el mundo. Y decenas más en construcción."),
 ("s06", "Juntos suman casi un millón cuatrocientos mil kilómetros. Es suficiente para darle la vuelta a la Tierra unas treinta y cinco veces."),
 ("s07", "Y se calcula que más del noventa y nueve por ciento de los datos que viajan entre continentes pasan por ellos. Mensajes, videos, llamadas, pagos con tarjeta. Casi todo va por debajo del agua."),
 ("s08", "Primera pieza: la fibra óptica. En el centro del cable hay unos hilos de vidrio tan delgados como un cabello. Y por dentro de cada hilo no viaja electricidad. Viaja luz."),
 ("s09", "La luz se enciende y se apaga miles de millones de veces por segundo. Encendido es un uno, apagado es un cero. Así, con destellos, viaja todo lo que haces en Internet."),
 ("s10", "¿Y por qué la luz no se escapa del hilo? Porque el vidrio del centro y el de alrededor son distintos. Cuando la luz intenta salir, rebota hacia adentro, como en un tobogán de espejos. Y sigue avanzando, aunque el cable se doble."),
 ("s11", "Dentro del vidrio, la luz va a unos doscientos mil kilómetros por segundo. Un poco más lento que en el vacío, pero suficiente para cruzar el Atlántico en una fracción de segundo."),
 ("s12", "Y hay un truco más: por un mismo hilo pueden viajar muchos colores de luz a la vez, cada uno con su propia información, sin mezclarse. Como varios carriles invisibles en la misma carretera."),
 ("s13", "Segunda pieza: el cable que protege esos hilos. En el fondo del océano mide unos dos centímetros. Por dentro lleva los hilos de vidrio en un tubo, alambres de acero que le dan fuerza, una capa de cobre y una cubierta de plástico."),
 ("s14", "Cerca de la costa, en cambio, el cable es mucho más grueso. Lleva una o dos capas de alambre de acero, como una armadura, porque ahí están los barcos de pesca y las anclas."),
 ("s15", "Tercera pieza: los repetidores. Aunque el vidrio es muy transparente, después de muchos kilómetros la luz se debilita. Por eso, más o menos cada cincuenta o sesenta kilómetros, el cable tiene una cápsula que vuelve a darle fuerza a la señal."),
 ("s16", "Pero los repetidores necesitan energía. Y en el fondo del mar no hay enchufes. Para eso sirve la capa de cobre: desde la costa le mandan corriente a todo el cable, con un voltaje que puede llegar a unos quince mil voltios."),
 ("s17", "Cuarta pieza: el barco cablero. Estos cables no se tienden por partes. Un barco especial carga miles de kilómetros de cable enrollado en tanques gigantes, y lo va soltando poco a poco mientras avanza."),
 ("s18", "Cerca de la costa, un arado submarino abre una zanja en el fondo y entierra el cable, normalmente alrededor de un metro. Más lejos, donde el mar ya es muy profundo, el cable simplemente se deja apoyado sobre el lecho marino."),
 ("s19", "Quinta pieza: la estación de amarre. Es el lugar donde el cable sale del mar. Suele ser un edificio discreto cerca de una playa. Desde ahí, los datos siguen por tierra hasta los centros de datos y, al final, hasta tu celular."),
 ("s20", "Un ejemplo en nuestro idioma: el cable MAREA, de Microsoft y Facebook, une Virginia Beach, en Estados Unidos, con Bilbao, en España. Mide unos seis mil seiscientos kilómetros, se terminó en dos mil diecisiete y lo opera Telxius, una empresa de Telefónica."),
 ("s21", "Y en Sudamérica, el cable Curie, de Google, llegó en dos mil diecinueve a una playa de Valparaíso, en Chile, después de recorrer unos diez mil kilómetros desde Los Ángeles."),
 ("s22", "Otro cable de Google, llamado Firmina, se anunció en dos mil veintiuno para unir la costa este de Estados Unidos con Las Toninas, en Argentina. Su novedad: puede funcionar recibiendo energía desde un solo extremo, a pesar de su enorme distancia."),
 ("s23", "Ahora, ¿qué pasa cuando un cable se rompe? Pasa más de lo que crees. Según el Comité Internacional de Protección de Cables, hay entre ciento cincuenta y doscientas averías al año en todo el mundo."),
 ("s24", "Y la mayoría, entre el setenta y el ochenta por ciento, las provocan accidentes humanos: redes de pesca que arrastran el fondo, o anclas de barcos que se sueltan y lo enganchan."),
 ("s25", "¿Y los tiburones? Es un mito muy famoso. Hubo casos reales: entre mil novecientos ochenta y cinco y mil novecientos ochenta y siete, cerca de las Islas Canarias, un tiburón cocodrilo mordió un cable de fibra óptica. Pero hoy las mordidas de peces son una causa casi inexistente."),
 ("s26", "Para repararlo, sale un barco con un garfio que baja hasta el fondo, engancha el cable y lo sube a la superficie. Ahí se corta la parte dañada, se empalma un trozo nuevo y se vuelve a bajar. Puede tardar días, o semanas."),
 ("s27", "El caso más duro fue el de Tonga, en el Pacífico. El quince de enero de dos mil veintidós, la erupción de un volcán submarino destrozó el único cable que conectaba las islas con el mundo, de ochocientos veintisiete kilómetros."),
 ("s28", "Tonga quedó casi incomunicada durante unos treinta y ocho días. El barco de reparación tuvo que reemplazar noventa y dos kilómetros de cable. Mientras tanto, solo quedaban unas pocas conexiones por satélite."),
 ("s29", "Ahora, un poco de historia. La idea no es nueva. En mil ochocientos cincuenta y ocho se tendió el primer cable de telégrafo a través del Atlántico. La reina Victoria envió un saludo de noventa y ocho palabras al presidente de Estados Unidos. Tardó unas diecisiete horas en llegar."),
 ("s30", "Ese cable falló a las pocas semanas. Pero en mil ochocientos sesenta y seis, el barco más grande de su época, el Great Eastern, tendió uno que sí funcionó. Desde entonces, los continentes nunca dejaron de estar conectados por el fondo del mar."),
 ("s31", "Ahora, el error más común: pensar que el Internet de otro país te llega por satélite. Los satélites sirven para lugares aislados, barcos o aviones. Pero transportan una parte muy pequeña de los datos entre continentes. El trabajo pesado lo hacen los cables."),
 ("s32", "Y lo prometido. El dieciocho de noviembre de mil novecientos veintinueve hubo un terremoto frente a Terranova, en Canadá. Varios cables del Atlántico se cortaron enseguida. Pero otros, más lejos y más profundos, se fueron cortando uno por uno durante unas trece horas."),
 ("s33", "Años después, en mil novecientos cincuenta y dos, los científicos Bruce Heezen y Maurice Ewing usaron las horas exactas de cada corte para explicar lo que pasó: una avalancha de lodo y arena bajó por el fondo del océano, rompiendo cable tras cable. Según sus cálculos, a decenas de kilómetros por hora."),
 ("s34", "Nadie la había visto. Pero los cables, sin quererlo, la midieron. Fue una de las primeras pruebas de que existen esas avalanchas submarinas, que hoy se llaman corrientes de turbidez."),
 ("s35", "Así que la próxima vez que mandes un mensaje a alguien en otro continente, piensa en el viaje: destellos de luz dentro de un hilo de vidrio, por el fondo del mar, a kilómetros de profundidad, y en menos de un segundo."),
 ("s36", "Y te pregunto: si un día se cortaran todos los cables, ¿qué es lo que más extrañarías de Internet? Te leo en los comentarios."),
 ("s37", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que siempre pensó que Internet llegaba por satélite. Nos vemos en el próximo video."),
]
