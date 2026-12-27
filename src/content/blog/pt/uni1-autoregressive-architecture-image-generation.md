---
title: "O que geração autorregressiva significa no Luma Uni-1"
description: "Um guia em linguagem simples sobre sequência, contexto e edições de imagem no Uni-1, com um exemplo prático que separa o design do modelo dos resultados visíveis."
tags: ["Modelos autorregressivos", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "pt"
updatedDate: "2026-12-27"
---

Quando você pede um livro vermelho embaixo de uma caneca azul, a palavra "embaixo" faz tanto trabalho quanto os nomes das cores. Ela especifica uma relação que o resultado precisa mostrar.

## O que o termo técnico significa

[A descrição técnica da Luma](https://lumalabs.ai/uni-1/tech-specs) identifica um design autorregressivo. Em termos simplificados, cada próximo elemento é previsto usando o contexto disponível anteriormente na sequência. Esse contexto pode incluir representações tanto de linguagem quanto de imagens.

Uma analogia com texto ajuda. Depois de "a caneca repousa sobre o", várias continuações ainda são possíveis. Fornecer ao sistema uma foto de um livro vermelho específico adiciona informação sobre o objeto que você quer dizer. Essa analogia não especifica a ordem em que os pixels individuais aparecem.

## Experimente um teste de relação

> Coloque uma caneca de cerâmica azul sobre um livro vermelho fechado. A borda frontal do livro deve esconder uma pequena parte de um lápis amarelo que está atrás dela.

Desenhe a vista lateral no papel primeiro. Qual objeto sustenta a caneca? Qual borda deve desaparecer? Agora mude apenas "atrás" para "na frente de" e observe o lápis.

Se o lápis nunca se move, você aprendeu algo sobre aquele pedido. Um par de imagens sozinho não consegue revelar a representação interna nem provar por que algo falhou. Para um teste diferente, [atribua funções a duas referências](/pt/uni1-transformer-reshapes-image-generation/).
