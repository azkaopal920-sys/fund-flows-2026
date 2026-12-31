"""Gambar 9 (hlm 7) | Arus uang dan efek harga reksa dana pendapatan tetap per bulan, 2026 (Rp triliun)."""
from gaya import *

arus, harga, _, _ = arus_dana()
a, h = arus.pendapatan_tetap["2026-01":], harga["2026-01":]
g = Gambar(640, 290)
ax = g.bidang(3.2, 2.9, 636.8, 263.9, (-.955, 10.955), (-17.3, 12.9))
ax.spines["bottom"].set_visible(False)
x = np.arange(11)
ax.bar(x - .2, a, .42, color=[tua(v, abs(a).max()) for v in a])
ax.bar(x + .22, h, .39, color=ABU)
ax.axhline(0, color=SUMBU, lw=1.2)
for i, v in enumerate(a):
    label(ax, i - .2, v, angka(v), MERAH, 13, geser=(0, 6 if v > 0 else -16))
sumbu_x(ax, x, BULAN[:11], jarak=17)
bebas = g.kanvas()
legenda(bebas, 229, 25, "Uang masuk atau keluar", MERAH)
legenda(bebas, 229, 50, "Efek harga", ABU)
g.simpan("Hal07_Gambar09")
