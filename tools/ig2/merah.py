# -*- coding: utf-8 -*-
"""merah.py — bidang MERAH PENUH dengan kartu melayang di tengah.

Dibangun 24 Desember 2026. Dua nilai sumbu yang belum pernah terpakai sejak
buku catatan tampilan dibuka 9 Desember dipakai sekaligus di sini:

  F warna  = "merah penuh"  (bidang #C82224 menutup layar)
  G irama  = "lambat"       (setiap adegan di atas 3 detik, nol potongan cepat)

Sumbu lain yang dibawanya:
  A komposisi = kartu melayang di tengah
  B subjek    = angka raksasa (satu glif besar di muka kartu)
  C gerak     = diam (tidak ada gerak kamera sama sekali)
  D teks      = bawah
  E kepadatan = satu kalimat

Catatan kejujuran: modul ini TIDAK diturunkan dari riset desain harian.
Riset terkunci sejak 16 Desember karena kredit vidIQ habis. Arah "merah penuh"
dan "lambat" datang dari analisis kehabisan sumbu `sumbu.py` 17 Desember, yang
menyebut keduanya sebagai satu-satunya nilai yang tersisa dan dapat dikerjakan
tanpa modul baru maupun riset. Itu rotasi terukur, bukan temuan riset, dan
dicatat demikian di Bagian 4 dan Bagian 5 dokumen riset desain.
"""
from PIL import Image, ImageDraw
import brand as B
from kartu import bungkus_seimbang

W, H = B.W, B.H

# Kartu melayang: lebar penuh dikurangi tepi, dipasang di tengah tinggi layar.
KARTU_X0, KARTU_X1 = 96, W - 96
KARTU_Y0, KARTU_Y1 = 384, 1210
RADIUS = 44


def _kartu(d):
    """Kartu putih melayang, dengan bayangan padat ala cetak (bukan blur)."""
    d.rounded_rectangle([KARTU_X0 + 14, KARTU_Y0 + 16, KARTU_X1 + 14, KARTU_Y1 + 16],
                        radius=RADIUS, fill="#A31B1D")
    d.rounded_rectangle([KARTU_X0, KARTU_Y0, KARTU_X1, KARTU_Y1],
                        radius=RADIUS, fill=B.PUTIH)


def _silang(d, cx, cy, r, warna, tebal):
    """Glif silang digambar dengan garis. Glif centang/silang tidak ada di
    fonta yang dipakai dan keluar sebagai kotak kosong — pelajaran 8 Des."""
    d.line([cx - r, cy - r, cx + r, cy + r], fill=warna, width=tebal)
    d.line([cx - r, cy + r, cx + r, cy - r], fill=warna, width=tebal)


def _glif(d, glif):
    """Satu glif raksasa di muka kartu, dipusatkan pada kotak kartu."""
    cx = (KARTU_X0 + KARTU_X1) // 2
    cy = (KARTU_Y0 + KARTU_Y1) // 2
    if glif == "silang":
        _silang(d, cx, cy, 168, B.MERAH, 56)
        return
    font = B.f(B.JUDUL, 420)
    kotak = d.textbbox((0, 0), glif, font=font)
    d.text((cx - (kotak[0] + kotak[2]) / 2, cy - (kotak[1] + kotak[3]) / 2),
           glif, font=font, fill=B.HITAM)


def _alis(d, teks):
    """Label kecil di atas kartu, di atas bidang merah."""
    font = B.f(B.MONO, 34)
    lebar = d.textlength(teks, font=font)
    d.text(((W - lebar) / 2, KARTU_Y0 - 104), teks, font=font, fill=B.PUTIH)


def _kaki(img, teks):
    """Pita kaki dua baris di dasar layar, di atas bidang merah."""
    d = ImageDraw.Draw(img)
    font = B.f(B.TUBUH, 23)
    baris = B.bungkus(d, teks, font, W - 160)[:2]
    y = H - 150
    for b in baris:
        lebar = d.textlength(b, font=font)
        d.text(((W - lebar) / 2, y), b, font=font, fill="#F2C3C3")
        y += 32


def bingkai(glif, alis, kalimat, kaki):
    """Satu bingkai utuh. Tidak ada parameter gerak: sumbu C modul ini DIAM."""
    img = Image.new("RGB", (W, H), B.MERAH)
    d = ImageDraw.Draw(img)

    _kartu(d)
    _glif(d, glif)
    _alis(d, alis)

    # Satu kalimat, di BAWAH kartu, putih di atas merah.
    font = B.f(B.JUDUL, 62)
    baris = bungkus_seimbang(d, kalimat, font, W - 160)
    langkah = int(62 * 1.18)
    tinggi_blok = langkah * len(baris)
    atas, bawah = KARTU_Y1, H - 182
    y = atas + (bawah - atas - tinggi_blok) // 2
    for b in baris:
        lebar = d.textlength(b, font=font)
        d.text(((W - lebar) / 2, y), b, font=font, fill=B.PUTIH)
        y += langkah

    _kaki(img, kaki)
    d = ImageDraw.Draw(img)
    fh = B.f(B.MONO, 26)
    lh = d.textlength("@15ukma", font=fh)
    d.text(((W - lh) / 2, H - 72), "@15ukma", font=fh, fill="#F2C3C3")
    return img
