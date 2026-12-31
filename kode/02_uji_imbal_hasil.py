"""Hubungan arus dana dan imbal hasil: Gambar 15-16 dan uji ketahanan (hal. 10).
Jalankan dari folder utama: python kode/02_uji_imbal_hasil.py
"""
from importlib import import_module
import numpy as np
import pandas as pd
import statsmodels.api as sm

arus = import_module("01_arus_reksadana")
AKAR = arus.AKAR
d, r, _, _, f = arus.muat()

# Imbal hasil tiga bulan sebelumnya, dalam persen
x = (r.pendapatan_tetap.rolling(3).sum().shift(1) * 100).reindex(d.index).rename("imbal3")
selisih = f.pendapatan_tetap - f.terproteksi
Y = {"Pendapatan tetap": f.pendapatan_tetap, "Terproteksi": f.terproteksi, "Selisih": selisih}
tanpa25 = ~d.index.str.startswith("2025")
ihsg3 = (100 * np.log(d.ihsg).diff()).rolling(3).sum().shift(1)
kurs3 = (100 * np.log(d.jisdor).diff()).rolling(3).sum().shift(1)
baris = []


def uji(nama, y, X, uraian):
    Z = pd.concat([y.rename("y"), X], axis=1).dropna()
    m = sm.OLS(Z.y, sm.add_constant(Z.drop(columns="y"))).fit(
        cov_type="HAC", cov_kwds={"maxlags": 3, "use_correction": True}, use_t=True)
    lo, hi = m.conf_int().loc["imbal3"]
    baris.append([uraian, nama, len(Z), m.params["imbal3"], lo, hi, m.pvalues["imbal3"], m.rsquared])


for nama, y in Y.items():
    uji(nama, y, x.to_frame(), "Utama")
    uji(nama, y[tanpa25], x[tanpa25].to_frame(), "Tanpa 2025")
    uji(nama, y, x.to_frame().assign(lalu=y.shift(1)), "Ditambah arus bulan lalu")
    uji(nama, y, x.to_frame().assign(ihsg=ihsg3), "Ditambah IHSG")
    uji(nama, y, x.to_frame().assign(bi=d.bi_rate.shift(1)), "Ditambah BI-Rate")
    uji(nama, y, x.to_frame().assign(kurs=kurs3), "Ditambah kurs")
    uji(nama, y, x.to_frame().assign(yld=d.sbn10.shift(1)), "Ditambah yield SBN")
uji("Selisih", selisih, x.to_frame().assign(pt=f.pendapatan_tetap.shift(1), tp=f.terproteksi.shift(1)),
    "Ditambah arus bulan lalu kedua produk")
uji("Campuran", f.campuran, x.to_frame(), "Utama")
for a in (0.003, 0.007):
    uji("Selisih", f.pendapatan_tetap - arus.muat(imbal_terproteksi=a)[4].terproteksi, x.to_frame(),
        f"Imbal hasil terproteksi {a:.1%}")

h = pd.DataFrame(baris, columns=["uji", "arus", "n", "koefisien", "bawah95", "atas95", "p", "r2"])
h.to_csv(AKAR / "hasil" / "uji_imbal_hasil.csv", index=False, float_format="%.4f")
print(h.round(3).to_string(index=False))
