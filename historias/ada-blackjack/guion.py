# -*- coding: utf-8 -*-
# "Ada Blackjack: sola en una isla del Ártico" (isla Wrangel, 1921-1923). Historia real.
# Fuentes: Wikipedia, "Ada Blackjack" y "Vilhjalmur Stefansson" (sección de la isla Wrangel);
# Canadian Geographic, "Vilhjalmur Stefansson, Ada Blackjack and the Canadian invasion of Russia" (Peter Rowe, 2022);
# libro de Jennifer Niven, "Ada Blackjack: A True Story of Survival in the Arctic" (2003), citado por esas fuentes.
# Datos que solo cuenta una fuente (Canadian Geographic): el barco Teddy Bear, los 50 dólares al mes, la torre de vigilancia,
# el interrogatorio en Nome. Se presentan con "según se ha contado" cuando hace falta.
# La fecha del rescate varía (19 o 20 de agosto de 1923): se dice "a mediados de agosto".
# La frase de Ada al ver el barco es según el relato de Harold Noice.
ESCENAS = [
 ("s01", "Agosto de mil novecientos veintitrés. Isla Wrangel, en pleno océano Ártico, al norte de Siberia. Una mujer de unos veinticinco años mira el mar desde una pequeña torre de madera. Lleva semanas completamente sola."),
 ("s02", "Detrás de ella hay una tienda, unas trampas para zorros y un rifle que hace un año le daba miedo tocar. Los cuatro hombres con los que llegó a esta isla ya no están. Y ella no sabe si alguien vendrá a buscarla."),
 ("s03", "Quédate hasta el final, porque cuando por fin apareció un barco, lo primero que preguntó esta mujer no fue sobre ella misma. Y lo que le pasó después de volver fue casi tan injusto como la isla."),
 ("s04", "Esta es la historia real de Ada Blackjack, la mujer que sobrevivió sola en una isla del Ártico, y a la que casi nadie recuerda."),
 ("s05", "Ada nació en mil ochocientos noventa y ocho, o quizá en mil ochocientos noventa y nueve, cerca de Solomon, en Alaska. Era inupiat, uno de los pueblos nativos del norte de Alaska. Su padre murió cuando ella tenía ocho años, y la mandaron a una escuela de misioneros en Nome, donde aprendió inglés y a coser."),
 ("s06", "A los dieciséis años se casó con un hombre llamado Jack Blackjack. Tuvieron tres hijos, pero solo uno sobrevivió: Bennett. Jack la maltrataba, y al final los abandonó. Ada caminó con su hijo más de sesenta kilómetros hasta Nome."),
 ("s07", "Bennett estaba enfermo de tuberculosis. Ada no podía pagar el tratamiento, y tuvo que dejarlo en un hogar para niños. Necesitaba dinero para recuperarlo. Y lo necesitaba pronto."),
 ("s08", "En mil novecientos veintiuno, el explorador Vilhjalmur Stefansson planeaba algo atrevido: mandar a unos jóvenes a vivir en la isla Wrangel, para reclamarla para Canadá, o para el Imperio británico. El gobierno de Canadá no quiso apoyarlo. Pero Stefansson siguió adelante."),
 ("s09", "La isla Wrangel está en el océano Ártico, a unos ciento cuarenta kilómetros de la costa de Siberia. Rusia la consideraba suya. Hoy es una reserva natural, famosa por sus osos polares y sus morsas. En invierno, el mar que la rodea se congela por completo."),
 ("s10", "El equipo eran cuatro jóvenes. El canadiense Allan Crawford, recién graduado, iba al mando. Con él, tres estadounidenses: Lorne Knight, Fred Maurer y Milton Galle. Maurer ya conocía la isla: había pasado ocho meses en ella en mil novecientos catorce, después del naufragio del barco Karluk."),
 ("s11", "Les faltaba alguien que cosiera la ropa de pieles, imprescindible para sobrevivir al frío. El jefe de policía de Nome recomendó a Ada: hablaba inglés y era una costurera excelente. Según se ha contado, le ofrecieron cincuenta dólares al mes. Ada aceptó, pensando en Bennett."),
 ("s12", "Ada creía que irían más personas nativas de Alaska, familias enteras. No fue así. Sería la única mujer del grupo. El quince de septiembre de mil novecientos veintiuno, un barco los dejó en la isla, con provisiones, perros, y la gata de la expedición: Victoria."),
 ("s13", "El primer invierno fue largo y oscuro. Durante semanas, el sol casi no sale. Ada cosía parkas de piel de foca para todos. Tuvieron un encuentro muy cercano con un oso polar que los atacó. Ada les tenía terror."),
 ("s14", "Y la comida empezó a acabarse antes de lo previsto. Cazar no alcanzaba para cinco personas. El plan era que en el verano de mil novecientos veintidós llegara un barco con más provisiones."),
 ("s15", "Según se ha contado, ese barco, el Teddy Bear, salió de Nome el veinte de agosto de mil novecientos veintidós. Pero en el mar encontró el hielo. Su capitán embistió una y otra vez con su casco de madera. A finales de septiembre tuvo que dar la vuelta."),
 ("s16", "Nadie llegó. Se venía un segundo invierno en la isla, y ya no había comida para que los cinco lo pasaran."),
 ("s17", "El siete de enero de mil novecientos veintitrés, Crawford y Knight salieron con cinco perros a cruzar el mar helado hacia Siberia, para pedir ayuda. A los trece días volvieron. Tenían congelaciones, y Knight estaba muy enfermo."),
 ("s18", "El veintiocho de enero lo intentaron otra vez. Crawford, Maurer y Galle se fueron con los perros, a cruzar unos ciento cuarenta kilómetros de mar congelado. Dejaron a Ada a cargo de Knight, que ya no podía levantarse. Nunca más se supo de ellos."),
 ("s19", "Knight tenía escorbuto, una enfermedad que llega cuando falta la vitamina C: las encías sangran, las heridas no cierran, el cuerpo se queda sin fuerzas. Ada lo cuidó durante meses. Le cocinaba, lo limpiaba, y salía a buscar comida para los dos."),
 ("s20", "Para eso tuvo que enfrentar lo que más miedo le daba. Ada le tenía terror a las armas. Pero se obligó a aprender a usar el rifle. Disparaba a aves, a zorros, a focas. Y vivía pendiente de que un oso polar no apareciera en el campamento."),
 ("s21", "Escribía un diario, en el inglés que había aprendido en la misión. El dos de abril anotó: si me pasa algo y se sabe de mi muerte, hay una tira negra para la mochila de la escuela de Bennett. Incluso ahí, pensaba en su hijo."),
 ("s22", "El veintitrés de junio de mil novecientos veintitrés, Ada no pudo despertar a Knight. Había muerto. Ahora sí estaba completamente sola, en una isla del Ártico."),
 ("s23", "Y siguió adelante. Aprendió lo que nadie le había enseñado: poner trampas para zorros, cazar focas, construir un bote, coser ropa con piel de reno. Según se ha contado, levantó una torre de vigilancia para mirar el mar."),
 ("s24", "Piensa en la paradoja. La expedición la planearon hombres con experiencia en el Ártico. Y la única que sobrevivió fue la mujer que habían llevado para coser. Una mujer que le temía a las armas y a los osos, y que aprendió todo lo demás sola."),
 ("s25", "A mediados de agosto de mil novecientos veintitrés, Ada oyó un ruido. Primero pensó que eran morsas. Era el motor de un barco: el Donaldson, al mando de Harold Noice, un antiguo compañero de Stefansson. Ada corrió a su torre, y después a la playa."),
 ("s26", "Y aquí está lo prometido. Según contó Noice, lo primero que Ada le preguntó fue por los demás: por qué no venían con ellos el señor Galle, el señor Crawford y el señor Maurer. Ahí, los dos entendieron que los tres habían muerto en el hielo."),
 ("s27", "Ada había pasado casi dos años en la isla Wrangel. Más de medio año desde que se fueron los tres hombres, y casi dos meses completamente sola."),
 ("s28", "Los periódicos la llamaron la Robinson Crusoe mujer. Pero según se ha contado, al volver la interrogaron, y hubo quien la acusó de no haber hecho lo suficiente por Knight. Ella, que lo había cuidado durante meses."),
 ("s29", "Stefansson recibió duras críticas del público y de las familias de los cuatro jóvenes, por haberlos mandado con tan poca preparación. Y la bandera británica en una isla que Rusia consideraba suya provocó un incidente internacional."),
 ("s30", "Ada no recibió nada por los libros que se escribieron sobre ella. Solo su sueldo, y unos cientos de dólares por las pieles de zorro que había cazado. Con ese dinero llevó a Bennett a Seattle, para que lo trataran de la tuberculosis."),
 ("s31", "Se volvió a casar, tuvo otro hijo, Billy, y regresó al norte. Era una persona callada, y no le gustaba que otros quisieran contar su historia. Murió en mil novecientos ochenta y tres, a los ochenta y cinco años, en Palmer, Alaska. En su tumba se lee: heroína de la expedición a la isla Wrangel."),
 ("s32", "Vuelve a imaginarla en esa torre de madera, mirando el mar. No esperaba ser famosa. Esperaba un barco para volver con su hijo."),
 ("s33", "Ahora te pregunto: ¿quién fue el responsable de lo que pasó en la isla Wrangel? ¿Stefansson, que planeó la expedición y nunca estuvo allí? ¿O los propios jóvenes, que aceptaron el riesgo? Te leo en los comentarios."),
 ("s34", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que haría cualquier cosa por su familia. Nos vemos en la próxima historia."),
]
