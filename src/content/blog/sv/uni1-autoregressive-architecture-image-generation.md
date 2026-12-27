---
title: "Vad autoregressiv generering innebär i Luma Uni-1"
description: "En guide på vanlig svenska om sekvens, sammanhang och bildredigeringar i Uni-1, med ett exempel på ett skivbordsscen som skiljer modellens uppbyggnad från synliga resultat."
tags: ["Autoregressiva modeller", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "sv"
updatedDate: "2026-12-27"
---

När du ber om en röd bok under en blå kopp gör ordet "under" lika mycket arbete som färgnamnen. Det specificerar ett förhållande som resultatet måste visa.

## Vad den tekniska termen betyder

[Lumas tekniska beskrivning](https://lumalabs.ai/uni-1/tech-specs) identifierar en autoregressiv uppbyggnad. Förenklat uttryckt förutsägs varje nästa element med hjälp av det sammanhang som finns tillgängligt tidigare i sekvensen. Det sammanhanget kan innehålla representationer av både språk och bilder.

En liknelse med text hjälper. Efter "koppen vilar på" finns flera möjliga slut. Att ge systemet ett foto av en särskild röd bok tillför information om vilket föremål du menar. Denna liknelse specificerar inte vilken ordning de enskilda pixlarna visas i.

## Prova ett förhållandetest

> Placera en blå keramikopp på en stängd röd bok. Bokens främre kant ska dölja en liten del av en gul blyerts som ligger bakom den.

Rita sidovyn på papper först. Vilket föremål bär upp koppen? Vilken kant ska försvinna? Byt nu bara ut "bakom" mot "framför" och kontrollera blyertsens.

Om blyertsens aldrig flyttar har du lärt dig något om den begäran. Ett par bilder ensamt kan inte avslöja den inre representationen eller bevisa varför det misslyckades. För ett annat test, [tilldela roller till två referenser](/sv/uni1-transformer-reshapes-image-generation/).
