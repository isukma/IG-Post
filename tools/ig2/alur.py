# -*- coding: utf-8 -*-
"""Modul tampilan DIAGRAM ALUR — @15ukma, dibangun 11 Desember 2026.

Diturunkan dari riset desain 11 Desember 2026 (@arshutechy, 1,5 juta tayangan,
334,6x median kreatornya). Yang diambil: komposisi satu elemen raksasa tepi ke
tepi, teks tempelan di bagian atas bingkai, dan irama potongan yang BERUBAH di
dalam satu materi — cepat di pembuka, satu bidikan panjang tanpa potongan di
tengah tempat instruksinya mendarat, lalu cepat lagi di penutup.

Yang TIDAK diambil: teks, naskah, rekaman, musik, dan warna di luar palet.

Perangkat di sini: jalur vertikal panjang yang digulir, simpul, gerbang yang
dapat dibuka atau ditutup, dan chip berkas lampiran. Seluruh warna dari Brand
Kit Canva kAHZE4nGRXo.

Cacat yang sudah diperbaiki lewat contact sheet 11 Desember 2026:
  1. teks di kanvas gulir terpotong tepi kanan — sekarang dibungkus ke lebar
  2. tanda air bertumpuk dengan simpul yang sedang tergulir — sekarang ada
     pita kaki hitam yang menutup tepi bawah
  3. chip berkas terlalu kecil untuk disebut "tepi ke tepi" — dibesarkan
  4. palang gerbang terbaca seperti dua garis lepas — ditebalkan dan diberi
     tiang di kedua sisi celah
  5. coretan pada chip melintang seperti panah — diganti coretan mendatar
"""
import sys
sys.path.insert(0, "/home/claude/ig2")
from PIL import Image, ImageDraw
import brand as B
from brand import f, JUDUL, MONO, TUBUH_B, W, H, bungkus

LEBAR_JALUR = 26          # tebal garis jalur
X_JALUR = W // 2          # jalur di tengah
PITA_ATAS = 196           # tinggi pita label tetap di atas bingkai
PITA_KAKI = 132           # tinggi pita hitam di bawah, tempat tanda air


# ---------- pita tetap di ATAS dan BAWAH bingkai (sumbu D) ----------

def label_atas(img, teks, warna=B.PUTIH, kecil=None):
    """Pita label tetap di bagian atas. Tidak ikut tergulir."""
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, PITA_ATAS], fill=B.HITAM)
    d.rectangle([0, PITA_ATAS - 6, W, PITA_ATAS], fill=warna)
    font = f(JUDUL, 64)
    while d.textlength(teks, font=font) > W - 128 and font.size > 32:
        font = f(JUDUL, font.size - 3)
    d.text((64, (PITA_ATAS - font.size) // 2 - 16), teks, font=font, fill=warna)
    if kecil:
        fk = f(MONO, 26)
        while d.textlength(kecil, font=fk) > W - 128 and fk.size > 16:
            fk = f(MONO, fk.size - 2)
        d.text((64, PITA_ATAS - 52), kecil, font=fk, fill=B.ABU)
    return img


def pita_kaki(img):
    """Pita hitam di tepi bawah supaya isi yang tergulir tidak terpotong
    setengah dan tidak bertumpuk dengan tanda air."""
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - PITA_KAKI, W, H], fill=B.HITAM)
    d.rectangle([0, H - PITA_KAKI, W, H - PITA_KAKI + 4], fill="#2A2A27")
    return img


def teks_muat(d, x, y, teks, font, warna, lebar, spasi=1.14):
    """Gambar teks yang dibungkus ke lebar. Kembalikan y sesudahnya."""
    lh = int(font.size * spasi)
    for baris in bungkus(d, teks, font, lebar):
        d.text((x, y), baris, font=font, fill=warna)
        y += lh
    return y


# ---------- bentuk dasar ----------

