# -*- coding: utf-8 -*-
"""banding.py — dibangun 12 Desember 2026.

Perangkat tampilan "belah dua vertikal yang merapat": dua panel berdampingan
yang masuk dari kedua tepi lalu bertemu di sebuah jahitan di tengah, dan di
jahitan itulah hasil pencocokan dikunci.

Diturunkan dari riset desain 12 Desember 2026:
- dari @cryptocybergirl (pencilan tertinggi, 354,4x): grafik pemusatan, yaitu
  beberapa keping yang terpisah ditarik menjadi satu gambaran utuh. Yang
  diambil hanya komposisinya, bukan teks, naskah, rekaman, maupun warnanya.
- dari @aiminister.in (14,5 juta tayangan, tanpa wajah): cara hasil akhir
  diperlihatkan, yaitu bagan yang sama ditunjukkan dua kali, dalam keadaan
  rusak lebih dulu lalu dalam keadaan benar sebagai buktinya.

Warna dominan hijau penuh, di dalam palet Brand Kit: HIJAU #1E6350.
Tidak ada logo, merek, tangkapan layar pihak ketiga, maupun nomor izin edar
yang nyata di dalam modul ini.
"""
from PIL import ImageDraw
import brand as B
from brand import f, JUDUL, TUBUH_B, MONO, bungkus, blok

W, H = B.W, B.H

# Hijau penuh sebagai bidang, dengan dua turunan gelap untuk kedalaman.
BIDANG = B.HIJAU
BIDANG_GELAP = "#164C3D"
SEAM = "#0F3A2F"

MAR = 56
GAP = 8
PW = (W - 2 * MAR - GAP) // 2          # 480
PY, PH = 560, 820
KIRI_X = MAR
KANAN_X = MAR + PW + GAP
FOOT = 132


def papan(label_atas=None):
    """Bidang hijau dengan pita label tetap di atas dan pita kaki di bawah."""
    img = B.kanvas(BIDANG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 96], fill=BIDANG_GELAP)
    if label_atas:
        d.text((MAR, 32), label_atas, font=f(MONO, 30), fill="#9FD8C4")
    return img


def pita_kaki(img, teks=None):
    """Pita gelap di tepi bawah supaya tanda air tidak bertumpuk dengan isi."""
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - FOOT, W, H], fill=B.HITAM)
    d.rectangle([0, H - FOOT, 12, H], fill=B.MERAH)
    if teks:
        font = f(MONO, 23)
        baris = bungkus(d, teks, font, W - 2 * MAR - 190)
        if len(baris) > 2:
            baris = baris[:2]
        y = H - FOOT + (30 if len(baris) > 1 else 46)
        for b in baris:
            d.text((MAR, y), b, font=font, fill="#9A9A96")
            y += 30
    d.text((W - 184, H - 48), "@15ukma", font=f(MONO, 24), fill="#7A7A76")
    return img


def teks_muat(d, x, y, teks, path, ukuran, warna, lebar, spasi=1.14, align="left"):
    """Gambar teks yang dijamin muat: ukuran diturunkan sampai cukup lebar."""
    while ukuran > 20:
        font = f(path, ukuran)
        baris = bungkus(d, teks, font, lebar)
        if all(d.textlength(b, font=font) <= lebar for b in baris):
            break
        ukuran -= 4
    font = f(path, ukuran)
    lh = int(ukuran * spasi)
    for baris in bungkus(d, teks, font, lebar):
        bx = x + (lebar - d.textlength(baris, font=font)) / 2 if align == "center" else x
        d.text((bx, y), baris, font=font, fill=warna)
        y += lh
    return y


def _kartu(d, x, y, w, h, bg=B.PUTIH, tepi=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, fill=bg)
    if tepi:
        d.rounded_rectangle([x, y, x + w, y + h], radius=24, outline=tepi, width=6)


