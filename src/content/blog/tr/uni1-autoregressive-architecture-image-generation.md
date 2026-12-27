---
title: "Luma Uni-1'de otoregresif üretim ne anlama gelir"
description: "Uni-1'de dizi, bağlam ve görsel düzenlemeler için sade bir rehber; model tasarımını görünür sonuçlardan ayıran bir masa üstü örneğiyle."
tags: ["Otoregresif modeller", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "tr"
updatedDate: "2026-12-27"
---

Mavi bir fincanın altına kırmızı bir kitap koymanızı istediğinizde, "altında" kelimesi renk adları kadar iş yapar. Çıktının göstermesi gereken bir ilişkiyi tanımlar.

## Teknik terim ne anlama geliyor

[Luma'nın teknik açıklaması](https://lumalabs.ai/uni-1/tech-specs) otoregresif bir tasarım olduğunu belirtiyor. Basitleştirilmiş bir ifadeyle, dizideki her bir sonraki öğe, dizideki önceki bağlam kullanılarak tahmin ediliyor. Bu bağlam hem dil hem de görsel temsilleri içerebilir.

Bir yazı örneği yardımcı olur. "Fincan duruyor" ifadesinden sonra birden fazla tamamlanma olasılığı kalır. Sisteme belirli kırmızı bir kitabın fotoğrafını vermek, kastettiğiniz nesne hakkında bilgi ekler. Bu benzetme, piksellerin hangi sırayla göründüğünü belirtmez.

## Bir ilişki testi deneyin

> Kapalı kırmızı bir kitabın üzerine mavi seramik bir fincan koyun. Kitabın ön kenarı, arkasında yatan sarı bir kalemin küçük bir kısmını gizlemeli.

Önce yan görünüşü kâğıda çizin. Hangi nesne fincanı taşıyor? Hangi kenar kaybolmalı? Şimdi yalnızca "arkasında" ifadesini "önünde" olarak değiştirin ve kalemi inceleyin.

Kalem hiç kıpırdamıyorsa, o istek hakkında bir şey öğrenmişsiniz demektir. Yalnızca bir görsel çifti iç temsili ortaya çıkaramaz veya başarısızlığın nedenini kanıtlayamaz. Farklı bir test için [iki referansa rol atayın](/tr/uni1-transformer-reshapes-image-generation/).
