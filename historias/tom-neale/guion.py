# -*- coding: utf-8 -*-
# "Tom Neale: el hombre que eligió vivir solo en una isla" (historia real)
# Fuentes:
# - Wikipedia, "Tom Neale" (rev. 1377432788): nacido el 6-11-1902 en Wellington (la lápida dice 2-11); Greymouth de bebé,
#   Timaru a los siete años; Marina de Nueva Zelanda a los 18 como aprendiz de maquinista (demasiado mayor para aprendiz
#   de marinero); unos cuatro años por el Pacífico; compró su baja; unos seis años de isla en isla (barcos mercantes,
#   desbrozar monte, plantar plátanos); Moorea (Tahití) hasta 1943; 1943 tendero suplente en las islas Cook; conoció en
#   Rarotonga a Robert Dean Frisbie; 1945 visita breve a Suwarrow con un barco que llevaba víveres a los vigías de la
#   guerra; octubre de 1952: un barco lo deja en el islote Anchorage (una milla de largo) con dos gatos; choza de los
#   vigías con tanques de agua, libros y un bote dañado; cerdos salvajes y gallinas; plataforma en un árbol para cazar
#   los cerdos; huerto, gallinas, bote reparado; dieta: pescado, langosta, pollo, huevos, papaya, coco, fruta del pan;
#   primeras visitas a los diez meses: dos parejas en un yate avisadas por el cónsul británico en Tahití; reconstruyó el
#   muelle de la guerra destruido por el ciclón de 1942: seis meses, una tormenta lo destruyó al día siguiente de
#   terminarlo; mayo de 1954: se lastimó la espalda al lanzar el ancla, cuatro días semiparalizado, lo encontró un yate
#   que no sabía que estaba allí; el gobierno mandó un barco; creyó que era una hernia, sus biógrafos dicen artritis;
#   1956 se casó con Sarah Haua (hijos Arthur y Stella); volvió en marzo-abril de 1960; helicóptero de un buque de guerra
#   estadounidense (media hora); el escritor Noel Barber; a los catorce meses, un viejo amigo de Rarotonga que investigaba
#   el rumor de su muerte; un yate con una pareja y su hija naufragó en el arrecife, vivieron con él un par de meses y
#   llamaron con un espejo a un barco; buzos de perlas; se fue el 27-12-1963 ("me di cuenta de que me estaba haciendo
#   viejo, y la perspectiva de una muerte solitaria no me atraía especialmente", p. 255); libro An Island to Oneself
#   (Collins, 1966), escrito con ayuda de Barber; con lo ganado pagó más provisiones; 1964 June von Donop una semana;
#   1965-66 Michael Swift, le costó encontrar comida; junio de 1967 tercera estancia; marzo de 1977, un yate lo encontró
#   enfermo (cáncer de estómago), llevado a Rarotonga, murió ocho meses después (noviembre de 1977; las fechas varían
#   entre el 27 y el 30); enterrado en el cementerio de la RSA de Rarotonga, frente al aeropuerto; "16 años en total"
#   (con las fechas sale algo más de 15: por eso el guion dice "unos dieciséis años, según la mayoría de las fuentes").
# - Wikipedia, "Suwarrow": a 930 km al norte-noroeste de Rarotonga; más de 20 islotes alrededor de una laguna de 19 x 8 km;
#   ciclón de 1942 (16 de 22 islotes arrasados); monedas desenterradas a mediados del siglo XIX; Stevenson (1890), Fanny:
#   "la isla más romántica del mundo"; parque nacional en 1978; guardas de abril a octubre; permiso para desembarcar;
#   unas 8.500 fragatas menores (cerca del 9 % del mundo).
# - The Spinoff (John Summers, 21-02-2019): Frisbie vivió allí un año con sus cinco hijos; seis pares de zapatillas para el
#   arrecife, herramientas, vendas, latas, harina; nunca llevó radio; tierra acarreada y polinización a mano (no hay abejas);
#   dos cocos durante los días tirado; quien lo encontró en 1954 (versión distinta a Wikipedia: un estadounidense y un
#   acompañante) -> el guion dice que "las versiones no coinciden"; seis años con una tienda en Rarotonga; volvió en un yate
#   privado; los buzos venían de Manihiki; traducido al francés, alemán, neerlandés y persa; lo filmó la televisión alemana.
PAD = 1.3
ESCENAS = [
 ("s01", "Atolón de Suwarrow, en medio del océano Pacífico. Mayo de mil novecientos cincuenta y cuatro. Un hombre de cincuenta y un años lanza el ancla de su bote… y siente un latigazo en la espalda. Con un dolor terrible, logra arrastrarse hasta su choza, al otro lado de la isla. Y ahí se queda. Tirado en la cama. Sin poder levantarse."),
 ("s02", "No tiene radio. No tiene teléfono. Nadie en el mundo sabe que está en problemas. Durante cuatro días casi no puede moverse, y según contó, solo tenía un par de cocos a su alcance. El barco más cercano podía tardar meses en pasar. O no pasar nunca."),
 ("s03", "Quédate hasta el final, porque esta historia tiene un giro que casi nadie espera: después de eso, este hombre volvió a la misma isla. No una vez, sino dos. Y al final te voy a contar la frase con la que explicó por qué un día decidió irse."),
 ("s04", "Esta es la historia real de Tom Neale, el neozelandés que eligió vivir solo en un atolón perdido del Pacífico. No naufragó. No lo abandonaron. Se fue a vivir allí porque quiso. Y pasó en total unos dieciséis años en esa isla, según la mayoría de las fuentes."),
 ("s05", "Thomas Francis Neale nació el seis de noviembre de mil novecientos dos en Wellington, la capital de Nueva Zelanda. Siendo un bebé, su familia se mudó a Greymouth, en la costa oeste. Y cuando tenía siete años, a Timaru, un puerto de la isla sur."),
 ("s06", "De joven quiso ver el mundo, y se alistó en la Marina de Nueva Zelanda. Con dieciocho años ya era demasiado mayor para entrar como aprendiz de marinero, así que entró como aprendiz de maquinista. Pasó unos cuatro años recorriendo las islas del Pacífico en barcos de la Marina."),
 ("s07", "Pero la disciplina militar no era para él. Pagó para dejar la Marina y empezó a vivir a su manera: de isla en isla, con trabajos cortos. Trabajó en barcos mercantes que iban de una isla a otra, desbrozando monte, plantando plátanos. Sin casa fija. Sin prisa."),
 ("s08", "En los años treinta se instaló en Moorea, una isla junto a Tahití, en la Polinesia Francesa. Vivió allí hasta mil novecientos cuarenta y tres, haciendo trabajos sueltos. Y ese año le ofrecieron un empleo que le cambiaría la vida."),
 ("s09", "Era en las islas Cook, un archipiélago de quince islas esparcidas por el Pacífico Sur. El trabajo consistía en atender pequeñas tiendas en distintas islas mientras los encargados estaban de vacaciones. Así fue conociendo, una por una, muchas de esas islas."),
 ("s10", "En Rarotonga, la isla principal, conoció a un escritor estadounidense llamado Robert Dean Frisbie. Frisbie había vivido en un atolón remoto, con sus hijos, y escribía libros sobre esa vida. Y las historias que le contaba sobre ese lugar dejaron a Tom fascinado. El atolón se llamaba Suwarrow."),
 ("s11", "Suwarrow está a unos novecientos treinta kilómetros al norte de Rarotonga. Es un anillo de coral con más de veinte islotes alrededor de una laguna de diecinueve kilómetros de largo. No tiene montañas, ni ríos. Solo arena, cocoteros, arrecifes… y miles de aves marinas."),
 ("s12", "Y tiene leyenda. A mediados del siglo diecinueve, alguien desenterró allí una caja de monedas antiguas. Desde entonces se habla de tesoros escondidos en sus islotes. El escritor Robert Louis Stevenson pasó por allí en mil ochocientos noventa, y su esposa la llamó la isla más romántica del mundo."),
 ("s13", "En mil novecientos cuarenta y dos, un ciclón golpeó el atolón con tanta fuerza que arrasó dieciséis de sus veintidós islotes. Durante la Segunda Guerra Mundial, unos pocos vigías vivieron en el islote más grande, llamado Anchorage, vigilando el mar por si aparecían barcos enemigos."),
 ("s14", "En mil novecientos cuarenta y cinco, Tom viajó en un barco que llevaba provisiones a esos vigías. Bajó a tierra solo un rato. Y en ese momento lo decidió: aquí es donde quiero vivir. Pero tendría que esperar siete años para cumplirlo."),
 ("s15", "En octubre de mil novecientos cincuenta y dos, con casi cincuenta años, Tom pagó el pasaje en un barco que pasaba cerca de Suwarrow. Lo dejaron en el islote de Anchorage, de apenas un kilómetro y medio de largo. Con él bajaron dos gatos y todas las provisiones que había podido juntar."),
 ("s16", "Llevaba herramientas, vendas, comida enlatada, harina… y seis pares de zapatillas de tenis para caminar sobre el coral del arrecife, que corta como un cuchillo. Lo que no llevó fue una radio. Nunca quiso tener una. Si algo salía mal, nadie se iba a enterar."),
 ("s17", "Los vigías de la guerra habían dejado una choza de lámina, con tanques para recoger agua de lluvia, algunos libros y un bote muy dañado. Y también habían dejado animales: gallinas que se habían vuelto salvajes… y cerdos."),
 ("s18", "Los cerdos se habían multiplicado y se comían todo lo verde. Así era imposible tener un huerto. Tom construyó una plataforma en lo alto de un árbol y, durante varios meses, los fue cazando uno por uno, hasta que dejaron de ser una plaga."),
 ("s19", "Y antes de seguir, quiero preguntarte algo. Si pudieras irte a vivir solo a una isla desierta, con dos gatos y sin radio, ¿cuánto tiempo aguantarías? ¿Una semana, un mes, un año? Escríbelo en los comentarios. Ahora sí, sigamos."),
 ("s20", "Hacer un huerto en un atolón no es fácil. La arena de coral casi no tiene tierra fértil, así que Tom tuvo que acarrear tierra de un lado a otro de la isla. Y como en los atolones remotos no hay abejas, tenía que polinizar algunas plantas a mano, flor por flor."),
 ("s21", "Domesticó a las gallinas para tener huevos y reparó el viejo bote para salir a pescar en la laguna. Comía pescado, langosta, pollo, huevos, papaya, coco y fruta del pan. Vivía a su ritmo. Sin jefe. Sin noticias del mundo."),
 ("s22", "Pasaron diez meses sin ver a nadie. Hasta que un día apareció un yate con dos parejas a bordo. Las había avisado el cónsul británico en Tahití, curioso por saber si aquel hombre seguía vivo. Se quedaron un par de noches. Y luego, otra vez, la soledad."),
 ("s23", "Los visitantes le dieron una idea: reconstruir el viejo muelle que los vigías habían levantado durante la guerra, y que el ciclón de mil novecientos cuarenta y dos había destrozado. Tom se puso manos a la obra, trabajando solo, bajo el sol."),
 ("s24", "Le llevó seis meses de trabajo duro. Y por fin, un día, terminó su muelle. Al día siguiente llegó una tormenta tremenda. Y cuando pasó, el muelle ya no estaba. Seis meses de trabajo, borrados por el mar en un solo temporal."),
 ("s25", "Y entonces llegó mayo de mil novecientos cincuenta y cuatro. Según contó en su libro, al lanzar el ancla de su bote sintió un dolor terrible en la espalda. Logró volver a su choza, al otro lado del atolón, y se derrumbó en la cama. Durante cuatro días estuvo medio paralizado."),
 ("s26", "Y entonces ocurrió algo casi imposible. Un yate llegó por casualidad al atolón. Sus tripulantes ni siquiera sabían que alguien vivía allí. Las versiones no coinciden en quiénes iban a bordo, pero sí en lo importante: lo encontraron en su choza, lo cuidaron y avisaron al gobierno de las islas Cook."),
 ("s27", "Él creía que se había dañado un disco de la columna. Sus biógrafos dicen que en realidad era artritis. Fuera lo que fuera, el gobierno envió un barco y se lo llevaron de vuelta a Rarotonga. Su primera vida en la isla había terminado."),
 ("s28", "Durante los años siguientes, Tom vivió en Rarotonga. En mil novecientos cincuenta y seis se casó con Sarah Haua, una mujer de la isla de Palmerston, y tuvieron dos hijos, Arthur y Stella. Según un artículo sobre su vida, pasó seis años frustrado, atendiendo una tienda. Pero no dejaba de pensar en su isla."),
 ("s29", "Las autoridades no querían hacerse responsables de un hombre solo en un atolón sin radio. Pero en mil novecientos sesenta, Tom consiguió volver en un yate privado, esta vez con provisiones mucho mejor elegidas. Tenía cincuenta y siete años."),
 ("s30", "Su segunda estancia fue más tranquila… y también más concurrida. Un día, llegó un helicóptero de un buque de guerra estadounidense. Solo pudieron quedarse media hora. Otra vez, el escritor británico Noel Barber, que se había enterado de su existencia por un informe de la Marina de Estados Unidos, llegó a conocerlo."),
 ("s31", "Catorce meses después, apareció un viejo amigo de Rarotonga. ¿Por qué? Porque había corrido el rumor de que Tom había muerto, y quería comprobarlo con sus propios ojos. Lo encontró perfectamente vivo."),
 ("s32", "Y luego vino lo más inesperado. Un yate con una pareja y su hija pequeña llegó al atolón. Durante una tormenta, se rompió el cable del ancla y el yate se estrelló contra el arrecife. La familia se quedó atrapada en la isla del hombre que quería estar solo."),
 ("s33", "Vivieron con él un par de meses. Y un día vieron un barco a lo lejos. Le hicieron señales con un espejo, reflejando el sol. El barco los vio y los rescató. Y Tom volvió a quedarse solo, con sus gatos, sus gallinas y su huerto."),
 ("s34", "Pero algo empezaba a cambiar. De vez en cuando llegaban grupos de buzos de perlas desde otra isla, Manihiki, y Tom no soportaba la invasión. Y además, cada año que pasaba, sentía más el peso de la edad."),
 ("s35", "El veintisiete de diciembre de mil novecientos sesenta y tres, después de unos tres años y medio, dejó la isla por voluntad propia. Y en su libro lo explicó con una frase muy honesta: se dio cuenta de que se estaba haciendo viejo, y la idea de morir solo no le atraía especialmente."),
 ("s36", "Con ayuda de Noel Barber escribió un libro sobre sus años en Suwarrow: An Island to Oneself, que podría traducirse como una isla para uno mismo. Se publicó en Londres en mil novecientos sesenta y seis, se tradujo al francés, al alemán, al neerlandés y al persa, y se vendió muy bien."),
 ("s37", "Y el libro despertó a otros soñadores. En mil novecientos sesenta y cuatro, una mujer de Honolulu vivió una semana sola en su choza. Al año siguiente, un hombre intentó vivir solo en el atolón, y le costó muchísimo encontrar comida. Vivir como Tom no era tan fácil como parecía en el libro."),
 ("s38", "¿Y Tom? Con el dinero del libro compró muchas más provisiones. Y en junio de mil novecientos sesenta y siete, con sesenta y cuatro años, volvió a Suwarrow por tercera vez. Esta vez se quedaría unos diez años."),
 ("s39", "Ya no era un desconocido. Según un artículo sobre su vida, recibía visitantes, sobre todo alemanes que habían leído su libro, y hasta lo filmó la televisión alemana. Su hija Stella, que había estudiado enfermería, fue a visitarlo a la isla."),
 ("s40", "En marzo de mil novecientos setenta y siete, la tripulación de un yate que llegó al atolón lo encontró enfermo, con fuertes dolores de estómago. Lo llevaron a Rarotonga. Tenía cáncer de estómago."),
 ("s41", "Tom Neale murió ocho meses después, en noviembre de mil novecientos setenta y siete, a los setenta y cinco años. Su hija Stella estuvo con él en sus últimas semanas. Está enterrado en Rarotonga, en un cementerio frente al aeropuerto. Lejos de su isla."),
 ("s42", "Un año después, en mil novecientos setenta y ocho, Suwarrow fue declarado parque nacional de las islas Cook, por la enorme cantidad de aves y vida marina que alberga. Allí anidan, por ejemplo, unas ocho mil quinientas fragatas, cerca del nueve por ciento de todas las del mundo."),
 ("s43", "Hoy nadie vive en Suwarrow de forma permanente. Solo dos guardas del parque, de abril a octubre. Los navegantes que llegan en yate necesitan permiso para desembarcar. Y no hay otra forma de llegar: solo en yate privado o en una expedición desde Rarotonga."),
 ("s44", "Lo curioso de esta historia es que Tom Neale se fue al fin del mundo para estar solo… y su soledad lo hizo famoso. El hombre que huía de la gente terminó recibiendo visitas de medio mundo. Y aun así, cada vez que pudo, volvió a su isla."),
 ("s45", "Volvamos a mayo de mil novecientos cincuenta y cuatro. Un hombre tirado en una choza, con la espalda rota de dolor, sin radio, a cientos de kilómetros de cualquier persona. Cualquiera habría jurado no volver jamás. Tom volvió dos veces más."),
 ("s46", "Y ahora te pregunto: ¿tú lo harías? Escribe A si vivirías solo en una isla desierta, sin radio ni internet, a cambio de paz y libertad. O B si no lo harías ni por todo el dinero del mundo. Te leo en los comentarios."),
 ("s47", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que siempre dice que se iría a vivir a una isla desierta. Nos vemos en la próxima historia."),
]
