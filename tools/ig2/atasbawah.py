#!/usr/bin/env python3
"""atasbawah.py — PANEL ATAS-BAWAH dengan objek digambar di panel atas.

Dibangun 25 Desember 2026 untuk materi 2 Januari 2027.

Nilai sumbu yang dilayani modul ini, dan rancangannya mengunci semuanya:
  A komposisi  : panel atas-bawah (atas HITAM 0..1180, bawah HIJAU 1180..1920)
  B subjek     : objek digambar — stiker kode QR dan kartu konfirmasi, keduanya
                 digambar dari nol, tanpa logo, merek, nama pedagang nyata,
                 maupun tangkapan layar aplikasi
  C gerak      : dorong lambat — panel ATAS saja yang didorong masuk; panel
                 bawah dipatok diam supaya satu katanya tidak ikut bergeser
  D teks       : di dalam elemen — kata tunggal duduk DI DALAM bidang hijau
  E kepadatan  : satu kata per bingkai, dipaksa oleh tanda_kata()
  F warna      : hitam-hijau. Merah Brand Kit #C82224 dipakai HANYA sebagai
                 lencana kecil "TIDAK COCOK", bukan sebagai bidang
  H pembuka    : hasil akhir diperlihatkan lebih dulu — adegan 1 sudah memuat
                 kartu konfirmasi yang janggal, sebelum satu pun nasihat

Nilai H itu DIBEDAH pada riset 11 Desember 2026 (@arshutechy) tetapi tidak
pernah didaftarkan ke Bagian 1 sampai 25 Desember 2026. Jadi tampilan ini
diturunkan dari riset yang sudah dikerjakan, bukan dari riset hari ini —
riset harian tetap terkunci karena kredit vidIQ. Itu dinyatakan apa adanya.

Memori tetap datar: panel atas digambar SEKALI per adegan pada kanvas lebih
besar, lalu tiap bingkai hanya memotong jendela yang menyempit dan
menskalakannya. Tidak ada bingkai yang ditahan di memori.
"""
import sys, random
from PIL import Image, ImageDraw

sys.path.insert(0, "/home/claude/ig2")
from brand import (W, H, FPS, MERAH, HIJAU, HITAM, PUTIH, ABU,
                   f, JUDUL, TUBUH, TUBUH_B, MONO, ukur, Aliran, periksa)
from kartu import bungkus_seimbang

Y_SEKAT = 1180                 # batas panel atas dan panel bawah
TINGGI_BAWAH = H - Y_SEKAT     # 740
M = 72                         # tepi
OVER = 1.10                    # kanvas panel atas digambar 10% lebih besar


