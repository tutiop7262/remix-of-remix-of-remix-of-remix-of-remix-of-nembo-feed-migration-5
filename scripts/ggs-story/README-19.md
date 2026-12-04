# Slide 19 — Reflexy (2K)

Satu PNG tertanam menjadi pratinjau sekaligus unduhan:
`public/ggs-story/ggs-story-19-reflexy.png` (2160x3840, RGB), dengan `?v=` pada
`GGS_STORY_19_PNG` di `src/apps/feed/App.tsx`. Naikkan `?v=` setelah setiap perubahan.

## Bahan

- Latar, bingkai kepang, logo, dan geometri plakat sama persis dengan slide 18.
- Foto asli pemilik: `IMG_5165.jpeg`; warna kulit tidak diubah. Foto hanya di-resize,
  dipertajam ringan, dan dipotong dengan posisi vertikal 0.30 agar kaki naik sedikit,
  pergelangan kaki tidak tertutup plakat, dan jari kaki tetap terlihat.
- Lettering `Reflexy` dieja R-e-f-l-e-x-y, dibuat dengan model gambar dari lettering Massage
  slide 18 sebagai acuan: serif magenta, daun hijau, bunga lily pink, latar putih.

## Penyusunan

Jalankan `python3 scripts/ggs-story/compose19.py` dari root proyek. Skrip mengambil mask
lengkung dari perbedaan slide 17 dan 18, memasang foto refleksi, menggambar ulang plakat pada
x318/y2964, ukuran 1534x380, lalu memusatkan lettering berukuran 1001x334. Mask bagian bawah
tidak diperlebar ke seluruh bounding box agar foto tidak menimpa kepang di sudut bingkai.

Hasil sudah diperiksa secara visual: tulisan terbaca `Reflexy`, seluruhnya berada di dalam
plakat, jari kaki terlihat, dan tidak ada tulisan Massage yang tertinggal.
