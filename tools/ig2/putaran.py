#!/usr/bin/env python3
"""putaran.py — satu perintah berkode keluar untuk seluruh pemeriksaan wajib satu putaran.

Sebabnya: butir 8 daftar keputusan 22 Desember 2026 mencatat tujuh langkah yang
berjalan di luar prompt tetap. Dua di antaranya sudah berupa perintah berkode
keluar (kroscek.py, cadangan.py); lima sisanya ada sebagai kode tetapi
PEMANGGILANNYA masih bergantung pada ingatan putaran. Kode yang ada tetapi tidak
dipanggil sama rapuhnya dengan pemeriksaan yang tidak ada — itu persis bentuk
kegagalan caption 14 Desember (lolos tiga kroscek berturut-turut).

Yang dilakukan modul ini: memanggil pemeriksaan yang sudah ada, menuntut
buktinya, dan GAGAL (kode keluar 1) kalau satu langkah tidak dijalankan — bukan
hanya kalau satu langkah menemukan pelanggaran. "Tidak dijalankan" dan "bersih"
dibedakan, karena selama ini keduanya terbaca sama di laporan putaran.

Yang TIDAK dapat dilakukan modul ini, dan harus dinyatakan apa adanya:
langkah tilik visual contact sheet menuntut mata. Modul ini hanya dapat
memastikan contact sheet-nya BENAR-BENAR DIBUAT pada jalan ini, bukan bahwa ada
yang melihatnya. Perbedaan itu dicetak pada laporannya, bukan disembunyikan.

Pemakaian:
  python3 tools/ig2/putaran.py --jadwal <keluaran getScheduledPosts>... \
      [--antrean tools/ig2/antrean.json] [--mulai YYYY-MM-DD] [--sampai YYYY-MM-DD] \
      [--sekarang YYYY-MM-DDTHH:MM] [--lewati-media] [--keluar sapu_out]
"""
import argparse, json, os, re, subprocess, sys, glob

def _cari_akar(mulai):
    """Akar repositori dicari dengan NAIK dari __file__ sampai ketemu .git.

    Jalan lama menghitungnya tiga tingkat di atas __file__ tanpa memeriksa
    apa pun, sehingga dari /home/claude/ig2/ ia menjawab /home — sebuah
    direktori yang ada, bukan repositori, dan setiap jalan berkas yang
    dibangun di atasnya menunjuk tempat yang salah TANPA satu pun galat.
    Butir ee.
    """
    d = mulai
    while True:
        if os.path.isdir(os.path.join(d, '.git')):
            return d
        induk = os.path.dirname(d)
        if induk == d:
            return None
        d = induk


AKAR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# IG2 dicari dari DIREKTORI putaran.py SENDIRI lebih dulu, baru dari AKAR.
# Sebelum 31 Des 2026 ia hanya dihitung dari AKAR, yaitu tiga tingkat di atas
# __file__ — benar HANYA bila putaran.py dipanggil dari salinan repositori
# `tools/ig2/`. Butir 8 Bagian 1 justru menempatkan mesin render di
# /home/claude/ig2/, dan dipanggil dari sana setiap jalan modul yang dibangun
# di bawah ini menunjuk /home/tools/ig2/ yang tidak ada. Lihat butir ee.
_DIRI = os.path.dirname(os.path.abspath(__file__))
IG2 = _DIRI if os.path.exists(os.path.join(_DIRI, 'kroscek.py')) \
    else os.path.join(AKAR, 'tools', 'ig2')
_AKAR_GIT = _cari_akar(_DIRI)
if _AKAR_GIT:
    AKAR = _AKAR_GIT
# Modul yang BENAR-BENAR dipanggil oleh jalan ini, bukan daftar modul wajib
# cadangan.py (butir s: keberadaan modul di repositori bukan bukti ia dipanggil).
MODUL_DIPANGGIL = ('kroscek.py', 'kuota.py', 'butir5.py', 'sapu_media.py',
                   'cadangan.py', 'jalur.py', 'keadaan.py', 'berkas.py',
                   'patuh.py', 'manual.py')
BATAS_RESMI, SASARAN_KERJA, BATAS_TAGAR, BATAS_TAG = 2200, 2150, 30, 20
# Batas resmi per jejaring. Angka Instagram dari IG User Media (Meta), angka
# YouTube dari YouTube Help "Edit video settings" — keduanya tercatat pada
# dokumen aturan teknis Bagian 1 butir 1 dan butir 10, bukan dari ingatan.
# Ditambahkan 23 Des 2026 sore: sebelum ini Langkah 3 memakai angka Instagram
# untuk apa pun yang ada di antrean. Selama antrean hanya berisi Instagram itu
# tidak terlihat; begitu Shorts YouTube masuk, pemeriksaannya akan mengukur
# aturan yang bukan aturannya — bentuk Bagian 2 butir k.
BATAS = {
    'instagram': {'teks': 2200, 'teks_kerja': 2150, 'judul': None, 'judul_kerja': None},
    'youtube':   {'teks': 5000, 'teks_kerja': 4800, 'judul': 100, 'judul_kerja': 70},
}

