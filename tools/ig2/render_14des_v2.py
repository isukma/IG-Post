# -*- coding: utf-8 -*-
"""Reels 14 Desember 2026 — 'Cek nomor izin edar di Cek BPOM', DIBANGUN ULANG.

Tampilan lama memakai kartu tipografi penuh layar (gaya rumah). Dibangun ulang
12 Desember 2026 dengan modul baru banding.py: belah dua vertikal yang merapat,
hijau penuh, tiruan antarmuka di kedua panel, hasil dikunci di jahitan tengah.

Isi, naskah, narasi, dan caption TIDAK diubah. Narasi diambil kembali dari
berkas lama supaya penguncian waktu per kata tetap sama persis.
"""
import sys, subprocess, os
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image
import brand as B
import banding as V

SP = "/tmp/claude-0/-home-claude-ig-post/9585b10e-263f-5195-837d-1b19dbb36a02/scratchpad/r14"
AUDIO = SP + "/audio14.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_14des_ceknomorizinedar_v2.mp4"
TOTAL = 28.10
FPS = 30

KAKI_UMUM = "Label dan kartu data pada video ini digambar sendiri, generik."


def s1(u):
    """Dua panel masuk dari kedua tepi lalu merapat. u = 0..1 dalam adegan."""
    g = 300 * max(0.0, 1.0 - min(u / 0.42, 1.0)) ** 2
    return V.bingkai("AMBIL SATU PRODUK", geser=int(g), kanan_isi=False,
                     judul="Ambil satu produk di lemari Anda sekarang.",
                     kaki=KAKI_UMUM)


def s2():
    return V.bingkai("AMBIL SATU PRODUK", kanan_isi=False,
                     judul="Obat, atau makanan kemasan.", kaki=KAKI_UMUM)


def s3():
    return V.bingkai("DI LABEL KEMASAN", sorot_kiri=True, kanan_isi=False,
                     judul="Cari nomor izin edarnya di label.", kaki=KAKI_UMUM)


def s4():
    return V.bingkai("cekbpom.pom.go.id", sorot_kiri=True, kanan_isi=True,
                     judul="Ketik nomor itu di situs resmi BPOM.",
                     bawah="cekbpom.pom.go.id",
                     kaki="cekbpom.pom.go.id, situs resmi BPOM. Tampilan digambar sendiri.")


def s5():
    return V.penuh("Hasilnya hanya", "dua kemungkinan.",
                   label_atas="SATU NOMOR, DUA JALAN", kaki=KAKI_UMUM)


def s6():
    return V.keping("Dua kemungkinan itu:", [
        ("TERDAFTAR", "Nomornya cocok dengan data resmi.", B.HIJAU),
        ("TIDAK DITEMUKAN", "Nomor itu tidak ada dalam data resmi.", B.MERAH),
    ], label_atas="SATU NOMOR, DUA JALAN", kaki=KAKI_UMUM)


def s7():
    return V.penuh("Kemasan rapi dan harga wajar",
                   "tidak membuktikan apa pun.",
                   label_atas="YANG TIDAK BISA DILIHAT MATA", kaki=KAKI_UMUM)


def s8():
    return V.bingkai("YANG TIDAK BISA DILIHAT MATA", sorot_kiri=False,
                     kanan_isi=True, status="pending",
                     judul="Produk palsu sulit dideteksi secara kasat mata.",
                     kaki="Pernyataan BPOM. Rujukannya ada di keterangan unggahan.")


def s9():
    return V.bingkai("COCOKKAN KEDUANYA", sorot_kiri=True, kanan_isi=True,
                     status="ok",
                     judul="Yang membuktikan hanya nomornya.",
                     bawah="Dan Anda sendiri yang mengetiknya.",
                     kaki=KAKI_UMUM)


def s10():
    return V.tanya("Tulis hasilnya di komentar.",
                   [("TERDAFTAR", B.HIJAU), ("TIDAK DITEMUKAN", B.MERAH)],
                   bawah="Lalu cek satu lagi bersama orang tua Anda.",
                   label_atas="SATU PRODUK, LIMA BELAS DETIK", kaki=KAKI_UMUM)


ADEGAN = [
    (0.00,  2.89, s1,   True),
    (2.89,  5.05, s2,   False),
    (5.05,  7.29, s3,   False),
    (7.29, 11.13, s4,   False),
    (11.13, 12.73, s5,  False),
    (12.73, 15.37, s6,  False),
    (15.37, 18.17, s7,  False),
    (18.17, 22.65, s8,  False),
    (22.65, 26.81, s9,  False),
    (26.81, TOTAL, s10, False),
]


def contact_sheet(path):
    kolom, baris = 5, 2
    kecil_w, kecil_h = 216, 384
    lembar = Image.new("RGB", (kolom * kecil_w, baris * kecil_h), "#202020")
    for i, (mulai, selesai, buat, anim) in enumerate(ADEGAN):
        img = buat(0.75) if anim else buat()
        lembar.paste(img.resize((kecil_w, kecil_h), Image.LANCZOS),
                     ((i % kolom) * kecil_w, (i // kolom) * kecil_h))
    lembar.save(path, "JPEG", quality=90)
    print("contact sheet:", path)


def render():
    campur = SP + "/mix14.m4a"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", AUDIO,
                    "-c:a", "aac", "-b:a", "128k", campur], check=True)
    al = B.Aliran(KELUAR, audio=campur)
    for mulai, selesai, buat, anim in ADEGAN:
        dur = selesai - mulai
        if anim:
            n = max(1, int(round(dur * FPS)))
            for k in range(n):
                al.tulis_bingkai(buat(k / (n - 1) if n > 1 else 1.0))
        else:
            al.tulis(buat(), dur)
    al.tutup()
    B.periksa(KELUAR)
    print("selesai:", KELUAR)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sheet":
        contact_sheet(SP + "/sheet14.jpg")
    else:
        render()
