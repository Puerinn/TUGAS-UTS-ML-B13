# Run Instructions

## 1. Lingkungan
```bash
pip install -r requirements.txt
```
Versi teritorial ada di `reproducibility/environment.txt` (Python 3.12.3, NumPy 2.5.4, pandas 3.0.6, scikit-learn 1.9.1, SciPy 1.18.1, Matplotlib 3.11.2). `umap-learn` opsional.

## 2. Data
- Mentah: `data/raw/usgs_raw.csv` (30.435 kejadian × 22 kolom); bersih: `data/processed/gempa_indonesia_bersih.csv` (25.057 kejadian, SHA-256 di `reproducibility/random_state.md`); referensi tektonik: `data/external/PB2002_*.json`.
- Notebook membaca `gempa_indonesia_bersih.csv` dari **folder yang sama**; salinan sudah tersedia di `notebooks/`.
- Untuk mengunduh ulang dari USGS, ubah `PAKAI_CSV_BERSIH = False` pada `notebooks/03_preprocessing.ipynb` (perlu internet, unduhan per tahun karena batas 20.000 kejadian/permintaan). `src/data_preprocessing.py` menyediakan `download_usgs_raw()` dan `clean_usgs_region()`.

## 3. Menjalankan notebook
Jalankan dari folder `notebooks/` (atau di Colab/VS Code dengan working directory `notebooks/`) secara berurutan:

| Notebook | Isi | Prasyarat |
|---|---|---|
| `03_preprocessing.ipynb` | UTS/M1: EDA, baseline, PCA/t-SNE/UMAP | CSV |
| `01_data_understanding.ipynb` | M2: tuning & komparasi | CSV |
| `02_eda.ipynb` | M3: rekayasa & seleksi fitur | CSV |
| `04_baseline_model.ipynb` | M4: hiposenter 3D, HDBSCAN | CSV |
| `05_candidate_models.ipynb` | M5: analisis kesalahan & diagnostics | CSV |
| `07_hyperparameter_tuning.ipynb` | M6: tuning, pilih model final | CSV; menghasilkan `konfigurasi_final.json` |
| `09_final_model_evaluation.ipynb` | M7: interpretasi, robustness, reproduksi | CSV + `konfigurasi_final.json` + PB2002 (unduh otomatis) |

`06_advanced_experiments.ipynb` dan `08_model_comparison.ipynb` saat ini ringkasan/placeholder per struktur direktori; eksperimen lanjutan dan perbandingan sebenarnya ada di notebook M4–M7.

Catatan: notebook menulis tabel/gambar keluaran ke folder kerja (`notebooks/`). Salinan tabel hasil resmi tersimpan di `results/tables/`, laporan di `reports/M2`–`reports/final_report/`.

## 4. Konfigurasi & modul helper
- Model final: `models/model_config.json`, konfigurasi latih `models/final_model/konfigurasi_final.json`, dan objek K-Means terlatih `models/final_model/kmeans_k7_final.pkl` (label perlu diurutkan barat→timur dengan `west_to_east_order` dari `src/models.py`).
- Seluruh pengaturan seed, split, dan aturan pemilihan: `reproducibility/experiment_config.json` dan `reproducibility/random_state.md`.
- Fungsi siap pakai tersedia di `src/` (`data_preprocessing.py`, `feature_engineering.py`, `feature_selection.py`, `models.py`, `evaluation.py`, `visualization.py`).

## 5. Reproduksi angka
Gunakan `SEED = 42`, split kronologis 2010–2017 / 2018–2025, dan `n_init = 10` untuk K-Means. M7 memverifikasi label identik saat dilatih ulang.

Angka laporan mengikuti hasil Milestone 7 pada lingkungan `Python 3.12.3` / `scikit-learn 1.9.1` (`reproducibility/environment.txt`). Menjalankan ulang M7 pada versi `scikit-learn` atau berkas PB2002 GeoJSON yang diperbarui dapat memberi selisih kecil pada metrik turunan (mis. NMI batas subduksi 0,668 dibanding 0,673 di laporan, dan proporsi segmen dominan C4); label cluster, silhouette, ARI, dan kesimpulan utama tetap sama.
