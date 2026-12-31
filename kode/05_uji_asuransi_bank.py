"""Hubungan IHSG dengan asuransi jiwa dan bank (hlm 11-12).
Jalankan dari folder utama: python kode/05_uji_asuransi_bank.py
Regresi OLS perubahan bulanan, galat baku Newey-West tiga lag. Januari 2023-Oktober 2026, 45 perubahan bulanan.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

AKAR = Path(__file__).resolve().parents[1]
d = pd.read_csv(AKAR / "data" / "data_bulanan.csv", index_col="bulan").loc[:"2026-10"]
log = lambda k: 100 * np.log(d[k]).diff()
UJI = {"Saham asuransi jiwa (%)": log("aj_saham"), "Total aset asuransi jiwa (%)": log("aj_aset"),
       "Kredit bank (%)": log("bank_kredit"), "NPL (poin persen)": d.bank_npl.diff()}
baris = []
for nama, y in UJI.items():
    Z = pd.DataFrame({"y": y, "ihsg": log("ihsg")}).dropna()
    m = sm.OLS(Z.y, sm.add_constant(Z.ihsg)).fit(cov_type="HAC", cov_kwds={"maxlags": 3, "use_correction": True}, use_t=True)
    lo, hi = m.conf_int().loc["ihsg"] * 10
    baris.append([nama, len(Z), m.params.ihsg * 10, lo, hi, m.pvalues.ihsg, m.rsquared])
h = pd.DataFrame(baris, columns=["ukuran", "n", "per_10_ihsg", "bawah95", "atas95", "p", "r2"])
h.to_csv(AKAR / "hasil" / "uji_asuransi_bank.csv", index=False, float_format="%.4f")
print(h.round(3).to_string(index=False))

# Pembanding tanpa regresi: Desember 2025 ke Oktober 2026
u = d.loc["2026-10"] / d.loc["2025-12"] - 1
print(f"IHSG {u.ihsg:.1%}, saham asuransi {u.aj_saham:.1%}, atau {10 * u.aj_saham / u.ihsg:.1f}% untuk tiap 10% IHSG")
