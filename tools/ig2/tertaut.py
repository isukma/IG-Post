# -*- coding: utf-8 -*-
"""tertaut.py — dibangun 2 Januari 2027 untuk materi MANUAL 2 Januari 2027.

Perangkat tampilan "belah dua vertikal yang merapat", rangka jahitan dipinjam
dari banding.py (12 Des 2026), tetapi KEDUA PANELNYA BARU: panel kiri memegang
daftar perangkat tertaut, panel kanan memegang daftar yang benar-benar dikenali
penonton, dan hasil pencocokan dikunci di jahitan di tengah.

Mengapa bentuk ini dan bukan yang lain: materi hari ini memang pekerjaan
MENGADU DUA DAFTAR — yang ada di layar melawan yang ada di ingatan penonton —
dan baris yang tidak punya pasangan di seberangnya adalah seluruh isi materinya.

PENGAMAN YANG DIPAKSA KODE, bukan niat:

- `panel_kenali()` MENURUNKAN jumlah centang dari argumen `cocok` yang sama
  dengan yang dipakai `jahitan()`, sehingga lencana vonis di jahitan MUSTAHIL
  menyatakan "cocok" sementara panel kanan masih kosong. Kalau vonis dapat
  dikirim terpisah dari pencocokannya, yang dipinjam dari bentuk ini lenyap
  dan yang tersisa hanya dua kartu berwarna.
- `baris_perangkat()` TIDAK punya parameter nama: setiap nama perangkat selalu
  digambar sebagai BLOK HITAM, mengikuti `blok_digit()` pada uji.py, sehingga
  tidak ada nama perangkat rekaan yang dapat dikira nyata (Aturan Format
  butir 6), dan yang diajarkan memang bahwa penonton membaca nama di layarnya
  SENDIRI, bukan nama yang kita karang.
- `daftar_pendek()` MENOLAK lebih dari empat baris, sehingga sumbu E
  "daftar pendek" dipaksa kode.
- `pita_kaki()` MENOLAK teks yang tidak muat dua baris utuh, sehingga rujukan
  tidak dapat terpotong diam-diam (pelajaran cacat nomor 5 contact sheet
  1 Januari).

Warna dominan hijau penuh, di dalam palet Brand Kit: HIJAU #1E6350.
Tanpa logo, merek, tangkapan layar pihak ketiga, nama orang, nomor rekening,
maupun nomor telepon.
"""
from PIL import ImageDraw
import brand as B
from brand import f, JUDUL, TUBUH_B, MONO, bungkus

W, H = B.W, B.H

BIDANG = B.HIJAU
BIDANG_GELAP = "#164C3D"
SEAM = "#0F3A2F"
KARTU_BG = "#F2F2EE"
ABU_BAR = "#D2D2CC"
ABU_TEPI = "#DCDCD6"
ABU_LABEL = "#6E6E6A"

MAR = 84
GAP = 8
PW = (W - 2 * MAR - GAP) // 2          # 480
PY, PH = 500, 940
KIRI_X = MAR
KANAN_X = MAR + PW + GAP
FOOT = 132

SLOT = 200                              # tinggi satu baris daftar
SLOT_Y0 = PY + 134                      # baris pertama


# ----------------------------------------------------------------- papan

def papan(label_atas=None):
    img = B.kanvas(BIDANG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 96], fill=BIDANG_GELAP)
    if label_atas:
        d.text((MAR, 32), label_atas, font=f(MONO, 30), fill="#9FD8C4")
    return img


def pita_kaki(img, teks=None):
    """Pita gelap di kaki. MENOLAK teks yang tidak muat dua baris utuh."""
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - FOOT, W, H], fill=B.HITAM)
    d.rectangle([0, H - FOOT, 12, H], fill=B.MERAH)
    if teks:
        font = f(MONO, 23)
        baris = bungkus(d, teks, font, W - 2 * MAR - 190)
        if len(baris) > 2:
            raise ValueError(
                "pita_kaki: teks butuh %d baris, hanya muat 2. Pendekkan: %r"
                % (len(baris), teks))
        y = H - FOOT + (30 if len(baris) > 1 else 46)
        for b in baris:
            d.text((MAR, y), b, font=font, fill="#CFE8DC")
            y += 34
    d.text((W - 178, H - 54), "@15ukma", font=f(MONO, 26), fill="#8FC4B2")
    return img


