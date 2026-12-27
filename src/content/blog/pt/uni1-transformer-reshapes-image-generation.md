---
title: "Como atribuir funções diferentes a duas imagens de referência no Uni-1"
description: "Combine a foto de uma cadeira com uma amostra de tecido e escreva instruções que separem a forma da textura. Diagnostique alterações na silhueta e na escala do material."
tags: ["Imagens de referência", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "pt"
updatedDate: "2026-12-27"
---

Use uma cadeira de madeira simples como referência A e um close de tecido trançado como referência B. O objetivo é estofar o assento mantendo a cadeira reconhecível.

[A visão técnica do Luma](https://lumalabs.ai/uni-1/tech-specs) descreve um transformer que processa informações de imagem e texto em conjunto. Para um briefing prático, deixe explícita a finalidade de cada entrada. Verifique se a interface escolhida aceita múltiplas referências antes de começar.

## Diga ao editor o que cada referência controla

> A imagem A controla a forma da cadeira, o ângulo da câmera, as pernas e o acabamento da madeira. A imagem B fornece a trama e a cor apenas para a almofada do assento. Mantenha o encosto em madeira nua. Encaixe cerca de seis repetições do padrão do tecido ao longo do assento.

## Diagnostique o resultado

- **O tecido se espalha pelas pernas.** Recorte B para um swatch plano, sem bordas de móveis, e repita a restrição de uso apenas no assento.
- **O encosto muda de forma.** Rode A sozinho com uma almofada lisa primeiro. Se a forma já se desviar, corrija o enquadramento da fonte antes de adicionar B.
- **O padrão parece enorme.** Use um swatch que mostre várias repetições e informe a quantidade desejada ao longo da almofada.

Salve a ordem das referências junto com o seu briefing. Trocar os arquivos sem alterar os rótulos torna a próxima execução difícil de interpretar. Para um ponto de partida mais simples, experimente [uma referência e uma mudança de superfície](/pt/luma-uni1-paradigm-revolution/).
