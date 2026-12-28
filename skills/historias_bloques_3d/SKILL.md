# Historias Bloques 3D Virales — adaptasi untuk Kings

Sumber: zip `Skill historias bloques 3D virales v2.0` dari MediaFire yang diberikan Kings 28 Des 2026, sha256 `6ec9f049dec69e7d21b8a979de84a15849fb981c2032d983a8ca6bbc395be2ec`. Isi paket hanya tiga berkas Markdown (panduan Spanyol di bawah, `COMO-USARLA.md`, `ANALISIS-video-de-referencia.md`), tanpa kode, tanpa lisensi terpisah di dalam zip.

Aturan Kings yang mengikat di atas isi paket:
- Bahasa bawaan Indonesia yang baik dan benar, bukan Spanyol, kecuali Kings meminta bahasa lain. Atajo `BLOQUES3D: [tema]` dan `BLOQUES3D ideas` tetap berlaku.
- Gaya suara patokan semua konten Kings: cepat, semangat, daging sejak detik pertama; suara narasi perempuan bawaan Gadis ekspresif.
- Judul, deskripsi, tag, thumbnail semuanya hook kuat; target tetap menonton minimal 60%.
- Uji gerak 5 detik wajib disetujui Kings sebelum video penuh, persis seperti aturan paket. Dilarang menyerahkan 2.5D karton/parallax sebagai 3D asli; bila 3D asli tidak bisa di sesi ini, katakan jujur di depan dan tawarkan paket produksi.
- Upload pertama private kecuali Kings memerintahkan publik/jadwal; penanda AI diurus Kings sendiri, jangan disentuh.
- Layanan berbayar wajib izin Kings.
- **Render hanya yang masuk kamera** (keputusan Kings, 28 Des 2026): di Blender, objek mesh di luar frustum kamera disembunyikan dari render per frame (frustum culling dengan margin aman untuk bayangan tepi layar; lampu/kamera tidak pernah disembunyikan), simplify subdivisi/partikel render dimatikan, persistent data aktif, resolusi efisien 720×1280, render border/crop bila hanya sebagian frame yang perlu dirender ulang. Implementasi siap pakai di `~/workspace/aset-bersama/bloques-3d/scene.py` (`CAMERA_CULLING=0 SIMPLIFY=0` untuk mematikan, `RENDER_BORDER="minx,miny,maxx,maxy"` untuk border). Teruji 28 Des 2026: hasil piksel identik, 24 frame 9,062 → 8,647 detik pada adegan contoh ringkas; adegan besar hematnya lebih besar. Jangan menurunkan margin culling tanpa memeriksa beda piksel, karena bayangan dari objek luar kamera bisa hilang.

---

# SKILL: Historias virales con personajes de bloques 3D — versión 2.0

> **Versión 2.0:** actualizada con las lecciones reales de la primera producción («El hombre extraño que sale en la foto familiar», video final aprobado de 30,17 s). Cambios clave: producción solo en 3D real (prohibido el 2.5D tipo cartón, error ya cometido y rechazado), el video de referencia también manda en los personajes, prueba de 5 segundos con aprobación antes del video completo, duración flexible (30 a 40 s si se pide corto), voz al frente con efectos muy por debajo, resolución declarada con honestidad y control de calidad fotograma a fotograma. Lee la sección «Errores ya cometidos: no repetir» antes de producir.

## Qué es esta skill

Crea historias verticales cortas, emotivas y con giro final, protagonizadas por personajes de bloques como los del video de referencia 3D: cuerpos rectangulares, cabezas grandes, brazos y piernas simples, rostros expresivos tipo calcomanía y escenarios 3D limpios y saturados.

La fórmula no es «contar un cuento». Es esta:

> **Una regla imposible del pueblo o del mundo + tres ejemplos que prueban que la regla nunca falla + el turno del protagonista + la identidad inesperada de la persona clave + una obsesión o reacción en montaje + un final irónico, tierno o inquietante que reutiliza una palabra del principio.**

Ejemplo de estructura, sin copiar ninguna historia existente: al cumplir cierta edad, cada persona ve en una visión holográfica a quien algún día le salvará la vida. La madre, el padre y la abuela ya comprobaron que funciona. Cuando le toca al protagonista, la visión no muestra a un héroe: muestra a la última persona que él esperaba.

El video de referencia que envíe la persona manda en dos cosas: el lenguaje audiovisual **y los personajes**. Proporciones, rostros, ropa y ambiente deben parecerse a los de la referencia: es lo que la persona espera ver. Crea la historia, los nombres y las situaciones nuevas, y no copies fotogramas, audio, marcas ni logotipos, pero no inventes un reparto distinto si la referencia ya trae uno reconocible.

## Cómo usarla: lo único que debe hacer la persona

Quien reciba esta skill solo tiene que enviarla o pegarla completa a Muse y escribir una de estas dos cosas:

1. **«Usa esta skill. Mi tema es: [tema]»**
2. **«Usa esta skill y dame ideas»**

También valen variantes como «hazme uno de miedo», «quiero uno romántico pero para adultos», «uno de la escuela», «uno con un contador sobre la cabeza» o «sorpréndeme».

