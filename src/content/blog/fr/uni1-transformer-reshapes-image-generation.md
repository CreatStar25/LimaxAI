---
title: "Comment attribuer des rôles différents à deux images de référence dans Uni-1"
description: "Associez la photo d'une chaise à un échantillon de tissu et rédigez des instructions qui séparent la forme de la texture. Diagnostiquez les modifications de silhouette et d'échelle du matériau."
tags: ["Images de référence", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "fr"
updatedDate: "2026-12-27"
---

Utilisez une chaise en bois brut comme référence A et un gros plan d'un tissu tissé comme référence B. L'objectif est de ré-upholster l'assise tout en gardant la chaise reconnaissable.

[La présentation technique de Luma](https://lumalabs.ai/uni-1/tech-specs) décrit un transformer qui traite les informations d'image et de texte ensemble. Pour un brief pratique, rendez explicite la fonction de chaque entrée. Vérifiez que l'interface choisie accepte plusieurs références avant de commencer.

## Indiquez à l'éditeur ce que contrôle chaque référence

> L'image A contrôle la forme de la chaise, l'angle de caméra, les pieds et la finition du bois. L'image B fournit le tissage et la couleur uniquement pour le coussin d'assise. Laissez le dossier en bois nu. Ajustez environ six répétitions du motif du tissu sur l'assise.

## Diagnostiquez le résultat

- **Le tissu déborde sur les pieds.** Recadrez B en un échantillon plat sans bords de mobilier et répétez la contrainte limitée à l'assise.
- **Le dossier change de forme.** Lancez d'abord A seul avec un coussin neutre. Si la forme dérive déjà, corrigez le cadrage de la source avant d'ajouter B.
- **Le motif semble énorme.** Utilisez un échantillon montrant plusieurs répétitions et indiquez le nombre souhaité sur le coussin.

Enregistrez l'ordre des références avec votre brief. Permuter les fichiers sans modifier leurs étiquettes rend l'interprétation du lancement suivant difficile. Pour un point de départ plus simple, essayez [une seule référence et une modification de surface](/fr/luma-uni1-paradigm-revolution/).
