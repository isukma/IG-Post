# -*- coding: utf-8 -*-
"""Reels 1 Januari 2027 — 'Berapa aplikasi pihak ketiga yang punya akses ke akun Google Anda'.

Tampilan: modul baru merah.py. F "merah penuh" + G "lambat", dua nilai sumbu
yang belum pernah terpakai. Adegan dikunci ke waktu per kata narasi ElevenLabs
(26,56 detik, model eleven_v4, voice EdRjgURk0bYsEI1FMHFI).
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
import brand as B
import merah as M

SP = "/tmp/claude-0/-home-claude-ig-post/34dda7f3-e476-527b-90b9-9a6cff9bdb78/scratchpad/r01jan"
AUDIO = SP + "/audio.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_01jan_aksespihakketiga.mp4"
TOTAL = 27.06

KAKI = ("Jalur menu dan tampilan pada video ini digambar sendiri, generik. "
        "Sumber: Google Account Help, ditinjau 24 Desember 2026.")

# (mulai, selesai, glif, alis, kalimat) — batas dikunci ke waktu per kata.
ADEGAN = [
    (0.00,  3.28, "1",      "HITUNG SATU ANGKA",
     "Buka akun Google Anda sekarang, dan hitung satu angka."),
    (3.28,  7.36, "?",      "PIHAK KETIGA",
     "Berapa aplikasi pihak ketiga yang masih punya akses ke sana?"),
    (7.36, 11.76, "3",      "LANGKAH",
     "Letaknya: Keamanan, lalu koneksi ke aplikasi pihak ketiga."),
    (11.76, 15.28, "+",     "BIASANYA LEBIH BANYAK",
     "Yang muncul biasanya lebih banyak daripada yang Anda ingat."),
    (15.28, 21.12, "silang", "CABUT",
     "Aplikasi lama tetap memegang akses. Cabut yang tidak Anda kenali."),
    (21.12, TOTAL, "?",     "TULIS ANGKANYA",
     "Mencabut akses tidak menghapus data Anda. Tulis angkanya di komentar."),
]


def bingkai_adegan(i):
    _, _, glif, alis, kalimat = ADEGAN[i]
    return M.bingkai(glif, alis, kalimat, KAKI)


def contact_sheet(path):
    from PIL import Image
    kol, bar = 3, 2
    lebar, tinggi = 360, 640
    lembar = Image.new("RGB", (kol * lebar, bar * tinggi), "#202020")
    for i in range(len(ADEGAN)):
        im = bingkai_adegan(i).resize((lebar, tinggi), Image.LANCZOS)
        lembar.paste(im, ((i % kol) * lebar, (i // kol) * tinggi))
    lembar.save(path)
    return path


def render():
    a = B.Aliran(KELUAR, audio=AUDIO)
    for i, (mulai, selesai, *_r) in enumerate(ADEGAN):
        a.tulis(bingkai_adegan(i), selesai - mulai)
    return a.tutup()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "cs":
        print(contact_sheet(SP + "/cs_01jan.png"))
    else:
        print(render())
