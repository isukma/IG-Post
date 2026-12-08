# -*- coding: utf-8 -*-
"""Tampilan percakapan @15ukma. Untuk materi bermodus penipuan yang
intinya ada pada kalimat pelaku. Tanpa logo, merek, nama orang nyata,
nomor rekening, maupun nomor telepon sungguhan."""
from PIL import Image, ImageDraw
from brand import (W, HITAM, PUTIH, MERAH, HIJAU, HIJAU_T, MERAH_T, ABU,
                   f, JUDUL, TUBUH, TUBUH_B, MONO, bungkus, blok, blok_tinggi)

KIRI_BADGE = 40
KIRI_KARTU = 128
KANAN_KARTU = W - 56
PAD = 30

# latar sorot
SOROT_HIJAU = "#E6F2EE"
SOROT_MERAH = "#FBE8E8"
GARIS = "#E2E2DE"


def tinggi_gelembung(d, badan, lebar_teks):
    ft = f(TUBUH, 34)
    return PAD + 48 + 18 + blok_tinggi(d, badan, ft, lebar_teks, spasi=1.32) + PAD


def gelembung(img, y, huruf, pengirim, badan, sorot=None, warna_badge=MERAH,
              tautan=None):
    """Satu gelembung pesan. sorot: None, 'hijau' atau 'merah'.
    tautan: potongan teks yang digambar merah bergaris bawah (contoh rekaan)."""
    d = ImageDraw.Draw(img)
    lebar_teks = KANAN_KARTU - KIRI_KARTU - 2 * PAD
    ft = f(TUBUH, 34)
    h = tinggi_gelembung(d, badan, lebar_teks)

    bg = PUTIH
    bar = None
    if sorot == "hijau":
        bg, bar = SOROT_HIJAU, HIJAU
    elif sorot == "merah":
        bg, bar = SOROT_MERAH, MERAH

    d.rounded_rectangle([KIRI_KARTU, y, KANAN_KARTU, y + h], radius=20,
                        fill=bg, outline=GARIS, width=2)
    if bar:
        d.rounded_rectangle([KIRI_KARTU, y, KIRI_KARTU + 10, y + h], radius=5, fill=bar)

    # badge A / B
    d.ellipse([KIRI_BADGE, y + 18, KIRI_BADGE + 64, y + 82], fill=warna_badge)
    fb = f(JUDUL, 36)
    tw = d.textlength(huruf, font=fb)
    d.text((KIRI_BADGE + (64 - tw) / 2, y + 30), huruf, font=fb, fill=PUTIH)

    # baris pengirim: kotak abu generik, nama, waktu
    tx = KIRI_KARTU + PAD
    d.rounded_rectangle([tx, y + PAD, tx + 34, y + PAD + 34], radius=6, fill="#D5D5D1")
    d.text((tx + 48, y + PAD - 2), pengirim, font=f(TUBUH_B, 27), fill=HITAM)
    d.text((tx + 48, y + PAD + 24), "sekarang", font=f(TUBUH, 19), fill=ABU)

    # badan
    ty = y + PAD + 48 + 18
    lh = int(ft.size * 1.32)
    for baris in bungkus(d, badan, ft, lebar_teks):
        if tautan and tautan in baris:
            pre = baris.split(tautan)[0]
            pw = d.textlength(pre, font=ft)
            d.text((tx, ty), pre, font=ft, fill=HITAM)
            d.text((tx + pw, ty), tautan, font=f(TUBUH_B, 34), fill=MERAH)
            lw = d.textlength(tautan, font=f(TUBUH_B, 34))
            d.line([(tx + pw, ty + 42), (tx + pw + lw, ty + 42)], fill=MERAH, width=3)
        else:
            d.text((tx, ty), baris, font=ft, fill=HITAM)
        ty += lh
    return y + h


def papan(pesan, y0=330, jarak=34):
    """Susun daftar pesan di atas lapisan transparan.
    pesan: list dict(huruf, pengirim, badan, sorot, warna_badge, tautan)."""
    lap = Image.new("RGBA", (W, 1920 - y0), (0, 0, 0, 0))
    y = 0
    for p in pesan:
        y = gelembung(lap, y, p["huruf"], p.get("pengirim", "BANK"), p["badan"],
                      p.get("sorot"), p.get("warna_badge", MERAH), p.get("tautan"))
        y += jarak
    return lap
