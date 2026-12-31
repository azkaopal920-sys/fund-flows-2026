"""Gambar 5 (hlm 5) | Peta mudah ditarik dan mudah bergejolak. Posisi adalah penilaian penulis, bukan hasil hitungan."""
from gaya import *

# (x, y, jari-jari, warna, baris tulisan) dalam pt
TITIK = [(395.8, 62.3, 16.4, MUDA, ["Reksa dana saham"]), (395.8, 226.5, 25, MERAH, ["Reksa dana", "pendapatan tetap"]),
         (395.8, 299.4, 19.3, "#8C8586", ["Simpanan bank"]), (100.9, 116.6, 19, "#B5AEAE", ["Asuransi jiwa"]),
         (100.9, 262, 17.7, "#E3A0A4", ["Reksa dana", "terproteksi"])]
g = Gambar(640, 380)
ax = g.kanvas()
ax.plot([336, 336], [2, 340], color="#D9D3D3", lw=1.2)
ax.plot([35.2, 636.8], [171, 171], color="#D9D3D3", lw=1.2)
for ujung, pangkal in (((25.5, 8), (25.5, 336)), ((630, 351.6), (42, 351.6))):
    ax.annotate("", ujung, pangkal, arrowprops={"arrowstyle": "-|>", "color": SUMBU_Y, "lw": 1.4, "shrinkA": 0, "shrinkB": 0})
for x, y, r, warna, baris in TITIK:
    ax.add_patch(plt.Circle((x, y), r, color=warna, lw=0))
    for i, t in enumerate(baris):
        g.teks(x + (37.5 if r == 25 else 30), y + 5 + (i - (len(baris) - 1) / 2) * 17, t, tebal=True)
g.teks(399, 191, "Terlihat tenang, mudah ditinggalkan", "#C9323D", 13, True)
g.teks(336, 375, "Makin mudah ditarik nasabah", ha="center")
g.teks(15, 171, "Nilai makin mudah bergejolak", ha="center", rotation=90, rotation_mode="anchor")
g.simpan("Hal05_Gambar05")