**Atajo:** si la persona escribe **«BLOQUES3D: [tema]»**, significa exactamente lo mismo que «Usa esta skill. Mi tema es: [tema]». Y si escribe **«BLOQUES3D ideas»**, significa «Usa esta skill y dame ideas». Al ver ese atajo, Muse debe activar esta skill y empezar a trabajar sin pedir más explicaciones.

### Si la persona da un tema

- Empieza a trabajar. No hagas un cuestionario.
- Convierte el tema en una **regla imposible** si todavía no la tiene.
- Inventa lo que falte: protagonista, familia o grupo, tres ejemplos previos, persona inesperada, montaje de reacción y frase final.
- **Flujo obligatorio, sin saltos:** primero una **prueba de movimiento de 5 segundos** de la escena de la revelación, en 3D real; espera la **aprobación explícita** de la persona; solo entonces produce el video completo, reutilizando la toma y los personajes aprobados. No produzcas el video completo antes de la aprobación.
- Si la persona rechaza la prueba, reconócelo sin justificarse, **cambia de método** (no pulas el método rechazado) y rehace la prueba.
- Produce el resultado más completo que permitan las herramientas de la sesión: idealmente el MP4 final; si no es posible, un paquete de producción listo para ejecutar, sin fingir que existe un archivo que no se generó. Si la sesión no puede generar 3D real, dilo antes de producir; nunca entregues algo plano fingiendo que es 3D.

### Si la persona no da tema

- Recomienda **10 ideas** ordenadas por curiosidad, emoción, claridad visual y facilidad de producción.
- Para cada idea entrega: título provisional, regla imposible, tres ejemplos que prueban la regla, giro de identidad, final y nivel de dificultad.
- Termina preguntando cuál quiere, o si quiere que elijas tú la más fuerte.
- No produzcas un video completo sin elección si pidió solo ideas. Si dice «elige tú» o «sorpréndeme», elige la mejor y produce.

### Entrega obligatoria en todos los casos

Cada video o paquete terminado debe cerrar **siempre** con:

- **Título principal** listo para publicar.
- **Dos títulos alternativos** por si quiere probar otro gancho.
- **Descripción** lista para copiar y pegar, con gancho, una pregunta para comentarios y llamada a seguir la serie si aplica.
- **Hashtags:** entre 8 y 12, mezclando tema, formato y comunidad, sin repetir la descripción entera.
- **Texto de portada:** máximo 4 palabras.
- **Comentario fijado sugerido:** una pregunta fácil de responder.

Nunca entregues solo el video sin título, descripción y hashtags. Nunca entregues solo título y hashtags sin historia, guión o paquete.

## Resultado que debes crear

- Video vertical **9:16**. Se pide 1080 × 1920 a 30 fps, pero el generador puede entregar **720 × 1280 a 24 fps**: declara la resolución y los fps reales verificados con ffprobe y no reescalas fingiendo calidad.
- Duración flexible según la persona: por defecto **55 a 65 segundos** (ideal 58 a 62), pero si pide corto —por ejemplo para el primer video— haz **30 a 40 segundos** y no pases nunca del máximo pedido. Ejemplo real aprobado: 30,17 s.
- Historia interesante desde el primer segundo: gancho visual y regla en los primeros 3 segundos, sin intro.
- Sin intro, sin logo y sin outro de plataforma. El último segundo debe ser historia, no publicidad.
- Una sola regla imposible, un solo protagonista y una sola revelación importante.
- Debe entenderse sin sonido: visión o símbolo visual claro, expresiones grandes y subtítulos palabra por palabra.
- Español claro y conversacional, salvo que la persona pida otro idioma.
- MP4 H.264 con audio AAC, subtítulos quemados y, cuando sea posible, SRT separado.
- Audio cerca de **-14 LUFS integrados**, con picos verdaderos no mayores de **-1.5 dBTP**.
- Portada o fotograma clave del momento de la revelación.

## La fórmula central

Antes de escribir, resume la historia en una frase:

> «En [lugar], cuando [regla imposible], ves a [persona clave]. A [ejemplo 1], [ejemplo 2] y [ejemplo 3] ya les funcionó. Pero cuando me tocó a mí, vi a [persona inesperada], justo la que [conflicto previo]. Desde entonces [reacción obsesiva o intento de evitarlo], hasta que [final con callback].»

Si esa frase no produce la pregunta **«¿y quién le va a tocar a él?»**, cambia la regla, la persona inesperada o el conflicto.

### Las cinco piezas que no pueden faltar

1. **Regla imposible en los primeros 3 segundos.** Edad, objeto, lugar o momento exacto. Nada de contexto previo.
2. **Mecanismo visual.** Una visión holográfica, un hilo, un contador, una sombra, un espejo, una foto que cambia, un nombre en la muñeca o un objeto que aparece. Debe verse, no solo explicarse.
3. **Tres pruebas.** Tres mini-historias anteriores que demuestran que la regla funciona. Cada una termina en una consecuencia visible hoy.
4. **Giro de identidad.** La persona clave es la menos esperada: rival, vecino molesto, desconocido, la persona que se fue, quien parece no saber hacer nada, o incluso alguien que todavía no debería existir en su vida.
5. **Callback final.** Una palabra, apodo, objeto o gesto del principio regresa con otro significado. Ahí nace el comentario, el compartido y la repetición.

