# -*- coding: utf-8 -*-
"""Perangkat tampilan 'penunjuk menyusur' — dibangun 10 Desember 2026.

Diturunkan dari riset desain 10 Desember 2026. Dua pencilan yang dibedah
(@protips_mobile 8,8 juta tayangan, @knoxapex 620,8 ribu tayangan dari akun
1,7 ribu pengikut) sama-sama memakai satu alat yang belum dimiliki mesin
render ini: penunjuk yang BERGERAK dan MENDARAT tepat di elemen yang
sedang dibicarakan, bukan teks yang menerangkan elemen itu.

Delapan gaya rumah yang ada semuanya berbasis tipografi dan kartu. Karena
itu perangkatnya dibangun baru, bukan gaya lama yang diberi nama baru.

Yang dipinjam: komposisi tumpukan bertingkat, penunjuk yang menyusur dan
mendarat, cincin sorot di titik sentuh, kepadatan teks satu kata, dan
urutan 'tunjukkan serangannya dulu, baru perbaikannya, lalu buktinya'.
Tidak ada teks, naskah, rekaman, gambar, atau ciri khas kreator mana pun
yang ikut diambil.

Palet tetap Brand Kit: merah #C82224, hijau #1E6350, hitam #0D0D0B,
putih #FAFAFA. Kebaruan tampilan tidak dicapai dengan keluar dari palet.
"""
from PIL import ImageDraw
import brand as B
from brand import f, JUDUL, TUBUH, TUBUH_B, MONO, W, H

# turunan netral untuk latar terang, bukan warna merek baru
KARTU = "#ECECE8"
GARIS = "#D4D4CE"
REDUP = "#9A9A94"


def _lerp(a, b, t):
    return a + (b - a) * t


def mulus(t):
    """Pelembut gerak, supaya penunjuk tidak bergerak kaku."""
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ---------- IKON APLIKASI, DIGAMBAR SENDIRI ----------
# Bentuk geometris umum. Bukan logo, bukan tiruan merek mana pun.

