# -*- coding: utf-8 -*-
"""Reels 13 Desember 2026 — 'Pasang aplikasi tidak dikenal'.
Gaya pembuka: gaya_angka (12 Des memakai layar pengaturan, jadi rotasi aman).
Bingkai pembuka memuat tindakan yang dapat langsung dikerjakan penonton,
mengikuti temuan riset 8 Desember 2026."""
import sys, subprocess
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
from brand import f, JUDUL, MONO, bungkus

SP = "/tmp/claude-0/-home-claude-ig-post/98c34f58-92ab-5344-b3e2-8b725c957e67/scratchpad"
NARASI = SP + "/narasi13.mp3"
BED = "/home/claude/ig2/bed_layar.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_13des_pasangtidakdikenal.mp4"
LEAD = 0.25
TOTAL = 26.0

LANGKAH = ["Setelan", "Aplikasi", "Akses aplikasi khusus", "Pasang aplikasi tidak dikenal"]


def kartu_jalur(n):
    """Jalur menu yang muncul bertahap. n = jumlah langkah yang ditampilkan."""
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    d.text((64, 170), "LETAKNYA", font=f(MONO, 32), fill=B.MERAH_T)
    font = f(JUDUL, 72)
    fk = f(JUDUL, 56)
    y = 640
    for i, teks in enumerate(LANGKAH[:n]):
        terakhir = (i == len(LANGKAH) - 1)
        warna = B.MERAH_T if terakhir else B.PUTIH
        x = 64 + i * 34
        if i:
            d.text((x, y + 8), "›", font=fk, fill=B.ABU)
            x += 46
        for baris in bungkus(d, teks, font, B.W - x - 64):
            d.text((x, y), baris, font=font, fill=warna)
            y += int(font.size * 1.1)
        y += 56
    B.pita_bawah(img, "Nama menunya sedikit berbeda di tiap merek ponsel, tetapi urutannya sama.")
    return B.tanda_air(img)


def kartu_matikan():
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 90)
    y = 760
    for teks, warna in [("Di situlah daftarnya.", B.PUTIH),
                        ("Matikan yang tidak", B.PUTIH),
                        ("Anda kenali.", B.HIJAU_T)]:
        d.text((64, y), teks, font=font, fill=warna)
        y += int(font.size * 1.16)
    return B.tanda_air(img)


def kartu_penutup():
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 90)
    y = 1120
    for teks, warna in [("Berapa yang", B.PUTIH),
                        ("Anda temukan?", B.PUTIH)]:
        d.text((64, y), teks, font=font, fill=warna)
        y += int(font.size * 1.16)
    d.text((64, y + 40), "Tulis angkanya saja.", font=f(JUDUL, 64), fill=B.HIJAU_T)
    B.pita_bawah(img, "Lalu kirim ke orang tua Anda, atau ke orang yang memasangkan aplikasi untuk mereka.")
    return B.tanda_air(img)


ADEGAN = [
    (0.00, 7.37, lambda: B.gaya_angka(
        0, "Aplikasi yang boleh memasang aplikasi lain.",
        warna_angka=B.HIJAU_T)),
    (7.37, 8.77, lambda: kartu_jalur(1)),
    (8.77, 10.17, lambda: kartu_jalur(2)),
    (10.17, 12.49, lambda: kartu_jalur(3)),
    (12.49, 14.57, lambda: kartu_jalur(4)),
    (14.57, 18.41, kartu_matikan),
    (18.41, 22.73, lambda: B.gaya_pita("Berkas APK dari chat", "berhenti di saklar ini.")),
    (22.73, TOTAL, kartu_penutup),
]


def main():
    diam = SP + "/senyap13.wav"
    campur = SP + "/audio13.m4a"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", f"anullsrc=r=44100:cl=stereo:d={LEAD}", diam], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", diam, "-i", NARASI, "-stream_loop", "-1", "-i", BED,
        "-filter_complex",
        "[0:a][1:a]concat=n=2:v=0:a=1[vo];"
        f"[2:a]volume=0.16,atrim=0:{TOTAL},afade=t=out:st={TOTAL-1.0}:d=1.0[mu];"
        f"[vo][mu]amix=inputs=2:duration=first:dropout_transition=0,"
        f"atrim=0:{TOTAL},asetpts=N/SR/TB[a]",
        "-map", "[a]", "-c:a", "aac", "-b:a", "128k", campur], check=True)

    al = B.Aliran(KELUAR, audio=campur)
    for mulai, selesai, buat in ADEGAN:
        al.tulis(buat(), selesai - mulai)
    al.tutup()
    B.periksa(KELUAR)
    print("selesai:", KELUAR)


if __name__ == "__main__":
    main()
