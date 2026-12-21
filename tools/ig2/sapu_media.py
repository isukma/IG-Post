"""sapu_media.py — sapuan mundur aturan terhadap BERKAS media.

Dibangun 16 Desember 2026. Sebabnya: carousel November lolos sebulan penuh
dengan latar di luar palet dan baris kredensial, justru karena tidak ada satu
pun pemeriksaan yang MEMBUKA berkasnya. Sapu caption menjangkau teks; sampai
hari ini tidak ada yang menjangkau gambar dan video.

Prosedur lengkap di dokumen IG-15ukma-riset-desain-harian-dan-buku-tampilan
Bagian 7.

Pakai:
    python3 sapu_media.py <berkas-atau-direktori> [...]
Keluaran: spesifikasi, ukuran palet, dan contact sheet PNG untuk DILIHAT.
Langkah 3 (tilik visual) tidak dapat digantikan skrip ini; skrip hanya
menyiapkan lembarnya. Lihat lembarnya.
"""
import os, sys, glob, json, shutil, subprocess, tempfile
from collections import Counter
from PIL import Image

PALET = {'#C82224': (200, 34, 36), '#1E6350': (30, 99, 80),
         '#0D0D0B': (13, 13, 11), '#FAFAFA': (250, 250, 250)}
TOLERANSI = 60          # jarak euclid RGB yang masih dihitung "di dalam palet"
AMBANG_DOMINAN = 40     # dominan lebih jauh dari ini = bidang di luar palet
AMBANG_PIKSEL = 8.0     # persen piksel di luar palet yang masih wajar (antialias)
# --- ditambahkan 20 Desember 2026 ---
# Persentase total TIDAK menangkap bidang kecil berwarna di luar palet: amber
# #E8982A pada reel 12 Desember hanya menggeser angkanya 2,7 -> 2,6 persen,
# sehingga pengukuran lama menyatakan "palet_lolos: true" pada berkas yang
# monev manual 18 Desember justru menyatakan melanggar. Yang dilanggar adalah
# "warna di luar palet dipakai sebagai BIDANG", dan itu soal ADA atau TIDAK,
# bukan soal luas. Karena itu gugus warna dihitung satu per satu.
AMBANG_SATURASI = 0.25  # di bawah ini = turunan abu-abu netral, bukan bidang berwarna
AMBANG_GUGUS = 0.12     # persen luas SATU bingkai; sebesar ini sudah terlihat mata
AMBANG_RONA = 25        # derajat; lebih dekat dari ini ke rona palet = halo antialias
VIDEO = ('.mp4', '.mov', '.m4v')
GAMBAR = ('.jpg', '.jpeg', '.png')


def _dekat(rgb):
    nama, d2 = min(((k, sum((a - b) ** 2 for a, b in zip(rgb, v)))
                    for k, v in PALET.items()), key=lambda t: t[1])
    return nama, d2 ** 0.5


def _ffprobe(path):
    def q(args):
        r = subprocess.run(['ffprobe', '-v', 'error', *args, '-of', 'json', path],
                           capture_output=True, text=True)
        return json.loads(r.stdout or '{}')
    v = q(['-select_streams', 'v:0', '-show_entries',
           'stream=width,height,r_frame_rate,codec_name'])
    a = q(['-select_streams', 'a:0', '-show_entries',
           'stream=codec_name,sample_rate,channels'])
    f = q(['-show_entries', 'format=duration'])
    vs = (v.get('streams') or [{}])[0]
    aud = (a.get('streams') or [{}])[0]
    return {
        'lebar': vs.get('width'), 'tinggi': vs.get('height'),
        'fps': vs.get('r_frame_rate'), 'kodek': vs.get('codec_name'),
        'audio': aud.get('codec_name'), 'sample_rate': aud.get('sample_rate'),
        'kanal': aud.get('channels'),
        'durasi': round(float((f.get('format') or {}).get('duration', 0)), 2),
        'byte': os.path.getsize(path),
    }


