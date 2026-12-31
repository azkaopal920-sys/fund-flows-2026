* Safe Funds, Restless Money
* Azka Azfalah Nauval
* Data: folder data | Cara pakai: tekan Run (Ctrl+D) tanpa memblok baris
clear all
set more off
capture log close _all

cd "C:\path\to\fund-flows-2026"      // ganti dengan lokasi folder ini
global data "data"
global log "hasil/log"
global output "hasil/stata"

* Berhenti di sini kalau datanya belum dipindahkan
confirm file "$data/data_bulanan.csv"
capture mkdir "$output"
capture mkdir "$output/Kajian_Reksa_Dana"

log using "$log/Kajian_Reksa_Dana.log", replace text

* Pembanding otomatis: hasil Stata dicek dengan hasil Python
capture program drop cek
program define cek
    args nama hasil target tol
    if abs((`hasil') - (`target')) <= `tol' {
        display as result "COCOK | `nama' | Stata = " %9.3f (`hasil') " | Python = " %9.3f (`target')
    }
    else {
        display as error  "BEDA  | `nama' | Stata = " %9.3f (`hasil') " | Python = " %9.3f (`target')
    }
end

* ---------- 1. Gabungkan indeks dan data bulanan ----------
import delimited "$data/indeks_reksadana.csv", clear varnames(1) case(lower) asdouble
gen m = monthly(bulan, "YM")
format m %tm
tsset m
gen double r_pt  = pendapatan_tetap/L.pendapatan_tetap - 1
gen double r_cam = campuran/L.campuran - 1
gen double imbal3 = 100*(L1.r_pt + L2.r_pt + L3.r_pt)   // tiga bulan sebelumnya, persen
keep m r_pt r_cam imbal3
tempfile indeks
save "`indeks'"

import delimited "$data/data_bulanan.csv", clear varnames(1) case(lower) asdouble
gen m = monthly(bulan, "YM")
format m %tm
merge 1:1 m using "`indeks'", keep(match) nogenerate
tsset m

* ---------- 2. Arus = NAB(t) - NAB(t-1) x (1 + imbal hasil) ----------
gen double arus_pt = rd_pendapatan_tetap - L.rd_pendapatan_tetap*(1 + r_pt)
gen double arus_tp = rd_terproteksi - L.rd_terproteksi*(1 + 0.005)   // asumsi 0,5% per bulan
gen double harga_pt = L.rd_pendapatan_tetap*r_pt
gen double f_pt = 100*arus_pt/L.rd_pendapatan_tetap
gen double f_tp = 100*arus_tp/L.rd_terproteksi
gen double selisih = f_pt - f_tp
gen th = year(dofm(m))
tabstat arus_pt harga_pt, by(th) statistics(sum)     // 2026: -48,1 dan -3,3
quietly summarize arus_pt if th == 2026
cek "Arus pendapatan tetap 2026 (Rp triliun)" `=r(sum)' -48.09 0.05
quietly summarize harga_pt if th == 2026
cek "Efek harga 2026 (Rp triliun)" `=r(sum)' -3.26 0.05

* ---------- 3. Uji utama: OLS, galat baku Newey-West 3 lag ----------
newey f_pt imbal3, lag(3)
cek "Uji utama, pendapatan tetap" `=_b[imbal3]' 1.453 0.005
newey f_tp imbal3, lag(3)
cek "Uji utama, terproteksi" `=_b[imbal3]' 0.212 0.005
newey selisih imbal3, lag(3)
cek "Uji utama, selisih" `=_b[imbal3]' 1.241 0.005

* ---------- 4. Uji ketahanan ----------
gen double ihsg3 = 100*(ln(L.ihsg) - ln(L4.ihsg))
gen double kurs3 = 100*(ln(L.jisdor) - ln(L4.jisdor))
newey f_pt imbal3 L.f_pt, lag(3)
cek "Pendapatan tetap, arus bulan lalu" `=_b[imbal3]' 0.598 0.005
newey f_pt imbal3 ihsg3, lag(3)
cek "Pendapatan tetap, IHSG" `=_b[imbal3]' 1.194 0.005
newey f_pt imbal3 L.bi_rate, lag(3)
cek "Pendapatan tetap, BI-Rate" `=_b[imbal3]' 1.383 0.005
newey f_pt imbal3 kurs3, lag(3)
cek "Pendapatan tetap, kurs" `=_b[imbal3]' 2.092 0.005
newey f_pt imbal3 L.sbn10, lag(3)
cek "Pendapatan tetap, yield SBN" `=_b[imbal3]' 1.092 0.005
newey f_pt imbal3 if th != 2025, lag(3) force      // force: ada jeda setahun
cek "Pendapatan tetap, tanpa 2025" `=_b[imbal3]' 0.709 0.005
newey selisih imbal3 L.selisih, lag(3)
cek "Selisih, arus bulan lalu" `=_b[imbal3]' 0.850 0.005
newey selisih imbal3 ihsg3, lag(3)
cek "Selisih, IHSG" `=_b[imbal3]' 0.975 0.005
newey selisih imbal3 L.bi_rate, lag(3)
cek "Selisih, BI-Rate" `=_b[imbal3]' 1.204 0.005
newey selisih imbal3 kurs3, lag(3)
cek "Selisih, kurs" `=_b[imbal3]' 1.981 0.005
newey selisih imbal3 L.sbn10, lag(3)
cek "Selisih, yield SBN" `=_b[imbal3]' 1.082 0.005
newey selisih imbal3 if th != 2025, lag(3) force      // force: ada jeda setahun
cek "Selisih, tanpa 2025" `=_b[imbal3]' 0.528 0.005
* Simulasi yield dan bootstrap (hal. 14) ada di kode/03_simulasi_yield.py

display as result "SELESAI: Kajian Reksa Dana"
log close
