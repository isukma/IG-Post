# -*- coding: utf-8 -*-
"""kartu.py — mesin carousel 1080x1350 @15ukma.
Dibangun 15 Desember 2026 untuk membangun ulang carousel 15 Desember
("kesepakatan digital keluarga") yang versi Novembernya memakai palet
biru dongker-sian di luar Brand Kit dan memuat baris kredensial.

Palet WAJIB Brand Kit Canva kAHZE4nGRXo:
    merah #C82224 · hijau #1E6350 · hitam #0D0D0B · putih #FAFAFA
Turunan keterbacaan di atas hitam diambil dari brand.py, tidak dikarang
di sini: HIJAU_T, MERAH_T, ABU.

Tanpa foto latar. Latar rata HITAM, sehingga warna dominan berkas hasil
dapat diukur dan selalu cocok dengan Brand Kit.
"""
import os
from PIL import Image, ImageDraw

from brand import (MERAH, HIJAU, HITAM, PUTIH, HIJAU_T, MERAH_T, ABU,
                   JUDUL, TUBUH, TUBUH_B, MONO, f, bungkus, blok_tinggi)

W, H = 1080, 1350
M = 76                      # margin kiri-kanan
GARIS = "#24241F"           # rel kosong bilah kemajuan, abu gelap netral


def _kanvas():
    return Image.new("RGB", (W, H), HITAM)


def _blok(d, x, y, teks, font, warna, lebar, spasi=1.18):
    lh = int(font.size * spasi)
    for baris in bungkus(d, teks, font, lebar):
        d.text((x, y), baris, font=font, fill=warna)
        y += lh
    return y


def _kepala(d, nomor, total=9):
    """Bilah atas: handle, nomor slide, bilah kemajuan merah."""
    d.text((M, 64), "@15ukma", font=f(MONO, 26), fill=ABU)
    kanan = "%02d / %02d" % (nomor, total)
    fw = d.textlength(kanan, font=f(MONO, 26))
    d.text((W - M - fw, 64), kanan, font=f(MONO, 26), fill=ABU)
    y = 118
    d.rectangle([M, y, W - M, y + 5], fill=GARIS)
    d.rectangle([M, y, M + int((W - 2 * M) * nomor / total), y + 5], fill=MERAH)


def _kaki(d, kiri, kanan, warna_kanan=HIJAU_T):
    y = H - 92
    d.text((M, y), kiri, font=f(MONO, 24), fill=ABU)
    fw = d.textlength(kanan, font=f(MONO, 24))
    d.text((W - M - fw, y), kanan, font=f(MONO, 24), fill=warna_kanan)


def bungkus_seimbang(d, teks, font, lebar):
    """Bungkus dengan jumlah baris yang sama, tetapi panjang baris merata.

    Pembungkus rakus meninggalkan kata yatim di baris terakhir, misalnya
    "Kode enam digit tidak / pernah". Di sini lebar dipersempit sampai
    sesempit mungkin tanpa menambah jumlah baris, sehingga katanya terbagi
    rata. Tidak ada kata yang hilang atau diubah.
    """
    n = len(bungkus(d, teks, font, lebar))
    if n <= 1:
        return bungkus(d, teks, font, lebar)
    lo, hi = 1, lebar
    while lo < hi:
        tengah = (lo + hi) // 2
        if len(bungkus(d, teks, font, tengah)) <= n:
            hi = tengah
        else:
            lo = tengah + 1
    return bungkus(d, teks, font, lo)


def _judul(d, y, putih, aksen, ukuran=78, lebar=None):
    """Judul: baris putih lalu baris aksen hijau. Kembalikan y setelah judul."""
    lebar = lebar or (W - 2 * M)
    font = f(JUDUL, ukuran)
    lh = int(ukuran * 1.14)
    for b in bungkus_seimbang(d, putih, font, lebar):
        d.text((M, y), b, font=font, fill=PUTIH)
        y += lh
    if aksen:
        for b in bungkus_seimbang(d, aksen, font, lebar):
            d.text((M, y), b, font=font, fill=HIJAU_T)
            y += lh
    return y


def _tinggi_judul(d, putih, aksen, ukuran):
    font = f(JUDUL, ukuran)
    lebar = W - 2 * M
    n = len(bungkus(d, putih, font, lebar))
    if aksen:
        n += len(bungkus(d, aksen, font, lebar))
    return n * int(ukuran * 1.14)


def _badan(d, y, teks, lebar=None):
    """Paragraf badan dengan palang hijau di tepi kiri."""
    lebar = lebar or (W - 2 * M - 34)
    font = f(TUBUH, 37)
    tinggi = blok_tinggi(d, teks, font, lebar, spasi=1.45)
    d.rectangle([M, y, M + 6, y + tinggi - 12], fill=HIJAU)
    _blok(d, M + 34, y, teks, font, PUTIH, lebar, spasi=1.45)
    return y + tinggi


