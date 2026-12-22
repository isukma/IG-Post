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

def periksa(s):
    baris = [b.strip() for b in s.split('\n') if b.strip()]
    hasil = {}
    # Syarat 1: ada kalimat berperbuatan "kirim ke"
    kal = [b for b in baris if 'kirim ke' in b]
    hasil['s1_perbuatan_kirim'] = bool(kal)
    if not kal:
        hasil['s2_satu_orang'] = False
        hasil['letak_dari_akhir'] = None
        hasil['kalimat'] = None
        return hasil
    k = kal[-1]
    hasil['kalimat'] = k
    # Syarat 2: satu penerima tertentu, tanpa pilihan alternatif
    ada_satu = bool(re.search(r'kirim ke (satu|seorang) ', k))
    ada_alternatif = bool(re.search(r'\batau\b', k))
    jamak = bool(re.search(r'kirim ke (orang tua|teman-teman|keluarga|semua|siapa)', k))
    hasil['s2_satu_orang'] = ada_satu and not ada_alternatif and not jamak
    hasil['s2_sebab'] = []
    if not ada_satu:      hasil['s2_sebab'].append('tanpa kata "satu/seorang"')
    if ada_alternatif:    hasil['s2_sebab'].append('menawarkan pilihan "atau"')
    if jamak:             hasil['s2_sebab'].append('penerima jamak/umum')
    # Keterangan letak: jarak baris kirim dari akhir teks (bukan syarat lulus)
    i_kirim = baris.index(k)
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
