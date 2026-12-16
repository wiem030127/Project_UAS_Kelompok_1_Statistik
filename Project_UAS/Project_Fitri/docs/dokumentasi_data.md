# Dokumentasi Pengolahan Data (Anggota 2 - Fitri)
- Sumber: data/Topik05_raw.csv (dari sheet Data_Mentah, 30 baris, 7 kolom)
- Pemeriksaan: nilai kosong = 0, duplikat = 0, Run 1-30 unik (script 02_descriptive.py)
- Pembersihan: tidak ada baris yang dibuang; hasil disimpan sebagai data/Topik05_clean.csv
- Outlier (aturan 1,5 x IQR): lihat output/tables/deskriptif_waktu.csv dan deskriptif_rasio.csv; outlier tidak dihapus
- Statistik: n, mean, median, SD, varians, min, Q1, Q3, maks, IQR, skewness, 95% CI (distribusi t)
- Grafik: output/figures (boxplot waktu & rasio, histogram, rata-rata + 95% CI, trade-off) 