def teks_muat(d, x, y, teks, path, ukuran, warna, lebar, spasi=1.14,
              align="left"):
    while ukuran > 20:
        font = f(path, ukuran)
        baris = bungkus(d, teks, font, lebar)
        if all(d.textlength(b, font=font) <= lebar for b in baris):
            break
        ukuran -= 4
    font = f(path, ukuran)
    lh = int(ukuran * spasi)
    for baris in bungkus(d, teks, font, lebar):
        bx = x + (lebar - d.textlength(baris, font=font)) / 2 \
            if align == "center" else x
        d.text((bx, y), baris, font=font, fill=warna)
        y += lh
    return y


def _kartu(d, x, y, w, h, bg=KARTU_BG, tepi=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, fill=bg)
    if tepi:
        d.rounded_rectangle([x, y, x + w, y + h], radius=24,
                            outline=tepi, width=6)


def daftar_pendek(n):
    """Jumlah baris daftar. MENOLAK lebih dari empat: sumbu E dipaksa kode."""
    if n > 4:
        raise ValueError("daftar_pendek: %d baris, sumbu E 'daftar pendek' "
                         "maksimal 4" % n)
    return n


# --------------------------------------------------------- panel kiri

def baris_perangkat(d, x, y, lebar, sorot=False, coret=False):
    """Satu baris perangkat tertaut.

    TIDAK punya parameter nama: nama perangkat SELALU blok hitam, sehingga
    tidak ada nama rekaan yang dapat dikira nyata, dan yang diajarkan adalah
    bahwa penonton membaca nama di layarnya sendiri.
    """
    if sorot:
        d.rounded_rectangle([x - 14, y - 20, x + lebar + 14, y + 124],
                            radius=16, outline=B.MERAH, width=6)
    # blok hitam = nama perangkat
    d.rounded_rectangle([x, y, x + int(lebar * 0.74), y + 50],
                        radius=8, fill=B.HITAM)
    # baris keterangan, abu
    d.rounded_rectangle([x, y + 76, x + int(lebar * 0.52), y + 102],
                        radius=13, fill=ABU_BAR)
    if coret:
        d.line([(x - 6, y + 25), (x + int(lebar * 0.74) + 6, y + 25)],
               fill=B.MERAH, width=8)


def panel_tertaut(d, x, n=4, sorot=None, coret=None):
    """Panel kiri: daftar perangkat tertaut, n baris."""
    n = daftar_pendek(n)
    _kartu(d, x, PY, PW, PH)
    d.text((x + 32, PY + 34), "PERANGKAT TERTAUT", font=f(MONO, 24),
           fill=ABU_LABEL)
    d.rounded_rectangle([x + 32, PY + 78, x + PW - 32, PY + 82],
                        radius=2, fill=ABU_TEPI)
    for i in range(n):
        baris_perangkat(d, x + 32, SLOT_Y0 + i * SLOT, PW - 64,
                        sorot=(sorot == i), coret=(coret == i))


# --------------------------------------------------------- panel kanan

def _centang(d, cx, cy, warna, tumbuh=1.0):
    """Centang digambar d.line, bukan diketik (pelajaran glif kotak kosong).
    tumbuh 0..1 menggambarnya sebagian, supaya ia TUMBUH di dalam adegan dan
    bukan muncul utuh pada potongan (pelajaran cacat nomor 8, 1 Jan)."""
    t = max(0.0, min(1.0, tumbuh))
    titik = [(cx - 16, cy + 1), (cx - 4, cy + 15), (cx + 18, cy - 15)]
    if t >= 1.0:
        d.line(titik, fill=warna, width=8, joint="curve")
        return
    if t <= 0.0:
        return
    # panjang dua ruas
    import math
    ruas = [(titik[0], titik[1]), (titik[1], titik[2])]
    pjg = [math.dist(a, b) for a, b in ruas]
    sisa = t * sum(pjg)
    jalur = [titik[0]]
    for (a, b), L in zip(ruas, pjg):
        if sisa <= 0:
            break
        k = min(1.0, sisa / L)
        jalur.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
        sisa -= L
    if len(jalur) > 1:
        d.line(jalur, fill=warna, width=8, joint="curve")


