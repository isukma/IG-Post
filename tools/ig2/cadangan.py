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
         'banding.py', 'kuota.py', 'sumbu.py', 'sapu_media.py', 'cadangan.py',
         'kroscek.py', 'butir5.py', 'putaran.py', 'antrean.json', 'merah.py',
         'atasbawah.py', 'buku.json', 'tumpuk.py',
    'lapisan.py',
         # Ditambahkan 31 Des 2026 sore. patuh.py dipanggil putaran.py Langkah 11;
         # sama seperti jalur.py, daftar ini hanya membuktikan berkasnya ada.
         'patuh.py',
         # Ditambahkan 2 Jan 2027 sore. manual.py dipanggil putaran.py Langkah 12;
         # ia satu-satunya pemeriksa jalur manual Instagram, yang sejak keputusan
         # pemisahan ganjil-genap membawa tanggal genap dan tanggal 31.
         'manual.py',
         # Ditambahkan 27 Des 2026 sore. CATATAN butir s: keberadaan sebuah modul
         # di daftar ini BUKAN bukti ia dipanggil. jalur.py dipanggil oleh
         # putaran.py Langkah 8; daftar ini hanya membuktikan berkasnya ada.
         'jalur.py',
         # Ditambahkan 28 Des 2026 sore. keadaan.py dipanggil oleh putaran.py
         # Langkah 9; sama seperti jalur.py, daftar ini hanya membuktikan
         # berkasnya ada, bukan bahwa ia dipanggil (butir s).
         'keadaan.py',
         # Ditambahkan 29 Des 2026. uji.py adalah modul tampilan 19 Jan 2027
         # ("uji dijalankan di layar, hasilnya terlihat"); tanpa baris ini ia
         # hilang bersama kontainer, persis sebab daftar ini dibuat.
         'uji.py',
         # Ditambahkan 29 Des 2026 sore. berkas.py dipanggil oleh putaran.py
         # Langkah 10; sama seperti jalur.py dan keadaan.py, daftar ini hanya
         # membuktikan berkasnya ada, bukan bahwa ia dipanggil (butir s).
         'berkas.py',
         # Ditambahkan 31 Des 2026. Tiga modul TAMPILAN yang sudah dibangun
         # tetapi tidak pernah masuk daftar ini: jejak.py (28 Des, materi
         # 7 Jan), hitung.py (30 Des, materi 21 Jan) dan adu.py (31 Des,
         # materi 23 Jan). uji.py ditambahkan 29 Des dengan alasan yang
         # tepat — "tanpa baris ini ia hilang bersama kontainer" — dan
         # alasan itu berlaku sama pada ketiganya, tetapi hanya uji.py yang
         # dikerjakan. Jadi dua modul berdiri tiga dan satu putaran tanpa
         # pengaman, dan kalau salah satu dorongan gagal seperti 20 Des,
         # tidak ada pemeriksa yang akan menyebutkannya.
         'jejak.py', 'hitung.py', 'adu.py',
         # Ditambahkan 1 Jan 2027 pada hari ia dibangun, butir ee pegangan 2.
         # geser.py adalah modul tampilan 25 Jan 2027.
         'geser.py',
         # pindah.py adalah modul tampilan 27 Jan 2027, ditambahkan pada
         # hari ia dibangun sesuai butir ee pegangan 2.
         'pindah.py',
]
def _akar():
    """Akar repositori, dicari dengan NAIK sampai ketemu `.git`.

    Ditambahkan 1 Januari 2027, butir gg. Sebelumnya baris ini berbunyi
    `DIR = 'tools/ig2'`, yaitu jalan RELATIF terhadap direktori kerja, tanpa
    satu pun pemeriksaan. Ia benar hanya bila modul ini dipanggil dari akar
    repositori. Dipanggil dari `tools/ig2` -- yaitu dari tempat modulnya
    sendiri berada, dan tempat `putaran.py` wajar dijalankan -- ia mencari
    `tools/ig2/tools/ig2` dan melaporkan KEDUA PULUH DELAPAN modul wajib
    HILANG, padahal tidak satu pun hilang. Itu bentuk butir ee pada modul yang
    justru menjadi kata terakhir tentang "pekerjaan putaran sampai ke
    repositori": vonis yang keras, terbaca seperti temuan, dan seluruhnya
    menunjuk arah yang salah.

    Arah sebaliknya lebih berbahaya lagi dan karena itu disebut: direktori
    kerja mana pun yang kebetulan memuat `tools/ig2` akan MELULUSKAN
    pemeriksaan ini atas pohon yang bukan repositori -- kelulusan yang tidak
    dapat gagal, yang menurut butir o bukan kelulusan.
    """
    d = os.path.dirname(os.path.abspath(__file__))
    while True:
        if os.path.isdir(os.path.join(d, '.git')):
            return d
        induk = os.path.dirname(d)
        if induk == d:
            return None
        d = induk


