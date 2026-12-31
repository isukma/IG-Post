# -*- coding: utf-8 -*-
"""adu.py — satu baris diadu dengan DERETAN ACUAN, yang cocok menyala.

Dibangun 31 Desember 2026, diturunkan dari riset desain hari ini
(@calculusphile, pencilan TikTok 690,0x median kreatornya, 652 pengikut).
Yang dipinjam: KERANGKA, bukan isinya. Pada materi aslinya sebuah jejak
yang dibuat penonton diadu dengan deretan jejak acuan, dan kecocokan
terdekat yang menjadi vonis. Di sini jejaknya adalah satu kalimat iklan,
dan deretan acuannya daftar kata yang Lampiran I PerBPOM 34/2022 larang.

Dua hal dipaksa oleh KODE, bukan oleh niat, supaya pinjamannya tidak
dapat hilang di tengah jalan:

  nyala()   MENOLAK menyalakan sebuah baris acuan selama garis adu belum
            mencapai baris itu. Kalau vonis dapat muncul tanpa pengaduan
            benar-benar terjadi, yang dipinjam hari ini lenyap dan yang
            tersisa hanya kartu berwarna. Jadi ia dibuat MUSTAHIL, bukan
            sekadar dihindari — pola yang sama dengan vonis() pada uji.py
            29 Des dan jam() pada hitung.py 30 Des.

  kalimat() MENOLAK lebih dari satu kalimat dan lebih dari 14 kata,
            sehingga sumbu E "satu kalimat" dipaksa kode. Pemeriksa
            kalimatnya memakai [.!?](?=\\s|$) supaya titik pada singkatan
            tidak terbaca sebagai akhir kalimat (pelajaran uji.py).

Palet: nol warna di luar Brand Kit. Badan kartu memakai abu netral
#171714 yang saturasinya nol, sehingga ia tidak terhitung sebagai gugus
warna oleh sapu_media.py. Glif dilarang diketik: silang dan centang
digambar dengan d.line, mengikuti pelajaran glif `●` dan `✓`.
"""
import re
from PIL import ImageDraw
import sys
sys.path.insert(0, "/home/claude/ig2")
import brand as B
from kartu import bungkus_seimbang

W, H = B.W, B.H
MARGIN = 64
# sumbu A "belah dua vertikal": satu jahitan tetap, dua kolom yang tidak
# pernah berpindah. Kolom kiri memegang BENDA (kartu iklan), kolom kanan
# memegang ACUAN (daftar larangan).
JAHITAN = 548
KIRI_X0, KIRI_X1 = MARGIN, JAHITAN - 18
KANAN_X0, KANAN_X1 = JAHITAN + 18, W - MARGIN

KARTU_Y0, KARTU_Y1 = 330, 1230
DAFTAR_Y0 = 370
BARIS_T = 190                      # tinggi satu baris acuan
BARIS_H = 170                      # tinggi kotaknya
TALLY_Y0, TALLY_Y1 = 1490, 1606    # pita hitungan kecocokan
KAKI_Y = 1760
ALIS_Y = 190
KAL_Y = 1296

KARTU_BG = "#171714"               # abu netral, saturasi nol
RANGKA = "#3A3A36"                 # abu netral


def kanvas(bg=B.HITAM):
    img = B.kanvas(bg)
    return img, ImageDraw.Draw(img)


def _silang(d, x, y, r, warna, tebal=7):
    d.line([(x - r, y - r), (x + r, y + r)], fill=warna, width=tebal)
    d.line([(x - r, y + r), (x + r, y - r)], fill=warna, width=tebal)


def _centang(d, x, y, r, warna, tebal=7):
    d.line([(x - r, y), (x - r * 0.25, y + r * 0.7)], fill=warna, width=tebal)
    d.line([(x - r * 0.25, y + r * 0.7), (x + r, y - r * 0.8)], fill=warna, width=tebal)


