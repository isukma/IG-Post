# -*- coding: utf-8 -*-
"""Modul tampilan TUMPUKAN BERTINGKAT — @15ukma, dibangun 26 Desember 2026.

Sumbu yang dilayani modul ini:
  A komposisi : tumpukan bertingkat
  B subjek    : percakapan
  C gerak     : geser vertikal seperti menggulir
  D teks      : pita tetap di ATAS bingkai, tidak ikut tergulir
  E kepadatan : satu frasa per bingkai (dipaksa oleh kode, lihat pita_atas)
  F warna     : hitam dan merah
  G irama     : berubah di dalam satu materi
  H pembuka   : adegan bercerita

Nilai H "adegan bercerita" dibedah pada riset 12 Desember 2026 (@aiminister.in,
14,5 juta tayangan, 136,6x median kreatornya) dan baru didaftarkan ke daftar
pilihan Bagian 1 pada 25 Desember 2026. Yang dipinjam HANYA kerangkanya: satu
situasi dipentaskan sampai selesai sebelum satu pun nasihat disebut. Teks,
naskah, tokoh, rekaman, musik dan warna kreator itu tidak diambil.

Perangkat di sini: kanvas tinggi berisi tingkat-tingkat percakapan yang
melangkah masuk satu per satu, dipotong per bingkai sehingga memorinya tetap
datar (pola yang sama dengan alur.py). Seluruh warna dari Brand Kit Canva.
"""
import sys
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image, ImageDraw
import brand as B
from brand import f, JUDUL, TUBUH, TUBUH_B, MONO, W, H, bungkus

def _indent(i, n_total):
    """Anak tangga tiap tingkat. Tingkat TERAKHIR sengaja kembali ke lebar
    penuh: tumpukan yang menyempit terus membuat kesimpulan jadi kartu paling
    kecil, yaitu kebalikan dari bobotnya (cacat 9 contact sheet 26 Des)."""
    return 0 if i == n_total - 1 else i * LANGKAH


PITA_ATAS = 188           # tinggi pita label tetap di atas bingkai
PITA_KAKI = 128           # pita hitam di bawah, tempat tanda air
M = 52                    # margin kiri kanvas tinggi
LANGKAH = 46              # besar satu anak tangga tumpukan
JARAK = 64                # jarak antar tingkat


# ---------- pita tetap, sumbu D dan E ----------

def pita_atas(img, frasa, warna=B.MERAH):
    """Pita label tetap di atas bingkai. MENOLAK lebih dari satu frasa:
    sumbu E materi ini 'satu frasa', jadi batasnya dipaksa kode, bukan niat.
    Batasnya empat kata; satu kalimat utuh akan ditolak di sini."""
    if len(frasa.split()) > 4:
        raise ValueError(f"pita_atas: sumbu E 'satu frasa', bukan kalimat: {frasa!r}")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, PITA_ATAS], fill=B.HITAM)
    ft = f(JUDUL, 62)
    tw = d.textlength(frasa, font=ft)
    d.text(((W - tw) / 2, 52), frasa, font=ft, fill=B.PUTIH)
    d.rectangle([(W - 150) / 2, PITA_ATAS - 30, (W + 150) / 2, PITA_ATAS - 22], fill=warna)
    return img


def pita_kaki(img):
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - PITA_KAKI, W, H], fill=B.HITAM)
    return img


# ---------- satu tingkat tumpukan ----------

def _tinggi_tingkat(d, judul, badan, lebar):
    """Tinggi dihitung dari JUMLAH BARIS judul yang sudah dibungkus, bukan dari
    satu baris. Cacat 1 contact sheet 26 Des: judul dua baris membuat badan
    teks tumpah ke luar kartu."""
    ft = f(TUBUH, 42)
    fj = f(JUDUL, 64)
    h = 52 + len(bungkus(d, judul, fj, lebar)) * int(fj.size * 1.18)
    if badan:
        h += 26 + len(bungkus(d, badan, ft, lebar)) * int(ft.size * 1.36)
    return h + 52


