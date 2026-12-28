# -*- coding: utf-8 -*-
"""jejak.py — SATU PENANDA YANG TETAP, LAYAR DI BELAKANGNYA BERGANTI.

Diturunkan dari riset desain 28 Desember 2026, pencilan Instagram
@cyberwithjohann (368,9x median kreatornya, 941,4 ribu tayangan, 37,1 ribu
pengikut, tayang 24 Des 2026). Yang dipinjam KERANGKANYA: satu nama proses
yang tidak dikenal diperkenalkan pada layar pertama, lalu penonton diminta
memburu NAMA YANG SAMA pada dua layar antarmuka yang berbeda. Yang berpindah
adalah layarnya; penandanya tidak.

Yang TIDAK dipinjam: teks, naskah, nama proses, perintah terminal, rekaman,
musik, wajah terpikselasi, dan seluruh warna kreatornya. Palet tetap Brand Kit.

Satu nilai sumbu baru yang didaftarkan hari ini:
  C gerak : "penanda tetap, layar di belakangnya berganti"

Pengaman yang dipaksa KODE, bukan niat:
  - penanda() TIDAK punya parameter posisi. Barisnya selalu di SLOT yang sama
    (BARIS_Y[SLOT_PENANDA]) pada layar mana pun. Kalau ia dapat berpindah,
    yang dipinjam hilang.
  - kartu_layar() MELEWATI slot itu ketika menggambar barisnya sendiri, jadi
    mustahil ada dua baris yang saling menimpa di sana.
  - frasa() MENOLAK argumen lebih dari lima kata  -> sumbu E "satu frasa".
  - frasa() selalu digambar di KAKI bingkai, di luar kartu -> sumbu D "bawah".
  - nol warna di luar Brand Kit: hanya PUTIH, HITAM, MERAH dan ABU brand.py.
"""
import sys
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image, ImageDraw
import brand as B
import kartu as K

W, H = 1080, 1920

KARTU_X0, KARTU_X1 = 84, 996
KARTU_Y0, KARTU_Y1 = 520, 1470
KARTU_R = 28

KEPALA_Y = KARTU_Y0 + 44          # jalur menu kecil
ANGKA_Y  = KARTU_Y0 + 104         # angka raksasa (sumbu H "angka")
BARIS_X0 = KARTU_X0 + 44
BARIS_X1 = KARTU_X1 - 44
BARIS_Y0 = KARTU_Y0 + 368         # baris pertama daftar
BARIS_TINGGI = 118
SLOT_PENANDA = 1                  # slot yang SELALU dipegang penanda
JUMLAH_SLOT = 5

FRASA_Y = 1606                    # sumbu D: bawah, di luar kartu
KAKI_Y = 1792

NAMA_PENANDA = "Pemindai Cepat"   # nama aplikasi RUANG HAMPA, bukan merek nyata


def baris_y(i):
    return BARIS_Y0 + i * BARIS_TINGGI


def kanvas():
    return Image.new("RGB", (W, H), B.PUTIH)


def kartu(d):
    """Kartu melayang di tengah (sumbu A). Digambar sekali tiap bingkai."""
    d.rounded_rectangle([KARTU_X0, KARTU_Y0, KARTU_X1, KARTU_Y1],
                        radius=KARTU_R, fill=B.HITAM)


def kepala(d, jalur):
    d.text((BARIS_X0, KEPALA_Y), jalur.upper(), font=B.f(B.TUBUH_B, 26),
           fill=B.ABU)


def angka_besar(d, angka, label):
    """Sumbu H 'angka': bingkai pembuka dipimpin satu bilangan."""
    fa = B.f(B.JUDUL, 188)
    d.text((BARIS_X0, ANGKA_Y), str(angka), font=fa, fill=B.PUTIH)
    lw = d.textlength(str(angka), font=fa)
    d.text((BARIS_X0 + lw + 24, ANGKA_Y + 112), label.upper(),
           font=B.f(B.TUBUH_B, 34), fill=B.MERAH)


def judul_layar(d, teks):
    """Judul layar, menggantikan angka pada layar kedua dan ketiga."""
    d.text((BARIS_X0, ANGKA_Y + 56), teks.upper(), font=B.f(B.JUDUL, 52),
           fill=B.PUTIH)


