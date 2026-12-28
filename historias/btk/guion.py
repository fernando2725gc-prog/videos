# -*- coding: utf-8 -*-
# "Cómo atraparon a BTK después de 31 años | Caso real" (formato "Casos reales: cómo los atraparon", K01)
# Fuentes (verificadas el 2026-12-28):
# - CBS News, "Computer trail led to BTK suspect"; Deseret News / AP, "Disk may have led to BTK arrest" (2 de marzo de 2005);
#   Lawrence Journal-World / AP, "Computer disk, DNA and messages helped lead police to BTK suspect" (4 de marzo de 2005):
#   el 16 de febrero de 2005 una televisora de Wichita recibe un disquete morado; los metadatos de un documento borrado apuntan
#   a Christ Lutheran Church y a un usuario "Dennis"; el pastor confirma que Dennis Rader presidía el consejo de la iglesia.
#   (Las fuentes no coinciden en qué televisora fue: el guion dice "una televisora de Wichita".)
# - ABA Journal, "How the cops caught BTK"; Oxygen / Refinery29: Rader preguntó a la policía si un disquete podía rastrearse y
#   pidió la respuesta en un anuncio del periódico; la policía publicó "Rex, it will be OK".
# - Office of Justice Programs (NCJRS), "Bind, Torture, Kill: The BTK Investigation"; NPR (12 de diciembre de 2007), "Police use DNA
#   to track suspects through family": con una orden judicial obtuvieron una muestra médica de un familiar directo (una hija) y el
#   ADN mostró parentesco con el hallado en el caso de 1986. (Las fuentes no coinciden en cómo se obtuvo: el guion solo dice
#   "con una orden judicial, una muestra médica de un familiar directo".)
# - The Wichita Eagle (enero de 2004): "BTK case unsolved, 30 years later"; en marzo de 2004 el periódico recibe una carta que se
#   atribuye un asesinato de 1986 que nunca se había relacionado con BTK, con pruebas que solo el autor podía tener.
# - Fox News / AP: detenido el 25 de febrero de 2005; el jefe de policía anuncia "BTK is arrested" el 26 de febrero.
# - NPR, NBC, CBC, CBS (18 y 19 de agosto de 2005): se declaró culpable de 10 asesinatos (1974-1991) en junio de 2005; el juez
#   Gregory Waller lo condenó el 18 de agosto de 2005 a 10 cadenas perpetuas consecutivas, mínimo 175 años sin libertad
#   condicional; no había pena de muerte en Kansas cuando cometió los crímenes. Sigue preso en El Dorado (Kansas).
# - History.com / Biography: carta de octubre de 1974 escondida en un libro de la biblioteca pública (ya firmaba como BTK) y
#   carta de 1978 a una televisora.
# - Huella genética de ADN: Alec Jeffreys, 1984. CODIS (base nacional de ADN del FBI): 13 marcadores en 2005.
# Reglas: sin detalles de los crímenes ni nombres de las víctimas (había menores); protagonista: la investigación.
SUBS = True
PAD = 1.2
ESCENAS = [
 ("s01", "Dieciséis de febrero de dos mil cinco. Wichita, Kansas. A una televisora de la ciudad llega un sobre acolchado. Dentro hay un mensaje… y un disquete de computadora, de color morado."),
 ("s02", "Quien lo manda lleva treinta y un años burlándose de la policía. Se hace llamar BTK. Y está convencido de que ese disquete es imposible de rastrear. En nueve días, ese pedacito de plástico lo va a delatar."),
 ("s03", "Quédate hasta el final, porque la pista que lo hundió no la encontraron los detectives: se la dio él mismo, después de hacerle a la policía una pregunta muy concreta. Y la respuesta que le dieron fue una trampa."),
 ("s04", "Esta es la historia real de cómo atraparon a BTK. Y de las dos piezas de ciencia que lo lograron: los metadatos de un archivo, y el ADN de su propia familia."),
 ("s05", "Antes de empezar, algo importante. Aquí no vamos a contar los detalles de los crímenes. Detrás de este caso hay diez víctimas y sus familias, y merecen respeto. Lo que vamos a contar es la investigación."),
 ("s06", "Entre mil novecientos setenta y cuatro y mil novecientos noventa y uno, diez personas fueron asesinadas en Wichita y sus alrededores. Entre ellas, niños. Durante años, la ciudad vivió con miedo."),
 ("s07", "El asesino no solo se escondía: quería atención. En octubre de mil novecientos setenta y cuatro dejó una carta escondida dentro de un libro de la biblioteca pública, y en ella se puso un nombre: BTK. En mil novecientos setenta y ocho mandó otra carta, esta vez a una televisora."),
 ("s08", "¿Por qué no lo atraparon entonces? Porque en los años setenta la policía no tenía las herramientas de hoy. No existían las pruebas de ADN: la huella genética se descubrió en Inglaterra en mil novecientos ochenta y cuatro."),
 ("s09", "Y las huellas dactilares se guardaban en tarjetas de papel, y se comparaban a mano. Sin el nombre de un sospechoso, buscar una huella entre miles de tarjetas era casi imposible."),
 ("s10", "Pero los investigadores hicieron algo que, años después, sería decisivo: guardaron muestras biológicas de algunos casos. Nadie sabía todavía qué se podría hacer con ellas."),
 ("s11", "Después de mil novecientos noventa y uno, BTK desapareció. No hubo más cartas. El caso se enfrió. Muchos pensaron que había muerto, que estaba preso por otra cosa, o que se había ido para siempre."),
 ("s12", "En enero de dos mil cuatro, el periódico de Wichita publicó un artículo por los treinta años del primer crimen: el caso de BTK, sin resolver, treinta años después."),
 ("s13", "Dos meses más tarde, en marzo de dos mil cuatro, llegó una carta al mismo periódico. El remitente se atribuía un asesinato de mil novecientos ochenta y seis que nunca se había relacionado con BTK. Y mandaba pruebas que solo el autor podía tener."),
 ("s14", "BTK había vuelto. Y esta vez no paró de escribir. Durante los meses siguientes mandó mensajes, paquetes y acertijos a medios de comunicación y a la policía, y los dejó en lugares públicos de la ciudad."),
 ("s15", "Para los investigadores, cada mensaje era peligroso, pero también una oportunidad. Su estrategia fue mantenerlo hablando. Mientras más escribiera, más errores podía cometer."),
 ("s16", "Y entonces cometió el error de su vida. En uno de sus mensajes le hizo a la policía una pregunta: si mandaba su información en un disquete, ¿se podría rastrear hasta su computadora? Quería la respuesta en un anuncio del periódico."),
 ("s17", "La policía publicó el anuncio en los clasificados. Decía: Rex, todo estará bien. Era la señal de que podía usar el disquete sin miedo. Era mentira."),
 ("s18", "Un disquete de tres pulgadas y media guarda apenas uno coma cuatro megabytes. Menos que una sola foto de tu celular. Pero lo que importa no es cuánto guarda, sino lo que guarda sin que tú lo veas."),
 ("s19", "Cada archivo que creas lleva datos escondidos: quién lo escribió, en qué computadora, a nombre de qué organización, cuándo se modificó por última vez. Se llaman metadatos. Son como el matasellos de una carta… pero escrito por dentro."),
 ("s20", "Los expertos en informática forense revisaron el disquete. Encontraron rastros de un documento que había sido borrado. Y en sus metadatos aparecían dos cosas: el nombre de una iglesia, Christ Lutheran Church… y un usuario llamado Dennis."),
 ("s21", "Antes de seguir, una pregunta para ti: ¿alguna vez revisaste los datos escondidos de tus fotos o documentos? Cuéntamelo en los comentarios. Al final del video te digo cómo verlos."),
 ("s22", "Los investigadores buscaron la iglesia en internet. Estaba en Park City, una pequeña ciudad pegada a Wichita. En su página aparecía el presidente del consejo de la iglesia: Dennis Rader."),
 ("s23", "Dennis Rader tenía cincuenta y nueve años. Estaba casado, tenía dos hijos, había servido en la Fuerza Aérea, había sido líder de los Boy Scouts y trabajaba para el ayuntamiento de Park City vigilando que los vecinos cumplieran las normas. Nadie sospechaba de él."),
 ("s24", "Pero un nombre en un archivo no es una prueba. Un buen abogado diría que cualquiera pudo usar esa computadora. La policía necesitaba algo que no se pudiera discutir: ADN."),
 ("s25", "Tu ADN es único. Y la mitad de tu ADN se la das a cada uno de tus hijos. Por eso, comparando ciertos marcadores, un laboratorio puede saber si dos personas son padre e hijo, aunque no tenga la muestra del padre."),
 ("s26", "Con una orden judicial, los investigadores consiguieron una muestra médica de un familiar directo de Rader. El laboratorio la comparó con el ADN guardado del caso de mil novecientos ochenta y seis. Resultado: parentesco directo."),
 ("s27", "Veinticinco de febrero de dos mil cinco. Nueve días después de que llegara el disquete, la policía detuvo a Dennis Rader cerca de su casa, en Park City. Al día siguiente, el jefe de policía de Wichita lo anunció: BTK ha sido detenido."),
 ("s28", "Con el sospechoso en custodia, ya se pudo tomar su propia muestra de ADN. Coincidía. Y Rader terminó confesando."),
 ("s29", "En junio de dos mil cinco se declaró culpable de los diez asesinatos. El dieciocho de agosto, el juez lo condenó a diez cadenas perpetuas consecutivas: un mínimo de ciento setenta y cinco años en prisión. No pudo recibir pena de muerte, porque Kansas no la tenía cuando él cometió los crímenes."),
 ("s30", "En la audiencia, los familiares de las víctimas hablaron frente a él. Para ellos, la condena llegó después de décadas de espera. Rader sigue en prisión en El Dorado, Kansas."),
 ("s31", "Esta es la paradoja del caso. Un hombre que esquivó a la policía durante treinta y un años no cayó por un descuido en sus crímenes, sino por su necesidad de atención… y por un archivo borrado de uno coma cuatro megabytes."),
 ("s32", "Y la otra mitad de la historia: esas muestras que alguien guardó en los años ochenta, sin saber para qué servirían, fueron las que cerraron el caso. La ciencia llegó tarde, pero llegó."),
 ("s33", "Volvamos a aquel sobre del dieciséis de febrero. BTK estaba convencido de que un disquete no deja huellas. Se equivocaba: dejó su nombre, y el de su iglesia, escritos por dentro."),
 ("s34", "Y esto te afecta a ti. Las fotos de tu celular guardan la fecha, el modelo del teléfono y, muchas veces, el lugar exacto donde las tomaste. Los documentos guardan el nombre de quien los escribió."),
 ("s35", "Cómo verlos: en una computadora con Windows, clic derecho sobre el archivo, Propiedades, pestaña Detalles. Ahí mismo puedes quitar la información personal. En el celular, revisa los permisos de ubicación de la cámara."),
 ("s36", "Ahora te pregunto: ¿la policía hizo bien en mentirle con ese anuncio del periódico para atraparlo? ¿O debería haber límites, incluso con alguien así? Escríbelo en los comentarios, y dime de qué país eres."),
 ("s37", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que crea que borrar un archivo lo borra todo. Nos vemos en la próxima historia."),
]