## Estructura obligatoria por tiempos

La tabla siguiente es para la versión larga (55 a 65 s). En la **versión corta de 30 a 40 s**, comprime sin perder piezas: gancho y regla en 0-4 s, cada una de las tres pruebas en unos 4 s, revelación hacia los 20-26 s, reacción/montaje breve y callback final. Mantén siempre revelación y callback; lo que se recorta es el aire, no la historia.

### 0 a 3 segundos: la regla

- Empieza ya en la escena ritual: cumpleaños, espejo, puerta, reloj, foto familiar, primer día de escuela o el objeto de la regla en primer plano.
- Primera frase con lugar, momento y anomalía. Patrón: «En este pueblo, cuando cumples [edad]…».
- Muestra el número, la edad o el objeto en pantalla. El espectador debe saber la regla antes de saber quién es el protagonista.

### 3 a 7 segundos: el mecanismo

- Completa la regla: qué se ve, qué significa y por qué importa.
- Muestra la visión por primera vez: figura translúcida azul o dorada flotando sobre la cabeza, con brillo, partículas y un sonido suave de aparición.
- Deja claro el riesgo: «nunca falla», «nadie puede cambiarlo» o «solo lo ves una vez».

### 7 a 28 segundos: tres pruebas que escalan

Cada prueba dura unos 6 a 8 segundos y sigue el mismo patrón para que el público aprenda el juego:

1. **Sopla / toca / mira:** la persona activa el ritual en la mesa o lugar ancla.
2. **Visión:** aparece la figura holográfica. Solo se distingue un rasgo: uniforme, bigote, gorra, cicatriz, peinado o accesorio.
3. **Salto temporal:** «Años después…» y corte al flashback.
4. **Rescate o cumplimiento:** la visión se hace real en una escena de 2 o 3 planos.
5. **Consecuencia presente:** boda, propina eterna, costumbre rara, objeto guardado o deuda emocional. Este detalle cómico o tierno es el que se recuerda.

Ordena las tres pruebas así:

- **Prueba 1, emotiva o romántica:** crea credibilidad y corazón.
- **Prueba 2, cómica y cotidiana:** baja la tensión y deja un gag repetible, como una propina, un apodo o una costumbre absurda.
- **Prueba 3, peligro o misterio:** sube el riesgo justo antes del turno del protagonista. Puede ser breve e incompleta a propósito: «eso tampoco salió como esperaban».

No expliques la regla otra vez entre pruebas. La repetición visual ya la enseña.

### 28 a 35 segundos: el turno del protagonista

- Vuelve a la escena ancla, ahora en plano general: familia o amigos alrededor, decoración, pastel u objeto ritual en el centro.
- El protagonista está emocionado, nervioso o demasiado confiado. Contrasta con lo que viene.
- Cierra los ojos, respira, sopla, toca o mira. Pausa de medio segundo. Silencio breve antes de la visión.

### 35 a 42 segundos: la revelación

- La visión aparece sobre su cabeza. Primero se ve la silueta; luego el rostro.
- Nombra a la persona inesperada con una palabra clave en rojo en el subtítulo.
- Corta a **tres ofensas o recuerdos cortos** con esa persona, de 1 a 1.5 segundos cada uno: una burla, un objeto tirado, un apodo, una puerta cerrada, una promesa rota. Lista de tres, siempre.
- El protagonista pasa de sonrisa a shock en un solo cambio de expresión.

### 42 a 47 segundos: la pregunta que lo confirma

- Alguien de la familia pregunta si vio algo, si era un héroe o quién era.
- El protagonista no puede decirlo, miente o lo dice y nadie le cree.
- Repite el significado de la regla aplicado a él: esa persona, justo esa, es la clave de su futuro.

### 47 a 58 segundos: montaje de obsesión o evitación

- Cuatro lugares conocidos, un plano por lugar, con la misma frase rítmica: en clase, en el comedor, en el autobús, en el pasillo. O en el trabajo, en el mercado, en el ascensor, en la parada.
- En cada lugar, el protagonista se coloca **detrás, al lado, enfrente o mirando hacia atrás**. La geometría cuenta la obsesión sin diálogo.
- La otra persona empieza a notarlo. Su expresión cambia de neutra a confundida.
- Sube la comedia o la tensión con cada repetición. No repitas el mismo encuadre.

### 58 a 63 segundos: callback y cierre

- La otra persona reacciona: se sonroja, sonríe, se enoja, pregunta algo o hace el gesto del principio.
- Cierra reutilizando el apodo, objeto o palabra clave con significado nuevo.
- Último plano: reacción del protagonista, mirada a cámara o la visión parpadeando otra vez. Debe invitar a comentar «¿y luego qué?» o a volver a ver el principio.
- No cierres con moraleja. Cierra con imagen.

## Guión y narración

