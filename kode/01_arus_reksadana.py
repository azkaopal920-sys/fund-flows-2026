"""Arus dana reksa dana: Gambar 6-11 dan angka 94% (hal. 2, 6, 7, 8).
Jalankan dari folder utama: python kode/01_arus_reksadana.py
Butuh: pandas, numpy, statsmodels
"""
from pathlib import Path
import pandas as pd

AKAR = Path(__file__).resolve().parents[1]
JENIS = {"pendapatan_tetap": "rd_pendapatan_tetap", "campuran": "rd_campuran",
         "pasar_uang": "rd_pasar_uang", "terproteksi": "rd_terproteksi"}


def muat(imbal_terproteksi=0.005, geser=0.0):
    """Kembalikan data bulanan, imbal hasil, dana kelolaan, arus (Rp triliun), dan arus (% dana kelolaan awal bulan)."""
    d = pd.read_csv(AKAR / "data" / "data_bulanan.csv", index_col="bulan")
    r = pd.read_csv(AKAR / "data" / "indeks_reksadana.csv", index_col="bulan").pct_change()
    r["pendapatan_tetap"] += geser
    kelola = d[list(JENIS.values())].set_axis(list(JENIS), axis=1)
    imbal = r.reindex(d.index).assign(terproteksi=imbal_terproteksi)[list(JENIS)]
    # Arus = dana kelolaan akhir bulan - dana kelolaan awal bulan x (1 + imbal hasil)
    arus = kelola - kelola.shift(1) * (1 + imbal)
    return d, r, kelola, arus, arus / kelola.shift(1) * 100


if __name__ == "__main__":
    d, r, kelola, arus, persen = muat()
    ft = arus.pendapatan_tetap
    harga = kelola.pendapatan_tetap.shift(1) * r.pendapatan_tetap.reindex(d.index)
    susut = kelola.pendapatan_tetap["2026-11"] - kelola.pendapatan_tetap["2025-12"]
    keluar, efek = ft["2026-01":].sum(), harga["2026-01":].sum()

    arus.dropna().assign(efek_harga_pendapatan_tetap=harga).round(2).to_csv(AKAR / "hasil" / "arus_bulanan.csv")
    print(f"Penyusutan 2026   : {susut:.1f}")
    print(f"  arus keluar     : {keluar:.1f} ({keluar / susut:.0%})")
    print(f"  efek harga      : {efek:.1f} ({efek / susut:.0%})")
    k = ft["2025-01":].cumsum()
    print(f"Arus kumulatif    : puncak {k.max():.1f} pada {k.idxmax()}, akhir {k.iloc[-1]:.1f}")
    print(f"Juli-Desember 2025: {ft['2025-07':'2025-12'].sum():.1f}")
    print("Arus per tahun    :", ft.groupby(ft.index.str[:4]).sum().round(1).to_dict())

    # Pembanding OJK: arus semua jenis reksa dana dari siaran pers bulanan
    empat = arus.sum(axis=1, min_count=4)
    b = pd.concat([empat, d.rd_arus_bersih], axis=1).dropna()
    print(f"Korelasi dengan OJK: {b.corr().iloc[0, 1]:.2f} ({len(b)} bulan)")
    print(f"Empat jenis, Januari-Oktober 2026: {empat['2026-01':'2026-10'].sum():.1f}")

    print("\nKalau imbal hasil indeks meleset (poin per bulan):")
    for g in (-0.3, -0.2, -0.1, 0.1, 0.2, 0.3):
        a = muat(geser=g / 100)[3].pendapatan_tetap["2026-01":].sum()
        print(f"  {g:+.1f}: arus {a:.1f}, porsi {a / susut:.0%}")