LULUS, TEMUAN, MANGKIR = 'LULUS', 'TEMUAN', 'TIDAK DIJALANKAN'
KOSONG = 'TIDAK BERLAKU'
# Ditambahkan 30 Des 2026. Sebelum ini setiap kode keluar bukan-nol menjadi
# TEMUAN, sehingga tiga keadaan yang sama sekali berbeda tercetak sama:
#   (a) pemeriksa berjalan dan MENEMUKAN sesuatu          -> TEMUAN
#   (b) pemeriksa MENAHAN vonisnya, kode 2 (pola butir t) -> tertukar jadi TEMUAN
#   (c) pemeriksa MATI di tengah jalan oleh galat Python  -> tertukar jadi TEMUAN
# (c) yang paling berbahaya: laporan putaran dapat mengutip "Langkah 1 TEMUAN"
# sementara pemeriksaan yang dinamainya tidak pernah selesai dijalankan.
# Itu bentuk MANGKIR yang menyamar sebagai TEMUAN — persis kebalikan dari
# alasan modul ini dibangun 23 Des (membedakan TIDAK DIJALANKAN dari LULUS).
GALAT = 'GALAT — MATI'
TERTAHAN = 'VONIS DITAHAN'
# Ditambahkan 31 Des 2026, butir ee. Python keluar dengan KODE 2 ketika
# berkas skripnya tidak ada — kode yang sama yang proyek ini pakai untuk
# "vonis ditahan". Jadi modul yang TIDAK ADA terbaca persis seperti modul
# yang sengaja menahan vonisnya karena masukannya tidak utuh, dan laporan
# putaran menyuruh "lengkapi masukannya" padahal masukannya tidak salah.
HILANG = 'MODUL TIDAK ADA'


class Langkah:
    def __init__(self, kode, nama):
        self.kode, self.nama, self.vonis, self.baris = kode, nama, MANGKIR, []

    def catat(self, s):
        self.baris.append(s)

    def putus(self, ada_temuan):
        self.vonis = TEMUAN if ada_temuan else LULUS

    def putus_kode(self, kode, keluaran):
        """Vonis dari kode keluar DAN dari jejak galat, bukan dari kode saja.

        Sebuah pemeriksa yang mati oleh galat Python juga keluar dengan kode 1,
        jadi kode keluar sendirian tidak dapat membedakannya dari temuan yang
        sah. Jejak galat diperiksa lebih dulu.
        """
        if "can't open file" in keluaran and 'No such file or directory' in keluaran:
            self.vonis = HILANG
        elif 'Traceback (most recent call last)' in keluaran:
            self.vonis = GALAT
        elif kode == 2:
            self.vonis = TERTAHAN
        else:
            self.vonis = TEMUAN if kode != 0 else LULUS


def _jalan(perintah):
    p = subprocess.run(perintah, capture_output=True, text=True)
    return p.returncode, (p.stdout or '') + (p.stderr or '')


def langkah_kroscek(args):
    L = Langkah('1', 'kroscek.py — lima pemeriksaan Langkah 0')
    if not args.jadwal:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat --jadwal')
        return L
    cmd = [sys.executable, os.path.join(IG2, 'kroscek.py')] + args.jadwal
    for bendera, nilai in (('--mulai', args.mulai), ('--sampai', args.sampai),
                           ('--sekarang', args.sekarang), ('--irama', args.irama)):
        if nilai:
            cmd += [bendera, nilai]
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    L.putus_kode(kode, keluaran)
    return L


def langkah_kuota(args):
    """Anggaran kuota paket Free, butir g.

    Ditambahkan 30 Des 2026 sore — --jadwal-kuota. kuota.py menuntut masukan
    yang mencakup TANGGAL 1 bulan berjalan (butir g: hitung PUBLISHED sejak
    tanggal 1, lintas jejaring), sedangkan --jadwal membawa jendela baku
    kroscek, yaitu 3 hari ke belakang. Jendela baku itu tidak pernah mencapai
    tanggal 1, sehingga sebelum hari ini Langkah 2 MENAHAN VONISNYA pada
    SETIAP putaran yang memakai jendela baku, dan satu-satunya cara memperoleh
    angka kuota adalah memanggil kuota.py terpisah dengan berkas lain — yaitu
    kembali bergantung pada ingatan putaran, bentuk butir y.

    Sejak sekarang berkas bulan penuh diberikan lewat --jadwal-kuota, dan bila
    bendera itu tidak diberikan, laporannya MENYEBUT bendera yang kurang,
    bukan hanya menyatakan cakupan tidak utuh.
    """
    L = Langkah('2', 'kuota.py — anggaran kuota tayang paket Free')
    berkas = args.jadwal_kuota or args.jadwal
    if not berkas:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat '
                '--jadwal maupun --jadwal-kuota')
        return L
    kode, keluaran = _jalan([sys.executable, os.path.join(IG2, 'kuota.py')] + berkas)
    L.catat(keluaran.rstrip())
    L.putus_kode(kode, keluaran)
    if L.vonis == TERTAHAN and not args.jadwal_kuota:
        L.catat('')
        L.catat('  SEBAB PEMANGGILAN, BUKAN SEBAB KEADAAN: Langkah 2 dijalankan '
                'dengan berkas --jadwal, yang membawa jendela baku kroscek (3 hari '
                'ke belakang) dan karena itu TIDAK PERNAH mencakup tanggal 1 bulan '
                'berjalan. Ambil getScheduledPosts mulai tanggal 1 bulan ini ke '
                'berkas tersendiri, lalu jalankan lagi dengan --jadwal-kuota '
                '<berkas itu>. Tanpa itu angka kuota tidak akan pernah terbit pada '
                'jalan ini, berapa kali pun putaran dijalankan.')
    return L


