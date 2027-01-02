# -*- coding: utf-8 -*-
"""Reels 27 Januari 2027 — 'Kemasannya rapi. Tanggalnya yang pindah.'

Topik: huruf K terakhir pada Cek KLIK, yaitu KEDALUWARSA, dan kenyataan
bahwa memeriksa izin edar tidak pernah membaca tanggal.

Rujukan primer dibuka pada putaran 2 Januari 2027, bukan dikutip dari
ingatan:
  Badan Pengawas Obat dan Makanan, siaran pers "Hasil Intensifikasi
  Pengawasan Pangan Jelang Natal 2026 dan Tahun Baru 2027",
  Nomor HM.01.1.12.26.319, 21 Desember 2026, pom.go.id. Ditinjau
  2 Januari 2027. Angka yang dipakai, seluruhnya dari siaran pers itu:
    - 1.617 sarana diperiksa; 654 (40%) tidak memenuhi ketentuan
    - 274.332 pieces produk pangan TMK seluruhnya
    - 123.353 pieces (45,0%) kedaluwarsa
    -  76.191 pieces (27,8%) tanpa izin edar (TIE)
  Cek KLIK = Cek Kemasan, Label, Izin edar, Kedaluwarsa; legalitas
  diperiksa di cekbpom.pom.go.id atau aplikasi BPOM Mobile.

Tampilan: modul baru pindah.py, diturunkan dari riset desain HARI INI
(@tech.plugx, pencilan Instagram 36,0x median kreatornya, 316 pengikut,
tanpa wajah, motion graphics vektor). Satu nilai sumbu baru:
C "satu benda berpindah antara dua tempat berlabel, yang dijaga tetap utuh".

Batas adegan DIKUNCI ke waktu per kata ElevenLabs (eleven_v4, voice
EdRjgURk0bYsEI1FMHFI, satu take, 28,88 detik); waktu per katanya disimpan
di kata_27jan.json supaya dapat diperiksa ulang pada putaran lain.

Sumbu G "cepat": 25 adegan, terpendek 0,72 detik, terpanjang 1,60 detik,
rata-rata 1,16 detik, NOL adegan mencapai 2,00 detik.
"""
import os
import sys

sys.path.insert(0, "/home/claude/ig2")
import brand as B
import pindah as P

SP = os.environ.get("SP", "/tmp/r27jan")
AUDIO = SP + "/audio.wav"
KELUAR = os.environ.get(
    "KELUAR", "/home/claude/ig-post/media/15ukma_27jan_bacatanggalnya.mp4")
KAKI = ("SUMBER: BADAN POM, SIARAN PERS HM.01.1.12.26.319, 21 DESEMBER 2026, "
        "POM.GO.ID. DITINJAU 2 JANUARI 2027")

BATAS = [0.00, 1.12, 2.28, 3.28, 4.48, 5.52, 6.56, 8.16, 8.96, 10.56,
         11.28, 12.32, 13.52, 14.64, 15.92, 17.04, 18.48, 19.96, 21.08,
         22.32, 23.36, 24.56, 25.44, 26.56, 27.92, 28.88]

# Keping menyeberang tepat pada kata "kedaluwarsa." (13,52 detik): rel 0 pada
# 3,28 ketika rel muncul, rel 0,5 pada 13,52, rel 1,0 pada 23,36. Vonis petak
# TIDAK dikirim dari sini; petak.py menurunkannya dari posisi ini.
REL_T0, REL_TX, REL_T1 = 3.28, 13.52, 23.36


def _rel(t):
    if t <= REL_T0:
        return 0.0
    if t <= REL_TX:
        return 0.5 * (t - REL_T0) / (REL_TX - REL_T0)
    if t <= REL_T1:
        return 0.5 + 0.5 * (t - REL_TX) / (REL_T1 - REL_TX)
    return 1.0


