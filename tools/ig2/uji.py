# -*- coding: utf-8 -*-
"""uji.py — UJI DIJALANKAN DI LAYAR, DAN HASILNYA TERLIHAT.

Diturunkan dari riset desain 29 Desember 2026, pencilan Instagram
@byte_theory.tech (249,2x median kreatornya, 178 pengikut, 53 detik). Yang
dipinjam KERANGKANYA: nasihatnya tidak diucapkan, melainkan DIJALANKAN di
depan penonton — sang ayah meminta penelepon melambaikan tangan di depan
wajahnya, dan gambar penelepon itu rusak di layar. Benda yang diuji berubah
BUKAN dengan sendirinya, melainkan KARENA ujinya dikenakan padanya.

Yang TIDAK dipinjam: animasi 3D, tokoh, naskah, teks, rekaman, musik, nomor
layanan negara lain, dan seluruh warna kreatornya. Palet tetap Brand Kit.

Satu nilai sumbu baru yang didaftarkan hari ini:
  C gerak : "uji dijalankan di layar, hasilnya terlihat"

Pengaman yang dipaksa KODE, bukan niat:
  - slab() TIDAK punya parameter vonis. Benda yang diuji mustahil membawa
    hasilnya sendiri; hasil hanya dapat digambar lewat vonis().
  - vonis() MENOLAK digambar sebelum garis uji melewati dasar slab. Kalau ia
    bisa muncul tanpa ujinya, yang dipinjam hilang — itu intinya.
  - kalimat() MENOLAK lebih dari satu kalimat dan lebih dari 14 kata
    → sumbu E "satu kalimat" dipaksa kode.
  - blok_digit() menggambar BLOK NETRAL, bukan angka. Materi ini tidak boleh
    memuat nomor rekening, bahkan nomor rekaan (Aturan Format butir 6).
"""
import sys
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image, ImageDraw
import brand as B

W, H = 1080, 1920

SLAB_Y0, SLAB_Y1 = 486, 1120      # benda yang diuji, tepi ke tepi (sumbu A)
KOP_Y0, KOP_Y1 = 320, 436         # strip alamat, bagian dari benda yang sama
LANGKAH_Y = 1540
MARGIN = 72
SLAB_BG = B.PUTIH
KAKI_Y = 1792


def kanvas():
    """Sumbu F 'hijau penuh': bidang hijau Brand Kit menutup layar."""
    return Image.new("RGB", (W, H), B.HIJAU)


def blok_digit(d, x, y, n, tinggi=58, lebar=34, celah=16, warna=B.HITAM):
    """Digit sebagai BLOK NETRAL. Tidak pernah angka sungguhan.

    Warnanya hitam Brand Kit, bukan abu-abu baru: pelajaran cacat nomor 2
    contact sheet 27 Desember (warna di luar palet masuk sebagai bidang)."""
    for i in range(n):
        bx = x + i * (lebar + celah)
        d.rectangle([bx, y, bx + lebar, y + tinggi], fill=warna)
    return x + n * (lebar + celah) - celah


def slab(d, kepala, label, n_blok=12, coret_blok=False, sorot=False):
    """Benda yang diuji. TANPA parameter vonis: ia tidak dapat membawa hasilnya.

    Antarmuka digambar sendiri secara generik — tanpa logo, tanpa merek, tanpa
    tangkapan layar aplikasi nyata (Aturan Format butir 6).
    """
    d.rectangle([0, SLAB_Y0, W, SLAB_Y1], fill=SLAB_BG)
    d.rectangle([0, SLAB_Y0, W, SLAB_Y0 + 8], fill=B.HIJAU)
    d.rectangle([0, SLAB_Y1 - 8, W, SLAB_Y1], fill=B.HIJAU)
    d.text((MARGIN, SLAB_Y0 + 54), kepala, font=B.f(B.MONO, 28), fill=B.HIJAU)
    d.line([MARGIN, SLAB_Y0 + 118, W - MARGIN, SLAB_Y0 + 118], fill=B.HIJAU, width=2)
    d.text((MARGIN, SLAB_Y0 + 164), label, font=B.f(B.TUBUH_B, 46), fill=B.HITAM)
    kanan = blok_digit(d, MARGIN, SLAB_Y0 + 262, n_blok)
    if coret_blok:
        d.line([MARGIN - 10, SLAB_Y0 + 291, kanan + 10, SLAB_Y0 + 291],
               fill=B.MERAH, width=6)
    d.line([MARGIN, SLAB_Y0 + 350, W - MARGIN, SLAB_Y0 + 350], fill=B.HIJAU, width=3)
    if sorot:
        d.rectangle([0, SLAB_Y0, W - 1, SLAB_Y1], outline=B.MERAH, width=10)
    return d


