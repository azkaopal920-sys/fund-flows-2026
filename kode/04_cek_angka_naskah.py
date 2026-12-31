"""Mencocokkan angka di PDF dengan hitungan dari data/ dan hasil/.
Jalankan setelah 01, 02, dan 03: python kode/04_cek_angka_naskah.py     (butuh pypdfium2)
Tiap baris CEK: halaman, potongan kalimat, lalu (angka tertulis, hasil hitungan, toleransi pembulatan)."""
import csv, re, sys
from pathlib import Path
import numpy as np
import pandas as pd
import pypdfium2 as pdfium
sys.stdout.reconfigure(encoding="utf-8")
AKAR = Path(__file__).resolve().parents[1]
baca = lambda n, i, f="data": pd.read_csv(AKAR / f / n, index_col=i)
m, ix = baca("data_bulanan.csv", "bulan"), baca("indeks_reksadana.csv", "bulan").pendapatan_tetap
a = baca("arus_bulanan.csv", "bulan", "hasil"); F, E = a.pendapatan_tetap, a.efek_harga_pendapatan_tetap
h, s = baca("ihsg_yield_harian_2026.csv", "tanggal"), baca("sbn_kepemilikan_harian_2026.csv", "tanggal")
p, w = baca("sbn_posisi_tahunan.csv", "posisi"), baca("pemilik_reksadana_ksei.csv", "pemilik")
r = baca("sbn_ritel_2026.csv", "seri").penjualan_rp_triliun; u = baca("uji_imbal_hasil.csv", ["uji", "arus"], "hasil"); y = baca("simulasi_yield.csv", "model", "hasil"); t = baca("uji_luar_sampel.csv", "model", "hasil")
X, D, N, O = m.rd_pendapatan_tetap, "2025-12", "2026-11", "2026-10"
K = F["2025-01":].cumsum(); turun = X[N] - X[D]; imbal = lambda th: 100 * (ix[f"{th}-12"] / ix[f"{th - 1}-12"] - 1); okt = 100 * (m.loc[O] / m.loc[D] - 1)
arus_pu = m.rd_pasar_uang - m.rd_pasar_uang.shift(1) * (1 + baca("indeks_reksadana.csv", "bulan").pasar_uang.pct_change())
g = np.log(m[["ihsg", "aj_saham", "aj_aset"]]).diff().dropna(); peka = lambda c: 10 * np.polyfit(g.ihsg, g[c], 1)[0]
D1, B0, D2 = .0501, .501, .0051; nov = 100 * s.iloc[-1] / s.total.iloc[-1]; mod = y.drop("Harga turun")
CEK = [
 (2, "imbal hasilnya mencapai 8,2%", [(8.2, imbal(2025), D1)]), (2, "Rp98 triliun masuk", [(98, K["2026-02"], B0)]), (2, "Rp61 triliun pergi", [(61, K["2026-02"] - K[N], B0)]),
 (2, "94% uang ditarik, Rp48,1 triliun 6% efek harga, Rp3,3 triliun", [(94, 100 * F["2026-01":].sum() / turun, B0), (48.1, -F["2026-01":].sum(), D1), (6, 100 * E["2026-01":].sum() / turun, B0), (3.3, -E["2026-01":].sum(), D1)]),
 (2, "asuransi turun Rp26,5 triliun", [(26.5, w.des_2025["Asuransi"] - w.okt_2026["Asuransi"], D1)]), (2, "Milik korporasi turun Rp10,2 triliun", [(10.2, w.des_2025["Korporasi"] - w.okt_2026["Korporasi"], D1)]),
 (3, "Saham jatuh 37,6%", [(37.6, 100 - 100 * h.ihsg.iloc[-1] / h.ihsg.iloc[0], D1)]), (3, "dari 8.647 pada akhir 2025 menjadi 5.394", [(8647, h.ihsg.iloc[0], B0), (5394, h.ihsg.iloc[-1], B0)]),
 (3, "naik dari 6,12% menjadi 7,79%", [(6.12, h.sbn10.iloc[0], D2), (7.79, h.sbn10.iloc[-1], D2)]), (3, "Rp679 triliun pada Desember 2025 menjadi Rp627 triliun", [(679, m.rd_total[D], B0), (627, m.rd_total[N], B0)]),
 (4, "kehilangan Rp51,4 triliun", [(51.4, -turun, D1)]), (4, "Reksa dana saham menyusut 21,5% dan pendapatan tetap 21,0%", [(21.5, 100 - 100 * m.rd_saham[N] / m.rd_saham[D], D1), (21.0, 100 - 100 * X[N] / X[D], D1)]),
 (4, "bertambah Rp21,2 triliun", [(21.2, m.rd_terproteksi[N] - m.rd_terproteksi[D], D1)]), (4, "Rp13,1 triliun", [(13.1, m.rd_pasar_uang[D] - m.rd_pasar_uang[N], D1)]),
 (6, "Rp146 triliun pada akhir 2024 menjadi Rp258 triliun", [(146, X["2024-12"], B0), (258, X["2026-02"], B0)]), (6, "hanya Rp37 triliun", [(37, K[N], B0)]),
 (6, "Rp76 triliun masuk", [(76, F["2025-07":"2025-12"].sum(), B0)]), (6, "minus Rp4,7 triliun dan Rp1,9 triliun", [(-4.7, F["2023"].sum() if "2023" in F.index else F[F.index.str.startswith("2023")].sum(), D1), (-1.9, F[F.index.str.startswith("2024")].sum(), D1)]),
 (6, "Rp43,5 triliun keluar", [(-43.5, a.loc["2026-01":O, ["pendapatan_tetap", "campuran", "pasar_uang", "terproteksi"]].sum().sum(), D1)]),
 (7, "Rp14,3 triliun keluar", [(-14.3, F["2026-06"], D1)]), (7, "mereda menjadi Rp1,2 triliun", [(-1.2, F["2026-08"], D1)]), (7, "Rp10,1 triliun kembali keluar", [(-10.1, F[O], D1)]), (7, "ke 6,99%", [(6.99, m.sbn10["2026-08"], D2)]),
 (8, "bertambah Rp57 triliun", [(57, p.individu["2026-11-30"] - p.individu["2025-12-31"], B0)]), (8, "naik Rp107 triliun", [(107, p.individu["2024-12-31"] - p.individu["2024-01-02"], B0)]),
 (8, "dari Rp546 triliun menjadi Rp590 triliun", [(546, s.individu["2026-07-31"], B0), (590, s.individu["2026-08-31"], B0)]), (8, "terjual Rp113 triliun", [(113, r[3:].sum(), B0)]),
 (9, "asuransi berkurang 17% dan individu 10%", [(-17, 100 * (w.okt_2026["Asuransi"] / w.des_2025["Asuransi"] - 1), B0), (-10, 100 * (w.okt_2026["Individu"] / w.des_2025["Individu"] - 1), B0)]), (9, "kenaikan Rp13,8 triliun", [(13.8, w.okt_2026["Lembaga keuangan"] - w.des_2025["Lembaga keuangan"], D1)]),
 (10, "lebih rendah 1,45%", [(1.45, u.koefisien[("Utama", "Pendapatan tetap")], D2)]), (10, "0,21%", [(.21, u.koefisien[("Utama", "Terproteksi")], D2)]), (10, "0,012", [(.012, u.p[("Utama", "Selisih")], .0005)]),
 (10, "p = 0,09", [(.09, u.p[("Ditambah yield SBN", "Selisih")], D2)]), (10, "tinggal 0,53", [(.53, u.koefisien[("Tanpa 2025", "Selisih")], D2)]),
 (11, "turun 23,4%", [(-23.4, okt.aj_saham, D1)]), (11, "hanya berkurang 3,8%", [(-3.8, okt.aj_aset, D1)]), (11, "Saham mengisi 17% dari investasinya, sedangkan SBN 45%", [(17, 100 * m.aj_saham[O] / m.aj_investasi[O], B0), (45, 100 * m.aj_sbn[O] / m.aj_investasi[O], B0)]),
 (11, "Oktober jatuh 41,5%", [(-41.5, okt.ihsg, D1)]), (11, "turun sekitar 5,7%", [(5.7, peka("aj_saham"), D1)]), (11, "turun sekitar 1,2%", [(1.2, peka("aj_aset"), D1)]),
 (12, "Rp9.306 triliun", [(9306, m.bank_kredit[O], B0)]), (12, "Rp1.372 triliun", [(1372, s.bank.iloc[-1], B0)]), (12, "Total Rp7.119 triliun", [(7119, s.total.iloc[-1], B0)]),
 (13, "kredit bank tumbuh 8,4%", [(8.4, okt.bank_kredit, D1)]), (13, "menyusut 17,9%", [(-17.9, okt.rd_pendapatan_tetap, D1)]), (13, "bank memegang 19% SBN", [(19, nov.bank, B0)]),
 (14, "1,7–4,2 kali", [(1.7, (mod["naik_0,5"] / y["naik_0,5"]["Harga turun"]).min(), D1), (4.2, (mod["naik_0,5"] / y["naik_0,5"]["Harga turun"]).max(), D1)]),
 (14, "sedangkan tambahan penarikannya Rp10–25 triliun", [(10, mod.naik_1.min(), B0), (25, mod.naik_1.max(), B0)]), (14, "Rp2 sampai 34 triliun", [(2, mod.bawah80_naik_1.min(), B0), (34, mod.atas80_naik_1.max(), B0)]),
 (14, "hanya Rp19–21 triliun", [(-19, t.total_2026["Imbal hasil saja"], B0), (-21, t.total_2026["Plus arus bulan lalu"], B0)]),
 (15, "Rp244 triliun", [(244, X[D], B0)]), (15, "Porsinya 31%", [(31, 100 * F["2025-07":D].sum() / X[D], B0)]), (16, "sekitar Rp18 triliun", [(-18, arus_pu["2026-01":].sum(), B0)]),
]
# ---------------------------------------------------------------- pencocokan
pdf = pdfium.PdfDocument(next((AKAR / "kajian").glob("*.pdf")))
rapi = lambda t: re.sub(r"\s+", " ", t.replace("\ufffe", "-").replace("\u00ad", "")).replace("- ", "-")
HAL = {i + 1: rapi(p.get_textpage().get_text_range()) for i, p in enumerate(pdf)}
hasil, salah = [], 0
for hlm, kalimat, daftar in CEK:
    ada = rapi(kalimat) in HAL[hlm]
    ok = ada and all(abs(t - float(h)) <= tol for t, h, tol in daftar); salah += not ok
    hasil.append((hlm, kalimat, "; ".join(f"{t} = {float(h):.3f}" for t, h, _ in daftar), "cocok" if ok else "PERIKSA" if ada else "KALIMAT TIDAK KETEMU"))
    if not ok: print("  ", hasil[-1])
(AKAR / "hasil" / "cek").mkdir(parents=True, exist_ok=True)
with open(AKAR / "hasil" / "cek" / "cek_angka_naskah.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["halaman", "potongan_naskah", "tertulis_dan_hasil_hitung", "status"]); w.writerows(hasil)
print(len(CEK), "potongan naskah,", sum(len(d) for *_, d in CEK), "angka. Perlu diperiksa:", salah)
