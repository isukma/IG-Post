# -*- coding: utf-8 -*-
"""Reel 21 Januari 2027 — melapor cepat sesudah uang terlanjur dikirim.

Tampilan diturunkan dari riset 30 Des 2026 (@dang_9535). Modul: hitung.py.
Seluruh batas adegan dikunci ke AWAL sebuah kata pada keluaran ElevenLabs.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand, hitung
from PIL import ImageDraw

KATA = json.load(open(os.path.join(os.path.dirname(__file__), "kata_21jan.json")))
AUDIO = os.path.join(os.path.dirname(__file__), "narasi_21jan.mp3")
KELUARAN = sys.argv[1] if len(sys.argv) > 1 else "/tmp/15ukma_21jan_lapor.mp4"
SHEET = "--sheet" in sys.argv

def t(i):
    return KATA[i]["start"]

SRC = "OJK, SP 16/STPASTI/VIII/2026, 31 Agustus 2026"

# (mulai, akhir, giant, satuan, frasa, langkah_aktif, sumber)
ADEGAN = [
    # fase A — cepat, penghitung RAKSASA
    (t(0),  t(3),  None, None, "Uang sudah terkirim", None, None),
    (t(3),  t(6),  None, None, "Pelaku masih membalas", None, None),
    (t(6),  t(10), None, None, "Itu caranya mengulur waktu", None, None),
    (t(10), t(13), None, None, "Yang tersisa satu", None, None),
    (t(13), t(15), None, None, "Kecepatan Anda", None, None),
    # fase B — lambat, penghitung MENGECIL ke sudut dan terus berjalan
    (t(15), t(23), "1", "HUBUNGI BANK ANDA", "Nomor di kartu Anda", 0, None),
    (t(23), t(32), "2", "LAPORKAN KE KANAL RESMI OJK", "iasc.ojk.go.id", 1, None),
    (t(32), t(36), "3", "SIAPKAN BUKTINYA", "Rekening, nominal, jam", 2, None),
    # fase C — cepat
    (t(36), t(42), "GLIF", "DUA ANGKA YANG TIDAK SAMA", "Diblokir bukan berarti kembali", None, None),
    (t(42), t(46), "724,1", "MILIAR RUPIAH DIBLOKIR", "Dana yang berhasil diblokir", None, SRC),
    (t(46), t(50), "204,3", "MILIAR RUPIAH KEMBALI", "Yang benar-benar kembali", None, SRC),
    (t(50), t(53), "28%", "DARI YANG DIBLOKIR", "Kurang dari sepertiga", None, SRC),
    (t(53), t(57), "1", "YANG ANDA KENDALIKAN", "Melapor cepat memperbesar peluang", None, None),
    (t(57), 27.48, "0", "JAMINAN", "Periksa sebelum menekan kirim", None, None),
]


def bingkai(ad, detik):
    img, d = hitung.kanvas()
    mulai, akhir, giant, satuan, frasa, lang, src = ad
    hitung.handel(d)
    if giant is None:
        hitung.alis_pembuka(d, "TRANSFER SUDAH DIKIRIM. TIDAK BISA DITARIK SENDIRI.")
        hitung.jam_raksasa(d, detik)
    else:
        hitung.jam(d, detik)
        if giant == "GLIF":
            hitung.glif_tidaksama(d)
            hitung.angka(d, "", satuan)
        else:
            hitung.angka(d, giant, satuan)
    hitung.frasa(d, frasa)
    hitung.langkah(d, lang)
    if src:
        hitung.sumber(d, src)
    return img


def main():
    if SHEET:
        from PIL import Image
        n = len(ADEGAN)
        kol, bar = 5, (n + 4) // 5
        lembar = Image.new("RGB", (216 * kol, 384 * bar), "#202020")
        for i, ad in enumerate(ADEGAN):
            im = bingkai(ad, ad[0]).resize((216, 384))
            lembar.paste(im, (216 * (i % kol), 384 * (i // kol)))
        lembar.save("/tmp/sheet_21jan.jpg", "JPEG", quality=88)
        print("contact sheet: /tmp/sheet_21jan.jpg", n, "adegan")
        return
    al = brand.Aliran(KELUARAN, audio=AUDIO)
    fps = brand.FPS
    total = 0
    for ad in ADEGAN:
        mulai, akhir = ad[0], ad[1]
        n = max(1, int(round((akhir - mulai) * fps)))
        for k in range(n):
            det = mulai + k / fps
            al.tulis_bingkai(bingkai(ad, det))
            total += 1
    al.tutup()
    print("bingkai:", total, "durasi:", round(total / fps, 3))


if __name__ == "__main__":
    main()
