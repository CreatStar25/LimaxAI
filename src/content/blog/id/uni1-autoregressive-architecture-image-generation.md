---
title: "Apa yang dimaksud dengan generasi autoregresif di Luma Uni-1"
description: "Panduan bahasa sederhana tentang urutan, konteks, dan pengeditan gambar di Uni-1, dengan contoh meja yang memisahkan desain model dari hasil yang terlihat."
tags: ["Model autoregresif", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "id"
updatedDate: "2026-12-27"
---

Ketika Anda meminta sebuah buku merah di bawah cangkir biru, kata "di bawah" melakukan pekerjaan yang sama pentingnya dengan nama warna. Kata itu menentukan sebuah hubungan yang harus ditampilkan oleh keluaran model.

## Apa arti istilah teknis tersebut

[Deskripsi teknis dari Luma](https://lumalabs.ai/uni-1/tech-specs) mengidentifikasi sebuah desain autoregresif. Dalam istilah yang disederhanakan, setiap elemen berikutnya diprediksi menggunakan konteks yang tersedia sebelumnya dalam urutan tersebut. Konteks itu dapat mencakup representasi baik bahasa maupun gambar.

Analogi teks bisa membantu. Setelah "cangkir itu terletak di atas," beberapa akhir kalimat masih mungkin. Memberikan sistem sebuah foto buku merah tertentu menambahkan informasi tentang objek yang Anda maksud. Analogi ini tidak menentukan urutan munculnya piksel-piksel individual.

## Coba uji hubungan spasial

> Letakkan cangkir keramik biru di atas buku merah yang tertutup. Tepi depan buku harus menyembunyikan sebagian kecil pensil kuning yang terletak di belakangnya.

Gambar tampak samping di kertas terlebih dahulu. Objek mana yang menopang cangkir? Tepi mana yang seharusnya terlihat tersembunyi? Sekarang ubah hanya kata "di belakang" menjadi "di depan" dan periksa pensilnya.

Jika pensil tidak pernah bergeser, Anda telah mempelajari sesuatu tentang permintaan tersebut. Sepasang gambar saja tidak dapat mengungkap representasi internal atau membuktikan mengapa hal itu gagal. Untuk uji coba yang berbeda, [berikan peran pada dua referensi](/id/uni1-transformer-reshapes-image-generation/).
