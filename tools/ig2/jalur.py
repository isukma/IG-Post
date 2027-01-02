#!/usr/bin/env python3
"""jalur.py — menegakkan butir x Bagian 2 sebagai PERINTAH, bukan pegangan.

Dibangun 27 Desember 2026 pukul 15.23 pada monev lintas platform.

Butir x ditambahkan ke dokumen aturan teknis pagi ini, 27 Desember pukul 07.18.
Ia menetapkan tiga hal. Tidak satu pun dijadikan kode pada putaran itu, sehingga
pada putaran sore hari yang sama `putaran.py` Langkah 3 MASIH meluluskan dua
materi yang jalur tayangnya sudah mati, dan Langkah 1 serta Langkah 3 MASIH
mencetak dua angka berlawanan untuk satu materi tanpa ada yang membandingkannya.

Ini bentuk butir s cacat kedua dengan baju lain. Di sana pemeriksanya ada tetapi
tidak pernah dipanggil. Di sini pegangannya ditulis tetapi tidak pernah menjadi
pemeriksa. Keduanya menghasilkan keadaan yang sama: aturan yang terbaca kuat di
dokumen dan tidak mengikat satu pun putaran.

Ketiga hal yang ditegakkan modul ini:

  1. Setiap sasaran menyebut jalur tayangnya, dan jalur itu diperiksa HIDUP pada
     putaran yang sama. Sasaran yang semua jalurnya mati dilaporkan
     TIDAK DAPAT TAYANG, bukan `bersih` (butir o: kelulusan yang tidak dapat
     gagal bukan kelulusan).

  2. Materi yang memegang teks pada lebih dari satu jalur diukur pada KEDUANYA,
     dan selisihnya dicetak sebagai TEMUAN, bukan dipilih salah satu.

  3. Vonis butir 5 diadu antar-jalur. Dua vonis berlawanan atas satu materi
     adalah keadaan yang harus dijawab, bukan detail pembukuan.

Kode keluar 1 bila ada temuan, 0 bila bersih.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime

IG2 = os.path.dirname(os.path.abspath(__file__))
AKAR = os.path.dirname(os.path.dirname(IG2))


def _butir5(teks):
    """Vonis butir 5 atas sebuah teks. Mengembalikan (lolos, sebab)."""
    import tempfile
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False,
                                    encoding='utf-8') as fh:
        fh.write(teks)
        jalur = fh.name
    try:
        p = subprocess.run([sys.executable, os.path.join(IG2, 'butir5.py'), jalur],
                           capture_output=True, text=True)
        baris = [b for b in (p.stdout or '').strip().splitlines() if b.strip()]
        if p.returncode == 0 and any('LOLOS' in b for b in baris):
            return True, 'lolos'
        sebab = baris[-1].split('MELANGGAR:')[-1].strip() if baris else 'butir5.py gagal'
        return False, sebab
    finally:
        os.unlink(jalur)


def _teks_antrean(m):
    """Teks yang dipegang berkas antrean untuk materi ini."""
    if m.get('caption'):
        jalur = os.path.join(AKAR, m['caption'])
        if not os.path.exists(jalur):
            return None, f"BERKAS CAPTION HILANG — {m['caption']}"
        return open(jalur, encoding='utf-8').read().rstrip('\n'), m['caption']
    if m.get('spec'):
        jalur = os.path.join(AKAR, m['spec'])
        if not os.path.exists(jalur):
            return None, f"BERKAS SPEC HILANG — {m['spec']}"
        d = json.load(open(jalur, encoding='utf-8'))
        return d.get('description', ''), m['spec']
    return None, 'materi tidak menunjuk berkas caption maupun spec'


def _muat_jadwal(berkas):
    """uuid -> entri penjadwal, dari satu atau beberapa keluaran getScheduledPosts."""
    peta = {}
    for b in berkas:
        d = json.load(open(b, encoding='utf-8'))
        for it in d.get('data', []):
            u = str(it.get('uuid'))
            if u and u != 'None':
                peta[u] = it
    return peta


def _cakupan(jadwal):
    """Rentang tanggal yang BENAR-BENAR tercakup berkas --jadwal.

    Ditambahkan 2 Januari 2027. Modul ini dibangun 27 Desember tanpa satu pun
    cara menyatakan bahwa masukannya tidak mencakup sebuah sasaran, sehingga
    setiap sasaran di luar jendela --jadwal divonis TIDAK ADA ENTRI PENJADWAL
    HIDUP lalu TIDAK DAPAT TAYANG. Kedua modul sejenisnya sudah punya kelas itu
    - keadaan.py sejak butir aa (membandingkan slot terhadap rentang masukan)
    dan berkas.py sejak butir bb - dan jalur.py tertinggal. Lihat butir kk.
    """
    tgl = sorted(it['publicationDate']['dateTime'][:10]
                 for it in jadwal.values()
                 if it.get('publicationDate', {}).get('dateTime'))
    return (tgl[0], tgl[-1]) if tgl else (None, None)


def periksa(antrean, jadwal, vidiq_jejaring, sekarang, cakupan=(None, None)):
    """Mengembalikan (baris_laporan, jumlah_temuan)."""
    baris, temuan = [], 0
    cak_a, cak_b = cakupan
    for m in antrean['materi']:
        nama = m['nama']
        jej = (m.get('jejaring') or 'instagram').lower()
        cacat, ket = [], []

        # --- butir x nomor 1: keadaan tiap jalur -------------------------------
        uuid = str(m.get('uuid_metricool') or '')
        entri = jadwal.get(uuid) if uuid else None
        luar_cakupan = False
        if not uuid:
            jalur_m = 'TIDAK DISEBUT'
            cacat.append('SASARAN TIDAK MENYEBUT uuid_metricool — '
                         'jalur tayangnya tidak dapat diperiksa hidup')
        elif entri is None:
            # Butir kk. Tiga keadaan yang sebelumnya menjadi satu vonis:
            # sasaran di luar jendela masukan, sasaran yang entrinya benar-benar
            # lenyap, dan sasaran yang tidak dapat dinyatakan karena antrean
            # tidak menyebut tanggal tayangnya. Hanya dua terakhir temuan.
            tgl_a = (m.get('tanggal_tayang') or '')[:10]
            if not tgl_a:
                jalur_m = 'CAKUPAN TIDAK DAPAT DINYATAKAN'
                cacat.append(
                    f'uuid {uuid} tidak ada di berkas --jadwal DAN antrean tidak '
                    'menyebut tanggal_tayang, sehingga tidak dapat dinyatakan '
                    'apakah entrinya lenyap atau hanya di luar jendela masukan')
            elif cak_a and not (cak_a <= tgl_a <= cak_b):
                jalur_m = f'di luar cakupan masukan ({tgl_a}) — tidak divonis'
                luar_cakupan = True
            else:
                jalur_m = 'TIDAK ADA ENTRI'
                cacat.append(f'TIDAK ADA ENTRI PENJADWAL HIDUP untuk uuid {uuid} '
                             f'pada {tgl_a}, yang ADA DI DALAM cakupan masukan '
                             f'{cak_a} s.d. {cak_b}')
        else:
            prov = (entri.get('providers') or [{}])[0]
            st = prov.get('status')
            tgl = entri['publicationDate']['dateTime']
            lampau = datetime.fromisoformat(tgl) < sekarang
            if entri.get('draft'):
                jalur_m = f'DRAF {tgl[:16]} — tidak tayang'
            elif st == 'PUBLISHED':
                jalur_m = f'SUDAH TAYANG {tgl[:16]}'
            elif lampau:
                jalur_m = f'MATI — {st} pada {tgl[:16]}, tanggal sudah lewat'
            else:
                jalur_m = f'HIDUP — {st} pada {tgl[:16]}'
            # Mengikuti keadaan.py: catatan kedua atas satu kenyataan diadu
            # dengan penjadwal, bukan dipercaya (butir aa).
            tgl_a = (m.get('tanggal_tayang') or '')[:16]
            if tgl_a and tgl_a != tgl[:16]:
                cacat.append(f'SLOT BASI di antrean.json — tanggal_tayang '
                             f'{tgl_a}, penjadwal {tgl[:16]}')

        pid = m.get('vidiq_postId')
        if not pid:
            jalur_v = 'tidak dipakai'
        elif jej in vidiq_jejaring:
            jalur_v = f'HIDUP — draf {str(pid)[:8]}'
        else:
            jalur_v = (f'MATI — sambungan {jej} tidak ada di vidIQ '
                       f'(draf {str(pid)[:8]} tidak dapat menayangkan apa pun)')

        hidup_m = jalur_m.startswith('HIDUP')
        hidup_v = jalur_v.startswith('HIDUP')
        # Ditambahkan 1 Jan 2027 sore. Keadaan SUDAH TAYANG sudah dikenali dan
        # DICETAK sejak modul ini dibangun (27 Des), tetapi tidak pernah
        # diteruskan ke vonis: gerbang di bawah hanya menanyakan 'HIDUP', dan
        # untaian 'SUDAH TAYANG' tidak diawali 'HIDUP'. Akibatnya materi yang
        # BENAR-BENAR SUDAH TERBIT divonis 'TIDAK DAPAT TAYANG' — vonis paling
        # meyakinkan yang mungkin dan sepenuhnya terbalik. Bentuknya butir s
        # arah menandai-yang-patuh, pada label yang ditulis tetapi tidak
        # dijadikan syarat (bandingkan bendera --irama, butir cc).
        selesai_m = jalur_m.startswith('SUDAH TAYANG')
        if selesai_m:
            ket.append('sudah tayang — tidak menuntut jalur hidup')
        if not selesai_m and not luar_cakupan and not hidup_m and not hidup_v:
            cacat.append('TIDAK DAPAT TAYANG — tidak satu pun jalurnya hidup')

        # --- butir x nomor 2 dan 3: teks diadu antar-jalur ---------------------
        t_antrean, sumber = _teks_antrean(m)
        if t_antrean is None:
            cacat.append(sumber)
        else:
            n_a = len(t_antrean)
            ket.append(f'antrean {n_a} kar')
            if entri is not None and not entri.get('draft'):
                t_live = (entri.get('text') or '').rstrip('\n')
                n_l = len(t_live)
                ket.append(f'penjadwal {n_l} kar')
                if n_l != n_a:
                    cacat.append(
                        f'SELISIH TEKS ANTAR-JALUR {abs(n_l - n_a)} karakter — '
                        f'berkas antrean {n_a}, entri penjadwal {n_l}; '
                        'keduanya menggambarkan materi yang sama')
                if jej == 'instagram':
                    la, sa = _butir5(t_antrean)
                    ll, sl = _butir5(t_live)
                    if la != ll:
                        cacat.append(
                            'VONIS BUTIR 5 BERLAWANAN ANTAR-JALUR — '
                            f"berkas antrean {'lolos' if la else 'MELANGGAR: ' + sa}, "
                            f"entri penjadwal {'lolos' if ll else 'MELANGGAR: ' + sl}")
                    elif not ll:
                        cacat.append(f'butir 5 MELANGGAR pada kedua jalur: {sl}')

        baris.append(f'  [{jej}] {nama}')
        baris.append(f'      metricool : {jalur_m}')
        baris.append(f'      vidiq     : {jalur_v}')
        if ket:
            baris.append('      teks      : ' + ' | '.join(ket))
        if cacat:
            temuan += 1
            for c in cacat:
                baris.append('      TEMUAN    : ' + c)
        else:
            baris.append('      vonis     : bersih')
    return baris, temuan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--antrean', default=os.path.join(IG2, 'antrean.json'))
    ap.add_argument('--jadwal', nargs='*', default=[],
                    help='keluaran getScheduledPosts, satu atau beberapa berkas')
    ap.add_argument('--vidiq-jejaring', default='',
                    help='jejaring yang BENAR-BENAR tersambung di vidIQ pada '
                         'putaran ini, dipisah koma, dari vidiq_social_account_list. '
                         'Kosong berarti tidak satu pun.')
    ap.add_argument('--sekarang', default=None)
    a = ap.parse_args()

    if not a.jadwal:
        print('JALUR TIDAK DAPAT DIPERIKSA — tidak ada keluaran getScheduledPosts '
              'lewat --jadwal. Tanpa itu kehidupan jalur Metricool tidak terbaca, '
              'dan hasilnya TIDAK BOLEH dilaporkan sebagai bersih (butir o).')
        return 2

    antrean = json.load(open(a.antrean, encoding='utf-8'))
    jadwal = _muat_jadwal(a.jadwal)
    vj = {s.strip().lower() for s in a.vidiq_jejaring.split(',') if s.strip()}
    # Lihat catatan sama di kroscek.py: dateTime penjadwal polos, --sekarang
    # beroffset. Ditemukan 30 Des 2026 ketika keduanya dibandingkan.
    sekarang = datetime.fromisoformat(a.sekarang) if a.sekarang else datetime.now()
    if sekarang.tzinfo is not None:
        sekarang = sekarang.replace(tzinfo=None)

    cak = _cakupan(jadwal)
    print(f'JALUR TAYANG — {len(antrean["materi"])} sasaran antrean, '
          f'{len(jadwal)} entri penjadwal, '
          f'vidIQ hidup: {", ".join(sorted(vj)) if vj else "tidak satu pun"}')
    print(f'  cakupan masukan penjadwal : {cak[0]} s.d. {cak[1]}')
    print()
    baris, temuan = periksa(antrean, jadwal, vj, sekarang, cak)
    print('\n'.join(baris))
    print()
    if temuan:
        print(f'JALUR MENEMUKAN: {temuan} sasaran bermasalah')
        return 1
    print('JALUR BERSIH: setiap sasaran punya jalur hidup, dan teksnya sama '
          'pada setiap jalur yang memegangnya')
    return 0


if __name__ == '__main__':
    sys.exit(main())
