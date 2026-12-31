"""Gambar 14 (hlm 9) | Pemilik reksa dana, Oktober 2026. Lainnya = total dikurangi empat pemilik terbesar."""
from gaya import *

d = pd.read_csv(DATA / "pemilik_reksadana_ksei.csv", index_col="pemilik").okt_2026
TOTAL = 633   # Rp triliun, total KSEI yang tertulis di naskah. Berbeda dari total OJK (Rp624 triliun)
isi = {k: d[k] for k in ("Individu", "Lembaga keuangan", "Asuransi", "Korporasi")}
isi["Lainnya"] = TOTAL - sum(isi.values())
donat("Hal09_Gambar14", isi, f"Rp{TOTAL} T", "Oktober 2026")
