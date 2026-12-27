# -*- coding: utf-8 -*-
"""lapisan.py — lapisan ukur TAK TERLIHAT di samping benda yang TERLIHAT.

Diturunkan dari riset desain 27 Desember 2026, pencilan TikTok @bitsizedshorter
(401,7x median kreatornya, 31 detik). Yang dipinjam KERANGKANYA: benda yang
terlihat digambar sekali dan TIDAK PERNAH BERUBAH sepanjang materi, sedangkan
satu bidang bergaris putus-putus MEMUAI dan MENYUSUT — dan bidang itulah
pernyataannya. Teksnya tidak duduk di pita, melainkan menempel pada benda lewat
garis penunjuk.

Yang TIDAK dipinjam: kertas bergaris, gaya coretan tangan, warna, naskah, teks,
dan seluruh ciri khas visual kreatornya. Palet tetap Brand Kit.

Dua nilai sumbu baru yang didaftarkan hari ini:
  C gerak : "bidang memuai dan menyusut"
  D teks  : "anotasi berpenunjuk di tepi objek"

Pengaman yang dipaksa KODE, bukan niat:
  - anotasi() MENOLAK lebih dari lima kata → sumbu E "satu frasa".
  - kartu_setelan() tidak punya parameter keadaan → benda yang terlihat
    MUSTAHIL berubah antar-adegan. Itu inti pinjamannya.
  - bidang ukur TIDAK PERNAH menimpa kartu: ia hidup di pita ukur di bawahnya,
    dan digambar dengan arsir, bukan bidang warna baru (jalan pertama contact
    sheet 27 Des menutupi tanggalnya sendiri dan memasukkan merah gelap
    #3A1011 yang bukan warna Brand Kit).
"""
import sys
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image, ImageDraw
import brand as B

W, H = 1080, 1920

# Benda yang terlihat: satu baris setelan RAKSASA, tepi ke tepi (sumbu A).
KARTU_Y0, KARTU_Y1 = 520, 1062
NILAI_X = 72                 # tepi kiri tanggal — titik nol pita ukur
NILAI_Y = 880                # puncak glif tanggal
KARTU_BG = "#171714"

PITA_Y0, PITA_Y1 = 1240, 1362   # pita ukur, di BAWAH kartu, tidak pernah menimpanya
PITA_X1 = W - 72
ANOTASI_Y = 1520                # satu baris frasa, selalu di ruang kosong


def kanvas():
    return Image.new("RGB", (W, H), B.HITAM)


def kartu_setelan(d, judul="Pembaruan keamanan Android", nilai="5 Juli 2025",
                  kepala="TENTANG PONSEL  ›  VERSI ANDROID"):
    """Benda yang terlihat. Tanpa parameter keadaan: ia TIDAK BISA berubah.

    Antarmuka digambar sendiri secara generik — tanpa logo, tanpa merek, tanpa
    tangkapan layar pihak ketiga (Aturan Format butir 6).
    """
    d.rectangle([0, KARTU_Y0, W, KARTU_Y1], fill=KARTU_BG)
    d.rectangle([0, KARTU_Y0, W, KARTU_Y0 + 6], fill="#2E2E2A")
    d.rectangle([0, KARTU_Y1 - 6, W, KARTU_Y1], fill="#2E2E2A")
    d.text((NILAI_X, KARTU_Y0 + 56), kepala, font=B.f(B.MONO, 28), fill=B.ABU)
    d.line([NILAI_X, KARTU_Y0 + 122, PITA_X1, KARTU_Y0 + 122], fill="#2E2E2A", width=2)
    d.text((NILAI_X, KARTU_Y0 + 170), judul, font=B.f(B.TUBUH_B, 52), fill=B.PUTIH)
    d.text((NILAI_X, NILAI_Y), nilai, font=B.f(B.MONO, 104), fill=B.PUTIH)
    return d


def _putus(d, a, b, warna, tebal=4, dash=26, celah=18, tegak=False):
    x0, y0 = a
    x1, y1 = b
    if tegak:
        for ya in range(int(y0), int(y1), dash + celah):
            d.line([x0, ya, x0, min(ya + dash, y1)], fill=warna, width=tebal)
    else:
        for xa in range(int(x0), int(x1), dash + celah):
            d.line([xa, y0, min(xa + dash, x1), y0], fill=warna, width=tebal)