def alis(d, teks, y=ALIS_Y, warna=B.PUTIH):
    fo = B.f(B.TUBUH_B, 34)
    for i, b in enumerate(bungkus_seimbang(d, teks.upper(), fo, W - 2 * MARGIN)):
        w, _ = B.ukur(d, b, fo)
        d.text(((W - w) / 2, y + i * 44), b, font=fo, fill=warna)


def kartu_iklan(d, baris, garis_bawah=None, dicoret=False, pudar=False):
    """Kolom KIRI — benda yang diperiksa: satu kartu iklan digambar sendiri.

    Tidak punya parameter vonis. Benda yang diuji mustahil membawa
    hasilnya sendiri; hasilnya hanya ada di kolom kanan, dan hanya
    sesudah garis adu lewat.
    """
    d.rounded_rectangle([KIRI_X0, KARTU_Y0, KIRI_X1, KARTU_Y1], 22,
                        fill=KARTU_BG, outline=RANGKA, width=3)
    fl = B.f(B.TUBUH_B, 26)
    d.text((KIRI_X0 + 28, KARTU_Y0 + 24), "IKLAN", font=fl, fill=B.ABU)
    # kemasan generik: kotak tanpa merek, tanpa logo, tanpa tangkapan layar
    bx0, by0, bx1, by1 = KIRI_X0 + 118, KARTU_Y0 + 86, KIRI_X1 - 118, KARTU_Y0 + 430
    gk = RANGKA if pudar else B.ABU
    d.rounded_rectangle([bx0, by0, bx1, by1], 16, outline=gk, width=5)
    for dy, lw in ((88, 10), (150, 8), (206, 8)):
        d.line([(bx0 + 30, by0 + dy), (bx1 - 30 if dy == 88 else bx0 + 150, by0 + dy)],
               fill=gk, width=lw)
    d.rounded_rectangle([bx0 + 30, by1 - 92, bx1 - 30, by1 - 34], 10,
                        fill=RANGKA if pudar else "#2A2A26")
    if pudar:
        d.text((bx0, by1 + 14), "TIDAK DINILAI DI SINI", font=B.f(B.TUBUH_B, 24),
               fill=B.ABU)

    ft = B.f(B.JUDUL, 44)
    y = by1 + 62
    simpan = {}
    for b in bungkus_seimbang(d, baris, ft, KIRI_X1 - KIRI_X0 - 56):
        d.text((KIRI_X0 + 28, y), b, font=ft, fill=B.PUTIH)
        simpan[b] = y
        y += 58
    # Garis bawah dicari PER KATA, bukan sebagai untaian utuh: frasa yang
    # terbungkus ke baris berikutnya tidak akan pernah ketemu kalau dicari
    # utuh, dan kegagalannya DIAM — garis bawahnya hanya tidak muncul.
    # Cacat nomor 4 contact sheet 31 Des.
    if garis_bawah:
        cari = [k.strip(".,").lower() for k in garis_bawah.split()]
        for b, yy in simpan.items():
            x = KIRI_X0 + 28
            for kata in b.split(" "):
                w = B.ukur(d, kata, ft)[0]
                if kata.strip(".,").lower() in cari:
                    d.line([(x, yy + 54), (x + w, yy + 54)], fill=B.MERAH_T, width=6)
                x += w + B.ukur(d, " ", ft)[0] + 4
    if dicoret:
        # Coret MENEMBUS kalimatnya, bukan garis lepas di bawah kartu:
        # garis lepas terbaca sebagai kekeliruan render, bukan sebagai
        # maksudnya. Cacat nomor 9 contact sheet 31 Des.
        for b, yy in simpan.items():
            w = B.ukur(d, b, ft)[0]
            d.line([(KIRI_X0 + 28, yy + 26), (KIRI_X0 + 28 + w, yy + 26)],
                   fill=B.MERAH_T, width=5)


