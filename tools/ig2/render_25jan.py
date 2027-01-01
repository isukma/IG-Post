# -*- coding: utf-8 -*-
"""Reels 25 Januari 2027 — 'Baris teratas itu dibeli.'

Topik: hasil telusur berbayar di atas alamat resmi, dan cara membedakannya.
Rujukan primer dibuka pada putaran 1 Januari 2027, bukan dikutip dari ingatan:
  - Google, "Google rolls out new Sponsored results label in Search",
    blog.google, 13 Oktober 2025 -- iklan teks pada halaman hasil
    dikelompokkan di bawah satu label "Sponsored results", labelnya tetap
    terlihat saat digulir supaya "clear which results are sponsored", dan ada
    kendali "Hide sponsored results". Ditinjau 1 Januari 2027.
  - Badan POM, "Kunjungi cekbpom.pom.go.id Untuk Melihat Produk Teregistrasi
    oleh Badan POM", pom.go.id -- alamat subsite produk teregistrasi adalah
    cekbpom.pom.go.id. Ditinjau 1 Januari 2027.

Tampilan: modul baru geser.py, diturunkan dari riset desain HARI INI
(@dummyvsuniverse, pencilan TikTok 52,8x median kreatornya, tanpa wajah).
Satu nilai sumbu baru: C "tangan tak terlihat yang menggeser masukan penonton".

Batas adegan DIKUNCI ke waktu per kata ElevenLabs (eleven_v4, voice
EdRjgURk0bYsEI1FMHFI, satu take, 27,92 detik). Ketujuh batas di bawah
diambil dari awal sebuah kata pada keluaran itu:
  4,64 "Baris" | 7,80 "iklan" | 11,72 "bukan" | 15,28 "Pemeriksa"
  18,96 "titik" | 23,12 "teratas."

Sumbu G "lambat": tujuh adegan, terpendek 3,16 detik, rata-rata 4,00 detik,
NOL adegan di bawah 3 detik. Perubahan DI DALAM adegan dikerjakan sebagai
penyingkapan bertahap, bukan potongan (pelajaran cacat nomor 6 contact sheet
25 Desember).
"""
import sys, os, math
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
import geser as G

SP = os.environ.get("SP", "/tmp/r25jan")
AUDIO = SP + "/audio.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_25jan_baristeratasdibeli.mp4"
KAKI = ("SUMBER: GOOGLE, SPONSORED RESULTS LABEL IN SEARCH, 13 OKT 2025 | "
        "BADAN POM, POM.GO.ID. DITINJAU 1 JAN 2027")
KETIKAN = "cek izin edar bpom"

BATAS = [0.00, 4.64, 7.80, 11.72, 15.28, 18.96, 23.12, 28.00]
ALAMAT_PENUH = len("cekbpom.pom" + ".go.id")
KARTU_Y = G._slot_y(0) + 40
RANGKA1 = KARTU_Y + G.SLOT_TINGGI + 60 + G.SLOT_JARAK
RANGKA2 = RANGKA1 + G.SLOT_TINGGI + G.SLOT_JARAK


