---
title: "Qué significa la generación autorregresiva en Luma Uni-1"
description: "Una guía en lenguaje sencillo sobre secuencia, contexto y ediciones de imagen en Uni-1, con un ejemplo práctico que distingue el diseño del modelo de los resultados visibles."
tags: ["Modelos autorregresivos", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "es"
updatedDate: "2026-12-27"
---

Cuando pides un libro rojo debajo de una taza azul, la palabra «debajo» hace tanto trabajo como los nombres de los colores. Especifica una relación que el resultado tiene que mostrar.

## Qué significa el término técnico

[La descripción técnica de Luma](https://lumalabs.ai/uni-1/tech-specs) identifica un diseño autorregresivo. En términos simplificados, cada elemento siguiente se predice utilizando el contexto disponible con anterioridad en la secuencia. Ese contexto puede incluir representaciones tanto de lenguaje como de imágenes.

Una analogía con el texto ayuda. Tras «la taza descansa sobre el», siguen siendo posibles varios finales. Dar al sistema la foto de un libro rojo concreto añade información sobre el objeto que quieres decir. Esta analogía no especifica el orden en el que aparecen los píxeles individuales.

## Prueba una prueba de relación

> Coloca una taza de cerámica azul sobre un libro rojo cerrado. El borde frontal del libro debería ocultar una pequeña parte de un lápiz amarillo que está detrás.

Dibuja primero la vista lateral en papel. ¿Qué objeto sostiene la taza? ¿Qué borde debería desaparecer? Ahora cambia solo «detrás» por «delante de» e inspecciona el lápiz.

Si el lápiz nunca se mueve, has aprendido algo sobre esa solicitud. Un par de imágenes por sí solas no puede revelar la representación interna ni demostrar por qué falló. Para una prueba diferente, [asigna funciones a dos referencias](/es/uni1-transformer-reshapes-image-generation/).
