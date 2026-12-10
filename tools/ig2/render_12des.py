# -*- coding: utf-8 -*-
"""Reels 12 Desember 2026 — 'Izin aplikasi membaca SMS'. PEMBANGUNAN ULANG.

Isi materi tetap sesuai antrean. Yang dibangun ulang adalah tampilannya,
karena 12, 13 dan 14 Desember ketiganya memakai tampilan layar pengaturan
dan itu melanggar mandat keberbedaan harian.

Tampilan diturunkan dari riset desain 10 Desember 2026, memakai modul baru
tunjuk.py (penunjuk menyusur). Delapan sumbu:
  A tumpukan bertingkat   B objek digambar      C dorong lambat + penunjuk
  D menyusur mengikuti objek   E satu kata      F putih-hitam
  G cepat di bawah 2 detik     H angka

Antarmuka digambar sendiri secara generik. Tidak ada logo, merek, nomor,
tangkapan layar pihak ketiga, maupun nama aplikasi nyata.
"""
import sys, os, subprocess, random
sys.path.insert(0, "/home/claude/ig2")
from PIL import ImageDraw
import brand as B
import tunjuk as T
from brand import f, JUDUL, TUBUH, TUBUH_B, MONO, W, H

SP = "/tmp/claude-0/-home-claude-ig-post/56e5c12e-ebba-53a9-aff8-da68767fd06e/scratchpad"
NARASI = SP + "/nar12.mp3"
BED = "/home/claude/ig2/bed_layar.wav"
KELUAR = "/home/claude/ig-post/media/15ukma_12des_izinbacasms.mp4"
TOTAL = 28.37
FPS = B.FPS

JEJAK = ["Setelan", "Aplikasi", "Izin", "SMS"]
BARIS = [("Senter", "senter", B.ORANYE),
         ("Edit Foto", "foto", B.HIJAU),
         ("Game", "game", B.MERAH),
         ("Pesan", "pesan", B.HITAM)]

TB = 136          # tinggi baris
GAP = 26


def tata(t):
    """Dorong lambat: tumpukan mendekat perlahan sepanjang video."""
    k = T.mulus(min(1.0, t / TOTAL))
    x = T._lerp(92, 64, k)
    y = T._lerp(452, 424, k)
    lebar = W - 2 * x
    return x, y, lebar


def y_baris(i, t):
    _, y0, _ = tata(t)
    return y0 + i * (TB + GAP)


# ---------- jalur penunjuk ----------
# (waktu, x, y, mendarat). Di antara dua titik, posisinya dilembutkan.
def _titik_jejak(i):
    """Perkiraan titik tengah remah ke-i, dihitung sekali saat impor."""
    import PIL.Image as _I
    d = ImageDraw.Draw(_I.new("RGB", (W, H)))
    fn = f(MONO, 34)
    x = 64
    for j, teks in enumerate(JEJAK):
        pw = d.textlength(teks, font=fn) + 40
        if j == i:
            return x + pw / 2, 150 + 31
        x += pw + 40
    return x, 181


JALUR = []
for i, tt in enumerate([3.92, 5.20, 6.32, 7.68]):
    jx, jy = _titik_jejak(i)
    JALUR.append((tt, jx, jy, 1.0))


def pos_penunjuk(t):
    """Posisi dan pendaratan penunjuk pada detik t.

    Penunjuk baru muncul setelah daftarnya ada. Pada tahap remah jejak,
    remah yang aktif sudah menjadi penanda sendiri; menaruh penunjuk dan
    label di atasnya membuat kata yang sama tercetak dua kali.
    """
    if t < 8.80:
        return None
    # tahap daftar
    _, y0, lebar = tata(t)
    x0, _, _ = tata(t)
    sx = x0 + lebar - 28 - 52      # titik tengah saklar
    tahap = [(8.80, 10.45, sx, y_baris(0, t) - 120, sx, y_baris(0, t) + TB / 2, 0.0, 0.6),
             (10.45, 13.25, sx, y_baris(0, t) + TB / 2, sx, y_baris(2, t) + TB / 2, 0.6, 0.6),
             (13.25, 15.20, sx, y_baris(2, t) + TB / 2, sx, y_baris(0, t) + TB / 2, 0.6, 1.0),
             (15.20, 19.80, sx, y_baris(0, t) + TB / 2, sx, y_baris(0, t) + TB / 2, 1.0, 1.0),
             (19.80, 21.30, sx, y_baris(0, t) + TB / 2, sx, y_baris(0, t) + TB / 2, 1.0, 1.0),
             (21.30, 22.70, sx, y_baris(1, t) + TB / 2, sx, y_baris(1, t) + TB / 2, 1.0, 1.0),
             (22.70, 24.20, sx, y_baris(2, t) + TB / 2, sx, y_baris(2, t) + TB / 2, 1.0, 1.0)]
    for a, b, xa, ya, xb, yb, ma, mb in tahap:
        if t < b:
            k = T.mulus((t - a) / max(0.01, b - a))
            return T._lerp(xa, xb, k), T._lerp(ya, yb, k), T._lerp(ma, mb, k)
    return None