def bingkai(adegan, t):
    """Satu bingkai. `t` adalah kemajuan 0..1 di dalam adegan."""
    img, d = G.halaman()
    B.alis(d, "HALAMAN HASIL TELUSUR", warna=G.ABU_BLOK, y=150)
    G.kotak_telusur(d, KETIKAN, karet=(adegan == 0))

    if adegan == 0:
        # Yang dilihat penonton di layarnya sendiri: teratas berlabel.
        # Barisnya DIGULIRKAN MASUK, supaya adegan 4,64 detik ini tidak
        # terbaca sebagai bingkai yang macet (pelajaran cacat nomor 6
        # contact sheet 25 Desember).
        dy = int(round(200 * (1.0 - min(1.0, t / 0.45))))
        G.baris_iklan(d, G._slot_y(0, dy))
        G.baris_resmi(d, G._slot_y(1, dy))
        G.rangka(d, G._slot_y(2, dy))
        G.titik_ketuk(d)
        G.frasa(d, "YANG TERATAS BERLABEL BERSPONSOR", y=1330)
        G.langkah(d, None)

    elif adegan == 1:
        # Pemutaran ulang yang DIBERI LABEL, bukan kekeliruan render.
        tum = G.Tumpukan(0.06 * min(1.0, t / 0.5))
        y_iklan, y_resmi = tum.gambar(d)
        G.rangka(d, G._slot_y(2))
        G.titik_ketuk(d)
        G.anotasi(d, G.W - G.M - 330, 446, "SEBELUM DIBELI",
                  G.W - G.M - 140, G._slot_y(0) + 6, warna=G.ABU_BLOK)
        G.frasa(d, "BARIS INI BISA DIBELI", y=1330)
        G.langkah(d, None)

    elif adegan == 2:
        # Lapisan yang BERTINDAK: urutan diturunkan dari cengkeraman.
        c = 0.06 + (1.0 - 0.06) * min(1.0, t / 0.72)
        tum = G.Tumpukan(min(1.0, c))
        tum.gambar(d)
        G.rangka(d, G._slot_y(2))
        G.titik_ketuk(d)
        G.frasa(d, "LABELNYA, BUKAN URUTANNYA", y=1330)
        G.langkah(d, 0)

    elif adegan == 3:
        tum = G.Tumpukan(1.0)
        y_iklan, y_resmi = tum.gambar(d)
        G.rangka(d, G._slot_y(2))
        G.titik_ketuk(d)
        if t > 0.25:
            G.anotasi(d, G.M + 300, 446, "INI PEMBEDANYA",
                      G.M + 150, y_iklan + 30)
        G.frasa(d, "YANG MEMASTIKAN ALAMATNYA", y=1330)
        G.langkah(d, 0)

    elif adegan == 4:
        # Alamat resmi disingkap huruf demi huruf.
        n = int(round(ALAMAT_PENUH * min(1.0, t / 0.80)))
        G.baris_resmi(d, KARTU_Y, besar=True, n_huruf=n)
        G.rangka(d, RANGKA1)
        G.rangka(d, RANGKA2)
        G.frasa(d, "ALAMAT RESMINYA", y=1330)
        G.langkah(d, 1)

    elif adegan == 5:
        # Garis bawah DITARIK, bukan muncul sekaligus: penyingkapan bertahap
        # supaya adegan panjang tidak terbaca sebagai bingkai yang macet.
        G.baris_resmi(d, KARTU_Y, sorot_akhiran=True, besar=True,
                      maju_sorot=min(1.0, max(0.0, (t - 0.15) / 0.55)))
        G.rangka(d, RANGKA1)
        G.rangka(d, RANGKA2)
        G.frasa(d, "AKHIRANNYA GO TITIK ID", y=1330)
        G.langkah(d, 1)

    else:
        # Penyingkapan bertahap tiga tahap: jari turun, lalu pertanyaan.
        tum = G.Tumpukan(1.0)
        y_iklan, y_resmi = tum.gambar(d)
        G.rangka(d, G._slot_y(2))
        if t < 0.33:
            G.titik_ketuk(d)
        else:
            maju = min(1.0, (t - 0.33) / 0.22)
            y0 = G._slot_y(0) + G.SLOT_TINGGI // 2
            y1 = y_resmi + G.SLOT_TINGGI // 2
            G.titik_ketuk_turun(d, int(y0 + (y1 - y0) * maju))
        if t > 0.62:
            G.frasa(d, "ADA BERSPONSOR DI BARIS TERATAS?", y=1268)
            G.keping(d, 1430, "ADA", "TIDAK")
        else:
            G.frasa(d, "KETUK YANG INI", y=1330)
        G.langkah(d, 2)

    G.pita_kaki(d, KAKI)
    return img


def lembar(path):
    """Contact sheet: satu bingkai wakil per adegan, plus tengah tiap
    adegan bertahap. Diperiksa SEBELUM render akhir (Aturan Format butir 11)."""
    from PIL import Image
    titik = [(0, 0.5), (1, 0.2), (1, 0.9), (2, 0.35), (2, 1.0), (3, 0.1),
             (3, 0.8), (4, 0.4), (4, 1.0), (5, 0.2), (5, 0.9), (6, 0.1),
             (6, 0.5), (6, 0.95)]
    kol, baris = 5, 3
    kecil = (B.W // 5, B.H // 5)
    sheet = Image.new("RGB", (kecil[0] * kol, kecil[1] * baris), "#444444")
    for i, (a, t) in enumerate(titik):
        im = bingkai(a, t).resize(kecil)
        sheet.paste(im, ((i % kol) * kecil[0], (i // kol) * kecil[1]))
    sheet.save(path)
    return path


def render():
    al = B.Aliran(KELUAR, audio=AUDIO)
    for i in range(len(BATAS) - 1):
        mulai, selesai = BATAS[i], BATAS[i + 1]
        n = int(round((selesai - mulai) * B.FPS))
        bertahap = True   # ketujuh adegan bertahap sejak cacat nomor 8
        if bertahap:
            for k in range(n):
                al.tulis_bingkai(bingkai(i, k / max(1, n - 1)))
        else:
            al.tulis(bingkai(i, 0.5), selesai - mulai)
    al.tutup()
    B.periksa(KELUAR)
    return KELUAR


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "lembar":
        print(lembar(SP + "/contact.png"))
    else:
        print(render())