def panel_kenali(d, x, n=4, cocok=0, isi=True, tumbuh=1.0):
    """Panel kanan: daftar yang benar-benar dikenali penonton.

    Jumlah centang DITURUNKAN dari `cocok`, argumen yang sama yang dipakai
    `jahitan()` untuk memutuskan vonisnya. Keduanya karena itu mustahil
    berselisih.
    """
    n = daftar_pendek(n)
    if not isi:
        _kartu(d, x, PY, PW, PH, bg=BIDANG_GELAP, tepi="#2E6B59")
        d.text((x + 32, PY + 34), "BELUM DICOCOKKAN", font=f(MONO, 24),
               fill="#8FC4B2")
        teks_muat(d, x + 32, PY + 350, "Daftar ini\nada di\nkepala\nAnda.",
                  JUDUL, 52, "#8FC4B2", PW - 64)
        return
    _kartu(d, x, PY, PW, PH)
    d.text((x + 32, PY + 34), "YANG ANDA KENALI", font=f(MONO, 24),
           fill="#2E6B59")
    d.rounded_rectangle([x + 32, PY + 78, x + PW - 32, PY + 82],
                        radius=2, fill=ABU_TEPI)
    for i in range(n):
        y = SLOT_Y0 + i * SLOT
        kotak = [x + 32, y, x + 92, y + 60]
        if i < cocok:
            d.rounded_rectangle(kotak, radius=12, fill=B.HIJAU)
            _centang(d, x + 62, y + 30, B.PUTIH,
                     tumbuh=tumbuh if i == cocok - 1 else 1.0)
        else:
            d.rounded_rectangle(kotak, radius=12, outline=ABU_BAR, width=5)
        d.rounded_rectangle([x + 114, y + 16, x + PW - 40, y + 46],
                            radius=15, fill=ABU_BAR if i < cocok else ABU_TEPI)


def plakat(d, x0, x1, label, angka):
    """Plakat hitungan di bawah sebuah panel. Angkanya SELALU diturunkan
    pemanggilnya dari n atau cocok, tidak pernah dikirim sebagai angka
    lepas, sehingga ia mustahil mengklaim lebih daripada yang digambar."""
    y0 = PY + PH + 30
    d.rounded_rectangle([x0, y0, x1, y0 + 104], radius=20,
                        fill=BIDANG_GELAP, outline="#2E6B59", width=4)
    d.text((x0 + 26, y0 + 20), label, font=f(MONO, 24), fill="#8FC4B2")
    d.text((x0 + 26, y0 + 50), str(angka), font=f(JUDUL, 44), fill=B.PUTIH)


# ------------------------------------------------------------- jahitan

def jahitan(d, geser, cocok=0, n=4, vonis=False):
    """Garis jahitan. Lencana hanya muncul ketika `vonis` diminta DAN
    pencocokannya memang sudah tuntas atau memang gagal."""
    cx = MAR + PW + GAP // 2
    if geser > 2:
        d.rectangle([cx - geser, PY, cx + geser, PY + PH], fill=SEAM)
        return
    d.rectangle([cx - 5, PY, cx + 5, PY + PH], fill=SEAM)
    if not vonis:
        return
    d.rectangle([cx - 5, PY + PH, cx + 5, PY + PH + 66], fill=SEAM)
    cy = PY + PH + 112
    if cocok >= n:
        d.rounded_rectangle([cx - 54, cy - 54, cx + 54, cy + 54],
                            radius=28, fill=B.HIJAU_T)
        _centang(d, cx, cy, B.HITAM)
    else:
        d.rounded_rectangle([cx - 54, cy - 54, cx + 54, cy + 54],
                            radius=28, fill=B.MERAH_T)
        d.line([(cx - 20, cy - 20), (cx + 20, cy + 20)], fill=B.PUTIH, width=9)
        d.line([(cx + 20, cy - 20), (cx - 20, cy + 20)], fill=B.PUTIH, width=9)


