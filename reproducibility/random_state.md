# Random State & Pengaturan Reproduksi

## Seed utama
- `SEED = 42` digunakan di seluruh notebook (numpy, K-Means, GMM, bootstrap, subsample Laplacian Score, permutation importance).
- Model final K-Means memakai `n_init = 10`; dengan `n_init = 1`, 9 dari 20 seed menghasilkan ARI < 0,95 (rata-rata 0,877), sedangkan `n_init = 10` memberi ARI rata-rata 0,999 (minimum 0,998). Jadi `n_init = 10` wajib.

## Pembagian data (kronologis)
- Latih: 2010–2017 (11.619 kejadian), Uji: 2018–2025 (13.438 kejadian).
- M2 latih-tuning 2010–2015 (8.712) / validasi 2016–2017 (2.907).
- M6 validasi *expanding window*: latih 2010–(t−1), validasi tahun t untuk t = 2013…2017 (5 lipatan); data uji 2018–2025 tidak dipakai memilih parameter.

## Model final
`{'model': 'K-Means', 'alpha': 1, 'k': 7, 'n_init': 10, 'random_state': 42, 'representasi': 'hiposenter 3D (km)', 'data_latih': '2010-2017'}` — lihat `models/model_config.json`.

Nomor cluster diurutkan dari barat ke timur berdasarkan bujur pusat cluster agar konsisten antar lintasan.

## Integritas data
- SHA-256 `data/processed/gempa_indonesia_bersih.csv`: `06cb9115630dbcbf56b828bbbdf798b30be0bcb863606770aa216dbcaeb3bbf9`
- Label identik saat model final dilatih ulang (`True`).

## Versi (M7)
Python 3.12.3 · NumPy 2.5.4 · pandas 3.0.6 · scikit-learn 1.9.1 · SciPy 1.18.1 · Matplotlib 3.11.2
