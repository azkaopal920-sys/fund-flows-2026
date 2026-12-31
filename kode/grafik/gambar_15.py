"""Gambar 15 (hlm 10) | Imbal hasil tiga bulan sebelumnya dan arus bulan berikutnya, 46 bulan."""
from gaya import *

_, _, persen, r = arus_dana()
x = (r.pendapatan_tetap.rolling(3).sum().shift(1) * 100).reindex(persen.index)
g = Gambar(640, 330)
for kiri, kanan, kolom, nama, warna, ket in ((28.8, 323.95, "pendapatan_tetap", "Pendapatan tetap", MERAH, "garis curam, arus ikut imbal hasil"),
                                             (341.65, 636.8, "terproteksi", "Terproteksi", KELABU, "garis hampir datar")):
    d = pd.DataFrame({"x": x, "y": persen[kolom]}).dropna()
    ax = g.bidang(kiri, 24.75, kanan, 275.55, (-2.19, 4.19), (-9.05, 13), (-5, 5, 10))
    ax.axhline(0, color="#8A7F80", lw=.9, zorder=0)
    baru = d.index >= "2026"
    ax.scatter(d.x[~baru], d.y[~baru], s=47, color=warna, alpha=.35, lw=0)
    ax.scatter(d.x[baru], d.y[baru], s=55, color=warna, lw=0)
    m, c = np.polyfit(d.x, d.y, 1)
    ax.plot([-2, 4], [m * -2 + c, m * 4 + c], color=warna, lw=2.4)
    sumbu_x(ax, (-2, 0, 2, 4), ("−2", "0", "2", "4"))
    g.teks((kiri + kanan) / 2, 313, "Imbal hasil 3 bulan sebelumnya (%)", "black", 13, ha="center")
    g.teks(kiri, 19, nama, warna, tebal=True)
    g.teks(kiri + 9.5, 49, ket, warna, 12.5)
    if kolom == "pendapatan_tetap": sumbu_y(ax, (-5, 0, 5, 10), jarak=4)
g.teks(320, 263, "titik gelap = 2026", "#625A5B", 12.5, ha="right")
g.simpan("Hal10_Gambar15")
