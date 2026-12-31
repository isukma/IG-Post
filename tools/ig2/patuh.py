#!/usr/bin/env python3
"""patuh.py — menegakkan Pemeriksaan 5 (kepatuhan isi) sebagai PERINTAH.

Dibangun 31 Desember 2026 pukul 15.23 pada monev lintas platform.

SEBAB DIBANGUN. Prompt tugas monev memuat Pemeriksaan 5 dengan enam butir (a
sampai f), dan menyebut butir a, b dan c sebagai "temuan serius". Dua puluh
putaran berjalan tanpa satu pun dari keenam butir itu menjadi kode. `putaran.py`
Langkah 3 mengukur panjang teks, tagar, tanda @ dan butir 5 Aturan Format —
seluruhnya nyata, dan tidak satu pun di antaranya butir Pemeriksaan 5. Yang
mengerjakan Pemeriksaan 5 selama ini adalah ingatan putaran yang menjalankannya,
yaitu persis keadaan yang butir y pegangan 1 larang.

Akibatnya terbukti pada putaran yang membangun modul ini. Pemeriksaan tangan
dengan regex seadanya pada putaran ini melahirkan DUA temuan palsu berturut-turut
sebelum modulnya ada:

  1. Mencari 'http' di dalam caption → tiga belas caption Instagram dinyatakan
     "tanpa rujukan", padahal caption akun ini menulis domain tanpa skema
     (`cekbpom.pom.go.id`), bukan sebagai tautan.
  2. Mencari untaian 'Rujukan' → caption 19 dan 23 Januari dinyatakan "tanpa
     rujukan", padahal keduanya memakai rumusan sah yang berbeda, 'Sumber,
     ditinjau <tanggal>'.

Keduanya bentuk butir s: pemeriksa yang tidak pernah diadu dengan kasus PATUH
berumusan lain akan menandai yang patuh. Karena itu modul ini diuji dua arah,
dan daftar rumusan sahnya ditulis sebagai perbendaharaan yang dapat ditambah
(butir t), bukan ditanam sebagai satu untaian.

YANG DITEGAKKAN, per jejaring, mengikuti Bagian 4 dokumen aturan teknis yang
menyatakan butir 5, 8 dan 9 Aturan Format berlaku untuk Instagram saja:

  Instagram
    a. rujukan resmi + tanggal tinjau  — temuan serius
    b. pernyataan suara AI sepadan dengan `suara_ai` pada antrean.json,
       pada DUA sisi: kalimat di caption dan bendera isAiGenerated penjadwal
       — temuan serius
    c. nomor telepon/rekening di luar kanal resmi — keterangan untuk ditilik,
       BUKAN vonis otomatis (butir q: syarat yang mengukur hal yang bukan
       aturannya melahirkan temuan palsu; yang dilarang adalah nomor sebagai
       CONTOH PENIPUAN, dan itu tidak dapat dibedakan oleh pola angka)
    e. satu pertanyaan tertutup — tanda tanya di dalam caption

  YouTube
    a. Sources + tanggal tinjau — temuan serius
    b. isAiGeneratedContent sepadan dengan `suara_ai` — temuan serius

Butir d (tanpa wajah) dan f (palet) TIDAK dikerjakan di sini: d hanya dapat
dinilai dengan melihat bingkainya, dan f sudah berupa angka pada `sapu_media.py`
Langkah 4. Dinyatakan tersurat di sini supaya keduanya tidak terbaca sebagai
celah yang sudah tertutup oleh modul ini (butir y pegangan 3).

Kode keluar: 1 bila ada temuan, 2 bila vonis ditahan karena masukan tidak utuh
(pola kuota.py, sumbu.py, jalur.py, keadaan.py, berkas.py), 0 bila bersih.
"""
import argparse
import json
import os
import re
import sys

IG2 = os.path.dirname(os.path.abspath(__file__))

