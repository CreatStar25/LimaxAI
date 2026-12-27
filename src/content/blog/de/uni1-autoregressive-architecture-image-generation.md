---
title: "Was autoregressive Generierung in Luma Uni-1 bedeutet"
description: "Ein verständlicher Leitfaden zu Sequenz, Kontext und Bildbearbeitung in Uni-1, mit einem Beispiel aus dem Stillleben, das Modelldesign und sichtbare Ergebnisse voneinander trennt."
tags: ["Autoregressive Modelle", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "de"
updatedDate: "2026-12-27"
---

Wenn Sie ein rotes Buch unter einer blauen Tasse anfordern, leistet das Wort „unter" genauso viel Arbeit wie die Farbnamen. Es legt eine Beziehung fest, die das Ergebnis zeigen muss.

## Was der Fachbegriff bedeutet

[Lumas technische Beschreibung](https://lumalabs.ai/uni-1/tech-specs) identifiziert ein autoregressives Design. Vereinfacht gesagt wird jedes nächste Element unter Verwendung des Kontexts vorhergesagt, der im Sequenzverlauf bereits verfügbar ist. Dieser Kontext kann Repräsentationen sowohl von Sprache als auch von Bildern umfassen.

Eine Analogie aus dem Text hilft weiter. Nach „die Tasse steht auf dem" sind mehrere Endungen noch möglich. Ein Foto eines bestimmten roten Buchs als Eingabe liefert zusätzlich Informationen über das Objekt, das Sie meinen. Diese Analogie legt nicht die Reihenfolge fest, in der einzelne Pixel erscheinen.

## Probieren Sie einen Beziehungstest

> Platzieren Sie eine blaue Keramik-Tasse auf einem geschlossenen roten Buch. Die vordere Kante des Buchs soll einen kleinen Teil eines gelben Bleistifts verdecken, der dahinter liegt.

Zeichnen Sie die Seitenansicht zuerst auf Papier. Welches Objekt trägt die Tasse? Welche Kante soll verschwinden? Ändern Sie nun nur „dahinter" in „davor" und prüfen Sie den Bleistift.

Wenn sich der Bleistift nie bewegt, haben Sie etwas über diese Anfrage gelernt. Ein Bildpaar allein kann die interne Repräsentation nicht aufdecken und nicht beweisen, warum es gescheitert ist. Für einen anderen Test können Sie [zwei Referenzen mit Rollen versehen](/de/uni1-transformer-reshapes-image-generation/).