def _tingkat(d, x, y, lebar, nomor, judul, badan, warna, tegas=False, centang=False):
    """Satu kartu tingkat. Tingginya dihitung dari isinya, tidak dipatok,
    supaya tidak menganga di bawah baris terakhir (cacat berulang 15, 24, 25 Des)."""
    lebar_teks = lebar - 2 * 44
    h = _tinggi_tingkat(d, judul, badan, lebar_teks)
    d.rounded_rectangle([x, y, x + lebar, y + h], radius=22,
                        fill="#171714", outline=warna, width=6 if tegas else 2)
    d.rounded_rectangle([x, y, x + (24 if tegas and warna == B.HIJAU else 16),
                         y + h], radius=8, fill=warna)

    # lencana tingkat di tepi kiri kartu
    bx, by = x - 40, y + 34
    d.ellipse([bx, by, bx + 80, by + 80], fill=warna)
    if centang:
        # digambar dengan d.line: glif centang tidak ada di fonta ini dan
        # keluar sebagai kotak kosong (pelajaran glif bulat, Bagian 8)
        d.line([(bx + 22, by + 41), (bx + 35, by + 55), (bx + 59, by + 26)],
               fill=B.PUTIH, width=7, joint="curve")
    else:
        fb = f(JUDUL, 44)
        tw = d.textlength(str(nomor), font=fb)
        d.text((bx + (80 - tw) / 2, by + 14), str(nomor), font=fb, fill=B.PUTIH)

    tx = x + 44 + 50
    fj = f(JUDUL, 64)
    ty = y + 52
    # Judul SELALU putih: hijau Brand Kit #1E6350 di atas kartu #171714
    # tidak terbaca (cacat 4 contact sheet 26 Des). Warnanya dibawa palang
    # dan lencana, bukan hurufnya. Merah tingkat setoran tetap merah karena
    # kontrasnya memadai dan di situlah peringatannya.
    warna_judul = B.MERAH if (tegas and warna == B.MERAH) else B.PUTIH
    for baris in bungkus(d, judul, fj, lebar_teks - 50):
        d.text((tx, ty), baris, font=fj, fill=warna_judul)
        ty += int(fj.size * 1.18)
    if badan:
        ft = f(TUBUH, 42)
        ty += 26 - int(fj.size * 1.18) + int(fj.size * 1.18)
        for baris in bungkus(d, badan, ft, lebar_teks - 50):
            d.text((tx, ty), baris, font=ft, fill="#D8D8D4")
            ty += int(ft.size * 1.36)
    return h


# ---------- kanvas tinggi ----------

TINGKAT = [
    # (judul, badan, warna, tegas, centang)
    ("TUGAS 1", "Suka tiga video. Nanti dibayar.", B.MERAH, False, False),
    ("Rp 30.000 MASUK", "Benar masuk. Cepat, dan tanpa syarat.", B.MERAH, False, False),
    ("TUGAS 2", "Suka sepuluh video. Bayarannya lebih besar.", B.MERAH, False, False),
    ("SETOR Rp 200.000 DULU", "Baru tugasnya terbuka.", B.MERAH, True, False),
    ("MODUS YANG DICATAT OJK",
     "Jasa periklanan dengan sistem deposit: mensyaratkan setoran dana "
     "dengan janji keuntungan berlipat. Satgas PASTI, 26 Mei 2026.",
     B.MERAH, False, False),
    ("PEKERJAAN MEMBAYAR ANDA",
     "Pekerjaan tidak pernah meminta Anda menyetor lebih dulu.",
     B.HIJAU, True, True),
]

# Tingkat terbaru diletakkan pada ketinggian tetap ini di dalam bingkai,
# sehingga bingkai terisi dan yang lama tergulir ke atas (cacat 2
# contact sheet 26 Des: separuh bawah bingkai kosong pada adegan awal).
JANGKAR = 1150


UMPAN = ("Rp 30.000 MASUK", "Benar masuk. Dan justru itu umpannya.",
         B.MERAH, True, False)