- Escribe entre **150 y 185 palabras** para 58 a 62 segundos; para la versión corta de 30 a 40 segundos, entre **90 y 110 palabras**. Guión siempre proporcional a la duración pedida.
- Ritmo: **2.6 a 3.1 palabras por segundo** en español.
- Narración en primera persona, como si el protagonista lo contara después. Eso crea intimidad inmediata.
- Frases de **5 a 12 palabras**. Una idea por frase. Verbos concretos.
- Repite solo tres cosas: la regla, el nombre de la persona inesperada y la palabra del callback.
- Usa listas de tres: tres pruebas, tres ofensas, tres o cuatro lugares del montaje.
- Deja una pausa antes del nombre revelado y antes de la última palabra.
- Diálogo mínimo: una pregunta de la familia y, si acaso, una frase de la persona inesperada. El resto es narración.
- Nada de «¿sabías que…?», «hoy les contaré» ni «quédense hasta el final». El gancho es la regla.
- Lee el guión en voz alta. Si una frase obliga a respirar dos veces, córtala.
- Cada 7 a 10 segundos debe pasar una de estas cosas: una visión, un salto temporal, un rescate, una revelación o un gag.

### Plantilla de guión

- **Regla:** «En [lugar], cuando [momento exacto], ves a [persona clave].»
- **Riesgo:** «A todos les toca alguien. Y nunca falla.»
- **Prueba 1:** «[Familiar] vio a [rasgo]. Años después, [cumplimiento]. Hoy [consecuencia tierna].»
- **Prueba 2:** «[Familiar] vio a [rasgo]. Un día [problema cómico] y [cumplimiento]. Desde entonces [costumbre absurda].»
- **Prueba 3:** «[Familiar] vio a [rasgo]. [Peligro o misterio breve]. Eso tampoco salió como esperaban.»
- **Turno:** «Así que cuando me tocó a mí, estaba [emoción]. Toda mi familia alrededor de [objeto ritual].»
- **Ritual:** «Cerré los ojos, [acción] y esperé.»
- **Revelación:** «Y ahí estaba [nombre]. El mismo que [ofensa 1], el que [ofensa 2], el que [ofensa 3].»
- **Confirmación:** «[Familiar] me preguntó si había visto a [héroe esperado]. Pero [nombre] era quien [significado de la regla].»
- **Montaje:** «Empecé a vigilarlo por todas partes. En [lugar 1]… En [lugar 2]… En [lugar 3]…»
- **Motivo:** «Si [regla] iba a pasar, yo necesitaba saber cuándo.»
- **Callback:** «Y cuando se dio cuenta de que siempre lo estaba mirando, [reacción con la palabra clave].»

Adapta los verbos a la regla elegida: salvar, traicionar, enamorarse, heredar, desaparecer, volver, decir la verdad, abrir la puerta, entregar el objeto, etc.


## Personajes

- **La referencia manda en el reparto.** Si la persona envía un video de referencia, los personajes deben parecerse a los de ese video: proporciones de bloques, rostros tipo calcomanía, ropa y ambiente familiar. Ejemplo real aprobado en la primera producción: protagonista con **gorro verde de orejeras, camisa blanca y corbata roja**; mamá de pelo castaño largo y cárdigan verde; abuela de pelo gris, gafas y cárdigan morado.
- **El extraño o villano** usa el arquetipo inquietante de la referencia: **sombrero de copa negro y sonrisa grande de dientes afilados**, salvo que la persona pida otro. Debe reconocerse por la silueta del sombrero antes de verle la cara, y el sombrero y los dientes afilados deben leerse con claridad en el fotograma final.

- Máximo **seis personajes con nombre**: protagonista, persona inesperada, tres personas de las pruebas y un familiar que pregunte al final. Los demás son fondo.
- Cada personaje necesita **una silueta, un color dominante y un accesorio** inconfundibles: gorro verde, corbata roja, camiseta de salvavidas, camisa de cuadros, gafas y pelo blanco, sudadera negra, gorra de repartidor.
- Cuerpos de bloques: torso rectangular ancho, cabeza cúbica grande, brazos rectangulares con manos en forma de C o bloque, piernas cortas y separadas.
- Rostros simples y enormes: ojos de punto o arco, cejas, boca que cambia entre sonrisa, O de sorpresa, dientes apretados, mueca y sonrojo. La expresión se lee en miniatura o no sirve.
- Mantén idénticos ropa, colores, peinado, accesorios y proporciones en todos los planos, incluidos flashbacks. En flashbacks solo puede cambiar un detalle de edad: pelo, gafas o una prenda.
- Antes de producir, crea una **hoja de personajes**: frente, perfil, tres expresiones, paleta y accesorio de cada uno. Reutilízala en cada plano y en los siguientes videos de la serie.
- La persona inesperada debe reconocerse en la visión solo por su silueta y accesorio, antes de verle la cara.

## Dirección visual

