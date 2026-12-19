"""ANGGOTA 1 (Taqwim) - System & Benchmarking Engineer
Mengubah sheet Data_Mentah (xlsx) menjadi CSV mentah, memeriksa struktur data,
dan mencatat spesifikasi lingkungan uji ke docs/spesifikasi_leptop.md
"""
import platform
import sys
from importlib.metadata import version, PackageNotFoundError

import pandas as pd
from common import XLSX, RAW_CSV, DOCS, TIME_COLS, RATIO_COLS

df = pd.read_excel(XLSX, sheet_name="Data_Mentah")
print("Ukuran data:", df.shape)

harapan = ["Run"] + TIME_COLS + RATIO_COLS
assert list(df.columns) == harapan, f"Kolom tidak sesuai: {list(df.columns)}"
assert len(df) == 30, f"Jumlah run harus 30, ditemukan {len(df)}"
print("Nilai kosong:", int(df.isna().sum().sum()))
print("Run unik   :", df['Run'].is_unique)

df.to_csv(RAW_CSV, index=False)
print("Tersimpan  :", RAW_CSV)

# ---- Spesifikasi leptop ----
def ver(pkg):
    try:
        return version(pkg)
    except PackageNotFoundError:
        return "tidak terpasang"

ram = "isi manual"
try:
    import psutil
    ram = f"{psutil.virtual_memory().total / 1024**3:.1f} GB"
except ImportError:
    pass

teks = f"""# Spesifikasi Leptop Uji

|----------------|--------------------------------------------------------------------------------------|
|    Komponen    |                                 SPESIFIKASI                                          |
|----------------|--------------------------------------------------------------------------------------|
| Sistem operasi | {platform.system()} {platform.release()} ({platform.version()}) | Windows 11 Home Single Language 64-bit (10.0, Build 26300) |
| Prosesor       | {platform.processor()} | Intel(R) Core(TM) i3-N305      |
| RAM            | {ram} | 8 GB DDR4                                                                   |
| Penyimpanan    | SSD NVMe 512 GB                                                                      |
| Python         | {sys.version.split()[0]}                                                                               |
| numpy          | {ver('numpy')}                                                                                |
| scipy          | {ver('scipy')}                                                                               |
| matplotlib     | {ver('matplotlib')}                                                                               |
| seaborn        | {ver('seaborn')}                                                                               |
|----------------|--------------------------------------------------------------------------------------|
Catatan: data waktu dan rasio kompresi berasal dari berkas
Topik05_Kompresi_Data_Mahasiswa.xlsx (sheet Data_Mentah) yang disediakan IBU dosen/mata kuliah,
bukan hasil pengukuran sendiri. Spesifikasi di atas adalah lingkungan analisis.
"""
(DOCS / "spesifikasi_lingkungan.md").write_text(teks, encoding="utf-8")
print("Tersimpan  :", DOCS / "spesifikasi_lingkungan.md")
