# -*- coding: utf-8 -*-
"""geser.py — LAPISAN TAK TERLIHAT YANG MENGGESER MASUKAN PENONTON.

Dibangun 1 Januari 2027 dari riset desain hari itu juga, bedah
@dummyvsuniverse (TikTok, 52,8x median kreatornya, 6,8 ribu pengikut,
tanpa wajah, sepenuhnya dirancang). Nilai sumbu C baru:
**tangan tak terlihat yang menggeser masukan penonton**.

Yang dipinjam, dan hanya ini: pada materi aslinya jari penonton mendarat
di tempat yang ia tuju, tetapi yang terdaftar BUKAN yang ia tuju, karena
ada satu lapisan yang MENGGESER masukannya — lapisan itu digambar sebagai
pelaku tersendiri, bukan sebagai sifat jari dan bukan sebagai sifat layar.
Berbeda dari `lapisan.py` (27 Des), yang lapisannya hanya MENGUKUR benda
yang tidak berubah; di sini lapisan itu BERTINDAK, dan bendanya berubah
KARENA lapisan itu bertindak.

Tiga keputusan rancangan membuat pinjaman itu MUSTAHIL dipalsukan, bukan
sekadar dihindari — mengikuti pola `uji.py` (vonis menolak digambar sebelum
ujinya lewat) dan `adu.py` (acuan menolak menyala sebelum diadu):

1. `Tumpukan.urutan()` MENURUNKAN urutan baris dari posisi cengkeraman,
   bukan menerimanya sebagai argumen. Baris iklan tidak dapat berdiri di
   atas baris resmi selama cengkeramannya belum benar-benar melewatinya.
   Kalau urutan dapat dikirim dari luar, yang dipinjam hari ini lenyap dan
   yang tersisa hanya daftar berwarna.
2. `titik_ketuk()` TIDAK punya parameter posisi. Ia selalu digambar pada
   `SLOT_TERATAS`. Hanya `titik_ketuk_turun()` yang menggambarnya di tempat
   lain, dan itu dipakai sekali, pada adegan terakhir, ketika perpindahan
   jari memang isi instruksinya. Jari yang dapat bergerak bebas akan
   membatalkan pernyataan materi ini: yang berpindah barisnya, bukan jarinya.
3. `baris_iklan()` TIDAK punya parameter alamat. Alamatnya selalu digambar
   sebagai BLOK HITAM ditambah akhiran, mengikuti `blok_digit()` pada
   `uji.py`: materi ini tidak boleh memuat nama situs rekaan yang dapat
   ditemukan orang (Aturan Format butir 6), dan yang diajarkan memang
   akhirannya, bukan namanya.

Catatan glif: silang, centang, panah dan kepala panah digambar dengan
`d.line`, bukan diketik — pelajaran glif `●` dan `✓` yang keluar sebagai
kotak kosong pada InstrumentSans.

Palet: nol warna di luar Brand Kit. Halaman putih `#FAFAFA`, teks dan pita
kaki hitam `#0D0D0B`, label bersponsor dan cengkeraman merah `#C82224`,
akhiran resmi hijau `#1E6350`. Merah dan hijau dipakai sebagai AKSEN, bukan
bidang, sehingga warna dominan tiap bingkai tetap putih.
"""
import sys, math
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
from brand import W, H, MERAH, HIJAU, HITAM, PUTIH, f, JUDUL, TUBUH, TUBUH_B, MONO
from kartu import bungkus_seimbang

M = 72                     # margin kiri-kanan
ABU_GARIS = "#D9D9D4"      # turunan netral, saturasi nol
ABU_BLOK = "#171714"       # turunan netral, saturasi nol

KOTAK_Y = 300              # kotak telusur
KOTAK_T = 116
SLOT_TERATAS = 520         # y puncak slot pertama tumpukan
SLOT_TINGGI = 210
SLOT_JARAK = 24


# ---------------------------------------------------------------- dasar