def bangun_tumpukan(sampai=None, umpan=False):
    """Kanvas tinggi berisi tingkat-tingkat yang melangkah masuk.
    sampai: jumlah tingkat yang digambar (None = seluruhnya)."""
    daftar = list(TINGKAT)
    if umpan:
        daftar[1] = UMPAN
    n = len(daftar) if sampai is None else sampai
    # ukur dulu supaya tinggi kanvas pas dengan isinya
    probe = Image.new("RGB", (W, 10), B.HITAM)
    dp = ImageDraw.Draw(probe)
    y = JANGKAR + 30
    tinggi = []
    for i, (judul, badan, warna, tegas, centang) in enumerate(daftar):
        lebar = W - 2 * M - _indent(i, len(daftar))
        tinggi.append(_tinggi_tingkat(dp, judul, badan, lebar - 2 * 44 - 50))
    total = max(y + sum(tinggi) + JARAK * (len(daftar) - 1) + 120,
                y + sum(tinggi[:-1]) + JARAK * (len(daftar) - 1) - JANGKAR + H + 40)

    img = Image.new("RGB", (W, total), B.HITAM)
    d = ImageDraw.Draw(img)
    puncak = []
    for i, (judul, badan, warna, tegas, centang) in enumerate(daftar):
        puncak.append(y)
        if i < n:
            x = M + _indent(i, len(daftar))
            lebar = W - 2 * M - _indent(i, len(daftar))
            h = _tingkat(d, x, y, lebar, i + 1, judul, badan, warna, tegas, centang)
        else:
            h = tinggi[i]
        y += h + JARAK
    return img, puncak, total, tinggi


def posisi(n, puncak, tinggi, total):
    """Posisi gulir ketika n tingkat sudah tampak.

    Dua syarat sekaligus, dan yang lebih besar yang dipakai:
      (1) kelompok yang tampak dipusatkan di pita isi, supaya bingkai awal
          tidak separuh kosong (cacat 7 contact sheet 26 Des);
      (2) tingkat TERBARU wajib tampak utuh, supaya kelompok yang sudah
          panjang tidak mendorongnya keluar tepi bawah.
    """
    bawah = puncak[n - 1] + tinggi[n - 1]
    pusat_isi = (puncak[0] + bawah) / 2
    pusat_pita = (PITA_ATAS + (H - PITA_KAKI)) / 2
    a = max(pusat_isi - pusat_pita, bawah + 40 - (H - PITA_KAKI))
    return int(max(0, min(a, total - H)))


def jendela(kanvas, atas, frasa, warna=B.MERAH, tinggi_kanvas=None):
    """Potong satu bingkai 1080x1920 dari kanvas tinggi, pasang pita atas dan kaki."""
    th = tinggi_kanvas or kanvas.size[1]
    atas = max(0, min(int(atas), th - H))
    bingkai = kanvas.crop((0, atas, W, atas + H)).copy()
    pita_atas(bingkai, frasa, warna)
    pita_kaki(bingkai)
    return B.tanda_air(bingkai)


def gulir(al, kanvas, dari, ke, frasa, detik, warna=B.MERAH, tinggi_kanvas=None):
    """Geser vertikal dari satu posisi ke posisi lain, satu bingkai per bingkai."""
    n = max(1, int(round(detik * B.FPS)))
    for i in range(n):
        t = i / max(1, n - 1)
        t = t * t * (3 - 2 * t)          # pelan di kedua ujung
        al.tulis_bingkai(jendela(kanvas, dari + (ke - dari) * t, frasa, warna,
                                 tinggi_kanvas))


def diam(al, kanvas, atas, frasa, detik, warna=B.MERAH, tinggi_kanvas=None):
    al.tulis(jendela(kanvas, atas, frasa, warna, tinggi_kanvas), detik)


def lembar_kontak(gambar, path, kolom=4, lebar_sel=270):
    """Contact sheet, diperiksa SEBELUM render akhir."""
    baris = (len(gambar) + kolom - 1) // kolom
    ts = int(lebar_sel * H / W)
    lb = Image.new("RGB", (kolom * lebar_sel, baris * ts), "#303030")
    for i, g in enumerate(gambar):
        lb.paste(g.resize((lebar_sel, ts)), ((i % kolom) * lebar_sel, (i // kolom) * ts))
    lb.save(path)
    return path