# ---------------------------------------------------------------- panel bawah
def panel_bawah(img, kata, handle="@15ukma"):
    """Bidang hijau penuh dengan SATU kata putih di dalamnya."""
    d = ImageDraw.Draw(img)
    d.rectangle([0, Y_SEKAT, W, H], fill=HIJAU)

    kata = kata.strip()
    if " " in kata:
        raise ValueError(f"panel_bawah menuntut SATU kata, diberi {kata!r}")

    # perbesar sampai sesempit mungkin tetapi masih muat dengan tepi 56 px
    ukuran = 168
    while ukuran > 72:
        fo = f(JUDUL, ukuran)
        w, h = ukur(d, kata, fo)
        if w <= W - 2 * 56:
            break
        ukuran -= 4
    fo = f(JUDUL, ukuran)
    w, h = ukur(d, kata, fo)
    # dipusatkan di ruang antara sekat dan baris handle, bukan dipatok tetap
    y_handle = H - 92
    cy = (Y_SEKAT + (y_handle - 26)) // 2
    d.text(((W - w) // 2, cy - h // 2), kata, font=fo, fill=PUTIH)

    fh = f(TUBUH, 30)
    wh, hh = ukur(d, handle, fh)
    d.text(((W - wh) // 2, y_handle), handle, font=fh, fill="#BFE0D6")
    return img


# ------------------------------------------------------------- objek digambar
def _label(d, w, y, teks, maks=38):
    """Alis kecil di atas objek. Ukurannya dikecilkan sampai muat satu baris,
    supaya label panjang tidak terpotong tepi — cacat yang selalu muncul pada
    percobaan pertama tampilan baru."""
    uk = maks
    while uk > 20:
        fo = f(TUBUH_B, uk)
        lw, lh = ukur(d, teks, fo)
        if lw <= w - 2 * 56:
            break
        uk -= 2
    fo = f(TUBUH_B, uk)
    lw, lh = ukur(d, teks, fo)
    d.text(((w - lw) // 2, y), teks, font=fo, fill="#BFE0D6")


def _kanvas_atas():
    """Kanvas panel atas, digambar OVER kali lebih besar supaya dapat didorong."""
    w = int(W * OVER)
    h = int(Y_SEKAT * OVER)
    img = Image.new("RGB", (w, h), HITAM)
    return img, ImageDraw.Draw(img), w, h


def stiker_qr(label_atas=None, tanya=False, benih=7):
    """Stiker kode QR generik di atas bidang meja kasir. Tanpa merek apa pun.

    Modul QR digambar acak berbenih tetap — ia TIDAK memuat data apa pun dan
    tidak dapat dipindai. Itu disengaja: stiker yang dapat dipindai akan
    mengarahkan penonton ke suatu tempat.
    """
    img, d, w, h = _kanvas_atas()
    sisi = int(w * 0.52)
    x0 = (w - sisi) // 2
    y0 = int(h * 0.30)

    # CACAT 3 contact sheet 25 Des: pita "meja" #171714 meninggalkan jahitan
    # yang terbaca sebagai persegi tak disengaja, bukan sebagai meja kasir.
    # Dibuang; latarnya hitam polos saja.

    # kartu stiker putih
    d.rounded_rectangle([x0 - 34, y0 - 34, x0 + sisi + 34, y0 + sisi + 84],
                        radius=22, fill=PUTIH)

    # modul QR
    n = 21
    s = sisi // n
    rnd = random.Random(benih)
    for i in range(n):
        for j in range(n):
            # sisakan tiga sudut penanda
            if (i < 8 and j < 8) or (i < 8 and j >= n - 8) or (i >= n - 8 and j < 8):
                continue
            if rnd.random() < 0.46:
                d.rectangle([x0 + j * s, y0 + i * s,
                             x0 + (j + 1) * s - 1, y0 + (i + 1) * s - 1], fill=HITAM)
    for (ci, cj) in [(0, 0), (0, n - 7), (n - 7, 0)]:
        ax, ay = x0 + cj * s, y0 + ci * s
        d.rectangle([ax, ay, ax + 7 * s, ay + 7 * s], fill=HITAM)
        d.rectangle([ax + s, ay + s, ax + 6 * s, ay + 6 * s], fill=PUTIH)
        d.rectangle([ax + 2 * s, ay + 2 * s, ax + 5 * s, ay + 5 * s], fill=HITAM)

    # baris pemilik di kaki stiker
    teks = "PEMILIK: ?" if tanya else "PEMILIK: —"
    fo = f(MONO, 34)
    tw, th = ukur(d, teks, fo)
    d.text(((w - tw) // 2, y0 + sisi + 22), teks, font=fo,
           fill=MERAH if tanya else ABU)

    if label_atas:
        _label(d, w, int(h * 0.12), label_atas)
    return img


def kartu_konfirmasi(di_toko="NAMA TOKO", di_app="NAMA YANG LAIN",
                     nominal="Rp \u2014", sorot=True, lencana=None,
                     lencana_cocok=False, label_atas=None):
    """Kartu konfirmasi pembayaran, digambar generik.

    CACAT 1 contact sheet 25 Des: versi pertama hanya memuat baris PENERIMA,
    sehingga lencana "TIDAK COCOK" tidak punya pembanding apa pun di dalam
    bingkai — penonton diminta percaya bahwa namanya beda tanpa diperlihatkan
    bedanya. Kartu ini sekarang memuat DUA baris berdampingan, "DI TOKO" dan
    "DI APLIKASI", sehingga kecocokannya terbaca sendiri.

    CACAT 2: tinggi kartu dipatok 52% tinggi panel sehingga menganga kira-kira
    sepertiga kartu di bawah baris terakhir. Sekarang tingginya DIHITUNG dari
    isinya.

    Nama sengaja berupa keterangan, bukan nama usaha karangan: nama karangan
    dapat kebetulan sama dengan usaha yang benar-benar ada.
    """
    img, d, w, h = _kanvas_atas()
    kx0, kx1 = int(w * 0.09), int(w * 0.91)

    fkey = f(TUBUH, 30)
    fval = f(TUBUH_B, 48)
    baris = [("DI TOKO", di_toko, False), ("DI APLIKASI", di_app, True),
             ("NOMINAL", nominal, False)]

    # tinggi dihitung dari isi, bukan dipatok
    pad, celah, tombol_h = 46, 26, 70
    tinggi_baris = 34 + 4 + 54
    isi_h = len(baris) * tinggi_baris + (len(baris) - 1) * celah
    kh = pad + isi_h + celah + tombol_h + pad
    ky0 = (h - kh) // 2 + 40
    ky1 = ky0 + kh

    if label_atas:
        _label(d, w, ky0 - 76, label_atas)

    d.rounded_rectangle([kx0, ky0, kx1, ky1], radius=26, fill=PUTIH)

    y = ky0 + pad
    for key, val, utama in baris:
        if utama and sorot:
            d.rectangle([kx0 + 20, y - 10, kx1 - 20, y + tinggi_baris + 2],
                        fill="#E6F2EE")
            d.rectangle([kx0 + 20, y - 10, kx0 + 28, y + tinggi_baris + 2],
                        fill=HIJAU)
        d.text((kx0 + 46, y), key, font=fkey, fill=ABU)
        d.text((kx0 + 46, y + 38), val, font=fval, fill=HITAM)
        y += tinggi_baris + celah

    by0 = ky1 - pad - tombol_h
    d.rounded_rectangle([kx0 + 46, by0, kx1 - 46, by0 + tombol_h],
                        radius=16, fill=HIJAU)
    fb = f(TUBUH_B, 36)
    bw, bh = ukur(d, "BAYAR", fb)
    d.text(((w - bw) // 2, by0 + 14), "BAYAR", font=fb, fill=PUTIH)

    if lencana:
        fo = f(TUBUH_B, 36)
        lw, lh = ukur(d, lencana, fo)
        px0 = (w - lw) // 2 - 30
        py0 = ky1 + 38
        d.rounded_rectangle([px0, py0, px0 + lw + 60, py0 + lh + 28],
                            radius=14, fill=HIJAU if lencana_cocok else MERAH)
        d.text((px0 + 30, py0 + 14), lencana, font=fo, fill=PUTIH)
    return img


def tombol_batal():
    """Dua tombol berdampingan: batalkan disorot, lanjutkan diredupkan."""
    img, d, w, h = _kanvas_atas()
    _label(d, w, int(h * 0.30), "MEMBATALKAN ITU GRATIS")
    ty = int(h * 0.42)
    lebar = int(w * 0.36)
    for i, (teks, bg, fg) in enumerate((("BATALKAN", PUTIH, HITAM),
                                        ("LANJUTKAN", "#26261F", "#55554E"))):
        x0 = int(w * 0.09) + i * (lebar + int(w * 0.10))
        d.rounded_rectangle([x0, ty, x0 + lebar, ty + 132], radius=18, fill=bg)
        fo = f(TUBUH_B, 38)
        tw, th = ukur(d, teks, fo)
        d.text((x0 + (lebar - tw) // 2, ty + 48), teks, font=fo, fill=fg)
    fo = f(TUBUH, 36)
    ket = "Memindai ulang hanya beberapa detik"
    tw, th = ukur(d, ket, fo)
    d.text(((w - tw) // 2, ty + 216), ket, font=fo, fill="#BFE0D6")
    return img


# ------------------------------------------------------------------- adegan
def adegan(al, atas, kata, detik, dorong=(1.00, 1.055)):
    """Satu adegan: panel atas didorong masuk, panel bawah diam.

    atas: gambar kanvas panel atas (hasil salah satu fungsi objek di atas).
    """
    n = max(1, int(round(detik * FPS)))
    aw, ah = atas.size
    a0, a1 = dorong
    for i in range(n):
        t = i / max(1, n - 1)
        sk = a0 + (a1 - a0) * t          # faktor dorong
        cw, ch = int(W / sk * (aw / W)), int(Y_SEKAT / sk * (ah / Y_SEKAT))
        cw = min(cw, aw); ch = min(ch, ah)
        cx = (aw - cw) // 2
        cy = (ah - ch) // 2
        jendela = atas.crop((cx, cy, cx + cw, cy + ch)).resize(
            (W, Y_SEKAT), Image.LANCZOS)
        bingkai = Image.new("RGB", (W, H), HITAM)
        bingkai.paste(jendela, (0, 0))
        panel_bawah(bingkai, kata)
        al.tulis_bingkai(bingkai)