- Escenarios 3D limpios, tipo maqueta o videojuego casual: paredes con papel tapiz simple, suelo de baldosas a cuadros, muebles grandes y pocos, colores saturados y luz cálida.
- **Escena ancla reutilizable:** una mesa larga con mantel a cuadros, pastel u objeto ritual en el centro, banderines de colores arriba y familia sentada. Volver a esta mesa es el estribillo visual de la historia.
- Cada prueba tiene su propio escenario breve: playa, boda, cocina, puerta de la casa, patio con perro, taller, mercado. Un escenario por prueba, sin construir mundos enteros.
- El montaje final reutiliza escenarios cotidianos: pasillo con casilleros de colores, aula, comedor, autobús. La repetición de lugares conocidos vende la obsesión.
- **La visión:** figura translúcida azul celeste o dorada, flotando sobre la cabeza, con brillo suave, partículas blancas y ligera transparencia. Se mueve despacio, como holograma, y desaparece en destellos.
- Partículas de polvo o nieve suave sobre toda la imagen: dan textura, unen planos de orígenes distintos y hacen que cada fotograma parezca «mágico» sin costar producción.
- Profundidad de campo ligera: protagonista nítido, fondo apenas suave. Nunca borres la acción principal.
- Una sola acción dominante por plano. Si hay pastel, visión y tres reacciones, el plano está mal encuadrado.
- Reserva el centro-bajo para el subtítulo de una palabra y deja libre la zona inferior donde la plataforma pone su interfaz.

## Cámara y montaje

- Planifica entre **28 y 38 planos** para 58 a 62 segundos.
- Duración típica por plano: **1.2 a 2.5 segundos**. La escena ancla puede respirar hasta 3 segundos; los flashbacks de ofensas, 1 segundo.
- Cámara casi siempre a la altura de los ojos del personaje o ligeramente baja, como si el espectador estuviera sentado a la mesa.
- Movimiento constante pero suave: empuje lento hacia el rostro, órbita corta de 10 a 20 grados, paneo siguiendo una mano o un objeto, leve inclinación al revelar la visión.
- Alterna: plano general de la mesa, plano medio del que sopla, primer plano de la visión, reacción facial, flashback en plano medio y detalle del objeto del gag.
- Corta sobre verbos y sonidos: soplar, aparecer, caer, golpear, abrir, mirar.
- Repite el encuadre de la mesa en cada prueba cambiando solo a la persona sentada frente al pastel. El público aprende el ritual y espera la variación.
- Sin transiciones decorativas. Corte directo y, para la visión, destello de partículas.
- El último plano debe poder conectar con el primero: misma mesa, misma mirada o mismo objeto.

## Subtítulos y texto en pantalla

- **Una palabra por golpe**, sincronizada con la voz. Es la firma del formato: obliga a seguir mirando y marca el ritmo como un metrónomo.
- Tipografía redondeada, muy gruesa, blanca con contorno negro grueso. Palabras clave en **rojo**: lugar, edad, oficio, nombre revelado, objeto del gag y palabra del callback.
- Posición: centrada, en el tercio inferior pero sobre la mesa o la acción, aproximadamente al **62-68 % de la altura**. Nunca pegada al borde inferior.
- Cada palabra entra con un pequeño golpe de escala, sin rebotes largos.
- Sin frases completas en pantalla. Si la palabra no cabe en un golpe, el guión está mal cortado.
- **Sin texto dentro del escenario:** nada de letras en banderines, letreros ni camisetas, sin logos ni marcas de agua. Error real ya cometido: una toma copió la palabra «CUMPLE» en los banderines desde la referencia y hubo que descartarla. Los subtítulos se hacen en edición, nunca dentro de la imagen generada.
- Revisa ortografía y acentos palabra por palabra: en este formato, un error se ve gigante.

## Audio

- Voz narradora joven, cercana y teatral, en primera persona. Como quien cuenta un secreto, no como locutor de anuncio.
- Pausas cortas y deliberadas: antes del nombre revelado, antes de «años después» y antes de la última palabra. El resto, sin aire.
- La voz va **al frente y perfectamente entendible** (cerca de -14 LUFS integrados). Es la prioridad absoluta de la mezcla.
- Música instrumental suave y repetitiva **muy por debajo de la voz**, con ducking automático. Referencia real aprobada: música y efectos mezclados a un ~10 % bajo la voz.
- Efectos discretos y sincronizados: destello suave al cambiar la foto o aparecer la visión, puerta, reloj, soplido de velas. **Nunca golpes que sobresalten ni efectos por encima de la narración**: si un efecto compite con una palabra, baja o fuera.
- Un sonido firma para la visión, siempre el mismo. Al tercer uso, el público ya lo espera.
- Nada de música o efectos con derechos si el video se va a publicar, salvo licencia.
- Comprueba con auriculares y con altavoz de teléfono. La voz manda.

## Estándar obligatorio de animación real

