# -*- coding: utf-8 -*-
"""Reels 6 Januari 2027 — 'Yang terlihat tidak berubah. Yang tidak terlihat memuai.'

Topik: tanggal Pembaruan keamanan Android di Setelan. Rujukan primer: Google,
"Check & update your Android version" (Android Help) untuk letak barisnya, dan
Android Open Source Project, "Android Security Bulletins" untuk terbitan
bulanannya. Ditinjau 27 Desember 2026.

Tampilan: modul baru lapisan.py, diturunkan dari riset desain HARI INI
(@bitsizedshorter, pencilan TikTok 401,7x median, 31 detik) — putaran pertama
dalam dua belas hari yang risetnya benar-benar dapat dibeli. Dua nilai sumbu
baru: C "bidang memuai dan menyusut", D "anotasi berpenunjuk di tepi objek".

Batas adegan DIKUNCI ke waktu per kata ElevenLabs (eleven_v4, voice
EdRjgURk0bYsEI1FMHFI, satu take, 27,84 detik), bukan ditebak.
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
import lapisan as L
import kartu as K

SP = os.environ.get("SP", "/tmp/r06jan")
AUDIO = SP + "/audio.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_06jan_tanggalpembaruan.mp4"
KAKI = "SUMBER: GOOGLE ANDROID HELP"

# (mulai, selesai, zona_awal, zona_akhir, anotasi, titik_y, sisi, warna, sorot)
# zona None = bidang tak terlihat belum ada.
ADEGAN = [
    (0.00,  2.16, None, None, "TERLIHAT NORMAL, BUKAN JAWABANNYA",
     L.KARTU_Y0, "atas", B.PUTIH, None),
    (2.16,  4.32, None, None, "TIGA LANGKAH DI SETELAN",
     L.KARTU_Y0 + 42, "atas", B.PUTIH, "kepala"),
    (4.32,  6.88, None, None, "SAMPAI HALAMAN INI",
     L.KARTU_Y0 + 42, "atas", B.PUTIH, "kepala"),
    (6.88,  9.20, None, None, "SATU BARIS INI",
     L.KARTU_Y0 + 156, "atas", B.PUTIH, "judul"),
    (9.20, 11.92, None, None, "BACA TANGGALNYA",
     L.NILAI_Y + 118, "bawah", B.MERAH, "nilai"),
    (11.92, 14.08, None, None, "INI TIDAK BERUBAH",
     L.KARTU_Y0, "atas", B.PUTIH, None),
    # --- bidang tak terlihat masuk dan MEMUAI
    (14.08, 18.72, 0.00, 0.55, "JARAK INI MEMUAI",
     L.PITA_Y1, "bawah", B.MERAH, None),
    (18.72, 22.12, 0.55, 1.00, "SETIAP BULAN BERTAMBAH",
     L.PITA_Y1, "bawah", B.MERAH, None),
    # --- lalu MENYUSUT ke tanggalnya dan memuai lagi: gerak mengukur,
    #     bukan keadaan yang berubah tanpa sebab (pelajaran cacat 25 Des no. 6)
    (22.12, 24.00, 1.00, 0.08, "DIUKUR DARI TANGGAL INI",
     L.PITA_Y1, "bawah", B.MERAH, "nilai"),
    (24.00, 25.92, 0.08, 1.00, "DIUKUR DARI TANGGAL INI",
     L.PITA_Y1, "bawah", B.MERAH, "nilai"),
    (25.92, 27.90, 1.00, 1.00, "TULIS BULAN DAN TAHUNNYA",
     L.PITA_Y1, "bawah", B.MERAH, "nilai"),
]

SOROT = {
    "kepala": (L.NILAI_X - 20, L.KARTU_Y0 + 42, L.PITA_X1 + 20, L.KARTU_Y0 + 104),
    "judul":  (L.NILAI_X - 20, L.KARTU_Y0 + 156, L.PITA_X1 + 20, L.KARTU_Y0 + 238),
    "nilai":  (L.NILAI_X - 20, L.NILAI_Y - 14, L.PITA_X1 + 20, L.NILAI_Y + 118),
}


def bingkai(zona_frac, teks, titik_y, sisi, warna, sorot):
    img = L.kanvas()
    d = ImageDraw.Draw(img)
    L.kartu_setelan(d)                      # benda yang terlihat: selalu sama
    if sorot:
        x0, y0, x1, y1 = SOROT[sorot]
        d.rounded_rectangle([x0, y0, x1, y1], radius=12, outline=warna, width=3)
    ujung = L.pita_ukur(d, zona_frac)
    # penunjuk bidang ukur mengikuti TEPI yang sedang bergerak, bukan titik tetap
    tx = ujung if (zona_frac is not None and sisi == "bawah" and titik_y == L.PITA_Y1) else 540
    L.anotasi(d, teks, (tx, titik_y), sisi, warna)
    L.kaki(img, KAKI)
    return img


def _frac(a, z0, z1):
    if z0 is None:
        return None
    return z0 + (z1 - z0) * a


def contact_sheet(path):
    gambar = []
    for (m, s, z0, z1, teks, ty, sisi, warna, sorot) in ADEGAN:
        gambar.append(bingkai(_frac(0.5, z0, z1) if z0 is not None else None,
                              teks, ty, sisi, warna, sorot))
    K.lembar_kontak(gambar, path, kolom=4, lebar_sel=250)
    return path, len(gambar)


def render():
    al = B.Aliran(KELUAR, audio=AUDIO)
    for (m, s, z0, z1, teks, ty, sisi, warna, sorot) in ADEGAN:
        durasi = s - m
        if z0 is None or z0 == z1:
            al.tulis(bingkai(z0, teks, ty, sisi, warna, sorot), durasi)
        else:
            n = max(1, int(round(durasi * B.FPS)))
            for i in range(n):
                a = i / max(1, n - 1)
                al.tulis_bingkai(bingkai(_frac(a, z0, z1), teks, ty, sisi, warna, sorot))
    al.tutup()
    B.periksa(KELUAR)
    return KELUAR


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sheet":
        print(contact_sheet(sys.argv[2]))
    else:
        print(render())
