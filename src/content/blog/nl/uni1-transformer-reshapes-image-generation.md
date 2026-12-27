---
title: "Hoe je twee referentiebeelden verschillende rollen geeft in Uni-1"
description: "Koppel een stoelfoto aan een stofmonster en schrijf instructies die vorm van textuur scheiden. Diagnose veranderingen in silhouet en materiaalschaal."
tags: ["Referentiebeelden", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "nl"
updatedDate: "2026-12-27"
---

Gebruik een eenvoudige houten stoel als referentie A en een close-up van geweven stof als referentie B. Het doel is om de zitting te bekleeden terwijl de stoel herkenbaar blijft.

[Luma's technische overview](https://lumalabs.ai/uni-1/tech-specs) beschrijft een transformer die beeld- en tekstinformatie samen verwerkt. Maakt voor een praktisch brief het doel van elke input expliciet. Controleer of je gekozen interface meerdere referenties accepteert voordat je begint.

## Vertel de editor wat elke referentie stuurt

> Beeld A stuurt de stoelvorm, camerahoek, poten en houtafwerking. Beeld B levert de weefsel en kleur voor het zitkussen alleen. Laat de rugleuning kaal hout. Plaats ongeveer zes herhalingen van het stofpatroon over de zitting.

## Diagnoseer het resultaat

- **Stof verspreidt zich naar de poten.** Snij B bij tot een vlak monster zonder meubelranden en herhaal de beperking tot alleen de zitting.
- **De rugleuning verandert van vorm.** Voer A eerst alleen uit met een eenvoudig kussen. Als de vorm al afwijkt, corrigeer de bronkadering voordat je B toevoegt.
- **Het patroon lijkt enorm.** Gebruik een monster met meerdere herhalingen en vermeld het gewenste aantal over het kussen.

Sla de volgorde van referenties op bij je brief. Bestanden wisselen zonder hun labels te veranderen maakt de volgende run moeilijk te interpreteren. Voor een eenvoudiger startpunt probeer dan [één referentie en één oppervlaktewijziging](/nl/luma-uni1-paradigm-revolution/).
