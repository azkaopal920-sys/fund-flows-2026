"""Membuat ulang semua gambar. Jalankan dari folder utama: python kode/grafik/jalankan_semua.py"""
import subprocess
import sys
from pathlib import Path

gagal = []
for b in sorted(Path(__file__).parent.glob("gambar_*.py")):
    r = subprocess.run([sys.executable, str(b)], capture_output=True, text=True)
    if r.returncode:
        gagal.append(b.name)
        print(f"{b.name} gagal: {r.stderr.strip().splitlines()[-1]}")
    else:
        print(r.stdout.strip())
print("Semua gambar berhasil dibuat." if not gagal else f"{len(gagal)} gambar gagal. Biasanya karena data lengkapnya tidak ada di folder data.")
sys.exit(bool(gagal))
