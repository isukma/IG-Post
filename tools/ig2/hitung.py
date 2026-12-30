# -*- coding: utf-8 -*-
"""hitung.py — penghitung yang TERUS BERJALAN, layar di belakangnya berganti.

Dibangun 30 Desember 2026, diturunkan dari riset hari itu (@dang_9535,
TikTok, 46,7x median, 12 detik, tanpa narasi). Yang dipinjam dari sana:
sebuah HITUNGAN yang sudah berjalan sejak bingkai pertama dan tidak pernah
berhenti, sementara layar di belakangnya berganti. Pada materi aslinya
hitungan itu tenggat ("9 DAYS UNTIL LOCKDOWN") lalu "20h 52m 45s remaining".

Yang TIDAK dipinjam: teks, naskah, warna, tangkapan layar, nama kampanye,
dan tenggatnya sendiri. Materi 21 Januari TIDAK boleh memuat tenggat, karena
sumber primernya (OJK SP 16/STPASTI/VIII/2026) tidak menyebut satu pun batas
waktu melapor. Karena itu penghitung di sini menghitung NAIK — waktu yang
sudah berlalu sejak Anda sadar — bukan mundur ke sebuah tenggat yang tidak
ada. Perbedaan itu ditegakkan oleh kode, bukan oleh niat: lihat jam().
"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand
from brand import W, H, MERAH, HIJAU, HITAM, PUTIH, f, ukur
from kartu import bungkus_seimbang

# Panel atas HITAM memegang angka raksasa; panel bawah MERAH memegang layar.
PANEL_Y = 1160
SLOT_JAM = (64, 150)          # penghitung selalu di sini, pada layar mana pun


def kanvas():
    img = Image.new("RGB", (W, H), HITAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, PANEL_Y, W, H], fill=MERAH)
    return img, d


def jam(d, detik):
    """Penghitung yang BERJALAN NAIK. Tidak punya parameter tenggat.

    Menolak detik negatif: sebuah hitungan mundur akan memerlukannya, dan
    materi ini tidak boleh memuat tenggat yang sumber primernya tidak sebut.
    Dibuat mustahil, bukan sekadar dihindari.
    """
    if detik < 0:
        raise ValueError(
            "hitungan mundur dilarang: OJK tidak menyebut batas waktu melapor")
    m, s = int(detik) // 60, int(detik) % 60
    teks = f"{m:02d}:{s:02d}"
    fo = f(brand.MONO, 150)
    d.text(SLOT_JAM, teks, font=fo, fill=PUTIH)
    lab = f(brand.TUBUH_B, 30)
    d.text((SLOT_JAM[0] + 6, SLOT_JAM[1] + 168),
           "SEJAK ANDA SADAR", font=lab, fill=MERAH)


def angka(d, nilai, satuan):
    """Angka raksasa di panel atas, dengan satuannya BENAR-BENAR digambar.

    Cacat contact sheet 30 Des nomor 1: satuan dulu dikirim kosong dan hanya
    muncul sebagai alis kecil, sehingga separuh bawah panel hitam menganga.
    """
    fo = f(brand.JUDUL, 240)
    w, _ = ukur(d, nilai, fo)
    d.text(((W - w) // 2, 470), nilai, font=fo, fill=PUTIH)
    fs = f(brand.TUBUH_B, 46)
    for i, b in enumerate(bungkus_seimbang(d, satuan, fs, W - 160)):
        w2, _ = ukur(d, b, fs)
        d.text(((W - w2) // 2, 790 + i * 56), b, font=fs, fill=MERAH)


def glif_tidaksama(d):
    """Tanda tidak-sama-dengan, DIGAMBAR, bukan diketik.

    Cacat contact sheet 30 Des nomor 4: adegan ini semula memakai angka "2",
    yang bertabrakan arti dengan langkah "2" tiga adegan sebelumnya — satu
    lambang, dua arti. Bentuk yang sama dengan cacat nomor 3 contact sheet
    29 Des. Glif ini menggantikannya dan tidak dapat dibaca sebagai langkah.
    Mengikuti pelajaran glif bulat dan centang: d.line, bukan diketik.
    """
    cx, cy, lb = W // 2, 600, 150
    for dy in (-42, 42):
        d.line([cx - lb, cy + dy, cx + lb, cy + dy], fill=PUTIH, width=26)
    d.line([cx + 58, cy - 118, cx - 58, cy + 118], fill=MERAH, width=26)


def frasa(d, teks):
    """Teks di panel MERAH bawah, dipusatkan, menimpa panel.

    MENOLAK lebih dari enam kata, sehingga sumbu E "satu frasa" dipaksa oleh
    kode dan bukan oleh niat — pola yang sama dengan pita_atas() tumpuk.py,
    anotasi() lapisan.py, frasa() jejak.py dan vonis() uji.py.
    """
    if len(teks.split()) > 6:
        raise ValueError(f"sumbu E 'satu frasa': maksimal enam kata, dapat {len(teks.split())}: {teks}")
    fo = f(brand.JUDUL, 92)
    baris = bungkus_seimbang(d, teks, fo, W - 150)
    tinggi = len(baris) * 108
    # Dipusatkan di ruang merah yang BENAR-BENAR tersedia, yaitu sampai baris
    # rujukan — bukan dipatok angka tangan. Cacat contact sheet 30 Des nomor 2:
    # frasa duduk tinggi dan meninggalkan ±390 piksel merah kosong di bawahnya.
    y = PANEL_Y + ((1690 - PANEL_Y) - tinggi) // 2
    for b in baris:
        w, _ = ukur(d, b, fo)
        d.text(((W - w) // 2, y), b, font=fo, fill=PUTIH)
        y += 108


def langkah(d, aktif):
    """Tiga langkah di kaki panel merah. aktif = indeks 0..2, atau None."""
    nama = ["BANK", "LAPOR", "BUKTI"]
    fo = f(brand.TUBUH_B, 28)
    lebar, jarak = 250, 30
    total = len(nama) * lebar + (len(nama) - 1) * jarak
    x = (W - total) // 2
    for i, n in enumerate(nama):
        hidup = (aktif == i)
        d.rounded_rectangle([x, 1790, x + lebar, 1852], radius=10,
                            fill=PUTIH if hidup else None,
                            outline=PUTIH, width=3)
        w, _ = ukur(d, n, fo)
        d.text((x + (lebar - w) // 2, 1808), n, font=fo,
               fill=MERAH if hidup else PUTIH)
        x += lebar + jarak


def pita_atas(d, teks):
    """Alis kecil di atas angka."""
    fo = f(brand.TUBUH_B, 32)
    w, _ = ukur(d, teks, fo)
    d.text(((W - w) // 2, 400), teks, font=fo, fill=MERAH)


def jam_raksasa(d, detik):
    """Penghitung yang sama, dibesarkan ke tengah panel atas.

    Dipakai pada fase pembuka, lalu MENGECIL ke SLOT_JAM dan tetap berjalan
    di sana sampai akhir — satuan tampilannya yang berubah, bukan hitungannya.
    """
    if detik < 0:
        raise ValueError("hitungan mundur dilarang")
    m, s = int(detik) // 60, int(detik) % 60
    teks = f"{m:02d}:{s:02d}"
    fo = f(brand.MONO, 300)
    w, _ = ukur(d, teks, fo)
    d.text(((W - w) // 2, 430), teks, font=fo, fill=PUTIH)
    fs = f(brand.TUBUH_B, 40)
    lab = "SEJAK ANDA SADAR"
    w2, _ = ukur(d, lab, fs)
    d.text(((W - w2) // 2, 790), lab, font=fs, fill=MERAH)


def alis_pembuka(d, teks):
    """Alis kecil di kepala panel hitam, dipakai fase pembuka.

    Mengisi ±430 piksel hitam kosong di atas penghitung (cacat contact sheet
    30 Des nomor 1), dan sekaligus memberi bingkai pembuka sebuah pernyataan
    yang dapat diperiksa dari layar yang ditampilkan (Aturan Format butir 7):
    penghitung mulai dari nol, dan alis menyebut dari peristiwa apa.
    """
    fo = f(brand.TUBUH_B, 38)
    baris = bungkus_seimbang(d, teks, fo, W - 220)
    y = 230
    for b in baris:
        w, _ = ukur(d, b, fo)
        d.text(((W - w) // 2, y), b, font=fo, fill=MERAH)
        y += 50


def handel(d):
    """Handel akun di sudut kanan atas panel hitam, jauh dari jahitan panel."""
    fo = f(brand.TUBUH_B, 28)
    t = "@15ukma"
    w, _ = ukur(d, t, fo)
    d.text((W - w - 64, 150), t, font=fo, fill="#6A6A66")


def sumber(d, teks):
    """Baris rujukan kecil di kaki panel merah, di atas strip langkah."""
    fo = f(brand.TUBUH, 24)
    w, _ = ukur(d, teks, fo)
    d.text(((W - w) // 2, 1706), teks, font=fo, fill="#F2C9C9")
