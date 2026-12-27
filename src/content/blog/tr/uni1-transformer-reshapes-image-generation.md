---
title: "Uni-1'de iki referans görselini farklı rollerle nasıl kullanırsınız"
description: "Bir sandalye fotoğrafını bir kumaş örneğiyle eşleştirin ve biçimi dokudan ayıran talimatlar yazın. Silüet ve malzeme ölçeğindeki değişimleri teşhis edin."
tags: ["Referans görseller", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "tr"
updatedDate: "2026-12-27"
---

Sade bir ahşap sandalyeyi referans A, dokunmuş bir kumaşın yakın çekimini ise referans B olarak kullanın. Amaç, sandalyeyi tanınabilir tutarak oturma yüzeyini yeniden döşemektir.

[Luma'nın teknik genel bakışı](https://lumalabs.ai/uni-1/tech-specs), görüntü ve metin bilgisini birlikte işleyen bir transformer modelini tanımlıyor. Pratik bir brifing için her girdinin amacını açıkça belirtin. Başlamadan önce seçtiğiniz arayüzün birden fazla referansı kabul ettiğini kontrol edin.

## Düzenleyiciye her referansın neyi kontrol ettiğini anlatın

> A görüntüsü sandalyenin biçimini, kamera açısını, ayakları ve ahşap yüzeyini kontrol eder. B görüntüsü yalnızca oturma yastığı için dokuma deseni ve renk sağlar. Sırtlığı çıplak ahşap bırakın. Kumaş deseninden oturma yüzeyine yaklaşık altı tekrar sığacak şekilde yerleştirin.

## Sonucu teşhis edin

- **Kumaş ayaklara yayılıyor.** B'yi mobilya kenarları olmayan düz bir numuneye kırpın ve yalnızca oturma yüzeyi kısıtlamasını tekrarlayın.
- **Sırtlığın biçimi değişiyor.** Önce yalnızca A'yı düz bir yastıkla çalıştırın. Biçim zaten kayıyorsa, B'yi eklemeden önce kaynak karelemeyi düzeltin.
- **Desen devasa görünüyor.** Birden fazla tekrar gösteren bir numune kullanın ve yastık üzerindeki istenen tekrar sayısını belirtin.

Referans sırasını brifinginizle birlikte kaydedin. Dosyaları etiketlerini değiştirmeden değiştirmek, sonraki çalıştırmayı yorumlamayı zorlaştırır. Daha basit bir başlangıç noktası için [tek referans ve tek yüzey değişikliği](/tr/luma-uni1-paradigm-revolution/) deneyin.
