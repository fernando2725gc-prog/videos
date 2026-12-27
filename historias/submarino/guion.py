# -*- coding: utf-8 -*-
# "Cómo funciona un submarino: el Trieste bajó a casi 11 000 metros en 1960"
# Fuentes:
# - Naval History and Heritage Command, H-Gram 041-6 "Trieste and the First Dive to Deepest Part of the Oceans, January 1960":
#   23 de enero de 1960, Jacques Piccard y el teniente Don Walsh; descenso 4 h 47 min; ascenso 3 h 15 min tras soltar el lastre;
#   el lastre de hierro sujeto por electroimanes (si falla la electricidad, cae solo); gasolina de aviación para flotar
#   (22 000 galones según la Marina; 34 000 según Walsh tras alargar el flotador: más de 80 000 litros en cualquier caso);
#   fondo a 35 797 pies (~10 911 m).
# - Museo Nacional de la Marina de EE. UU., "Project Nekton": unos 20 minutos en el fondo; una ventana agrietada.
#   IEEE Spectrum (entrevista a Don Walsh): una ventana de plexiglás del túnel de entrada se agrietó; siguieron bajando.
#   Wikipedia "Trieste (bathyscaphe)": grieta pasados los 9 000 m; esfera de Krupp de 2,16 m de diámetro y 127 mm de pared,
#   diseñada para ~1 250 kg/cm²; diseño de Auguste Piccard, construido en Italia (1953), comprado por la Marina de EE. UU. (1958).
# - Física: cada 10 m de agua de mar suman ~1 atmósfera; a ~10 900 m, más de 1 000 atmósferas (~1 100 kg por cm²).
#   Fosa de las Marianas más profunda que alto el Everest (8 849 m).
# - Principio de Arquímedes; tanques de lastre y de compensación (trimado), timones de profundidad: Naval History and Heritage
#   Command, "Submarine Development - a short history"; manuales divulgativos de la US Navy.
# - Guardia Costera de EE. UU., Marine Board of Investigation (informe del 5 de agosto de 2025): el sumergible Titan implosionó el
#   18 de junio de 2023 rumbo a los restos del Titanic por la pérdida de integridad estructural de su casco de fibra de carbono;
#   murieron cinco personas; la junta lo calificó de evitable y señaló fallos de la empresa en pruebas, mantenimiento y supervisión.
# - Narcís Monturiol: Ictíneo I, puerto de Barcelona, 1859 (propulsión humana); Ictíneo II botado el 2 de octubre de 1864, motor
#   químico que daba calor para el vapor y liberaba oxígeno (Armada española, Revista General de Marina 2025; Xataka).
# - Isaac Peral: submarino Peral botado el 8 de septiembre de 1888 en La Carraca (Cádiz), propulsión eléctrica en inmersión.
# - Turtle de David Bushnell, 1776, puerto de Nueva York: intentó fijar una carga al HMS Eagle; el forro de cobre lo impidió (USNI).
# - H. L. Hunley, 17 de febrero de 1864: primer submarino en hundir un buque de guerra (USS Housatonic); también se hundió.
# - USS Nautilus: "en marcha con energía nuclear" el 17 de enero de 1955; cruzó bajo el Polo Norte el 3 de agosto de 1958 (NHHC).
# - James Cameron, Deepsea Challenger, 2012: descenso en solitario a ~35 787 pies (NHHC).
# - Ludión o "diablillo de Descartes": experimento clásico de flotabilidad.
SUBS = True
PAD = 1.2
ESCENAS = [
 ("s01", "Veintitrés de enero de mil novecientos sesenta, océano Pacífico. Dos hombres encerrados en una esfera de acero más pequeña que un armario llevan casi cinco horas bajando hacia la oscuridad. De pronto, a unos nueve mil metros, escuchan un golpe seco. Algo se acaba de agrietar."),
 ("s02", "Afuera, el agua aprieta con una fuerza de más de una tonelada sobre cada centímetro cuadrado. Si la esfera falla, no habrá tiempo ni de darse cuenta. Los dos se miran… y deciden seguir bajando. Hacia el punto más profundo de todo el planeta."),
 ("s03", "Quédate hasta el final, porque te voy a enseñar a hacer un submarino de verdad dentro de una botella de plástico, en dos minutos, con algo que seguro tienes en tu escritorio. Y vas a entender todo lo que te voy a explicar con tus propias manos."),
 ("s04", "Esto es lo que pasa realmente dentro de un submarino. Cómo algo que pesa miles de toneladas puede flotar, hundirse, quedarse quieto a media agua… y volver a subir cuando quiere."),
 ("s05", "Empecemos por la pregunta más simple. ¿Por qué un barco de acero flota, si el acero se hunde? La respuesta la encontró hace más de dos mil años un griego, Arquímedes."),
 ("s06", "Todo lo que se mete en el agua la empuja para hacerse lugar. Y el agua empuja de regreso hacia arriba, con una fuerza igual al peso del agua que se movió. Si el objeto pesa menos que esa agua, flota. Si pesa más, se hunde. Así de simple."),
 ("s07", "Un barco flota porque su casco está lleno de aire. Aunque el acero sea pesado, el barco completo, con todo ese aire adentro, pesa menos que el agua que aparta. Por eso un portaaviones de cien mil toneladas no se va al fondo."),
 ("s08", "Y aquí está el secreto del submarino: no tiene un motor para bajar. No se hunde a la fuerza. Lo que hace es cambiar su propio peso. Se vuelve más pesado que el agua para bajar, y más ligero para subir."),
 ("s09", "Para eso tiene dos cascos, uno dentro del otro. El de adentro es el casco de presión: grueso, de acero, donde vive la tripulación. El de afuera le da la forma alargada. Y en el espacio entre los dos están los tanques de lastre."),
 ("s10", "Cuando el submarino navega en la superficie, esos tanques están llenos de aire. Por eso flota, como un barco cualquiera. Arriba tienen unas válvulas de ventilación, y abajo unas aberturas por donde puede entrar el mar."),
 ("s11", "Para sumergirse, se abren las válvulas de arriba. El aire escapa, el agua entra por abajo y llena los tanques. El submarino se vuelve más pesado que el agua que aparta… y empieza a bajar, despacio, sin que nada lo empuje."),
 ("s12", "Para subir se hace al revés. Se cierran las válvulas y se mete aire comprimido, guardado en botellas a muy alta presión. El aire empuja el agua hacia afuera, los tanques se vacían, el submarino pesa menos… y sube."),
 ("s13", "Pero lo más difícil no es subir ni bajar. Es quedarse quieto a media agua, sin hundirse ni flotar. A eso se le llama flotabilidad neutra: el submarino pesa exactamente lo mismo que el agua que aparta."),
 ("s14", "Para lograrlo hay otros tanques más pequeños, los de compensación. Ahí se mete o se saca agua poco a poco, kilo por kilo, para corregir el peso de la comida que se gasta, de las personas que se mueven, incluso de la sal del mar, que cambia de un lugar a otro."),
 ("s15", "Y cuando el submarino avanza, usa unas aletas que se llaman timones de profundidad. Funcionan como las alas de un avión, pero bajo el agua: inclinan la nariz hacia abajo o hacia arriba mientras se mueve. Es la forma rápida de cambiar de profundidad."),
 ("s16", "Los peces inventaron esto mucho antes que nosotros. Muchos tienen dentro una bolsita de gas, la vejiga natatoria. Si le meten gas, suben. Si se lo sacan, bajan. Un submarino es, en el fondo, un pez de acero."),
 ("s17", "Ahora, el verdadero enemigo: la presión. Cada diez metros que bajas en el mar, el agua suma el peso de una atmósfera completa encima de ti. A cien metros, son once veces la presión que sientes ahora. A mil metros, unas cien veces."),
 ("s18", "Por eso el casco de presión casi siempre es redondo o en forma de tubo. Una esfera reparte la fuerza por igual en todos sus puntos, como un huevo que no puedes romper si lo aprietas desde las puntas. Cualquier esquina sería un punto débil."),
 ("s19", "Y si el casco falla a gran profundidad, no se llena de agua poco a poco. Se aplasta hacia adentro en una fracción de segundo. A eso se le llama implosión."),
 ("s20", "Eso pasó en junio de dos mil veintitrés con el sumergible Titan, que bajaba hacia los restos del Titanic. Murieron sus cinco ocupantes. La Guardia Costera de Estados Unidos concluyó que su casco de fibra de carbono perdió su resistencia, y que la tragedia se pudo evitar con las pruebas y la supervisión adecuadas."),
 ("s21", "Por eso los vehículos que bajan más hondo se prueban una y otra vez, y casi siempre usan esferas de acero o de titanio muy gruesas. Y eso nos regresa al principio de la historia: a la esfera del Trieste."),
 ("s22", "El Trieste no era un submarino normal. Era un batiscafo, diseñado por el científico suizo Auguste Piccard y construido en Italia. En mil novecientos cincuenta y ocho lo compró la Marina de Estados Unidos para intentar algo que nadie había hecho: llegar al fondo de la fosa de las Marianas."),
 ("s23", "Abajo colgaba la esfera para dos personas, de poco más de dos metros de ancho, con paredes de acero de casi trece centímetros de grosor. Arriba tenía un flotador enorme, como un globo, pero en lugar de gas llevaba más de ochenta mil litros de gasolina."),
 ("s24", "¿Por qué gasolina? Porque es más ligera que el agua, y a diferencia del aire, casi no se comprime con la presión. Un globo de aire se aplastaría allá abajo. La gasolina mantenía al Trieste flotando a cualquier profundidad."),
 ("s25", "Para bajar llevaba toneladas de perdigones de hierro, sujetos con electroimanes. Y aquí está lo genial: si fallaba la electricidad, los imanes se apagaban, el hierro caía solo, y el Trieste subía a la superficie sin que nadie hiciera nada."),
 ("s26", "Ese veintitrés de enero, Jacques Piccard, hijo del diseñador, y el teniente Don Walsh bajaron durante cuatro horas y cuarenta y siete minutos. A unos nueve mil metros escucharon el golpe: una ventana de plexiglás, fuera de la cabina, se había agrietado. Siguieron bajando."),
 ("s27", "Tocaron el fondo a casi once mil metros. Más hondo de lo que mide de alto el monte Everest. Ahí abajo, la presión era más de mil veces la de la superficie. Se quedaron unos veinte minutos, soltaron hierro, y tardaron tres horas y cuarto en volver a subir."),
 ("s28", "Durante cincuenta y dos años nadie volvió a ese lugar. Hasta dos mil doce, cuando el cineasta James Cameron bajó él solo en un sumergible llamado Deepsea Challenger."),
 ("s29", "Antes de seguir, cuéntame en los comentarios: si te invitaran a bajar al fondo del mar en un sumergible, ¿te subirías o ni loco? Te leo."),
 ("s30", "Pero la historia del submarino empezó mucho antes. En mil setecientos setenta y seis, en el puerto de Nueva York, un submarino de madera para una sola persona, el Turtle, intentó pegarle una carga explosiva a un barco británico. No pudo: el casco del barco estaba forrado de cobre."),
 ("s31", "Y una parte importante de esta historia se escribió en español. En mil ochocientos cincuenta y nueve, en el puerto de Barcelona, Narcís Monturiol probó su Ictíneo, movido a mano. Su segundo submarino tenía un motor químico que además de mover la hélice soltaba oxígeno para respirar."),
 ("s32", "Y el ocho de septiembre de mil ochocientos ochenta y ocho, en Cádiz, se botó el submarino del marino español Isaac Peral, uno de los primeros que navegaba bajo el agua con motores eléctricos y baterías, como muchos submarinos de hoy."),
 ("s33", "El gran salto llegó en mil novecientos cincuenta y cinco, con el Nautilus estadounidense, el primer submarino nuclear. Su reactor no necesita aire, así que podía pasar semanas sumergido. En mil novecientos cincuenta y ocho cruzó por debajo del hielo del Polo Norte."),
 ("s34", "¿Y cómo saben dónde están, si allá abajo no hay GPS? Las ondas de radio casi no atraviesan el agua de mar. Por eso usan sonido. El sonar escucha o lanza pulsos que rebotan en las cosas, y el sonido viaja en el agua más de cuatro veces más rápido que en el aire."),
 ("s35", "Ahora, el error más común: creer que un submarino se hunde porque es pesado y sube porque tiene motor. No. Sube y baja cambiando su peso con agua y aire, como un pez. Los motores solo lo mueven hacia adelante."),
 ("s36", "Y aquí va lo que te prometí. Llena una botella de plástico con agua hasta el tope. Mete un capuchón de pluma con un poco de plastilina en la punta, para que flote apenas, con una burbuja de aire adentro. Y cierra la botella."),
 ("s37", "Ahora aprieta la botella. El capuchón baja. Suéltala, y sube. Al apretar, el agua entra en el capuchón y comprime la burbuja: pesa más, y se hunde. Al soltar, la burbuja crece y lo empuja hacia arriba. Se llama ludión, o diablillo de Descartes, y es exactamente lo que hace un submarino con sus tanques."),
 ("s38", "Así que la próxima vez que veas un submarino, piensa en lo que pasa: tanques que se llenan de mar, aire comprimido que lo saca, tanques pequeños que ajustan cada kilo, aletas que lo inclinan… y un casco redondo que aguanta un océano entero encima."),
 ("s39", "Y ahora te pregunto algo que divide opiniones: ¿hay que seguir mandando personas al fondo del mar, o ya deberíamos explorarlo solo con robots? Escribe personas o robots en los comentarios, y dime de qué país eres."),
 ("s40", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que siempre se ha preguntado cómo baja y sube un submarino. Nos vemos en el próximo video."),
]
