---
title: "How to give two reference images different roles in Uni-1"
description: "Pair a chair photo with a fabric sample and write instructions that separate shape from texture. Diagnose changes in silhouette and material scale."
tags: ["Uni-1 model", "Uni-1 tutorial", "Luma AI", "AI image generation"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "en"
updatedDate: "2026-12-27"
---

Use a plain wooden chair as reference A and a close-up of woven fabric as reference B. The aim is to reupholster the seat while keeping the chair recognizable.

[Luma’s technical overview](https://lumalabs.ai/uni-1/tech-specs) describes a transformer that processes image and text information together. For a practical brief, make the purpose of each input explicit. Check that your chosen interface accepts multiple references before starting.

## Tell the editor what each reference controls

> Image A controls the chair shape, camera angle, legs and wood finish. Image B supplies the weave and color for the seat cushion only. Keep the backrest bare wood. Fit about six repeats of the fabric pattern across the seat.

## Diagnose the result

- **Fabric spreads to the legs.** Crop B to a flat swatch without furniture edges and repeat the seat-only constraint.
- **The backrest changes shape.** Run A alone with a plain cushion first. If the shape already drifts, fix the source framing before adding B.
- **The pattern looks enormous.** Use a swatch showing multiple repeats and state the desired count across the cushion.

Save the reference order with your brief. Switching the files without changing their labels makes the next run hard to interpret. For a simpler starting point, try [one reference and one surface change](/en/luma-uni1-paradigm-revolution/).
