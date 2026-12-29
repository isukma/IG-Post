#!/usr/bin/env python3
"""berkas.py — butir n Bagian 2 sebagai perintah berkode keluar.

Butir n sudah menetapkan sejak 20 Desember 2026 bahwa pemeriksaan spesifikasi
dan palet dijalankan terhadap berkas yang akan dikirim OLEH JALUR ITU, bukan
terhadap berkas di repositori, karena Metricool MENYALIN medianya sendiri pada
saat penjadwalan. Pegangan itu dikerjakan dengan tangan setiap putaran selama
sembilan hari dan TIDAK PERNAH dijadikan perintah -- yaitu persis bentuk
butir y: pegangan yang ditulis tetapi tidak dijadikan kode kembali bergantung
pada ingatan pemeriksa.

Akibatnya terbukti pada 29 Desember 2026 sore. antrean.json mencatat berkas
reel izin baca SMS sebagai `media/15ukma_12des_izinbacasms_v2.mp4`, dan
jalur.py melaporkan sasaran itu HIDUP dan teksnya bersih. Tetapi salinan
Metricool entri 15 Jan 2027 ternyata md5 10b3ea902321f786fa8c17acb8d1dfc1 --
IDENTIK dengan berkas LAMA yang melanggar palet (gugus amber #E49C24 seluas
0,40 % puncak), bukan dengan v2 (45fba50a798c5331cf621776893f5af5). Catatan
antrean menyebut v2, jalur tayang membawa yang lama, dan tidak satu pun
pemeriksaan membandingkan keduanya: jalur.py mengadu TEKS antar-jalur, tidak
pernah MEDIA.

Modul ini menutup lubang itu: untuk tiap sasaran antrean, md5 setiap salinan
media pada entri penjadwal yang hidup diadu dengan md5 berkas repositori yang
dicatat antrean.json.

Mengikuti pola kuota.py, sumbu.py, jalur.py dan keadaan.py: tanpa --jadwal ia
MENAHAN VONISNYA dengan kode keluar 2, karena kelulusan yang tidak dapat gagal
bukan kelulusan (butir o).

  python3 tools/ig2/berkas.py --jadwal <keluaran getScheduledPosts>...
"""
import argparse, hashlib, json, os, sys, urllib.request

IG2 = os.path.dirname(os.path.abspath(__file__))
AKAR = os.path.dirname(os.path.dirname(IG2))


def _md5_berkas(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def _md5_url(u, tunda=60):
    h = hashlib.md5()
    with urllib.request.urlopen(u, timeout=tunda) as r:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def _entri(jadwal):
    """uuid -> entri penjadwal, hanya yang bukan draf."""
    out = {}
    for p in jadwal:
        for berkas in p:
            d = json.load(open(berkas)) if isinstance(berkas, str) else berkas
            for e in d.get('data', []):
                if e.get('draft'):
                    continue
                out[str(e.get('uuid'))] = e
    return out


def periksa(jadwal_berkas, antrean_path=None, cetak=True):
    antrean_path = antrean_path or os.path.join(IG2, 'antrean.json')
    a = json.load(open(antrean_path))
    sasaran = a if isinstance(a, list) else a.get('sasaran', a.get('materi', []))

    entri = {}
    for b in jadwal_berkas:
        d = json.load(open(b))
        for e in d.get('data', []):
            if e.get('draft'):
                continue
            entri[str(e.get('uuid'))] = e

    temuan, divonis, luar = [], 0, 0
    baris = []
    for s in sasaran:
        nama = s.get('nama', '?')
        uuid = str(s.get('uuid_metricool', ''))
        repo = s.get('berkas', []) or []
        e = entri.get(uuid)
        if not uuid:
            temuan.append(f'{nama}: SASARAN TIDAK MENYEBUT uuid_metricool')
            baris.append((nama, 'TEMUAN', 'tanpa uuid_metricool'))
            continue
        if e is None:
            luar += 1
            baris.append((nama, 'di luar cakupan', f'uuid {uuid} tidak ada di berkas --jadwal'))
            continue
        media = e.get('media', []) or []
        if not repo:
            temuan.append(f'{nama}: SASARAN TIDAK MENYEBUT berkas repositori')
            baris.append((nama, 'TEMUAN', 'antrean tanpa daftar berkas'))
            continue
        if len(media) != len(repo):
            temuan.append(
                f'{nama}: JUMLAH BERKAS BERBEDA — penjadwal {len(media)}, antrean {len(repo)}')
            baris.append((nama, 'TEMUAN', f'jumlah {len(media)} vs {len(repo)}'))
            continue
        divonis += 1
        for i, (u, rp) in enumerate(zip(media, repo)):
            ap = os.path.join(AKAR, rp)
            if not os.path.exists(ap):
                temuan.append(f'{nama}: berkas repositori HILANG — {rp}')
                baris.append((nama, 'TEMUAN', f'repo hilang {rp}'))
                continue
            try:
                hm = _md5_url(u)
            except Exception as ex:
                temuan.append(f'{nama}: salinan penjadwal TIDAK DAPAT DIAMBIL — {ex}')
                baris.append((nama, 'TEMUAN', 'salinan tidak terambil'))
                continue
            hr = _md5_berkas(ap)
            if hm == hr:
                baris.append((nama, 'identik', f'{os.path.basename(rp)} {hr[:12]}'))
            else:
                temuan.append(
                    f'{nama}: MEDIA JALUR TAYANG BUKAN BERKAS YANG DICATAT ANTREAN — '
                    f'salinan penjadwal md5 {hm}, berkas antrean {rp} md5 {hr}')
                baris.append((nama, 'TEMUAN', f'md5 {hm[:12]} != {hr[:12]} ({os.path.basename(rp)})'))

    if cetak:
        print(f'BERKAS JALUR TAYANG — {len(sasaran)} sasaran antrean, {len(entri)} entri penjadwal')
        print()
        lebar = max((len(b[0]) for b in baris), default=10)
        for n, v, k in baris:
            print(f'  {n:<{lebar}}  {v:<16} {k}')
        print()
        print(f'  divonis {divonis}, di luar cakupan {luar}, temuan {len(temuan)}')
        print()
        if temuan:
            print(f'BERKAS MENEMUKAN: {len(temuan)} sasaran bermasalah')
            for t in temuan:
                print(f'  - {t}')
        else:
            print('BERKAS LULUS: setiap salinan media pada jalur tayang identik '
                  'dengan berkas repositori yang dicatat antrean.json.')
    return temuan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jadwal', nargs='*', default=[])
    ap.add_argument('--antrean', default=None)
    args = ap.parse_args()
    if not args.jadwal:
        print('VONIS DITAHAN: --jadwal tidak diberikan, sehingga tidak ada entri '
              'penjadwal yang dapat diadu. Kelulusan yang tidak dapat gagal bukan '
              'kelulusan (butir o).')
        return 2
    t = periksa(args.jadwal, args.antrean)
    return 1 if t else 0


if __name__ == '__main__':
    sys.exit(main())
