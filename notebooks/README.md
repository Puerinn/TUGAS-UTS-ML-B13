# Notebook B13

File-file di folder ini sempat diganti nama pas dirapikan, jadi nomor di depannya itu urutan jalan/kerjanya, bukan nomor milestone. Gampangnya: `01_data_understanding.ipynb` itu M2, bukan M1. Kalau masih ada yang nyebut `notebook_uts_gempa_B13.ipynb` di laporan atau di Colab, itu sekarang jadi `03_preprocessing.ipynb`.

| File | Buat milestone | Isi singkat |
|---|---|---|
| `01_data_understanding.ipynb` | M2 | Eksperimen komparatif beberapa model, bootstrap ARI, profil cluster, dan uji ketahanan (split latih 2010–2017 / uji 2018–2025) |
| `02_eda.ipynb` | M3 | Analisis fitur, feature engineering, seleksi fitur tanpa label (Laplacian Score), plus perbandingan beberapa konfigurasi fitur |
| `03_preprocessing.ipynb` | UTS (M1) | Notebook utama UTS: perumusan masalah, ambil/bersihin data USGS, EDA, sampai baseline dan hasil eksperimen. Dulu namanya `notebook_uts_gempa_B13.ipynb` |
| `04_baseline_model.ipynb` | M4 | Representasi hiposenter 3D (km), penyetelan HDBSCAN, perbandingan model, dan peta cluster |
| `05_candidate_models.ipynb` | M5 | Analisis diagnostik model utama: distribusi kesalahan, segmen, sensitivitas parameter, silhouette per cluster, learning curve, robustness |
| `07_hyperparameter_tuning.ipynb` | M6 | Pencarian hyperparameter pakai validasi yang nggak bocor ke data uji, pemilihan konfigurasi terbaik, evaluasi sekali di data uji |
| `09_final_model_evaluation.ipynb` | M7 | Profil cluster final, interpretasi fitur penentu, analisis kesalahan, validasi eksternal batas lempeng PB2002, robustness, dan reproducibility |

Dua file yang nggak ada di daftar milestone: `06_advanced_experiments.ipynb` cuma ringkasan M4 + M5, `08_model_comparison.ipynb` ringkasan M6 + M7. Isinya versi pendek yang nunjuk ke notebook lengkapnya, jadi kalau butuh angka atau plot detail ya buka yang 04/05 atau 07/09.

`gempa_indonesia_bersih.csv` sengaja ditaruh sini juga (salinan dari `../data/processed/`) biar notebook bisa langsung dijalankan tanpa internet. Di notebook UTS (`03`), `PAKAI_CSV_BERSIH` di sel import bagian 2.1 sudah `True` secara bawaan; kalau mau unduh ulang dari USGS baru diganti `False`. Seed tetap `42`. Tabel hasilnya biasanya keluar ke `../results/tables/`, laporannya ada di `../reports/M2` sampai `M7`.