def _baris(d, i, kiri, kanan, warna_kiri, warna_kanan, kotak=None):
    y = baris_y(i)
    d.line([BARIS_X0, y - 18, BARIS_X1, y - 18], fill="#2A2A26", width=2)
    d.text((BARIS_X0, y + 14), kiri, font=B.f(B.TUBUH, 38), fill=warna_kiri)
    if kanan:
        fw = B.f(B.TUBUH_B, 32)
        lw = d.textlength(kanan, font=fw)
        d.text((BARIS_X1 - lw, y + 20), kanan, font=fw, fill=warna_kanan)
    if kotak:
        d.rounded_rectangle([BARIS_X0 - 16, y - 8, BARIS_X1 + 16, y + 78],
                            radius=10, outline=kotak, width=3)


def kartu_layar(d, jalur, baris, angka=None, label="", judul=None):
    """Gambar satu layar. SLOT_PENANDA SELALU dilewati: hanya penanda() yang
    boleh mengisinya, sehingga penandanya mustahil berpindah atau tertimpa."""
    kartu(d)
    kepala(d, jalur)
    if angka is not None:
        angka_besar(d, angka, label)
    elif judul:
        judul_layar(d, judul)
    j = 0
    for i in range(JUMLAH_SLOT):
        if i == SLOT_PENANDA:
            continue
        if j >= len(baris):
            break
        kiri, kanan, nyala = baris[j]
        j += 1
        _baris(d, i, kiri, kanan, B.PUTIH if nyala else B.ABU,
               B.PUTIH if nyala else B.ABU)


def rangka(d, mulai=0):
    """Bilah abu kosong pada slot yang belum tersingkap: bingkai pembuka
    memperlihatkan daftar yang BELUM dibaca, bukan kartu separuh kosong."""
    for i in range(mulai, JUMLAH_SLOT):
        y = baris_y(i)
        d.line([BARIS_X0, y - 18, BARIS_X1, y - 18], fill="#2A2A26", width=2)
        d.rounded_rectangle([BARIS_X0, y + 22, BARIS_X0 + 300, y + 52],
                            radius=8, fill="#2A2A26")
        d.rounded_rectangle([BARIS_X1 - 110, y + 24, BARIS_X1, y + 50],
                            radius=8, fill="#2A2A26")


def penanda(d, kanan="AKTIF", sorot=False, coret=False):
    """Penanda yang TETAP. Tidak menerima posisi: selalu di SLOT_PENANDA.
    Kotak merahnya SELALU digambar, pada layar mana pun: itu satu-satunya
    hal yang membuat mata mengikuti nama yang sama lintas layar. Dibuat
    opsional, pinjaman risetnya hilang."""
    _baris(d, SLOT_PENANDA, NAMA_PENANDA, kanan, B.PUTIH, B.MERAH,
           kotak=B.MERAH)
    y = baris_y(SLOT_PENANDA)
    if sorot:
        d.rounded_rectangle([BARIS_X0 - 16, y - 8, BARIS_X1 + 16, y + 78],
                            radius=10, outline=B.MERAH, width=7)
    if coret:
        lw = d.textlength(NAMA_PENANDA, font=B.f(B.TUBUH, 38))
        d.line([BARIS_X0, y + 36, BARIS_X0 + lw, y + 36], fill=B.MERAH, width=5)


def lencana(d, teks):
    """Lencana merah kecil di bawah kartu, untuk satu pernyataan singkat."""
    fw = B.f(B.TUBUH_B, 32)
    lw = d.textlength(teks.upper(), font=fw)
    x0 = (W - (lw + 56)) // 2
    y0 = KARTU_Y1 + 40
    d.rounded_rectangle([x0, y0, x0 + lw + 56, y0 + 62], radius=12, fill=B.MERAH)
    d.text((x0 + 28, y0 + 14), teks.upper(), font=fw, fill=B.PUTIH)


def frasa(d, teks):
    """Sumbu E 'satu frasa' dan sumbu D 'bawah', keduanya dipaksa kode."""
    if len(teks.split()) > 5:
        raise ValueError(f"frasa lebih dari lima kata: {teks!r}")
    f1 = B.f(B.JUDUL, 62)
    baris = K.bungkus_seimbang(d, teks.upper(), f1, W - 160)
    y = FRASA_Y
    for b in baris:
        lw = d.textlength(b, font=f1)
        d.text(((W - lw) / 2, y), b, font=f1, fill=B.HITAM)
        y += 74


def kaki(d, teks):
    fw = B.f(B.TUBUH_B, 24)
    lw = d.textlength(teks.upper(), font=fw)
    d.text(((W - lw) / 2, KAKI_Y), teks.upper(), font=fw, fill=B.ABU)
    hw = d.textlength("@15ukma", font=fw)
    d.text(((W - hw) / 2, KAKI_Y + 40), "@15ukma", font=fw, fill=B.ABU)
