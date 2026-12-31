"""Gambar 19 (hlm 12) | Kredit dan NPL perbankan, Januari 2025 sampai Oktober 2026."""
from gaya import *

d = data_bulanan().loc["2025-01":"2026-10"]
x = np.arange(len(d))
g = Gambar(640, 250)
a = g.bidang(49.92, 27.5, 318.9, 225, (-1, 22), (7000, 9800), (8000, 9000))
b = g.bidang(364.6, 27.5, 633.6, 225, (-1, 22), (0, 5.6), (2, 4))
a.fill_between(x, 7000, d.bank_kredit, color=KELABU, alpha=.12, lw=0)
a.plot(x, d.bank_kredit, color=KELABU, lw=2.8)
b.plot(x, d.bank_npl, color=MERAH, lw=2.8)
b.axhline(5, color="#8A7F80", lw=1.2, ls=(0, (3.5, 2)))
for ax in (a, b):
    sumbu_x(ax, (0, 6, 12, 18), ("Jan 25", "Jul 25", "Jan 26", "Jul 26"), 12.5, 16)
sumbu_y(a, (7000, 8000, 9000))
sumbu_y(b, (0, 2, 4))
g.teks(306.5, 53, angka(d.bank_kredit.iloc[-1], 0), KELABU, tebal=True, ha="right")
g.teks(621, 138, angka(d.bank_npl.iloc[-1], 2) + "%", MERAH, tebal=True, ha="right")
g.teks(377, 67, "Batas aman pengawas 5%", "#625A5B", 12.5)
g.teks(50, 22, "Kredit (Rp triliun)", tebal=True)
g.teks(364.6, 22, "NPL gross (%)", tebal=True)
g.simpan("Hal12_Gambar19")
