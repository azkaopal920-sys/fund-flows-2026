# Data dan kode: Safe Funds, Restless Money

Azka, Desember 2026

## Isi

| Berkas | Isi |
|---|---|
| `data/data_bulanan.csv` | Dana kelolaan reksa dana per jenis, asuransi jiwa, bank, IHSG, yield, kurs, dan BI-Rate, Januari 2023-November 2026 |
| `data/indeks_reksadana.csv` | Indeks reksa dana Infovesta, akhir bulan |
| `data/ihsg_yield_harian_2026.csv` | IHSG dan yield SBN 10 tahun harian (Gambar 1) |
| `data/sbn_posisi_tahunan.csv` | Kepemilikan SBN pada awal 2024, akhir 2024, akhir 2025, dan 2026 (Gambar 11) |
| `data/sbn_kepemilikan_harian_2026.csv` | Kepemilikan SBN harian, Maret-November 2026 (Gambar 20 dan kotak ORI030) |
| `data/sbn_ritel_2026.csv` | Penjualan dan kupon SBN ritel per seri (Gambar 12) |
| `data/pemilik_reksadana_ksei.csv` | Nilai reksa dana menurut pemilik (Gambar 13) |
| `kode/01_arus_reksadana.py` | Arus dana, angka 94%, dan perbandingan dengan OJK (hal. 2, 6, 7) |
| `kode/02_uji_imbal_hasil.py` | Gambar 16 dan semua uji ketahanan (hal. 10) |
| `kode/03_simulasi_yield.py` | Gambar 22, Gambar 23, dan interval 80% (hal. 14) |
| `kode/04_cek_angka_naskah.py` | Mencocokkan 69 angka di PDF dengan data dan hasil |
| `kode/05_uji_asuransi_bank.py` | Hubungan IHSG dengan asuransi jiwa, kredit, dan NPL (hal. 11-12) |
| `kode/grafik/` | Kode 23 gambar, satu berkas per gambar. `jalankan_semua.py` membuat semuanya |
| `kode/Kajian_Reksa_Dana.do` | Versi Stata untuk arus dana dan regresi hal. 10 |
| `hasil/` | Keluaran kode Python, log di `hasil/log`, pengecekan di `hasil/cek` |
| `grafik/` | 23 gambar yang dipakai di PDF, PNG dan SVG. Hasil kode grafik ada di `grafik` |
| `sumber_asli/` | Berkas asli OJK dan DJPPR |
| `kajian/` | PDF final |

## Cara menjalankan

- **Python:** `pip install pandas numpy statsmodels`, lalu `python kode/01_arus_reksadana.py` (lanjutkan dengan 02 dan 03)
- **Grafik:** `python kode/grafik/jalankan_semua.py` (butuh matplotlib)
- **Stata:** sesuaikan baris `cd` dan `global`, lalu jalankan `kode/Kajian_Reksa_Dana.do`. Sudah dijalankan pada 31 Desember 2026, 17 dari 17 pengecekan cocok dengan Python. Lognya ada di `hasil/log/Kajian_Reksa_Dana.log`.

## Angka yang paling mungkin ditanyakan

**94% penyusutan berasal dari penarikan**
Dana kelolaan pendapatan tetap turun Rp51,4 triliun pada Januari-November 2026. Turunnya harga menjelaskan Rp3,3 triliun, sisanya Rp48,1 triliun dihitung sebagai uang keluar bersih. Kalau imbal hasil indeks sebenarnya 0,3 poin lebih rendah tiap bulan, porsinya masih 79%.

**1,45 kepekaan terhadap imbal hasil**
Imbal hasil tiga bulan turun 1 poin, arus bulan berikutnya lebih rendah 1,45% dari dana kelolaan (p = 0,004). Tanpa 2025 menjadi 0,71 (p = 0,008). Dengan arus bulan lalu 0,60 (p = 0,07).

**1,24 selisih dengan terproteksi**
p = 0,012. Tanpa 2025 menjadi 0,53 (p = 0,12). Dengan arus bulan lalu mengecil menjadi 0,85 (p = 0,04), atau 0,67 (p = 0,10) kalau arus bulan lalu kedua produk dimasukkan terpisah.

**Rp10-25 triliun dan Rp2-34 triliun**
Yang pertama adalah tebakan utama empat model kalau yield naik 1 poin. Yang kedua gabungan interval 80% keempat model (bootstrap blok tiga bulan, 3.000 kali per model). Guncangan baru di luar data belum ikut dihitung.

**5,7% dan 1,2% untuk asuransi jiwa**
Setiap IHSG turun 10%, nilai saham asuransi jiwa turun sekitar 5,7% (selang 95%: 4,8-6,7) dan total asetnya 1,2%. Pembanding tanpa regresi: IHSG turun 41,5% dan saham asuransi 23,4%, atau 5,6% untuk tiap 10%. Naskah versi pertama menulis 4,4% dan 1,1%. Angka itu tidak bisa dihasilkan ulang dan sudah diganti pada 30 Desember 2026.

**Rp43,5 triliun dan Rp32,5 triliun**
Yang pertama hitungan kajian ini untuk empat jenis reksa dana, Januari-Oktober 2026. Yang kedua angka OJK untuk semua jenis. Polanya mirip (korelasi 0,93 pada 16 bulan), tetapi selisih besarnya belum bisa dijelaskan sepenuhnya.

## Catatan metode

