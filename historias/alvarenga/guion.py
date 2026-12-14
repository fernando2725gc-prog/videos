# -*- coding: utf-8 -*-
# "José Salvador Alvarenga: 438 días a la deriva en el Pacífico" (2012-2014). Historia real.
# Fuentes: Wikipedia, "José Salvador Alvarenga" (salida el 17/11/2012 de Costa Azul, Pijijiapan, Chiapas; lancha de 7 m de fibra
#   de vidrio sin techo, un motor fuera de borda y una hielera; tormenta de unos 5 días; radio sin batería; sin velas, remos ni ancla;
#   barcos portacontenedores que no lo vieron; Córdoba pierde la esperanza a los ~4 meses; cuerpo 6 días a bordo; llegada a nado
#   al islote Tile, atolón de Ebon, islas Marshall, el 30/01/2014; Emi Libokmeto y Russel Laikidrik; tobillos hinchados, anemia,
#   presión baja; Majuro; regreso a El Salvador en febrero de 2014; miedo al agua; distancia 8.900-10.800 km; modelo de la
#   Universidad de Hawái (deriva hasta unos 190 km de Ebon); Erik van Sebille (UNSW); polígrafo según su abogado).
# Radio Ambulante (NPR), "El náufrago" (2019), entrevista con Alvarenga: pesca desde los 10 años en Garita Palmera; tiburonero en
#   Costa Azul; su compañero habitual no llegó y salió con Ezequiel Córdoba, de 22 años; "el norte" anunciado; tiró unos 600 kg de
#   pescado (según su relato); ampollas al jalar los motores; llamada por radio al patrón; la lancha "Titanic"; a ~450 km de la costa;
#   se escondían del sol bajo la hielera; pesca con las manos; lluvia de unos 10 minutos a las ~2 semanas; tortuga a los ~10 días,
#   sangre con un tubo del motor; orina y sangre de tortuga y de pájaro; contaban estrellas; Ezequiel muere tras 118 días; le hablaba
#   al cuerpo; pensamientos de rendirse y su fe; luces el 15/01/2014; "Estoy alucinando"; camiseta roja y un gallo; Russel le pide
#   soltar el cuchillo; reza; "Me abrazó y me dio una camisa"; la alcaldesa entiende "amigo, mamá, papá"; 11 días en Majuro;
#   silla de ruedas; "No hallo qué decir"; su hija Fátima; visita a la madre de Ezequiel.
# Jonathan Franklin, "438 Days" (2015-2016), a partir de decenas de horas de entrevistas.
ESCENAS = [
 ("s01", "Treinta de enero de dos mil catorce. Atolón de Ebon, en las islas Marshall, en medio del océano Pacífico. Un hombre sale del mar arrastrándose. Tiene los pies tan hinchados que no puede caminar, el pelo largo, la barba enredada, y en la mano lleva un cuchillo."),
 ("s02", "Ese hombre había salido de México catorce meses antes, para una jornada de pesca que debía durar unas treinta horas. Desde entonces, había cruzado a la deriva unos diez mil kilómetros de océano. Y nadie en el mundo sabía que seguía vivo."),
 ("s03", "Cuando contó lo que le había pasado, mucha gente no le creyó. Parecía imposible. Quédate hasta el final, porque te voy a contar cómo un grupo de científicos comprobó si su historia podía ser verdad."),
 ("s04", "Esta es la historia real de José Salvador Alvarenga, el pescador que pasó cuatrocientos treinta y ocho días a la deriva en el océano Pacífico."),
 ("s05", "Salvador nació en Garita Palmera, un pueblo de pescadores en la costa de El Salvador. Según contó, empezó a subirse a las lanchas cuando tenía unos diez años, solo por probar. El mar era su vida."),
 ("s06", "De joven tuvo una hija. Y poco después dejó su país y se fue a México. Terminó en Costa Azul, un pueblo cerca de Pijijiapan, en Chiapas, donde se hizo tiburonero: pescadores que salen muy lejos de la costa y pasan días y noches en mar abierto."),
 ("s07", "El diecisiete de noviembre de dos mil doce, Salvador iba a salir con su compañero de siempre. Pero ese día el compañero no llegó. Salvador lo esperó, y al final se fue con otro muchacho, Ezequiel Córdoba, de veintidós años, al que casi no conocía."),
 ("s08", "La lancha medía unos siete metros. Era de fibra de vidrio, sin techo, con un solo motor fuera de borda y una hielera grande para guardar el pescado. Llevaban comida para el viaje, un radio, un GPS y un teléfono. Y sabían que en unos días iba a entrar un norte, un viento fuerte de temporada."),
 ("s09", "El norte llegó antes de lo esperado. Las olas golpeaban la lancha una tras otra. Ezequiel vomitaba y tenía miedo. Para no hundirse, Salvador tiró al mar todo lo que habían pescado: según contó, unos seiscientos kilos de pescado."),
 ("s10", "Después, el motor se apagó. Salvador jaló la cuerda de arranque una y otra vez, hasta que se le hicieron ampollas en las manos. Por el radio alcanzó a llamar a su patrón para pedir ayuda. Fue lo último que pudo decir: la batería del radio se agotó."),
 ("s11", "Una ola se llevó lo poco que tenían suelto: cobijas, comida, herramientas. En una de esas olas, Ezequiel casi cae al agua. Salvador lo agarró del pelo y lo subió de nuevo a la lancha."),
 ("s12", "En Costa Azul, los pescadores salieron a buscarlos. Pero el mal tiempo no ayudaba, y el mar es inmenso. No encontraron ningún rastro. Para todos en el pueblo, los dos hombres estaban perdidos."),
 ("s13", "La tormenta duró unos cinco días. Cuando por fin se calmó, Salvador pensó que lo peor ya había pasado. Hasta le cambió el nombre a la lancha, en broma: la empezó a llamar el Titanic."),
 ("s14", "Pero el problema apenas empezaba. Estaban a unos cuatrocientos cincuenta kilómetros de la costa. La lancha no tenía velas, ni remos, ni ancla. Y las corrientes y el viento los empujaban hacia el oeste, hacia el centro del océano Pacífico."),
 ("s15", "Lo primero fue el sol. En mar abierto no hay sombra. Los dos se metían debajo de la hielera volteada, donde apenas cabían, para no quemarse durante el día."),
 ("s16", "Lo segundo, la comida. No tenían anzuelos. Salvador aprendió a pescar con las manos, metiéndolas en el agua y esperando a que un pez se acercara. Según contó, cuando se le escapaba uno, lloraba, porque sabía lo que significaba."),
 ("s17", "Se comían los peces crudos, completos. Y lo tercero, lo más urgente: el agua. Unas dos semanas después de quedarse sin motor, por fin llovió. Según Salvador, unos diez minutos. Él lo llamó una bendición de Dios."),
 ("s18", "Juntaron el agua de lluvia en la hielera y en botellas pequeñas, que guardaban como un tesoro. Cuando no llovía, no quedaba otra opción: Salvador contó que tomaba sangre de tortuga, de pájaro y de pescado, y a veces su propia orina."),
 ("s19", "Unos diez días después de la avería, una tortuga marina chocó contra la lancha. Salvador la subió y bebió su sangre con un tubo que sacó del motor. Ezequiel comió la carne, pero no quiso tomar la sangre."),
 ("s20", "Con el tiempo aprendieron a cazar las aves marinas que se posaban en la lancha. Las atrapaban con las manos y las comían crudas. No era agradable, pero un médico explicó después que la carne fresca de aves y tortugas aporta vitamina C, y eso ayuda a evitar enfermedades como el escorbuto."),
 ("s21", "Para pasar las horas, contaban estrellas. Salvador dijo que él contaba hasta cuatrocientas, y Ezequiel hasta mil. También jugaban a imaginar cosas: comidas, lugares, la vida que tendrían cuando volvieran a tierra."),
 ("s22", "Pero Ezequiel se fue debilitando. Se enfermó después de comer carne cruda, y dejó de querer comer. Según Salvador, empezó a decirle: yo creo que ya me voy a morir. Antes, los dos se habían hecho una promesa: el que sobreviviera visitaría a la madre del otro."),
 ("s23", "Después de ciento dieciocho días en el mar, a unos cuatro mil seiscientos kilómetros de México, Ezequiel murió. Salvador dice que fue por el hambre, la sed y el agotamiento."),
 ("s24", "Salvador no pudo separarse de él enseguida. Durante seis días mantuvo el cuerpo en la lancha, y le hablaba por las mañanas, como si siguiera ahí. Después, lo entregó al mar."),
 ("s25", "Ahora estaba completamente solo. Hubo días en que pensó en rendirse. Él cuenta que le pedía a Dios que le quitara esos pensamientos. Y que lo que lo mantuvo en pie fue su fe y las ganas de volver a ver a su familia."),
 ("s26", "Según el periodista Jonathan Franklin, que lo entrevistó durante horas, Salvador hablaba con el mar, con las nubes, y le daba las gracias a su lancha por seguir a flote."),
 ("s27", "Varias veces vio pasar barcos enormes, cargueros que cruzaban el Pacífico. Pero desde allá arriba, una lancha pequeña en medio de las olas es casi invisible. Ninguno se detuvo."),
 ("s28", "Para no perder la cuenta del tiempo, Salvador se fijaba en la luna. Cada luna llena era un mes más. Y la lancha seguía avanzando, poco a poco, empujada por las corrientes. Después de Ezequiel, le quedaban todavía unos trescientos días más en el mar."),
 ("s29", "A mediados de enero de dos mil catorce, de noche, vio luces a lo lejos. Unos días después aparecieron aves. Y una mañana, en el horizonte, vio palmeras. Él mismo pensó: estoy alucinando."),
 ("s30", "No estaba alucinando. Era el atolón de Ebon, en las islas Marshall, a unos diez mil kilómetros de donde había salido. Salvador se lanzó al agua con su cuchillo y nadó hacia la orilla. Ya en la arena, con los pies hinchados, no pudo caminar: avanzó a gatas."),
 ("s31", "Había llegado a un islote pequeño, donde comió cocos. Entonces vio una camiseta roja colgada, y escuchó un gallo. Había gente. Gritó pidiendo auxilio."),
 ("s32", "Lo encontraron dos habitantes de la isla, Emi Libokmeto y Russel Laikidrik. Russel le pidió en inglés que soltara el cuchillo. Salvador lo tiró, se puso de rodillas y rezó. Él recuerda: me abrazó y me dio una camisa."),
 ("s33", "No hablaban el mismo idioma. Según el relato, la alcaldesa de la isla solo logró entender tres palabras: amigo, mamá y papá. Lo llevaron por mar a Majuro, la capital. Él cuenta que, al subir a la lancha, pensó: otra vez al mar."),
 ("s34", "Los médicos lo encontraron muy débil: tobillos hinchados, anemia y la presión muy baja. Pasó once días en Majuro. Y la noticia dio la vuelta al mundo: periodistas de muchos países querían hablar con el náufrago."),
 ("s35", "En febrero de dos mil catorce regresó a El Salvador, en silla de ruedas. Llevaba años sin ver a su familia. Sus padres lo habían dado por muerto. Ante las cámaras, solo alcanzó a decir: no hallo qué decir."),
 ("s36", "Y cumplió su promesa. Fue a visitar a la madre de Ezequiel, para contarle cómo habían sido los últimos días de su hijo."),
 ("s37", "Pero muchos no le creían. ¿Catorce meses sin agua ni comida suficientes? ¿Y cruzar medio océano en una lancha sin motor? En México, las autoridades confirmaron que una lancha había desaparecido desde Costa Azul el diecisiete de noviembre de dos mil doce, y el dueño de la lancha confirmó la salida."),
 ("s38", "Y aquí está lo que te prometí. Investigadores de la Universidad de Hawái analizaron los vientos y las corrientes del Pacífico de esos meses. Su modelo indicó que un objeto que saliera de esa costa terminaría a menos de unos ciento noventa kilómetros de Ebon. Justo donde llegó Salvador."),
 ("s39", "El oceanógrafo Erik van Sebille, de una universidad australiana, también explicó que las corrientes pueden llevar una lancha desde México hasta las islas Marshall. Además, según su abogado, Salvador pasó una prueba de polígrafo. Y en dos mil quince, Jonathan Franklin publicó su historia en el libro cuatrocientos treinta y ocho días."),
 ("s40", "Lo más paradójico es esto: el hombre que había vivido del mar desde niño, y que sobrevivió más de un año en él, volvió a tierra con miedo al agua. Los médicos le diagnosticaron anemia, problemas para dormir y temor al mar."),
 ("s41", "Así que vuelve a pensar en esa playa de Ebon. Un hombre que avanza a gatas por la arena, sin poder caminar, con un cuchillo en la mano. Cuatrocientos treinta y ocho días contando lunas, sin saber si alguien lo seguía esperando. Y al otro lado del océano, su familia lo daba por muerto."),
 ("s42", "Y te pregunto: ¿qué crees que pesa más para sobrevivir algo así: la fuerza del cuerpo o la fuerza de la mente? Te leo en los comentarios."),
 ("s43", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que nunca se rinde. Nos vemos en la próxima historia."),
]
