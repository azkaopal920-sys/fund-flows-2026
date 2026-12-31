"""Gambar 11 (hlm 8) | Arus reksa dana pendapatan tetap dan perubahan SBN milik individu (Rp triliun)."""
from gaya import *

arus = arus_dana()[0].pendapatan_tetap
s = pd.read_csv(DATA / "sbn_posisi_tahunan.csv", index_col="posisi").individu
rd = [arus["2024-01":"2024-12"].sum(), arus["2025-01":"2025-12"].sum(), arus["2026-01":].sum()]
sbn = [s["2024-12-31"] - s["2024-01-02"], s["2025-12-31"] - s["2024-12-31"], s["2026-11-30"] - s["2025-12-31"]]
g = Gambar(640, 330)
ax = g.bidang(3.2, 1.65, 636.8, 328.35, (-.5, 2.5), (-93.2, 156))
ax.spines["bottom"].set_visible(False)
for geser, nilai, warna in ((-.19, rd, MERAH), (.19, sbn, KELABU)):
    ax.bar(np.arange(3) + geser, nilai, .36, color=warna)
    for i, v in enumerate(nilai):
        label(ax, i + geser, v, angka(v, 0, True), warna, 18, geser=(0, 8 if v > 0 else -21))
ax.axhline(0, color=SUMBU, lw=1.2)
for x, t in zip((108.6, 320, 531.4), ("2024", "2025", "Jan–Nov 2026")):
    g.teks(x, 322, t, tebal=True, ha="center")
bebas = g.kanvas()
legenda(bebas, 14, 20, "Arus reksa dana pendapatan tetap", MERAH, jarak=23)
legenda(bebas, 339, 20, "Perubahan SBN milik individu", KELABU, jarak=23)
g.simpan("Hal08_Gambar11")
