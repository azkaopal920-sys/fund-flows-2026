"""Gambar 3 (hlm 4) | Perubahan dana kelolaan per jenis reksa dana, Desember 2025 ke November 2026 (Rp triliun)."""
from gaya import *

NAMA = {"rd_pendapatan_tetap": "Pendapatan tetap", "rd_saham": "Saham", "rd_pasar_uang": "Pasar uang", "rd_sukuk": "Sukuk",
        "rd_indeks": "Indeks", "rd_etf": "ETF", "rd_campuran": "Campuran", "rd_global": "Global", "rd_terproteksi": "Terproteksi"}
d = data_bulanan()
s = (d.loc["2026-11"] - d.loc["2025-12"])[list(NAMA)].astype(float).sort_values(ascending=False)
g = Gambar(640, 320)
ax = g.bidang(1.28, 1.6, 638.72, 318.4, (-78, 32), (-.77, 8.77))
ax.spines["bottom"].set_visible(False)
for i, (k, v) in enumerate(s.items()):
    utama = k == "rd_pendapatan_tetap"
    ax.barh(i, v, .66, color="#BDB6B6" if v > 0 else tua(abs(v) ** .8, 51.4 ** .8))
    ax.annotate(NAMA[k], (0, i), xycoords=("axes fraction", "data"), xytext=(0, -5), textcoords="offset points",
                color=MERAH if utama else TEKS, fontweight="bold" if utama else "normal")
    label(ax, v, i, angka(v, 1, True), "white" if utama else TEKS, geser=((7, -5) if v > 0 or utama else (-7, -5)),
          ha="left" if v > 0 or utama else "right")
ax.axvline(0, color=SUMBU, lw=1.2)
g.simpan("Hal04_Gambar03")