# Baris kedua di pita kepala, satu per adegan. Tanpa baris ini pita kepala
# hanya memuat satu frasa dan menyisakan ±185 piksel hijau kosong di atas
# kemasan (cacat nomor 6 contact sheet 2 Jan).
ANAK = {0: 'Bagian yang paling mudah dipercaya.', 1: 'Dan itu memang benar.', 2: 'Pemeriksaan izin edar tidak pernah bergerak.', 3: 'Bukan yang Anda tatap.', 4: 'Bukan yang Anda tatap.', 5: 'Satu-satunya yang menyeberang.', 6: 'Intensifikasi pengawasan pangan Badan POM.', 7: 'Periode Natal 2026 dan Tahun Baru 2027.', 8: 'Temuan pada 654 sarana yang tidak memenuhi ketentuan.', 9: 'Temuan pada 654 sarana yang tidak memenuhi ketentuan.', 10: 'Temuan pada 654 sarana yang tidak memenuhi ketentuan.', 11: 'Tebak dulu sebelum angkanya muncul.', 12: 'Kelompok temuan terbesar, satu-satunya di atas 40 persen.', 13: 'Kelompok temuan terbesar, satu-satunya di atas 40 persen.', 14: 'Lebih sedikit daripada yang kedaluwarsa.', 15: 'Lebih sedikit daripada yang kedaluwarsa.', 16: 'Keduanya baris yang berbeda pada label yang sama.', 17: 'Keduanya baris yang berbeda pada label yang sama.', 18: 'Yang satu dicari di situs, yang satu dibaca di label.', 19: 'Cek Kemasan, Label, Izin edar, Kedaluwarsa.', 20: 'Cek Kemasan, Label, Izin edar, Kedaluwarsa.', 21: 'Cek Kemasan, Label, Izin edar, Kedaluwarsa.', 22: 'Obat atau makanan kemasan, mana saja.', 23: 'Bukan setelah paketnya dibuka.', 24: 'Jawab satu kata di kolom komentar.'}


