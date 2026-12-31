"""Gaya bersama semua grafik. Ukuran dan posisi memakai satuan pt, dihitung dari pojok kiri atas gambar.
Pakai: from gaya import *
"""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, to_hex

SINI = Path(__file__).resolve().parent
AKAR = SINI.parents[1]
DATA, HASIL, KELUAR = AKAR / "data", AKAR / "hasil", AKAR / "grafik"
sys.path.insert(0, str(AKAR / "kode"))
for f in (SINI / "font").glob("*.otf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "Inter", "font.size": 14, "svg.fonttype": "path", "svg.hashsalt": "kajian",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
                     "axes.edgecolor": "#8A7F80", "axes.linewidth": 0.8, "axes.axisbelow": True,
                     "xtick.major.size": 0, "ytick.major.size": 0, "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round"})
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def angka(x, d=1, tanda=False):
    """Format Indonesia: 1234.5 -> 1.234,5. Tanda minus memakai karakter minus, bukan tanda hubung."""
    s = f"{abs(x):,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    nol = float(f"{abs(x):.{d}f}") == 0
    return ("−" if x < 0 and not nol else "+" if tanda and not nol else "") + s


class Gambar:
    def __init__(self, lebar, tinggi):
        self.w, self.h = lebar, tinggi
        self.fig = plt.figure(figsize=(lebar / 72, tinggi / 72))
        self.isi = []

    def bidang(self, kiri, atas, kanan, bawah, xlim=None, ylim=None, garis=()):
        """Tambah bidang grafik. garis = nilai sumbu Y yang diberi garis bantu."""
        ax = self.fig.add_axes([kiri / self.w, 1 - bawah / self.h, (kanan - kiri) / self.w, (bawah - atas) / self.h])
        ax.patch.set_alpha(0)
        ax.set(xticks=[], yticks=[])
        if xlim: ax.set_xlim(xlim)
        if ylim: ax.set_ylim(ylim)
        for g in garis: ax.axhline(g, color=GARIS, lw=0.8, zorder=0)
        return ax

    def kanvas(self):
        """Bidang seluas gambar dengan satuan pt, untuk diagram bebas."""
        ax = self.bidang(0, 0, self.w, self.h, (0, self.w), (self.h, 0))
        ax.spines["bottom"].set_visible(False)
        return ax

    def teks(self, x, y, s, warna=None, ukuran=14, tebal=False, ha="left", va="baseline", **k):
        """Teks pada posisi pt dari pojok kiri atas."""
        self.fig.text(x / self.w, 1 - y / self.h, s, color=warna or TEKS, fontsize=ukuran, ha=ha, va=va,
                      fontweight=TEBAL if tebal else "normal", **k)

    def simpan(self, nama):
        for jenis in ("PNG", "SVG"):
            (KELUAR / jenis).mkdir(parents=True, exist_ok=True)
        self.fig.savefig(KELUAR / "PNG" / f"{nama}.png", dpi=DPI, facecolor="white")
        self.fig.savefig(KELUAR / "SVG" / f"{nama}.svg", transparent=True, metadata={"Date": None})
        plt.close(self.fig)
        print(nama)


def label(ax, x, y, s, warna=None, ukuran=14, tebal=True, geser=(0, 0), ha="center", va="baseline", **k):
    """Label di titik data, digeser beberapa pt ke kanan dan ke atas."""
    ax.annotate(s, (x, y), xytext=geser, textcoords="offset points", color=warna or TEKS, fontsize=ukuran,
                fontweight=TEBAL if tebal else "normal", ha=ha, va=va, annotation_clip=False, **k)


def sumbu_x(ax, posisi, tulisan, ukuran=14, jarak=17.5, warna=None):
    for p, t in zip(posisi, tulisan):
        ax.annotate(t, (p, 0), xycoords=("data", "axes fraction"), xytext=(0, -jarak), textcoords="offset points",
                    ha="center", va="baseline", fontsize=ukuran, color=warna or SUMBU, annotation_clip=False)


