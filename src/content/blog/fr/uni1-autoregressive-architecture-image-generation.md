---
title: "Ce que la génération autorégressive signifie dans Luma Uni-1"
description: "Un guide en langage clair sur la séquence, le contexte et les retouches d'image dans Uni-1, avec un exemple de mise en scène qui distingue la conception du modèle des résultats observables."
tags: ["Modèles autorégressifs", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "fr"
updatedDate: "2026-12-27"
---

Lorsque vous demandez un livre rouge sous une tasse bleue, le mot « sous » fait autant de travail que les noms de couleurs. Il spécifie une relation que le résultat doit montrer.

## Ce que signifie le terme technique

[La description technique de Luma](https://lumalabs.ai/uni-1/tech-specs) identifie une conception autorégressive. En termes simplifiés, chaque élément suivant est prédit à partir du contexte disponible précédemment dans la séquence. Ce contexte peut inclure des représentations à la fois du langage et des images.

Une analogie textuelle éclaire le propos. Après « la tasse repose sur le », plusieurs fins restent possibles. Fournir au système la photo d'un livre rouge particulier ajoute une information sur l'objet que vous visez. Cette analogie ne précise pas l'ordre dans lequel les pixels individuels apparaissent.

## Testez un test de relation

> Placez une tasse en céramique bleue sur un livre rouge fermé. Le bord avant du livre doit masquer une petite partie d'un crayon jaune posé derrière lui.

Dessinez d'abord la vue de côté sur papier. Quel objet soutient la tasse ? Quel bord doit disparaître ? Ensuite, ne changez que « derrière » en « devant » et examinez le crayon.

Si le crayon ne bouge jamais, vous avez appris quelque chose sur cette demande. Une paire d'images à elle seule ne peut révéler la représentation interne ni prouver pourquoi elle a échoué. Pour un test différent, [attribuez des rôles à deux références](/fr/uni1-transformer-reshapes-image-generation/).
