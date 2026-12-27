---
title: "Cómo asignar roles distintos a dos imágenes de referencia en Uni-1"
description: "Combina la foto de una silla con una muestra de tejido y redacta instrucciones que separen la forma de la textura. Diagnostica los cambios en la silueta y en la escala del material."
tags: ["Imágenes de referencia", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "es"
updatedDate: "2026-12-27"
---

Usa una silla de madera sencilla como referencia A y un primer plano de tejido trenzado como referencia B. El objetivo es tapizar el asiento manteniendo la silla reconocible.

[La descripción técnica de Luma](https://lumalabs.ai/uni-1/tech-specs) detalla un transformador que procesa la información de imagen y de texto de forma conjunta. Para redactar un brief práctico, deja explícita la función de cada entrada. Comprueba que la interfaz que elijas admita varias referencias antes de empezar.

## Indica al editor qué controla cada referencia

> La imagen A controla la forma de la silla, el ángulo de cámara, las patas y el acabado de la madera. La imagen B aporta el tejido y el color solo para el cojín del asiento. Deja el respaldo en madera desnuda. Ajusta unas seis repeticiones del estampado del tejido a lo ancho del asiento.

## Diagnostica el resultado

- **El tejido se extiende hasta las patas.** Recorta B hasta obtener una muestra plana sin bordes de mobiliario y repite la restricción de que sea solo el asiento.
- **El respaldo cambia de forma.** Ejecuta primero A por separado con un cojín liso. Si la forma ya se desvía, corrige el encuadre de origen antes de añadir B.
- **El estampado parece enorme.** Usa una muestra que muestre varias repeticiones e indica el número deseado a lo ancho del cojín.

Guarda el orden de las referencias junto con tu brief. Cambiar los archivos sin modificar sus etiquetas hace que la siguiente ejecución sea difícil de interpretar. Si prefieres un punto de partida más sencillo, prueba [una referencia y un cambio de superficie](/es/luma-uni1-paradigm-revolution/).