def pita_ukur(d, frac, warna=None, label_kanan="HARI INI"):
    """Bidang ukur yang MEMUAI dan MENYUSUT. Titik nolnya tepat di bawah tepi
    kiri tanggal, sehingga 'diukur dari tanggal ini' benar secara harfiah dan
    bukan sekadar diklaim oleh teksnya."""
    warna = warna or B.MERAH
    # skala: garis dasar dan penanda ujung, selalu tampak supaya bidangnya
    # terbaca sebagai ukuran, bukan sebagai bidang warna yang muncul begitu saja
    d.line([NILAI_X, PITA_Y1 + 18, PITA_X1, PITA_Y1 + 18], fill="#2E2E2A", width=3)
    d.line([PITA_X1, PITA_Y1 + 4, PITA_X1, PITA_Y1 + 32], fill=B.ABU, width=3)
    lw = d.textlength(label_kanan, font=B.f(B.MONO, 26))
    d.text((PITA_X1 - lw, PITA_Y1 + 44), label_kanan, font=B.f(B.MONO, 26), fill=B.ABU)
    if frac is None:
        return NILAI_X
    x1 = NILAI_X + int((PITA_X1 - NILAI_X) * max(0.0, min(1.0, frac)))
    # garis jatuh dari tanggal ke pita: pengikat antara benda dan lapisannya
    _putus(d, (NILAI_X, KARTU_Y1 + 12), (NILAI_X, PITA_Y0), warna, tegak=True)
    if x1 - NILAI_X < 10:
        return x1
    # arsir, BUKAN bidang warna baru: tidak menambah satu pun warna ke palet
    for x in range(NILAI_X, x1, 26):
        d.line([x, PITA_Y1, min(x + 56, x1), PITA_Y0], fill=warna, width=3)
    _putus(d, (NILAI_X, PITA_Y0), (x1, PITA_Y0), warna)
    _putus(d, (NILAI_X, PITA_Y1), (x1, PITA_Y1), warna)
    d.line([NILAI_X, PITA_Y0, NILAI_X, PITA_Y1], fill=warna, width=4)
    d.line([x1, PITA_Y0, x1, PITA_Y1], fill=warna, width=4)
    return x1


def anotasi(d, teks, titik, sisi="atas", warna=None, y_teks=None):
    """Label pendek yang MENEMPEL pada benda lewat garis penunjuk.

    MENOLAK lebih dari lima kata: sumbu E "satu frasa" dipaksa oleh kode.
    Kepala panah digambar dengan d.line, bukan diketik — pelajaran glif `●`
    dan `✓` yang keluar sebagai kotak kosong pada fonta InstrumentSans.
    """
    kata = teks.split()
    if len(kata) > 5:
        raise ValueError("anotasi() menolak %d kata: sumbu E satu frasa (maks 5) — %r"
                         % (len(kata), teks))
    warna = warna or B.MERAH
    tx, ty = titik
    font = B.f(B.TUBUH_B, 44)
    lw = d.textlength(teks, font=font)
    lx = min(max(72, tx - lw / 2), W - 72 - lw)
    if sisi == "atas":
        y_teks = KARTU_Y0 - 150 if y_teks is None else y_teks
        d.line([tx, ty, tx, y_teks + 72], fill=warna, width=4)
        d.line([tx, ty, tx - 15, ty - 24], fill=warna, width=4)
        d.line([tx, ty, tx + 15, ty - 24], fill=warna, width=4)
        d.text((lx, y_teks), teks, font=font, fill=warna)
    else:
        y_teks = ANOTASI_Y if y_teks is None else y_teks
        d.line([tx, ty, tx, y_teks - 28], fill=warna, width=4)
        d.line([tx, ty, tx - 15, ty + 24], fill=warna, width=4)
        d.line([tx, ty, tx + 15, ty + 24], fill=warna, width=4)
        d.text((lx, y_teks), teks, font=font, fill=warna)


def kaki(img, teks):
    d = ImageDraw.Draw(img)
    d.text((72, H - 92), "@15ukma", font=B.f(B.MONO, 26), fill=B.ABU)
    w = d.textlength(teks, font=B.f(B.MONO, 26))
    d.text((W - 72 - w, H - 92), teks, font=B.f(B.MONO, 26), fill=B.ABU)
    return img