def ikon(d, x, y, s, jenis, warna):
    """Kotak ikon berisi bentuk geometris sederhana."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=int(s * 0.28), fill=warna)
    cx, cy = x + s / 2, y + s / 2
    p = B.PUTIH
    if jenis == "senter":
        d.polygon([(cx - s * 0.13, cy - s * 0.26), (cx + s * 0.13, cy - s * 0.26),
                   (cx + s * 0.07, cy + s * 0.05), (cx - s * 0.07, cy + s * 0.05)], fill=p)
        d.rectangle([cx - s * 0.07, cy + s * 0.05, cx + s * 0.07, cy + s * 0.26], fill=p)
    elif jenis == "foto":
        d.rounded_rectangle([cx - s * 0.26, cy - s * 0.20, cx + s * 0.26, cy + s * 0.22],
                            radius=int(s * 0.07), outline=p, width=max(2, int(s * 0.055)))
        d.ellipse([cx - s * 0.10, cy - s * 0.08, cx + s * 0.10, cy + s * 0.12],
                  outline=p, width=max(2, int(s * 0.055)))
    elif jenis == "game":
        d.rounded_rectangle([cx - s * 0.28, cy - s * 0.13, cx + s * 0.28, cy + s * 0.15],
                            radius=int(s * 0.13), outline=p, width=max(2, int(s * 0.055)))
        d.rectangle([cx - s * 0.19, cy - s * 0.01, cx - s * 0.07, cy + s * 0.03], fill=p)
        d.rectangle([cx - s * 0.15, cy - s * 0.05, cx - s * 0.11, cy + s * 0.07], fill=p)
        d.ellipse([cx + s * 0.09, cy - s * 0.04, cx + s * 0.17, cy + s * 0.04], fill=p)
    elif jenis == "pesan":
        d.rounded_rectangle([cx - s * 0.26, cy - s * 0.22, cx + s * 0.26, cy + s * 0.10],
                            radius=int(s * 0.09), fill=p)
        d.polygon([(cx - s * 0.14, cy + s * 0.09), (cx - s * 0.02, cy + s * 0.09),
                   (cx - s * 0.14, cy + s * 0.25)], fill=p)
    return x + s


# ---------- SATU BARIS IZIN ----------

def baris(d, x, y, lebar, nama, jenis, warna_ikon, nyala=True,
          tinggi=136, dicabut=False, sorot=False):
    """Satu baris daftar izin. Saklar di kanan.

    nyala=True  saklar hijau merek, izin masih diberikan
    dicabut=True baris diredupkan dan saklar dipindah ke kiri
    """
    d.rounded_rectangle([x, y, x + lebar, y + tinggi], radius=26,
                        fill=KARTU, outline=B.MERAH if sorot else GARIS,
                        width=5 if sorot else 2)
    s = 76
    iy = y + (tinggi - s) / 2
    ikon(d, x + 28, iy, s, jenis, REDUP if dicabut else warna_ikon)
    fn = f(TUBUH_B, 44)
    d.text((x + 28 + s + 28, y + (tinggi - 52) / 2), nama, font=fn,
           fill=REDUP if dicabut else B.HITAM)
    # saklar
    sw, sh = 104, 56
    sx, sy = x + lebar - sw - 28, y + (tinggi - sh) / 2
    if dicabut:
        d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=28, fill=GARIS)
        d.ellipse([sx + 4, sy + 4, sx + sh - 4, sy + sh - 4], fill=B.PUTIH)
    else:
        d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=28, fill=B.HIJAU)
        d.ellipse([sx + sw - sh + 4, sy + 4, sx + sw - 4, sy + sh - 4], fill=B.PUTIH)
    return sx + sw / 2, sy + sh / 2   # titik sentuh saklar


# ---------- PENUNJUK ----------

def penunjuk(d, x, y, mendarat=0.0, warna=None):
    """Penunjuk yang menyusur. mendarat 0..1 mengerutkan cincinnya.

    Inilah alat yang diambil dari riset: mata penonton dibawa ke titik
    sentuh, bukan diberi tahu lewat kalimat.
    """
    warna = warna or B.MERAH
    r_luar = _lerp(74, 40, mulus(mendarat))
    tebal = int(_lerp(5, 9, mulus(mendarat)))
    d.ellipse([x - r_luar, y - r_luar, x + r_luar, y + r_luar],
              outline=warna, width=tebal)
    r_dalam = _lerp(16, 24, mulus(mendarat))
    d.ellipse([x - r_dalam, y - r_dalam, x + r_dalam, y + r_dalam], fill=warna)


def label_susur(d, x, y, teks, warna=None, geser_kanan=False):
    """Satu kata yang ikut bergerak bersama penunjuk (sumbu D: menyusur)."""
    warna = warna or B.MERAH
    fn = f(MONO, 40)
    tw = d.textlength(teks, font=fn)
    pw, ph = tw + 44, 66
    px = x + 96 if geser_kanan else x - 96 - pw
    py = y - ph / 2
    px = max(24, min(W - pw - 24, px))
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=33, fill=warna)
    d.text((px + 22, py + 12), teks, font=fn, fill=B.PUTIH)


# ---------- REMAH JEJAK MENU ----------

def jejak(d, x, y, bagian, aktif=None):
    """Setelan › Aplikasi › Izin › SMS, dibangun bertahap."""
    fn = f(MONO, 34)
    for i, teks in enumerate(bagian):
        tw = d.textlength(teks, font=fn)
        pw = tw + 40
        hidup = (aktif is None or i <= aktif)
        warna = B.HITAM if (aktif is not None and i == aktif) else (KARTU if hidup else None)
        if warna is None:
            break
        d.rounded_rectangle([x, y, x + pw, y + 62], radius=18, fill=warna)
        d.text((x + 20, y + 13), teks, font=fn,
               fill=B.PUTIH if (aktif is not None and i == aktif) else B.HITAM)
        x += pw
        if i < len(bagian) - 1 and hidup:
            d.text((x + 12, y + 13), "›", font=fn, fill=REDUP)
            x += 40
    return x


# ---------- PENGHITUNG RAKSASA ----------

def penghitung(d, nilai, label, y=300, warna=None):
    """Angka besar di sumbu H: bingkai pembuka berupa angka."""
    warna = warna or B.MERAH
    fn = f(JUDUL, 300)
    teks = str(nilai)
    tw = d.textlength(teks, font=fn)
    d.text(((W - tw) / 2, y), teks, font=fn, fill=warna)
    fl = f(MONO, 38)
    lw = d.textlength(label, font=fl)
    d.text(((W - lw) / 2, y + 330), label, font=fl, fill=B.HITAM)


def kanvas_terang():
    return B.kanvas(B.PUTIH)