def _teks_materi(m):
    """Teks dan judul yang BENAR-BENAR akan tayang untuk materi ini.

    Instagram: berkas caption. YouTube: judul dan deskripsi dari berkas spec,
    karena di sanalah teks Shorts hidup. Mengembalikan (teks, judul, sumber)
    atau (None, None, alasan) kalau sumbernya tidak ada — dan 'tidak ada
    sumbernya' adalah TEMUAN, bukan kelulusan diam-diam.
    """
    if m.get('caption'):
        jalur = os.path.join(AKAR, m['caption'])
        if not os.path.exists(jalur):
            return None, None, f"BERKAS CAPTION HILANG — {m['caption']}"
        return open(jalur, encoding='utf-8').read().rstrip('\n'), None, m['caption']
    if m.get('spec'):
        jalur = os.path.join(AKAR, m['spec'])
        if not os.path.exists(jalur):
            return None, None, f"BERKAS SPEC HILANG — {m['spec']}"
        d = json.load(open(jalur, encoding='utf-8'))
        return d.get('description', ''), d.get('title', ''), m['spec']
    return None, None, 'materi tidak menunjuk berkas caption maupun spec'


def langkah_caption(antrean):
    """Sapu teks terhadap JALUR YANG BENAR-BENAR AKAN TAYANG, bukan terhadap
    teks yang tersimpan di entri penjadwal yang sudah gagal.

    Sejak 23 Des 2026 sore batasnya dipilih menurut kolom 'jejaring', dan judul
    YouTube ikut diukur. Sebelumnya setiap materi diukur dengan angka Instagram
    dan judul tidak pernah diukur sama sekali.
    """
    L = Langkah('3', 'sapu teks jalur tayang — karakter, judul, tagar, tanda @, butir 5')
    if antrean is None:
        L.catat('tidak ada berkas antrean')
        return L
    temuan = False
    for m in antrean['materi']:
        jej = (m.get('jejaring') or 'instagram').lower()
        bts = BATAS.get(jej)
        if bts is None:
            L.catat(f"  {m['nama']}: JEJARING '{jej}' TIDAK PUNYA BATAS TERCATAT — "
                    'batasnya wajib dicek ke dokumentasi resmi lebih dulu')
            temuan = True
            continue
        s_, judul, sumber = _teks_materi(m)
        if s_ is None:
            L.catat(f"  {m['nama']}: {sumber}")
            temuan = True
            continue
        n, tagar = len(s_), len(re.findall(r'#\w+', s_))
        tag = len(re.findall(r'(?<![\w.])@\w', s_))
        surel = re.findall(r'[\w.+-]+@[\w.-]+\.\w+', s_)
        cacat, ket, berat = [], [], False
        if n > bts['teks']:
            cacat.append(f"LEWAT BATAS RESMI {bts['teks']}")
            berat = True
        elif n > bts['teks_kerja']:
            cacat.append(f"di atas sasaran kerja {bts['teks_kerja']}")
        if bts['judul'] is not None:
            if judul is None:
                cacat.append('JUDUL TIDAK DITEMUKAN pada berkas spec')
                berat = True
            elif len(judul) > bts['judul']:
                cacat.append(f"JUDUL LEWAT BATAS RESMI {bts['judul']} ({len(judul)})")
                berat = True
            elif len(judul) > bts['judul_kerja']:
                cacat.append(f"judul di atas sasaran kerja {bts['judul_kerja']} ({len(judul)})")
        if tagar > BATAS_TAGAR:
            cacat.append(f'tagar lewat {BATAS_TAGAR}')
            berat = True
        if tag > BATAS_TAG:
            cacat.append(f'tag @ lewat {BATAS_TAG}')
            berat = True
        if surel and jej == 'instagram':
            cacat.append('ADA ALAMAT SUREL, dibaca Instagram sebagai tag akun: ' + ', '.join(surel))
            berat = True
        if m.get('suara_ai') and 'suara buatan AI' not in s_:
            cacat.append('PERNYATAAN SUARA AI TIDAK DITEMUKAN')
            berat = True
        # Butir 5 Aturan Format, dipanggil sebagai perintah berkode keluar.
        # Ditambahkan 24 Des 2026 sore, monev lintas platform. butir5.py dibangun
        # 22 Des justru supaya pegangan butir l berhenti bergantung pada ingatan,
        # dan cadangan.py menuntutnya sebagai modul wajib -- tetapi putaran.py,
        # satu-satunya jalan yang benar-benar dijalankan tiap putaran, TIDAK PERNAH
        # MEMANGGILNYA. Jadi butir 5 kembali bergantung pada ingatan persis seperti
        # sebelum 22 Des, hanya dengan modul yang terbukti ada di repositori.
        # Akibatnya terlihat hari ini: caption reel 1 Jan lolos Langkah 3 tanpa
        # butir 5 pernah diukur sama sekali.
        if jej == 'instagram' and m.get('caption'):
            _kap = os.path.join(AKAR, m['caption'])
            if not os.path.exists(_kap):
                cacat.append('BERKAS CAPTION TIDAK ADA untuk uji butir 5')
                berat = True
            else:
                _kode, _keluaran = _jalan([sys.executable, os.path.join(IG2, 'butir5.py'), _kap])
                _baris = [b for b in (_keluaran or '').strip().splitlines() if b.strip()]
                if _kode != 0:
                    _sebab = _baris[-1].split('MELANGGAR:')[-1].strip() if _baris else 'butir5.py gagal'
                    cacat.append('BUTIR 5 (satu orang yang harus dikirimi): ' + _sebab)
                    berat = True
                elif not any('LOLOS' in b for b in _baris):
                    cacat.append('butir5.py tidak memberi vonis — tidak boleh dibaca bersih')
                    berat = True
                else:
                    ket.append('butir 5 lolos')
        if berat:
            temuan = True
        rupa = f"{n} kar"
        if bts['judul'] is not None:
            rupa += f", judul {len(judul or '')} kar"
        rupa += f", {tagar} tagar, {tag} tag@"
        if ket:
            rupa += ', ' + '; '.join(ket)
        L.catat(f"  [{jej}] {m['nama']}: {rupa}"
                + ('  <-- ' + '; '.join(cacat) if cacat else '  bersih'))
    L.putus(temuan)
    return L