def sumbu_y(ax, nilai, tulis=lambda v: angka(v, 0), ukuran=14, jarak=5, warna=None):
    for v in nilai:
        ax.annotate(tulis(v), (0, v), xycoords=("axes fraction", "data"), xytext=(-jarak, -5.6), textcoords="offset points",
                    ha="right", va="baseline", fontsize=ukuran, color=warna or SUMBU_Y, annotation_clip=False)


def legenda(ax, x, y, s, warna, ukuran=14, sisi=12, jarak=22):
    """Kotak legenda pada kanvas pt."""
    ax.add_patch(plt.Rectangle((x, y - sisi + 1), sisi, sisi, color=warna, lw=0))
    ax.text(x + jarak, y, s, fontsize=ukuran, color=TEKS, va="baseline")


# --- Khusus kajian Safe Funds, Restless Money ---
TEKS, SUMBU, SUMBU_Y, GARIS = "#1F1A1B", "#4A4243", "#7A7071", "#ECE5E5"
TUA, MERAH, SEDANG, MUDA, PUCAT = "#7A101B", "#8C1420", "#BA2C39", "#D9747B", "#ECBCBE"
KELABU, ABU, TEBAL, DPI = "#5A5455", "#CFC9C9", "bold", 337.5
_merah = LinearSegmentedColormap.from_list("m", [(0, "#F0D3D4"), (.245, "#E39DA2"), (.42, "#D7747C"), (.565, "#CB4D58"), (.706, "#BA2E3B"), (1, TUA)])
_abu = LinearSegmentedColormap.from_list("a", [(0, "#DDD9DA"), (.16, "#D0CBCC"), (.37, "#B4ADAE"), (.54, "#9D9697"), (1, "#4E4849")])


def tua(nilai, terbesar, abu=False):
    """Makin besar nilainya, makin tua warnanya."""
    return to_hex((_abu if abu else _merah)(min(abs(nilai) / terbesar, 1)))


def data_bulanan():
    penuh = DATA / "data_bulanan.csv"
    return pd.read_csv(penuh if penuh.exists() else DATA / "data_bulanan_publik.csv", index_col="bulan")


def arus_dana():
    """Arus per jenis dan efek harga reksa dana pendapatan tetap, Rp triliun (keluaran kode/01_arus_reksadana.py)."""
    from importlib import import_module
    d, r, kelola, arus, persen = import_module("01_arus_reksadana").muat()
    return arus, kelola.pendapatan_tetap.shift(1) * r.pendapatan_tetap.reindex(d.index), persen, r


def donat(nama, nilai, tengah, bawah, tinggi=304):
    """Donat dengan legenda dan persentase di bawahnya."""
    warna = [TUA, SEDANG, MUDA, PUCAT][:len(nilai) - 1] + [ABU]
    g = Gambar(252, tinggi)
    ax = g.kanvas()
    ax.set_aspect("equal")
    ax.pie(list(nilai.values()), colors=warna, radius=92, center=(126, 94.6), startangle=-90, counterclock=True,
           wedgeprops={"width": 32, "edgecolor": "white", "linewidth": 2.5})
    ax.set(xlim=(0, 252), ylim=(tinggi, 0))
    g.teks(126, 95, tengah, ukuran=19, tebal=True, ha="center")
    g.teks(126, 118, bawah, "#625A5B", 11.5, ha="center")
    jumlah = sum(nilai.values())
    for i, (k, v) in enumerate(nilai.items()):
        ax.add_patch(plt.Rectangle((2, 201 + 21 * i), 12, 12, color=warna[i], lw=0))
        g.teks(22, 212 + 21 * i, k, ukuran=13.5)
        g.teks(249.5, 212 + 21 * i, f"{v / jumlah:.0%}", ukuran=13.5, tebal=True, ha="right")
    g.simpan(nama)
