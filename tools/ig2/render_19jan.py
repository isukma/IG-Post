# -*- coding: utf-8 -*-
"""Reels 19 Januari 2027 — 'Uji dijalankan di layar.'

Topik: memeriksa nomor rekening tujuan di cekrekening.id sebelum transfer,
dan mengapa hasil "tidak ditemukan" BUKAN jaminan aman.

Rujukan primer dibuka hari ini, bukan dikutip dari ingatan:
  - Kementerian Komunikasi dan Digital, JDIH, infografis "Layanan Cek
    Rekening": layanan CekRekening.id dengan tiga bagian — Periksa Rekening
    (memeriksa apakah rekening/e-wallet pernah dilaporkan terkait dugaan
    tindak pidana), Daftar Rekening, dan Laporkan Rekening.
    jdih.komdigi.go.id/infografis/view/57 — ditinjau 29 Desember 2026.

Tampilan: modul baru uji.py, diturunkan dari riset desain HARI INI
(@byte_theory.tech, pencilan Instagram 249,2x median kreatornya, 178
pengikut). Satu nilai sumbu baru: C "uji dijalankan di layar, hasilnya
terlihat".

Batas adegan DIKUNCI ke waktu per kata ElevenLabs (eleven_v4, voice
EdRjgURk0bYsEI1FMHFI, satu take, 30,16 detik mentah, dipotong pada 29,96
detik tepat di akhir bunyi kata terakhir). Seluruh batas di bawah diambil
dari awal sebuah kata pada keluaran itu.

Sumbu G "cepat": 21 adegan, rata-rata 1,43 detik, terpanjang 2,24 detik.
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
import brand as B
import uji as U

SP = os.environ.get("SP", "/tmp/r19jan")
AUDIO = SP + "/narasi.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_19jan_cekrekening.mp4"
KAKI = "SUMBER: JDIH KEMENTERIAN KOMUNIKASI DAN DIGITAL"
KEPALA = "CEK REKENING  >  PERIKSA REKENING"
LABEL = "Nomor rekening tujuan"
LABEL2 = "Nomor rekening lain"   # pemeriksaan KEDUA: nomor yang berbeda
LEWAT = U.SLAB_Y1 + 400          # garis uji sudah melewati slab

M, H_ = B.MERAH, B.HITAM

# (t0, t1, alis, kalimat, kwargs)
ADEGAN = [
 (0.00, 1.48, "HASIL PEMERIKSAAN", "Ini hasil akhirnya.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True, langkah_aktif=3)),
 (1.48, 2.72, "SEBELUM MENEKAN KIRIM", "Sekarang kita mulai dari awal.",
  dict(alamat="", langkah_kosong=True)),
 (2.72, 3.52, "LANGKAH 1", "Satu hal bisa diperiksa dulu.",
  dict(alamat="", langkah_aktif=1)),
 (3.52, 4.64, "LANGKAH 1", "Salin nomor rekening tujuannya.",
  dict(alamat="", langkah_aktif=1, sorot_slab=True)),
 (4.64, 5.60, "LANGKAH 1", "Nomornya, bukan nama tokonya.",
  dict(alamat="", langkah_aktif=1, disalin=True)),
 (5.60, 7.12, "LANGKAH 2", "Tempel di satu situs resmi.",
  dict(langkah_aktif=2, disalin=True)),
 (7.12, 8.08, "LANGKAH 2", "Namanya cekrekening.id.",
  dict(langkah_aktif=2, disalin=True)),
 (8.08, 10.32, "LANGKAH 2", "Pemiliknya Kementerian Komunikasi dan Digital.",
  dict(langkah_aktif=2, disalin=True)),
 (10.32, 11.92, "MEMERIKSA", "Menu Periksa Rekening dijalankan.",
  dict(langkah_aktif=3, disalin=True, sapu=True)),
 (11.92, 13.12, "HASIL PEMERIKSAAN", "Hasilnya hanya dua.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True,
       langkah_aktif=3, sorot_slab=True)),
 (13.12, 14.96, "HASIL PEMERIKSAAN", "Pertama, pernah dilaporkan.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True, langkah_aktif=3)),
 (14.96, 17.20, "HASIL PEMERIKSAAN", "Kalau itu yang muncul, berhenti.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True,
       langkah_aktif=3, coret_blok=True)),
 (17.20, 18.80, "PEMERIKSAAN KEDUA", "Kedua, tidak ditemukan.",
  dict(label=LABEL2, y_uji=LEWAT, vonis_teks="TIDAK DITEMUKAN", vonis_warna=H_,
       disalin=True, langkah_aktif=3)),
 (18.80, 20.32, "PEMERIKSAAN KEDUA", "Itu bukan berarti aman.",
  dict(label=LABEL2, y_uji=LEWAT, vonis_teks="TIDAK DITEMUKAN", vonis_warna=H_,
       disalin=True, langkah_aktif=3, sorot_slab=True)),
 (20.32, 21.68, "SEBABNYA", "Artinya belum ada yang melapor.",
  dict(label=LABEL2, catatan_isi=("LAPORAN YANG MASUK", "BELUM ADA"),
       disalin=True, langkah_aktif=3)),
 (21.68, 22.88, "SEBABNYA", "Laporan datang setelah ada korban.",
  dict(label=LABEL2, catatan_isi=("LAPORAN PERTAMA", "SETELAH ADA KORBAN"),
       disalin=True, langkah_aktif=3)),
 (22.88, 24.64, "SEBABNYA", "Rekening baru selalu bersih.",
  dict(label=LABEL2, catatan_isi=("REKENING DIBUKA", "KEMARIN"),
       disalin=True, langkah_aktif=3)),
 (24.64, 26.00, "SEBABNYA", "Korban pertamanya belum ada.",
  dict(label=LABEL2, catatan_isi=("KORBAN PERTAMA", "BELUM ADA"),
       disalin=True, langkah_aktif=3)),
 (26.00, 27.44, "PUTUSANNYA", "Pakai hasil ini untuk membatalkan.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True,
       tombol_isi=("BATALKAN", "LANJUTKAN", False))),
 (27.44, 28.64, "PUTUSANNYA", "Bukan untuk meyakinkan.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True, coret_blok=True,
       tombol_isi=("BATALKAN", "LANJUTKAN", True))),
 (28.64, 29.96, "KEBIASAAN BARU", "Periksa dulu, baru kirim.",
  dict(y_uji=LEWAT, vonis_teks="PERNAH DILAPORKAN", disalin=True,
       sorot_slab=True, tombol_isi=("BATALKAN", "LANJUTKAN", True))),
]


def gambar(alis_teks, kal, sapu=False, y_sapu=None, **kw):
    kw.pop("sapu", None)
    y = y_sapu if sapu else kw.pop("y_uji", None)
    kw.pop("y_uji", None)
    label = kw.pop("label", LABEL)
    return U.bingkai(KEPALA, label, kal, alis_teks=alis_teks, kaki_teks=KAKI,
                     y_uji=y, **kw)


def main(lembar=False):
    if lembar:
        from PIL import Image
        kecil = []
        for t0, t1, al, kal, kw in ADEGAN:
            k = dict(kw)
            sapu = k.pop("sapu", False)
            img = gambar(al, kal, sapu=sapu, y_sapu=(U.SLAB_Y0 + 300) if sapu else None, **k)
            kecil.append(img.resize((216, 384)))
        lbr = Image.new("RGB", (216 * 7, 384 * 3), "white")
        for i, im in enumerate(kecil):
            lbr.paste(im, ((i % 7) * 216, (i // 7) * 384))
        lbr.save(SP + "/lembar.png")
        print("lembar:", SP + "/lembar.png", len(kecil), "bingkai")
        return

    a = B.Aliran(KELUAR, audio=AUDIO)
    for t0, t1, al, kal, kw in ADEGAN:
        k = dict(kw)
        sapu = k.pop("sapu", False)
        if sapu:
            n = max(1, int(round((t1 - t0) * B.FPS)))
            y0, y1 = U.SLAB_Y0 - 70, U.SLAB_Y1
            for i in range(n):
                y = y0 + (y1 - y0) * i / max(1, n - 1)
                a.tulis_bingkai(gambar(al, kal, sapu=True, y_sapu=y, **k))
        else:
            a.tulis(gambar(al, kal, **k), t1 - t0)
    a.tutup()
    print("render:", KELUAR)


if __name__ == "__main__":
    main(lembar=("--lembar" in sys.argv))
