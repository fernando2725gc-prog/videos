# -*- coding: utf-8 -*-
# "Steven Callahan: 76 días a la deriva en el Atlántico" (1982). Historia real.
# Fuentes: Wikipedia, "Steven Callahan" y "Adrift: Seventy-six Days Lost at Sea" (nació el 6/2/1952; Napoleon Solo, velero de 6,5 m
#   diseñado y construido por él; Mini Transat de 1981 desde Penzance hacia Antigua, el mal tiempo hundió varios barcos y dañó el suyo,
#   abandonó en La Coruña; zarpó de El Hierro, Canarias, el 29/1/1982 rumbo a Antigua; hundido unos siete días después, él cree que por
#   el choque de una ballena; balsa Avon para seis personas, ~1,8 m; fusil de pesca corto, bengalas, linterna, 3 destiladores solares
#   (abrió uno para entender cómo funcionaba); poco más de una pinta de agua al día; dorados, peces ballesta, peces voladores, percebes,
#   aves; vio nueve barcos; ~1.800 millas náuticas (3.300 km); luces de Marie-Galante la víspera del 20/4/1982, pescadores atraídos por
#   las aves sobre la balsa al día siguiente, día 76; perdió un tercio de su peso; libro de 1986, más de 36 semanas en la lista del NYT;
#   asesor de Ang Lee en "Life of Pi", fabricó señuelos y herramientas).
# Cruising World, "Adrift: 40 Years Later" (2021): noche del 4/2/1982; ballena o tiburón grande; leucemia mieloide aguda en 2012 y
#   trasplante de células madre ese año. Yankee Magazine, "Lost at Sea!" (extracto del libro): un dorado perforó el tubo inferior el
#   19 de marzo y lo selló el 28 de marzo; tres pescadores. Sports Illustrated (1986) y otras reseñas: sextante de lápices; un dorado
#   rompió la punta del fusil y abrió el agujero hacia el día 43; una ola separó la balsa del barco.
ESCENAS = [
 ("s01", "La noche del cuatro de febrero de mil novecientos ochenta y dos, en medio del océano Atlántico, un velero de seis metros y medio navega solo. Adentro duerme un hombre. De pronto, un golpe brutal sacude el casco. Algo enorme acaba de chocar contra el barco. Y el agua empieza a entrar."),
 ("s02", "Ese hombre se llama Steven Callahan. Tiene veintinueve años, y en menos de una hora va a perder su barco. Lo que viene después son setenta y seis días a la deriva, en una balsa inflable de menos de dos metros, sin motor, sin vela, y sin que nadie en el mundo sepa dónde está."),
 ("s03", "Quédate hasta el final, porque lo que salvó a Steven no fue un barco de rescate ni un avión. Fue algo que nadie esperaba… y que lo estuvo acompañando, debajo de la balsa, todo el tiempo."),
 ("s04", "Esta es la historia real de Steven Callahan, el hombre que sobrevivió setenta y seis días perdido en el Atlántico, con medio litro de agua al día. Y que después lo contó en un libro que pasó más de treinta y seis semanas en la lista de los más vendidos del New York Times."),
 ("s05", "Steven nació en Estados Unidos en mil novecientos cincuenta y dos. Era navegante y diseñador de barcos. Su gran proyecto fue el Napoleon Solo: un velero de seis metros y medio que él mismo diseñó y construyó con sus manos, pensado para cruzar el océano con una sola persona a bordo."),
 ("s06", "En mil novecientos ochenta y uno se inscribió en la Mini Transat, una regata en solitario para barcos pequeños. La salida era en Penzance, en el sur de Inglaterra, y la meta, la isla de Antigua, en el Caribe. Son barcos de seis metros y medio como máximo, y cada navegante va solo, sin ayuda de nadie. Era su gran oportunidad."),
 ("s07", "Pero rumbo a España, la flota se encontró con un temporal. Varios barcos de la regata se hundieron. El Napoleon Solo resistió, aunque con daños, y Steven tuvo que abandonar la carrera en el puerto de La Coruña."),
 ("s08", "No se rindió. Reparó el barco y siguió por su cuenta hacia el sur, hasta las islas Canarias. El veintinueve de enero de mil novecientos ochenta y dos zarpó de la isla de El Hierro, solo, rumbo al Caribe. Por delante tenía el Atlántico entero."),
 ("s09", "Los primeros días fueron tranquilos. Steven navegaba, cocinaba, dormía a ratos, como hacen los navegantes en solitario. El barco avanzaba hacia el oeste, empujado por los vientos alisios."),
 ("s10", "Hasta la séptima noche. Steven estaba abajo, descansando, cuando escuchó un estruendo y sintió el golpe en el casco. Nunca supo con certeza qué fue. Él cree que una ballena chocó contra el barco."),
 ("s11", "El agua empezó a entrar muy rápido. Un barco tan pequeño, con el casco roto, no iba a durar mucho. Steven lo entendió enseguida: tenía que abandonar el Napoleon Solo."),
 ("s12", "Lanzó al agua su balsa salvavidas: una balsa inflable para seis personas, de apenas un metro ochenta de ancho. Antes de soltarse del barco que se hundía, logró sacar su bolsa de emergencia."),
 ("s13", "Entonces llegó una ola enorme. Separó la balsa del barco, y Steven vio cómo el Napoleon Solo se perdía en la oscuridad. Estaba solo, en una balsa de goma, en medio del Atlántico."),
 ("s14", "Al amanecer revisó lo que tenía: un fusil de pesca submarina corto, bengalas, una linterna, un poco de agua y de comida… y tres destiladores solares, unos globos de plástico que convierten el agua de mar en agua para beber."),
 ("s15", "Funcionan así: el sol calienta el agua salada dentro del globo, el agua se evapora, y el vapor se condensa en el plástico, ya sin sal. Gota a gota, se junta en una bolsita. Entre los destiladores y la lluvia, Steven conseguía apenas medio litro de agua al día."),
 ("s16", "Pero no todos funcionaban bien. Uno de ellos era tan extraño que Steven tuvo que abrirlo y desarmarlo para entender cómo funcionaba. Lo sacrificó para aprender a cuidar los otros."),
 ("s17", "Pocos días después del naufragio, el seis de febrero, Steven cumplió treinta años. Lo pasó solo, flotando en una balsa de goma en medio del océano."),
 ("s18", "Steven era navegante, y sabía algo importante: en esa parte del Atlántico, las corrientes y los vientos alisios empujan hacia el oeste, hacia el Caribe. Si aguantaba lo suficiente, la balsa llegaría sola. La pregunta era cuánto tiempo: semanas, o meses."),
 ("s19", "No era una idea nueva. Es la misma ruta que siguió Cristóbal Colón en mil cuatrocientos noventa y dos: salió de las islas Canarias y dejó que los vientos alisios lo llevaran hasta el Caribe. Casi quinientos años después, Steven intentaba lo mismo… pero en una balsa de goma."),
 ("s20", "Para saber dónde estaba, fabricó un sextante con lápices. Con él medía la altura de la estrella Polar sobre el horizonte y calculaba su latitud. Así podía estimar, más o menos, cuánto había avanzado."),
 ("s21", "El truco es sencillo y muy antiguo: en el hemisferio norte, la altura de la estrella Polar sobre el horizonte es casi igual a tu latitud. Si la ves a veinte grados, estás más o menos a veinte grados al norte del ecuador. Así, cada noche despejada, Steven sabía si se acercaba a la latitud del Caribe."),
 ("s22", "Al principio casi no tenía qué comer. Pero pronto apareció algo inesperado: peces. Debajo de la balsa se juntaron dorados, peces ballesta y peces voladores. La balsa se había convertido en un pequeño arrecife flotante."),
 ("s23", "Con su fusil empezó a cazar dorados. No era fácil: son peces grandes y muy fuertes, que se retuercen con violencia. Una y otra vez el fusil se rompía, y Steven lo volvía a atar con lo que tenía."),
 ("s24", "Comía el pescado crudo. Lo que sobraba lo cortaba en tiras y lo colgaba al sol para secarlo, como una pequeña despensa. También comía percebes que crecían bajo la balsa, y alguna ave marina que lograba atrapar."),
 ("s25", "Y un día, un barco. Steven encendió una bengala, agitó los brazos, gritó. El barco siguió de largo. No lo vio. Y no fue el único: durante su deriva, Steven vio pasar nueve barcos. Ninguno se detuvo."),
 ("s26", "Cada barco era una esperanza, y después, una decepción. Pero Steven no cambió su rutina: revisar los destiladores, pescar, reparar, vigilar el agua. Un día detrás de otro."),
 ("s27", "Mientras tanto, su cuerpo se iba gastando. El agua salada le abría llagas en la piel, y los músculos se le encogían por pasar todo el día sentado o acostado. Y por debajo, de vez en cuando, algún tiburón golpeaba la balsa."),
 ("s28", "Pero lo peor llegó en marzo, hacia el día cuarenta y tres. Un dorado que acababa de arponear se revolvió, rompió la punta del fusil… y abrió un agujero en el tubo de abajo de la balsa. La balsa empezó a perder aire."),
 ("s29", "Durante nueve días, Steven luchó por salvarla. Probó parches, tapones, cuerdas, y una y otra vez tenía que volver a inflarla. Estaba agotado. Hasta que el veintiocho de marzo, por fin, logró sellar el agujero."),
 ("s30", "Pasaron las semanas. La balsa avanzaba hacia el oeste, en promedio unos cuarenta kilómetros al día. Lento… pero avanzaba."),
 ("s31", "A mediados de abril, Steven llevaba más de dos meses en la balsa. Había perdido un tercio de su peso. Y cada noche miraba el horizonte."),
 ("s32", "La noche del veinte de abril, por fin, vio algo: luces. Eran las luces de la isla de Marie-Galante, cerca de Guadalupe, en el Caribe. Había llegado al otro lado del océano."),
 ("s33", "A la mañana siguiente, tres pescadores salieron al mar. No buscaban a nadie. Vieron un grupo de aves volando en círculos sobre un punto del agua, y pensaron que ahí abajo habría peces. Tenían razón. Debajo estaban los dorados… y encima, Steven."),
 ("s34", "Eso fue lo que lo salvó. Los mismos peces que lo alimentaron durante todo el viaje atrajeron a las aves. Y las aves atrajeron a los pescadores. Era el día setenta y seis."),
 ("s35", "Steven había recorrido unos tres mil trescientos kilómetros a la deriva. Con poco más de medio litro de agua al día. Y había visto pasar nueve barcos que no lo vieron."),
 ("s36", "Se recuperó, y en mil novecientos ochenta y seis publicó su historia en un libro titulado Adrift, a la deriva. Pasó más de treinta y seis semanas en la lista de los más vendidos del New York Times."),
 ("s37", "Años después, el director Ang Lee lo llamó para la película Life of Pi, la historia de un joven perdido en un bote con un tigre. Steven lo asesoró sobre cómo se vive en una balsa, e incluso fabricó herramientas y señuelos para el rodaje."),
 ("s38", "Y en dos mil doce, ya lejos del mar, le diagnosticaron leucemia. Ese mismo año recibió un trasplante de células madre. Y, otra vez, salió adelante."),
 ("s39", "Steven no sobrevivió por tener suerte ni por ser el más fuerte. Sobrevivió porque convirtió cada día en una lista de tareas: agua, comida, reparar, vigilar. Un día a la vez. Setenta y seis veces."),
 ("s40", "Aquella noche de febrero, cuando el agua entró en el Napoleon Solo, Steven tenía una balsa de goma, un fusil de pesca y tres globos de plástico. Con eso, cruzó el Atlántico."),
 ("s41", "Y ahora te pregunto a ti. Si fueras Steven y vieras un dorado enorme junto a la balsa… escribe A si lo arponearías aunque pudiera romper la balsa, o B si aguantarías el hambre. Te leo en los comentarios."),
 ("s42", "Si te gustó esta historia, dale like, suscríbete, y compártela con alguien que nunca se rinde. Nos vemos en la próxima historia."),
]
