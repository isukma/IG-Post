# -*- coding: utf-8 -*-
"""Reels 13 Desember 2026 — 'Pasang aplikasi tidak dikenal', DIBANGUN ULANG.

Versi 8 Desember memakai tampilan layar pengaturan, melanggar mandat tampilan
harus berbeda setiap hari. Isi materinya tetap; tampilannya dibangun ulang dari
riset desain 11 Desember 2026 memakai modul baru alur.py.

Irama potongan BERUBAH di dalam satu materi, nilai sumbu G yang baru:
  cepat   0.00 - 06.24  empat potongan keras, rata-rata 1,6 detik
  lambat  06.24 - 22.32 SATU bidikan gulir vertikal, nol potongan, 16,1 detik
  cepat   22.32 - 29.93 empat potongan keras, rata-rata 1,9 detik

Seluruh pergantian adegan dikunci ke waktu per kata dari ElevenLabs,
tidak ditebak.
"""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/ig2")
import brand as B
import alur as A

SP = "/tmp/claude-0/-home-claude-ig-post/acbcef7d-b8e3-5094-a0c8-ff3c30d1b1cb/scratchpad"
NARASI = SP + "/narasi13.mp3"
BED = "/home/claude/ig2/bed_layar.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_13des_pasangtidakdikenal_v2.mp4"
LEAD = 0.25
TOTAL = 29.93
FPS = B.FPS

KECIL = "Android. Nama menunya berbeda di tiap merek."

# ---- potongan cepat pembuka, dikunci ke kata ----
PEMBUKA = [
    (0.00, 2.08, lambda: A.kartu_chip("undangan.apk", "lampiran di ruang obrolan",
                                      B.MERAH_T, "DI CHAT ANDA")),
    (2.08, 3.36, lambda: A.kartu_chip("undangan.apk", "dikirim orang yang Anda kenal",
                                      B.MERAH_T, "DIKIRIM LEWAT CHAT")),
    (3.36, 4.56, lambda: A.kartu_chip("undangan.apk", "berakhiran .apk",
                                      B.MERAH_T, "BUKAN DOKUMEN", coret=True)),
    (4.56, 6.24, lambda: A.kartu_gerbang(True, "ITU PEMASANG APLIKASI",
                                         ["Berkasnya memasang", "aplikasi baru."],
                                         B.PUTIH)),
]

# ---- bidikan panjang: gulir vertikal tanpa potongan ----
# (waktu, posisi gulir) dikunci ke kata: "saklar" 8.32, "Letaknya" 11.28,
# "Di situ ada daftar" 19.12
GULIR_MULAI, GULIR_SELESAI = 6.24, 22.32
KUNCI = [(6.24, 0), (8.32, 351), (11.28, 700), (19.12, 1900), (22.32, 1980)]
LABEL = [(6.24, "SATU SAKLAR MENENTUKAN", B.HIJAU_T, None),
         (11.28, "LETAKNYA", B.PUTIH, KECIL),
         (19.12, "DAFTARNYA ADA DI SITU", B.HIJAU_T, None)]

# ---- potongan cepat penutup ----
PENUTUP = [
    (22.32, 24.40, lambda: A.kartu_gerbang(True, "YANG MASIH MENYALA",
                                           ["Matikan yang tidak", "Anda kenali."],
                                           B.PUTIH)),
    (24.40, 26.56, lambda: A.kartu_gerbang(True, "TERMASUK APLIKASI PESAN",
                                           ["Aplikasi pesan tidak", "perlu izin ini."],
                                           B.PUTIH)),
    (26.56, 27.92, lambda: A.kartu_gerbang(False, "JALURNYA TERTUTUP",
                                           ["Pemasangan dari toko", "resmi tetap jalan."],
                                           B.HIJAU_T)),
    (27.92, TOTAL, lambda: A.kartu_tanya(["Berapa yang", "masih menyala?"],
                                         "Tulis angkanya saja di komentar.",
                                         "SATU PERTANYAAN")),
]


def posisi(t):
    """Interpolasi linear posisi gulir pada waktu t."""
    if t <= KUNCI[0][0]:
        return KUNCI[0][1]
    for (t0, p0), (t1, p1) in zip(KUNCI, KUNCI[1:]):
        if t <= t1:
            return p0 + (p1 - p0) * (t - t0) / (t1 - t0)
    return KUNCI[-1][1]


def label_pada(t):
    pilih = LABEL[0]
    for L in LABEL:
        if t >= L[0]:
            pilih = L
    return pilih[1], pilih[2], pilih[3]


def audio():
    diam = SP + "/senyap13b.wav"
    campur = SP + "/audio13b.m4a"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", f"anullsrc=r=44100:cl=stereo:d={LEAD}", diam], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", diam, "-i", NARASI, "-stream_loop", "-1", "-i", BED,
        "-filter_complex",
        "[0:a][1:a]concat=n=2:v=0:a=1[vo];"
        f"[2:a]volume=0.16,atrim=0:{TOTAL},afade=t=out:st={TOTAL-1.2}:d=1.2[mu];"
        f"[vo][mu]amix=inputs=2:duration=first:dropout_transition=0,"
        f"atrim=0:{TOTAL},asetpts=N/SR/TB[a]",
        "-map", "[a]", "-c:a", "aac", "-b:a", "128k", campur], check=True)
    return campur


def main(hanya_lembar=False):
    jalur = A.bangun_jalur(terbuka=True)
    if hanya_lembar:
        return jalur

    campur = audio()
    al = B.Aliran(KELUAR, audio=campur)

    for mulai, selesai, buat in PEMBUKA:
        al.tulis(buat(), selesai - mulai)

    n = int(round((GULIR_SELESAI - GULIR_MULAI) * FPS))
    for i in range(n):
        t = GULIR_MULAI + i / FPS
        teks, warna, kecil = label_pada(t)
        al.tulis_bingkai(A.jendela(jalur, posisi(t), teks, warna, kecil))

    for mulai, selesai, buat in PENUTUP:
        al.tulis(buat(), selesai - mulai)

    al.tutup()
    B.periksa(KELUAR)
    print("selesai:", KELUAR, os.path.getsize(KELUAR) // 1024, "KB")


if __name__ == "__main__":
    main()