- Esta skill es la receta y el estándar. Un archivo de texto por sí solo no crea los personajes, el rig ni los escenarios: la calidad final depende de las herramientas disponibles en la sesión.
- **Prohibido** entregar una sucesión de imágenes fijas con zoom, paneo o fundidos y llamarla animación equivalente. Eso solo sirve como animatic o borrador, y debe etiquetarse como tal.
- Cada plano debe tener al menos **tres movimientos simultáneos**: cuerpo o rostro del personaje, entorno u objeto, y cámara o parallax.
- Ningún personaje principal permanece inmóvil más de 0.5 segundos: respira, parpadea, desplaza el peso, gesticula, camina, sopla, agarra, reacciona o cambia de expresión.
- La producción es con **generación de video 3D real** (o motor 3D real con volumen, luz y sombras): personajes con caras laterales visibles al girar, sombras proyectadas sobre mesa y suelo, profundidad real. **Prohibido** el código 2D/2.5D de piezas planas dibujadas con parallax, el cartón recortado y la caricatura plana como sustituto del 3D.
- Biblioteca de acciones reutilizable: sentarse, soplar, aplaudir, señalar, cruzar los brazos, caminar, correr, atragantarse, dar golpes en la espalda, mirar hacia atrás, sonrojarse, encogerse de hombros.
- La visión flota con movimiento propio: sube, gira apenas, parpadea en transparencia y suelta partículas. Nunca es una imagen pegada.
- Velas, banderines, mantel, agua, humo, ropa y objetos sueltos reaccionan al movimiento principal.
- Si se usa generación de video con IA, genera clips cortos por plano, de 2 a 4 segundos, con referencias fijas de personaje y escenario. Describe por separado acción corporal, física del entorno y movimiento de cámara.
- Descarta clips donde cambie la cara, la ropa o el accesorio, se deformen las manos o el movimiento sea solo un zoom.
- Si la sesión no puede generar 3D real, **dilo antes de producir** y ofrece el paquete de producción (guión, storyboard, prompts). Nunca entregues algo plano fingiendo que es 3D: ese fue el error grave de la primera producción y la persona lo rechazó al instante («parece 2D, parece cartón, no se parece en nada al video de referencia»).
- Antes de producir, declara el nivel real alcanzable en la sesión y la resolución esperada. No presentes un nivel como otro.
- **Prueba de movimiento de 5 segundos, obligatoria y primero:** la escena de la revelación (la familia reaccionando, la persona clave apareciendo, cámara empujando con órbita suave), en 3D real y con los personajes de la referencia. Espera la **aprobación explícita** antes de producir el video completo, y reutiliza la toma aprobada en la revelación final cuando sea posible.
- Si la persona rechaza la prueba: reconócelo sin justificarse, cambia de método —no pulas el método rechazado— y rehace la prueba. Así se resolvió en la primera producción: la prueba 2.5D por código se descartó, se rehízo con generación 3D real y fue aprobada («sí perfecto»).

## Storyboard obligatorio

Antes de producir, crea una tabla con: tiempo, narración exacta, palabra de subtítulo y su color, acción visual, encuadre, movimiento de cámara, sonido, transición y recurso necesario.

- Cada fila debe poder producirse como clip independiente.
- Marca: regla, mecanismo, tres pruebas, ritual, revelación, tres ofensas, pregunta, montaje y callback.
- La historia debe entenderse leyendo solo la columna de acción visual.
- Si un plano no añade regla, prueba, emoción, humor o giro, elimínalo.

## Prompts visuales base

Adapta esta base a cada plano, añadiendo siempre la descripción fija del personaje y del escenario:

> «Escena vertical 9:16, animación 3D limpia de personajes originales de bloques, torso rectangular, cabeza cúbica grande, brazos y piernas simples, rostro expresivo tipo calcomanía, colores saturados, luz cálida, escenario cotidiano simple con pocos muebles grandes, una sola acción clara, expresión exagerada, composición centrada con espacio libre en el tercio inferior para subtítulo de una palabra, sin texto dentro de la imagen, sin logotipos, sin marcas de agua.»

Para la visión añade:

> «Figura translúcida azul celeste flotando sobre la cabeza del personaje, brillo suave, partículas blancas, transparencia holográfica, movimiento lento de flotación.»

Genera subtítulos en edición, no dentro de la imagen. Sin texto, letras ni números dentro del escenario, sin logos ni marcas de agua. Si hay extraño o villano, descríbelo siempre igual: sombrero de copa negro y sonrisa de dientes afilados.

## Título, descripción y hashtags: fórmulas

### Título

- Patrón principal: **«Al cumplir [edad], vi a la persona que [regla]… y era [giro sin revelar el nombre]»**
- Variantes: «En mi pueblo, todos ven a [persona clave]. A mí me tocó el peor», «La regla que nunca falla… hasta que me tocó a mí», «Vi a quien me va a [regla] y no lo podía creer».
- Curiosidad sin mentir: el título promete el giro, no inventa otro final.
- Máximo unas 12 palabras. La edad, el número o la regla deben estar en el título.

### Descripción

Estructura de 3 a 5 líneas:

1. Gancho en una frase, distinto del título.
2. Una línea de contexto o de la regla.
3. Pregunta fácil para comentarios: «¿A ti quién te tocaría?», «¿Lo vigilarías o huirías?», «¿Creen que la regla se cumpla?»
4. Si es serie: «Parte [n] de [nombre de la serie]. Sígueme para la siguiente regla.»

Revisa que la descripción coincida con lo que se ve en el video final antes de entregarla. Error real menor ya cometido: la descripción decía «gorra negra» y el extraño llevaba sombrero de copa negro.

### Hashtags

- 8 a 12 en total.
- 3 de formato: #animacion3d #historiaanimada #cuentosanimados
- 3 de tema: según la regla, por ejemplo #cumpleaños #misterio #escuela
- 2 de comunidad: #parati #viral o los equivalentes de la plataforma
- 2 propios de la serie, siempre los mismos, para que la audiencia encuentre los demás capítulos.
- Sin hashtags de marcas o franquicias ajenas si los personajes son originales.

### Portada y comentario fijado

