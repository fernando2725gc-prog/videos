# -*- coding: utf-8 -*-
# "Cómo funciona un pago con tarjeta: qué pasa en los dos segundos del pago"
# Fuentes:
# - ISO/IEC 7810 ID-1: 85,60 x 53,98 mm (tamaño de las tarjetas bancarias).
# - Números: el primer dígito indica la red (4 Visa, 5 y 2 Mastercard, 34/37 American Express); los primeros 6-8, el banco (BIN/IIN).
# - Algoritmo de Luhn: Hans Peter Luhn (IBM), solicitud de patente 1954, concedida en 1960 (US 2,950,048); detecta errores de
#   tecleo, no prueba que la tarjeta exista.
# - Banda magnética: IBM, "The magnetic stripe" (ibm.com/history): Forrest Parry, hacia 1960; el pegamento arrugaba la cinta y su
#   esposa Dorothea, que planchaba, le sugirió usar la plancha.
# - EMV (Europay, Mastercard, Visa, años noventa): el chip genera un criptograma (ARQC) con el monto, la fecha, un número
#   aleatorio de la terminal y un contador, firmado con una clave que no sale del chip. Bajó el fraude por falsificación en
#   tiendas; el fraude se desplazó a internet (pagos sin tarjeta presente).
# - Sin contacto: ISO/IEC 14443, 13,56 MHz, tarjeta sin batería alimentada por inducción; alcance de hasta unos 10 cm.
# - Billeteras del celular: token (número sustituto) en lugar del número real.
# - Flujo: autorización (segundos) → compensación por lotes → liquidación (1-3 días para el comercio); el "aprobado" es una
#   retención, no una transferencia. Comisiones repartidas entre emisor, red y adquirente.
# - VisaNet: "más de 65.000 mensajes de transacción por segundo" de capacidad (hojas de datos y 10-K de Visa).
# - Diners Club: fundado el 8 de febrero de 1950 (Frank McNamara y Ralph Schneider); la anécdota de la cartera olvidada es
#   dudosa según historiadores (L. Hyman, J. Levine).
# - BankAmericard: el 18 de septiembre de 1958, 60.000 tarjetas enviadas sin pedirlas en Fresno (California); en 1976 pasó a
#   llamarse Visa.
ESCENAS = [
 ("s01", "Acercas tu tarjeta a la terminal de la tienda. Pip. Aprobado. Parece lo más sencillo del mundo. Pero en esos dos segundos, un mensaje con tus datos salió de la tienda, pasó por al menos cuatro empresas distintas, quizá cruzó un océano, y volvió con una respuesta. Todo antes de que guardaras la tarjeta."),
 ("s02", "Y aquí viene lo que casi nadie sabe: en ese momento, la tienda no recibe ni un peso. Ese aprobado no es dinero. Es una promesa. El dinero de verdad se mueve horas después, de noche, y a veces tarda días en llegar."),
 ("s03", "Quédate hasta el final, porque te voy a contar por qué tu tarjeta nunca dice dos veces lo mismo… y qué tuvo que ver una plancha de ropa con el invento que usas todos los días."),
 ("s04", "Esto es lo que pasa realmente dentro de un pago con tarjeta. Pieza por pieza, y paso por paso."),
 ("s05", "Empecemos por la tarjeta. Mide ochenta y cinco coma seis por casi cincuenta y cuatro milímetros, y no es casualidad: es la medida de una norma internacional. Por eso cabe en cualquier cajero, en cualquier terminal y en cualquier cartera del mundo."),
 ("s06", "Por fuera parece un simple plástico. Pero lleva varias cosas escondidas: una banda magnética atrás, un chip dorado al frente y, en muchas tarjetas, una antena de cobre que recorre todo el borde, invisible, entre las capas del plástico."),
 ("s07", "Ahora, el número. Casi siempre tiene dieciséis dígitos, y no son al azar. El primero dice de qué red es: un cuatro es Visa; un cinco o un dos, Mastercard; un tres, por ejemplo, American Express. Y los primeros seis a ocho dígitos identifican al banco que la emitió."),
 ("s08", "El último dígito es un truco matemático. Se llama dígito de control, y se calcula con un método de Hans Peter Luhn, un ingeniero de IBM, que lo patentó en los años cincuenta. Si te equivocas en un solo número al escribirlo, el sistema lo detecta al instante, sin preguntarle a nadie."),
 ("s09", "Funciona así: desde la derecha, se duplica una cifra sí y otra no; se suman todas, y el total tiene que terminar en cero. Si no termina en cero, el número está mal escrito. Ojo: eso no prueba que la tarjeta exista. Solo atrapa los errores de dedo."),
 ("s10", "Ahora, la banda magnética. Es una cinta parecida a la de los viejos casetes, llena de partículas diminutas que se pueden magnetizar en un sentido o en el otro. Esos cambios de dirección guardan tu número, la fecha de vencimiento y algunos códigos, en tres pistas paralelas."),
 ("s11", "Cuando pasas la tarjeta por la ranura, la banda se desliza frente a un cabezal lector, como una cinta frente al cabezal de una grabadora. Los cambios de magnetismo producen pequeñas corrientes eléctricas, y la terminal las convierte otra vez en números."),
 ("s12", "Pero la banda tiene un problema enorme: siempre dice exactamente lo mismo. Si alguien la copia con un aparato escondido en un cajero o en una terminal, lo que se llama un skimmer, puede fabricar una tarjeta idéntica. Durante años, eso fue un paraíso para los falsificadores."),
 ("s13", "La solución fue el chip. Ese cuadrito dorado no es un adorno: es una computadora diminuta, con su propio procesador y su propia memoria. Y guarda una clave secreta que nunca sale de ahí."),
 ("s14", "En cada compra, el chip toma el monto, la fecha, un número al azar que le da la terminal y un contador de cuántas veces se ha usado. Lo mezcla todo con su clave secreta y produce un código único: un criptograma. Una especie de firma que solo sirve para esa compra."),
 ("s15", "Por eso tu tarjeta nunca dice dos veces lo mismo. Aunque alguien copiara ese código, no le serviría para la siguiente compra: el contador ya avanzó y el número al azar será otro. Se pueden copiar los datos, pero no la capacidad de firmar."),
 ("s16", "Este sistema se llama EMV, por las iniciales de Europay, Mastercard y Visa, las empresas que lo crearon en los años noventa. Donde se adoptó, la falsificación de tarjetas en las tiendas bajó muchísimo. Y los estafadores se mudaron a internet, donde el chip no participa."),
 ("s17", "¿Y cuando solo acercas la tarjeta? Ahí entra la antena de cobre. Lo curioso es que la tarjeta no tiene batería. La terminal crea un campo magnético que cambia de sentido unos trece millones y medio de veces por segundo, y al acercar la tarjeta, ese campo induce una corriente en la antena."),
 ("s18", "Esa corriente basta para despertar al chip durante una fracción de segundo. El chip hace su firma, responde por la misma antena y vuelve a apagarse. Por eso hay que acercarla tanto: el campo es muy débil, y solo funciona a unos pocos centímetros."),
 ("s19", "Y antes de seguir, una pregunta: ¿a ti te han clonado o te han cobrado algo que no compraste alguna vez? ¿Fue en una tienda, en un cajero o por internet? Cuéntalo en los comentarios, porque eso nos ayuda a todos a cuidarnos."),
 ("s20", "Si pagas con el celular o con el reloj, pasa algo todavía más astuto. El teléfono no guarda tu número de tarjeta real. Guarda un número sustituto, llamado token, que solo funciona desde ese aparato. Si alguien lo robara, no podría usarlo en ninguna otra parte."),
 ("s21", "¿Y el número secreto, el PIN o NIP? Sirve para probar que eres tú. En muchas tarjetas, el propio chip comprueba que lo escribiste bien, sin preguntarle al banco. En otras, el número viaja cifrado hasta el banco. Y en compras pequeñas sin contacto, muchas veces ni siquiera te lo piden."),
 ("s22", "Ahora sí, el viaje. En cada pago participan cuatro actores. Tú, que pagas. La tienda, que cobra. El banco de la tienda, que se llama adquirente. Y el banco que te dio la tarjeta, el emisor. Entre los dos bancos está la red: Visa, Mastercard u otra."),
 ("s23", "Paso uno. La terminal arma un mensaje con el número de la tarjeta, el monto, la moneda, la tienda, la hora y el criptograma del chip. Lo cifra y lo envía al banco de la tienda, o a una empresa que procesa los pagos por él."),
 ("s24", "Paso dos. El banco de la tienda no sabe quién eres. Mira los primeros dígitos de tu tarjeta, ve de qué red es, y le pasa el mensaje a esa red. La red funciona como una enorme central de correo: sabe a qué banco del mundo pertenece cada tarjeta."),
 ("s25", "Y mueve cantidades gigantescas. Según Visa, su red, VisaNet, tiene capacidad para más de sesenta y cinco mil mensajes de transacción por segundo, que viajan entre centros de datos repartidos por el mundo, con copias de respaldo por si alguno falla."),
 ("s26", "Paso tres. El mensaje llega a tu banco, el emisor. Y aquí se toma la decisión. En una fracción de segundo, el banco revisa: ¿la tarjeta existe y está activa? ¿El criptograma del chip es correcto? ¿Hay saldo o crédito suficiente?"),
 ("s27", "Y además: ¿esta compra se parece a ti? Los sistemas antifraude la comparan con tus costumbres: dónde sueles comprar, a qué hora, por cuánto. Si tu tarjeta aparece en otro país cinco minutos después de usarla en tu ciudad, salta una alarma."),
 ("s28", "Paso cuatro. El banco responde: aprobado o rechazado, con un código de autorización. La respuesta hace el camino de vuelta: a la red, al banco de la tienda, a la terminal. Pip. En total, normalmente, uno o dos segundos."),
 ("s29", "Pero, como te dije al principio, todavía no se movió dinero. Lo que hizo tu banco fue apartar ese monto: lo reservó, como quien pone algo en espera. Por eso a veces ves en tu aplicación un cargo pendiente, que todavía no es definitivo."),
 ("s30", "El dinero de verdad se mueve después. Al final del día, la tienda envía todas sus ventas en un solo paquete. Es lo que se llama compensación. La red cruza las cuentas de todos los bancos y calcula cuánto le debe cada uno a cada otro."),
 ("s31", "Luego viene la liquidación: los bancos se transfieren el dinero, y el banco de la tienda le deposita a la tienda, descontando una comisión. Según el país y el banco, eso tarda de uno a tres días. El pip fue instantáneo. El dinero, no."),
 ("s32", "Esa comisión es un pequeño porcentaje de cada venta, que se reparten tu banco, la red y el banco de la tienda. Por eso algunos negocios pequeños prefieren el efectivo, o piden un monto mínimo para aceptar tarjeta."),
 ("s33", "¿Y en internet, donde no hay chip ni terminal? Ahí la tienda no puede pedir el criptograma. Por eso existe el código de tres o cuatro dígitos impreso en la tarjeta, que no está guardado en la banda magnética. Y por eso tu banco a veces te manda un código al celular para confirmar que eres tú."),
 ("s34", "Un error muy común: creer que un imán, o el celular, borra la tarjeta. Un imán fuerte sí puede dañar la banda magnética. Pero el chip no guarda los datos con magnetismo, así que no le pasa nada. Si tu tarjeta falla en la ranura pero funciona con el chip, el problema es la banda."),
 ("s35", "Todo esto empezó con un trozo de cartón. En mil novecientos cincuenta nació en Nueva York el Diners Club, una tarjeta para pagar en restaurantes. Según la leyenda, a su fundador, Frank McNamara, se le olvidó la cartera en una cena. Los historiadores dudan de que pasara así."),
 ("s36", "Y en mil novecientos cincuenta y ocho, el Bank of America hizo algo impensable: envió por correo sesenta mil tarjetas a los vecinos de Fresno, en California, sin que nadie las pidiera. Hubo deudas y fraudes, pero la idea se extendió. Años después, esa tarjeta pasó a llamarse Visa."),
 ("s37", "¿Y la plancha? Hacia mil novecientos sesenta, un ingeniero de IBM llamado Forrest Parry intentaba pegar una cinta magnética a una tarjeta de plástico. Con pegamento, la cinta se arrugaba y no servía. Su esposa, Dorothea, estaba planchando ropa."),
 ("s38", "Y le propuso algo: ¿por qué no la pegas con la plancha? El calor fundió la cinta sobre el plástico y la dejó perfectamente lisa. Así, según cuenta la propia IBM, nació la banda magnética que durante décadas llevaron las tarjetas de todo el mundo."),
 ("s39", "Piensa en todo eso la próxima vez que pagues: una medida internacional, un truco matemático de los años cincuenta, una cinta pegada con una plancha, una computadora del tamaño de una uña y un mensaje que puede dar media vuelta al mundo. En dos segundos."),
 ("s40", "Y ahora te pregunto: ¿qué prefieres? A, pagar en efectivo, aunque tengas que cargar billetes. O B, pagar con tarjeta o con el celular, aunque cada pago deje un rastro. Escribe A o B en los comentarios. Te leo."),
 ("s41", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que siempre pregunta por qué el cargo sale pendiente. Nos vemos en el próximo video."),
]
