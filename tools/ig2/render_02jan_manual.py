# -*- coding: utf-8 -*-
"""Reels MANUAL 2 Januari 2027 — 'Perangkat tertaut di WhatsApp'.
Modul tertaut.py. Sebelas adegan, seluruh batasnya dikunci ke awal sebuah kata
pada keluaran ElevenLabs."""
import sys
sys.path.insert(0, "/home/claude/ig-post/tools/ig2")
import brand as B
import tertaut as V

AUDIO  = "/home/claude/vo_02jan.mp3"
KELUAR = "/home/claude/ig-post/media/15ukma_02jan_perangkattertaut.mp4"
FPS    = 30
KAKI   = ("Sumber: Pusat Bantuan WhatsApp, Perangkat tertaut. "
          "Layar pada video ini digambar sendiri.")

# batas adegan = awal sebuah kata pada keluaran ElevenLabs
T = [0.00, 2.72, 4.96, 7.84, 10.133, 12.64, 15.36, 17.60, 20.08, 22.76, 25.28]
AKHIR = 27.68

al = B.Aliran(KELUAR, fps=FPS, audio=AUDIO)

def durasi(i):
    return (T[i + 1] if i + 1 < len(T) else AKHIR) - T[i]

# --- 1. panel masuk dari kedua tepi lalu merapat -------------------------
d1 = durasi(0)
n1 = int(round(d1 * FPS))
for k in range(n1):
    u = k / max(1, n1 - 1)
    g = int(300 * max(0.0, 1.0 - min(u / 0.34, 1.0)) ** 2)
    al.tulis_bingkai(V.bingkai("DI PONSEL ANDA", geser=g, kanan_isi=False,
                               judul="Buka WhatsApp sekarang.", kaki=KAKI))

# --- 2,3,4. panel kiri sendiri ------------------------------------------
al.tulis(V.bingkai("DI PONSEL ANDA", kanan_isi=False,
                   judul="Lalu buka Perangkat tertaut.", kaki=KAKI), durasi(1))
al.tulis(V.bingkai("HITUNG BERAPA", kanan_isi=False,
                   judul="Hitung berapa yang ada di sana.", kaki=KAKI), durasi(2))
al.tulis(V.bingkai("BUKAN DAFTAR APLIKASI", kanan_isi=False,
                   judul="Ini daftar perangkat yang dapat membaca pesan Anda.",
                   kaki=KAKI), durasi(3))

# --- 5. panel kanan muncul, belum ada yang cocok ------------------------
al.tulis(V.bingkai("COCOKKAN", cocok=0,
                   judul="Cocokkan dengan yang benar-benar Anda kenali.",
                   kaki=KAKI), durasi(4))

# --- 6,7,8. centang TUMBUH di dalam adegan, bukan muncul pada potongan ---
TUMBUH = 0.42  # detik
for i, (cocok, label, judul) in enumerate([
        (1, "COCOKKAN", "Satu per satu."),
        (2, "COCOKKAN", "Laptop kantor yang sudah tidak dipakai."),
        (3, "COCOKKAN", "Komputer pinjaman. Tablet lama.")], start=5):
    d = durasi(i)
    nt = int(round(TUMBUH * FPS))
    for k in range(nt):
        al.tulis_bingkai(V.bingkai(label, cocok=cocok, judul=judul, kaki=KAKI,
                                   tumbuh=(k + 1) / nt))
    al.tulis(V.bingkai(label, cocok=cocok, judul=judul, kaki=KAKI), d - nt / FPS)

# --- 9. baris keempat tidak punya pasangan, vonis di jahitan -------------
al.tulis(V.bingkai("TIDAK DIKENALI", cocok=3, sorot=3, vonis=True,
                   judul="Yang keempat tidak ada pasangannya.",
                   judul_warna="#FFD9D9", kaki=KAKI), durasi(8))

# --- 10. dikeluarkan ------------------------------------------------------
al.tulis(V.bingkai("KELUAR", cocok=3, coret=3, vonis=True,
                   judul="Ketuk namanya, lalu Keluar.", kaki=KAKI), durasi(9))

# --- 11. pertanyaan tertutup ---------------------------------------------
al.tulis(V.tanya("Berapa yang ada di daftar Anda?",
                 [("NOL", B.HITAM), ("SATU", B.HITAM), ("LEBIH", B.HITAM)],
                 bawah="Tulis angkanya saja di komentar.", kaki=KAKI),
         AKHIR - T[10])

al.tutup()
print("selesai:", KELUAR)
for i in range(len(T)):
    print("  adegan %2d  %6.2f -> %6.2f  = %.2f dtk"
          % (i + 1, T[i], T[i + 1] if i + 1 < len(T) else AKHIR, durasi(i)))