def bingkai(i, t):
    """Satu bingkai. `i` nomor adegan, `t` detik mutlak."""
    img, d = P.halaman()
    P.kemasan(d)                     # tidak punya parameter: selalu sama

    # Rel digambar pada SETIAP adegan, termasuk tiga adegan pembuka.
    # Tata letak pertama hanya menggambarnya sejak adegan 3, dan akibatnya
    # bingkai pembuka menyisakan ±400 piksel hijau kosong di bawah kemasan
    # (cacat nomor 2 contact sheet 2 Jan). Menggambarnya sejak bingkai
    # pertama sekaligus memperlihatkan mekanismenya sebelum ia bergerak.
    P.jejak(d, _rel(t))
    P.petak(d, _rel(t))
    if i == 5:
        P.sorot_baris_tanggal(d)

    if i == 0:
        P.frasa(d, "KEMASANNYA RAPI")
        P.catatan(d, "Yang diperiksa mata, bukan yang menentukan.")
    elif i == 1:
        P.frasa(d, "IZIN EDARNYA TERDAFTAR")
        P.catatan(d, "cekbpom.pom.go.id menjawab: cocok.")
    elif i == 2:
        P.frasa(d, "DAN ITU TIDAK BERUBAH")
        P.catatan(d, "Jawaban itu sama hari ini dan tahun depan.")
    elif i in (3, 4):
        P.frasa(d, "YANG PINDAH SATU BARIS")
        P.catatan(d, "Bukan kemasannya. Bukan izin edarnya.")
    elif i == 5:
        P.frasa(d, "TANGGALNYA")
        P.catatan(d, "Satu baris yang tidak ikut diperiksa.")
    elif i == 6:
        P.frasa(d, "JELANG AKHIR TAHUN")
        P.angka(d, "1.617", "SARANA PANGAN DIPERIKSA BADAN POM")
    elif i == 7:
        P.frasa(d, "BADAN POM MEMERIKSA")
        P.angka(d, "1.617", "SARANA PANGAN DIPERIKSA BADAN POM")
    elif i in (8, 9, 10):
        P.frasa(d, "PRODUK PANGAN BERMASALAH")
        P.angka(d, "274.332", "PIECES TIDAK MEMENUHI KETENTUAN")
    elif i == 11:
        P.frasa(d, "BERAPA YANG KEDALUWARSA")
        P.angka(d, "?", "DARI 274.332 PIECES ITU")
    elif i in (12, 13):
        P.frasa(d, "EMPAT PULUH LIMA PERSEN")
        P.angka(d, "123.353", "PIECES KEDALUWARSA — 45,0 %")
    elif i in (14, 15):
        P.frasa(d, "YANG TANPA IZIN EDAR")
        P.angka(d, "76.191", "PIECES TANPA IZIN EDAR — 27,8 %")
    elif i in (16, 17):
        P.frasa(d, "IZIN EDAR BUKAN TANGGAL")
        P.catatan(d, "Satu jawaban benar tidak menjawab yang lain.")
    elif i == 18:
        P.frasa(d, "DUA PEMERIKSAAN BERBEDA")
        P.catatan(d, "Yang satu dicari di situs. Yang satu dibaca di label.")
    elif i == 19:
        P.frasa(d, "HURUF K YANG TERAKHIR")
        P.klik(d, sorot=None)
    elif i in (20, 21):
        P.frasa(d, "HURUF K YANG TERAKHIR")
        P.klik(d, sorot=3)
    elif i == 22:
        P.frasa(d, "AMBIL SATU KEMASAN")
        P.klik(d, sorot=3)
    elif i == 23:
        P.frasa(d, "BACA TANGGALNYA SEKARANG")
        P.catatan(d, "Lima belas detik untuk satu kemasan.")
    else:
        P.frasa(d, "MASIH BERLAKU ATAU LEWAT?")
        P.keping_jawab(d, "MASIH", "LEWAT")

    P.anak_frasa(d, ANAK[i])
    P.pita_kaki(img, KAKI)
    B.tanda_air(img, warna="#BFD8D0")
    return img


def lembar(path, n=12):
    """Contact sheet: n bingkai tersebar merata, ditambah bingkai penutup."""
    from PIL import Image
    tot = BATAS[-1]
    waktu = [tot * k / (n - 1) for k in range(n - 1)] + [tot - 0.05]
    # Dua adegan yang tidak pernah tertangkap sebaran merata, dan keduanya
    # memakai unsur yang hanya muncul sekali: sorot panel tanggal (adegan 5)
    # dan deretan KLIK sebelum hurufnya disorot (adegan 19).
    waktu = sorted(set(waktu + [5.8, 22.8]))
    kecil = []
    for t in waktu:
        i = max(j for j in range(len(BATAS) - 1) if BATAS[j] <= t)
        kecil.append(bingkai(i, t).resize((270, 480), Image.LANCZOS))
    kol = 4
    bar = (len(kecil) + kol - 1) // kol
    sheet = Image.new("RGB", (270 * kol, 480 * bar), "white")
    for k, im in enumerate(kecil):
        sheet.paste(im, ((k % kol) * 270, (k // kol) * 480))
    sheet.save(path, "JPEG", quality=88)
    print("contact sheet:", path, "waktu:",
          ", ".join(f"{t:.1f}" for t in waktu))


def render():
    al = B.Aliran(KELUAR, audio=AUDIO)
    n = int(round(BATAS[-1] * B.FPS))
    for k in range(n):
        t = k / B.FPS
        i = max(j for j in range(len(BATAS) - 1) if BATAS[j] <= t)
        al.tulis_bingkai(bingkai(i, t))
    al.tutup()
    print("render selesai:", KELUAR)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "lembar":
        lembar(SP + "/lembar.jpg")
    else:
        render()
