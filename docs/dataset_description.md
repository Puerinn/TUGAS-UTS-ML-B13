# Dataset Description

## 1. Sumber dan Parameter Pengambilan
| Informasi | Keterangan |
|---|---|
| Sumber | USGS Earthquake Catalog (ComCat), U.S. Geological Survey |
| Tautan | https://earthquake.usgs.gov/earthquakes/search/ |
| API | FDSN Event Web Service — https://earthquake.usgs.gov/fdsnws/event/1/ |
| Format | CSV |
| Wilayah | Lintang −11° s.d. 6°, bujur 95° s.d. 141° (kotak persegi) |
| Periode | 1 Januari 2010 s.d. 31 Desember 2025 |
| Magnitudo minimum | 4,0 |
| Tanggal akses | 6 Oktober 2026 |
| File kerja | `data/processed/gempa_indonesia_bersih.csv` (salinan di `notebooks/` agar notebook dapat dijalankan langsung) |

Unduhan dipecah per tahun karena batas 20.000 kejadian per permintaan. Data mentah: **30.435 kejadian, 22 kolom**, 0 duplikat `id`, seluruhnya bertipe `earthquake`.

## 2. Pembersihan
Kotak koordinat memuat sebagian Filipina, Timor Leste, Papua Nugini, Palau, Malaysia, dan Australia. Kejadian negara tetangga dibuang berdasarkan akhiran kolom `place`; perairan Indonesia (Banda Sea, Molucca Sea, dll.) dipertahankan.

**30.435 → 25.057 kejadian** (5.378 dibuang: Philippines 2.652, Timor Leste 2.605, Papua Nugini 52, Palau 37, Malaysia 11, dst.). Hanya 7 kolom inti yang dipertahankan.

## 3. Kamus Data (25.057 baris × 7 kolom)
| Kolom | Arti | Tipe | Satuan / nilai | Catatan |
|---|---|---|---|---|
| `time` | Waktu kejadian | datetime (UTC) | 2010-01-01 s.d. 2025-12-31 | Diurutkan menaik |
| `latitude` | Lintang episenter | float64 | −11,00 s.d. 5,97 (mean −2,78; std 4,17) | Negatif = selatan |
| `longitude` | Bujur episenter | float64 | 95,01 s.d. 140,97 (mean 121,10; std 12,12) | Positif = timur |
| `depth` | Kedalaman hiposenter | float64 | 0,00 s.d. 652,53 km (median 44,55; mean 77,17; std 92,76) | Nilai berulang 10,0 (4.600×) dan 35,0 km (2.006×) |
| `mag` | Magnitudo | float64 | 4,0 s.d. 7,8 (mean 4,50; std 0,39) | Skala bercampur |
| `magType` | Jenis skala magnitudo | kategorik | `mb` 23.483 (93,7%), `mww` 1.208, `mwc` 248, `mwb` 99, `mwr` 18, `m` 1 | Tidak dipakai sebagai fitur cluster |
| `place` | Keterangan lokasi | teks | mis. "161 km SSW of Singkil, Indonesia" | Dipakai hanya untuk penyaringan wilayah |

**Unit observasi:** satu kejadian gempa. **Target/label:** tidak ada (unsupervised).

## 4. Kualitas Data & Temuan
- Tidak ada nilai kosong pada ketujuh kolom inti → tidak diperlukan imputasi. 15 kolom kualitas bawaan USGS (`nst`, `gap`, `dmin`, `rms`, `horizontalError`, dll.) tidak dipakai karena banyak kosong.
- **Kedalaman berulang:** 10,0 km (18,4%) dan 35,0 km (8,0%), total ≈ 26,4% — kemungkinan nilai bawaan USGS, dapat membentuk pola semu; diuji lewat skenario ablasi.
- **Skala magnitudo bercampur** (`mb` dominan) → magnitudo tidak sepenuhnya setara antar kejadian.
- **Katalog tidak lengkap untuk M kecil:** histogram memuncak di ≈ M 4,3–4,5 → ambang M ≥ 4,3 / 4,5 diuji pada robustness.
- **Pola jam bias deteksi:** rasio max/min 1,39 (M ≥ 4), tetapi 1,33 dengan p = 0,92 (M ≥ 5).
- **Kejadian tidak independen (gempa susulan):** bulan terpadat Jan 2023 (350), Nov 2014 (294), Jul 2019 (292) vs rata-rata ≈ 130/bulan-tahun → split kronologis, bukan split acak; uji ketahanan memakai declustering Gardner-Knopoff.

## 5. Pembagian Data
| Split | Periode | Jumlah |
|---|---|---|
| Latih | 2010–2017 | 11.619 |
| Uji | 2018–2025 | 13.438 |
| (M2: latih-tuning) | 2010–2015 | 8.712 |
| (M2: validasi) | 2016–2017 | 2.907 |

## 6. Representasi Turunan
- **Set C (M1):** `latitude`, `longitude`, `log1p(depth)` distandardisasi.
- **Hiposenter 3D (km, final):** `r = 6371 − α·depth`, `x = r cos(lat) cos(lon)`, `y = r cos(lat) sin(lon)`, `z = r sin(lat)` dengan α = 1; satuan horizontal dan kedalaman sama.
- **Fitur rekayasa (M3):** `x_km`, `y_km`, `z_km`, `log_depth`, `mag`, `month_sin/cos`, `hour_sin/cos`, `log_dt`, `log_density`; statistik `log_density` dan median `log_dt` dihitung hanya dari data latih.
- **Seleksi fitur (M3):** Laplacian Score (graf 10 tetangga, sampel 4.000) + filter korelasi |r| > 0,8.
