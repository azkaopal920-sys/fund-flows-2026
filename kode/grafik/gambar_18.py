"""Gambar 18 (hlm 11) | Isi investasi asuransi jiwa, Oktober 2026."""
from gaya import *

d = data_bulanan().loc["2026-10"]
isi = {"SBN": d.aj_sbn, "Saham": d.aj_saham, "Reksa dana": d.aj_reksadana}
isi["Lainnya"] = d.aj_investasi - sum(isi.values())
donat("Hal11_Gambar18", isi, f"Rp{d.aj_investasi:.0f} T", "Oktober 2026", tinggi=283)