def langkah_media(antrean, keluar_dir):
    """Spesifikasi, integritas, JPEG, dan GUGUS warna di luar palet — cabang video
    maupun cabang gambar, keduanya, terhadap seluruh berkas antrean."""
    L = Langkah('4', 'sapu_media.py — spesifikasi, integritas, gugus warna luar palet')
    if antrean is None:
        L.catat('tidak ada berkas antrean')
        return L
    sys.path.insert(0, IG2)
    try:
        import sapu_media
    except Exception as e:                                  # pragma: no cover
        L.catat(f'sapu_media.py tidak dapat dimuat: {e}')
        return L
    temuan = False
    for m in antrean['materi']:
        for b in m['berkas']:
            jalur = os.path.join(AKAR, b)
            if not os.path.exists(jalur):
                L.catat(f'  {b}: BERKAS HILANG')
                temuan = True
                continue
            try:
                if jalur.lower().endswith(sapu_media.VIDEO):
                    h = sapu_media.sapu_video(jalur, keluar_dir)
                else:
                    h = sapu_media.sapu_gambar(jalur)
            except Exception as e:
                L.catat(f'  {b}: SAPUAN GAGAL — {e}')
                temuan = True
                continue
            gugus = h.get('gugus_berwarna_luar_palet') or []
            cacat = []
            # Palet Brand Kit mengikat Instagram. Kanal YouTube berbahasa Inggris
            # SENGAJA memvariasikan warna aksen antar-video (Aturan Format, catatan
            # penutup Bagian 4). Menegakkannya di sana menghasilkan temuan palsu,
            # yaitu pemeriksaan yang mengukur hal yang bukan aturannya.
            tegakkan_palet = m.get('palet', True)
            if not tegakkan_palet:
                cacat_palet = ['palet TIDAK BERLAKU pada jejaring ini, sengaja']
            else:
                cacat_palet = []
                if not h.get('palet_lolos'):
                    cacat_palet.append('warna dominan di luar palet')
                if gugus:
                    cacat_palet.append('GUGUS LUAR PALET: ' + json.dumps(gugus, default=str))
            cacat += cacat_palet
            if not tegakkan_palet:
                cacat_palet = []
            if h.get('jenis') == 'gambar' and not h.get('jpeg_lolos'):
                cacat.append('BUKAN JPEG')
            if h.get('jenis') == 'video' and h.get('integritas') != 'LOLOS':
                cacat.append(f"INTEGRITAS {h.get('integritas')}")
            if cacat_palet or (cacat and tegakkan_palet and cacat != ['palet TIDAK BERLAKU pada jejaring ini, sengaja']):
                temuan = True
            if h.get('jenis') == 'gambar' and not h.get('jpeg_lolos'):
                temuan = True
            if h.get('jenis') == 'video' and h.get('integritas') != 'LOLOS':
                temuan = True
            if h.get('jenis') == 'video':
                sp = h.get('spek') or {}
                rupa = (f"video {sp.get('lebar')}x{sp.get('tinggi')} "
                        f"{sp.get('durasi')}s {sp.get('fps')}fps {round((sp.get('byte') or 0)/1048576,2)}MB {sp.get('kodek')}/{sp.get('audio')} "
                        f"dominan {h.get('dominan')} luar palet {h.get('piksel_luar_palet_pct')}%")
            else:
                rupa = (f"gambar {h.get('format')} {h.get('dimensi')} {h.get('kb')}KB "
                        f"dominan {h.get('palet')}")
            L.catat(f"  {os.path.basename(b)}: {rupa}"
                    + ('  <-- ' + '; '.join(cacat) if cacat else '  bersih'))
    L.putus(temuan)
    return L


