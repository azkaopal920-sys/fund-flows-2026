"""Gambar 1 (hlm 3) | IHSG dan yield SBN 10 tahun, harian 2026."""
from gaya import *

d = pd.read_csv(DATA / "ihsg_yield_harian_2026.csv", parse_dates=["tanggal"], index_col="tanggal")[:"2026-11-30"]
g = Gambar(640, 420)
batas = (pd.Timestamp("2025-12-26 16:00"), pd.Timestamp("2027-01-08 06:00"))
a = g.bidang(48, 25.2, 636.8, 185, batas, (4500, 9500), (5000, 7000, 9000))
b = g.bidang(48, 232.9, 636.8, 392.7, batas, (5.8, 8.1), (6, 7, 8))
for ax, s, warna, dasar, n in ((a, d.ihsg.dropna(), MERAH, 4500, 0), (b, d.sbn10.dropna(), KELABU, 5.8, 2)):
    ax.fill_between(s.index, dasar, s, color=warna, alpha=.1, lw=0)
    ax.plot(s.index, s, color=warna, lw=2.4)
    label(ax, s.index[-1], s.iloc[-1], angka(s.iloc[-1], n), warna, geser=(6, -5), ha="left")
    ax.spines["bottom"].set_linewidth(1.1)
sumbu_y(a, (5000, 7000, 9000))
sumbu_y(b, (6, 7, 8), jarak=4)
g.teks(54, 84, angka(d.ihsg.dropna().iloc[0], 0), MERAH, tebal=True)
g.teks(54, 357, angka(d.sbn10.dropna().iloc[0], 2), KELABU, tebal=True)
g.teks(48, 19, "IHSG", MERAH, tebal=True)
g.teks(48, 227, "Yield SBN 10 tahun (%)", KELABU, tebal=True)
g.teks(242, 224, "naik = harga obligasi turun", MERAH)
b.axvline(pd.Timestamp("2026-05-20"), color="#8A7F80", lw=1.1, ls=(0, (3.5, 2)))
g.teks(269, 254, "20 Mei, BI-Rate", SUMBU, 12.5, ha="right")
g.teks(269, 273, "mulai naik", SUMBU, 12.5, ha="right")
sumbu_x(b, pd.date_range("2026-01-01", periods=11, freq="MS"), BULAN[:11])
g.simpan("Hal03_Gambar01")
