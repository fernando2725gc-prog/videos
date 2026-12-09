# -*- coding: utf-8 -*-
# "Cómo funciona una central nuclear: al final, todo es para hervir agua"
# Fuentes: U.S. NRC, "The Pressurized Water Reactor (PWR)" y glosario (agua a presión que no hierve, ~155 bar);
# U.S. DOE, "Nuclear by the Numbers" y póster Nuclear Science Week (una pastilla ≈ una tonelada de carbón);
# DOE / Argonne / UChicago, Chicago Pile-1 (2 de diciembre de 1942, cancha de squash bajo las gradas de Stagg Field, 28 minutos);
# INL / Smithsonian, EBR-I (20 de diciembre de 1951, cuatro bombillas); World Nuclear Association (combustible ~3-5 % de U-235,
# un reactor comercial no puede explotar como una bomba); IAEA y Scientific American, reactores naturales de Oklo (Gabón);
# Red Eléctrica / Foro Nuclear (España, 7 reactores, ~20 % de la electricidad en 2024); EIA (las torres sueltan vapor de agua).
ESCENAS = [
 ("s01", "Esas torres gigantes con forma de reloj de arena, soltando nubes blancas al cielo. Casi todo el mundo piensa que es humo, o peor, radiación saliendo de una central nuclear."),
 ("s02", "Pero no es ninguna de las dos cosas. Es vapor de agua. Y aquí viene lo más sorprendente: una central nuclear, con toda su tecnología, al final sirve para lo mismo que una tetera. Para hervir agua."),
 ("s03", "Y quédate hasta el final, porque hace unos dos mil millones de años, en África, la propia naturaleza encendió un reactor nuclear. Sin ingenieros, sin máquinas, y funcionó durante miles de años."),
 ("s04", "Esto es lo que pasa realmente dentro de una central nuclear. Pieza por pieza."),
 ("s05", "Empecemos por lo básico. Casi toda la electricidad del mundo sale de la misma idea: hacer girar una turbina. Si giras un imán dentro de una bobina de cobre, aparece corriente eléctrica."),
 ("s06", "Una central de carbón quema carbón para hervir agua. Una de gas quema gas. El vapor empuja la turbina, y la turbina mueve el generador. La central nuclear hace exactamente lo mismo. Lo único que cambia es de dónde sale el calor."),
 ("s07", "Y ese calor sale de algo diminuto: el núcleo de un átomo de uranio. En especial, de un tipo de uranio llamado uranio doscientos treinta y cinco."),
 ("s08", "Cuando un neutrón choca contra ese núcleo, el núcleo se parte en dos pedazos más pequeños. Eso se llama fisión. Los pedazos salen disparados a una velocidad enorme, chocan con lo que tienen alrededor, y esa energía de movimiento se convierte en calor."),
 ("s09", "Pero lo mejor es lo que pasa después. Cada fisión suelta además dos o tres neutrones nuevos. Y cada uno de ellos puede partir otro núcleo. Eso es una reacción en cadena."),
 ("s10", "Primera pieza: el combustible. El uranio se convierte en pastillas de cerámica más o menos del tamaño de la punta de un dedo. Según el Departamento de Energía de Estados Unidos, una sola pastilla da tanta energía como una tonelada de carbón."),
 ("s11", "Esas pastillas se apilan dentro de tubos metálicos largos, de unos cuatro metros, llamados barras de combustible. Y cientos de barras se agrupan en haces. El corazón del reactor tiene decenas de esos haces, sumergidos en agua."),
 ("s12", "Segunda pieza: el moderador. Los neutrones que salen de una fisión van demasiado rápido para partir otro núcleo de uranio. Hay que frenarlos. Y para eso sirve, otra vez, el agua."),
 ("s13", "Al chocar con las moléculas de agua, los neutrones pierden velocidad, como una bola de billar que choca con otras. Ya más lentos, tienen muchas más probabilidades de provocar la siguiente fisión."),
 ("s14", "Tercera pieza: las barras de control. Están hechas de materiales como el boro o el cadmio, que se tragan los neutrones como una esponja. Si las metes entre el combustible, la reacción se frena. Si las sacas, se acelera."),
 ("s15", "Así se controla la potencia, como el acelerador de un auto. Y en una emergencia, las barras caen de golpe y la reacción en cadena se detiene en cuestión de segundos."),
 ("s16", "Cuarta pieza: la vasija del reactor. Un recipiente de acero de varios centímetros de grosor, donde está todo el núcleo. Y aquí viene un detalle clave: el agua de adentro llega a unos trescientos grados, pero no hierve."),
 ("s17", "¿Cómo puede ser? Por la presión. En el tipo de reactor más común, llamado de agua a presión, el agua está apretada a unas ciento cincuenta veces la presión del aire. Es como una olla exprés gigante: con tanta presión, el agua sigue líquida aunque esté muy por encima de cien grados."),
 ("s18", "Quinta pieza: el generador de vapor. Esa agua caliente del reactor viaja por miles de tubos delgados. Por fuera de los tubos pasa otra agua, de un circuito separado. Esa segunda agua sí hierve y se convierte en vapor."),
 ("s19", "Y esto es importante: las dos aguas nunca se mezclan. El agua que toca el combustible se queda en su propio circuito cerrado, dentro del edificio de contención. El vapor que sale hacia la turbina viene de un agua que nunca estuvo en el reactor."),
 ("s20", "Sexta pieza: la turbina. El vapor, a mucha presión, golpea cientos de aspas y las hace girar miles de veces por minuto. Y la turbina está unida al generador, que convierte ese giro en electricidad. Igual que en una central de carbón."),
 ("s21", "Séptima pieza: el condensador. Después de pasar por la turbina, el vapor tiene que volver a ser agua para empezar el ciclo otra vez. Para enfriarlo, se usa agua fría de un río, de un lago, del mar… o de las famosas torres de enfriamiento."),
 ("s22", "Y ahora sí, las torres del principio. Dentro de la torre, el agua tibia cae como lluvia y el aire que sube la enfría. Parte de esa agua se evapora y sale por arriba. Esa nube blanca es vapor de agua, como el de una olla. No es humo, y no es radiactiva."),
 ("s23", "De hecho, muchas centrales nucleares ni siquiera tienen torres. Y muchas centrales de carbón sí las tienen. La torre no es un símbolo nuclear: es solo un enfriador gigante."),
 ("s24", "Ahora, el edificio de contención. Esa cúpula de hormigón que ves en las fotos. Tiene paredes de alrededor de un metro de grosor, reforzadas con acero, y está hecha para encerrar el reactor aunque algo salga mal."),
 ("s25", "Un dato que sorprende: de todo el calor que produce el reactor, solo alrededor de un tercio se convierte en electricidad. Los otros dos tercios se van al río, al mar o al aire de las torres. Pasa algo parecido en las centrales de carbón."),
 ("s26", "Ahora, una comparación de escala. El combustible de una central de carbón llega en trenes enteros, todos los días. El de una central nuclear se cambia más o menos una vez cada uno o dos años, y solo una parte de los haces a la vez."),
 ("s27", "Ahora, el error más común: pensar que una central nuclear puede explotar como una bomba atómica. No puede. El combustible tiene solo entre tres y cinco por ciento de uranio doscientos treinta y cinco. Una bomba necesita uranio casi puro."),
 ("s28", "Eso no quiere decir que no haya riesgos. Ha habido accidentes graves, como el de Chernóbil en mil novecientos ochenta y seis. Pero lo que ocurrió ahí fue una explosión de vapor y un incendio, no una explosión nuclear como la de una bomba. Por eso las reglas de seguridad son tan estrictas."),
 ("s29", "Ahora, un poco de historia. El dos de diciembre de mil novecientos cuarenta y dos, en una vieja cancha de squash debajo de las gradas de un estadio de la Universidad de Chicago, el equipo de Enrico Fermi logró la primera reacción en cadena controlada. Duró veintiocho minutos."),
 ("s30", "Y la primera electricidad nuclear llegó el veinte de diciembre de mil novecientos cincuenta y uno, en Idaho, Estados Unidos. Un reactor experimental encendió cuatro bombillas. Hoy hay más de cuatrocientos reactores funcionando en el mundo."),
 ("s31", "En nuestro idioma también. España tiene siete reactores en funcionamiento, que en dos mil veinticuatro dieron alrededor de una quinta parte de su electricidad. México tiene la central de Laguna Verde, en Veracruz, y Argentina tiene Atucha y Embalse."),
 ("s32", "Y ahora, lo prometido. En mil novecientos setenta y dos, en un laboratorio de Francia, notaron algo raro en un mineral de uranio que venía de Oklo, en Gabón. Le faltaba uranio doscientos treinta y cinco. Como si alguien ya lo hubiera usado."),
 ("s33", "Y así era. Hace unos dos mil millones de años, el agua subterránea se filtró en una veta de uranio y funcionó como moderador, frenando los neutrones. Se encendió una reacción en cadena natural. Cuando el calor evaporaba el agua, la reacción se apagaba; cuando el agua volvía, se encendía de nuevo."),
 ("s34", "Se han encontrado más de una docena de esos reactores naturales en la zona. La naturaleza inventó la fisión mucho antes que nosotros. Y usó el mismo truco: uranio y agua."),
 ("s35", "Así que la próxima vez que veas esas torres soltando nubes blancas, ya sabes lo que hay detrás: átomos partiéndose, agua que no hierve, y una turbina girando. Todo, al final, para hervir agua."),
 ("s36", "Y te pregunto: ¿vivirías cerca de una central nuclear? ¿Sí o no? Te leo en los comentarios, con respeto para todas las opiniones."),
 ("s37", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que siempre pensó que esas torres echaban humo. Nos vemos en el próximo video."),
]
