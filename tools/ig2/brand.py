# -*- coding: utf-8 -*-
"""Mesin render @15ukma. Palet dari Brand Kit Canva kAHZE4nGRXo.
Dibangun ulang 8 Desember 2026 dari spesifikasi dokumen sistem desain."""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30

# BAGIAN 4 dokumen sistem desain. Jangan mengarang warna lain.
MERAH   = "#C82224"
HIJAU   = "#1E6350"
HITAM   = "#0D0D0B"
PUTIH   = "#FAFAFA"
# turunan untuk keterbacaan di atas hitam
HIJAU_T = "#56C4A6"
MERAH_T = "#E84842"
ORANYE  = "#E8982A"
ABU     = "#8A8A86"

FDIR = "/mnt/skills/examples/canvas-design/canvas-fonts"
JUDUL = os.path.join(FDIR, "BricolageGrotesque-Bold.ttf")
TUBUH = os.path.join(FDIR, "InstrumentSans-Regular.ttf")
TUBUH_B = os.path.join(FDIR, "InstrumentSans-Bold.ttf")
MONO  = os.path.join(FDIR, "JetBrainsMono-Bold.ttf")

_fc = {}
def f(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

def kanvas(bg=PUTIH):
    return Image.new("RGB", (W, H), bg)

def ukur(d, teks, font):
    b = d.textbbox((0, 0), teks, font=font)
    return b[2] - b[0], b[3] - b[1]

def bungkus(d, teks, font, lebar):
    """Pecah teks menjadi baris yang muat pada lebar tertentu."""
    keluar = []
    for paragraf in teks.split("\n"):
        kata = paragraf.split()
        if not kata:
            keluar.append("")
            continue
        baris = kata[0]
        for k in kata[1:]:
            coba = baris + " " + k
            if d.textlength(coba, font=font) <= lebar:
                baris = coba
            else:
                keluar.append(baris)
                baris = k
        keluar.append(baris)
    return keluar

def blok(d, x, y, teks, font, warna, lebar, spasi=1.18, align="left"):
    """Gambar paragraf terbungkus. Kembalikan y setelah blok."""
    lh = int(font.size * spasi)
    for baris in bungkus(d, teks, font, lebar):
        if align == "center":
            bx = x + (lebar - d.textlength(baris, font=font)) / 2
        else:
            bx = x
        d.text((bx, y), baris, font=font, fill=warna)
        y += lh
    return y

def blok_tinggi(d, teks, font, lebar, spasi=1.18):
    return len(bungkus(d, teks, font, lebar)) * int(font.size * spasi)

def tanda_air(img, warna=None):
    """@15ukma kecil di kiri bawah."""
    d = ImageDraw.Draw(img)
    if warna is None:
        warna = ABU
    d.text((64, H - 86), "@15ukma", font=f(MONO, 26), fill=warna)
    return img

def alis(d, teks, warna=MERAH, y=120, x=64):
    """Label mono kecil di atas judul."""
    d.text((x, y), teks, font=f(MONO, 30), fill=warna)

def pita_bawah(img, teks, bg=HITAM, fg=PUTIH, tinggi=None):
    """Strip teks di bagian bawah layar."""
    d = ImageDraw.Draw(img)
    font = f(TUBUH_B, 44)
    lebar = W - 128
    th = blok_tinggi(d, teks, font, lebar)
    # ruang bawah disisakan supaya tanda air tidak bertumpuk dengan teks
    tinggi = tinggi or (th + 180)
    d.rectangle([0, H - tinggi, W, H], fill=bg)
    d.rectangle([0, H - tinggi, 12, H], fill=MERAH)
    blok(d, 64, H - tinggi + 48, teks, font, fg, lebar)
    return img


# ---------- LIMA GAYA BINGKAI PEMBUKA (Bagian 5) ----------

def gaya_kartu(teks_putih, teks_aksen=None, bg=HITAM, aksen=HIJAU_T, ukuran=92, bawah=None):
    """Pernyataan penuh layar satu warna."""
    img = kanvas(bg)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, ukuran)
    lebar = W - 128
    baris = bungkus(d, teks_putih, font, lebar)
    baris_a = bungkus(d, teks_aksen, font, lebar) if teks_aksen else []
    lh = int(font.size * 1.16)
    total = (len(baris) + len(baris_a)) * lh
    y = (H - total) // 2 - 120
    for b in baris:
        d.text((64, y), b, font=font, fill=PUTIH if bg == HITAM else HITAM)
        y += lh
    for b in baris_a:
        d.text((64, y), b, font=font, fill=aksen)
        y += lh
    if bawah:
        pita_bawah(img, bawah)
    return tanda_air(img)

def gaya_angka(angka, teks, bg=HITAM, warna_angka=MERAH_T, bawah=None):
    """Satu angka raksasa memenuhi layar."""
    img = kanvas(bg)
    d = ImageDraw.Draw(img)
    fa = f(JUDUL, 620)
    bb = d.textbbox((0, 0), str(angka), font=fa)
    wa, ha = bb[2] - bb[0], bb[3] - bb[1]
    font = f(JUDUL, 78)
    lebar = W - 128
    th = blok_tinggi(d, teks, font, lebar)
    jarak = 120
    atas = (H - (ha + jarak + th)) // 2
    d.text(((W - wa) / 2 - bb[0], atas - bb[1]), str(angka), font=fa, fill=warna_angka)
    blok(d, 64, atas + ha + jarak, teks, font,
         PUTIH if bg == HITAM else HITAM, lebar, align="center")
    if bawah:
        pita_bawah(img, bawah)
    return tanda_air(img)


