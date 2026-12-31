"""Gambar 21 (hlm 13) | Perubahan tiap sektor, Desember 2025 ke Oktober 2026 (%)."""
from gaya import *

d = data_bulanan()
s = (d.loc["2026-10"] / d.loc["2025-12"] - 1) * 100
g = Gambar(640, 190)
ax = g.bidang(1.92, 1.9, 638.08, 188.1, (-45.9, 14.97), (-.49, 3.48))
ax.spines["bottom"].set_visible(False)
for i, (k, nama, warna) in enumerate((("rd_pendapatan_tetap", "Reksa dana pendapatan tetap", MERAH), ("rd_total", "Dana kelolaan reksa dana", MUDA),
                                      ("aj_aset", "Total aset asuransi jiwa", "#E3A0A4"), ("bank_kredit", "Kredit bank", KELABU))):
    ax.barh(i, s[k], .6, color=warna)
    label(ax, s[k], i, angka(s[k], 1, True) + "%", ukuran=15, geser=(7 if s[k] > 0 else -7, -5), ha="left" if s[k] > 0 else "right")
    ax.annotate(nama, (0, i), xycoords=("axes fraction", "data"), xytext=(0, -5), textcoords="offset points", color=TEKS)
ax.axvline(0, color=SUMBU, lw=1.2)
g.simpan("Hal13_Gambar21")