def langkah_tilik(antrean, keluar_dir):
    """Hanya memastikan contact sheet DIBUAT. Tidak dapat memastikan ada yang melihatnya.

    Cacat yang ditangkap uji A 23 Desember 2026 dan diperbaiki di sini: jalan
    pertamanya menyatakan LULUS ketika tidak ada satu pun video yang diperiksa,
    karena gelang pemeriksanya tidak pernah masuk. Itu persis bentuk kegagalan
    yang modul ini dibuat untuk mencegah, muncul di dalam modulnya sendiri.
    Sekarang: materi berjenis reel/video yang tidak memegang berkas video adalah
    TEMUAN, dan antrean yang memang tidak memuat video sama sekali dilaporkan
    TIDAK BERLAKU, bukan LULUS.
    """
    L = Langkah('5', 'contact sheet dibuat — BUKAN bukti sudah dilihat')
    if antrean is None:
        L.catat('tidak ada berkas antrean')
        return L
    temuan, diperiksa = False, 0
    for m in antrean['materi']:
        video = [b for b in m['berkas']
                 if b.lower().endswith(('.mp4', '.mov', '.m4v', '.webm'))]
        if not video:
            if str(m.get('jenis', '')).lower() in ('reel', 'video', 'trial_reel'):
                L.catat(f"  {m['nama']}: berjenis {m.get('jenis')} tetapi TIDAK MEMEGANG "
                        'BERKAS VIDEO sama sekali')
                temuan = True
            continue
        for b in video:
            diperiksa += 1
            dasar = os.path.splitext(os.path.basename(b))[0]
            cocok = glob.glob(os.path.join(keluar_dir, f'*{dasar}*'))
            if cocok:
                L.catat(f'  {dasar}: contact sheet ada — {os.path.basename(cocok[0])}')
            else:
                L.catat(f'  {dasar}: CONTACT SHEET TIDAK DIBUAT pada jalan ini')
                temuan = True
    L.catat('  CATATAN WAJIB: langkah ini hanya memeriksa bahwa lembarnya dibuat.')
    L.catat('  Apakah ada yang BENAR-BENAR melihatnya tidak dapat diperiksa oleh kode.')
    if temuan:
        L.vonis = TEMUAN
    elif diperiksa == 0:
        L.catat('  nol video pada antrean: tidak ada yang dapat ditilik')
        L.vonis = KOSONG
    else:
        L.catat(f'  {diperiksa} video, seluruh lembarnya dibuat pada jalan ini')
        L.vonis = LULUS
    return L


def langkah_keterambilan(antrean):
    L = Langkah('6', 'keterambilan alamat raw huruf kecil — HTTP 200')
    if antrean is None:
        L.catat('tidak ada berkas antrean')
        return L
    temuan = False
    for m in antrean['materi']:
        # Ditambahkan 23 Des 2026 sore. Carousel 15 Desember memegang sembilan
        # berkas tetapi hanya SATU alamat raw terdaftar, sehingga langkah ini
        # menguji satu dari sembilan dan tetap melapor LULUS — kelulusan yang
        # tidak dapat gagal untuk delapan berkas sisanya, bentuk butir k.
        if len(m['raw']) != len(m['berkas']):
            L.catat(f"  {m['nama']}: {len(m['berkas'])} berkas tetapi hanya "
                    f"{len(m['raw'])} alamat raw terdaftar — sisanya TIDAK TERUJI")
            temuan = True
        for u in m['raw']:
            if u != u.lower():
                L.catat(f'  {u}  <-- ALAMAT RAW TIDAK SELURUHNYA HURUF KECIL, akan 404')
                temuan = True
            kode, keluaran = _jalan(['curl', '-s', '-I', '-o', '/dev/null',
                                     '-w', '%{http_code} %{content_type}', u])
            if not keluaran.startswith('200'):
                L.catat(f'  {u} -> {keluaran.strip() or "gagal"}  <-- BUKAN HTTP 200')
                temuan = True
            else:
                L.catat(f'  {os.path.basename(u)} -> {keluaran.strip()}')
    L.putus(temuan)
    return L