class Acuan:
    """Kolom KANAN — deretan acuan, dan garis adu yang menyusurinya."""

    def __init__(self, entri):
        self.entri = list(entri)

    def y(self, i):
        return DAFTAR_Y0 + i * BARIS_T

    def gambar(self, d, y_adu=None, nyala=None):
        """nyala: indeks baris yang menyala, satu angka atau beberapa.
        DITOLAK bila garis adu belum mencapai baris itu — lihat docstring."""
        fo = B.f(B.TUBUH_B, 32)
        fk = B.f(B.TUBUH, 26)
        if nyala is None:
            hidup_set = set()
        elif isinstance(nyala, int):
            hidup_set = {nyala}
        else:
            hidup_set = set(nyala)
        for i in sorted(hidup_set):
            if y_adu is None or y_adu < self.y(i):
                raise ValueError(
                    "nyala ditolak: garis adu belum mencapai baris %d "
                    "(y_adu=%r, baris pada y=%d). Vonis tanpa pengaduan "
                    "membatalkan pinjaman riset 31 Des." % (i, y_adu, self.y(i)))
        d.text((KANAN_X0, DAFTAR_Y0 - 72), "TIDAK BOLEH DIPAKAI",
               font=B.f(B.TUBUH_B, 26), fill=B.ABU)
        for i, (judul, ket) in enumerate(self.entri):
            y = self.y(i)
            hidup = (i in hidup_set)
            d.rounded_rectangle([KANAN_X0, y, KANAN_X1, y + BARIS_H], 14,
                                fill=B.MERAH if hidup else KARTU_BG,
                                outline=B.MERAH_T if hidup else RANGKA, width=3)
            d.text((KANAN_X0 + 24, y + 34), judul, font=fo, fill=B.PUTIH)
            for j, bk in enumerate(bungkus_seimbang(d, ket, fk, KANAN_X1 - KANAN_X0 - 110)):
                d.text((KANAN_X0 + 24, y + 86 + j * 34), bk, font=fk,
                       fill=B.PUTIH if hidup else B.ABU)
            if hidup:
                _silang(d, KANAN_X1 - 46, y + 74, 18, B.PUTIH, 7)
        if y_adu is not None:
            d.line([(KANAN_X0 - 26, y_adu), (KANAN_X1 + 10, y_adu)],
                   fill=B.MERAH_T, width=9)
            d.polygon([(KANAN_X0 - 42, y_adu - 20), (KANAN_X0 - 42, y_adu + 20),
                       (KANAN_X0 - 12, y_adu)], fill=B.MERAH_T)


_AKHIR = re.compile(r"[.!?](?=\s|$)")


def tally(d, n, total=4):
    """Pita hitungan kecocokan. Angkanya DITURUNKAN dari baris yang
    menyala, jadi ia tidak dapat mengklaim lebih daripada yang benar-benar
    sudah diadu."""
    d.rounded_rectangle([MARGIN, TALLY_Y0, W - MARGIN, TALLY_Y1], 14,
                        fill=KARTU_BG, outline=RANGKA, width=3)
    fk = B.f(B.TUBUH_B, 28)
    d.text((MARGIN + 26, TALLY_Y0 + 34), "COCOK DENGAN DAFTAR", font=fk, fill=B.ABU)
    fa = B.f(B.JUDUL, 46)
    t = f"{n} DARI {total}"
    w, _ = B.ukur(d, t, fa)
    d.text((W - MARGIN - 26 - w, TALLY_Y0 + 24), t, font=fa,
           fill=B.MERAH_T if n else B.ABU)


def kalimat(d, teks, y=KAL_Y, warna=B.PUTIH):
    """Sumbu E 'satu kalimat', dipaksa kode."""
    if len(_AKHIR.findall(teks.strip())) > 1:
        raise ValueError("kalimat() menolak lebih dari satu kalimat: %r" % teks)
    if len(teks.split()) > 14:
        raise ValueError("kalimat() menolak lebih dari 14 kata: %r" % teks)
    fo = B.f(B.JUDUL, 50)
    for i, b in enumerate(bungkus_seimbang(d, teks, fo, W - 2 * MARGIN)):
        w, _ = B.ukur(d, b, fo)
        d.text(((W - w) / 2, y + i * 62), b, font=fo, fill=warna)


