# -*- coding: utf-8 -*-
# "El robo al Banco Río de Acassuso" (formato "Casos reales: cómo los atraparon", K19)
# Fuentes (verificadas el 2027-01-01):
# - Wikipedia ES "Robo al Banco Río de Acassuso" (secciones Planeamiento, Ingreso, Liberación de rehenes
#   y negociación, Escape, Fuga y posterior detención, El juicio) y Wikipedia EN "Bank Rio robbery".
# - La Nación: "Caso Banco Río: el botín millonario que salió por un túnel de Acassuso" y
#   "Cuánto se recuperó del botín robado en el asalto al Banco Río".
# - Perfil: "El Robo del Siglo al Banco Río: la banda que construyó un túnel hacia el río…".
# - Página/12 (02/06/2010) sobre el juicio y las versiones de la denunciante.
# - Diario Hoy y Urgente24 sobre lo recuperado y las pericias.
# Datos que las fuentes dan distintos y que en el guion se dicen con cautela:
# - Hora de entrada: la ficha de la Wikipedia dice 13:05; el cuerpo del mismo artículo, "pasadas las 12:20".
#   En el guion se dice que fue pasado el mediodía y que ni la hora exacta está cerrada.
# - Número de asaltantes: el cuerpo de la versión española permite contar cinco dentro del banco;
#   la versión inglesa dice seis. En el guion se dice "cinco o seis, según la fuente".
# - Cajas de seguridad: 143 según la Wikipedia en español, 147 según la inglesa. Se dicen las dos.
# - Longitud del túnel: 10 metros (Perfil, Canal 26), 15 (La Nación) o 18 (otro artículo de Perfil).
#   No hay cifra oficial única. En el guion se dice exactamente eso.
# - Tiempo de obra: tres meses (APF Digital), cuatro según una pericia citada por Urgente24,
#   más de un año según UNO Santa Fe. Se dicen las tres y se aclara que no coinciden.
# - Botín: las cifras publicadas van de ocho a diecinueve millones de dólares, y alguna estimación llega
#   más alto. NUNCA se da una cifra como si fuera oficial.
# - Recuperado: entre uno y uno y medio millones según la fuente; La Nación cifra en 17.828.000 dólares
#   lo que nunca apareció. Se atribuye la cifra al diario.
# - Motivo de la denuncia: Página/12 recoge la versión de que pidió dinero y bienes; ella sostiene que
#   actuó por miedo. Se dicen las dos versiones y no se cierra ninguna.
# Sobriedad: no se glorifica a la banda, NO se cita el texto del cartel que dejaron ni se usa como lema,
# no se detalla cómo se abre una caja de seguridad, no hay violencia gráfica y se recuerda en dos momentos
# que el dinero era de ahorradores comunes y que casi todo se perdió.
SUBS = True
PAD = 1.2