AKAR = _akar()
DIR = os.path.join(AKAR, 'tools', 'ig2') if AKAR else 'tools/ig2'


def _git(*a):
    # cwd=AKAR supaya jawaban git berbicara tentang repositori ini, bukan
    # tentang direktori kerja yang kebetulan berlaku (butir gg).
    r = subprocess.run(['git', *a], capture_output=True, text=True,
                       cwd=AKAR or None)
    return r.returncode, (r.stdout + r.stderr).strip()


def periksa(tambahan=()):
    temuan = []

    # 0. HEAD harus menunjuk cabang, bukan lepas (detached).
    #    Inilah sebab sesungguhnya hilangnya pekerjaan 20 Desember 2026, dan ia
    #    tidak menimbulkan satu pun pesan galat: kontainer putaran dimulai dalam
    #    keadaan HEAD LEPAS, `git pull --rebase origin main` tidak
    #    memulihkannya, commit mendarat pada HEAD lepas, lalu
    #    `git push origin main` mendorong cabang `main` SETEMPAT yang tidak
    #    berubah dan menjawab "Everything up-to-date" dengan kode keluar 0.
    #    Pekerjaannya ada, commit-nya ada, dorongannya "berhasil", dan tidak ada
    #    satu pun yang sampai ke GitHub. Pembetulannya:
    #        C=$(git rev-parse HEAD); git checkout main
    #        git merge --ff-only $C; git push origin main
    kode, cabang = _git('symbolic-ref', '-q', '--short', 'HEAD')
    if kode != 0 or not cabang:
        temuan.append('HEAD LEPAS (detached): commit tidak akan ikut '
                      '`git push origin main`; pindahkan ke cabang main dulu')
    elif cabang != 'main':
        temuan.append(f'cabang sekarang "{cabang}", bukan main')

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
    kode, keluar = _git('status', '--porcelain', '--', 'tools', 'media')
    if keluar:
        for baris in keluar.splitlines():
            temuan.append(f'BELUM DI-COMMIT: {baris.strip()}')

    # 4. main lokal sama dengan origin/main. Commit tanpa push sama saja hilang,
    #    karena kontainer putaran berikutnya hanya melihat origin.
    #    Ditanyakan langsung ke peladen dengan ls-remote, BUKAN ke ref
    #    origin/main setempat: `git fetch origin main` memperbarui FETCH_HEAD
    #    dan pada sebagian versi git tidak memperbarui ref itu, sehingga
    #    pemeriksaan ini akan melapor "belum terdorong" pada commit yang
    #    sebenarnya sudah terdorong. Ketahuan pada ujinya sendiri, 21 Des 2026.
    kode, lokal = _git('rev-parse', 'HEAD')
    kode2, keluar2 = _git('ls-remote', 'origin', 'refs/heads/main')
    jauh = keluar2.split()[0] if kode2 == 0 and keluar2.split() else ''
    if kode == 0 and jauh and lokal != jauh:
        temuan.append(f'BELUM TERDORONG ke origin/main: '
                      f'HEAD {lokal[:7]} vs origin/main {jauh[:7]}')
    elif not jauh:
        temuan.append('TIDAK DAPAT MEMBACA origin/main; pencadangan tidak terbukti')

    return temuan


if __name__ == '__main__':
    # Praperiksa, pola butir ee: akar yang tidak ketemu dilaporkan sebagai
    # SEBAB PEMANGGILAN dengan kode keluar 3, bukan sebagai 28 modul hilang.
    if AKAR is None:
        print('AKAR BUKAN REPOSITORI: tidak ada `.git` di atas %s.'
              % os.path.dirname(os.path.abspath(__file__)))
        print('SEBAB PEMANGGILAN, BUKAN SEBAB KEADAAN. Nol vonis berlaku.')
        raise SystemExit(3)
    t = periksa(sys.argv[1:])
    if t:
        print('CADANGAN TIDAK SELAMAT — %d temuan:' % len(t))
        for x in t:
            print('  -', x)
        raise SystemExit(1)
    print('CADANGAN SELAMAT: %d modul wajib ada, terlacak git, '
          'tidak ada perubahan tertinggal, dan HEAD sama dengan origin/main.'
          % (len(WAJIB) + len(sys.argv[1:])))
    print('akar: %s' % AKAR)
