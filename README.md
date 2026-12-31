# Safe Funds, Restless Money

December 2026, in Indonesian. Azka Azfalah Nauval, Economics and Development Studies, Universitas Padjadjaran.
[Read the study (PDF)](kajian/) | [LinkedIn post](https://lnkd.in/p/guSJWxgA)

**Question.** Why did money that rushed into Indonesian fixed income funds in 2025 leave so quickly in 2026?

**Findings**
- Fixed income funds shrank by Rp51.4 trillion in January to November 2026. Withdrawals account for 94% of that, and falling bond prices for 6%.
- When the three-month return drops by 1 point, next month's flow is lower by 1.45% of assets (p = 0.004). The result leans heavily on the 2025 surge: without that year it is 0.71.

![Cumulative net flows](grafik/PNG/Hal06_Gambar06.png)

## Method
- Flow = assets at month end - assets at the start x (1 + index return).
- Monthly OLS, 46 months, Newey-West errors with three lags, and robustness tests with equities, policy rate, exchange rate and yield.
- Four models simulate a rise in yields, with block bootstrap intervals (3,000 draws) and an out-of-sample test on 2026.

## Files
| Folder | Contents |
|---|---|
| `kajian/` | The study (PDF, Indonesian) |
| `kode/` | Python (01 flows, 02 tests, 03 simulation, 04 checks the numbers in the PDF, 05 insurance and banks) and a Stata do-file. All 17 Stata checks match Python, see `hasil/log/Kajian_Reksa_Dana.log` |
| `kode/grafik/` | One script per chart, plus `jalankan_semua.py` to run them all |
| `hasil/` | Output tables and logs |
| `data/` | OJK, DJPPR, KSEI and Bank Indonesia data |
| `grafik/` | 23 charts, PNG and SVG |
| `CATATAN_METODE.md` | Notes on method, columns, traps in the source files and known gaps (Indonesian) |

## Running the code
The scripts also need `data/data_bulanan.csv`, `data/indeks_reksadana.csv` and `data/ihsg_yield_harian_2026.csv`. They hold Infovesta, Investing.com and Trading Economics data, so they are not in this repository. `data_bulanan_publik.csv` is the same file without the `ihsg` and `sbn10` columns.

```
pip install -r requirements.txt
python kode/01_arus_reksadana.py
python kode/grafik/jalankan_semua.py
```

14 of the 23 chart scripts run on the public files alone. The other nine need the full files.

The chart scripts were rewritten after publication because the original plotting code was not kept. All chart labels match the published version except one: the 2023 return in Figure 7 is 4.349%, so it now reads +4.3 instead of +4.4.

**Cross-check.** The index values used here are not always from the last trading day of the month. Repeating every calculation with month-end values from Panin Asset Management moves the main figures slightly (94% to 93%, 1.45 to 1.43) and leaves the conclusions unchanged. The full comparison is in `CATATAN_METODE.md`.

## My role
Topic, framework, data processing (Python, Stata), choice of findings, editing and layout (Canva). AI helped with source search, code, draft text, charts and checks.

## Limits
Flows are estimates, not transaction records. The results show association, not cause and effect.
