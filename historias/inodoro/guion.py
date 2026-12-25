# -*- coding: utf-8 -*-
# "Cómo funciona un inodoro: el sifón que funciona sin ninguna pieza móvil"
# Fuentes:
# - RAE, "inodoro": del latín inodōrus, 'que no tiene olor'.
# - Física del sifón (taza sifónica): el agua del tanque entra de golpe, el nivel de la taza supera el punto más alto del
#   sifón (la "presa"), la bajada se llena por completo y la columna que cae arrastra el resto hasta que entra aire (el gorgoteo).
#   Los inodoros "de arrastre" (washdown) empujan con el chorro sin cebar un sifón.
# - Sello de agua: el agua que queda en la curva bloquea los gases del drenaje.
# - The National Archives (Reino Unido), "Toilet design": Alexander Cumming, relojero escocés, primera patente británica de un
#   inodoro con descarga (1775), centrada en el tubo en forma de S. Lemuel Prosser, segunda patente (1777).
# - Sir John Harington (ahijado de Isabel I): retrete con descarga descrito en "The Metamorphosis of Ajax" (1596).
# - Snopes / History.com: Thomas Crapper fue un plomero de Londres que fabricó e instaló inodoros en el siglo XIX; no lo inventó.
# - EPA WaterSense: los inodoros son la mayor fuente de uso de agua dentro de casa, casi el 30 %; la Ley de Política Energética
#   de 1992 (EE. UU.) fijó 1,6 galones (~6 litros) por descarga; los modelos WaterSense, 1,28 galones (~4,8 litros);
#   inodoros antiguos: de 3,5 a 7 galones (~13 a 26 litros).
# - Doble descarga: Caroma (Australia), diseño de 1980 con 11 y 5,5 litros; ingeniero Bruce Thompson.
# - CU Boulder (Crimaldi y otros, Scientific Reports, diciembre de 2022): con láseres verdes vieron que un inodoro público sin
#   tapa lanza partículas a unos 2 m/s que suben 1,5 m en 8 s; no midieron si eran infecciosas; bajar la tapa ayuda pero no
#   lo elimina del todo.
# - Thames Water (2017): "fatberg" de Whitechapel, Londres, unas 130 toneladas y unos 250 metros, por grasa y toallitas.
# - Coriolis: demasiado débil a la escala de una taza; el giro lo deciden los chorros del borde.
# - OMS/UNICEF (JMP 2023): unos 3.500 millones de personas sin saneamiento gestionado de forma segura (2022). Día Mundial
#   del Retrete: 19 de noviembre (ONU).
SUBS = True
PAD = 1.2
ESCENAS = [
 ("s01", "Jalas la palanca. Un rugido de agua, un remolino… y en tres segundos todo desaparece. Casi todos creemos que el agua empuja todo hacia el drenaje. Pero en muchos inodoros, lo que pasa en realidad es otra cosa: el agua no empuja. Jala."),
 ("s02", "Dentro de la taza hay un tubo escondido con forma de curva, un sifón, que en el momento justo se convierte en una aspiradora de agua. Y lo más increíble es que esa pieza, la más importante de todo el inodoro, no tiene ni una sola parte que se mueva."),
 ("s03", "Quédate hasta el final, porque te voy a contar por qué deberías bajar la tapa antes de jalar… y qué significa en realidad la palabra inodoro. La respuesta está escondida en su mejor invento."),
 ("s04", "Esto es lo que pasa realmente dentro de un inodoro. Pieza por pieza, y segundo a segundo."),
 ("s05", "Un inodoro común tiene dos partes. Arriba, el tanque: una caja con varios litros de agua guardados, esperando. Abajo, la taza: la parte donde te sientas. Y entre las dos, un mecanismo tan sencillo que lleva más de cien años casi igual."),
 ("s06", "Empecemos por el tanque. Si alguna vez levantaste la tapa, viste un tubo, una cadena, un flotador y una especie de tapón de goma en el fondo. Parece un desorden. Pero cada pieza tiene un solo trabajo, y lo hace sin electricidad."),
 ("s07", "Cuando bajas la palanca, la cadena levanta ese tapón de goma. Se llama válvula de descarga, o sapito. Al abrirse, el agua del tanque cae de golpe hacia la taza. No poco a poco: toda junta, en un par de segundos. Esa velocidad es la clave de todo."),
 ("s08", "El agua no entra por un solo lugar. Sale por unos agujeritos escondidos bajo el borde de la taza, que la lanzan en diagonal para limpiar las paredes. Por eso el agua gira. Y en muchos modelos, otro chorro más fuerte sale por abajo, apuntando directo al sifón."),
 ("s09", "Y aquí está el corazón del inodoro. Detrás de la taza, escondido dentro de la porcelana, el desagüe no baja en línea recta. Primero sube, hace una curva, y después baja hacia el drenaje. Es como una letra S acostada."),
 ("s10", "Esa curva decide hasta dónde llega el agua que siempre ves en la taza. El agua sube hasta el punto más alto de la curva y, si le pones un poco más, simplemente se desborda y se va. Por eso el nivel siempre es el mismo, como un vaso lleno hasta el borde."),
 ("s11", "Pero cuando el agua del tanque entra de golpe, la taza se llena más rápido de lo que la curva alcanza a desaguar. El nivel sube, el agua pasa por encima del punto más alto… y llena por completo el tubo de bajada, sin dejar burbujas de aire."),
 ("s12", "En ese instante nace el sifón. La columna de agua que cae por el tubo tira del agua que viene detrás, como cuando pasas gasolina de un tanque a otro con una manguera. La taza se vacía de golpe, con todo lo que tiene adentro."),
 ("s13", "Y el sifón no para hasta que la taza queda casi vacía y entra aire por la curva. Ese es el famoso gorgoteo del final, ese sonido de glu glu: es el aire rompiendo el sifón. Ahí termina todo. Sin motores, sin bombas, solo con agua, gravedad y una curva."),
 ("s14", "Ojo: no todos los inodoros funcionan igual. Algunos, llamados de arrastre, no forman un sifón: simplemente empujan todo con la fuerza del chorro. Por eso hacen más ruido de cascada y menos de succión. Pero la curva escondida, esa sí la tienen todos."),
 ("s15", "Ahora, el tanque se quedó vacío. El tapón de goma, que flotaba mientras había agua, vuelve a caer por su propio peso y tapa el agujero. Y entonces empieza la segunda parte del trabajo, la que casi nadie nota: el rellenado."),
 ("s16", "En un costado hay una válvula conectada a la tubería de tu casa, con un flotador. Cuando el agua baja, el flotador baja y la válvula se abre. Cuando el agua sube, el flotador sube con ella… y al llegar a la altura justa, cierra el paso. Es el mismo truco que usan los bebederos de los animales."),
 ("s17", "Mientras se rellena el tanque, un tubito delgado manda un poco de agua directamente a la taza. No es un desperdicio: sirve para volver a llenar la curva escondida. Porque esa agua que queda en el fondo tiene un trabajo muy importante."),
 ("s18", "Y por si algo falla, en el centro del tanque hay un tubo abierto por arriba: el rebosadero. Si la válvula no cierra, el agua sobrante cae por ahí hacia la taza, en lugar de desbordarse por el piso del baño."),
 ("s19", "Antes de seguir, cuéntame en los comentarios: ¿alguna vez abriste el tanque de tu inodoro para arreglarlo tú mismo? ¿Funcionó, o terminó peor? Te leo."),
 ("s20", "Volvamos a esa agua que siempre está en el fondo. Al otro lado de la curva están los drenajes, llenos de gases con muy mal olor. Esa pequeña cantidad de agua es un tapón líquido: deja pasar todo hacia abajo, pero no deja que el olor suba a tu casa."),
 ("s21", "Por eso, si un baño no se usa en mucho tiempo, empieza a oler mal: el agua de la curva se evapora y el tapón desaparece. Y por eso los lavabos y las regaderas también tienen una curva igual debajo. Es el mismo invento, en todas partes."),
 ("s22", "Y ese invento tiene fecha. En mil quinientos noventa y seis, Sir John Harington, ahijado de la reina Isabel primera de Inglaterra, describió en un libro un retrete con descarga de agua. Funcionaba, pero tenía un problema enorme: el olor subía directo por el tubo."),
 ("s23", "La solución llegó casi doscientos años después. En mil setecientos setenta y cinco, un relojero escocés, Alexander Cumming, obtuvo la primera patente británica de un inodoro con descarga. Su gran idea fue doblar el tubo en forma de S, para que siempre quedara agua atrapada. Había nacido el sello de agua."),
 ("s24", "¿Y Thomas Crapper? Seguro escuchaste que él inventó el inodoro. No es así. Fue un plomero de Londres que, en el siglo diecinueve, fabricaba, vendía e instalaba inodoros y mejoró algunas piezas. Fue famoso, pero no fue el inventor."),
 ("s25", "Hablemos de agua. Según la Agencia de Protección Ambiental de Estados Unidos, el inodoro es lo que más agua gasta dentro de una casa: casi el treinta por ciento. Más que la regadera, más que la lavadora."),
 ("s26", "Los inodoros antiguos usaban entre trece y veintiséis litros en cada descarga. Desde mil novecientos noventa y dos, una ley en Estados Unidos los limitó a unos seis litros. Y los modelos ahorradores de hoy usan menos de cinco. El mismo trabajo, con hasta cinco veces menos agua que los más viejos."),
 ("s27", "¿Cómo se logra limpiar con tan poca agua? Con mejor diseño: chorros más precisos, curvas más lisas y tazas con formas estudiadas para que el sifón arranque con menos agua. La física es la misma. Lo que cambió es la puntería."),
 ("s28", "Y luego están los inodoros de dos botones. Ese diseño salió de Australia: la empresa Caroma lo desarrolló en mil novecientos ochenta, con una descarga de once litros y otra de cinco y medio. Un botón para lo poco, otro para lo mucho. Hoy está en baños de todo el mundo."),
 ("s29", "Ahora, el error más común. Si escuchas que tu tanque se rellena solo, sin que nadie lo use, el tapón de goma no está cerrando bien y el agua se escapa a la taza todo el día, sin que lo notes. Es una de las fugas más comunes de una casa."),
 ("s30", "Hay una prueba muy fácil: pon unas gotas de colorante de comida en el tanque y espera unos quince minutos sin jalar. Si el color aparece en la taza, tienes una fuga. Muchas veces se arregla cambiando ese tapón, una pieza barata."),
 ("s31", "Y el otro error: tirar toallitas húmedas al inodoro, aunque digan desechables. El sifón se las lleva, pero en el drenaje no se deshacen como el papel. En dos mil diecisiete, en Londres, encontraron en una alcantarilla una masa de grasa y toallitas de unas ciento treinta toneladas y unos doscientos cincuenta metros de largo."),
 ("s32", "¿Y el remolino? Mucha gente cree que gira hacia un lado en el norte del planeta y hacia el otro en el sur, por la rotación de la Tierra. Es un mito. Esa fuerza es demasiado débil para algo tan pequeño. El giro lo deciden los chorros del borde, según cómo se fabricó la taza."),
 ("s33", "Y aquí va lo que te prometí al principio. En dos mil veintidós, científicos de la Universidad de Colorado iluminaron con láseres verdes un inodoro público sin tapa al jalar. Vieron una nube de gotitas invisibles que salía disparada y subía un metro y medio en unos ocho segundos."),
 ("s34", "No midieron si esas gotitas tenían microbios, así que no hay que asustarse. Pero los propios investigadores dicen que bajar la tapa ayuda a frenar esa nube, aunque no la elimina del todo. Así que la próxima vez: primero la tapa, después la palanca."),
 ("s35", "Y la palabra. Inodoro viene del latín inodorus, que significa sin olor. No le pusieron el nombre por el agua, ni por la porcelana, ni por la palanca. Se lo pusieron por esa curva con agua que bloquea el olor de los drenajes. El nombre es el invento."),
 ("s36", "Y aunque nos parezca lo más normal del mundo, según la Organización Mundial de la Salud y UNICEF, unos tres mil quinientos millones de personas todavía no tienen un saneamiento seguro. Por eso la ONU dedica un día, el diecinueve de noviembre, al retrete."),
 ("s37", "Así que la próxima vez que jales la palanca, piensa en lo que pasa: un tapón que se levanta, una cascada calculada, una curva que se llena, un sifón que nace y muere en tres segundos, y un tapón de agua que vuelve a cuidar tu casa. Todo sin una sola pieza móvil en el corazón."),
 ("s38", "Y ahora te pregunto algo que divide a media Latinoamérica: en tu casa, ¿el papel higiénico va al inodoro… o al bote de basura? Escribe inodoro o bote en los comentarios, y dime de qué país eres."),
 ("s39", "Si te gustó este video, dale like, suscríbete, y compártelo con alguien que nunca se ha preguntado qué pasa cuando jala la palanca. Nos vemos en el próximo video."),
]
