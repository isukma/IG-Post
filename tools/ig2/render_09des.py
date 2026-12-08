# -*- coding: utf-8 -*-
"""Render ulang Reels 9 Desember 2026 — 'Mana yang palsu'.
Alasan render ulang: kartu penutup versi lama memuat klaim mutlak
'Bank tidak pernah meminta Anda masuk lewat tautan' yang tidak didukung
sumber primer yang dapat dibuka. Diganti dengan perumusan yang didukung
dan sudah dipakai pada caption."""
import sys, subprocess
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image, ImageDraw
import brand as B
from brand import f, JUDUL, MONO, TUBUH_B, blok, bungkus
import chat

SP = "/tmp/claude-0/-home-claude-ig-post/98c34f58-92ab-5344-b3e2-8b725c957e67/scratchpad"
NARASI = SP + "/narasi09.mp3"
BED = "/home/claude/ig2/bed_layar.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_09des_manayangpalsu_v2.mp4"
LEAD = 0.25

PESAN_A = "Transaksi Rp 1.250.000 berhasil. Bukan Anda? Hubungi nomor yang tertera di kartu Anda."
PESAN_B = "Transaksi mencurigakan terdeteksi. Blokir sekarang juga: aman-verif-bank.xyz/blokir"


def papan(sorot_a=None, sorot_b=None):
    return chat.papan([
        {"huruf": "A", "badan": PESAN_A, "warna_badge": B.MERAH, "sorot": sorot_a},
        {"huruf": "B", "badan": PESAN_B, "warna_badge": B.HIJAU, "sorot": sorot_b,
         "tautan": "aman-verif-bank.xyz/blokir"},
    ], y0=300)


def kartu_merah():
    img = B.kanvas(B.MERAH)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 100)
    y = 700
    d.text((64, y), "Jawab dulu", font=font, fill=B.PUTIH)
    d.text((64, y + 112), "di komentar.", font=font, fill=B.HITAM)
    d.text((64, y + 300), "A  atau  B", font=f(MONO, 38), fill=B.PUTIH)
    return B.tanda_air(img, B.PUTIH)


def kartu_penutup():
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    baris = [("Jangan berikan kata sandi", B.PUTIH),
             ("atau kode OTP", B.PUTIH),
             ("kepada siapa pun.", B.HIJAU_T)]
    # pilih ukuran terbesar yang masih muat tanpa terbungkus
    ukuran = 92
    while ukuran > 48:
        font = f(JUDUL, ukuran)
        if all(d.textlength(t, font=font) <= B.W - 128 for t, _ in baris):
            break
        ukuran -= 2
    font = f(JUDUL, ukuran)
    lh = int(font.size * 1.16)
    y = 1180
    for teks, warna in baris:
        d.text((64, y), teks, font=font, fill=warna)
        y += lh
    B.pita_bawah(img, "Tulis jawaban Anda di komentar, lalu kirim ke orang tua Anda.")
    return B.tanda_air(img)


# adegan dikunci ke waktu per kata dari ElevenLabs (+ jeda awal 0,25 dtk)
ADEGAN = [
    (0.00, 5.13, lambda: B.gaya_kuis("Mana yang palsu?", papan())),
    (5.13, 9.13, kartu_merah),
    (9.13, 13.21, lambda: B.gaya_kuis(
        "Yang pertama", papan(sorot_a="hijau"),
        bawah="Meminta Anda menelepon nomor yang Anda punya sendiri.")),
    (13.21, 18.41, lambda: B.gaya_kuis(
        "Yang kedua", papan(sorot_b="merah"),
        bawah="Meminta Anda menekan tautan. Itu yang palsu.")),
    (18.41, 20.81, lambda: B.gaya_pita("Nama pengirim", "bisa dipalsukan.")),
    (20.81, 25.69, lambda: B.gaya_bandingan(
        "Keliru", "Menilai dari nama pengirim.",
        "Benar", "Menilai dari apa yang diminta.")),
    (25.69, 29.90, kartu_penutup),
]


def main():
    diam = SP + "/senyap.wav"
    campur = SP + "/audio09.m4a"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", f"anullsrc=r=44100:cl=stereo:d={LEAD}", diam], check=True)
    # narasi diberi jeda awal, musik latar diturunkan ke 0,16
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", diam, "-i", NARASI, "-stream_loop", "-1", "-i", BED,
        "-filter_complex",
        "[0:a][1:a]concat=n=2:v=0:a=1[vo];"
        "[2:a]volume=0.16,atrim=0:29.9,afade=t=out:st=28.9:d=1.0[mu];"
        "[vo][mu]amix=inputs=2:duration=first:dropout_transition=0,"
        "atrim=0:29.9,asetpts=N/SR/TB[a]",
        "-map", "[a]", "-c:a", "aac", "-b:a", "128k", campur], check=True)

    al = B.Aliran(KELUAR, audio=campur)
    for mulai, selesai, buat in ADEGAN:
        img = buat()
        al.tulis(img, selesai - mulai)
    al.tutup()
    B.periksa(KELUAR)
    print("selesai:", KELUAR)


if __name__ == "__main__":
    main()