def dicabut_pada(i, t):
    """Kapan tiap baris kehilangan izinnya. Baris Pesan tidak pernah dicabut."""
    if i == 3:
        return False
    return t >= (21.25, 22.65, 24.15)[i]


def jumlah(t):
    """Penghitung: berapa baris yang masih boleh membaca SMS."""
    if t < 10.45:
        return 0
    n = sum(1 for i in range(3) if t >= (10.45, 11.25, 12.35)[i])
    n -= sum(1 for i in range(3) if dicabut_pada(i, t))
    return max(0, n)


def bingkai(t, rnd):
    img = T.kanvas_terang()
    d = ImageDraw.Draw(img)

    # ---------- S1: bingkai pembuka berupa angka ----------
    if t < 3.90:
        if t < 2.88:
            # angka berputar: jumlahnya belum diketahui, dan memang itu intinya
            nilai = rnd.randint(0, 9) if int(t * 12) % 1 == 0 else 0
            nilai = (int(t * 11) * 7 + 3) % 10
            T.penghitung(d, nilai, "APLIKASI DI PONSEL ANDA", y=430, warna=B.MERAH)
        else:
            T.penghitung(d, "?", "APLIKASI DI PONSEL ANDA", y=430, warna=B.MERAH)
        fn = f(JUDUL, 86)
        for i, baris_t in enumerate(["yang boleh", "membaca SMS"]):
            tw = d.textlength(baris_t, font=fn)
            d.text(((W - tw) / 2, 900 + i * 104), baris_t, font=fn, fill=B.HITAM)
        return B.tanda_air(img)

    # ---------- remah jejak menu ----------
    aktif = None
    for i, tt in enumerate([3.92, 5.20, 6.32, 7.68]):
        if t >= tt:
            aktif = i
    T.jejak(d, 64, 150, JEJAK, aktif)

    # ---------- penghitung kecil ----------
    if t >= 8.80:
        n = jumlah(t)
        warna = B.MERAH if n > 0 else B.HIJAU
        fn = f(JUDUL, 150)
        teks = str(n)
        tw = d.textlength(teks, font=fn)
        d.text((W - 64 - tw, 236), teks, font=fn, fill=warna)
        fl = f(MONO, 30)
        d.text((64, 280), "BOLEH BACA SMS", font=fl, fill=T.REDUP)

    # ---------- rangka daftar, supaya layar tidak kosong selama remah ----------
    # Rangka tiap baris bertahan sampai baris itu sendiri muncul, supaya
    # tidak ada baris yang hilang lalu datang lagi.
    if t >= 3.92:
        x0, y0, lebar = tata(t)
        muncul_r = (10.45, 11.25, 12.35, 12.35)
        for i in range(4):
            if t >= muncul_r[i]:
                continue
            k = T.mulus(min(1.0, (t - 3.92 - i * 0.22) / 0.4))
            if k <= 0:
                continue
            yy = y_baris(i, t) + (1 - k) * 40
            d.rounded_rectangle([x0, yy, x0 + lebar, yy + TB], radius=26,
                                fill=T.KARTU, outline=T.GARIS, width=2)
            d.rounded_rectangle([x0 + 28, yy + 30, x0 + 104, yy + 106],
                                radius=22, fill=T.GARIS)
            d.rounded_rectangle([x0 + 160, yy + 54, x0 + 160 + 260, yy + 82],
                                radius=14, fill=T.GARIS)
            d.rounded_rectangle([x0 + lebar - 132, yy + 40, x0 + lebar - 28, yy + 96],
                                radius=28, fill=T.GARIS)

    # ---------- tumpukan baris ----------
    if t >= 8.80:
        x0, y0, lebar = tata(t)
        muncul = (10.45, 11.25, 12.35, 12.35)
        for i, (nama, jenis, warna) in enumerate(BARIS):
            if t < muncul[i]:
                continue
            # geser masuk singkat
            k = T.mulus(min(1.0, (t - muncul[i]) / 0.35))
            dy = (1 - k) * 46
            sorot = False
            p = pos_penunjuk(t)
            if p and abs(p[1] - (y_baris(i, t) + TB / 2)) < 50 and p[2] > 0.9:
                sorot = True
            T.baris(d, x0, y_baris(i, t) + dy, lebar, nama, jenis, warna,
                    tinggi=TB, dicabut=dicabut_pada(i, t), sorot=sorot)

    # ---------- S10: kode dari bank masuk tanpa diucapkan ----------
    if 15.20 <= t < 19.80:
        x0, y0, lebar = tata(t)
        by = y_baris(3, t) + TB + 90
        k = T.mulus(min(1.0, (t - 15.20) / 0.5))
        bw, bh = 560, 180
        bx = x0
        d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=28, fill=B.HITAM)
        d.text((bx + 34, by + 30), "PESAN MASUK", font=f(MONO, 30), fill=T.REDUP)
        fk = f(TUBUH_B, 44)
        d.text((bx + 34, by + 82), "Kode Anda:", font=fk, fill=B.PUTIH)
        # titik digambar, bukan diketik: glif bulat tidak ada di fonta ini
        dx = bx + 34 + d.textlength("Kode Anda:", font=fk) + 26
        for j in range(6):
            cx = dx + j * 36
            d.ellipse([cx, by + 98, cx + 20, by + 118], fill=B.PUTIH)
        # garis merah dari pesan ke baris aplikasi
        if t >= 16.00:
            kk = T.mulus(min(1.0, (t - 16.00) / 0.9))
            ax, ay = bx + bw / 2, by
            ty = y_baris(0, t) + TB / 2
            cy = T._lerp(ay, ty, kk)
            d.line([ax, ay, ax, cy], fill=B.MERAH, width=9)
            if kk > 0.95:
                d.polygon([(ax - 18, cy + 20), (ax + 18, cy + 20), (ax, cy - 10)], fill=B.MERAH)
        if t >= 17.60:
            fn = f(JUDUL, 76)
            tw = d.textlength("tanpa diucapkan", font=fn)
            d.text(((W - tw) / 2, by + bh + 64), "tanpa diucapkan", font=fn, fill=B.MERAH)

    # ---------- S12: senter tetap menyala ----------
    if 24.20 <= t < 26.96:
        x0, y0, lebar = tata(t)
        cy = y_baris(3, t) + TB + 130
        k = T.mulus(min(1.0, (t - 24.20) / 0.5))
        r = 120 * k
        d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], fill="#FFF3D6")
        T.ikon(d, W / 2 - 54, cy - 54, 108, "senter", B.ORANYE)
        fn = f(JUDUL, 76)
        tw = d.textlength("tetap menyala", font=fn)
        d.text(((W - tw) / 2, cy + 190), "tetap menyala", font=fn, fill=B.HIJAU)

    # ---------- S13: pertanyaan tertutup ----------
    if t >= 26.96:
        img = T.kanvas_terang()
        d = ImageDraw.Draw(img)
        fn = f(JUDUL, 92)
        for i, baris_t in enumerate(["Berapa yang", "Anda temukan?"]):
            tw = d.textlength(baris_t, font=fn)
            d.text(((W - tw) / 2, 700 + i * 112), baris_t, font=fn, fill=B.HITAM)
        fl = f(MONO, 40)
        teks = "tulis angkanya di komentar"
        tw = d.textlength(teks, font=fl)
        d.rounded_rectangle([(W - tw) / 2 - 32, 1010, (W + tw) / 2 + 32, 1086],
                            radius=38, fill=B.MERAH)
        d.text(((W - tw) / 2, 1026), teks, font=fl, fill=B.PUTIH)
        return B.tanda_air(img)

    # ---------- penunjuk menyusur, digambar paling atas ----------
    p = pos_penunjuk(t)
    if p and t < 26.96:
        px, py, m = p
        T.penunjuk(d, px, py, m)
        kata = None
        if t < 8.80:
            kata = JEJAK[aktif] if aktif is not None else None
        elif 13.25 <= t < 15.20:
            kata = "SMS"
        elif 19.80 <= t < 24.20:
            kata = "cabut"
        if kata:
            T.label_susur(d, px, py, kata.lower())

    return B.tanda_air(img)


def main():
    rnd = random.Random(12)
    n = int(round(TOTAL * FPS))
    sementara = SP + "/12des_mute.mp4"
    a = B.Aliran(sementara, fps=FPS)
    for i in range(n):
        a.tulis_bingkai(bingkai(i / FPS, rnd))
    a.tutup()
    B.periksa(sementara)

    # narasi + musik latar pelan
    if not os.path.exists(BED):
        import bed
        bed.buat(BED)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", sementara,
                    "-i", NARASI, "-i", BED,
                    "-filter_complex",
                    "[2:a]volume=0.16,atrim=0:%.2f[m];[1:a][m]amix=inputs=2:duration=first[a]" % TOTAL,
                    "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest",
                    KELUAR], check=True)
    B.periksa(KELUAR)
    print("selesai:", KELUAR)


if __name__ == "__main__":
    main()