# ------------------------------------------------------------- bingkai

def bingkai(label_atas, geser=0, n=4, cocok=0, kanan_isi=True, vonis=False,
            sorot=None, coret=None, judul=None, judul_warna=None, kaki=None,
            tumbuh=1.0):
    """Satu bingkai belah dua. geser = jarak kedua panel dari jahitan."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    panel_tertaut(d, KIRI_X - geser, n=n, sorot=sorot, coret=coret)
    panel_kenali(d, KANAN_X + geser, n=n, cocok=cocok, isi=kanan_isi,
                 tumbuh=tumbuh)
    if geser <= 2:
        # plakat sengaja menyisakan jahitan di tengah bebas untuk lencana
        plakat(d, KIRI_X, KIRI_X + 330, "TERTAUT", n)
        if kanan_isi:
            plakat(d, KANAN_X + PW - 330, KANAN_X + PW, "DIKENALI", cocok)
    jahitan(d, geser, cocok=cocok, n=n, vonis=vonis)
    if judul:
        teks_muat(d, MAR, 152, judul, JUDUL, 72,
                  judul_warna or B.PUTIH, W - 2 * MAR)
    return pita_kaki(img, kaki)


def penuh(judul, aksen=None, bawah=None, kaki=None, label_atas=None):
    """Bidang hijau penuh tanpa panel, untuk pernyataan yang menimpa tengah."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    y = teks_muat(d, MAR, 700, judul, JUDUL, 88, B.PUTIH, W - 2 * MAR)
    if aksen:
        y = teks_muat(d, MAR, y + 26, aksen, JUDUL, 88, "#9FE8CE", W - 2 * MAR)
    if bawah:
        teks_muat(d, MAR, y + 54, bawah, TUBUH_B, 46, "#CFE8DC", W - 2 * MAR)
    return pita_kaki(img, kaki)


def langkah(judul, baris, kaki=None, label_atas=None):
    """Daftar pendek langkah pada bidang hijau. baris: (label, isi)."""
    daftar_pendek(len(baris))
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    teks_muat(d, MAR, 300, judul, JUDUL, 76, B.PUTIH, W - 2 * MAR)
    y = 560
    for label, isi in baris:
        _kartu(d, MAR, y, W - 2 * MAR, 300, bg=BIDANG_GELAP, tepi="#2E6B59")
        fp = f(MONO, 28)
        tw = d.textlength(label, font=fp)
        d.rounded_rectangle([MAR + 32, y + 30, MAR + 32 + tw + 44, y + 84],
                            radius=27, fill=B.MERAH)
        d.text((MAR + 54, y + 42), label, font=fp, fill=B.PUTIH)
        teks_muat(d, MAR + 32, y + 130, isi, JUDUL, 50, "#E4F3EC",
                  W - 2 * MAR - 64)
        y += 344
    return pita_kaki(img, kaki)


def tanya(judul, chips, bawah=None, kaki=None, label_atas=None):
    """Pertanyaan penutup: satu kalimat besar, keping jawaban di bawahnya."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    y = teks_muat(d, MAR, 640, judul, JUDUL, 88, B.PUTIH, W - 2 * MAR)
    y += 96
    x = MAR
    for label, warna in chips:
        fp = f(MONO, 34)
        tw = d.textlength(label, font=fp)
        if x + tw + 60 > W - MAR:
            x = MAR
            y += 104
        d.rounded_rectangle([x, y, x + tw + 68, y + 96], radius=48, fill=warna)
        d.text((x + 34, y + 28), label, font=fp, fill=B.PUTIH)
        x += tw + 68 + 24
    if bawah:
        teks_muat(d, MAR, y + 150, bawah, TUBUH_B, 46, "#CFE8DC", W - 2 * MAR)
    return pita_kaki(img, kaki)
