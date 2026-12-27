---
title: "Come assegnare ruoli diversi a due immagini di riferimento in Uni-1"
description: "Accoppia la foto di una sedia con un campione di tessuto e scrivi istruzioni che separano la forma dalla texture. Diagnostica i cambiamenti nella silhouette e nella scala del materiale."
tags: ["Immagini di riferimento", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "it"
updatedDate: "2026-12-27"
---

Usa una sedia di legno semplice come riferimento A e un primo piano di tessuto intrecciato come riferimento B. L'obiettivo è rivestire il sedile mantenendo la sedia riconoscibile.

[La panoramica tecnica di Luma](https://lumalabs.ai/uni-1/tech-specs) descrive un transformer che elabora insieme le informazioni di immagine e testo. Per un brief pratico, rendi esplicita la funzione di ciascun input. Verifica che l'interfaccia scelta accetti più riferimenti prima di iniziare.

## Indica all'editor cosa controlla ogni riferimento

> L'immagine A controlla la forma della sedia, l'angolo della fotocamera, le gambe e la finitura del legno. L'immagine B fornisce l'intreccio e il colore solo per il cuscino del sedile. Lascia lo schienale in legno nudo. Fai in modo che il motivo del tessuto si ripeta circa sei volte in larghezza sul sedile.

## Diagnostica il risultato

- **Il tessuto si estende alle gambe.** Ritaglia B in un campione piatto senza bordi di mobili e ripeti la vincolazione al solo sedile.
- **Lo schienale cambia forma.** Esegui prima A da solo con un cuscino neutro. Se la forma già devia, correggi l'inquadratura della sorgente prima di aggiungere B.
- **Il motivo sembra enorme.** Usa un campione che mostri più ripetizioni e indica il numero desiderato di ripetizioni sul cuscino.

Salva l'ordine dei riferimenti insieme al brief. Scambiare i file senza cambiarne le etichette rende difficile interpretare l'esecuzione successiva. Per un punto di partenza più semplice, prova [un riferimento e una modifica superficiale](/it/luma-uni1-paradigm-revolution/).