def langkah_cadangan():
    L = Langkah('7', 'cadangan.py — pekerjaan putaran benar-benar sampai ke repositori')
    kode, keluaran = _jalan([sys.executable, os.path.join(IG2, 'cadangan.py')])
    L.catat(keluaran.rstrip())
    L.putus_kode(kode, keluaran)
    return L


def langkah_jalur(args):
    """jalur.py — butir x Bagian 2 sebagai perintah berkode keluar.

    Ditambahkan 27 Des 2026 sore, monev lintas platform. Butir x ditulis pagi ini
    dan TIDAK dijadikan kode pada putaran itu, sehingga sore harinya Langkah 3
    masih meluluskan dua materi yang jalur tayangnya sudah mati, dan Langkah 1
    serta Langkah 3 masih mencetak dua angka berlawanan untuk satu materi tanpa
    ada yang membandingkannya. Bentuknya butir s cacat kedua: di sana pemeriksa
    yang ada tidak pernah dipanggil; di sini pegangan yang ada tidak pernah
    menjadi pemeriksa. Langkah ini yang memanggilnya.

    --vidiq-jejaring WAJIB diisi dari vidiq_social_account_list putaran berjalan,
    bukan dari ingatan: kosong berarti tidak satu pun jejaring hidup di vidIQ.
    """
    L = Langkah('8', 'jalur.py — jalur tayang hidup dan teks diadu antar-jalur (butir x)')
    if not args.jadwal:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat --jadwal')
        return L
    cmd = [sys.executable, os.path.join(IG2, 'jalur.py'),
           '--antrean', args.antrean,
           '--vidiq-jejaring', args.vidiq_jejaring,
           '--jadwal'] + args.jadwal
    if args.sekarang:
        cmd += ['--sekarang', args.sekarang]
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    if kode == 2:
        return L
    L.putus_kode(kode, keluaran)
    return L


def langkah_keadaan(args):
    """keadaan.py — catatan KEDUA atas kenyataan yang sama ikut diadu (butir aa).

    Ditambahkan 28 Des 2026 sore, monev lintas platform. Butir x membuat
    jalur.py mengadu `antrean.json` dengan penjadwal. Tetapi kanal YouTube
    menyimpan catatan kedua — `shorts/state.json`, langkah 7 RUNBOOK-SHORTS —
    dan catatan itu tidak pernah sekali pun diadu. Pada putaran ini ketahuan ia
    masih mencatat slot 12/13/14 Des dan tiga post_id yang sudah mati, dua hari
    sesudah ketiga Shorts dijadwalkan ulang ke 1/2/3 Jan 2027. Tidak ada satu
    pun pemeriksaan yang dapat menemukannya — bentuk butir t pada berkas lain.

    Sesuai butir y pegangan 1, pegangannya dijadikan perintah pada putaran yang
    sama ia ditulis, bukan pada putaran berikutnya.
    """
    L = Langkah('9', 'keadaan.py — shorts/state.json diadu dengan penjadwal (butir aa)')
    if not args.jadwal:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat --jadwal')
        return L
    cmd = [sys.executable, os.path.join(IG2, 'keadaan.py'), '--jadwal'] + args.jadwal
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    if kode == 2:
        return L
    L.putus_kode(kode, keluaran)
    return L


def langkah_berkas(args):
    """berkas.py — media jalur tayang diadu dengan berkas antrean (butir n).

    Ditambahkan 29 Des 2026 sore, monev lintas platform. Butir n berlaku sejak
    20 Desember dan mewajibkan pemeriksaan dijalankan terhadap berkas yang akan
    dikirim OLEH JALUR ITU, karena Metricool menyalin medianya sendiri pada saat
    penjadwalan. Selama sembilan hari pegangan itu dikerjakan DENGAN TANGAN tiap
    putaran dan tidak pernah dijadikan perintah -- bentuk butir y.

    Akibatnya terbukti hari ini: antrean.json mencatat berkas reel izin baca SMS
    sebagai v2 (bersih palet), jalur.py melaporkan sasarannya HIDUP dan teksnya
    bersih, tetapi salinan Metricool entri 15 Jan 2027 ternyata berkas LAMA yang
    melanggar palet. jalur.py mengadu TEKS antar-jalur; tidak satu pun langkah
    mengadu MEDIA. Langkah ini yang memanggilnya.
    """
    L = Langkah('10', 'berkas.py — md5 media jalur tayang diadu dengan antrean (butir n)')
    if not args.jadwal:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat --jadwal')
        return L
    cmd = [sys.executable, os.path.join(IG2, 'berkas.py'), '--jadwal'] + args.jadwal
    if args.antrean:
        cmd += ['--antrean', args.antrean]
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    if kode == 2:
        return L
    L.putus_kode(kode, keluaran)
    return L