def chip_berkas(d, x, y, lebar, tinggi, nama, warna, catatan=None, coret=False):
    """Chip lampiran berkas. Sudut kanan atas dilipat."""
    lipat = max(44, tinggi // 8)
    d.rounded_rectangle([x, y, x + lebar, y + tinggi], radius=30,
                        fill="#141412", outline=warna, width=8)
    d.polygon([(x + lebar - lipat - 40, y + 36), (x + lebar - 40, y + 36),
               (x + lebar - 40, y + lipat + 36)], fill=warna)

    ukuran = max(52, min(104, tinggi // 5))
    font = f(JUDUL, ukuran)
    while d.textlength(nama, font=font) > lebar - 112 and font.size > 40:
        font = f(JUDUL, font.size - 3)
    tx, ty = x + 56, y + tinggi // 2 - font.size
    d.text((tx, ty), nama, font=font, fill=B.PUTIH)
    if coret:
        lw = d.textlength(nama, font=font)
        cy = ty + int(font.size * 0.62)
        d.rectangle([tx - 10, cy - 7, tx + lw + 10, cy + 7], fill=B.MERAH_T)
    if catatan:
        fk = f(MONO, max(26, ukuran // 3))
        while d.textlength(catatan, font=fk) > lebar - 112 and fk.size > 18:
            fk = f(MONO, fk.size - 2)
        d.text((tx, ty + int(font.size * 1.35)), catatan, font=fk, fill=warna)
    return y + tinggi


def simpul(d, x, y, lebar, tinggi, baris, warna_isi, warna_teks, ukuran=72):
    """Kotak simpul alur. Barisnya ditentukan sendiri, bukan dibungkus otomatis."""
    d.rounded_rectangle([x, y, x + lebar, y + tinggi], radius=24, fill=warna_isi)
    font = f(JUDUL, ukuran)
    while any(d.textlength(b, font=font) > lebar - 88 for b in baris) and font.size > 30:
        font = f(JUDUL, font.size - 3)
    lh = int(font.size * 1.14)
    yy = y + (tinggi - len(baris) * lh) // 2
    for b in baris:
        d.text((x + 44, yy), b, font=font, fill=warna_teks)
        yy += lh
    return y + tinggi


def ruas(d, y1, y2, warna=B.ABU, putus=False):
    if putus:
        yy = y1
        while yy < y2:
            d.rectangle([X_JALUR - LEBAR_JALUR // 2, yy,
                         X_JALUR + LEBAR_JALUR // 2, min(yy + 26, y2)], fill=warna)
            yy += 52
    else:
        d.rectangle([X_JALUR - LEBAR_JALUR // 2, y1,
                     X_JALUR + LEBAR_JALUR // 2, y2], fill=warna)


def mata_panah(d, y, warna=B.ABU, besar=46):
    d.polygon([(X_JALUR - besar, y - besar), (X_JALUR + besar, y - besar),
               (X_JALUR, y)], fill=warna)


def gerbang(d, y, terbuka, lebar_celah=260, tebal=150):
    """Palang melintang tepi ke tepi. Terbuka merah bercelah, tertutup hijau rapat.
    Diberi tiang gelap di kedua sisi celah supaya terbaca sebagai palang."""
    warna = B.MERAH if terbuka else B.HIJAU
    fm = f(MONO, 44)

    def daun(x0, x1):
        d.rectangle([x0, y, x1, y + tebal], fill=warna)
        x = x0 + 22
        while x < x1 - 46:
            d.text((x, y + tebal // 2 - 28), "/", font=fm, fill=B.PUTIH)
            x += 54

    if terbuka:
        kiri = X_JALUR - lebar_celah // 2
        kanan = X_JALUR + lebar_celah // 2
        daun(0, kiri)
        daun(kanan, W)
        # tiang gelap di tepi celah
        d.rectangle([kiri - 16, y - 34, kiri, y + tebal + 34], fill="#2A2A27")
        d.rectangle([kanan, y - 34, kanan + 16, y + tebal + 34], fill="#2A2A27")
    else:
        daun(0, W)
    return y + tebal


# ---------- jalur panjang yang digulir ----------

JALUR_TINGGI = 3900


def bangun_jalur(terbuka=True):
    """Gambar seluruh diagram alur pada satu kanvas tinggi, sekali saja.
    Bingkai dihasilkan dengan memotong jendela 1080x1920 dari kanvas ini,
    jadi pemakaian memori tetap datar."""
    img = Image.new("RGB", (W, JALUR_TINGGI), B.HITAM)
    d = ImageDraw.Draw(img)
    m = 64
    lebar = W - 2 * m

    y = 150
    y = chip_berkas(d, m, y, lebar, 320, "undangan.apk", B.MERAH_T,
                    "lampiran di ruang obrolan")
    ruas(d, y, y + 190)
    mata_panah(d, y + 230)
    y += 250

    y = simpul(d, m, y, lebar, 240, ["Bukan dokumen.", "Pemasang aplikasi."],
               B.MERAH, B.PUTIH, ukuran=70)
    ruas(d, y, y + 190)
    mata_panah(d, y + 230)
    y += 250

    d.text((m, y - 10), "SATU SAKLAR MENENTUKAN", font=f(MONO, 32), fill=B.HIJAU_T)
    y = gerbang(d, y + 58, terbuka)
    y += 46
    d.text((m, y), "Pasang aplikasi tidak dikenal",
           font=f(TUBUH_B, 46), fill=B.PUTIH)
    y += 160

    ruas(d, y, y + 150, putus=True)
    y += 212

    for i, langkah in enumerate(["Setelan", "Aplikasi", "Akses aplikasi khusus",
                                 "Pasang aplikasi tidak dikenal"]):
        akhir = (i == 3)
        y = simpul(d, m, y, lebar, 190, [langkah],
                   B.HIJAU if akhir else "#1B1B18", B.PUTIH, ukuran=64)
        if not akhir:
            ruas(d, y, y + 100)
            mata_panah(d, y + 130)
            y += 150

    y += 86
    y = teks_muat(d, m, y, "Di situ ada daftarnya.", f(JUDUL, 72), B.PUTIH, lebar)
    y += 18
    teks_muat(d, m, y, "Matikan yang tidak Anda kenali.", f(JUDUL, 72),
              B.HIJAU_T, lebar)
    return img


def jendela(jalur, atas, label, warna=B.PUTIH, kecil=None):
    """Potong satu bingkai 1080x1920 dari kanvas tinggi, pasang pita atas dan kaki."""
    atas = max(0, min(int(atas), JALUR_TINGGI - H))
    bingkai = jalur.crop((0, atas, W, atas + H)).copy()
    label_atas(bingkai, label, warna, kecil)
    pita_kaki(bingkai)
    return B.tanda_air(bingkai)


# ---------- kartu potongan cepat (pembuka dan penutup) ----------

def kartu_chip(nama, catatan, warna, label, kecil=None, coret=False):
    """Satu chip berkas raksasa, hampir setinggi layar."""
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    m = 64
    atas = PITA_ATAS + 170
    tinggi = H - atas - 330
    chip_berkas(d, m, atas, W - 2 * m, tinggi, nama, warna, catatan, coret=coret)
    label_atas(img, label, warna, kecil)
    pita_kaki(img)
    return B.tanda_air(img)


def kartu_gerbang(terbuka, label, baris, warna_teks):
    """Palang melintang tepi ke tepi, teks besar di bawahnya."""
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    gerbang(d, 740, terbuka)
    font = f(JUDUL, 90)
    yy = 1100
    for b in baris:
        while d.textlength(b, font=font) > W - 128 and font.size > 44:
            font = f(JUDUL, font.size - 3)
    for b in baris:
        d.text((64, yy), b, font=font, fill=warna_teks)
        yy += int(font.size * 1.16)
    label_atas(img, label, B.MERAH_T if terbuka else B.HIJAU_T)
    pita_kaki(img)
    return B.tanda_air(img)


def kartu_tanya(baris, kecil, label):
    img = B.kanvas(B.HITAM)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 100)
    for b in baris:
        while d.textlength(b, font=font) > W - 128 and font.size > 48:
            font = f(JUDUL, font.size - 3)
    yy = 900
    for b in baris:
        d.text((64, yy), b, font=font, fill=B.PUTIH)
        yy += int(font.size * 1.16)
    teks_muat(d, 64, yy + 54, kecil, f(JUDUL, 62), B.HIJAU_T, W - 128)
    label_atas(img, label, B.HIJAU_T)
    pita_kaki(img)
    return B.tanda_air(img)
