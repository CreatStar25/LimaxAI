---
title: "What autoregressive generation means in Luma Uni-1"
description: "A plain-language guide to sequence, context and image edits in Uni-1, with a tabletop example that separates model design from visible results."
tags: ["Uni-1 model", "Uni-1 tutorial", "Luma AI", "AI image generation"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "en"
updatedDate: "2026-12-27"
---

When you ask for a red book underneath a blue cup, the word “underneath” does as much work as the color names. It specifies a relationship that the output has to show.

## What the technical term means

[Luma’s technical description](https://lumalabs.ai/uni-1/tech-specs) identifies an autoregressive design. In simplified terms, each next element is predicted using context available earlier in the sequence. That context can include representations of both language and pictures.

A text analogy helps. After “the cup rests on the,” several endings remain possible. Giving the system a photo of a particular red book adds information about the object you mean. This analogy does not specify the order in which individual pixels appear.

## Try a relationship test

> Place a blue ceramic cup on a closed red book. The front edge of the book should hide a small part of a yellow pencil lying behind it.

Draw the side view on paper first. Which object supports the cup? Which edge should disappear? Now change only “behind” to “in front of” and inspect the pencil.

If the pencil never moves, you have learned something about that request. A pair of images alone cannot reveal the internal representation or prove why it failed. For a different test, [assign roles to two references](/en/uni1-transformer-reshapes-image-generation/).