# Perbendaharaan rumusan sah, bukan satu untaian yang ditanam (butir t).
# Setiap rumusan baru ditambahkan DI SINI, dan tidak di dalam pola di bawah.
KATA_RUJUKAN = ('rujukan', 'sumber', 'sources', 'dasar hukum')
KATA_TINJAU = ('ditinjau', 'checked', 'diakses', 'diperiksa')

KALIMAT_SUARA_AI = 'Konten ini menggunakan suara buatan AI.'

# Kanal resmi yang nomornya MEMANG boleh ada di caption: ia rujukan, bukan
# contoh penipuan. Daftar ini pun perbendaharaan, bukan pola.
KANAL_RESMI = ('halo bpom', 'bpom', 'ojk', 'lapor.go.id', 'iasc',
               'kontak 157', 'komdigi', 'cekrekening')

POLA_TELEPON = re.compile(r'\b(?:08\d{2}[\d\s.-]{6,}|1500\d{3}|\b157\b)')
POLA_REKENING = re.compile(r'\b\d{10,}\b')


# Tanggal tinjau yang BENAR-BENAR tanggal, bukan sekadar kata "ditinjau".
# Dua rumusan sah yang dipakai akun ini: "27 Desember 2026" dan "6 December 2026".
POLA_TANGGAL = re.compile(
    r'\b\d{1,2}\s+'
    r'(?:jan|feb|mar|apr|mei|may|jun|jul|agu|aug|sep|okt|oct|nov|des|dec)[a-z]*\s+'
    r'\d{4}\b', re.I)


def _baris_rujukan(teks):
    """Baris yang menyatakan rujukan beserta tanggal tinjaunya, bila ada.

    Ketiganya dituntut pada satu baris: kata rujukan, kata tinjau, dan sebuah
    TANGGAL. Tanpa tuntutan tanggal, sebuah caption yang menulis "ditinjau"
    tanpa tanggalnya akan lolos — kelulusan yang tidak dapat gagal (butir o).
    """
    for baris in teks.split('\n'):
        b = baris.lower()
        if (any(k in b for k in KATA_RUJUKAN)
                and any(k in b for k in KATA_TINJAU)
                and POLA_TANGGAL.search(baris)):
            return baris.strip()
    return None


def _nomor_di_luar_kanal(teks):
    """Baris bernomor telepon/rekening yang TIDAK menyebut kanal resmi."""
    liar = []
    for baris in teks.split('\n'):
        if not (POLA_TELEPON.search(baris) or POLA_REKENING.search(baris)):
            continue
        if any(k in baris.lower() for k in KANAL_RESMI):
            continue
        liar.append(baris.strip()[:120])
    return liar


def entri_hidup(jadwal, uuid):
    """Entri penjadwal yang masih dapat tayang untuk uuid ini."""
    for p in jadwal:
        if str(p.get('uuid')) != str(uuid):
            continue
        if p.get('draft'):
            continue
        st = (p.get('providers') or [{}])[0].get('status')
        if st == 'PUBLISHED':
            continue
        return p
    return None


def muat_jadwal(berkas):
    semua, lihat = [], set()
    for b in berkas:
        with open(b, encoding='utf-8') as f:
            for p in json.load(f).get('data', []):
                if p.get('uuid') in lihat:
                    continue
                lihat.add(p.get('uuid'))
                semua.append(p)
    return semua