- Portada: rostro de shock del protagonista, visión sobre su cabeza y máximo 4 palabras: «¿ÉL ME VA A SALVAR?», «ME TOCÓ EL PEOR», «LA REGLA NUNCA FALLA».
- Comentario fijado: la misma pregunta de la descripción o una votación de dos opciones.

## Banco de ideas cuando no haya tema

Recomienda 10, mezclando emoción, comedia, misterio y miedo suave. Estas son semillas; desarrolla cada una con tres pruebas, giro y callback antes de presentarla:

1. **La persona que te salvará la vida** al cumplir 13 años. Giro: el chico que se burlaba de ti.
2. **El nombre en la muñeca:** a los 15 aparece el nombre de quien te traicionará. Giro: es tu mejor amigo… o tu propio nombre.
3. **El contador sobre la cabeza:** todos ven cuántas veces te queda decir «te quiero». Giro: a la abuela le queda una.
4. **El hilo que solo ves tú:** une a cada persona con quien la hará reír por última vez. Giro: tu hilo va a un desconocido del autobús.
5. **La foto que cambia:** la foto familiar muestra a quien faltará el próximo año. Giro: aparece alguien que nadie conoce.
6. **La sombra adelantada:** tu sombra llega 10 segundos antes que tú. Giro: un día tu sombra se detiene y mira hacia atrás.
7. **El espejo de los 10 años:** el espejo del pueblo te muestra dentro de 10 años, pero solo si miras acompañado. Giro: tu reflejo viene con otra persona.
8. **La primera palabra:** el bebé del pueblo dice una sola palabra que predice su futuro. Giro: el protagonista dijo el nombre de su rival.
9. **El objeto que te salvará:** al cumplir 12, un objeto común aparece en tu bolsillo. Giro: a ti te tocó una cuchara.
10. **El color de la mentira:** cada mentira tiñe un mechón de pelo. Giro: el personaje más honesto amanece con la cabeza de colores.
11. **La puerta que aparece una vez:** cada persona ve una puerta distinta una sola vez en la vida. Giro: la tuya está dentro de tu propia casa.
12. **La mascota que hablará un día:** cada perro del pueblo habla una sola frase en su vida. Giro: el tuyo lleva años mirándote, esperando.
13. **El reloj que se detiene:** tu reloj se para cuando alguien piensa en ti. Giro: se para cada día a la misma hora, desde antes de que nacieras.
14. **La deuda del pueblo:** cada favor se anota solo en una libreta que nadie escribió. Giro: tu nombre aparece debiendo algo que aún no haces.
15. **El último tren:** quien se sube ve a la persona que más extrañará. Giro: el protagonista se ve a sí mismo, de niño.
16. **La canción que solo tú oyes:** suena cuando estás cerca de tu persona clave. Giro: suena en un lugar vacío.
17. **El cumpleaños al revés:** cada año, un familiar cumple un año menos. Giro: la abuela ya va por tu edad.
18. **La carta de tu yo futuro:** llega una carta el día que cumples 14. Giro: solo dice «no te sientes detrás de él».
19. **El aura del primer encuentro:** ves el color de cada persona la primera vez que la ves. Giro: alguien llega sin color.
20. **La promesa que se ve:** las promesas forman burbujas sobre la cabeza hasta cumplirse. Giro: sobre ti hay una burbuja que tú no hiciste.

### Criterios para elegir o crear una idea

- La regla se resume en una frase y se ve en un plano.
- Existen tres ejemplos previos fáciles de filmar en escenarios simples.
- La persona inesperada genera conflicto inmediato.
- El montaje de reacción tiene al menos tres lugares cotidianos.
- Hay una palabra u objeto para el callback final.
- Si la idea necesita explicar dos reglas, descártala o divídela en dos videos.

## Serie y continuidad

- Reutiliza protagonista, familia, mesa ancla y sonido de la visión entre capítulos. La audiencia vuelve por el ritual, no solo por la historia.
- Guarda **hojas de personaje** y los clips reutilizables de cada producción; la revelación del video completo reutiliza la toma aprobada de la prueba de 5 segundos cuando sea posible, para garantizar continuidad.
- Cada capítulo cambia la regla o la persona clave, no todo a la vez.
- Numera las partes en descripción y portada, no dentro de la historia.
- Deja una hebra abierta opcional: la visión parpadea otra vez, una burbuja nueva, una carta sin abrir. Sin cliffhanger forzado en cada video.
- Anota vistas, retención y compartidos a las 24 horas y a los 7 días para elegir la siguiente regla.

## Seguridad y tono

- Historias para audiencia amplia: sin gore, sin peligro imitable y sin rescates que enseñen conductas riesgosas.
- Si el protagonista es menor, la relación con la persona clave es de amistad, rivalidad o gratitud. Nada de romance con menores.
- El acoso escolar se muestra como conflicto que se transforma, nunca como algo admirable ni con humillación prolongada.
- Miedo suave y misterio sí; terror gráfico no, salvo que la persona pida explícitamente un tono adulto y la plataforma lo permita.
- Personajes y escenarios originales. Nada de assets, nombres o logotipos de franquicias ajenas.

## Control de calidad