- Arus = dana kelolaan akhir bulan - dana kelolaan awal bulan x (1 + imbal hasil). Ini perkiraan bersih, bukan catatan transaksi.
- Imbal hasil memakai indeks Infovesta. Terproteksi tidak punya indeks, jadi dipakai 0,5% per bulan. Koefisiennya sama kalau diganti 0,3% atau 0,7%.
- Regresi: OLS, 46 bulan (Februari 2023-November 2026), galat baku Newey-West tiga lag.
- Model simulasi memakai 45 bulan, karena arus bulan lalu tidak tersedia untuk bulan pertama. Karena itu koefisiennya sedikit berbeda dari Gambar 16.
- Hasil menunjukkan keterkaitan, bukan hubungan sebab-akibat.

## Kolom `data_bulanan.csv`

`rd_*`: dana kelolaan reksa dana per jenis, Rp triliun. `rd_arus_bersih`: arus bersih semua jenis menurut siaran pers OJK, tersedia sejak Juli 2025 (Desember 2025 kosong; Januari, Maret, April, dan Mei 2026 dihitung dari selisih angka kumulatif). `aj_*`: asuransi jiwa konvensional, Rp triliun. `bank_kredit`: Rp triliun. `bank_npl`: persen; Januari 2023-Juni 2025 dihitung dari NPL per sektor, dan dicocokkan dengan Statistik Perbankan Indonesia (OJK). Untuk Juli 2023, OJK memuat dua angka kredit, Rp6.694,5 dan Rp6.685,5 triliun. Yang dipakai adalah yang pertama. `sbn10`, `bi_rate`: persen. `jisdor`: rupiah per dolar AS. `ihsg`: indeks.

## Kolom kepemilikan SBN

Rp triliun. `institusi_negara` memuat Bank Indonesia. `bi_bersih`: setelah operasi moneter. `individu`: dipakai di hal. 8.

## Sumber dan izin

OJK (reksa dana, asuransi, bank), DJPPR Kementerian Keuangan (SBN), KSEI (pemilik reksa dana), Bank Indonesia (BI-Rate, JISDOR), Infovesta melalui Panin Asset Management (indeks), Bareksa (SBN ritel), Investing.com dan Trading Economics (IHSG, yield).

**Sebelum mengunggah ke tempat publik:** indeks Infovesta serta data Investing.com dan Trading Economics umumnya tidak boleh disebarkan ulang. Bagikan kodenya saja, lalu cantumkan sumbernya supaya pembaca mengunduh sendiri.

## Jebakan di berkas asli

- **Asuransi jiwa OJK:** untuk Januari-Oktober 2023, isi baris tidak sesuai dengan labelnya (saham ada di baris "002.Sertifikat Deposito", SBN di baris 004, reksa dana di baris 008). Mulai November 2023 labelnya benar. `data_bulanan.csv` sudah memakai baris yang tepat di kedua masa.
- **Urutan halaman OJK 2023:** halaman 1 adalah Desember 2023, halaman 2 Januari, dan seterusnya.
- **Arus reksa dana OJK:** jumlah angka bulanan Januari-Oktober 2026 adalah -Rp19,9 triliun, sedangkan kumulatif resminya -Rp32,46 triliun. Keduanya dari OJK. Pada Juli kumulatifnya masih +Rp1,29 triliun, jadi selisihnya muncul sesudah itu. Kajian memakai angka kumulatif resmi.

## Kode grafik

Kode grafik yang pertama tidak tersimpan. Kode di `kode/grafik` ditulis ulang pada 30 Desember 2026, lalu hasilnya ditumpuk dengan gambar di PDF. Semua tulisannya sama, kecuali satu angka di Gambar 7: imbal hasil 2023 adalah 4,349%, jadi pembulatannya +4,3, bukan +4,4.

## Cek silang indeks Infovesta (31 Desember 2026)

Data indeks di kajian ini tidak selalu tepat di hari terakhir bulan. Semua hitungan diulang dengan angka akhir bulan dari halaman kinerja Panin Asset Management. Selisihnya kecil dan kesimpulannya sama, jadi naskah tidak diubah.

| Ukuran | Naskah | Indeks akhir bulan |
|---|---|---|
| Porsi penarikan 2026 | 94% | 93% |
| Uang keluar 2026 | Rp48,1 triliun | Rp47,9 triliun |
| Imbal hasil Januari-November 2026 | -1,3% | -1,4% |
| Empat jenis, Januari-Oktober 2026 | Rp43,5 triliun | Rp43,0 triliun |
| Kepekaan terhadap imbal hasil | 1,45 (p = 0,004) | 1,43 (p = 0,004) |
| Selisih dengan terproteksi | 1,24 (p = 0,012) | 1,22 (p = 0,010) |
| Tambahan penarikan kalau yield naik 1 poin | Rp10-25 triliun | Rp11-25 triliun |
| Tebakan model untuk 2026 | Rp19-21 triliun | Rp17-19 triliun |

Selisih bulanan terbesar pada 2026 ada di Oktober: Rp10,1 triliun di naskah, Rp9,5 triliun dengan indeks akhir bulan.

## Yang belum lengkap

- **Gambar 14:** total Rp633 triliun cocok dengan Statistik Publik KSEI Oktober 2026. Angka individu Desember 2025 belum dicocokkan. Gambar 5 memang penilaian penulis.
- **Yield SBN 10 tahun** baru dicek sebagian. Kredit bank Juli 2025-Oktober 2026 dicek pada bulan yang diumumkan OJK dan media.
- **Berkas asli** KSEI, Bareksa, serta IHSG dan yield harian belum tersimpan.
