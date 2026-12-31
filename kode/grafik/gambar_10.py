"""Gambar 10 (hlm 7) | 94 dari 100 kotak: bagian penyusutan yang berasal dari penarikan."""
from gaya import *

d, arus = data_bulanan().rd_pendapatan_tetap, arus_dana()[0].pendapatan_tetap
persen = round(100 * arus["2026-01":].sum() / (d["2026-11"] - d["2025-12"]))
g = Gambar(252, 252)
ax = g.kanvas()
for i in range(100):
    ax.add_patch(plt.Rectangle((1.764 + 25.2 * (i % 10), 1.764 + 25.2 * (i // 10)), 21.67, 21.67, lw=0, color=MERAH if i < persen else ABU))
g.simpan("Hal07_Gambar10")