def _mulai(tinggi_isi, atas=196, bawah=138):
    """Letakkan kelompok isi di tengah ruang antara bilah atas dan kaki."""
    return atas + max(0, ((H - bawah) - atas - tinggi_isi) // 2)


def sampul(alis_teks, judul_putih, judul_aksen, badan, kaki_kiri):
    img = _kanvas()
    d = ImageDraw.Draw(img)
    _kepala(d, 1)
    uk, sp_alis, sp_badan = 84, 70, 60
    tinggi = (26 + sp_alis + _tinggi_judul(d, judul_putih, judul_aksen, uk)
              + sp_badan
              + blok_tinggi(d, badan, f(TUBUH, 37), W - 2 * M - 34, spasi=1.45))
    y = _mulai(tinggi)
    d.text((M, y), alis_teks, font=f(MONO, 26), fill=MERAH_T)
    y = _judul(d, y + 26 + sp_alis, judul_putih, judul_aksen, ukuran=uk)
    _badan(d, y + sp_badan, badan)
    _kaki(d, kaki_kiri, "GESER →")
    return img


def butir(nomor_slide, nomor_butir, judul_putih, judul_aksen, badan):
    img = _kanvas()
    d = ImageDraw.Draw(img)
    _kepala(d, nomor_slide)
    uk, sp_alis, sp_badan = 72, 66, 52
    tinggi = (28 + sp_alis + _tinggi_judul(d, judul_putih, judul_aksen, uk)
              + sp_badan
              + blok_tinggi(d, badan, f(TUBUH, 37), W - 2 * M - 34, spasi=1.45))
    y = _mulai(tinggi)
    d.text((M, y), "// BUTIR %d" % nomor_butir, font=f(MONO, 28), fill=MERAH_T)
    y = _judul(d, y + 28 + sp_alis, judul_putih, judul_aksen, ukuran=uk)
    _badan(d, y + sp_badan, badan)
    _kaki(d, "%d DARI 9" % nomor_slide, "GESER →")
    return img


def _tinggi_kartu(d, putih, aksen, kartu, catatan):
    fv = f(TUBUH_B, 33)
    lebar_isi = W - 2 * M - 64
    t = 26 + 60 + _tinggi_judul(d, putih, aksen, 70) + 48
    for _, nilai in kartu:
        t += 46 + 34 + len(bungkus(d, nilai, fv, lebar_isi)) * int(fv.size * 1.3) + 26 + 22
    return t + 16 + blok_tinggi(d, catatan, f(TUBUH, 30), W - 2 * M, spasi=1.35)


def kartu_nomor(alis_teks, judul_putih, judul_aksen, kartu, catatan):
    """Slide penutup: daftar kanal resmi di dalam kotak bergaris hijau."""
    img = _kanvas()
    d = ImageDraw.Draw(img)
    _kepala(d, 9)
    y0 = _mulai(_tinggi_kartu(d, judul_putih, judul_aksen, kartu, catatan))
    d.text((M, y0), alis_teks, font=f(MONO, 26), fill=MERAH_T)
    y = _judul(d, y0 + 26 + 60, judul_putih, judul_aksen, ukuran=70)
    y += 48
    fl = f(MONO, 24)
    fv = f(TUBUH_B, 33)
    lebar_isi = W - 2 * M - 64
    for label, nilai in kartu:
        baris = bungkus(d, nilai, fv, lebar_isi)
        tinggi = 46 + 34 + len(baris) * int(fv.size * 1.3) + 26
        d.rounded_rectangle([M, y, W - M, y + tinggi], radius=14,
                            outline=HIJAU, width=3)
        d.rectangle([M, y + 16, M + 5, y + tinggi - 16], fill=MERAH)
        d.text((M + 32, y + 30), label, font=fl, fill=ABU)
        yy = y + 30 + 44
        for b in baris:
            d.text((M + 32, yy), b, font=fv, fill=PUTIH)
            yy += int(fv.size * 1.3)
        y += tinggi + 22
    _blok(d, M, y + 16, catatan, f(TUBUH, 30), ABU, W - 2 * M, spasi=1.35)
    _kaki(d, "@15UKMA · AMAN DIGITAL", "SIMPAN ↓")
    return img


def simpan(img, path):
    """Instagram hanya menerima JPEG. Bukan PNG."""
    img.convert("RGB").save(path, "JPEG", quality=92, optimize=True, subsampling=0)
    return path


def lembar_kontak(gambar, path, kolom=3, lebar_sel=360):
    """Contact sheet untuk tilik tata letak SEBELUM berkas akhir dipakai."""
    tinggi_sel = int(lebar_sel * H / W)
    baris = (len(gambar) + kolom - 1) // kolom
    sheet = Image.new("RGB", (kolom * lebar_sel, baris * tinggi_sel), "#1A1A17")
    for i, g in enumerate(gambar):
        sheet.paste(g.resize((lebar_sel, tinggi_sel), Image.LANCZOS),
                    ((i % kolom) * lebar_sel, (i // kolom) * tinggi_sel))
    sheet.save(path, "JPEG", quality=90)
    return path
