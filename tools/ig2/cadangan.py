"""cadangan.py — memastikan pekerjaan satu putaran BENAR-BENAR sampai ke repositori.

Dibangun 21 Desember 2026. Sebabnya satu kejadian, bukan kekhawatiran:
putaran 20 Desember sore menyatakan dua perbaikan selesai dan "Commit 3328da2,
terdorong ke main". Pada putaran 21 Desember pagi commit itu TIDAK ADA pada
main (`git cat-file -t 3328da2` -> fatal), berkas caption yang diklaim
dicadangkan tidak ada di `tools/ig2/caption/`, dan perbaikan `sapu_gambar()`
tidak ada di dalam `sapu_media.py`. Perbaikan isinya selamat hanya karena
kebetulan: draf vidIQ disimpan di sisi peladen, bukan di kontainer.

Bagian 1 butir 8 dokumen aturan teknis sudah mewajibkan pencadangan hari itu
juga. Yang belum ada adalah PEMERIKSAANNYA. Tanpa pemeriksaan, "sudah
dicadangkan" adalah pernyataan yang tidak dapat gagal -- persis bentuk celah
yang Bagian 2 butir k melarangnya.

Pakai, pada akhir setiap putaran, SESUDAH commit dan push:
    python3 tools/ig2/cadangan.py
    python3 tools/ig2/cadangan.py <modul-baru.py> [...]

Keluar dengan kode 1 bila ada yang tidak selamat.
"""
import os, subprocess, sys

WAJIB = ['brand.py', 'chat.py', 'tunjuk.py', 'alur.py', 'bed.py', 'kartu.py',
         'banding.py', 'kuota.py', 'sumbu.py', 'sapu_media.py', 'cadangan.py']
DIR = 'tools/ig2'


def _git(*a):
    r = subprocess.run(['git', *a], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def periksa(tambahan=()):
    temuan = []

    # 1. Modul wajib ada sebagai berkas.
    for m in list(WAJIB) + list(tambahan):
        if not os.path.exists(os.path.join(DIR, os.path.basename(m))):
            temuan.append(f'HILANG dari {DIR}: {os.path.basename(m)}')

    # 2. Modul wajib ada DI DALAM commit, bukan hanya di pohon kerja.
    #    Inilah yang gagal 20 Desember: berkasnya pernah ada, commit-nya tidak.
    kode, keluar = _git('ls-files', DIR)
    terlacak = {os.path.basename(p) for p in keluar.splitlines()}
    for m in list(WAJIB) + list(tambahan):
        b = os.path.basename(m)
        if os.path.exists(os.path.join(DIR, b)) and b not in terlacak:
            temuan.append(f'BELUM DILACAK git (tidak akan ikut push): {b}')

    # 3. Tidak ada perubahan yang belum di-commit di bawah tools/ atau media/.
    kode, keluar = _git('status', '--porcelain', 'tools', 'media')
    if keluar:
        for baris in keluar.splitlines():
            temuan.append(f'BELUM DI-COMMIT: {baris.strip()}')

    # 4. main lokal sama dengan origin/main. Commit tanpa push sama saja hilang,
    #    karena kontainer putaran berikutnya hanya melihat origin.
    _git('fetch', 'origin', 'main')
    kode, lokal = _git('rev-parse', 'HEAD')
    kode2, jauh = _git('rev-parse', 'origin/main')
    if kode == 0 and kode2 == 0 and lokal != jauh:
        kode3, depan = _git('rev-list', '--count', 'origin/main..HEAD')
        temuan.append(f'BELUM TERDORONG ke origin/main: {depan} commit '
                      f'(HEAD {lokal[:7]} vs origin/main {jauh[:7]})')

    return temuan


if __name__ == '__main__':
    t = periksa(sys.argv[1:])
    if t:
        print('CADANGAN TIDAK SELAMAT — %d temuan:' % len(t))
        for x in t:
            print('  -', x)
        raise SystemExit(1)
    print('CADANGAN SELAMAT: %d modul wajib ada, terlacak git, '
          'tidak ada perubahan tertinggal, dan HEAD sama dengan origin/main.'
          % (len(WAJIB) + len(sys.argv[1:])))