def panel_label(d, x, sorot=False, kabur=False):
    """Panel kiri: label kemasan digambar sendiri, generik."""
    _kartu(d, x, PY, PW, PH, bg="#F2F2EE" if not kabur else "#C9CFC9")
    d.text((x + 32, PY + 30), "LABEL KEMASAN", font=f(MONO, 24), fill="#6E6E6A")
    yy = PY + 86
    d.rounded_rectangle([x + 32, yy, x + PW - 32, yy + 150], radius=14, fill="#DCDCD6")
    yy += 182
    for lb in (300, 380, 240):
        d.rounded_rectangle([x + 32, yy, x + 32 + lb, yy + 20], radius=10, fill="#D2D2CC")
        yy += 48
    yy += 26
    if sorot:
        d.rounded_rectangle([x + 20, yy - 20, x + PW - 20, yy + 132], radius=16,
                            outline=B.MERAH, width=6)
    d.text((x + 32, yy), "NOMOR IZIN EDAR", font=f(MONO, 24), fill=B.MERAH)
    d.text((x + 32, yy + 44), "• • •  • • • • •", font=f(MONO, 46), fill="#1A1A18")
    yy += 160
    for lb in (340, 220):
        d.rounded_rectangle([x + 32, yy, x + 32 + lb, yy + 20], radius=10, fill="#D2D2CC")
        yy += 48


def panel_catatan(d, x, isi=True, status=None):
    """Panel kanan: kartu catatan resmi digambar sendiri, daftar pendek 4 baris."""
    _kartu(d, x, PY, PW, PH, bg="#F2F2EE" if isi else BIDANG_GELAP,
           tepi=None if isi else "#2E6B59")
    if not isi:
        d.text((x + 32, PY + 30), "BELUM DICEK", font=f(MONO, 24), fill="#8FC4B2")
        teks_muat(d, x + 32, PY + 330, "Kolom pencarian\nmasih kosong.",
                  JUDUL, 44, "#8FC4B2", PW - 64)
        return
    d.text((x + 32, PY + 30), "DATA RESMI", font=f(MONO, 24), fill="#2E6B59")
    yy = PY + 86
    for nama in ("Nama produk", "Pendaftar", "Nomor izin edar", "Status"):
        d.text((x + 32, yy), nama, font=f(MONO, 22), fill="#6E6E6A")
        if nama == "Status" and status:
            warna = {"ok": B.HIJAU, "pending": "#6E6E6A"}.get(status, B.MERAH)
            label = {"ok": "TERDAFTAR", "pending": "BELUM DICOCOKKAN"}.get(
                status, "TIDAK DITEMUKAN")
            fp = f(MONO, 26)
            tw = d.textlength(label, font=fp)
            d.rounded_rectangle([x + 32, yy + 32, x + 32 + tw + 40, yy + 82],
                                radius=25, fill=warna)
            d.text((x + 52, yy + 44), label, font=fp, fill=B.PUTIH)
        else:
            d.rounded_rectangle([x + 32, yy + 38, x + PW - 32, yy + 66],
                                radius=14, fill="#D2D2CC")
        yy += 112
    d.rounded_rectangle([x + 32, yy + 10, x + PW - 32, yy + 14], radius=2, fill="#DCDCD6")


def jahitan(d, geser, status=None):
    """Garis jahitan di tengah. Terbuka saat panel masih merapat."""
    cx = MAR + PW + GAP // 2
    if geser > 2:
        d.rectangle([cx - geser, PY, cx + geser, PY + PH], fill=SEAM)
        return
    if status is None or status == "pending":
        d.rectangle([cx - 3, PY, cx + 3, PY + PH], fill=SEAM)
        return
    warna = B.HIJAU_T if status == "ok" else B.MERAH_T
    cy = PY + PH - 130
    d.rectangle([cx - 5, PY, cx + 5, PY + PH], fill=SEAM)
    d.rounded_rectangle([cx - 46, cy - 46, cx + 46, cy + 46], radius=24, fill=warna)
    if status == "ok":
        d.line([(cx - 22, cy + 2), (cx - 6, cy + 20), (cx + 24, cy - 20)],
               fill=B.HITAM, width=9, joint="curve")
    else:
        d.line([(cx - 20, cy - 20), (cx + 20, cy + 20)], fill=B.PUTIH, width=9)
        d.line([(cx + 20, cy - 20), (cx - 20, cy + 20)], fill=B.PUTIH, width=9)


