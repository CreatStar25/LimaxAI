---
title: "Cum să acordați roluri diferite celor două imagini de referință în Uni-1"
description: "Combinați o fotografie cu un scaun și o mostră de țesătură, apoi scrieți instrucțiuni care separă forma de textură. Diagnosticați modificările din siluetă și scara materialului."
tags: ["Imagini de referință", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "ro"
updatedDate: "2026-12-27"
---

Folosiți un scaun simplu din lemn ca referință A și un prim-plan al unei țesături ca referință B. Scopul este renovarea tapițeriei locului de așezare, păstrând scaunul recunoscutibil.

[Prezentarea tehnică Luma](https://lumalabs.ai/uni-1/tech-specs) descrie un transformer care procesează informațiile din imagine și din text în comun. Pentru un brief practic, faceți explicită funcția fiecărei intrări. Verificați că interfața aleasă acceptă mai multe referințe înainte de a începe.

## Precizați editorului ce controlează fiecare referință

> Imaginea A controlează forma scaunului, unghiul camerei, picioarele și finisajul lemnului. Imaginea B furnizează țesătura și culoarea doar pentru perna locului de așezare. Păstrați spătarul din lemn nedelucrat. Așezați aproximativ șase repetări ale modelului țesăturii pe loc.

## Diagnosticați rezultatul

- **Țesătura se extinde pe picioare.** Tăiați B la o mostră plană, fără muchii de mobilă, și repetați constrângerea referitoare doar la loc.
- **Spătarul își schimbă forma.** Rulați mai întâi doar A cu o pernă simplă. Dacă forma se decalează deja, corectați încadrarea sursei înainte de a adăuga B.
- **Modelul pare enorm.** Folosiți o mostră care arată mai multe repetări și precizați numărul dorit de repetări pe pernă.

Salvați ordinea referințelor odată cu brieful. Schimbarea fișierelor fără modificarea etichetelor face ca următoarea rulare să fie greu de interpretat. Pentru un punct de plecare mai simplu, încercați [o singură referință și o schimbare de suprafață](/ro/luma-uni1-paradigm-revolution/).
