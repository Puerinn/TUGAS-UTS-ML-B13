# Problem Formulation

## 1. Identifikasi Proyek
| Informasi | Keterangan |
|---|---|
| Project ID | B13 |
| Topik | Karakteristik kejadian gempa berdasarkan waktu, lokasi, dan magnitudo |
| Unit observasi | Satu kejadian gempa (25.057 kejadian setelah pembersihan) |
| Target/label | **Tidak ada** (unsupervised) |
| Pendekatan | Reduksi dimensi (PCA, t-SNE, UMAP), seleksi fitur (Laplacian Score), clustering (K-Means, GMM, DBSCAN, HDBSCAN, Ward) |
| Keluaran | Tabel perbandingan model, peta cluster zona seismik, temuan fitur pembawa struktur |

## 2. Latar Belakang
Indonesia berada di pertemuan beberapa lempeng tektonik sehingga gempa terjadi hampir setiap hari dengan karakter yang beragam. Mengelompokkan gempa menurut lokasi, kedalaman, magnitudo, dan waktu membantu memahami zona seismik, memisahkan gempa dangkal dari dalam, serta menjadi dasar analisis risiko wilayah. Dengan puluhan ribu kejadian, pola umum sulit dilihat secara manual dan belum diketahui fitur mana yang benar-benar membawa struktur.

## 3. Rumusan Masalah
Gempa di Indonesia tersebar di banyak zona tektonik; belum diketahui apakah kejadian-kejadian itu membentuk kelompok yang dapat ditemukan otomatis, dan fitur apa yang membawa pola tersebut.

## 4. Pertanyaan Analisis
1. Berapa dimensi efektif data gempa, dan fitur mana yang paling banyak menjelaskan variasinya (PCA)?
2. Apakah ada kelompok gempa yang dapat ditemukan, dan apakah reduksi dimensi memperbaikinya dibanding tanpa reduksi?
3. Apakah fitur waktu (bulan, jam) membentuk struktur, atau hanya menambah derau?
4. Apakah struktur yang ditemukan pada 2010–2017 bertahan pada 2018–2025?
5. Apakah cluster berdasarkan lokasi mengikuti zona seismik dan berkaitan dengan kedalaman?

## 5. Tujuan
- Meringkas fitur kejadian gempa dengan reduksi dimensi.
- Menemukan dan mengevaluasi pola/kelompok gempa dengan clustering yang stabil.
- Menguji kontribusi fitur waktu dan kestabilan struktur antarperiode.
- Memilih satu model final berdasarkan validasi yang bebas kebocoran data uji, lalu menafsirkannya.

## 6. Kriteria Keberhasilan
Tanpa label, keberhasilan tidak diukur dengan akurasi, melainkan:
1. Baseline dan kandidat dibandingkan konsisten dengan metrik internal pada ruang yang sama (data latih dan uji).
2. Struktur dianggap bermakna bila kualitas cluster pada periode uji mendekati latih dan stabil pada bootstrap / validasi *expanding window*.
3. Cluster dapat ditafsirkan secara geografis (zona, kedalaman) dan diuji terhadap batas lempeng.
4. Hasil negatif (mis. fitur waktu tidak berstruktur) tetap sah selama didukung bukti statistik.

## 7. Batasan Masalah
- Katalog USGS dengan M ≥ 4,0 pada kotak lintang −11° s.d. 6°, bujur 95° s.d. 141°, 2010–2025; kejadian negara tetangga dikeluarkan.
- **Tidak ada prediksi gempa**; proyek hanya mendeskripsikan pola pada katalog.
- Tidak ada label kebenaran; evaluasi memakai metrik internal dan validasi eksternal kasar (PB2002).
- Split kronologis (2010–2017 latih, 2018–2025 uji) dipakai untuk mengurangi kebocoran dari gempa susulan.
