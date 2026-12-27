---
title: "Cara memberikan peranan berbeza kepada dua imej rujukan dalam Uni-1"
description: "Padankan foto kerusi dengan sampel fabrik dan tulis arahan yang memisahkan bentuk daripada tekstur. Diagnose perubahan pada siluet dan skala bahan."
tags: ["Imej rujukan", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "ms"
updatedDate: "2026-12-27"
---

Gunakan kerusi kayu polos sebagai rujukan A dan gambar dekat fabrik tenun sebagai rujukan B. Matlamatnya ialah melapik semula tempat duduk sambil mengekalkan kerusi itu boleh dikenali.

[Keterangan teknikal Luma](https://lumalabs.ai/uni-1/tech-specs) menerangkan sebuah transformer yang memproses maklumat imej dan teks secara bersama. Untuk ringkasan kerja yang praktikal, nyatakan tujuan setiap input secara jelas. Pastikan antara muka yang anda pilih menerima berbilang rujukan sebelum bermula.

## Beritahu editor apa yang dikawal oleh setiap rujukan

> Imej A mengawal bentuk kerusi, sudut kamera, kaki dan kemasan kayu. Imej B membekalkan corak tenun dan warna untuk kusyen tempat duduk sahaja. Kekalkan bahagian sandaran sebagai kayu kosong. Pasang kira-kira enam ulangan corak fabrik merentasi tempat duduk.

## Diagnose hasilnya

- **Fabrik merebak ke kaki kerusi.** Potong B kepada swatch rata tanpa tepi perabot dan ulang semula kekangan tempat-duduk-sahaja.
- **Sandaran berubah bentuk.** Jalankan A bersendirian dengan kusyen polos terlebih dahulu. Jika bentuknya sudah berubah, betulkan pembingkaian sumber sebelum menambah B.
- **Coraknya kelihatan terlalu besar.** Gunakan swatch yang menunjukkan berbilang ulangan dan nyatakan bilangan yang dikehendaki merentasi kusyen.

Simpan susunan rujukan bersama ringkasan kerja anda. Menukar fail tanpa menukar labelnya menjadikan larian seterusnya sukar ditafsir. Untuk titik permulaan yang lebih mudah, cuba [satu rujukan dan satu perubahan permukaan](/ms/luma-uni1-paradigm-revolution/).
