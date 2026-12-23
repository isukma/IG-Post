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

AKAR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IG2 = os.path.join(AKAR, 'tools', 'ig2')
BATAS_RESMI, SASARAN_KERJA, BATAS_TAGAR, BATAS_TAG = 2200, 2150, 30, 20

LULUS, TEMUAN, MANGKIR = 'LULUS', 'TEMUAN', 'TIDAK DIJALANKAN'
KOSONG = 'TIDAK BERLAKU'


class Langkah:
    def __init__(self, kode, nama):
        self.kode, self.nama, self.vonis, self.baris = kode, nama, MANGKIR, []

    def catat(self, s):
        self.baris.append(s)

    def putus(self, ada_temuan):
        self.vonis = TEMUAN if ada_temuan else LULUS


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
                           ('--sekarang', args.sekarang)):
        if nilai:
            cmd += [bendera, nilai]
    kode, keluaran = _jalan(cmd)
    L.catat(keluaran.rstrip())
    L.putus(kode != 0)
    return L


def langkah_kuota(args):
    L = Langkah('2', 'kuota.py — anggaran kuota tayang paket Free')
    if not args.jadwal:
        L.catat('tidak ada keluaran getScheduledPosts yang diberikan lewat --jadwal')
        return L
    kode, keluaran = _jalan([sys.executable, os.path.join(IG2, 'kuota.py')] + args.jadwal)
    L.catat(keluaran.rstrip())
    L.putus(kode != 0)
    return L


def langkah_caption(antrean):
    """Sapu caption terhadap JALUR YANG BENAR-BENAR AKAN TAYANG, bukan terhadap
    teks yang tersimpan di entri penjadwal yang sudah gagal."""
    L = Langkah('3', 'sapu caption jalur tayang — karakter, tagar, tanda @')
    if antrean is None:
        L.catat('tidak ada berkas antrean')
        return L
    temuan = False
    for m in antrean['materi']:
        jalur = os.path.join(AKAR, m['caption'])
        if not os.path.exists(jalur):
            L.catat(f"  {m['nama']}: BERKAS CAPTION HILANG — {m['caption']}")
            temuan = True
            continue
        s = open(jalur, encoding='utf-8').read().rstrip('\n')
        n, tagar = len(s), len(re.findall(r'#\w+', s))
        tag = len(re.findall(r'(?<![\w.])@\w', s))
        surel = re.findall(r'[\w.+-]+@[\w.-]+\.\w+', s)
        cacat = []
        if n > BATAS_RESMI:
            cacat.append(f'LEWAT BATAS RESMI {BATAS_RESMI}')
        elif n > SASARAN_KERJA:
            cacat.append(f'di atas sasaran kerja {SASARAN_KERJA}')
        if tagar > BATAS_TAGAR:
            cacat.append(f'tagar lewat {BATAS_TAGAR}')
        if tag > BATAS_TAG:
            cacat.append(f'tag @ lewat {BATAS_TAG}')
        if surel:
            cacat.append('ADA ALAMAT SUREL, dibaca Instagram sebagai tag akun: ' + ', '.join(surel))
        if m.get('suara_ai') and 'suara buatan AI' not in s:
            cacat.append('PERNYATAAN SUARA AI TIDAK DITEMUKAN')
        if n > BATAS_RESMI or surel or (m.get('suara_ai') and 'suara buatan AI' not in s) \
           or tagar > BATAS_TAGAR or tag > BATAS_TAG:
            temuan = True
        L.catat(f"  {m['nama']}: {n} kar, {tagar} tagar, {tag} tag@"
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
            if not h.get('palet_lolos'):
                cacat.append('warna dominan di luar palet')
            if gugus:
                cacat.append('GUGUS LUAR PALET: ' + json.dumps(gugus, default=str))
            if h.get('jenis') == 'gambar' and not h.get('jpeg_lolos'):
                cacat.append('BUKAN JPEG')
            if h.get('jenis') == 'video' and h.get('integritas') != 'LOLOS':
                cacat.append(f"INTEGRITAS {h.get('integritas')}")
            if cacat:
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
    L.putus(kode != 0)
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jadwal', nargs='*', default=[])
    ap.add_argument('--antrean', default=os.path.join(IG2, 'antrean.json'))
    ap.add_argument('--mulai')
    ap.add_argument('--sampai')
    ap.add_argument('--sekarang')
    ap.add_argument('--keluar', default='sapu_out')
    ap.add_argument('--lewati-media', action='store_true',
                    help='lewati langkah 4 dan 5; keduanya dilaporkan TIDAK DIJALANKAN, bukan LULUS')
    args = ap.parse_args()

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
        print(f'\n  {len(gagal)} langkah tidak lulus. Yang TIDAK DIJALANKAN tidak boleh '
              'dilaporkan sebagai bersih.')
        sys.exit(1)
    print('\n  Ketujuh langkah lulus atau tidak berlaku; nol yang tidak dijalankan.')
    sys.exit(0)


if __name__ == '__main__':
    main()
