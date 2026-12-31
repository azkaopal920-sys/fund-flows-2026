"""Gambar 6 (hlm 6) | Arus kumulatif reksa dana pendapatan tetap sejak Januari 2025 (Rp triliun)."""
from gaya import *

arus = arus_dana()[0].pendapatan_tetap["2025-01":]
k = np.r_[0, arus.cumsum()]
p, x = int(k.argmax()), np.arange(len(k))
g = Gambar(640, 340)
ax = g.bidang(35.2, 5.1, 636.8, 294.1, (0, 27.65), (0, 115), (50, 100))
ax.fill_between(x[:p + 1], k[:p + 1], color=MERAH, alpha=.16, lw=0)
ax.fill_between(x[p:], k[p:], color="#9A8F90", alpha=.2, lw=0)
ax.plot(x[p:], k[p:], color=SUMBU_Y, lw=3.4)
ax.plot(x[:p + 1], k[:p + 1], color=MERAH, lw=3.4)
ax.scatter([p, x[-1]], [k[p], k[-1]], s=95, color=[MERAH, SUMBU_Y], zorder=5)
sumbu_y(ax, (0, 50, 100), jarak=4)
sumbu_x(ax, range(1, 24, 3), ["Jan", "Apr", "Jul", "Okt"] * 2)
sumbu_x(ax, (1, 13), ("2025", "2026"), jarak=34)
g.teks(351, 39, f"Rp{k[p]:.0f} T", MERAH, 22, True)
g.teks(449, 38, "puncak, Februari 2026", MERAH)
g.teks(545, 199, f"Rp{k[-1]:.0f} T", SUMBU, tebal=True)
g.teks(545, 216, "November", SUMBU, tebal=True)
g.teks(50, 125, "Juli–Desember 2025")
g.teks(50, 142, f"Rp{arus['2025-07':'2025-12'].sum():.0f} T dalam enam bulan")
g.teks(449, 82, "Juni, penarikan")
g.teks(449, 99, f"terbesar Rp{angka(-arus.min())} T")
bebas = g.kanvas()
bebas.plot([171, 234], [148, 183], color=SUMBU_Y, lw=1.2)
bebas.plot([417, 446], [104, 98], color=SUMBU_Y, lw=1.2)
g.simpan("Hal06_Gambar06")
