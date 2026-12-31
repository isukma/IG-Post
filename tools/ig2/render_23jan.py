# -*- coding: utf-8 -*-
"""Reels 23 Januari 2027 — 'Satu baris diadu dengan deretan acuan.'

Topik: satu kalimat pada iklan suplemen yang menurut Lampiran I Peraturan
BPOM Nomor 34 Tahun 2022 tidak boleh ada di dalam materi iklan — dan
pemisahan yang sering tertukar: yang diatur IKLANNYA, bukan izin edar
produknya.

Rujukan primer dibuka hari ini, bukan dikutip dari ingatan:
  Peraturan Badan Pengawas Obat dan Makanan Nomor 34 Tahun 2022 tentang
  Pengawasan Periklanan Obat Tradisional, Obat Kuasi, dan Suplemen
  Kesehatan, ditetapkan 23 Desember 2022 (BN 2022 No. 1318). Lampiran I:
  Bagian I butir 2 (klaim keamanan "aman", "bebas resiko"), Bagian III
  butir 12 (kata superlatif, antara lain "paling", "terbaik", "efektif",
  "sembuh"), butir 13 (jaminan "pasti", "dijamin 100%"), butir 22
  (testimoni tentang khasiat, keamanan, mutu). Salinan resmi pada
  standar-otskk.pom.go.id — ditinjau 31 Desember 2026.

Tampilan: modul baru adu.py, diturunkan dari riset desain HARI INI
(@calculusphile, pencilan TikTok 690,0x median kreatornya, 652 pengikut).
Dua nilai sumbu baru: C "baris diadu dengan daftar acuan, yang cocok
menyala" dan H "kutipan yang diperlakukan sebagai barang bukti".

Batas adegan DIKUNCI ke waktu per kata ElevenLabs (eleven_v4, voice
EdRjgURk0bYsEI1FMHFI, satu take, 28,08 detik). Seluruh batas di bawah
adalah awal sebuah kata pada keluaran itu.

Sumbu G "sedang": 13 adegan, rata-rata 2,16 detik, nol adegan di atas
3 detik.
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
import brand as B
import adu as A

SP = os.environ.get("SP", "/tmp/r23jan")
AUDIO = SP + "/narasi.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_23jan_iklansuplemen.mp4"
KAKI = "SUMBER: PERATURAN BPOM NOMOR 34 TAHUN 2022, LAMPIRAN I"
IKLAN = "Aman, paling efektif, dijamin 100% sembuh."

ACUAN = A.Acuan([
    ("AMAN", "dan bebas resiko"),
    ("PALING, TERBAIK", "efektif, sembuh"),
    ("DIJAMIN 100%", "pasti — jaminan khasiat"),
    ("TESTIMONI", "tentang khasiat dan mutu"),
])
Y0 = A.DAFTAR_Y0 - 40          # garis adu mulai di atas baris pertama
YB = ACUAN.y(3) + A.BARIS_T    # dasar daftar


def _y(i):
    return ACUAN.y(i) + 30


# (t0, t1, jenis, kwargs)
ADEGAN = [
 (0.00, 2.48, "adu", dict(kal="Satu kalimat di sini melanggar aturan.",
                          alis_teks="DIPERIKSA: SATU KALIMAT DARI IKLAN")),
 (2.48, 4.88, "adu", dict(kal="Yang dinilai kalimatnya.",
                          alis_teks="DIPERIKSA: SATU KALIMAT DARI IKLAN",
                          garis_bawah="Aman, paling efektif")),
 (4.88, 7.28, "adu", dict(kal="Bukan produknya.",
                          alis_teks="DIPERIKSA: SATU KALIMAT DARI IKLAN",
                          pudar=True)),
 (7.28, 9.52, "adu", dict(kal="Aturannya Peraturan BPOM 34 tahun 2022.",
                          alis_teks="OBAT TRADISIONAL · OBAT KUASI · SUPLEMEN KESEHATAN")),
 (9.52, 11.84, "adu", dict(kal="Lampiran satu memuat daftarnya.",
                           alis_teks="OBAT TRADISIONAL · OBAT KUASI · SUPLEMEN KESEHATAN")),
 (11.84, 14.08, "sapu", dict(kal="Baris pertama: klaim keamanan.",
                             alis_teks="DIADU SATU PER SATU",
                             sapu_dari=Y0, sapu_ke=_y(0), nyala_akhir=[0])),
 (14.08, 16.56, "sapu", dict(kal="Lalu kata superlatif.",
                             alis_teks="DIADU SATU PER SATU",
                             sapu_dari=_y(0), sapu_ke=_y(1), nyala_awal=[0],
                             nyala_akhir=[0, 1])),
 (16.56, 18.40, "sapu", dict(kal="Lalu jaminan khasiat.",
                             alis_teks="DIADU SATU PER SATU",
                             sapu_dari=_y(1), sapu_ke=_y(2), nyala_awal=[0, 1],
                             nyala_akhir=[0, 1, 2])),
 (18.40, 20.16, "sapu", dict(kal="Lalu testimoni.",
                             alis_teks="DIADU SATU PER SATU",
                             sapu_dari=_y(2), sapu_ke=_y(3), nyala_awal=[0, 1, 2],
                             nyala_akhir=[0, 1, 2, 3])),
 (20.16, 22.24, "adu", dict(kal="Empat baris, satu kalimat iklan.",
                            alis_teks="HASIL PENGADUAN", y_adu=YB,
                            nyala=[0, 1, 2, 3], garis_bawah="Aman, paling efektif")),
 (22.24, 24.40, "adu", dict(kal="Yang menyala, itu pelanggarannya.",
                            alis_teks="HASIL PENGADUAN", y_adu=YB,
                            nyala=[0, 1, 2, 3], dicoret=True)),
 (24.40, 26.08, "hijau", dict(kal="Pernah melihat salah satunya?",
                              alis_teks="SATU PERTANYAAN")),
 (26.08, 28.08, "hijau", dict(kal="Jawab pernah, atau belum.",
                              alis_teks="SATU PERTANYAAN", centang=True,
                              kaki_teks="YANG DIATUR IKLANNYA, BUKAN IZIN EDAR PRODUKNYA · "
                                        "IZIN EDAR DIPERIKSA DI CEKBPOM.POM.GO.ID")),
]


def _adu(kal, alis_teks=None, kaki_teks=KAKI, **kw):
    return A.bingkai(IKLAN, kal, ACUAN, alis_teks=alis_teks,
                     kaki_teks=kaki_teks, **kw)


def bingkai_pada(jenis, kw, bagian=1.0):
    k = dict(kw)
    if jenis == "hijau":
        return A.bidang_hijau(k.pop("kal"), alis_teks=k.pop("alis_teks", None),
                              kaki_teks=k.pop("kaki_teks", None),
                              centang=k.pop("centang", False))
    if jenis == "sapu":
        d0, d1 = k.pop("sapu_dari"), k.pop("sapu_ke")
        awal, akhir = k.pop("nyala_awal", None), k.pop("nyala_akhir")
        y = d0 + (d1 - d0) * bagian
        ny = akhir if bagian >= 1.0 else awal
        return _adu(k.pop("kal"), y_adu=y, nyala=ny, **k)
    return _adu(k.pop("kal"), **k)


def main(lembar=False):
    if lembar:
        from PIL import Image
        kecil = [bingkai_pada(j, kw).resize((216, 384)) for _, _, j, kw in ADEGAN]
        lbr = Image.new("RGB", (216 * 7, 384 * 2), "white")
        for i, im in enumerate(kecil):
            lbr.paste(im, ((i % 7) * 216, (i // 7) * 384))
        lbr.save(SP + "/lembar.png")
        print("lembar:", SP + "/lembar.png", len(kecil), "bingkai")
        return

    a = B.Aliran(KELUAR, audio=AUDIO)
    for t0, t1, j, kw in ADEGAN:
        if j == "sapu":
            n = max(1, int(round((t1 - t0) * B.FPS)))
            for i in range(n):
                a.tulis_bingkai(bingkai_pada(j, kw, i / max(1, n - 1)))
        else:
            a.tulis(bingkai_pada(j, kw), t1 - t0)
    a.tutup()
    print("render:", KELUAR)


if __name__ == "__main__":
    main(lembar=("--lembar" in sys.argv))
