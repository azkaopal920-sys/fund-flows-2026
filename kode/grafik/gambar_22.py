"""Gambar 22 (hlm 14) | Penarikan kalau yield naik, empat model (Rp triliun, keluaran kode/03_simulasi_yield.py)."""
from gaya import *

d = pd.read_csv(HASIL / "simulasi_yield.csv")
KOLOM, X, SKALA, GELAP = ["naik_0,5", "naik_1", "naik_1,5"], (196, 344, 492), 2.88, "#60171E"
baris = [("Harga turun", "nilai yang hilang", d.iloc[4], 41, ABU)]
for i, (ket, warna) in enumerate((("tanpa 2025, plus arus bulan lalu", "#E5A3A8"), ("tanpa 2025, imbal hasil saja", MUDA),
                                  ("semua data, plus arus bulan lalu", "#A8303B"), ("semua data, imbal hasil saja", GELAP))):
    baris.append((f"Model {i + 1}", ket, d.iloc[i], 103 + 50 * i, warna))
g = Gambar(640, 312)
ax = g.kanvas()
g.teks(0, 20, "Yield naik", GELAP, tebal=True)
for x, t in zip(X, ("+0,5 poin", "+1 poin", "+1,5 poin")):
    g.teks(x, 20, t, GELAP, tebal=True)
for nama, ket, r, y, warna in baris:
    g.teks(0, y + 10, nama, ukuran=13.5, tebal=True)
    g.teks(0, y + 27, ket, "#625A5B", 11.6)
    for x, k in zip(X, KOLOM):
        ax.add_patch(plt.Rectangle((x, y), r[k] * SKALA, 26, color=warna, lw=0))
        g.teks(x + r[k] * SKALA + 5, y + 18, f"{r[k]:.0f}", tebal=True)
for y, warna, tebal in ((29.9, GELAP, 1.4), (84.6, ABU, 1), (289.3, ABU, 1)):
    ax.plot([0, 640], [y, y], color=warna, lw=tebal)
g.teks(0, 307, "Rentang penarikan", GELAP, 12.5, True)
for x, k in zip(X, KOLOM):
    g.teks(x, 307, f"Rp{d[k][:4].min():.0f}–{d[k][:4].max():.0f} T", GELAP, 13, True)
g.simpan("Hal14_Gambar22")