def langkah_patuh(args):
    """patuh.py — Pemeriksaan 5 kepatuhan isi dijadikan perintah.

    Ditambahkan 31 Des 2026 sore, monev lintas platform. Pemeriksaan 5 ada pada
    prompt tugas monev sejak putaran pertama, dengan butir a, b dan c disebut
    "temuan serius". Dua puluh putaran berjalan tanpa satu pun butirnya menjadi
    kode: Langkah 3 mengukur panjang teks, tagar, tanda @ dan butir 5 Aturan
    Format, dan tidak satu pun di antaranya butir Pemeriksaan 5. Yang
    mengerjakannya adalah ingatan putaran — bentuk butir y.

    Akibatnya terbukti pada putaran ini: pemeriksaan tangan dengan regex
    seadanya melahirkan dua temuan palsu berturut-turut (mencari 'http', lalu
    mencari untaian 'Rujukan') sebelum modulnya ada, dan keduanya menuntut
    perbaikan yang tidak perlu atas caption yang sebenarnya patuh.
    """
    L = Langkah('11', 'patuh.py — kepatuhan isi: rujukan, suara AI, pertanyaan (Pemeriksaan 5)')
    if not args.jadwal:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat --jadwal')
        return L
    cmd = [sys.executable, os.path.join(IG2, 'patuh.py'), '--jadwal'] + args.jadwal
    if args.antrean:
        cmd += ['--antrean', args.antrean]
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    if kode == 2:
        return L
    L.putus_kode(kode, keluaran)
    return L


def langkah_manual(args):
    """manual.py — jalur manual Instagram (Langkah 12).

    Ditambahkan 2 Januari 2027 sore, monev lintas platform. Keputusan
    pemisahan ganjil-genap pagi ini memindahkan SELURUH tanggal genap dan
    tanggal 31 ke jalur manual: dirender, dicadangkan, lalu diposting sendiri
    oleh pemilik akun. Materi itu tidak pernah muncul di getScheduledPosts,
    sehingga kesebelas langkah sebelumnya — yang seluruhnya membaca penjadwal
    atau antrean.json — tidak menyentuhnya sama sekali.

    Keputusan itu Butir 4 menyatakan materi manual "tidak boleh lebih longgar
    daripada materi terjadwal". Tanpa langkah ini pernyataan tersebut adalah
    kelulusan yang tidak dapat gagal (butir o), dan pada hari ia dibangun ia
    memang sudah menyembunyikan satu pelanggaran: caption 2 Januari memakai
    "Narasi memakai suara AI." dan bukan kalimat yang diwajibkan Aturan Format
    butir 9 — pada jalur manual caption adalah SATU-SATUNYA pembawa pernyataan
    itu, karena tidak ada bendera instagramData.isAiGenerated yang dapat diadu.
    """
    L = Langkah('12', 'manual.py — jalur manual Instagram: spesifikasi, caption, dualisme')
    cmd = [sys.executable, os.path.join(IG2, 'manual.py')]
    if args.jadwal:
        cmd += ['--jadwal'] + args.jadwal
    if getattr(args, 'sekarang', None):
        # Bendera yang ada wajib BENAR-BENAR diteruskan (butir cc).
        cmd += ['--sekarang', str(args.sekarang)[:10]]
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    if kode == 2:
        return L
    L.putus_kode(kode, keluaran)
    return L