ESCENAS = [
 ("s01", "Siete de la tarde del trece de enero de dos mil seis. Acassuso, provincia de Buenos Aires. Trescientos policías llevan seis horas rodeando una sucursal bancaria con rehenes dentro."),
 ("s02", "Cuando por fin entran, encuentran a los veintitrés rehenes sanos y salvos. Y no encuentran a ningún ladrón. El banco está vacío."),
 ("s03", "Quédate hasta el final, porque a ninguno de ellos lo atrapó la policía. Lo que los delató fue una llamada que nadie esperaba, y llegó desde dentro de una de sus casas."),
 ("s04", "Esta es la historia real del robo al Banco Río de Acassuso. El caso que en Argentina se conoce como el robo del siglo."),
 ("s05", "Antes de empezar, dos advertencias. Este video no celebra a nadie: el dinero que se llevaron era de gente común que guardaba sus ahorros y sus joyas en ese banco, y casi todo se perdió para siempre."),
 ("s06", "Y la segunda. Veinte años después, las cifras de este caso siguen sin coincidir. Cada periódico da un número distinto. Cuando llegue cada cifra te voy a decir cuántas versiones hay, en lugar de elegir la que suene mejor."),
 ("s07", "Empecemos por el lugar. Avenida del Libertador esquina Perú, en Acassuso, partido de San Isidro. Zona residencial, al norte del Gran Buenos Aires. Uno de los barrios con más dinero del país."),
 ("s08", "Una sucursal de barrio rico tiene algo que no tiene una del centro: cajas de seguridad llenas. Ahí la gente guarda lo que no quiere declarar, lo que heredó, lo que vendió en efectivo."),
 ("s09", "Pasado el mediodía del trece de enero, entran los primeros dos hombres. Y aquí empieza el desfile de versiones: la ficha del caso dice que el asalto empezó a la una y cinco de la tarde. El cuerpo del mismo artículo dice que los primeros entraron pasadas las doce y veinte."),
 ("s10", "Cuántos eran tampoco está cerrado. Contando a los que entraron al banco, una versión suma cinco. La versión en inglés del mismo caso dice seis. Fuera quedaban por lo menos dos más."),
 ("s11", "Lo que sí está probado, y es la clave de todo lo que viene después, es con qué entraron."),
 ("s12", "Con armas de juguete. Réplicas. Ni una sola pistola capaz de disparar una bala."),
 ("s13", "Toman veintitrés rehenes. A las doce y cincuenta, la noticia ya está en la televisión: la primicia la da Crónica TV. En minutos, la cuadra se llena de patrulleros."),
 ("s14", "Y ahí pasa lo que los ladrones querían que pasara. La policía monta un operativo de toma de rehenes. Corta la calle. Pone francotiradores. Y empieza a negociar."),
 ("s15", "Del lado de la policía negocia Miguel Sileo, de la Policía Federal. Del lado de los ladrones sale a hablar un hombre con traje gris, que dice llamarse Walter."),
 ("s16", "La prensa lo bautiza así en el momento: el hombre del traje gris. Años después se sabría su nombre real, pero ese día nadie lo sabía."),
 ("s17", "Alrededor de las dos de la tarde liberan al primer rehén. A las tres y veinte, al segundo. A las cuatro y media piden comida y bebida."),
 ("s18", "Cada gesto de esos parece una negociación que avanza. En realidad cada uno de esos gestos era tiempo. Tiempo comprado."),
 ("s19", "Porque mientras arriba se negociaba, abajo estaba pasando otra cosa."),
 ("s20", "Meses antes, alguien había alquilado un local cerca del banco. Y desde ahí había empezado a cavar."),
 ("s21", "Cuánto tardaron en cavar es la segunda cifra que no coincide. Una fuente dice tres meses. Una pericia citada por otro medio dice cuatro. Y otra fuente sostiene que estuvieron más de un año preparándolo todo."),
 ("s22", "La longitud del túnel tampoco tiene una sola respuesta. Hay medios que hablan de diez metros. El más repetido es quince. Y hay un artículo que dice dieciocho. No hay una cifra oficial única."),
 ("s23", "Lo que no está en duda es adónde iba. Ese túnel no iba a la calle. Iba a conectar el sótano del banco con el desagüe pluvial de la ciudad."),
 ("s24", "Acassuso está al lado del Río de la Plata. Debajo de sus calles corre una red de desagües lo bastante grande como para que una persona camine de pie dentro."),
 ("s25", "Ese es el detalle que cambia todo el caso. El plan no era salir por la puerta. Era salir por debajo, y aparecer a diez cuadras, fuera del cerco policial."),
 ("s26", "Para las cajas de seguridad habían fabricado su propia herramienta hidráulica. Le pusieron un nombre, como quien bautiza una máquina de taller."),
 ("s27", "Cuántas cajas abrieron es la tercera cifra que se pelea. Una versión dice ciento cuarenta y tres. La otra, ciento cuarenta y siete."),
 ("s28", "Y el botín es la cifra más inestable de todas. Según qué diario leas, se llevaron ocho millones de dólares, o quince, o diecinueve. Alguna estimación llega más arriba. No hay un número confirmado."),
 ("s29", "Lo que sí sabemos es de quién era. De familias del barrio. De jubilados. De gente que tenía ahí el anillo de su madre."),
 ("s30", "Antes de las cinco de la tarde, mientras la policía seguía hablando por megáfono con el banco, los ladrones ya estaban en el desagüe."),
 ("s31", "Metieron las bolsas en dos botes con motor, fabricados por uno de ellos, y empezaron a avanzar por debajo de Acassuso."),
 ("s32", "Salieron por una alcantarilla en la esquina de Tres Sargentos y Libertad. Cargaron todo en una camioneta. Y se fueron."),
 ("s33", "Arriba, la negociación continuaba. Con nadie."),
 ("s34", "Cerca de las siete de la tarde, uno de los rehenes consigue avisar a su hermana de que dentro del banco ya no se oye nada. Entonces entra el Grupo Halcón."),
 ("s35", "Encuentran a los veintitrés rehenes. Encuentran las armas de juguete tiradas en el suelo. Y encuentran un cartel escrito a mano, dejado ahí a propósito, burlándose de la policía."),
 ("s36", "No voy a leerte ese cartel. En este caso esa frase se convirtió en un eslogan, y no es lo que me interesa contarte."),
 ("s37", "A las ocho y media de la noche, detrás de un mueble, encuentran el boquete."),
 ("s38", "Y en el túnel encuentran algo más: un artefacto que parecía una bomba. Evacúan. Dos horas después, la Brigada de Explosivos confirma que era falsa."),
 ("s39", "Falsa, igual que las armas. Todo el operativo policial de ese día había girado alrededor de objetos que no podían hacer daño a nadie."),
 ("s40", "Durante las semanas siguientes, la investigación se encuentra con un problema que no había tenido nunca."),
 ("s41", "No había huellas útiles. No había un arma que rastrear, porque eran de juguete. No había un disparo. No había un herido. Y el dinero de las cajas de seguridad, por definición, no estaba registrado."),
 ("s42", "Piénsalo un segundo: mucho de lo que había en esas cajas era dinero que sus dueños no habían declarado. Varios damnificados no podían decir con precisión cuánto habían perdido."),
 ("s43", "O sea que la policía tenía un robo enorme, sin armas, sin violencia, sin rastro del dinero y con víctimas que no podían detallar el botín."),
 ("s44", "Y aquí es donde este caso se separa de todos los demás que hemos contado en este canal."),
 ("s45", "Porque no hubo una pista científica. No hubo una huella, ni un ADN, ni una cámara, ni una llamada rastreada."),
 ("s46", "A los ladrones del Banco Río los delató una persona."),
 ("s47", "Un mes después del robo, la policía recibe la información que lo cambia todo. Quien habla es Alicia Di Tullio, la entonces esposa de uno de los asaltantes."),
 ("s48", "Ella da los nombres. Con esos nombres llegan los allanamientos."),
 ("s49", "El primero en caer es Rubén Alberto de la Torre, conocido como Beto. Le encuentran setecientos mil dólares dentro de un bolso."),
 ("s50", "Por qué habló es otro punto donde las fuentes no coinciden, y es justo advertirlo."),
 ("s51", "Una versión publicada por la prensa sostiene que pidió dinero y bienes a cambio de su silencio, y que al no conseguirlos fue a la policía."),
 ("s52", "Ella ha sostenido otra cosa: que habló por miedo, por las presiones de su marido y por lo que pudiera pasarles a sus hijos."),
 ("s53", "Un tribunal no ha cerrado esa discusión. Así que quedan las dos versiones, y así te la cuento."),
 ("s54", "Con los nombres sobre la mesa, el resto cae en cadena."),
 ("s55", "A uno lo detienen en Villa Gesell, en la costa, y confiesa casi enseguida. A otro lo encuentra la Gendarmería en las sierras de San Juan, y se identifica él mismo antes de que le pregunten."),
 ("s56", "El hombre del traje gris estaba en Uruguay. Cuando se entera de que lo están buscando, vuelve a Buenos Aires y se entrega."),
 ("s57", "El juicio empieza el quince de febrero de dos mil diez. Cuatro años después del robo."),
 ("s58", "Y ahí aparece la última vuelta del caso. La que convierte a las pistolas de juguete en la decisión más inteligente que tomaron."),
 ("s59", "Las condenas del juicio fueron de quince años para Beto de la Torre, catorce para Fernando Araujo, diez para José Julián Zalloecheverría y nueve para Sebastián García Bolster. El hombre del traje gris había aceptado antes un juicio abreviado."),
 ("s60", "Pero esas penas se redujeron en casación. Y el motivo es exactamente el que estás pensando."),
 ("s61", "En Argentina, un robo con un arma de fuego apta para disparar se castiga mucho más duro que un robo sin ella. Y no se pudo probar que esos hombres tuvieran un arma capaz de disparar una bala."),
 ("s62", "No la tenían. Nunca la tuvieron. Por eso, lo que parecía una excentricidad, entrar a robar un banco con juguetes, terminó siendo el cálculo jurídico que les recortó años de cárcel."),
 ("s63", "A mediados de dos mil catorce, todos habían recuperado la libertad."),
 ("s64", "¿Y el dinero? Ahí está la parte que casi nunca se cuenta cuando este caso se convierte en película."),
 ("s65", "Se recuperó una mínima parte: según las fuentes, entre uno y uno y medio millones de dólares. El diario La Nación cifró en diecisiete millones ochocientos veintiocho mil dólares, entre dinero y joyas, lo que nunca apareció."),
 ("s66", "Eso no es un detalle. Eso son cientos de familias de Acassuso que nunca volvieron a ver lo que tenían guardado."),
 ("s67", "Y ahora vuelve conmigo a esa tarde de enero."),
 ("s68", "Trescientos policías rodeando una esquina. Francotiradores en los techos. Un negociador hablando con paciencia con un hombre de traje gris. Cámaras de televisión en directo."),
 ("s69", "Y debajo de todo eso, a quince metros de distancia y unos cuantos metros de profundidad, dos botes de goma avanzando despacio por un desagüe."),
 ("s70", "La lección del caso no es el túnel. El túnel es ingeniería, y se puede hacer. La lección es que todo el operativo de la superficie estaba resolviendo el problema equivocado, porque los ladrones lo habían diseñado para eso."),
 ("s71", "Y la segunda lección es la que se repite en casi todos los casos de este canal: el plan aguantó. Las personas no."),
 ("s72", "Ahí te dejo la pregunta, y esta divide de verdad. ¿Qué debería pesar más en una condena: el daño que hiciste, o el daño que podrías haber hecho? Ellos no hirieron a nadie, y por eso salieron antes. Pero tuvieron a veintitrés personas encerradas seis horas creyendo que iban a morir."),
 ("s73", "Escribe en los comentarios \"el daño hecho\" o \"el daño posible\", y cuéntame desde qué país nos ves. Leo todos los comentarios la primera hora."),
 ("s74", "Si este caso te atrapó, aquí a la izquierda tienes la fuga del penal del Altiplano, donde cavaron un túnel de kilómetro y medio por debajo de la cárcel más vigilada de México. Y a la derecha, el que YouTube eligió para ti. Suscríbete en el círculo de arriba para no perderte el siguiente caso."),
]
