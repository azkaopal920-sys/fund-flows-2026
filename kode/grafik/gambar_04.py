"""Gambar 4 (hlm 4) | Isi dana kelolaan reksa dana, Desember 2025."""
from gaya import *

d = data_bulanan().loc["2025-12"]
isi = {"Pendapatan tetap": d.rd_pendapatan_tetap, "Pasar uang": d.rd_pasar_uang, "Terproteksi": d.rd_terproteksi, "Saham": d.rd_saham}
isi["Lainnya"] = d.rd_total - sum(isi.values())
donat("Hal04_Gambar04", isi, f"Rp{d.rd_total:.0f} T", "Desember 2025")
