---
title: "Wat autoregressieve generatie betekent in Luma Uni-1"
description: "Een begrijpelijke uitleg over sequentie, context en beeldbewerkingen in Uni-1, met een voorbeeld op tafel die modelontwerp scheidt van zichtbare resultaten."
tags: ["Autoregressieve modellen", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "nl"
updatedDate: "2026-12-27"
---

Wanneer je vraagt om een rood boek onder een blauwe kop, doet het woord "onder" net zo veel werk als de kleurnamen. Het specificiert een relatie die het resultaat moet weergeven.

## Wat de technische term betekent

[Luma's technische beschrijving](https://lumalabs.ai/uni-1/tech-specs) identificeert een autoregressief ontwerp. In vereenvoudigde termen wordt elk volgend element voorspeld met behulp van context die eerder in de sequentie beschikbaar is. Die context kan zowel representaties van taal als van afbeeldingen omvatten.

Een analogie met tekst helpt. Na "de kop staat op de" zijn er verschillende verdere woorden mogelijk. Door het systeem een foto van een bepaald rood boek te geven, krijg je extra informatie over het object dat je bedoelt. Deze analogie specificiert niet de volgorde waarin individuele pixels verschijnen.

## Probeer een relatietest

> Plaats een blauwe keramische kop op een dicht rood boek. De voorrand van het boek moet een klein deel verbergen van een gele potlood dat erachter ligt.

Teken eerst de zijaanzicht op papier. Welk object draagt de kop? Welke rand moet verdwijnen? Verander nu alleen "achter" in "voor" en bekijk het potlood.

Als het potlood nooit beweegt, heb je iets geleerd over die aanvraag. Een paar afbeeldingen alleen kunnen de interne representatie niet onthullen of bewijzen waarom het niet gelukt is. Voor een andere test, [wijs rollen toe aan twee referenties](/nl/uni1-transformer-reshapes-image-generation/).