def praperiksa():
    """Modul yang akan dipanggil diperiksa ADA sebelum satu langkah pun jalan.

    Butir ee. Tanpa ini, satu jalan yang salah menghasilkan sepuluh baris vonis
    yang seluruhnya berbicara tentang masukan, dan tidak satu pun menyebut bahwa
    modulnya memang tidak ada di sana.
    """
    if not os.path.isdir(os.path.join(AKAR, '.git')) or \
            not os.path.isdir(os.path.join(AKAR, 'media')):
        print(f'AKAR BUKAN REPOSITORI: {AKAR} tidak memuat .git dan media/.')
        print('SEBAB PEMANGGILAN, BUKAN SEBAB KEADAAN. Langkah 3 s.d. 7 dan 10')
        print('membangun jalan berkas di atas akar ini, jadi vonisnya akan')
        print('berbicara tentang pohon yang tidak ada. Jalankan putaran.py dari')
        print('salinan repositori: python3 tools/ig2/putaran.py ...')
        print('Tidak satu pun langkah dijalankan, dan tidak satu pun vonis berlaku.')
        sys.exit(3)
    kurang = [m for m in MODUL_DIPANGGIL if not os.path.exists(os.path.join(IG2, m))]
    if kurang:
        print(f'MODUL YANG DIPANGGIL TIDAK DITEMUKAN di {IG2}: ' + ', '.join(kurang))
        print('SEBAB PEMANGGILAN, BUKAN SEBAB KEADAAN. Jalankan putaran.py dari')
        print('salinan yang berisi modul-modul itu, atau salin modulnya ke sana.')
        print('Tidak satu pun langkah dijalankan, dan tidak satu pun vonis berlaku.')
        sys.exit(3)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jadwal', nargs='*', default=[])
    ap.add_argument('--jadwal-kuota', nargs='*', default=[],
                    help='keluaran getScheduledPosts MULAI TANGGAL 1 bulan '
                         'berjalan, khusus Langkah 2. Jendela baku --jadwal '
                         'tidak pernah mencapai tanggal 1, sehingga tanpa ini '
                         'vonis kuota selalu tertahan (butir g dan butir y).')
    ap.add_argument('--vidiq-jejaring', default='',
                    help='jejaring yang BENAR-BENAR tersambung di vidIQ pada putaran '
                         'ini, dipisah koma. Kosong berarti tidak satu pun.')
    ap.add_argument('--antrean', default=os.path.join(IG2, 'antrean.json'))
    ap.add_argument('--mulai')
    ap.add_argument('--sampai')
    ap.add_argument('--sekarang')
    # Irama tayang yang BERLAKU, bukan satu-tayang-per-hari. kroscek.py sudah
    # menerima --irama sejak flag itu dibuat, tetapi putaran.py tidak pernah
    # meneruskannya, sehingga hitungan hari kosong tiap putaran mengukur aturan
    # yang dicabut pemilik akun 28 Des 2026 — bentuk butir s cacat kedua
    # (kemampuan ada, jalan yang dijalankan tiap putaran tidak memanggilnya),
    # kali ini pada sebuah bendera, bukan sebuah modul. Ditutup 30 Des 2026.
    ap.add_argument('--irama', default='instagram=ganjil;youtube=2,10,18,26',
                    help='irama tayang yang berlaku; baku mengikuti keputusan '
                         'pemilik akun 28 Des 2026')
    ap.add_argument('--keluar', default='sapu_out')
    ap.add_argument('--lewati-media', action='store_true',
                    help='lewati langkah 4 dan 5; keduanya dilaporkan TIDAK DIJALANKAN, bukan LULUS')
    args = ap.parse_args()
    praperiksa()

    antrean = None
    if os.path.exists(args.antrean):
        antrean = json.load(open(args.antrean, encoding='utf-8'))

    langkah = [langkah_kroscek(args), langkah_kuota(args), langkah_caption(antrean)]
    if args.lewati_media:
        a, b = Langkah('4', 'sapu_media.py'), Langkah('5', 'contact sheet dibuat')
        a.catat('dilewati atas permintaan --lewati-media')
        b.catat('dilewati atas permintaan --lewati-media')
        langkah += [a, b]
    else:
        langkah.append(langkah_media(antrean, args.keluar))
        langkah.append(langkah_tilik(antrean, args.keluar))
    langkah.append(langkah_keterambilan(antrean))
    langkah.append(langkah_cadangan())
    langkah.append(langkah_jalur(args))
    langkah.append(langkah_keadaan(args))
    langkah.append(langkah_berkas(args))
    langkah.append(langkah_patuh(args))
    langkah.append(langkah_manual(args))

    for L in langkah:
        print(f'\n=== LANGKAH {L.kode} — {L.nama}: {L.vonis}')
        for b in L.baris:
            print(b)

    print('\n' + '=' * 68)
    print('RINGKASAN PUTARAN')
    gagal = []
    for L in langkah:
        print(f'  {L.kode}. {L.vonis:<16} {L.nama}')
        if L.vonis not in (LULUS, KOSONG):
            gagal.append(L)
    if gagal:
        mati = [L.kode for L in gagal if L.vonis == GALAT]
        print(f'\n  {len(gagal)} langkah tidak lulus. Yang TIDAK DIJALANKAN tidak boleh '
              'dilaporkan sebagai bersih.')
        if mati:
            print('  LANGKAH YANG MATI OLEH GALAT, BUKAN MENEMUKAN SESUATU: '
                  + ', '.join(mati) + ' — pemeriksaannya TIDAK selesai dijalankan '
                  'dan hasilnya tidak boleh dikutip sebagai temuan.')
        hilang = [L.kode for L in gagal if L.vonis == HILANG]
        if hilang:
            print('  LANGKAH YANG MODULNYA TIDAK ADA, BUKAN MENEMUKAN SESUATU DAN '
                  'BUKAN MENAHAN VONIS: ' + ', '.join(hilang) + f' — dicari di {IG2}. '
                  'SEBAB PEMANGGILAN, BUKAN SEBAB KEADAAN: masukannya tidak salah, '
                  'modulnya yang tidak ditemukan di jalan itu.')
        tertahan = [L.kode for L in gagal if L.vonis == TERTAHAN]
        if tertahan:
            print('  LANGKAH YANG MENAHAN VONISNYA, BUKAN MENEMUKAN SESUATU: '
                  + ', '.join(tertahan) + ' — masukannya tidak utuh, jadi angkanya '
                  'tidak boleh dibaca sebagai keadaan dan tidak boleh dikutip '
                  'sebagai temuan. Lengkapi masukannya, lalu jalankan lagi.')
        sys.exit(1)
    print('\n  Kesebelas langkah lulus atau tidak berlaku; nol yang tidak dijalankan.')
    sys.exit(0)


if __name__ == '__main__':
    main()
