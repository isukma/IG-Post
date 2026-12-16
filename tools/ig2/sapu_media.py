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
        return {'berkas': os.path.basename(path), 'jenis': 'video', 'spek': spek,
                'integritas': 'LOLOS' if utuh else f'GAGAL: {pesan}',
                'bingkai': len(frames), 'dominan': dict(Counter(d[2] for d in doms)),
                'bingkai_luar_palet': len(jauh), 'piksel_luar_palet_pct': round(pct, 1),
                'palet_lolos': not jauh and pct <= AMBANG_PIKSEL,
                'contact_sheet': lembar, 'bingkai_di_lembar': dipakai}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def sapu_gambar(path):
    im = Image.open(path)
    fmt, sz = im.format, im.size
    c = Counter(im.convert('RGB').resize((270, max(1, round(270 * sz[1] / sz[0])))).getdata())
    dom = c.most_common(1)[0][0]
    nama, jarak = _dekat(dom)
    return {'berkas': os.path.basename(path), 'jenis': 'gambar', 'format': fmt,
            'dimensi': sz, 'rasio': round(sz[0] / sz[1], 3),
            'kb': round(os.path.getsize(path) / 1024),
            'dominan': dom, 'palet': nama, 'jarak': round(jarak, 1),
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
