"""Gambar 2 (hlm 3) | BI-Rate akhir bulan, Januari sampai November 2026."""
from gaya import *

s = data_bulanan().bi_rate["2026-01":]
y = list(s) + [s.iloc[-1]]
g = Gambar(252, 150)
ax = g.bidang(2.52, 1.5, 249.48, 129, (0, 11.3), (4.2, 6.4))
ax.fill_between(range(12), 4.2, y, step="post", color=MERAH, alpha=.1, lw=0)
ax.step(range(12), y, where="post", color=MERAH, lw=2.6, solid_joinstyle="miter", solid_capstyle="butt")
for x, t in zip((4, 47, 91, 137, 178, 221), ("Jan", "Mar", "Mei", "Jul", "Sep", "Nov")):
    g.teks(x, 144, t, SUMBU, 11.5)
for x, y0, bulan in ((4, 89, "2026-01"), (60, 60, "2026-05"), (113, 31, "2026-06"), (222, 17, "2026-11")):
    g.teks(x, y0, angka(s[bulan], 2), MERAH, 12, True)
g.simpan("Hal03_Gambar02")
