"""Gambar 13 (hlm 9) | Nilai reksa dana menurut pemilik, Desember 2025 dan Oktober 2026 (Rp triliun)."""
from gaya import *

d = pd.read_csv(DATA / "pemilik_reksadana_ksei.csv", index_col="pemilik")
g = Gambar(640, 310)
ax = g.bidang(1.28, 1.55, 630.4, 285.2, (-96, 300), (-.5, 4.65))
ax.spines["bottom"].set_visible(False)
for v in (0, 100, 200):
    ax.axvline(v, color=GARIS, lw=.8, zorder=0)
sumbu_x(ax, (0, 100, 200), ("0", "100", "200"), jarak=17)
WARNA = dict(zip(d.index, (TUA, "#7D121D", "#DA7E85", "#DE8A90", KELABU)))
for i, (nama, r) in enumerate(d.iloc[::-1].iterrows()):
    a, z = r.des_2025, r.okt_2026
    ax.plot([a, z], [i, i], color=WARNA[nama], alpha=.35, lw=6, solid_capstyle="butt")
    ax.scatter([a], [i], s=139, color=ABU, zorder=3)
    ax.scatter([z], [i], s=180, color=WARNA[nama], zorder=4)
    ax.annotate(nama, (0, i), xycoords=("axes fraction", "data"), xytext=(0, -5), textcoords="offset points", color=TEKS)
    kiri = nama == "Dana pensiun"   # nilainya dekat nol, jadi label dimulai dari titiknya
    label(ax, z if kiri else (a + z) / 2, i, f"{angka(z - a, 1, True)} ({'+' if z > a else '−'}{abs(z / a - 1):.0%})",
          KELABU if z > a else MERAH, 13.5, geser=(3 if kiri else 0, 12.5), ha="left" if kiri else "center")
label(ax, d.des_2025["Individu"], 4, "Des", "#625A5B", 12, False, (11, -4.5), "left")
label(ax, d.okt_2026["Individu"], 4, "Okt", MERAH, 12, False, (-12, -4.5), "right")
g.simpan("Hal09_Gambar13")
