"""Simulasi kenaikan yield dan uji luar sampel: Gambar 22-23 (hal. 14).
Jalankan dari folder utama: python kode/03_simulasi_yield.py (sekitar satu menit karena bootstrap)
"""
from importlib import import_module
import numpy as np
import pandas as pd

arus = import_module("01_arus_reksadana")
AKAR = arus.AKAR
d, r, kelola, F, f = arus.muat()
imbal = (r.pendapatan_tetap * 100).reindex(d.index)
nab = kelola.pendapatan_tetap


def ols(y, X):
    return np.linalg.lstsq(np.column_stack([np.ones(len(y))] + list(X)), np.asarray(y), rcond=None)[0]


# 1. Kepekaan imbal hasil terhadap perubahan yield (bulan yang sama dan satu bulan sesudahnya)
dy = d.sbn10.diff()
Z = pd.DataFrame({"r": imbal, "dy": dy, "dy1": dy.shift(1)}).dropna()
harga = ols(Z.r, [Z.dy, Z.dy1])

# 2. Empat model arus: dengan/tanpa 2025, dengan/tanpa arus bulan lalu
A = pd.DataFrame({"f": f.pendapatan_tetap, "r3": (r.pendapatan_tetap.rolling(3).sum().shift(1) * 100).reindex(d.index),
                  "lalu": f.pendapatan_tetap.shift(1)}).dropna()
B = A[~A.index.str.startswith("2025")]
MODEL = {"Model 4 (semua data, imbal hasil saja)": (A, ["r3"]), "Model 3 (semua data, plus arus bulan lalu)": (A, ["r3", "lalu"]),
         "Model 2 (tanpa 2025, imbal hasil saja)": (B, ["r3"]), "Model 1 (tanpa 2025, plus arus bulan lalu)": (B, ["r3", "lalu"])}


def jalur(b, naik, c, bulan=6):
    """Arus dan efek harga kumulatif (Rp triliun) selama enam bulan setelah yield naik."""
    n, l, R, total, efek = nab.iloc[-1], f.pendapatan_tetap.iloc[-1], list(imbal.iloc[-2:]), 0, 0
    for h in range(1, bulan + 1):
        R.append(c[0] + (c[1] * naik if h == 1 else 0) + (c[2] * naik if h == 2 else 0))
        a = b[0] + b[1] * sum(R[-4:-1] if len(R) >= 4 else R[:-1]) + (b[2] * l if len(b) > 2 else 0)
        total += a / 100 * n
        efek += R[-1] / 100 * n
        n *= 1 + (R[-1] + a) / 100
        l = a
    return np.array([total, efek])


def dampak(b, naik, c):
    return -(jalur(b, naik, c) - jalur(b, 0, c))


rng = np.random.default_rng(7)


def blok(W):
    i = np.concatenate([np.arange(k, k + 3) for k in rng.integers(0, len(W) - 2, len(W) // 3 + 1)])[:len(W)]
    return W.iloc[i]


# 3. Skenario dan interval 80% (bootstrap blok tiga bulan, 3.000 kali per model)
baris = []
for nama, (W, var) in MODEL.items():
    b = ols(W.f, [W[v] for v in var])
    ulang = []
    for _ in range(3000):
        w, z = blok(W), blok(Z)
        ulang.append(dampak(ols(w.f, [w[v] for v in var]), 1, ols(z.r, [z.dy, z.dy1]))[0])
    lo, hi = np.percentile(ulang, [10, 90])
    baris.append([nama] + [dampak(b, y, harga)[0] for y in (0.5, 1, 1.5)] + [lo, hi])
s = pd.DataFrame(baris, columns=["model", "naik_0,5", "naik_1", "naik_1,5", "bawah80_naik_1", "atas80_naik_1"]).iloc[::-1].reset_index(drop=True)
s.loc[len(s)] = ["Harga turun"] + [dampak(ols(A.f, [A.r3]), y, harga)[1] for y in (0.5, 1, 1.5)] + [np.nan, np.nan]
s.to_csv(AKAR / "hasil" / "simulasi_yield.csv", index=False, float_format="%.2f")
print(s.round(1).to_string(index=False))

# 4. Uji luar sampel: dilatih sampai 2025, menebak Januari-November 2026
latih, uji = A[:"2025-12"], A["2026-01":]
awal = nab.shift(1)[uji.index]
baris = [["Kenyataan", F.pendapatan_tetap["2026-01":].sum(), np.nan]]
for nama, var in (("Imbal hasil saja", ["r3"]), ("Plus arus bulan lalu", ["r3", "lalu"])):
    b = ols(latih.f, [latih[v] for v in var])
    t = b[0] + sum(b[i + 1] * uji[v] for i, v in enumerate(var))
    baris.append([nama, (t * awal / 100).sum(), ((t - uji.f) * awal / 100).abs().mean()])
u = pd.DataFrame(baris, columns=["model", "total_2026", "rata_meleset_per_bulan"])
u.to_csv(AKAR / "hasil" / "uji_luar_sampel.csv", index=False, float_format="%.2f")
print()
print(u.round(1).to_string(index=False))