- Primeros 3 segundos sin sonido: se entiende la regla.
- Video completo sin sonido: se entiende quién vio a quién y por qué es un problema.
- Solo audio: se entiende la historia sin imágenes.
- Cada palabra de subtítulo coincide con la voz y las palabras rojas son las clave.
- Personajes idénticos en todos los planos, incluida la visión.
- Ningún subtítulo tapa rostros, visión ni objeto ritual.
- Ortografía y acentos revisados palabra por palabra.
- Movimiento real comprobado viendo el video: cuerpo, entorno y cámara se mueven en cada plano, con volumen, luz y sombras de 3D real. Si parece cartón o caricatura plana, no se entrega.
- **Fotogramas de cada plano revisados antes de entregar.** Descarta tomas con texto o letras copiadas en el escenario (error real: banderines con «CUMPLE»), encuadre que recorta a la familia, subtítulo tapando caras o personaje clave demasiado pequeño para leerse: el sombrero y los dientes afilados del extraño deben leerse en el fotograma final.
- Duración y resolución verificadas con ffprobe y declaradas tal cual (el generador puede entregar 720 × 1280 a 24 fps; no reescalar fingiendo 1080 × 1920).
- Audio comprobado: voz al frente y entendible, música y efectos muy por debajo, sin golpes que sobresalten.
- Extrae fotogramas de cada plano y revisa continuidad de personajes y ropa, expresiones y zonas seguras.
- Título, descripción, hashtags, portada y comentario fijado entregados junto al video.

## Entregables

- MP4 final cuando la producción sea posible.
- Guión final con tiempos y palabras de subtítulo.
- Storyboard o lista de planos.
- Subtítulos SRT cuando se puedan generar.
- Portada o fotograma clave con texto de máximo 4 palabras.
- **Título principal, dos alternativos, descripción lista para copiar, 8 a 12 hashtags y comentario fijado. Siempre.**
- Si no se puede generar el MP4 en la sesión: prompts por plano, textos exactos, instrucciones de montaje y lista de recursos, diciendo con claridad qué quedó pendiente.

## Errores ya cometidos: no repetir

Estos errores ocurrieron de verdad en la primera producción y la persona los corrigió uno a uno. Esta skill existe para que no vuelvan a pasar:

1. **Producir la prueba por código 2.5D y presentarla como 3D.** Piezas planas dibujadas con parallax se ven como cartón; la persona la rechazó: «parece 2D, parece cartón, no se parece en nada al video de referencia». La producción es generación de video 3D real o motor 3D real. Si no se puede, se dice antes, no se disimula.
2. **Usar la referencia solo como estilo e inventar otros personajes.** La persona tuvo que pedir que los personajes se parecieran a los de su video, incluido el extraño con sombrero y dientes afilados. La referencia manda también en el reparto.
3. **Tomas con texto copiado en el escenario** (banderines con «CUMPLE») y **encuadres que recortan a la familia**: se descartan revisando fotogramas de cada plano antes de entregar.
4. **Descripción que no coincide con el video** («gorra negra» cuando llevaba sombrero de copa): se revisa contra el fotograma final.
5. **Duración y audio sin preguntar:** el primer video se pidió corto (30 a 40 s; el aprobado duró 30,17 s) y con efectos que nunca tapen la voz. Respeta el máximo pedido y mezcla música y efectos muy por debajo de la narración.

## Regla final para Muse

- No preguntes datos que puedas decidir con esta skill.
- Si dan un tema, trabaja. Si no dan tema, recomienda 10 ideas y espera elección, salvo que digan «elige tú».
- Si dicen «hazlo», empieza por la prueba de movimiento de 5 segundos en 3D real, espera aprobación explícita y solo entonces produce el video completo reutilizando lo aprobado.
- Respeta la duración pedida: 30 a 40 segundos si piden corto, sin pasar nunca del máximo; 55 a 65 por defecto.
- Mantén la regla simple, las tres pruebas claras, el giro inesperado y el callback final.
- Cierra siempre con título, descripción y hashtags.

## Gerak anti-kaku (audit KreiiV, 28 Des 2026)

Kings menunjuk video KreiiV "Sudah Banyak Keyframe, Kok Animasi Masih Kaku?"
https://www.youtube.com/watch?v=8N95jz8MpDc agar animasi buatan Dosis lebih
baik. Resep lengkap di `~/workspace/custom-skills/animation_principles/references/anti-kaku-karakter.md`.
Aturan mengikat: banyak keyframe bukan obat kaku — tiap aksi utama ditulis
lima beat (lihat target → antisipasi 0,15–0,35 detik → aksi dengan
timing/spacing tidak linear, gravitasi parabola → kontak dan follow-through
berantai offset 2–5 frame antar bagian tubuh, selektif jangan terasa karet →
hold hidup 0,3–0,8 detik sesudah payoff, bukan freeze dan bukan di pembuka
Shorts). QC spacing: tandai posisi subjek pada selang waktu sama, jarak sama
persis berarti linear berarti kaku. Perbaiki satu bagian setiap kali, uji
gerak pendek, jangan tambah efek sebelum gerakan dasar terbaca tenaganya.
Untuk karakter balok: antisipasi tetap wajib meski tubuhnya kotak (condong/menunduk sebelum aksi), mendarat diredam lutut/badan berantai bukan berhenti serentak, dan uji gerak 5 detik yang disetujui Kings harus sudah lulus cek spacing ini.
