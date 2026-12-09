# -*- coding: utf-8 -*-
"""Reels 14 Desember 2026 — 'Cek nomor izin edar di Cek BPOM'.
Gaya pembuka: gaya_kartu (13 Des memakai gaya_angka, jadi rotasi aman).
Bingkai pembuka memuat satu tindakan yang dapat langsung dikerjakan penonton
pada barang yang ada di rumahnya, mengikuti temuan riset 9 Desember 2026
(dua pencilan Instagram dengan pola yang sama).
Antarmuka digambar sendiri secara generik. Tidak ada nomor izin edar rekaan,
tidak ada merek, tidak ada tangkapan layar milik pihak ketiga."""
import sys, subprocess
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
from brand import f, JUDUL, TUBUH_B, MONO, bungkus

SP = "/tmp/claude-0/-home-claude-ig-post/4f658df2-454d-579c-87d0-3ebf6f8e40c6/scratchpad"
NARASI = SP + "/narasi14.mp3"
BED = "/home/claude/ig2/bed_layar.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_14des_ceknomorizinedar.mp4"
LEAD = 0.25
NAR_AKHIR = 28.0      # narasi dipotong setelah "...di komentar."
TOTAL = 28.10


def _pil(d, x, y, label, warna, fp=None):
    fp = fp or f(MONO, 30)
    tw = d.textlength(label, font=fp)
    d.rounded_rectangle([x, y, x + tw + 56, y + 54], radius=27, fill=warna)
    d.text((x + 28, y + 13), label, font=fp, fill=B.PUTIH)
    return x + tw + 56


def kartu_label(sorot=True):
    """Label kemasan generik. Baris nomor izin edar disorot, tanpa nomor rekaan."""
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    d.text((64, 170), "DI LABEL KEMASAN", font=f(MONO, 32), fill=B.ABU)
    kx, ky, kw = 100, 520, 880
    d.rounded_rectangle([kx, ky, kx + kw, ky + 760], radius=28, fill=B.PUTIH)
    y = ky + 70
    for lebar_bar in (520, 700, 430):
        d.rounded_rectangle([kx + 56, y, kx + 56 + lebar_bar, y + 26], radius=13, fill="#D8D8D4")
        y += 62
    y += 40
    if sorot:
        d.rounded_rectangle([kx + 32, y - 26, kx + kw - 32, y + 150], radius=20,
                            outline=B.MERAH, width=7)
    d.text((kx + 56, y), "NOMOR IZIN EDAR", font=f(MONO, 34), fill=B.MERAH)
    d.text((kx + 56, y + 58), "• • • •  • • • • • • •", font=f(MONO, 60), fill=B.HITAM)
    y += 196
    for lebar_bar in (640, 380):
        d.rounded_rectangle([kx + 56, y, kx + 56 + lebar_bar, y + 26], radius=13, fill="#D8D8D4")
        y += 62
    B.pita_bawah(img, "Gambaran umum sebuah label. Bukan produk, merek, atau nomor yang nyata.")
    return B.tanda_air(img, B.ABU)


def kartu_cek():
    """Kolom pencarian generik dengan alamat resmi sebagai teks."""
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    d.text((64, 170), "KETIK NOMORNYA DI", font=f(MONO, 32), fill=B.ABU)
    d.text((64, 232), "cekbpom.pom.go.id", font=f(JUDUL, 86), fill=B.HIJAU_T)
    bx, by, bw, bh = 100, 760, 880, 170
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=26, fill=B.PUTIH)
    d.rounded_rectangle([bx, by, bx + 12, by + bh], radius=6, fill=B.HIJAU)
    d.text((bx + 56, by + 36), "Nomor izin edar", font=f(MONO, 30), fill=B.ABU)
    d.text((bx + 56, by + 84), "• • • •  • • • • • • •", font=f(MONO, 54), fill=B.HITAM)
    d.text((64, 1040), "Situs resmi Badan Pengawas", font=f(JUDUL, 70), fill=B.PUTIH)
    d.text((64, 1040 + 82), "Obat dan Makanan.", font=f(JUDUL, 70), fill=B.PUTIH)
    return B.tanda_air(img, B.ABU)


