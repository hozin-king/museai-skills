# Estilo BLOQUES
Mundo de cubos en 3D con muñecos cuadrados. Colores vivos, mucho movimiento y humor.
- Añade `limpia: true` a cada escena: `{ ini, fin, entra, golpes, limpia: true, dibuja(ctx, u, dur, t) }`.
- Empieza cada `dibuja` pintando el fondo. `t0` es siempre el segundo exacto de la palabra en `voz/frases.txt`.
- Usa las funciones de abajo; no vuelvas a dibujar tú lo que ya existe. Si hace falta un objeto que no está, hazlo con piezas sencillas del mismo estilo.
- Textos cortos (de 1 a 4 palabras) entre y=230 y y=480. Nada importante entre y=1480 y y=1720.
- Un muñeco protagonista grande (escala 110 a 140, pies en y entre 1340 y 1440). Los objetos lejanos van con la base entre y=1130 y y=1250. Pinta primero lo lejano.

## Funciones, en `./motor/bloques.js`
mundo(ctx,t,cielo) cielo: 'dia', 'atardecer' o 'noche'
muneco(ctx,x,y,escala,{t,accion,cara,habla,gorro,camisa,pantalon,piel,pelo,melena,giro}) x,y son los pies
  accion: quieto, andar, correr, saltar, celebrar, saludar, senalar, pensar · cara: feliz, enfadado, triste, sorpresa, dormido · gorro: ninguno, gorra, casco, corona · habla: true mueve la boca · giro: 0 de frente, 1.2 hacia la derecha, -1.2 hacia la izquierda
bloque(ctx,x,y,tam,tipo,giro,alto) tipo: hierba, tierra, piedra, madera, oro, agua o un color '#rrggbb'
arbol(ctx,x,y,escala,giro,t) escala 60 a 90 · casa(ctx,x,y,escala,color,giro) escala 50 a 70
letras(ctx,texto,y,{tam,color,t,t0}) letras gordas que entran en t0

## Ejemplo
import { mundo, muneco, bloque, letras } from './motor/bloques.js';
dibuja(ctx,u,dur,t){ mundo(ctx,t); muneco(ctx,400,1400,125,{t,habla:true,accion:'senalar',giro:0.5}); bloque(ctx,800,1400,190,'oro',t); letras(ctx,'1 KILO',330,{tam:200,t,t0:1.4}); }
