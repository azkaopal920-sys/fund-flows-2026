"""Gambar 23 (hlm 14) | Penarikan 2026: tebakan model dan kenyataan (keluaran kode/03_simulasi_yield.py)."""
from gaya import *

d = -pd.read_csv(HASIL / "uji_luar_sampel.csv", index_col="model").total_2026
g = Gambar(640, 128)
ax = g.kanvas()
for i, (k, nama, warna) in enumerate((("Imbal hasil saja", "Model, imbal hasil saja", PUCAT), ("Plus arus bulan lalu", "Model, plus arus bulan lalu", MUDA),
                                      ("Kenyataan", "Kenyataan", "#60171E"))):
    ax.add_patch(plt.Rectangle((179.2, 6 + 43 * i), d[k] * 8.15, 28, color=warna, lw=0))
    g.teks(172.5, 25 + 43 * i, nama, ukuran=13, tebal=k == "Kenyataan", ha="right")
    g.teks(179.2 + d[k] * 8.15 + 7, 25 + 43 * i, f"Rp{d[k]:.0f} T", ukuran=13.5, tebal=True)
g.simpan("Hal14_Gambar23")
