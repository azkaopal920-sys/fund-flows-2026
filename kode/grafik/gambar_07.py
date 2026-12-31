"""Gambar 7 (hlm 6) | Imbal hasil dan arus uang reksa dana pendapatan tetap per tahun."""
from gaya import *

arus, _, _, r = arus_dana()
tahun = ["2023", "2024", "2025", "2026"]
uang = arus.pendapatan_tetap.groupby(arus.index.str[:4]).sum()[tahun]
r = r[:"2026-11"]
imbal = ((1 + r.pendapatan_tetap).groupby(r.index.str[:4]).prod() - 1)[tahun] * 100   # 2023 = 4,349, ditulis +4,3
g = Gambar(640, 230)
for kiri, kanan, s, batas, judul, n in ((3.2, 304.9, imbal, (-3.06, 9.8), "Imbal hasil (%)", 1),
                                        (335.1, 636.8, uang, (-73.5, 107.5), "Arus uang (Rp triliun)", 0)):
    ax = g.bidang(kiri, 27.6, kanan, 202.4, (-.48, 3.48), batas)
    ax.spines["bottom"].set_visible(False)
    ax.bar(range(4), s, .6, color=[tua(v, s.max(), abu=n == 1) for v in s])
    ax.axhline(0, color=SUMBU, lw=1.2)
    for i, v in enumerate(s):
        label(ax, i, v, angka(v, n, True), geser=(0, 7 if v > 0 else -17))
    sumbu_x(ax, range(4), ["2023", "2024", "2025", "2026*"], jarak=16.5)
    g.teks(kiri, 22, judul, tebal=True)
g.simpan("Hal06_Gambar07")