def kaki(d, teks, warna=B.ABU):
    fo = B.f(B.TUBUH_B, 24)
    for i, b in enumerate(bungkus_seimbang(d, teks.upper(), fo, W - 2 * MARGIN)):
        w, _ = B.ukur(d, b, fo)
        d.text(((W - w) / 2, KAKI_Y + i * 32), b, font=fo, fill=warna)


def bidang_hijau(kal, alis_teks=None, kaki_teks=None, centang=False):
    """Adegan penutup: bidang HIJAU penuh Brand Kit, tanpa dua kolom.

    Dipakai hanya pada tingkat kesimpulan, supaya sumbu F terbaca
    hitam-hijau dan bukan hitam polos.
    """
    img, d = kanvas(B.HIJAU)
    if alis_teks:
        alis(d, alis_teks, y=ALIS_Y, warna=B.PUTIH)
    if centang:
        fc = B.f(B.TUBUH_B, 40)
        for i, t in enumerate(("PERNAH", "BELUM")):
            x0 = MARGIN + 60 + i * ((W - 2 * MARGIN - 120) // 2 + 20)
            x1 = x0 + (W - 2 * MARGIN - 160) // 2
            d.rounded_rectangle([x0, 420, x1, 530], 16, outline=B.PUTIH, width=4)
            w, _ = B.ukur(d, t, fc)
            d.text((x0 + ((x1 - x0) - w) / 2, 450), t, font=fc, fill=B.PUTIH)
        _centang(d, W // 2, 720, 86, B.PUTIH, 14)
    fo = B.f(B.JUDUL, 62)
    baris = bungkus_seimbang(d, kal, fo, W - 2 * MARGIN - 60)
    y = 920 if centang else 560
    if not centang:
        fr = B.f(B.TUBUH_B, 36)
        for i, t in enumerate(("AMAN", "PALING, TERBAIK, EFEKTIF",
                               "DIJAMIN 100%", "TESTIMONI KHASIAT")):
            yy = 820 + i * 108
            d.rounded_rectangle([MARGIN + 40, yy, W - MARGIN - 40, yy + 86], 12,
                                outline=B.PUTIH, width=3)
            d.text((MARGIN + 76, yy + 24), t, font=fr, fill=B.PUTIH)
            _silang(d, W - MARGIN - 86, yy + 43, 16, B.PUTIH, 6)
    for i, b in enumerate(baris):
        w, _ = B.ukur(d, b, fo)
        d.text(((W - w) / 2, y + i * 76), b, font=fo, fill=B.PUTIH)
    if kaki_teks:
        kaki(d, kaki_teks, warna=B.PUTIH)
    B.tanda_air(img, B.PUTIH)
    return img


def bingkai(baris_iklan, kal, acuan, y_adu=None, nyala=None, alis_teks=None,
            kaki_teks=None, garis_bawah=None, dicoret=False, pudar=False):
    img, d = kanvas()
    if alis_teks:
        alis(d, alis_teks)
    # jahitan tetap: sumbu A tidak pernah berpindah
    d.line([(JAHITAN, KARTU_Y0 - 110), (JAHITAN, KARTU_Y1)],
           fill=RANGKA, width=3)
    kartu_iklan(d, baris_iklan, garis_bawah=garis_bawah, dicoret=dicoret, pudar=pudar)
    acuan.gambar(d, y_adu=y_adu, nyala=nyala)
    n = 0 if nyala is None else (1 if isinstance(nyala, int) else len(nyala))
    tally(d, n, len(acuan.entri))
    kalimat(d, kal)
    if kaki_teks:
        kaki(d, kaki_teks)
    B.tanda_air(img)
    return img
