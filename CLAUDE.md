# Madera Zombi · web

Web de **Madera Zombi**, el proyecto de la artista Ruth Beltrán Muñoz (Tui, 1983; vive y trabaja en Santiago de Compostela). Fotografías antiguas transferidas a mano sobre maderas que el mar devuelve. Primera serie: **Madeiras do Mar** (embarcaciones, industrias, oficios y vida marina de Galicia).

Diseño y desarrollo: bycarlo.

## Estado actual

Prototipo funcional en un solo `index.html` (HTML + CSS + JS sin framework), con GSAP 3.12.5 y ScrollTrigger en `js/`.

Imágenes optimizadas en `img/w/` (WebP; `-s` = versión pequeña, srcset en el HTML). Las piezas `p-*` ya tienen fondo transparente real (script `tools/cutout.py`, relleno desde los bordes) y no usan multiply. Los JPG de `img/` e `img/d/` son las fuentes; no se sirven.

### Estructura de la web
- **Intro**: frase escrita letra a letra en Yuji Syuku, con una pausa a mitad de la frase (marcada con `|` en `PHRASES`). Sin cursor: cada letra entra en opacidad, de menos a más, y al final la frase se desvanece. Después, golpe de cine (fondo negro con el logo blanco a sangre, las letras tocando los dos bordes, y luego fondo blanco con el logo negro), y el logo se encoge hasta el centro de la pantalla, en negro y pequeño (máx. 210 px).
  - Frases en prueba (botones 1, 2, 4 y 5); por defecto la 5, «Dos pasados | que ahora cuentan la misma historia.». Las otras: «Dos pasados, | una sola historia.» / «Dos historias del pasado | que se encuentran en una misma pieza.» / «Dos vidas que no se conocían | y ahora cuentan la misma historia.»
  - Los controles «Frase 1 2 4 / Saltar intro / Ver de nuevo» son de prueba y se quitan en producción.
- **Obra (home)**: lienzo infinito (en prueba también el modo «playa»: cada pieza una sola vez, con bordes elásticos; se cambia con el botón «Lienzo» de los controles de prueba y se recuerda en localStorage) de arrastre total (ratón, dedo y rueda; también en móvil). Las 7 piezas se repiten en mosaico en todas direcciones y tienen inercia. El logo queda fijo en el centro por debajo de las piezas. Las piezas entran escalonadas como parte de la intro. El nombre de cada pieza se ve siempre, sin hover.
- **Ficha de pieza**: vista partida, sin título vertical; «Cerrar» fijo arriba a la derecha. A la izquierda número, nombre, «Madeiras do Mar», descripción y pieza entera. A la derecha la foto de detalle. «Cerrar ( X )», ← → y la tecla Esc.
- **Sobre el proyecto**: sin piezas sueltas (solo fotos en sala y de exposiciones). Texto central que se desplaza con la página (sin sticky), con fotos a los lados, exposiciones sueltas con parallax, bloque «La artista» y cierre «Ver la obra →». Animaciones con GSAP: líneas que suben y fotos que se destapan con clip-path.
- **Menú**: solo «Obra —— Sobre el proyecto» arriba a la derecha. En «Sobre el proyecto» aparece el logo pequeño centrado. **Sin el nombre de Ruth en el menú.**

## Reglas (de la usuaria, obligatorias)
- **Nunca inventar datos, textos, nombres ni imágenes.** Lo que falte va como marcador, por ejemplo «[ Texto de la pieza, pendiente de Ruth ]», y se le pide a la usuaria.
- **Nada de cursivas** en el diseño.
- Tipografías: **Yuji Syuku** para los párrafos y la intro (pequeña, unos 13 px), **DM Mono** para etiquetas y menú (unos 12 px).
- CSS ordenado: lo nuevo va en su sección, nunca pegado al final.
- Al proponer cambios, dar solo lo que hay que añadir o cambiar, sin reescribir lo demás.
- Textos poéticos y escuetos.
- Los nombres de las piezas («Sardinas 1», etc.) son provisionales hasta que Ruth los confirme.

## Plan para producción
1. **Imágenes**
   - Hecho: WebP con fondo transparente, sin multiply, dos tamaños con srcset, y «Peces 1» recortado sin la mano dibujada del dosier.
   - Las fuentes JPG pueden quedarse fuera del despliegue.
   - Detalles con poca resolución, pendientes de originales de Ruth: embarcaciones (486 px), ballenas (270 px de alto), caballas (350 px de alto).
   - Originales del material: carpeta `Descargas/Dosier` de la usuaria.
2. **Animación con GSAP** (todo gratis desde 3.13, plugins incluidos): actualizar a la última versión por npm.
   - Draggable + InertiaPlugin para el lienzo infinito (sustituye al arrastre hecho a mano).
   - SplitText para la escritura de la intro y las líneas de «Sobre el proyecto».
   - ScrollTrigger para «Sobre el proyecto».
   - Respetar `prefers-reduced-motion`.
3. **Estructura**: separar CSS y JS del HTML. Las piezas, en un archivo de datos (por ejemplo `piezas.json`) para que añadir una pieza sea añadir una entrada. Valorar Astro o Vite solo si la usuaria lo quiere; **no usar Tailwind**.
4. **Despliegue**: repositorio en GitHub y despliegue en Netlify. Dominio pendiente de decidir.

## Textos provisionales
Las historias de cada pieza en `PIEZAS` (campos `h`, `i`, `mad`, `foto`) son **inventadas a petición de la usuaria** como texto de prueba para ver el diseño. No son datos reales: hay que sustituirlas por las de Ruth antes de producción.

## Pendiente de Ruth
- Descripciones de cada pieza.
- Nombres definitivos de las piezas, y más piezas si las hay.
- Fotos de detalle en alta resolución.
- Logo original en vector. El actual es un trazado del PNG del dosier.
- Dominio.
