---
title: "Wie man zwei Referenzbildern in Uni-1 unterschiedliche Rollen zuweist"
description: "Kombinieren Sie ein Stuhlfoto mit einer Stoffprobe und formulieren Sie Anweisungen, die Form und Textur voneinander trennen. Analysieren Sie Veränderungen an Silhouette und Materialmaßstab."
tags: ["Referenzbilder", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "de"
updatedDate: "2026-12-27"
---

Verwenden Sie einen schlichten Holzstuhl als Referenz A und eine Nahaufnahme eines gewebten Stoffes als Referenz B. Ziel ist es, die Sitzfläche neu zu bezogen, während der Stuhlkörper wiedererkennbar bleibt.

[LLumas technischer Überblick](https://lumalabs.ai/uni-1/tech-specs) beschreibt einen Transformer, der Bild- und Textinformationen gemeinsam verarbeitet. Für ein praxisnahes Briefing machen Sie den Zweck jedes Eingabematerials explizit. Prüfen Sie vorab, ob Ihre gewählte Oberfläche mehrere Referenzen akzeptiert.

## Teilen Sie dem Editor mit, was jede Referenz steuert

> Bild A steuert die Stuhlform, den Kamerawinkel, die Beine und die Holzoberfläche. Bild B liefert Webstruktur und Farbe ausschließlich für das Sitzkissen. Die Rückenlehne bleibt unbezogen aus Holz. Passen Sie etwa sechs Wiederholungen des Stoffmusters über die Sitzfläche.

## Das Ergebnis analysieren

- **Der Stoff breitet sich auf den Beinen aus.** Schneiden Sie B auf eine flache Stoffprobe ohne Möbelkanten zu und wiederholen Sie die Beschränkung auf die Sitzfläche.
- **Die Rückenlehne verändert ihre Form.** Führen Sie zunächst nur A mit einem schlichten Kissen aus. Weicht die Form bereits ab, korrigieren Sie die Bildausrichtung der Quelle, bevor Sie B hinzufügen.
- **Das Muster wirkt riesig.** Verwenden Sie eine Probe mit mehreren Wiederholungen und geben Sie die gewünschte Anzahl über dem Kissen an.

Dokumentieren Sie die Referenzreihenfolge in Ihrem Briefing. Wer die Dateien austauscht, ohne die Bezeichnungen anzupassen, erschwert die Auswertung des nächsten Laufs. Für einen einfacheren Einstieg eignet sich [eine Referenz und eine Oberflächenänderung](/de/luma-uni1-paradigm-revolution/).