def bingkai(label_atas, geser=0, sorot_kiri=False, kanan_isi=True, status=None,
            judul=None, judul_warna=None, bawah=None, kaki=None, kiri_kabur=False):
    """Satu bingkai belah dua. geser = jarak kedua panel dari jahitan."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    panel_label(d, KIRI_X - geser, sorot=sorot_kiri, kabur=kiri_kabur)
    panel_catatan(d, KANAN_X + geser, isi=kanan_isi, status=status)
    jahitan(d, geser, status=status)
    if judul:
        teks_muat(d, MAR, 150, judul, JUDUL, 80,
                  judul_warna or B.PUTIH, W - 2 * MAR, align="left")
    if bawah:
        teks_muat(d, MAR, PY + PH + 60, bawah, JUDUL, 58, "#D6EFE4",
                  W - 2 * MAR, align="left")
    return pita_kaki(img, kaki)


def penuh(judul, aksen=None, bawah=None, kaki=None, label_atas=None):
    """Bingkai hijau penuh tanpa panel, untuk pernyataan yang menimpa tengah."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    y = teks_muat(d, MAR, 620, judul, JUDUL, 92, B.PUTIH, W - 2 * MAR)
    if aksen:
        y = teks_muat(d, MAR, y + 24, aksen, JUDUL, 92, "#9FE8CE", W - 2 * MAR)
    if bawah:
        teks_muat(d, MAR, y + 56, bawah, TUBUH_B, 48, "#CFE8DC", W - 2 * MAR)
    return pita_kaki(img, kaki)


def keping(judul, baris, kaki=None, label_atas=None):
    """Daftar pendek: beberapa keping berjajar di bidang hijau."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    teks_muat(d, MAR, 330, judul, JUDUL, 80, B.PUTIH, W - 2 * MAR)
    y = 640
    for label, isi, warna in baris:
        _kartu(d, MAR, y, W - 2 * MAR, 264, bg=BIDANG_GELAP, tepi="#2E6B59")
        fp = f(MONO, 28)
        tw = d.textlength(label, font=fp)
        d.rounded_rectangle([MAR + 32, y + 32, MAR + 32 + tw + 44, y + 86],
                            radius=27, fill=warna)
        d.text((MAR + 54, y + 44), label, font=fp, fill=B.PUTIH)
        teks_muat(d, MAR + 32, y + 118, isi, JUDUL, 54, "#E4F3EC", W - 2 * MAR - 64)
        y += 308
    return pita_kaki(img, kaki)


def tanya(judul, chips, bawah=None, kaki=None, label_atas=None):
    """Pertanyaan penutup: satu kalimat besar, dua keping berdampingan."""
    img = papan(label_atas)
    d = ImageDraw.Draw(img)
    y = teks_muat(d, MAR, 560, judul, JUDUL, 92, B.PUTIH, W - 2 * MAR)
    y += 70
    x = MAR
    for label, warna in chips:
        fp = f(MONO, 34)
        tw = d.textlength(label, font=fp)
        if x + tw + 60 > W - MAR:
            x = MAR
            y += 104
        d.rounded_rectangle([x, y, x + tw + 60, y + 84], radius=42, fill=warna)
        d.text((x + 30, y + 22), label, font=fp, fill=B.PUTIH)
        x += tw + 60 + 24
    if bawah:
        teks_muat(d, MAR, y + 150, bawah, TUBUH_B, 48, "#CFE8DC", W - 2 * MAR)
    return pita_kaki(img, kaki)
