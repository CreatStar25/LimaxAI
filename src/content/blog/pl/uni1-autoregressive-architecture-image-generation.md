---
title: "Co oznacza autoregresyjna generacja w Luma Uni-1"
description: "Przystępny przewodnik po sekwencji, kontekście i edycji obrazu w Uni-1, z przykładem na płaskiej powierzchni, który oddziela projekt modelu od widocznych rezultatów."
tags: ["Modele autoregresyjne", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "pl"
updatedDate: "2026-12-27"
---

Kiedy prosisz o czerwoną książkę pod niebieską filiżanką, słowo „pod" wnosi tyle samo, co nazwy kolorów. Określa relację, którą wynik musi pokazać.

## Co oznacza termin techniczny

[Techniczny opis Luma](https://lumalabs.ai/uni-1/tech-specs) wskazuje na projekt autoregresyjny. Uproszczając: każdy kolejny element jest przewidywany na podstawie kontekstu dostępnego wcześniej w sekwencji. Kontekst ten może obejmować reprezentacje zarówno języka, jak i obrazów.

Pomaga analogia tekstowa. Po „filiżanka stoi na" pozostaje kilka możliwych zakończeń. Dostarczenie systemowi zdjęcia konkretnej czerwonej książki dodaje informacje o obiekcie, o którym myślisz. Analogia ta nie określa jednak kolejności, w jakiej pojawiają się poszczególne piksele.

## Wypróbuj test relacji

> Umieść niebieską ceramiczną filiżankę na zamkniętej czerwonej książce. Przednia krawędź książki powinna zasłaniać małą część żółtego ołówka leżącego za nią.

Narysuj najpierw na papierze widok z boku. Który obiekt podtrzymuje filiżankę? Która krawędź powinna zniknąć? Następnie zmień tylko „za nią" na „przed nią" i sprawdź ołówek.

Jeśli ołówek nigdy się nie przesuwa, dowiedziałeś się czegoś o tym zapytaniu. Sama para obrazów nie jest w stanie ujawnić reprezentacji wewnętrznej ani udowodnić, dlaczego coś nie zadziałało. Aby przeprowadzić inny test, [przypisz role dwóm odniesieniom](/pl/uni1-transformer-reshapes-image-generation/).
