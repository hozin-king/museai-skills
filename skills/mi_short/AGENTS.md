# Cómo se trabaja en esta carpeta
Hacemos shorts verticales (1080x1920) dibujados con código: Canvas 2D, sin generadores de vídeo.
- Responde siempre en español, en dos o tres líneas.
- Haz solo lo que se pide, directamente, sin planificar mucho. Cambios pequeños. Conserva lo demás.
- No toques la carpeta `motor` ni instales nada. Los únicos comandos: `python motor/voz.py` (crea la voz y los tiempos), `python motor/ver.py` (capturas y errores; admite segundos: `python motor/ver.py 1.5,3,7`), `python motor/montar.py` (vídeo final) y `python motor/montar.py solo-sonido`.
- Después de crear o cambiar escenas o transiciones, ejecuta `python motor/ver.py` una vez y arregla los errores que salgan.

## Escenas: archivos `escenas-1.js` a `escenas-9.js`
Cada uno exporta por defecto una lista de `{ ini, fin, entra, golpes, dibuja(ctx, u, dur, t) }`. `t` es el segundo del vídeo y `u` son los segundos desde `ini`.
- Los tiempos salen de `voz/frases.txt`: usa el `ini` y el `fin` exactos de cada frase, sin huecos. Cada cosa aparece cuando la voz dice su palabra.
- `entra` es la transición con la que llega la escena: zoom, latigo, latigoV, papel, quemado, luz o corte.
- `golpes` es la lista de segundos en los que tiembla la cámara (sellos y cifras).
- La cámara, el polvo, la viñeta y los subtítulos los pone el motor. No los hagas tú.
- Todo depende solo de `t`: nada de Math.random, Date ni variables que cambien entre fotogramas.

## Funciones ya hechas, en `./motor/utils.js`
clamp(v,a,b), lerp(a,b,p), ease(p), azar(n) de 0 a 1, pop(t,t0) escala de rebote al entrar.
fondo(ctx,color,colorOscuro,t) · brillo(ctx,x,y,radio,color,fuerza)
titulo(ctx,texto,y,{tam,color,fuente,x,maxAncho}) enorme y centrado, admite \n · nota(ctx,texto,x,y,giro,tam) a mano en amarillo
sello(ctx,texto,x,y,giro,tam,t,t0) sello de goma rojo que cae en t0 (tam 118 mide unos 900 px con 10 letras)
pegatina(ctx,x,y,escala,giro,funcionDibujo) funcionDibujo(c) pinta en un lienzo de 900x900 centrado en 0,0; añade borde blanco y sombra. Define la función fuera de la escena, una sola vez.
bandera(ctx,'es' o 'fr',x,y,ancho,alto,t) ondeando, con x,y en la esquina de arriba a la izquierda
dibujaIsla(ctx,x,y,ancho,giro,{brillo,tinte,opacidad}) la isla recortada, centrada, con aura
Las fotos de la carpeta `fotos` están en `window.fotos` por su nombre (`window.fotos.zona`).

## Otros estilos
El normal es el de abajo (mapa). Si te piden «estilo bloques», «estilo pizarra» o «estilo comic», lee antes `estilos/bloques.md`, `estilos/pizarra.md` o `estilos/comic.md` y sigue ese archivo en vez del apartado «Estilo» y de `utils.js`. No mezcles estilos en un mismo short.

## Estilo
- Fondo oscuro y limpio con UN color. UNA sola cosa protagonista, grande y centrada (y entre 600 y 1300), con brillo de color alrededor.
- Textos enormes arriba (y entre 230 y 520), blancos, muy gruesos. Notas a mano en amarillo. Sellos rojos inclinados.
- Pegatinas ilustradas con mucho detalle: degradados, luces, sombras y contorno fino. Nada de casitas, adornos ni textos de más.
- Todo flota o se mueve siempre un poco. Las cosas entran con rebote.
- Nada se corta: deja 90 px libres a cada lado. Entre y = 1480 y y = 1720 no pongas nada: ahí van los subtítulos.
