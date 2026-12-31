"""Gambar 20 (hlm 12) | Pemilik SBN pada 30 November 2026. Total Rp7.119 triliun."""
from gaya import *

d = pd.read_csv(DATA / "sbn_kepemilikan_harian_2026.csv", index_col="tanggal").loc["2026-11-30"]
isi = [("Bank Indonesia", d.bi_bersih, TUA), ("Asuransi,\ndana pensiun", d.asuransi_dana_pensiun, "#A1222E"), ("Bank", d.bank, "#A92633"),
       ("Asing", d.asing, "#CD555F"), ("Individu", d.individu, "#DE898F"), ("Reksa\ndana", d.reksa_dana, "#E9B6B9")]
isi.append(("Lain", d.total - sum(v for _, v, _ in isi), ABU))
g = Gambar(640, 135)
ax, kiri = g.kanvas(), 0
for i, (nama, v, warna) in enumerate(isi):
    lebar = 640 * v / d.total
    ax.add_patch(plt.Rectangle((kiri, 74), lebar, 55, facecolor=warna, edgecolor="white", lw=2))
    sempit = nama.startswith("Reksa")
    g.teks(kiri + lebar / 2, 106 if sempit else 107, f"{v / d.total:.0%}", "white" if i < 4 else TEKS, 10.5 if sempit else 14, True, "center")
    for j, t in enumerate(reversed(nama.split("\n"))):
        g.teks(kiri + lebar / 2 + {"Individu": -4, "Reksa\ndana": 5}.get(nama, 0), 60 - 16 * j, t, ukuran=12, ha="center")
    kiri += lebar
g.simpan("Hal12_Gambar20")