def periksa(materi, entri):
    """Daftar (kelas, kalimat) untuk satu materi. kelas: 'temuan' / 'tilik'."""
    cacat = []
    jejaring = materi.get('jejaring')
    teks = entri.get('text') or ''
    suara_ai = bool(materi.get('suara_ai'))

    # a. rujukan + tanggal tinjau
    if _baris_rujukan(teks) is None:
        cacat.append(('temuan', 'TANPA rujukan bertanggal tinjau — butir a'))

    # b. pernyataan suara AI, dua sisi
    ada_kalimat = KALIMAT_SUARA_AI in teks
    if jejaring == 'instagram':
        bendera = bool((entri.get('instagramData') or {}).get('isAiGenerated'))
    else:
        bendera = bool((entri.get('youtubeData') or {}).get('isAiGeneratedContent'))
    if suara_ai and not bendera:
        cacat.append(('temuan', 'suara_ai true tetapi bendera isAiGenerated FALSE — butir b'))
    if (not suara_ai) and bendera:
        cacat.append(('temuan', 'suara_ai false tetapi bendera isAiGenerated TRUE — butir b'))
    if jejaring == 'instagram':
        if suara_ai and not ada_kalimat:
            cacat.append(('temuan', 'suara_ai true tetapi caption TANPA kalimat suara AI — butir b'))
        if (not suara_ai) and ada_kalimat:
            cacat.append(('temuan', 'suara_ai false tetapi caption MENYATAKAN suara AI — butir b'))

    # c. nomor di luar kanal resmi — keterangan, bukan vonis
    for baris in _nomor_di_luar_kanal(teks):
        cacat.append(('tilik', f'nomor di luar kanal resmi, tilik: {baris}'))

    # e. pertanyaan tertutup, Instagram saja (Bagian 4)
    if jejaring == 'instagram' and '?' not in teks:
        cacat.append(('temuan', 'TANPA pertanyaan di caption — butir e'))

    return cacat


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--antrean', default=os.path.join(IG2, 'antrean.json'))
    ap.add_argument('--jadwal', nargs='*', default=[],
                    help='keluaran getScheduledPosts. Tanpa ini vonis DITAHAN.')
    a = ap.parse_args()

    with open(a.antrean, encoding='utf-8') as f:
        materi = json.load(f)['materi']

    print('KEPATUHAN ISI — Pemeriksaan 5 butir a, b, c, e')

    if not a.jadwal:
        print()
        print('  VONIS DITAHAN: tanpa --jadwal, teks dan bendera yang akan tayang')
        print('  tidak terbaca. Lengkapi masukannya, lalu jalankan lagi.')
        return 2

    jadwal = muat_jadwal(a.jadwal)
    print(f'  {len(materi)} sasaran antrean, {len(jadwal)} entri penjadwal')
    print()

    temuan = tilik = divonis = luar = 0
    for m in materi:
        e = entri_hidup(jadwal, m.get('uuid_metricool'))
        if e is None:
            print(f'  {m["nama"][:62]:62s} di luar cakupan masukan')
            luar += 1
            continue
        divonis += 1
        cacat = periksa(m, e)
        serius = [c for k, c in cacat if k == 'temuan']
        tiliks = [c for k, c in cacat if k == 'tilik']
        vonis = 'TEMUAN' if serius else 'bersih'
        ruj = _baris_rujukan(e.get('text') or '')
        print(f'  [{m.get("jejaring")}] {m["nama"]}')
        print(f'      rujukan   : {ruj[:90] if ruj else "TIDAK ADA"}')
        print(f'      suara AI  : antrean {m.get("suara_ai")}, bendera penjadwal '
              f'{bool((e.get("instagramData") or e.get("youtubeData") or {}).get("isAiGenerated") or (e.get("youtubeData") or {}).get("isAiGeneratedContent"))}')
        for c in serius:
            print(f'      TEMUAN    : {c}')
        for c in tiliks:
            print(f'      tilik     : {c}')
        print(f'      vonis     : {vonis}')
        temuan += len(serius)
        tilik += len(tiliks)

    print()
    print(f'  divonis {divonis}, di luar cakupan {luar}, temuan {temuan}, '
          f'baris untuk ditilik {tilik}')
    print()
    print('  TIDAK dikerjakan modul ini, dan dinyatakan supaya tidak terbaca')
    print('  sebagai celah tertutup: butir d (tanpa wajah) hanya dapat dinilai')
    print('  dengan melihat bingkainya; butir f (palet) diukur sapu_media.py.')
    if temuan:
        print()
        print(f'  TEMUAN: {temuan} pelanggaran butir a atau b. Kode keluar 1.')
        return 1
    print()
    print('KEPATUHAN LULUS: setiap sasaran yang masuk cakupan memuat rujukan')
    print('bertanggal tinjau, pernyataan suara AI yang sepadan pada kedua sisi,')
    print('dan pertanyaan di caption (Instagram).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