def _utuh(path):
    """ffmpeg -f null - : berkas rusak akan berbunyi di sini, bukan saat tayang."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'null', '-'],
                       capture_output=True, text=True)
    return (r.returncode == 0 and not r.stderr.strip()), r.stderr.strip()[:300]


def _ukur(frames):
    doms, luar, total = [], 0, 0
    for fp in frames:
        c = Counter(Image.open(fp).convert('RGB').getdata())
        dom = c.most_common(1)[0][0]
        doms.append((os.path.basename(fp), dom, *_dekat(dom)))
        n = sum(c.values())
        total += n
        luar += n - sum(k for px, k in c.items() if _dekat(px)[1] <= TOLERANSI)
    return doms, (luar / total * 100 if total else 0.0)


def _rona_palet():
    import colorsys
    out = []
    for rgb in PALET.values():
        r, g, b = [v / 255 for v in rgb]
        h, sat, _ = colorsys.rgb_to_hsv(r, g, b)
        if sat >= AMBANG_SATURASI:            # hitam dan putih tidak punya rona
            out.append(h * 360)
    return out


_RONA_PALET = _rona_palet()


def _gugus(frames):
    """Gugus warna BERWARNA di luar palet, diukur sebagai LUAS PUNCAK PER BINGKAI.

    Dua kekeliruan yang dihindari di sini, keduanya ditemukan 20 Desember 2026
    ketika detektor ini diuji terhadap berkas yang monev manual 18 Desember
    sudah menyatakan melanggar:

    1. Persentase TOTAL mengencerkan bidang kecil. Amber #E8982A pada reel
       12 Desember hanya menggeser angka total 2,7 -> 2,6 persen.
    2. Rata-rata LINTAS BINGKAI mengencerkannya lagi: bidang yang hanya tampak
       pada sebagian durasi dibagi rata ke seluruh bingkai. Karena itu yang
       dipakai adalah luas PUNCAK pada bingkai mana pun, bukan rata-ratanya.

    Keluarannya BUKAN vonis, melainkan daftar yang harus ditilik dengan mata.
    Teks berwarna dan bidang berwarna sama-sama muncul di sini; yang
    membedakan keduanya hanya penilaian manusia terhadap contact sheet.
    """
    import colorsys
    puncak = {}
    for fp in frames:
        c = Counter(Image.open(fp).convert('RGB').getdata())
        n = sum(c.values()) or 1
        per_bingkai = Counter()
        for px, k in c.items():
            if _dekat(px)[1] <= TOLERANSI:
                continue
            r, g, b = [v / 255 for v in px]
            if colorsys.rgb_to_hsv(r, g, b)[1] < AMBANG_SATURASI:
                continue                      # abu-abu netral, bukan bidang berwarna
            rona = colorsys.rgb_to_hsv(r, g, b)[0] * 360
            if min(min(abs(rona - rp), 360 - abs(rona - rp)) for rp in _RONA_PALET) \
                    <= AMBANG_RONA:
                continue                      # halo antialias warna palet sendiri
            per_bingkai['#%02X%02X%02X' % tuple((v // 24) * 24 + 12 for v in px)] += k
        for hexs, k in per_bingkai.items():
            pct = k / n * 100
            if pct > puncak.get(hexs, 0):
                puncak[hexs] = pct
    return [{'warna': h, 'luas_puncak_pct': round(v, 2)}
            for h, v in sorted(puncak.items(), key=lambda x: -x[1])
            if v >= AMBANG_GUGUS]


def _lembar(frames, keluar, kolom=5, baris=2):
    """Contact sheet. Bukan formalitas: tampilan yang baru dibangun selalu
    menyimpan tiga sampai lima cacat tata letak pada percobaan pertama."""
    n = kolom * baris
    langkah = max(1, len(frames) // n)
    sel = frames[::langkah][:n] or frames[:n]
    w, h = Image.open(sel[0]).size
    sheet = Image.new('RGB', (w * kolom, h * baris), (40, 40, 40))
    for i, fp in enumerate(sel):
        sheet.paste(Image.open(fp), ((i % kolom) * w, (i // kolom) * h))
    sheet.save(keluar)
    return keluar, len(sel)


def sapu_video(path, keluar_dir, fps=1, lebar=270):
    tmp = tempfile.mkdtemp(prefix='sapu_')
    try:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf',
                        f'fps={fps},scale={lebar}:-1', f'{tmp}/f%03d.png'], check=True)
        frames = sorted(glob.glob(f'{tmp}/f*.png'))
        spek = _ffprobe(path)
        utuh, pesan = _utuh(path)
        doms, pct = _ukur(frames)
        tag = os.path.splitext(os.path.basename(path))[0]
        os.makedirs(keluar_dir, exist_ok=True)
        lembar, dipakai = _lembar(frames, os.path.join(keluar_dir, f'cs_{tag}.png'))
        jauh = [d for d in doms if d[3] > AMBANG_DOMINAN]
        gugus = _gugus(frames)
        return {'berkas': os.path.basename(path), 'jenis': 'video', 'spek': spek,
                'integritas': 'LOLOS' if utuh else f'GAGAL: {pesan}',
                'bingkai': len(frames), 'dominan': dict(Counter(d[2] for d in doms)),
                'bingkai_luar_palet': len(jauh), 'piksel_luar_palet_pct': round(pct, 1),
                'gugus_berwarna_luar_palet': gugus,
                'perlu_tilik_warna': bool(gugus),
                'palet_lolos': not jauh and pct <= AMBANG_PIKSEL,
                'contact_sheet': lembar, 'bingkai_di_lembar': dipakai}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def sapu_gambar(path):
    """Cabang gambar. Sejak 21 Desember 2026 menjalankan _gugus() yang SAMA
    dengan cabang video.

    Riwayatnya perlu dicatat supaya tidak terulang. Fungsi _gugus() dibangun
    20 Desember pagi justru untuk menangkap "warna di luar palet dipakai
    sebagai BIDANG", tetapi hanya dipanggil pada cabang video. Cabang gambar
    hanya membandingkan warna DOMINAN terhadap palet, sehingga ubin ikon atau
    lingkaran sorot di luar palet pada slide carousel tidak dapat tertangkap:
    dominannya tetap #0D0D0B dan palet_lolos tetap true. Monev 20 Desember
    sore menemukan dan memperbaikinya, TETAPI perbaikan itu tidak pernah
    sampai ke repositori -- commit 3328da2 yang diklaim tidak ada pada main,
    dan kontainer putaran berikutnya kosong. Dibangun ulang hari ini dan
    dicadangkan pada hari yang sama, sesuai Bagian 1 butir 8.
    """
    im = Image.open(path)
    fmt, sz = im.format, im.size
    kecil = im.convert('RGB').resize((270, max(1, round(270 * sz[1] / sz[0]))))
    c = Counter(kecil.getdata())
    dom = c.most_common(1)[0][0]
    nama, jarak = _dekat(dom)
    tmp = tempfile.mkdtemp(prefix='sapu_img_')
    try:
        fp = os.path.join(tmp, 'f001.png')
        kecil.save(fp)
        gugus = _gugus([fp])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return {'berkas': os.path.basename(path), 'jenis': 'gambar', 'format': fmt,
            'dimensi': sz, 'rasio': round(sz[0] / sz[1], 3),
            'kb': round(os.path.getsize(path) / 1024),
            'dominan': dom, 'palet': nama, 'jarak': round(jarak, 1),
            'gugus_berwarna_luar_palet': gugus,
            'perlu_tilik_warna': bool(gugus),
            'jpeg_lolos': fmt == 'JPEG', 'palet_lolos': jarak <= AMBANG_DOMINAN}


def sapu(target, keluar_dir='sapu_out'):
    jalur = []
    for t in target:
        if os.path.isdir(t):
            jalur += sorted(p for p in glob.glob(os.path.join(t, '*'))
                            if p.lower().endswith(VIDEO + GAMBAR))
        else:
            jalur.append(t)
    hasil = []
    for p in jalur:
        hasil.append(sapu_video(p, keluar_dir) if p.lower().endswith(VIDEO)
                     else sapu_gambar(p))
    return hasil


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit(2)
    for h in sapu(sys.argv[1:]):
        print(json.dumps(h, ensure_ascii=False, default=str))
    print('\nLangkah 3 belum selesai: BUKA setiap contact sheet dan lihat. '
          'Cari baris kredensial, wajah, logo merek, tangkapan layar nyata, '
          'nama orang, nomor rekening, nomor telepon.')
