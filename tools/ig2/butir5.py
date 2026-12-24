#!/usr/bin/env python3
"""Periksa Aturan Format butir 5 sebagai DUA syarat terpisah, pegangan Bagian 2 butir l.

Butir 5 berbunyi: "Penutup menyebut satu orang tertentu yang harus dikirimi,
bukan ajakan umum." Itu memuat tiga syarat, dan memeriksa salah satunya saja
meluluskan kasus yang melanggar -- persis yang terjadi pada caption cek izin
edar (monev 20 Des) dan pada caption pasang aplikasi tidak dikenal, yang
dinyatakan "ada" oleh monev 21 dan 22 Des pagi.

Syarat 1  perbuatannya "kirim"            -- bukan "periksa bersama", "bagikan", dsb.
Syarat 2  penerimanya SATU orang tertentu -- bukan dua pilihan "A atau B", bukan jamak

VONIS hanya atas syarat 1 dan 2. Letak baris dicetak sebagai KETERANGAN, bukan
vonis: jalan pertama modul ini menjadikan "sesudah blok rujukan" sebagai syarat
lulus, dan itu menandai carousel kesepakatan keluarga yang sebenarnya patuh --
letak blok rujukan berbeda antar-materi, sehingga ia mengukur hal yang bukan
aturannya. Itu bentuk kekeliruan Bagian 2 butir k pada pemeriksaan ini sendiri,
dan dicatat di sini supaya tidak dipasang kembali.

Kode keluar 1 bila ada berkas yang tidak memenuhi syarat 1 dan 2.
"""
import re, sys, os

# Perbaikan 24 Des 2026 sore, monev lintas platform.
# Jalan sebelumnya mencocokkan untaian HARFIAH 'kirim ke'. Caption reel 1 Jan 2027
# berbunyi "Kirimkan ini ke satu orang yang ..." -- patuh pada kedua syarat, tetapi
# ditandai MELANGGAR karena untaiannya "Kirimkan ini ke", bukan "kirim ke".
# Itu bentuk Bagian 2 butir k pada pemeriksa ini sendiri, arah terbalik: bukan
# meluluskan yang melanggar, melainkan MENANDAI YANG PATUH -- temuan palsu, persis
# yang butir q peringatkan ketika syarat letak dicabut dari vonis.
#
# Sebab lolosnya selama ini: keempat caption antrean ditulis dengan rumusan yang
# sama persis ("Lalu kirim ke satu orang yang ..."), sehingga pemeriksanya tidak
# pernah berhadapan dengan ragam kata yang sah. Butir k menuntut pengujian terhadap
# kasus yang diketahui MELANGGAR; yang belum pernah dinyatakan adalah pelengkapnya,
# yaitu pengujian terhadap kasus yang diketahui PATUH dengan rumusan berbeda.
# Tanpa itu, sebuah pemeriksa hanya menguji satu rumusan kalimat, bukan aturannya.
POLA_KIRIM = re.compile(r'\bkirim(?:kan|lah)?\b[^.!?]{0,32}?\bke\b', re.IGNORECASE)
POLA_SATU = re.compile(r'\bke (satu|seorang)\b', re.IGNORECASE)
POLA_JAMAK = re.compile(r'\bke (orang tua|teman-teman|keluarga|semua|siapa)', re.IGNORECASE)


def _nilai(k):
    """Nilai syarat 2 atas satu kalimat kirim. Mengembalikan (lolos, daftar sebab)."""
    ada_satu = bool(POLA_SATU.search(k))
    ada_alternatif = bool(re.search(r'\batau\b', k, re.IGNORECASE))
    jamak = bool(POLA_JAMAK.search(k))
    sebab = []
    if not ada_satu:   sebab.append('tanpa kata "satu/seorang"')
    if ada_alternatif: sebab.append('menawarkan pilihan "atau"')
    if jamak:          sebab.append('penerima jamak/umum')
    return (ada_satu and not ada_alternatif and not jamak), sebab


def periksa(s):
    baris = [b.strip() for b in s.split('\n') if b.strip()]
    hasil = {}
    # Syarat 1: ada kalimat yang perbuatannya "kirim" dalam bentuk apa pun, lalu "ke".
    kal = [b for b in baris if POLA_KIRIM.search(b)]
    hasil['s1_perbuatan_kirim'] = bool(kal)
    if not kal:
        hasil['s2_satu_orang'] = False
        hasil['letak_dari_akhir'] = None
        hasil['kalimat'] = None
        hasil['s2_sebab'] = []
        return hasil
    # Butir 5 terpenuhi bila ADA SATU kalimat kirim yang memenuhi syarat 2.
    # Diperiksa atas seluruh kalimat kirim, bukan atas yang terakhir saja: sebuah
    # caption boleh memuat kalimat kirim lain di badan teks tanpa itu membatalkan
    # penutupnya.
    terbaik, sebab_terbaik, k_terbaik = False, None, kal[-1]
    for k in kal:
        lolos, sebab = _nilai(k)
        if lolos:
            terbaik, sebab_terbaik, k_terbaik = True, [], k
            break
        if sebab_terbaik is None:
            sebab_terbaik, k_terbaik = sebab, k
    hasil['s2_satu_orang'] = terbaik
    hasil['s2_sebab'] = [] if terbaik else (sebab_terbaik or [])
    hasil['kalimat'] = k_terbaik
    i_kirim = baris.index(k_terbaik)
    hasil['letak_dari_akhir'] = len(baris) - i_kirim
    return hasil

rc = 0
for p in sorted(sys.argv[1:]):
    h = periksa(open(p, encoding='utf-8').read().rstrip('\n'))
    lolos = h['s1_perbuatan_kirim'] and h['s2_satu_orang']
    if not lolos:
        rc = 1
    letak = h.get('letak_dari_akhir')
    print('%-28s s1 %-5s s2 %-5s letak %-4s %s' % (
        os.path.basename(p),
        'ya' if h['s1_perbuatan_kirim'] else 'TIDAK',
        'ya' if h['s2_satu_orang'] else 'TIDAK',
        ('-' if letak is None else '%d/akhir' % letak),
        'LOLOS' if lolos else 'MELANGGAR: ' + '; '.join(
            ([] if h['s1_perbuatan_kirim'] else ['perbuatan bukan "kirim"'])
            + h.get('s2_sebab', []))))
sys.exit(rc)
