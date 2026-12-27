---
title: "Jak nadać dwóm obrazom referencyjnym różne role w Uni-1"
description: "Połącz zdjęcie krzesła z próbką tkaniny i napisz instrukcje, które rozdzielą kształt od tekstury. Zdiagnozuj zmiany w sylwetce i skali materiału."
tags: ["Obrazy referencyjne", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "pl"
updatedDate: "2026-12-27"
---

Użyj prostego drewnianego krzesła jako referencji A oraz zbliżenia plecionej tkaniny jako referencji B. Celem jest tapicerowanie siedziska przy zachowaniu rozpoznawalności krzesła.

[Techniczny przegląd Uni-1](https://lumalabs.ai/uni-1/tech-specs) opisuje transformer, który przetwarza informacje obrazowe i tekstowe jednocześnie. Aby przygotować praktyczny brief, jasno określ cel każdego z wejść. Sprawdź, czy wybrany interfejs obsługuje wiele referencji, zanim zaczniesz.

## Określ, za co odpowiada każda referencja

> Obraz A kontroluje kształt krzesła, kąt kamery, nogi i wykończenie drewna. Obraz B dostarcza splot i kolor wyłącznie do poduszki siedziska. Oparcie pozostaje z gołego drewna. Dopasuj około sześciu powtórzeń wzoru tkaniny na siedzisku.

## Zdiagnozuj wynik

- **Tkanina rozprzestrzenia się na nogi.** Przytnij B do płaskiej próbki bez krawędzi mebli i powtórz ograniczenie dotyczące wyłącznie siedziska.
- **Oparcie zmienia kształt.** Najpierw uruchom samo A z zwykłą poduszką. Jeśli kształt już się zmienia, napraw kadrowanie źródła, zanim dodasz B.
- **Wzór wygląda na ogromny.** Użyj próbki pokazującej wiele powtórzeń i podaj oczekiwaną liczbę powtórzeń na poduszce.

Zapisz kolejność referencji razem z briefem. Zamiana plików bez zmiany ich etykiet utrudnia interpretację kolejnego uruchomienia. Dla prostszego punktu wyjścia wypróbuj [jedną referencję i jedną zmianę powierzchni](/pl/luma-uni1-paradigm-revolution/).
