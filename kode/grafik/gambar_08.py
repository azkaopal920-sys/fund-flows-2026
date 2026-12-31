"""Gambar 8 (hlm 7) | Dari Rp244,4 triliun ke Rp193,1 triliun: efek harga dan uang yang ditarik."""
from gaya import *

d, (arus, harga, _, _) = data_bulanan(), arus_dana()
awal, akhir = d.rd_pendapatan_tetap["2025-12"], d.rd_pendapatan_tetap["2026-11"]
efek, keluar = harga["2026-01":].sum(), arus.pendapatan_tetap["2026-01":].sum()
assert abs(awal + efek + keluar - akhir) < 1e-6
g = Gambar(640, 250)
ax = g.bidang(3.2, 2.5, 636.8, 220, (-.49, 3.49), (0, 284.7))
ax.bar(range(4), [awal, efek, keluar, akhir], .62, bottom=[0, awal, awal + efek, 0], color=["#BFB4B5", "#8A7F80", MERAH, "#BFB4B5"])
for i, y in enumerate((awal, awal + efek, akhir)):
    ax.plot([i + .31, i + .69], [y, y], color="#8A7F80", lw=1.1, ls=(0, (3.5, 2)))
for i, (v, y) in enumerate(((awal, awal), (efek, awal), (keluar, None), (akhir, akhir))):
    if y: label(ax, i, y, angka(v), ukuran=17, geser=(0, 8))
label(ax, 2, awal + efek + keluar / 2, angka(keluar), "white", 17, geser=(0, -6))
sumbu_x(ax, range(4), ["Desember 2025", "Efek harga", "Uang ditarik", "November 2026"], jarak=17)
g.simpan("Hal07_Gambar08")