def gaya_pita(teks_putih, teks_aksen=None, label="PERINGATAN"):
    """Latar hitam, pita peringatan merah diagonal."""
    img = kanvas(HITAM)
    tape = Image.new("RGBA", (1700, 150), (0, 0, 0, 0))
    td = ImageDraw.Draw(tape)
    td.rectangle([0, 0, 1700, 150], fill=MERAH)
    fm = f(MONO, 46)
    x = 30
    while x < 1700:
        td.text((x, 48), label + "  /", font=fm, fill=PUTIH)
        x += int(td.textlength(label + "  /", font=fm)) + 60
    tape = tape.rotate(-14, expand=True, resample=Image.BICUBIC)
    img.paste(tape, (-120, 300), tape)
    d = ImageDraw.Draw(img)
    font = f(JUDUL, 96)
    lebar = W - 128
    baris = bungkus(d, teks_putih, font, lebar)
    baris_a = bungkus(d, teks_aksen, font, lebar) if teks_aksen else []
    lh = int(font.size * 1.14)
    y = 1000
    for b in baris:
        d.text((64, y), b, font=font, fill=PUTIH)
        y += lh
    for b in baris_a:
        d.text((64, y), b, font=font, fill=MERAH_T)
        y += lh
    return tanda_air(img)

def gaya_bandingan(label_a, teks_a, label_b, teks_b):
    """Terbagi atas-bawah. Keliru merah di atas, Benar hijau di bawah."""
    img = kanvas(HITAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, H // 2, W, H], fill=PUTIH)
    font = f(JUDUL, 72)
    fp = f(MONO, 30)

    def pil(y, label, warna):
        tw = d.textlength(label, font=fp)
        d.rounded_rectangle([64, y, 64 + tw + 56, y + 54], radius=27, fill=warna)
        d.text((92, y + 13), label, font=fp, fill=PUTIH)

    pil(300, label_a, MERAH)
    blok(d, 64, 386, teks_a, font, PUTIH, W - 128)
    # panah merah di tengah
    cy = H // 2
    d.polygon([(W / 2 - 46, cy - 150), (W / 2 + 46, cy - 150), (W / 2 + 46, cy - 70),
               (W / 2 + 86, cy - 70), (W / 2, cy - 10), (W / 2 - 86, cy - 70),
               (W / 2 - 46, cy - 70)], fill=MERAH)
    pil(cy + 150, label_b, HIJAU)
    blok(d, 64, cy + 236, teks_b, font, HITAM, W - 128)
    return tanda_air(img, ABU)

def gaya_kuis(pertanyaan, isi_img, alis_teks="A atau B", bawah=None):
    """Layar terbagi: pertanyaan di atas, isi (mis. percakapan) di bawah."""
    img = kanvas(PUTIH)
    d = ImageDraw.Draw(img)
    alis(d, alis_teks, MERAH, y=118)
    blok(d, 64, 170, pertanyaan, f(JUDUL, 76), HITAM, W - 128)
    if isi_img is not None:
        img.paste(isi_img, (0, 300), isi_img if isi_img.mode == "RGBA" else None)
    if bawah:
        pita_bawah(img, bawah)
    return tanda_air(img)


# ---------- ALIRAN: bingkai langsung ke ffmpeg ----------

class Aliran:
    """Mengalirkan bingkai ke ffmpeg. Jangan menahan bingkai di memori:
    810 bingkai 1080x1920 RGBA kira-kira 6,7 GB dan prosesnya dibunuh."""

    def __init__(self, keluaran, fps=FPS, audio=None, crf=21):
        self.keluaran = keluaran
        self.fps = fps
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{W}x{H}", "-r", str(fps), "-i", "-"]
        if audio:
            cmd += ["-i", audio]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
                "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.0",
                "-movflags", "+faststart"]
        if audio:
            cmd += ["-c:a", "aac", "-b:a", "128k", "-shortest"]
        cmd += [keluaran]
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def tulis(self, img, detik):
        """Tulis satu gambar selama sekian detik."""
        data = img.convert("RGB").tobytes()
        for _ in range(max(1, int(round(detik * self.fps)))):
            self.p.stdin.write(data)

    def tulis_bingkai(self, img):
        self.p.stdin.write(img.convert("RGB").tobytes())

    def tutup(self):
        self.p.stdin.close()
        rc = self.p.wait()
        if rc != 0:
            raise RuntimeError(f"ffmpeg gagal, kode {rc}")
        return self.keluaran


def periksa(berkas):
    """Verifikasi integritas berkas keluaran."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", berkas, "-f", "null", "-"],
                       capture_output=True, text=True)
    if r.returncode != 0 or r.stderr.strip():
        raise RuntimeError(f"berkas rusak: {berkas}\n{r.stderr}")
    return True
