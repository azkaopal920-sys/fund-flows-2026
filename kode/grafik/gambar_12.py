"""Gambar 12 (hlm 8) | Penjualan SBN ritel 2026 per seri dan rentang kuponnya (Rp triliun)."""
from gaya import *

d = pd.read_csv(DATA / "sbn_ritel_2026.csv")
y = d.penjualan_rp_triliun
g = Gambar(640, 280)
ax = g.bidang(3.2, 1.4, 636.8, 221.2, (-.66, 6.66), (0, 47))
ax.bar(d.index, y, .66, color=[tua(v, y.max()) for v in y])
for i, r in d.iterrows():
    label(ax, i, y[i], angka(y[i]), ukuran=15, geser=(0, 7))
    for j, t in enumerate((r.seri, BULAN[int(r.bulan[-2:]) - 1], f"{angka(r.kupon_bawah, 2)}–{angka(r.kupon_atas, 2)}%")):
        sumbu_x(ax, [i], [t], 12.5, 15.8 + 15 * j)
g.simpan("Hal08_Gambar12")
