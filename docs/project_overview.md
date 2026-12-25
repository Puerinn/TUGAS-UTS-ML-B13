# Project Overview

**Project ID:** B13 · **Kelompok:** 9  
**Mata kuliah:** Pembelajaran Mesin (IF2116), Semester Ganjil TA 2026–2027  
**Anggota:** Dedi Sanjaya Nainggolan (231111885), Erico Adelorenzo Samosir (231112600), Andi Aziz Prasetyo (231112637)

## Judul
Karakteristik Kejadian Gempa Indonesia Berdasarkan Waktu, Lokasi, dan Magnitudo

## Ringkasan
Proyek ini mengkaji apakah kejadian gempa di Indonesia membentuk kelompok atau pola yang dapat ditemukan secara otomatis, serta fitur mana yang membawa struktur tersebut. Pendekatan yang dipakai adalah **unsupervised classical machine learning** (tanpa label, **bukan prediksi gempa**): reduksi dimensi (PCA, t-SNE, UMAP), pemilihan fitur (Laplacian Score), dan clustering (K-Means, GMM, DBSCAN, HDBSCAN, Agglomerative Ward).

Dataset berasal dari **USGS ComCat**, wilayah Indonesia (lintang −11° s.d. 6°, bujur 95° s.d. 141°), periode 2010–2025, M ≥ 4,0. Dari 30.435 kejadian mentah, setelah penyaringan negara tetangga tersisa **25.057 kejadian** dengan 7 kolom inti.

## Tujuan
1. Meringkas dimensi efektif data dan mengidentifikasi fitur yang menjelaskan variansi.
2. Menemukan kelompok gempa dan menguji apakah reduksi dimensi memperbaikinya.
3. Menguji apakah fitur waktu (bulan, jam) membentuk struktur atau hanya derau.
4. Menguji apakah struktur pada 2010–2017 bertahan pada 2018–2025 (split kronologis).
5. Memilih model final lewat tuning yang tidak membocorkan data uji, lalu menafsirkannya secara geografis/tektonik.

## Tahapan Milestone
| Milestone | Fokus | Notebook | Laporan |
|---|---|---|---|
| UTS / M1 | Perumusan masalah, EDA, baseline | `notebooks/03_preprocessing.ipynb` | `reports/final_report/` |
| M2 | Tuning & eksperimen komparatif | `notebooks/01_data_understanding.ipynb` | `reports/M2/` |
| M3 | Analisis, rekayasa & seleksi fitur | `notebooks/02_eda.ipynb` | `reports/M3/` |
| M4 | Representasi hiposenter 3D, HDBSCAN | `notebooks/04_baseline_model.ipynb` | `reports/M4/` |
| M5 | Evaluasi diagnostik & analisis kesalahan | `notebooks/05_candidate_models.ipynb` | `reports/M5/` |
| M6 | Hyperparameter tuning & pemilihan model final | `notebooks/07_hyperparameter_tuning.ipynb` | `reports/M6/` |
| M7 | Interpretasi, error analysis, robustness, reproduksi | `notebooks/09_final_model_evaluation.ipynb` | `reports/M7/` |

## Model Final & Temuan Utama
- **Model final:** K-Means, `k = 7`, `α = 1`, `n_init = 10`, `random_state = 42`, pada **hiposenter 3D (km)**; dilatih pada 2010–2017 (11.619 kejadian), diuji pada 2018–2025 (13.438 kejadian).
- Silhouette validasi **0,573 ± 0,021**, ARI stabilitas **0,994 ± 0,003**; silhouette uji **0,555** (latih 0,560).
- Cluster membentuk tujuh wilayah barat→timur; ditentukan oleh **bujur dan lintang**, kedalaman hampir tidak berperan (permutation importance surrogate RF: longitude 0,579; latitude 0,447; depth 0,002; mag/bulan/jam ≈ 0).
- Validasi eksternal kasar dengan batas lempeng PB2002: NMI model **0,673** vs pita bujur sederhana **0,572**.
- Robustness: ARI ≥ 0,963 untuk noise/penyaringan, tetapi 0,738 saat dilatih ulang pada data uji. `k = 5` dan `k = 6` lebih stabil antarperiode (ARI 0,993 vs 0,765 untuk `k = 7`).
- Fitur waktu tidak membentuk struktur bermakna; reduksi dimensi tidak memperbaiki clustering.

## Metrik Evaluasi
Karena tanpa label, evaluasi memakai metrik internal: **silhouette** (utama), Davies-Bouldin, Calinski-Harabasz, stabilitas **ARI** (bootstrap / antarperiode), persentase noise, dan ukuran cluster terbesar. "Kesalahan" didefinisikan sebagai penempatan meragukan (silhouette < 0,1).

## Struktur Repositori
Lihat `README.md`. Ringkasan: `docs/` dokumentasi, `data/` dataset, `notebooks/` eksperimen 01–09, `src/` modul helper, `experiments/` & `results/` keluaran, `models/` konfigurasi final, `reports/` laporan, `reproducibility/` pengaturan reproduksi.