def kop(d, alamat="cekrekening.id", disalin=False):
    """Strip alamat: bagian dari benda yang sama, bukan tangkapan layar.

    Alamat kosong digambar sebagai kotak kosong dengan kursor — keadaan
    'belum ditempel', supaya langkah 2 benar-benar TERLIHAT terjadi."""
    d.rectangle([MARGIN, KOP_Y0, W - MARGIN, KOP_Y1], outline=B.PUTIH, width=4)
    if alamat:
        d.text((MARGIN + 34, KOP_Y0 + 36), alamat, font=B.f(B.MONO, 44), fill=B.PUTIH)
    else:
        d.rectangle([MARGIN + 34, KOP_Y0 + 34, MARGIN + 40, KOP_Y0 + 82], fill=B.PUTIH)
    if disalin:
        fnt = B.f(B.MONO, 24)
        t = "DISALIN"
        w = B.ukur(d, t, fnt)[0]
        d.rectangle([W - MARGIN - w - 44, KOP_Y0 + 30, W - MARGIN - 20, KOP_Y0 + 76],
                    fill=B.PUTIH)
        d.text((W - MARGIN - w - 32, KOP_Y0 + 38), t, font=fnt, fill=B.HIJAU)
    return d


def langkah(d, aktif=0, nama=("SALIN", "TEMPEL", "BACA")):
    """Tiga langkah di kaki bingkai. Satu yang aktif diisi putih."""
    lebar = (W - 2 * MARGIN - 2 * 24) // 3
    fnt = B.f(B.MONO, 26)
    for i, n in enumerate(nama):
        x0 = MARGIN + i * (lebar + 24)
        hidup = (i + 1) == aktif
        if hidup:
            d.rectangle([x0, LANGKAH_Y, x0 + lebar, LANGKAH_Y + 76], fill=B.PUTIH)
        else:
            d.rectangle([x0, LANGKAH_Y, x0 + lebar, LANGKAH_Y + 76],
                        outline=B.PUTIH, width=3)
        t = "%d  %s" % (i + 1, n)
        w = B.ukur(d, t, fnt)[0]
        d.text((x0 + (lebar - w) // 2, LANGKAH_Y + 24), t, font=fnt,
               fill=B.HIJAU if hidup else B.PUTIH)
    return d


def garis_uji(d, y, warna=B.MERAH):
    """Garis uji yang menyusur. Inilah 'ujinya', dan ia harus TERLIHAT."""
    if y is None:
        return d
    d.rectangle([0, y - 4, W, y + 4], fill=warna)
    # Jejak uji DIARSIR, bukan diisi: nol warna baru masuk ke palet.
    for x in range(0, W, 22):
        d.line([x, y + 8, x + 12, y + 44], fill=warna, width=3)
    d.text((MARGIN, y + 58), "MEMERIKSA", font=B.f(B.MONO, 26), fill=warna)
    return d


def catatan(d, label, nilai):
    """Dipakai menggantikan vonis ketika yang ditunjukkan bukan hasil uji,
    melainkan SEBAB hasil itu tidak berarti apa-apa."""
    y0 = SLAB_Y1 - 230
    d.rectangle([MARGIN, y0, W - MARGIN, y0 + 118], outline=B.HITAM, width=4)
    d.text((MARGIN + 28, y0 + 22), label, font=B.f(B.MONO, 26), fill=B.HIJAU)
    d.text((MARGIN + 28, y0 + 58), nilai, font=B.f(B.TUBUH_B, 44), fill=B.HITAM)
    return d


def tombol(d, kiri, kanan, coret_kanan=False):
    """Dua tombol di kaki bingkai, menggantikan strip langkah."""
    lebar = (W - 2 * MARGIN - 28) // 2
    fnt = B.f(B.TUBUH_B, 34)
    d.rectangle([MARGIN, LANGKAH_Y, MARGIN + lebar, LANGKAH_Y + 96], fill=B.MERAH)
    w = B.ukur(d, kiri, fnt)[0]
    d.text((MARGIN + (lebar - w) // 2, LANGKAH_Y + 26), kiri, font=fnt, fill=B.PUTIH)
    x0 = MARGIN + lebar + 28
    d.rectangle([x0, LANGKAH_Y, x0 + lebar, LANGKAH_Y + 96], outline=B.PUTIH, width=3)
    w2 = B.ukur(d, kanan, fnt)[0]
    d.text((x0 + (lebar - w2) // 2, LANGKAH_Y + 26), kanan, font=fnt, fill=B.PUTIH)
    if coret_kanan:
        d.line([x0 + 18, LANGKAH_Y + 48, x0 + lebar - 18, LANGKAH_Y + 48],
               fill=B.MERAH, width=6)
    return d


def vonis(d, teks, y_uji, warna=B.MERAH, fg=B.PUTIH, coret=False):
    """Hasil uji. MENOLAK muncul sebelum garis uji melewati dasar slab."""
    if y_uji is None or y_uji < SLAB_Y1:
        raise ValueError(
            "vonis() dipanggil sebelum uji selesai (y_uji=%r < %d). "
            "Hasil tanpa uji membatalkan pinjaman riset modul ini." % (y_uji, SLAB_Y1))
    kata = teks.split()
    if len(kata) > 3:
        raise ValueError("vonis() maksimal tiga kata, diberi %d: %r" % (len(kata), teks))
    fnt = B.f(B.JUDUL, 72)
    w = B.ukur(d, teks, fnt)[0]
    x0 = (W - w) // 2 - 42
    x1 = (W + w) // 2 + 42
    y0 = SLAB_Y1 - 230
    d.rectangle([x0, y0, x1, y0 + 118], fill=warna)
    d.text(((W - w) // 2, y0 + 20), teks, font=fnt, fill=fg)
    if coret:
        d.line([x0 - 18, y0 + 59, x1 + 18, y0 + 59], fill=B.MERAH, width=7)
    return d


def kalimat(d, teks, y=1200, warna=B.PUTIH):
    """Sumbu E 'satu kalimat', sumbu D 'tengah menimpa subjek'.

    MENOLAK lebih dari satu kalimat dan lebih dari 14 kata.
    """
    inti = teks.strip()
    import re as _re
    # Titik pada alamat seperti cekrekening.id BUKAN akhir kalimat.
    if len(_re.findall(r"[.!?](?=\s|$)", inti)) > 1:
        raise ValueError("kalimat() hanya menerima SATU kalimat: %r" % teks)
    if len(inti.split()) > 14:
        raise ValueError("kalimat() maksimal 14 kata, diberi %d: %r"
                         % (len(inti.split()), teks))
    fnt = B.f(B.JUDUL, 68)
    B.blok(d, MARGIN, y, inti, fnt, warna, W - 2 * MARGIN, spasi=1.16, align="left")
    return d


def alis(d, teks, y=250, warna=B.PUTIH):
    d.text((MARGIN, y), teks, font=B.f(B.MONO, 30), fill=warna)
    return d


def kaki(d, teks):
    d.rectangle([0, KAKI_Y, W, H], fill=B.HITAM)
    fnt = B.f(B.MONO, 24)
    w = B.ukur(d, teks, fnt)[0]
    d.text(((W - w) // 2, KAKI_Y + 32), teks, font=fnt, fill=B.PUTIH)
    fnt2 = B.f(B.MONO, 22)
    w2 = B.ukur(d, "@15ukma", fnt2)[0]
    d.text(((W - w2) // 2, KAKI_Y + 74), "@15ukma", font=fnt2, fill=B.HIJAU)
    return d


def bingkai(kepala, label, kal, y_uji=None, vonis_teks=None, vonis_warna=B.MERAH,
            alis_teks=None, kaki_teks="", n_blok=12, vonis_fg=B.PUTIH,
            alamat="cekrekening.id", disalin=False, langkah_aktif=0,
            catatan_isi=None, coret_vonis=False, coret_blok=False,
            sorot_slab=False, tombol_isi=None, langkah_kosong=False):
    img = kanvas()
    d = ImageDraw.Draw(img)
    if alis_teks:
        alis(d, alis_teks)
    kop(d, alamat, disalin)
    slab(d, kepala, label, n_blok, coret_blok, sorot_slab)
    if vonis_teks and catatan_isi:
        raise ValueError("vonis dan catatan tidak boleh dipakai bersama")
    if vonis_teks:
        vonis(d, vonis_teks, y_uji, vonis_warna, vonis_fg, coret_vonis)
    if catatan_isi:
        catatan(d, *catatan_isi)
    garis_uji(d, y_uji if (y_uji is not None and y_uji <= SLAB_Y1) else None)
    if kal:
        kalimat(d, kal)
    if tombol_isi:
        tombol(d, *tombol_isi)
    elif langkah_aktif or langkah_kosong:
        langkah(d, langkah_aktif)
    kaki(d, kaki_teks)
    return img
