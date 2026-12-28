# -*- coding: utf-8 -*-
"""Reels 7 Januari 2027 — 'Satu nama, tiga layar.'

Topik: layanan aksesibilitas Android. Rujukan primer dibuka hari ini, bukan
dikutip dari ingatan:
  - Android Developers, "Create an accessibility service" — layanan
    aksesibilitas "inspect screen content and interact with apps on the
    user's behalf", "can perform actions, such as clicking buttons or
    scrolling lists, on behalf of the user", dan "dispatch custom gestures
    to the screen, such as swipes, taps". Ditinjau 28 Desember 2026.
  - Android Accessibility Help, "Android accessibility overview" — letaknya:
    "Open your device's Settings app, then choose Accessibility."
    Ditinjau 28 Desember 2026.

Tampilan: modul baru jejak.py, diturunkan dari riset desain HARI INI
(@cyberwithjohann, pencilan Instagram 368,9x median kreatornya). Satu nilai
sumbu baru: C "penanda tetap, layar di belakangnya berganti".

Batas adegan DIKUNCI ke waktu per kata ElevenLabs (eleven_v4, voice
EdRjgURk0bYsEI1FMHFI, satu take, 28,72 detik), bukan ditebak. Seluruh batas
di bawah diambil dari awal sebuah kata pada keluaran itu.

Sumbu G "lambat": tujuh adegan, terpendek 3,12 detik, NOL potongan di bawah
3 detik. Perubahan di DALAM satu adegan dikerjakan sebagai penyingkapan
bertahap, bukan potongan — supaya adegan panjang tidak terbaca sebagai
kekeliruan render (pelajaran cacat nomor 6 contact sheet 25 Desember).
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
import jejak as J
import kartu as K

SP = os.environ.get("SP", "/tmp/r07jan")
AUDIO = SP + "/audio.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_07jan_layananaksesibilitas.mp4"
KAKI = "SUMBER: ANDROID DEVELOPERS + ANDROID ACCESSIBILITY HELP"

JALUR1 = "Setelan  ›  Aksesibilitas"
JALUR2 = "Aksesibilitas  ›  Pemindai Cepat"
JALUR3 = "Setelan  ›  Aplikasi  ›  Izin"

BARIS1 = [("Pembaca Layar", "MATI", False),
          ("Pembesar Teks", "MATI", False),
          ("Asisten Sentuh", "AKTIF", True),
          ("Pengatur Warna", "AKTIF", True)]

BARIS2 = [("Memeriksa isi layar", "YA", True),
          ("Menekan tombol untuk Anda", "YA", True),
          ("Mengirim ketukan dan usapan", "YA", True),
          ("Menekan tombol Kembali", "YA", True)]

BARIS3 = [("Lihat dan kendalikan layar", "AKTIF", True),
          ("Jalan terus di latar", "AKTIF", True),
          ("Hentikan paksa", "", False),
          ("Copot pemasangan", "", False)]

# (mulai, selesai, layar, n_baris_awal, n_baris_akhir, sorot, coret,
#  lencana, frasa)
ADEGAN = [
    (0.00,  3.12, 1, 0, 0, False, False, None,            "BERAPA DI PONSEL ANDA"),
    (3.12,  7.44, 1, 0, 5, False, False, None,            "HITUNG YANG MENYALA"),
    (7.44, 12.80, 1, 5, 5, True,  False, None,            "AMBIL SATU NAMA"),
    (12.80, 17.44, 2, 0, 5, False, False, None,           "MEMERIKSA DAN MENGETUK"    ),
    (17.44, 20.96, 2, 5, 5, False, False, "ATAS NAMA ANDA", "BUKAN IZIN BIASA"),
    (20.96, 24.08, 3, 0, 5, True,  False, None,           "CARI NAMA YANG SAMA"),
    (24.08, 29.00, 3, 5, 5, False, True,  None,           "TULIS ANGKANYA SAJA"),
]


def bingkai(layar, n, sorot, coret, lencana, frasa):
    """n = berapa baris (termasuk slot penanda) yang sudah tersingkap."""
    img = J.kanvas()
    d = ImageDraw.Draw(img)
    if layar == 1:
        isi = [b for b in BARIS1]
        tampil = []
        slot = 0
        for b in isi:
            if slot == J.SLOT_PENANDA:
                slot += 1
            if slot >= n:
                break
            tampil.append(b)
            slot += 1
        J.kartu_layar(d, JALUR1, tampil, angka=3, label="menyala")
    elif layar == 2:
        tampil = []
        slot = 0
        for b in BARIS2:
            if slot == J.SLOT_PENANDA:
                slot += 1
            if slot >= n:
                break
            tampil.append(b)
            slot += 1
        J.kartu_layar(d, JALUR2, tampil, judul="Yang dapat dilakukannya")
    else:
        tampil = []
        slot = 0
        for b in BARIS3:
            if slot == J.SLOT_PENANDA:
                slot += 1
            if slot >= n:
                break
            tampil.append(b)
            slot += 1
        J.kartu_layar(d, JALUR3, tampil, judul="Info aplikasi")
    if n < J.JUMLAH_SLOT:
        J.rangka(d, n)
    if n > J.SLOT_PENANDA:
        J.penanda(d, kanan="MATI" if coret else "AKTIF", sorot=sorot, coret=coret)
    if lencana:
        J.lencana(d, lencana)
    J.frasa(d, frasa)
    J.kaki(d, KAKI)
    return img


def contact_sheet(path):
    gambar = []
    for (m, s, layar, n0, n1, sorot, coret, len_, fr) in ADEGAN:
        gambar.append(bingkai(layar, n1, sorot, coret, len_, fr))
    K.lembar_kontak(gambar, path, kolom=4, lebar_sel=250)
    return path, len(gambar)


def render():
    al = B.Aliran(KELUAR, audio=AUDIO)
    for (m, s, layar, n0, n1, sorot, coret, len_, fr) in ADEGAN:
        durasi = s - m
        if n0 == n1:
            al.tulis(bingkai(layar, n1, sorot, coret, len_, fr), durasi)
        else:
            total = max(1, int(round(durasi * B.FPS)))
            # penyingkapan bertahap: tiap baris muncul pada bagian durasinya
            langkah = n1 - n0
            per = total / langkah
            ditulis = 0
            for k in range(langkah):
                n = n0 + k + 1
                img = bingkai(layar, n, sorot, coret, len_, fr)
                sisa = total - ditulis
                jml = int(round(per)) if k < langkah - 1 else sisa
                jml = max(1, min(jml, sisa))
                for _ in range(jml):
                    al.tulis_bingkai(img)
                ditulis += jml
    al.tutup()
    B.periksa(KELUAR)
    return KELUAR


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sheet":
        print(contact_sheet(sys.argv[2]))
    else:
        print(render())
