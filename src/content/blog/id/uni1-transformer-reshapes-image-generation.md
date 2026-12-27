---
title: "Cara Memberikan Peran Berbeda pada Dua Gambar Referensi di Uni-1"
description: "Pasangkan foto kursi dengan sampel kain dan tulis instruksi yang memisahkan bentuk dari tekstur. Diagnosis perubahan pada siluet dan skala material."
tags: ["Gambar referensi", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "id"
updatedDate: "2026-12-27"
---

Gunakan kursi kayu polos sebagai referensi A dan close-up kain tenun sebagai referensi B. Tujuannya adalah melapisi ulang dudukan kursi sambil tetap mempertahankan bentuk kursi yang dikenali.

[Tinjauan teknis Luma](https://lumalabs.ai/uni-1/tech-specs) menjelaskan sebuah transformer yang memproses informasi gambar dan teks secara bersamaan. Untuk membuat brief yang praktis, jelaskan secara eksplisit tujuan setiap input. Pastikan antarmuka yang Anda pilih mendukung beberapa referensi sebelum memulai.

## Beri tahu editor apa yang dikendalikan setiap referensi

> Gambar A mengendalikan bentuk kursi, sudut kamera, kaki, dan finishing kayunya. Gambar B menyediakan motif tenun dan warna hanya untuk bantalan dudukan. Biarkan sandaran tetap kayu polos. Pasang sekitar enam pengulangan pola kain melintang di dudukan.

## Diagnosis hasil

- **Kain menyebar hingga ke kaki kursi.** Crop B menjadi swatch datar tanpa tepi furnitur dan ulangi batasan hanya untuk dudukan.
- **Sandaran berubah bentuk.** Jalankan A saja dengan bantalan polos terlebih dahulu. Jika bentuknya sudah menyimpang, perbaiki pembingkaian sumber sebelum menambahkan B.
- **Motif terlihat terlalu besar.** Gunakan swatch yang menampilkan beberapa pengulangan dan sebutkan jumlah yang diinginkan melintang di bantalan.

Simpan urutan referensi bersama brief Anda. Mengganti file tanpa mengubah labelnya akan membuat eksekusi berikutnya sulit diinterpretasikan. Untuk titik awal yang lebih sederhana, coba [satu referensi dan satu perubahan permukaan](/id/luma-uni1-paradigm-revolution/).
