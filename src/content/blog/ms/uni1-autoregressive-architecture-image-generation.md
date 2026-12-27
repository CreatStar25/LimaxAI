---
title: "Apa maksud penjanaan autoregresif dalam Luma Uni-1"
description: "Panduan bahasa mudah tentang urutan, konteks dan suntingan imej dalam Uni-1, dengan contoh meja yang membezakan reka bentuk model daripada hasil yang kelihatan."
tags: ["Model autoregresif", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "ms"
updatedDate: "2026-12-27"
---

Apabila anda meminta buku merah di bawah cawan biru, perkataan "di bawah" melakukan kerja yang sama pentingnya dengan nama warna. Ia menentukan suatu hubungan yang mesti ditunjukkan dalam hasil output.

## Maksud istilah teknikal

[Penerangan teknikal Luma](https://lumalabs.ai/uni-1/tech-specs) mengenal pasti reka bentuk autoregresif. Dalam istilah yang dipermudahkan, setiap elemen seterusnya diramalkan menggunakan konteks yang tersedia lebih awal dalam urutan. Konteks ini boleh merangkumi perwakilan kedua-dua bahasa dan gambar.

Analogi teks boleh membantu. Selepas "cawan itu berada di atas," beberapa pengakhiran masih mungkin. Memberikan sistem sebuah foto buku merah tertentu menambah maklumat tentang objek yang anda maksudkan. Analogi ini tidak menentukan susunan piksel individu yang muncul.

## Cuba ujian hubungan

> Letakkan cawan seramik biru di atas buku merah yang tertutup. Tepi hadapan buku itu harus menutup sebahagian kecil pensel kuning yang terletak di belakangnya.

Lukis pandangan sisi di atas kertas terlebih dahulu. Objek manakah yang menyokong cawan? Tepi manakah yang harus hilang? Sekarang tukar sahaja perkataan "di belakang" kepada "di hadapan" dan periksa pensel itu.

Jika pensel itu langsung tidak bergerak, anda telah mempelajari sesuatu tentang permintaan tersebut. Sepasang imej semata-mata tidak dapat mendedahkan perwakilan dalaman atau membuktikan sebab kegagalannya. Untuk ujian yang berbeza, [tetapkan peranan kepada dua rujukan](/ms/uni1-transformer-reshapes-image-generation/).
