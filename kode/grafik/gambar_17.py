"""Gambar 17 (hlm 11) | Aset asuransi jiwa dan IHSG, Desember 2025 = 100."""
from gaya import *

d = data_bulanan().loc["2025-12":"2026-10"]
g = Gambar(640, 340)
ax = g.bidang(32, 3.4, 636.8, 314.5, (-.19, 12.4), (53.9, 106), (60, 80, 100))
for k, nama, warna, tulisan in (("ihsg", "IHSG", SUMBU, SUMBU), ("aj_aset", "Total aset", "#8C8586", "#8C8586"), ("aj_reksadana", "Reksa dana", MUDA, "#B85A60"),
                                ("aj_saham", "Saham", SEDANG, SEDANG), ("aj_sbn", "SBN", TUA, TUA)):
    s = d[k] / d[k].iloc[0] * 100
    ax.plot(range(11), s, color=warna, lw=2.8, ls=(0, (1, 1.65)) if k == "ihsg" else "-", dash_capstyle="butt")
    label(ax, 10, s.iloc[-1], f"{nama} {s.iloc[-1]:.0f}", tulisan, geser=(9.5, -5), ha="left")
sumbu_y(ax, (60, 80, 100), jarak=4)
sumbu_x(ax, range(0, 11, 2), ("Des", "Feb", "Apr", "Jun", "Agu", "Okt"))
g.simpan("Hal11_Gambar17")
