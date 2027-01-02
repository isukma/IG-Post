# -*- coding: utf-8 -*-
"""pindah.py — satu benda BERPINDAH antara dua tempat berlabel,
sementara yang dijaga penonton tetap UTUH.

Dibangun 2 Januari 2027, diturunkan dari riset desain hari itu:
@tech.plugx (Instagram, 36,0x median kreatornya, 316 pengikut, tanpa wajah,
motion graphics vektor). Yang dipinjam satu hal, dan ia gerak:

  Gemboknya TIDAK dibongkar. Kuncinya yang berpindah.

Pada materi aslinya, brankas berlabel tetap utuh sepanjang materi, dan yang
bergerak hanya satu keping — kunci — dari satu bangunan berlabel ke bangunan
berlabel lain. Penonton menatap benda yang tidak berubah, dan bahayanya
justru pada keping yang menyeberang di sebelahnya.

Pada materi 27 Januari bendanya sebuah kemasan pangan: kemasannya rapi,
izin edarnya terdaftar, dan keduanya TIDAK berubah satu bingkai pun. Yang
menyeberang hanya satu keping tanggal, dari petak MASIH BERLAKU ke petak
KEDALUWARSA.

DUA HAL DIPAKSA KODE, BUKAN NIAT, karena kalau salah satunya dapat ditembus
maka yang dipinjam hari ini lenyap dan yang tersisa hanya kartu berwarna:

  1. `kemasan()` TIDAK punya satu pun parameter keadaan. Benda yang dijaga
     penonton MUSTAHIL berubah antar-adegan, dan lencana TERDAFTAR selalu
     digambar — ia tidak dapat dicabut, dipadamkan, atau diganti. Itu tepat
     pernyataan materinya: pemeriksaan izin edar tidak pernah bergerak.

  2. `petak()` MENURUNKAN vonis petak dari posisi keping, dan tidak
     menerimanya sebagai argumen. Petak KEDALUWARSA MUSTAHIL menyala
     sebelum kepingnya benar-benar melewati garis batas.

Nomor izin edar digambar sebagai BLOK HITAM, bukan angka, mengikuti
`blok_digit()` pada uji.py: materi ini tidak boleh memuat nomor izin edar
nyata maupun rekaan (Aturan Format butir 6).

`frasa()` MENOLAK lebih dari lima kata, sehingga sumbu E "satu frasa"
dipaksa kode. Teks selalu digambar di KEPALA bingkai, di luar kemasan,
sehingga sumbu D "atas" juga dipaksa kode.

Nol warna di luar Brand Kit.
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand as B

L, T = 1080, 1920

# --- geometri -------------------------------------------------------------
KEMASAN_Y0, KEMASAN_Y1 = 396, 1196          # tepi ke tepi mendatar, 800 tinggi
TUTUP_T = 96                                 # pita tutup kemasan
PETAK_Y0, PETAK_Y1 = 1318, 1536              # rel dua petak
BATAS_X = L // 2                             # garis batas antara dua petak
KEPING_R = 52

ABU_BLOK = "#171714"                         # netral, saturasi nol


def halaman():
    """Bidang HIJAU PENUH. Sumbu F tidak dapat digeser dari luar."""
    img = Image.new("RGB", (L, T), B.HIJAU)
    return img, ImageDraw.Draw(img)


def frasa(d, teks, y=128):
    """Satu frasa di KEPALA bingkai. Menolak lebih dari lima kata."""
    kata = teks.split()
    if len(kata) > 5:
        raise ValueError(
            f"frasa() menolak {len(kata)} kata: {teks!r}. Sumbu E materi ini "
            "'satu frasa', dan batas itu dipaksa kode, bukan niat.")
    fo = B.f(B.JUDUL, 66)
    w = B.ukur(d, teks, fo)[0]
    d.text(((L - w) // 2, y), teks, font=fo, fill=B.PUTIH)


def anak_frasa(d, teks, y=226):
    """Baris kedua kecil di bawah frasa, untuk satuan atau rujukan pendek."""
    fo = B.f(B.TUBUH, 36)
    w = B.ukur(d, teks, fo)[0]
    d.text(((L - w) // 2, y), teks, font=fo, fill="#BFD8D0")


def _blok_digit(d, x, y, n, h=30, lebar=26, jarak=9):
    """Nomor izin edar sebagai BLOK HITAM. Tidak ada angka yang dapat dibaca,
    ditulis ulang, atau ditelusuri orang (Aturan Format butir 6)."""
    for i in range(n):
        xa = x + i * (lebar + jarak)
        d.rounded_rectangle([xa, y, xa + lebar, y + h], 5, fill=B.HITAM)
    return x + n * (lebar + jarak) - jarak


def kemasan(d):
    """Kemasan yang dijaga penonton. TIDAK punya parameter keadaan sama
    sekali: ia digambar sama persis pada setiap bingkai, dan lencana
    TERDAFTAR selalu ada. Kalau ia dapat berubah, yang dipinjam hilang."""
    # badan kemasan, tepi ke tepi mendatar
    d.rectangle([0, KEMASAN_Y0, L, KEMASAN_Y1], fill=B.PUTIH)
    # pita tutup
    d.rectangle([0, KEMASAN_Y0, L, KEMASAN_Y0 + TUTUP_T], fill=ABU_BLOK)
    fo_t = B.f(B.TUBUH_B, 34)
    d.text((64, KEMASAN_Y0 + 30), "KEMASAN PANGAN OLAHAN", font=fo_t,
           fill="#BFD8D0")

    y = KEMASAN_Y0 + TUTUP_T + 62

    # baris nama produk: blok hitam, tanpa merek
    fo_l = B.f(B.TUBUH, 30)
    d.text((64, y), "NAMA PRODUK", font=fo_l, fill=B.ABU)
    d.rounded_rectangle([64, y + 44, 620, y + 92], 8, fill=ABU_BLOK)
    # Kolom kanan: tanpa kolom ini separuh kanan kemasan kosong sepanjang
    # materi (cacat nomor 4 contact sheet 2 Jan). Keduanya blok, bukan teks,
    # sehingga tidak ada merek maupun produsen nyata yang terbaca.
    d.text((700, y), "BERAT BERSIH", font=fo_l, fill=B.ABU)
    d.rounded_rectangle([700, y + 44, 900, y + 92], 8, fill=ABU_BLOK)
    y += 140

    # baris izin edar + lencana TERDAFTAR yang selalu digambar
    d.text((64, y), "NOMOR IZIN EDAR", font=fo_l, fill=B.ABU)
    _blok_digit(d, 64, y + 52, 11)
    # Blok bets berhenti di 786, bukan 900: lencana TERDAFTAR mulai pada
    # 798 dan tata letak pertama membuat keduanya saling menimpa
    # (cacat nomor 7 contact sheet 2 Jan).
    d.text((700, y), "NOMOR BETS", font=fo_l, fill=B.ABU)
    d.rounded_rectangle([700, y + 52, 786, y + 82], 6, fill=ABU_BLOK)
    fo_b = B.f(B.TUBUH_B, 30)
    lab = "TERDAFTAR"
    wb = B.ukur(d, lab, fo_b)[0]
    d.rounded_rectangle([L - 64 - wb - 48, y + 40, L - 64, y + 40 + 58], 12,
                        fill=B.HIJAU)
    d.text((L - 64 - wb - 24, y + 54), lab, font=fo_b, fill=B.PUTIH)
    y += 150

    # Baris tanggal sebagai PANEL KAKI kemasan, bukan baris biasa.
    # Tata letak pertama meninggalkan ±200 piksel putih kosong di bawahnya
    # (cacat nomor 5 contact sheet 2 Jan), dan kekosongan itu jatuh tepat
    # di bawah satu-satunya baris yang dibicarakan materi ini.
    d.line([64, y, L - 64, y], fill="#D7D7D2", width=3)
    pan0 = y + 26
    d.rectangle([0, pan0, L, KEMASAN_Y1], fill="#EFEFEA")
    d.text((64, pan0 + 26), "BAIK DIGUNAKAN SEBELUM", font=fo_l, fill=B.ABU)
    fo_d = B.f(B.MONO, 76)
    d.text((64, pan0 + 70), "— — / — — / — — — —", font=fo_d, fill=B.HITAM)
    return KEMASAN_Y1


def _x_keping(rel):
    """Posisi mendatar keping dari kemajuan 0..1. Satu-satunya sumber
    kebenaran tentang di petak mana keping berada."""
    rel = max(0.0, min(1.0, rel))
    kiri, kanan = 150, L - 150
    return kiri + (kanan - kiri) * rel


def petak(d, rel, label_kiri="MASIH BERLAKU", label_kanan="KEDALUWARSA"):
    """Dua petak berlabel dan satu garis batas.

    Vonis petak DITURUNKAN dari posisi keping dan TIDAK dapat dikirim dari
    luar: petak KEDALUWARSA mustahil menyala sebelum kepingnya melewati
    garis batas. Mengembalikan x keping supaya pemanggil dapat menggambar
    apa pun yang mengikutinya, tanpa dapat memindahkannya.
    """
    x = _x_keping(rel)
    lewat = x > BATAS_X

    # lantai kedua petak
    d.rounded_rectangle([64, PETAK_Y0, BATAS_X - 6, PETAK_Y1], 14,
                        fill="#17473B")
    d.rounded_rectangle([BATAS_X + 6, PETAK_Y0, L - 64, PETAK_Y1], 14,
                        fill=(B.MERAH if lewat else "#17473B"))

    fo = B.f(B.TUBUH_B, 32)
    for lab, xa, xb in ((label_kiri, 64, BATAS_X - 6),
                        (label_kanan, BATAS_X + 6, L - 64)):
        w = B.ukur(d, lab, fo)[0]
        # Label di KEPALA petak, bukan di kakinya: pada tata letak pertama
        # keping menimpanya tepat ketika ia tiba, sehingga petak yang sedang
        # dibuktikan justru tidak terbaca (cacat nomor 1 contact sheet 2 Jan).
        d.text((xa + (xb - xa - w) // 2, PETAK_Y0 + 16), lab, font=fo,
               fill=B.PUTIH)

    # garis batas: tanggal yang tertulis di kemasan
    d.line([BATAS_X, PETAK_Y0 - 42, BATAS_X, PETAK_Y1 + 18], fill=B.PUTIH,
           width=5)
    fo_s = B.f(B.TUBUH_B, 28)
    ws = B.ukur(d, "TANGGAL", fo_s)[0]
    d.text((BATAS_X - ws // 2, PETAK_Y0 - 82), "TANGGAL", font=fo_s,
           fill=B.PUTIH)

    # keping: satu-satunya benda yang berpindah
    yc = PETAK_Y1 - 76
    d.ellipse([x - KEPING_R, yc - KEPING_R, x + KEPING_R, yc + KEPING_R],
              fill=B.PUTIH)
    fo_k = B.f(B.TUBUH_B, 30)
    wk = B.ukur(d, "ISI", fo_k)[0]
    d.text((x - wk // 2, yc - 17), "ISI", font=fo_k, fill=B.HITAM)
    return x, lewat


def jejak(d, rel):
    """Jejak tipis di belakang keping, supaya perpindahannya terbaca pada
    satu bingkai diam dan bukan hanya dalam gerak. DIARSIR, bukan diisi,
    sehingga nol warna baru masuk ke palet."""
    x = _x_keping(rel)
    yc = PETAK_Y1 - 76
    xa = _x_keping(0.0)
    for xi in range(int(xa), int(x) - KEPING_R, 26):
        d.line([xi, yc, xi + 14, yc], fill="#4E9C89", width=6)


def pita_kaki(img, teks):
    """Rujukan primer di kaki bingkai, dua baris utuh atau tidak sama
    sekali (pelajaran cacat nomor 5 contact sheet 1 Januari)."""
    d = ImageDraw.Draw(img)
    d.rectangle([0, T - 132, L, T], fill=B.HITAM)
    fo = B.f(B.TUBUH, 23)
    baris = B.bungkus(d, teks, fo, L - 96)
    if len(baris) > 2:
        raise ValueError(
            f"pita_kaki() hanya memuat dua baris, teks ini {len(baris)}. "
            "Pendekkan teksnya; memotongnya diam-diam adalah cacat nomor 5 "
            "contact sheet 1 Januari.")
    for i, b in enumerate(baris):
        w = B.ukur(d, b, fo)[0]
        d.text(((L - w) // 2, T - 112 + i * 32), b, font=fo, fill="#C9C9C4")


def keping_jawab(d, a, b, y=1602):
    """Dua keping jawaban untuk pertanyaan tertutup (Aturan Format butir 8).
    Selalu digambar berpasangan, sehingga satu keping mustahil berdiri
    tanpa lawannya (pelajaran cacat nomor 6 contact sheet 1 Januari)."""
    fo = B.f(B.TUBUH_B, 38)
    lebar, tinggi, jarak = 380, 92, 40
    x0 = (L - (lebar * 2 + jarak)) // 2
    for i, (teks, warna) in enumerate(((a, B.HIJAU), (b, B.MERAH))):
        xa = x0 + i * (lebar + jarak)
        d.rounded_rectangle([xa, y, xa + lebar, y + tinggi], 16, fill=warna,
                            outline=B.PUTIH, width=3)
        w = B.ukur(d, teks, fo)[0]
        d.text((xa + (lebar - w) // 2, y + 24), teks, font=fo, fill=B.PUTIH)


def angka(d, nilai, satuan, y=1578):
    """Angka besar di pita bawah, dengan satuannya DIGAMBAR SENDIRI di bawahnya.

    Satuan digambar oleh fungsi ini dan bukan dikirim terpisah: pelajaran
    cacat nomor 1 contact sheet 30 Desember, ketika satuan yang dikirim
    kosong meninggalkan separuh panel menganga.
    """
    fo_a = B.f(B.JUDUL, 112)
    w = B.ukur(d, nilai, fo_a)[0]
    d.text(((L - w) // 2, y), nilai, font=fo_a, fill=B.PUTIH)
    fo_s = B.f(B.TUBUH_B, 32)
    baris = B.bungkus(d, satuan, fo_s, L - 160)
    for i, b in enumerate(baris[:2]):
        ws = B.ukur(d, b, fo_s)[0]
        d.text(((L - ws) // 2, y + 126 + i * 38), b, font=fo_s,
               fill="#BFD8D0")


def klik(d, sorot=None, y=1596):
    """Empat huruf Cek KLIK sebagai empat keping berlabel.

    `sorot` adalah INDEKS huruf yang ditegaskan, bukan warnanya, sehingga
    materi tidak dapat menyalakan huruf yang bukan huruf keempat tanpa
    mengubah angkanya di sini.
    """
    huruf = (("K", "KEMASAN"), ("L", "LABEL"), ("I", "IZIN EDAR"),
             ("K", "KEDALUWARSA"))
    lebar, jarak = 228, 16
    x0 = (L - (lebar * 4 + jarak * 3)) // 2
    fo_h = B.f(B.JUDUL, 62)
    fo_l = B.f(B.TUBUH_B, 21)
    for i, (h, lab) in enumerate(huruf):
        xa = x0 + i * (lebar + jarak)
        aktif = (sorot == i)
        d.rounded_rectangle([xa, y, xa + lebar, y + 140], 14,
                            fill=(B.MERAH if aktif else "#17473B"),
                            outline=(B.PUTIH if aktif else "#3E8675"),
                            width=(4 if aktif else 2))
        wh = B.ukur(d, h, fo_h)[0]
        d.text((xa + (lebar - wh) // 2, y + 14), h, font=fo_h, fill=B.PUTIH)
        wl = B.ukur(d, lab, fo_l)[0]
        d.text((xa + (lebar - wl) // 2, y + 96), lab, font=fo_l,
               fill=(B.PUTIH if aktif else "#BFD8D0"))


def catatan(d, teks):
    """Keterangan di pita bawah, DIPUSATKAN di ruang yang benar-benar
    tersedia antara rel dan pita kaki, bukan dipatok angka tangan."""
    fo = B.f(B.TUBUH, 40)
    baris = B.bungkus(d, teks, fo, L - 160)[:2]
    tinggi = len(baris) * 52
    y = PETAK_Y1 + ((T - 132) - PETAK_Y1 - tinggi) // 2
    for i, b in enumerate(baris):
        w = B.ukur(d, b, fo)[0]
        d.text(((L - w) // 2, y + i * 52), b, font=fo, fill="#DCEAE5")


def sorot_baris_tanggal(d):
    """Sorot merah pada panel tanggal kemasan. Hanya menegaskan letaknya;
    ia TIDAK mengubah isi kemasan, yang memang tidak dapat diubah."""
    pan0 = KEMASAN_Y0 + TUTUP_T + 62 + 140 + 150 + 26
    d.rectangle([0, pan0, L - 1, KEMASAN_Y1 - 1], outline=B.MERAH, width=8)
