# -*- coding: utf-8 -*-
"""Reels 5 Januari 2027 — 'Pekerjaan membayar Anda, bukan sebaliknya'.

Topik dari antrean: penipuan kerja sampingan berkedok jasa periklanan yang
mensyaratkan setoran dana. Rujukan primer: OJK, siaran pers Satgas PASTI
SP 08/STPASTI/V/2026, 26 Mei 2026.

Tampilan: modul baru tumpuk.py. Nilai sumbu H "adegan bercerita" — SATU-SATUNYA
nilai sumbu terdaftar yang belum pernah terpakai sesudah daftar perbendaharaan
dilengkapi 25 Desember 2026. Nilai itu dibedah pada riset 12 Desember 2026
(@aiminister.in) dan karena itu ini penerapan riset yang SUDAH dikerjakan,
bukan riset hari ini: riset harian tetap terkunci, hari kelima belas, karena
saldo vidIQ 1 kredit sedangkan penelusuran berharga 5.

Batas adegan dikunci ke waktu per kata yang dikembalikan ElevenLabs
(eleven_v4, voice EdRjgURk0bYsEI1FMHFI, satu take, 31,16 detik lalu dipotong
satu frasa penghubung "Pegangannya satu kalimat." menjadi 29,36 detik).
Irama sengaja BERUBAH: cepat 0-12,16 dtk, lambat 12,16-24,87 dtk, cepat sampai
akhir.
"""
import sys, os
sys.path.insert(0, "/home/claude/ig2")
import brand as B
import tumpuk as T

SP = os.environ.get("SP", "/tmp/r05jan")
AUDIO = SP + "/audio.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_05jan_setorandulu.mp4"

# Posisi gulir diambil dari puncak tiap tingkat, bukan dari angka tangan:
# A(i) menaruh tingkat ke-i pada ketinggian JANGKAR di dalam bingkai.
_K, _PUNCAK, _TOTAL, _TINGGI = T.bangun_tumpukan()
def A(n):
    """Posisi gulir ketika n tingkat sudah tampak."""
    return T.posisi(n, _PUNCAK, _TINGGI, _TOTAL)

# (mulai, selesai, tingkat_tampak, atas_awal, atas_akhir, frasa)
ADEGAN = [
    (0.00,  1.84, 1, A(1) - 170, A(1), "TUGAS BERBAYAR", False),
    (1.84,  2.64, 1, A(1),        A(1), "TUGAS BERBAYAR", False),
    (2.64,  3.60, 2, A(1),        A(2), "UANG MASUK", False),
    (3.60,  4.40, 2, A(2),        A(2), "UANG MASUK", False),
    (4.40,  5.44, 3, A(2),        A(3), "TUGAS BERIKUTNYA", False),
    (5.44,  6.80, 3, A(3),        A(3), "TUGAS BERIKUTNYA", False),
    (6.80,  8.00, 4, A(3),        A(4), "SETORAN DIMINTA", False),
    (8.00,  9.32, 4, A(4),        A(4), "SETORAN DIMINTA", False),
    (9.32, 10.90, 4, A(4),        A(4) + 56, "POLANYA BERUBAH", False),
    (10.90, 12.16, 4, A(4) + 56,  A(4) + 56, "POLANYA BERUBAH", False),
    # --- irama berubah: bidikan panjang, nol potongan, tempat aturannya mendarat.
    #     Tingkat uang masuk ditegaskan jadi UMPAN, supaya kalimat narasinya
    #     benar-benar terlihat dan bukan empat detik bingkai yang tidak berubah.
    (12.16, 16.24, 4, A(4) + 56,  A(4) + 56, "UMPAN BUKAN BUKTI", True),
    (16.24, 20.40, 5, A(4) + 56,  A(5), "CATATAN RESMI OJK", False),
    (20.40, 24.87, 5, A(5),       A(5), "SYARATNYA SETORAN DANA", False),
    # --- cepat lagi di penutup
    (24.87, 25.48, 6, A(5),       A(6), "PEGANGANNYA", False),
    (25.48, 26.76, 6, A(6),       A(6), "PEGANGANNYA", False),
    (26.76, 28.00, 6, A(6),       A(6) + 24, "PEKERJAAN MEMBAYAR ANDA", False),
    (28.00, 29.36, 6, A(6) + 24,  A(6) + 24, "BUKAN SEBALIKNYA", False),
]


def kanvas_set():
    """Satu kanvas tinggi per jumlah tingkat yang sudah tampak."""
    ks = {}
    total = None
    for n in range(1, len(T.TINGKAT) + 1):
        img, puncak, total, _t = T.bangun_tumpukan(sampai=n)
        ks[n] = img
    for n in (4,):
        img, puncak, total, _t = T.bangun_tumpukan(sampai=n, umpan=True)
        ks[("umpan", n)] = img
    return ks, total


def contact_sheet(path):
    ks, total = kanvas_set()
    gambar = []
    for (m, s, n, a0, a1, frasa, ump) in ADEGAN:
        gambar.append(T.jendela(ks[("umpan", n) if ump else n], (a0 + a1) / 2,
                                frasa, B.MERAH, total))
    T.lembar_kontak(gambar, path, kolom=6, lebar_sel=230)
    return path, len(gambar)


def render():
    ks, total = kanvas_set()
    al = B.Aliran(KELUAR, audio=AUDIO)
    for (m, s, n, a0, a1, frasa, ump) in ADEGAN:
        d = s - m
        k = ks[("umpan", n) if ump else n]
        if a0 == a1:
            T.diam(al, k, a0, frasa, d, B.MERAH, total)
        else:
            T.gulir(al, k, a0, a1, frasa, d, B.MERAH, total)
    al.tutup()
    B.periksa(KELUAR)
    return KELUAR


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sheet":
        print(contact_sheet(sys.argv[2]))
    else:
        print(render())
