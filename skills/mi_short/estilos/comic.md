# Estilo CÓMIC
Cabezones con caras muy exageradas, rayos de colores, bocadillos y explosiones. Humor y ritmo rápido.
- Añade `limpia: true` a cada escena: `{ ini, fin, entra, golpes, limpia: true, dibuja(ctx, u, dur, t) }`.
- Empieza cada `dibuja` pintando el fondo. `t0` es siempre el segundo exacto de la palabra en `voz/frases.txt`.
- Usa las funciones de abajo; no vuelvas a dibujar tú lo que ya existe. Si hace falta un objeto que no está, hazlo con piezas sencillas del mismo estilo.
- Textos cortos (de 1 a 4 palabras) entre y=230 y y=480. Nada importante entre y=1480 y y=1720.
- Cada escena con dos tonos de un mismo color en los rayos, distinto del de la escena anterior.
- Un personaje grande (escala 0.9 a 1.1, pies en y=1420). Cambia de cara cuando la voz dice lo sorprendente.
- Un solo pum por escena y que no tape la cara: la cabeza va de y=620 a y=1080 con escala 1.

## Funciones, en `./motor/comic.js`
rayos(ctx,color1,color2,t) el fondo
personaje(ctx,x,y,escala,{t,cara,pose,habla,camisa,pelo,piel,mira}) x,y son los pies · cara: risa, listo, susto, enfado, llanto, dormido, loco · pose: quieto, senala, arriba, jarras · mira: 1 derecha, -1 izquierda
cartel(ctx,texto,y,{tam,t,t0}) cartel blanco con el título, y=300
pum(ctx,texto,x,y,tam,{color,fondo,t,t0}) explosión con una palabra o una cifra
bocadillo(ctx,texto,x,y,{tam,cola:[x,y],grito,t,t0}) admite \n; la cola apunta a la boca

## Ejemplo
import { rayos, personaje, pum, cartel } from './motor/comic.js';
dibuja(ctx,u,dur,t){ rayos(ctx,'#ffd21f','#ffb703',t); personaje(ctx,400,1420,1,{t,cara:'listo',pose:'senala',habla:true}); cartel(ctx,'TU CEREBRO',300,{t}); pum(ctx,'1 KILO',780,560,120,{t,t0:1.5}); }
