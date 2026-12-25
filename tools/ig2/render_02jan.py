# -*- coding: utf-8 -*-
"""Reels 2 Januari 2027 — 'Nama penerima yang muncul di layar Anda'.

Tampilan: modul baru atasbawah.py. Nilai sumbu H "hasil akhir diperlihatkan
lebih dulu", DIBEDAH pada riset 11 Desember 2026 (@arshutechy) tetapi tidak
pernah didaftarkan ke Bagian 1 sampai hari ini. Jadi ini penerapan riset yang
sudah dikerjakan, BUKAN riset hari ini — riset harian tetap terkunci karena
kredit vidIQ 1 dari 5 yang dibutuhkan.

Batas adegan dikunci ke waktu per kata yang dikembalikan ElevenLabs
(27,20 detik, eleven_v4, voice EdRjgURk0bYsEI1FMHFI, satu take).
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
import brand as B
import atasbawah as AB

SP = ("/tmp/claude-0/-home-claude-ig-post/"
      "8a11b78d-c51d-57ae-8586-681cbb96d49d/scratchpad/r02jan")
AUDIO = SP + "/audio.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_02jan_namapenerimaqris.mp4"
TOTAL = 27.20

# (mulai, selesai, jenis, argumen, SATU KATA)
#   K = kartu konfirmasi (penerima, sorot, lencana, alis)
#   Q = stiker kode QR (alis, tanya)
#   T = dua tombol
ADEGAN = [
    (0.00,  1.52, "K", ("NAMA TOKO", "NAMA YANG LAIN", True, "TIDAK COCOK", False, "LAYAR KONFIRMASI"), "BEDA"),
    (1.52,  2.64, "K", ("NAMA TOKO", "NAMA YANG LAIN", True, "TIDAK COCOK", False, "DUA BARIS INI BERBEDA"), "TOKO"),
    (2.64,  3.80, "K", ("NAMA TOKO", "NAMA YANG LAIN", True, None, False, "DI LAYAR ANDA SENDIRI"), "LAYAR"),
    (3.80,  5.36, "K", ("NAMA TOKO", "NAMA YANG LAIN", True, None, False, "BUKAN DI STIKERNYA"), "SENDIRI"),
    (5.36,  7.28, "Q", ("STIKER DI MEJA KASIR", False), "SATU"),
    (7.28,  9.32, "Q", ("SEBELUM PEMBAYARAN DISELESAIKAN", False), "SEBELUM"),
    (9.32, 11.36, "K", ("NAMA TOKO", "BELUM DIBACA", True, None, False, "PASTIKAN NAMANYA"), "NAMA"),
    (11.36, 13.52, "K", ("NAMA TOKO", "NAMA TOKO", True, "COCOK", True, "PENERIMA YANG ANDA TUJU"), "PEDAGANG"),
    (13.52, 15.52, "Q", ("KODE TIDAK MENUNJUKKAN PEMILIKNYA", False), "KODE"),
    (15.52, 16.88, "Q", ("PEMILIKNYA TIDAK TERTULIS DI SINI", True), "SIAPA"),
    (16.88, 19.04, "K", ("NAMA TOKO", "NAMA TOKO", True, "COCOK", True, "APLIKASI ANDA YANG MENUNJUKKAN"), "APLIKASI"),
    (19.04, 20.12, "K", ("NAMA TOKO", "NAMA TOKO", True, "COCOK", True, "SATU DETIK DI SINI"), "BERHENTI"),
    (20.12, 22.00, "K", ("NAMA TOKO", "NAMA TOKO", True, "COCOK", True, "SATU DETIK DI SINI"), "DETIK"),
    (22.00, 23.68, "K", ("NAMA TOKO", "NAMA TOKO", True, "COCOK", True, "BACA SATU BARIS INI"), "BARIS"),
    (23.68, 25.24, "K", ("NAMA TOKO", "NAMA YANG LAIN", True, "TIDAK COCOK", False, "KALAU NAMANYA JANGGAL"), "JANGGAL"),
    (25.24, 26.08, "T", (), "BATALKAN"),
    (26.08, TOTAL, "K", ("NAMA TOKO", "NAMA TOKO", True, "COCOK", True, "DUA BARIS INI SAMA"), "PERIKSA"),
]


def panel(jenis, arg):
    if jenis == "K":
        toko, app, sorot, lencana, cocok, alis = arg
        return AB.kartu_konfirmasi(di_toko=toko, di_app=app, sorot=sorot,
                                   lencana=lencana, lencana_cocok=cocok,
                                   label_atas=alis)
    if jenis == "Q":
        alis, tanya = arg
        return AB.stiker_qr(label_atas=alis, tanya=tanya)
    return AB.tombol_batal()


def contact_sheet(keluar):
    """Satu ubin per adegan, DILIHAT sebelum render akhir. Aturan Format 11."""
    from PIL import Image
    ubin = []
    for (m, s, jenis, arg, kata) in ADEGAN:
        img = Image.new("RGB", (B.W, B.H), B.HITAM)
        atas = panel(jenis, arg)
        aw, ah = atas.size
        cw, ch = int(B.W), int(AB.Y_SEKAT)
        jendela = atas.crop(((aw - int(aw / AB.OVER)) // 2,
                            (ah - int(ah / AB.OVER)) // 2,
                            (aw - int(aw / AB.OVER)) // 2 + int(aw / AB.OVER),
                            (ah - int(ah / AB.OVER)) // 2 + int(ah / AB.OVER))
                           ).resize((cw, ch), Image.LANCZOS)
        img.paste(jendela, (0, 0))
        AB.panel_bawah(img, kata)
        ubin.append(img.resize((B.W // 4, B.H // 4), Image.LANCZOS))
    kolom = 6
    baris = (len(ubin) + kolom - 1) // kolom
    tw, th = ubin[0].size
    lembar = Image.new("RGB", (kolom * tw, baris * th), "#303030")
    for i, u in enumerate(ubin):
        lembar.paste(u, ((i % kolom) * tw, (i // kolom) * th))
    lembar.save(keluar, "JPEG", quality=88)
    return keluar


def render():
    al = B.Aliran(KELUAR, audio=AUDIO)
    for (m, s, jenis, arg, kata) in ADEGAN:
        atas = panel(jenis, arg)
        AB.adegan(al, atas, kata, s - m)
    al.tutup()
    B.periksa(KELUAR)
    return KELUAR


if __name__ == "__main__":
    if "--sheet" in sys.argv:
        print(contact_sheet(SP + "/sheet.jpg"))
    else:
        print(render())