def kartu_hasil(tampil):
    """tampil=0 pertanyaan, tampil=2 kedua hasil."""
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    d.text((64, 170), "HASILNYA HANYA DUA", font=f(MONO, 32), fill=B.ABU)
    if tampil == 0:
        d.text((64, 880), "Dua kemungkinan.", font=f(JUDUL, 92), fill=B.PUTIH)
        return B.tanda_air(img, B.ABU)
    y = 700
    for label, warna, ket in (
            ("TERDAFTAR", B.HIJAU, "Nomornya cocok dengan data resmi."),
            ("TIDAK DITEMUKAN", B.MERAH, "Nomor itu tidak ada dalam data resmi.")):
        _pil(d, 64, y, label, warna, fp=f(MONO, 38))
        B.blok(d, 64, y + 92, ket, f(JUDUL, 62), B.PUTIH, B.W - 128)
        y += 300
    return B.tanda_air(img, B.ABU)


def kartu_nomor():
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 92)
    y = 740
    for teks, warna in (("Yang membuktikan", B.PUTIH),
                        ("hanya nomornya.", B.PUTIH),
                        ("", B.PUTIH),
                        ("Dan Anda sendiri", B.HIJAU_T),
                        ("yang mengetiknya.", B.HIJAU_T)):
        if teks:
            d.text((64, y), teks, font=font, fill=warna)
        y += int(font.size * 1.16) if teks else 60
    return B.tanda_air(img, B.ABU)


def kartu_penutup():
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 92)
    d.text((64, 640), "Tulis hasilnya", font=font, fill=B.PUTIH)
    d.text((64, 640 + 107), "di komentar.", font=font, fill=B.PUTIH)
    y = 980
    for label, warna in (("TERDAFTAR", B.HIJAU), ("TIDAK DITEMUKAN", B.MERAH)):
        _pil(d, 64, y, label, warna, fp=f(MONO, 38))
        y += 92
    B.pita_bawah(img, "Lalu cek satu produk lagi bersama orang tua Anda.")
    return B.tanda_air(img, B.ABU)


# Adegan dikunci ke waktu per kata dari ElevenLabs (+ LEAD 0,25 dtk).
ADEGAN = [
    (0.00,  2.89, lambda: B.gaya_kartu("Ambil satu produk di lemari Anda", "sekarang.", ukuran=88)),
    (2.89,  5.05, lambda: B.gaya_kartu("Obat, atau makanan", "kemasan.", ukuran=92)),
    (5.05,  7.29, lambda: kartu_label(True)),
    (7.29, 11.13, kartu_cek),
    (11.13, 12.73, lambda: kartu_hasil(0)),
    (12.73, 15.37, lambda: kartu_hasil(2)),
    (15.37, 18.17, lambda: B.gaya_bandingan(
        "KELIRU", "Menilai dari kemasannya.",
        "BENAR", "Mengecek nomor izin edarnya.")),
    (18.17, 22.65, lambda: B.gaya_pita("Produk palsu", "sulit dideteksi dengan mata.")),
    (22.65, 26.81, kartu_nomor),
    (26.81, TOTAL, kartu_penutup),
]


def main():
    diam = SP + "/senyap14.wav"
    campur = SP + "/audio14.m4a"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", f"anullsrc=r=44100:cl=stereo:d={LEAD}", diam], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", diam, "-i", NARASI, "-stream_loop", "-1", "-i", BED,
        "-filter_complex",
        f"[1:a]atrim=0:{NAR_AKHIR},afade=t=out:st={NAR_AKHIR-0.35}:d=0.35,asetpts=N/SR/TB[nr];"
        "[0:a][nr]concat=n=2:v=0:a=1[vo];"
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
