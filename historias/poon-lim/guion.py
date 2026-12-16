# -*- coding: utf-8 -*-
# "Poon Lim: 133 días solo en una balsa en el Atlántico" (1942-1943). Historia real.
# Fuentes: Wikipedia, "Poon Lim" (nació el 8/3/1918 en Hainan; Hong Kong en 1936; segundo camarero del Benlomond; ruta Ciudad del
#   Cabo - Paramaribo - Nueva York sin escolta; U-172, dos torpedos, 23/11/1942, ~0°18'N 38°27'W, ~250 millas al norte de Brasil;
#   hundido en unos 2 minutos; el capitán John Maul murió; ~2 horas en el agua; balsa de madera de 8 pies (2,4 m); otra balsa con
#   4-5 hombres que se alejó; víveres: agua, galletas, chocolate, pemmican, leche, jugo de lima, bengalas, linterna; nudos en una
#   cuerda y lunas llenas; anzuelo del resorte de la linterna y luego un clavo; cuerda de cáñamo; lluvia en la lona del chaleco;
#   gaviotas secadas con agua de mar; tiburón con restos de gaviota como cebo, lo golpeó con el bidón de agua, sangre del hígado;
#   carguero que lo vio y no se detuvo (él creyó que por ser asiático); aviones patrulla de la Marina de EE. UU., boya marcadora,
#   tormenta; submarino alemán; agua que dejó de ser azul profundo; 5/4/1943, tres pescadores brasileños, ~16 km de Pará, al este
#   de Salinas; Belém 3 días después; perdió unos 9 kg; Medalla del Imperio Británico de Jorge VI ("valor, fortaleza e ingenio
#   excepcionales"); "Espero que nadie tenga que romper nunca ese récord" (NYT, 17/7/1943); cupo de inmigración china; senador
#   Warren Magnuson; ciudadanía en 1952; United States Lines hasta 1983; murió el 4/1/1991 en Brooklyn).
# Wikipedia, "SS Benlomond (1922)" (barco de 1922 de la Ben Line; viajaba en lastre; 52 de 53 murieron; ~1.390 km de deriva).
# TodayIFoundOut, "The Man on the Raft" (balsa con techo parcial de lona; nadaba dos veces al día atado a la balsa, según su relato;
#   nido de algas y pescado para atraer gaviotas). MaritimeQuest (23/11/1942).
# Discrepancias entre fuentes (cifra de muertos, litros de agua, días de hospital): se dicen de forma aproximada o se omiten.
ESCENAS = [
 ("s01", "Cinco de abril de mil novecientos cuarenta y tres. Costa norte de Brasil, frente al estado de Pará. Tres pescadores ven algo raro flotando en el agua: una balsa de madera, cuadrada, sin remos ni vela. Y encima, un hombre muy delgado que les hace señas con los brazos."),
 ("s02", "Ese hombre llevaba ciento treinta y tres días solo en esa balsa, en medio del océano Atlántico. Ciento treinta y tres días. Más de cuatro meses sin tocar tierra, sin nadie con quien hablar, y sin saber nadar bien."),
 ("s03", "Cuando por fin le contaron que había batido un récord, dijo una frase que se publicó en los periódicos y que todavía se repite. Quédate hasta el final, porque te voy a contar qué respondió."),
 ("s04", "Esta es la historia real de Poon Lim, el marinero chino que sobrevivió ciento treinta y tres días solo en una balsa en medio del océano."),
 ("s05", "Poon Lim nació el ocho de marzo de mil novecientos dieciocho, en la isla de Hainan, en el sur de China. Era una familia humilde. Cuando era adolescente lo enviaron a Hong Kong, que entonces era británica, y allí aprendió el oficio de marinero."),
 ("s06", "En esos años, Japón había invadido gran parte de China. Y en mil novecientos treinta y nueve empezó la Segunda Guerra Mundial. Para muchos jóvenes chinos, trabajar en un barco británico era una forma de ganarse la vida lejos de la guerra."),
 ("s07", "Poon Lim consiguió trabajo como segundo camarero en el Benlomond, un viejo barco de carga británico construido en mil novecientos veintidós. Su trabajo era servir la comida a la tripulación y mantener limpio el comedor."),
 ("s08", "En noviembre de mil novecientos cuarenta y dos, el Benlomond salió de Ciudad del Cabo, en Sudáfrica. Tenía que cruzar el océano Atlántico hasta Paramaribo, en Surinam, y de ahí seguir a Nueva York."),
 ("s09", "El problema era que viajaba solo, sin escolta. Y era lento. En el Atlántico, los submarinos alemanes cazaban a los barcos de carga que viajaban sin protección."),
 ("s10", "El veintitrés de noviembre de mil novecientos cuarenta y dos, cerca de la línea del ecuador, a unos cuatrocientos kilómetros de la costa de Brasil, el submarino alemán U ciento setenta y dos disparó dos torpedos contra el Benlomond."),
 ("s11", "El barco se hundió en unos dos minutos. Poon Lim alcanzó a ponerse el chaleco salvavidas y terminó en el agua. A bordo iban más de cincuenta hombres. Según los registros, él fue el único que sobrevivió."),
 ("s12", "Pasó unas dos horas flotando entre los restos del barco. Hasta que vio una balsa de madera vacía. Nadó como pudo, se agarró del borde y logró subir."),
 ("s13", "A lo lejos vio otra balsa, con cuatro o cinco hombres que le hacían señas para que se acercara. Pero su balsa no tenía remos, y no había forma de moverla. Las corrientes las fueron separando, y nunca volvió a verlos."),
 ("s14", "La balsa medía unos dos metros y medio por lado. Tenía un pequeño techo de lona. Y en un compartimento había provisiones: un bidón de agua de unos cuarenta litros, latas de galletas, chocolate, azúcar, jugo de lima, bengalas y una linterna."),
 ("s15", "Al principio, Poon Lim pensó que el rescate llegaría pronto. Comía y bebía con cuidado, pero sin angustia. Según las fuentes, las provisiones daban para unas semanas. Y para no perder la cuenta del tiempo, hacía un nudo en una cuerda por cada día."),
 ("s16", "Pasaron los días. Y empezaron a pasar barcos. Según contó Poon Lim, un día un carguero pasó tan cerca que pudo ver a la tripulación. Hizo señas, gritó. Lo vieron. Pero el barco siguió de largo."),
 ("s17", "Él creía saber por qué. Pensó que lo habían confundido con un marinero japonés, el enemigo, porque era asiático. Nunca se supo con certeza la razón. Pero el barco no volvió."),
 ("s18", "Otro día, según su relato, fue un submarino alemán el que salió a la superficie cerca de la balsa. Lo miraron desde la cubierta. Y se fueron. Lo dejaron solo en medio del mar."),
 ("s19", "Hacia los dos meses, la comida se terminó. Y poco después se acabó el agua. Ahí empezó la verdadera prueba. Poon Lim tenía que convertirse en pescador, cazador y recolector de lluvia, en una balsa de dos metros y medio."),
 ("s20", "Primero, el agua. Usó la lona de su chaleco salvavidas para atrapar la lluvia y llevarla al bidón vacío. En los trópicos llueve con fuerza, pero no todos los días. Había semanas enteras de sol sin una gota."),
 ("s21", "Después, la comida. No tenía anzuelos. Así que sacó el resorte de la linterna y lo dobló hasta darle forma de gancho. Deshizo una cuerda de cáñamo para hacer un hilo de pescar. Y usó trocitos de galleta como cebo."),
 ("s22", "Funcionó. Atrapó peces pequeños, y con esos peces pescó otros más grandes. Con la tapa de una lata hizo un cuchillo. Y más adelante, sacó un clavo de las tablas de la balsa para fabricar un anzuelo más fuerte."),
 ("s23", "Abría los pescados, y los que no podía comer en el momento los cortaba en tiras y los dejaba secar al sol sobre la cuerda, como si fuera un tendedero en medio del océano."),
 ("s24", "Las gaviotas también se volvieron comida. Una de las versiones de su historia cuenta que armó una especie de nido con algas y restos de pescado para atraerlas. Cuando una se posaba, la atrapaba con las manos. La carne la salaba con agua de mar y la secaba al sol."),
 ("s25", "Y entonces llegaron los tiburones. Rondaban la balsa, atraídos por los restos de pescado. Poon Lim decidió pescar uno. Trenzó la cuerda para hacerla más gruesa, se envolvió las manos con tela, y usó restos de gaviota como cebo."),
 ("s26", "Un tiburón pequeño mordió. Lo subió a la balsa, y el animal lo atacó. Poon Lim lo golpeó con el bidón del agua hasta vencerlo. Era comida para varios días, y en un momento sin lluvia, la sangre de su hígado le ayudó a calmar la sed."),
 ("s27", "Para no perder fuerza, según contó después, se ataba a la balsa con una cuerda y nadaba alrededor de ella, una o dos veces al día, cuando no había tiburones cerca. No sabía nadar bien, pero sabía que si se quedaba quieto, se debilitaría."),
 ("s28", "En algún momento dejó de hacer nudos en la cuerda. Eran demasiados días. Entonces empezó a contar el tiempo con la luna: cada luna llena, un mes más en el mar."),
 ("s29", "Y un día escuchó motores en el cielo. Eran aviones patrulla de la Marina de los Estados Unidos. Uno de ellos lo vio, bajó, y dejó caer una boya marcadora en el agua para señalar dónde estaba. Por primera vez en meses, alguien sabía que existía."),
 ("s30", "Pero esa misma noche llegó una tormenta. Las olas levantaron la balsa, el viento la arrastró lejos de la boya, y cuando volvió la calma, ya no había nada que señalara su lugar. Nadie volvió a encontrarlo."),
 ("s31", "Hay algo que hace esta historia todavía más extraña. El Benlomond se hundió a unos cuatrocientos kilómetros de Brasil. Pero en lugar de llevarlo a la costa, las corrientes lo arrastraron hacia el oeste, casi en paralelo a ella. En ciento treinta y tres días avanzó más de mil doscientos kilómetros."),
 ("s32", "A principios de abril de mil novecientos cuarenta y tres, Poon Lim notó un cambio. El agua ya no era azul oscuro, como la del océano profundo. Era más clara. Y había más aves. Algo estaba cerca."),
 ("s33", "El cinco de abril, unos pescadores brasileños vieron la balsa, a unos dieciséis kilómetros de la costa de Pará, al este de un pueblo llamado Salinas. Eran tres hombres en un bote. Se acercaron, y lo subieron con ellos."),
 ("s34", "No hablaban el mismo idioma. Los pescadores lo cuidaron durante tres días, hasta llevarlo a la ciudad de Belém. Allí lo atendieron en un hospital. Había perdido unos nueve kilos, estaba muy débil, pero estaba vivo."),
 ("s35", "Los médicos no podían creer que alguien hubiera aguantado tanto tiempo solo en una balsa. Y cuando las autoridades británicas confirmaron su historia, la noticia empezó a correr por los periódicos."),
 ("s36", "El rey Jorge sexto de Inglaterra le concedió la Medalla del Imperio Británico, por su valor, su fortaleza y su ingenio excepcionales. Y según varias fuentes, la Marina Real británica incluyó su experiencia en sus manuales de supervivencia en el mar."),
 ("s37", "Y aquí está lo que te prometí. En julio de mil novecientos cuarenta y tres, en Nueva York, le contaron que nadie había sobrevivido tanto tiempo solo en una balsa. Que era un récord. Y Poon Lim respondió: espero que nadie tenga que romper nunca ese récord."),
 ("s38", "Después de la guerra quiso quedarse a vivir en los Estados Unidos. Pero había un problema: el cupo de inmigrantes chinos permitido estaba lleno. Gracias a la ayuda del senador Warren Magnuson, obtuvo un permiso especial, y en mil novecientos cincuenta y dos se hizo ciudadano estadounidense."),
 ("s39", "Y lo más sorprendente: volvió al mar. Trabajó durante décadas en barcos de la compañía United States Lines, y se retiró en mil novecientos ochenta y tres como jefe de camareros. Murió el cuatro de enero de mil novecientos noventa y uno, en Brooklyn, Nueva York, a los setenta y dos años."),
 ("s40", "Su récord en una balsa nunca se ha batido. Otros náufragos pasaron más tiempo en el mar, como José Salvador Alvarenga, pero lo hicieron en lanchas, no en una balsa de madera de dos metros y medio."),
 ("s41", "La paradoja de su historia es esta: el hombre que no sabía nadar bien, que fue ignorado por un carguero, por un submarino y perdido por un avión, sobrevivió gracias a lo más pequeño. Un resorte de linterna, un clavo y la lona de un chaleco."),
 ("s42", "Así que vuelve a pensar en esa balsa frente a la costa de Brasil. Tres pescadores que se acercan, sin saber que el hombre que les hace señas lleva ciento treinta y tres días esperando ese momento."),
 ("s43", "Y te pregunto: ¿qué crees que fue lo más difícil para Poon Lim: la sed, el hambre, la soledad, o ver pasar un barco que no se detiene? Te leo en los comentarios."),
 ("s44", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que nunca se rinde. Nos vemos en la próxima historia."),
]
