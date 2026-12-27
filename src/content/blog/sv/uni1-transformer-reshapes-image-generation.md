---
title: "Så tilldelar du två referensbilder olika roller i Uni-1"
description: "Koppla en bild på en stol med ett tygprov och skriv instruktioner som separerar form från textur. Diagnostisera förändringar i siluett och materialskala."
tags: ["Referensbilder", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "sv"
updatedDate: "2026-12-27"
---

Använd en enkel stol i trä som referens A och en närbild av vävt tyg som referens B. Målet är att klä om sätet samtidigt som stolen förblir igenkännlig.

[Lumas tekniska översikt](https://lumalabs.ai/uni-1/tech-specs) beskriver en transformer som bearbetar bild- och textinformation tillsammans. För en praktisk brief gör syftet med varje indata explicit. Kontrollera att ditt valda gränssnitt accepterar flera referenser innan du börjar.

## Berätta för redigeraren vad varje referens styr

> Bild A styr stolens form, kameravinkel, ben och träfinish. Bild B levererar väven och färgen enbart till sitsdynan. Håll ryggstödet i naket trä. Fittca circa sex upprepningar av tygmönstret över sätet.

## Diagnostisera resultatet

- **Tyget sprider sig till benen.** Beskär B till en platt svajare utan möbelkanter och upprepa begränsningen om att bara sätet ska ändras.
- **Ryggstödet ändrar form.** Kör A ensam med en enkel dyn först. Om formen redan driver iväg, åtgärda bildbeskärningen i källmaterialet innan du lägger till B.
- **Mönstret ser enormt ut.** Använd en svajare som visar flera upprepningar och ange det önskade antalet över dynan.

Spara referensordningen tillsammans med din brief. Att byta filer utan att ändra deras etiketter gör nästa körning svår att tolka. Som en enklare utgångspunkt, prova [en referens och en ytaförändring](/sv/luma-uni1-paradigm-revolution/).
