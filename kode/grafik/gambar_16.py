"""Gambar 16 (hlm 10) | Kenaikan arus untuk tiap 1 poin imbal hasil, selang 95% (keluaran kode/02_uji_imbal_hasil.py)."""
from gaya import *

d = pd.read_csv(HASIL / "uji_imbal_hasil.csv").query("uji == 'Utama'").set_index("arus")
g = Gambar(640, 175)
ax = g.bidang(3.2, 1.75, 636.8, 150.5, (-1.048, 2.695), (-.52, 2.64))
ax.axvline(0, color="#C9323D", lw=1.3, ls=(0, (3.5, 2)))
for i, (k, nama, warna) in enumerate((("Selisih", "Selisih keduanya", SUMBU), ("Terproteksi", "Terproteksi", KELABU), ("Pendapatan tetap", "Pendapatan tetap", MERAH))):
    r = d.loc[k]
    ax.plot([r.bawah95, r.atas95], [i, i], color=warna, lw=4)
    ax.scatter([r.koefisien], [i], s=165, color=warna, zorder=3)
    label(ax, r.koefisien, i, angka(r.koefisien, 2), warna, geser=(0, 11))
    ax.annotate(nama, (0, i), xycoords=("axes fraction", "data"), xytext=(0, -5), textcoords="offset points", color=TEKS)
sumbu_x(ax, (0, 1, 2), ("0", "1", "2"))
g.simpan("Hal10_Gambar16")