def halaman():
    """Kanvas putih. Tidak ada parameter warna: sumbu F modul ini
    putih-hitam secara rancangan, bukan kebetulan."""
    img = B.kanvas(PUTIH)
    return img, ImageDraw.Draw(img)


def kotak_telusur(d, ketikan, karet=True):
    """Kotak telusur generik. TIDAK punya parameter logo, nama mesin
    telusur, atau lambang apa pun (Aturan Format butir 6)."""
    x0, x1 = M, W - M
    d.rounded_rectangle([x0, KOTAK_Y, x1, KOTAK_Y + KOTAK_T], radius=58,
                        outline=ABU_GARIS, width=4, fill=PUTIH)
    # kaca pembesar, digambar bukan diketik
    cx, cy, r = x0 + 74, KOTAK_Y + KOTAK_T // 2, 22
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ABU_BLOK, width=5)
    d.line([cx + 15, cy + 15, cx + 32, cy + 32], fill=ABU_BLOK, width=5)
    font = f(TUBUH, 46)
    tx = x0 + 130
    d.text((tx, KOTAK_Y + KOTAK_T // 2 - 28), ketikan, font=font, fill=HITAM)
    if karet:
        kx = tx + d.textlength(ketikan, font=font) + 8
        d.line([kx, KOTAK_Y + 32, kx, KOTAK_Y + KOTAK_T - 32], fill=HITAM, width=4)


def _slot_y(i, dy=0):
    return SLOT_TERATAS + i * (SLOT_TINGGI + SLOT_JARAK) + dy


# ---------------------------------------------------------- baris hasil

def _kerangka_baris(d, y, tinggi=SLOT_TINGGI, tebal=2):
    d.rounded_rectangle([M, y, W - M, y + tinggi], radius=22,
                        outline=ABU_GARIS, width=tebal, fill=PUTIH)


def baris_iklan(d, y, label=True, dicengkeram=False, dx=0):
    """Baris berbayar. TIDAK punya parameter alamat.

    Alamatnya selalu blok hitam ditambah akhiran, mengikuti `blok_digit()`
    pada uji.py: tidak ada nama situs rekaan yang dapat ditemukan orang,
    dan yang diajarkan memang akhirannya.
    """
    d.rounded_rectangle([M + dx, y, W - M, y + SLOT_TINGGI], radius=22,
                        outline=MERAH if dicengkeram else ABU_GARIS,
                        width=4 if dicengkeram else 2, fill=PUTIH)
    if label:
        lencana(d, M + dx + 28, y + 26, "BERSPONSOR", MERAH)
    d.text((M + dx + 28, y + 86), "Cek Izin Edar Cepat", font=f(TUBUH_B, 44),
           fill=HITAM)
    # alamat: blok hitam + akhiran
    bx, by = M + dx + 28, y + 150
    for lebar in (120, 86, 52, 104):
        d.rectangle([bx, by, bx + lebar, by + 26], fill=ABU_BLOK)
        bx += lebar + 12
    d.text((bx, by - 10), ".com", font=f(MONO, 34), fill=HITAM)


def baris_resmi(d, y, sorot_akhiran=False, besar=False, n_huruf=None,
                maju_sorot=1.0):
    """Baris resmi. Alamatnya nyata dan boleh ditulis penuh karena ia
    memang alamat resmi yang materi ini suruh ketuk."""
    tinggi = SLOT_TINGGI + (60 if besar else 0)
    _kerangka_baris(d, y, tinggi, tebal=4 if besar else 2)
    d.text((M + 28, y + (38 if besar else 30)),
           "Cek Produk Teregistrasi Badan POM",
           font=f(TUBUH_B, 44 if not besar else 48), fill=HITAM)
    nama, akhiran = "cekbpom.pom", ".go.id"
    penuh = nama + akhiran
    if n_huruf is not None:
        penuh = penuh[:max(0, n_huruf)]
    font = f(MONO, 42 if not besar else 52)
    ax, ay = M + 28, y + (120 if not besar else 150)
    # bagian nama hitam, akhiran hijau -- digambar per potongan, bukan
    # dicari sebagai untaian (pelajaran cacat nomor 5 contact sheet 31 Des)
    bagian_nama = penuh[:len(nama)]
    bagian_akhir = penuh[len(nama):]
    d.text((ax, ay), bagian_nama, font=font, fill=HITAM)
    wx = ax + d.textlength(bagian_nama, font=font)
    if bagian_akhir:
        d.text((wx, ay), bagian_akhir, font=font, fill=HIJAU)
        if sorot_akhiran:
            lebar_a = d.textlength(bagian_akhir, font=font) * max(0.0, min(1.0, maju_sorot))
            if lebar_a > 1:
                d.line([wx, ay + font.size + 14, wx + lebar_a,
                        ay + font.size + 14], fill=HIJAU, width=8)
    if besar and (n_huruf is None or n_huruf >= len(nama + akhiran)):
        # Cacat nomor 2 contact sheet 1 Jan 2027: pada y + 36 lencana ini
        # menimpa kata terakhir judul. Baris alamat sisi kanannya kosong.
        lencana(d, W - M - 190, ay + 4, "RESMI", HIJAU)
    return tinggi


# ------------------------------------------------- lapisan yang bertindak

class Tumpukan:
    """Tumpukan hasil telusur, dan cengkeraman yang menggesernya.

    `cengkeram` adalah kemajuan cengkeraman pada baris iklan, 0,0 sampai
    1,0. Urutan baris DITURUNKAN darinya oleh `urutan()`; ia bukan argumen.
    Itu yang membuat pinjaman riset hari ini mustahil dipalsukan: baris
    iklan tidak dapat berdiri di atas baris resmi selama cengkeramannya
    belum benar-benar melewatinya.
    """

    def __init__(self, cengkeram=0.0):
        if not 0.0 <= cengkeram <= 1.0:
            raise ValueError("cengkeram di luar 0,0 sampai 1,0: %r" % cengkeram)
        self.cengkeram = cengkeram

    def urutan(self):
        """Posisi y baris iklan dan baris resmi, diturunkan dari cengkeraman.

        Pada cengkeram 0,0 baris resmi di slot 0 dan iklan di slot 1.
        Pada cengkeram 1,0 keduanya bertukar. Di antaranya keduanya bergerak
        saling melewati, sehingga perpindahannya TERLIHAT TERJADI dan bukan
        potongan keras dari keadaan satu ke keadaan lain.
        """
        t = self.cengkeram
        y_resmi = _slot_y(0) + t * (SLOT_TINGGI + SLOT_JARAK)
        y_iklan = _slot_y(1) - t * (SLOT_TINGGI + SLOT_JARAK)
        return int(round(y_iklan)), int(round(y_resmi))

    def iklan_di_atas(self):
        return self.cengkeram >= 0.5

    def geser_x(self):
        """Seberapa jauh baris yang dicengkeram DIANGKAT KELUAR kolom.

        Cacat nomor 1 contact sheet 1 Januari 2027: tanpa ini, pada detik
        keduanya berpapasan baris yang digeser menutup baris resmi
        SEPENUHNYA -- justru pada satu-satunya detik yang memperlihatkan
        pinjaman riset hari ini. Sekarang ia terangkat ke kanan seperti
        kartu yang dicabut dari daftar, lalu turun kembali ke kolom.
        """
        t = self.cengkeram
        if t <= 0.0 or t >= 1.0:
            return 0
        return int(round(190 * math.sin(math.pi * t)))

    def gambar(self, d, sorot_akhiran=False):
        y_iklan, y_resmi = self.urutan()
        melayang = 0.0 < self.cengkeram < 1.0
        dx = self.geser_x()
        # baris yang diam digambar lebih dulu; yang dicengkeram lewat DI ATAS
        baris_resmi(d, y_resmi, sorot_akhiran)
        if melayang:
            d.rounded_rectangle([M + dx + 12, y_iklan + 14,
                                 W - M + 12, y_iklan + SLOT_TINGGI + 14],
                                radius=22, fill="#E2E2DE")
        baris_iklan(d, y_iklan, dicengkeram=melayang, dx=dx)
        if melayang:
            cengkeraman(d, y_iklan, dx)
        return y_iklan, y_resmi


def cengkeraman(d, y_baris, dx=0):
    """Lapisan yang bertindak, digambar sebagai PELAKU tersendiri.

    Dua kurung siku merah yang menjepit baris dari kiri dan kanan, ditambah
    panah naik. Seluruhnya `d.line`; tidak ada glif yang diketik.
    """
    t = 7
    for x0, arah in ((M + dx - 26, 1), (W - M + 26, -1)):
        d.line([x0, y_baris + 30, x0 + 26 * arah, y_baris + 30], fill=MERAH, width=t)
        d.line([x0, y_baris + 30, x0, y_baris + SLOT_TINGGI - 30], fill=MERAH, width=t)
        d.line([x0, y_baris + SLOT_TINGGI - 30, x0 + 26 * arah,
                y_baris + SLOT_TINGGI - 30], fill=MERAH, width=t)
    # panah naik di tengah kiri
    px = M + dx - 26
    d.line([px, y_baris + SLOT_TINGGI // 2 + 40, px,
            y_baris + SLOT_TINGGI // 2 - 40], fill=MERAH, width=t)
    d.line([px, y_baris + SLOT_TINGGI // 2 - 40, px - 16,
            y_baris + SLOT_TINGGI // 2 - 16], fill=MERAH, width=t)
    d.line([px, y_baris + SLOT_TINGGI // 2 - 40, px + 16,
            y_baris + SLOT_TINGGI // 2 - 16], fill=MERAH, width=t)


def titik_ketuk(d):
    """Titik ketuk penonton. TIDAK punya parameter posisi.

    Ia selalu pada slot teratas. Jari yang dapat dipindah ke mana saja
    membatalkan pernyataan materi ini — yang berpindah barisnya, bukan
    jarinya. Untuk adegan terakhir, tempat perpindahan jari memang isi
    instruksinya, pakai `titik_ketuk_turun()`.
    """
    _titik(d, _slot_y(0) + SLOT_TINGGI // 2)


def titik_ketuk_turun(d, y_pusat):
    """Satu-satunya jalan memindahkan titik ketuk, dipakai pada adegan
    penutup ketika perpindahan itu memang yang diajarkan."""
    _titik(d, y_pusat)


def _titik(d, cy):
    cx = W - M - 96
    for r, warna in ((58, "#EDEDE9"), (34, ABU_BLOK)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=warna)


def lencana(d, x, y, teks, warna):
    font = f(MONO, 28)
    lw = d.textlength(teks, font=font)
    d.rounded_rectangle([x, y, x + lw + 32, y + 46], radius=10, fill=warna)
    d.text((x + 16, y + 6), teks, font=font, fill=PUTIH)
    return x + lw + 32


# ------------------------------------------------------------- teks layar

def frasa(d, teks, y=None):
    """Satu frasa di kaki halaman, di luar tumpukan.

    MENOLAK lebih dari lima kata: kepadatan teks modul ini dipaksa oleh
    kode, bukan oleh niat.
    """
    if len(teks.split()) > 5:
        raise ValueError("frasa lebih dari lima kata: %r" % teks)
    font = f(JUDUL, 62)
    lebar = W - 2 * M
    baris = bungkus_seimbang(d, teks, font, lebar)
    lh = int(font.size * 1.12)
    y = y if y is not None else (H - 300 - len(baris) * lh)
    for b in baris:
        d.text((M + (lebar - d.textlength(b, font=font)) / 2, y),
               b, font=font, fill=HITAM)
        y += lh
    return y


def anotasi(d, x, y, teks, ke_x, ke_y, warna=MERAH):
    """Label pendek dengan garis penunjuk yang mendarat pada bagian yang
    sedang dibicarakan. MENOLAK lebih dari empat kata."""
    if len(teks.split()) > 4:
        raise ValueError("anotasi lebih dari empat kata: %r" % teks)
    font = f(MONO, 30)
    d.text((x, y), teks, font=font, fill=warna)
    lw = d.textlength(teks, font=font)
    d.line([x + lw / 2, y + 40, ke_x, ke_y], fill=warna, width=4)
    # kepala panah digambar, bukan diketik
    import math
    sudut = math.atan2(ke_y - (y + 40), ke_x - (x + lw / 2))
    for s in (sudut + 2.6, sudut - 2.6):
        d.line([ke_x, ke_y, ke_x + 18 * math.cos(s), ke_y + 18 * math.sin(s)],
               fill=warna, width=4)


def keping(d, y, kiri, kanan):
    """Dua keping jawaban berdampingan untuk pertanyaan tertutup."""
    font = f(TUBUH_B, 46)
    lebar = (W - 2 * M - 36) // 2
    for i, teks in enumerate((kiri, kanan)):
        x = M + i * (lebar + 36)
        d.rounded_rectangle([x, y, x + lebar, y + 110], radius=18,
                            outline=HITAM, width=4, fill=PUTIH)
        d.text((x + (lebar - d.textlength(teks, font=font)) / 2, y + 28),
               teks, font=font, fill=HITAM)
    return y + 110


def pita_kaki(d, teks):
    """Pita hitam di kaki bingkai. Dua baris, ukuran 23, mengikuti
    perbaikan cacat nomor 1 contact sheet 12 Desember."""
    font = f(MONO, 23)
    tinggi = 118
    d.rectangle([0, H - tinggi, W, H], fill=HITAM)
    d.rectangle([0, H - tinggi, 12, H], fill=MERAH)
    y = H - tinggi + 22
    for baris in B.bungkus(d, teks, font, W - 2 * M):
        d.text((M, y), baris, font=font, fill=PUTIH)
        y += int(font.size * 1.3)


def rangka(d, y):
    """Baris kosong berangka abu: daftar yang belum dibaca. Supaya bingkai
    tidak separuh kosong dan daftarnya terbaca sebagai daftar (pelajaran
    cacat nomor 2 contact sheet 28 Desember)."""
    d.rounded_rectangle([M, y, W - M, y + SLOT_TINGGI], radius=22,
                        outline=ABU_GARIS, width=2, fill=PUTIH)
    for i, lebar in enumerate((520, 300)):
        yy = y + 70 + i * 62
        d.rounded_rectangle([M + 28, yy, M + 28 + lebar, yy + 34],
                            radius=8, fill="#EDEDE9")


def langkah(d, aktif=None, y=1620):
    """Tiga langkah di kaki bingkai; yang aktif ditebalkan.

    `aktif=None` menggambar ketiganya tanpa satu pun aktif, dipakai pada
    adegan yang belum masuk ke langkah mana pun -- mengikuti `langkah_kosong`
    pada uji.py, supaya tidak ada bingkai yang kehilangan strip ini dan
    terbaca seperti elemen yang hilang (cacat nomor 2 contact sheet 29 Des).
    """
    nama = ("BACA LABEL", "BACA AKHIRAN", "BARU KETUK")
    font = f(MONO, 28)
    lebar = (W - 2 * M - 2 * 20) // 3
    for i, teks in enumerate(nama):
        x = M + i * (lebar + 20)
        on = (aktif == i)
        d.rounded_rectangle([x, y, x + lebar, y + 86], radius=14,
                            outline=HITAM if on else ABU_GARIS,
                            width=5 if on else 3,
                            fill=HITAM if on else PUTIH)
        d.text((x + (lebar - d.textlength(teks, font=font)) / 2, y + 28),
               teks, font=font, fill=PUTIH if on else ABU_BLOK)
    return y + 86
