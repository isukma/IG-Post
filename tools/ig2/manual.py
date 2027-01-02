#!/usr/bin/env python3
"""manual.py — memeriksa materi JALUR MANUAL Instagram.

Sejak keputusan pemisahan ganjil-genap 2 Januari 2027, tanggal GENAP dan
tanggal 31 tidak dijadwalkan di Metricool: materinya dirender, dicadangkan
ke repositori, lalu diposting sendiri oleh pemilik akun. Materi itu karena
itu TIDAK PERNAH muncul di getScheduledPosts, sehingga kesebelas langkah
putaran.py — yang seluruhnya membaca antrean.json atau penjadwal — tidak
menyentuhnya sama sekali.

Keputusan itu Butir 4 menyatakan materi manual "tidak boleh lebih longgar
daripada materi terjadwal". Tanpa modul ini pernyataan tersebut adalah
kelulusan yang tidak dapat gagal (Bagian 2 butir o), dan pada hari modul
ini dibangun ia memang sudah menyembunyikan satu pelanggaran: caption
2 Januari menuliskan "Narasi memakai suara AI." dan bukan kalimat yang
diwajibkan Aturan Format butir 9.

Kelas vonis mengikuti modul sejenis:
  0  bersih
  1  TEMUAN
  2  VONIS DITAHAN — cakupan masukan tidak utuh (butir t)
  3  SEBAB PEMANGGILAN — akar bukan repositori / berkas tidak ada (butir ee)
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

KALIMAT_AI = "Konten ini menggunakan suara buatan AI."
SASARAN_KERJA = 2150
BATAS_RESMI = 2200
BATAS_TAGAR = 30
BATAS_TAG_AT = 20
RUJUKAN_KATA = ("rujukan", "sumber", "sources", "dasar hukum")
TINJAU_KATA = ("ditinjau", "checked", "diakses", "diperiksa")
RAW = "https://raw.githubusercontent.com/isukma/ig-post/main/media/"


def akar_repo():
    """Naik dari letak skrip sampai ketemu .git (butir gg)."""
    p = Path(__file__).resolve()
    for d in [p.parent, *p.parents]:
        if (d / ".git").exists():
            return d
    return None


def ffprobe(berkas):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,codec_name,width,height,r_frame_rate",
         "-show_entries", "format=duration,size", "-of", "json", str(berkas)],
        capture_output=True, text=True)
    if out.returncode != 0:
        return None
    return json.loads(out.stdout)


def integritas(berkas):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(berkas), "-f", "null", "-"],
                         capture_output=True, text=True)
    return out.returncode == 0 and not out.stderr.strip()


def baca_paket(p):
    """Ambil nama berkas media dan tanggal dari kepala berkas panduan."""
    teks = p.read_text(encoding="utf-8")
    m = re.search(r"^\s*Berkas\s*:\s*(\S+)", teks, re.M)
    return (m.group(1) if m else None), teks


def periksa_satu(tgl, paket, akar, entri_jadwal, cakupan):
    """Kembalikan (daftar temuan, daftar keterangan)."""
    temuan, ket = [], []
    media_nama, teks_paket = baca_paket(paket)
    if not media_nama:
        temuan.append(f"{tgl}: berkas panduan tidak menyebut nama berkas media")
        return temuan, ket

    # ---- berkas media ---------------------------------------------------
    media = akar / "media" / media_nama
    if not media.exists():
        temuan.append(f"{tgl}: berkas media TIDAK ADA — {media_nama}")
        return temuan, ket

    pr = ffprobe(media)
    if pr is None:
        temuan.append(f"{tgl}: ffprobe gagal membaca {media_nama}")
        return temuan, ket

    vid = next((s for s in pr["streams"] if s.get("codec_type") == "video"), None)
    aud = next((s for s in pr["streams"] if s.get("codec_type") == "audio"), None)
    dur = float(pr["format"]["duration"])
    byt = int(pr["format"]["size"])

    if not vid or (vid["width"], vid["height"]) != (1080, 1920):
        temuan.append(f"{tgl}: dimensi bukan 1080x1920 — "
                      f"{vid['width']}x{vid['height']}" if vid else f"{tgl}: tanpa aliran video")
    if vid and vid.get("r_frame_rate") != "30/1":
        temuan.append(f"{tgl}: laju bingkai bukan 30 fps — {vid.get('r_frame_rate')}")
    if vid and vid.get("codec_name") != "h264":
        temuan.append(f"{tgl}: kodek video bukan H.264 — {vid.get('codec_name')}")
    if aud and aud.get("codec_name") != "aac":
        temuan.append(f"{tgl}: kodek audio bukan AAC — {aud.get('codec_name')}")
    if not 20 <= dur <= 30:
        temuan.append(f"{tgl}: durasi {dur:.2f} dtk di luar pita 20–30 dtk")
    if byt >= 6 * 1024 * 1024:
        temuan.append(f"{tgl}: ukuran {byt} bita di atas 6 MB")
    if not integritas(media):
        temuan.append(f"{tgl}: integritas ffmpeg TIDAK LOLOS — {media_nama}")

    # alamat raw wajib huruf kecil (Bagian 1 butir 7)
    if media_nama != media_nama.lower():
        temuan.append(f"{tgl}: nama berkas memuat huruf besar — raw akan 404")
    if RAW + media_nama not in teks_paket:
        temuan.append(f"{tgl}: berkas panduan tidak memuat alamat raw huruf kecil yang benar")

    # ---- caption --------------------------------------------------------
    capdir = akar / "tools" / "ig2" / "caption" / "manual"
    kand = sorted(capdir.glob("*.txt")) if capdir.exists() else []
    tag = tgl[8:10] + _bulan_slug(tgl)
    cap = next((c for c in kand if tag in c.name.lower()), None)
    if cap is None:
        temuan.append(f"{tgl}: caption manual TIDAK DITEMUKAN di caption/manual/")
        return temuan, ket

    s = cap.read_text(encoding="utf-8").rstrip("\n")
    n = len(s)
    tagar = len(re.findall(r"#\w+", s))
    tagat = len(re.findall(r"(?<![\w.])@[A-Za-z0-9._]+", s))
    ket.append(f"{tgl}: caption {cap.name} — {n} kar, {tagar} tagar, {tagat} tag @, "
               f"media {dur:.2f} dtk / {byt} bita")

    if n > BATAS_RESMI:
        temuan.append(f"{tgl}: caption {n} kar MELEWATI batas resmi {BATAS_RESMI}")
    elif n > SASARAN_KERJA:
        temuan.append(f"{tgl}: caption {n} kar di atas sasaran kerja {SASARAN_KERJA}")
    if tagar > BATAS_TAGAR:
        temuan.append(f"{tgl}: {tagar} tagar melewati batas {BATAS_TAGAR}")
    if tagat > 0:
        temuan.append(f"{tgl}: caption memuat {tagat} tanda @ — Instagram membacanya "
                      f"sebagai tag akun orang lain")

    # Aturan Format butir 9 / Pemeriksaan 5 butir b.
    # Pada jalur manual tidak ada bendera instagramData.isAiGenerated yang
    # dapat diadu, sehingga caption adalah SATU-SATUNYA pembawa pernyataan.
    if aud is not None:
        if KALIMAT_AI not in s:
            longgar = re.search(r"(?i)suara\s+AI|suara\s+buatan|AI\s+voice", s)
            temuan.append(
                f"{tgl}: caption TANPA kalimat wajib \"{KALIMAT_AI}\"" +
                (f" — yang ada hanya rumusan longgar: \"{longgar.group(0)}\""
                 if longgar else " — tidak ada penyebutan suara AI sama sekali"))
        ket.append(f"{tgl}: aliran audio ADA, jadi pernyataan suara AI wajib")
    else:
        ket.append(f"{tgl}: tanpa aliran audio, pernyataan suara AI tidak wajib")

    # Pemeriksaan 5 butir a — rujukan bertanggal tinjau.
    baris_ruj = [l for l in s.split("\n") if any(k in l.lower() for k in RUJUKAN_KATA)]
    punya_tinjau = any(
        any(k in l.lower() for k in TINJAU_KATA) and re.search(r"\d{4}|\d{1,2}\s+\w+", l)
        for l in baris_ruj)
    if not baris_ruj or not punya_tinjau:
        temuan.append(f"{tgl}: caption TANPA rujukan bertanggal tinjau")

    # Pemeriksaan 5 butir e — satu pertanyaan tertutup.
    if "?" not in s:
        temuan.append(f"{tgl}: caption TANPA pertanyaan di kolom komentar")

    # Aturan Format butir 5 — penyebutan satu orang yang harus dikirimi.
    b5 = subprocess.run([sys.executable, str(akar / "tools" / "ig2" / "butir5.py"), str(cap)],
                        capture_output=True, text=True)
    if b5.returncode != 0:
        temuan.append(f"{tgl}: butir 5 MELANGGAR — {b5.stdout.strip().splitlines()[-1:]}")
    else:
        ket.append(f"{tgl}: butir 5 lolos")

    # ---- dualisme: tanggal manual TIDAK boleh punya entri Instagram hidup
    if entri_jadwal is None:
        ket.append(f"{tgl}: dualisme TIDAK DIPERIKSA — tanpa --jadwal")
    elif tgl not in cakupan:
        ket.append(f"{tgl}: dualisme di luar cakupan masukan --jadwal")
    else:
        bentrok = [e for e in entri_jadwal
                   if e["tgl"] == tgl and e["jar"] == "instagram" and not e["draf"]]
        if bentrok:
            temuan.append(f"{tgl}: DUALISME — tanggal manual juga punya entri Instagram "
                          f"hidup di Metricool ({bentrok[0]['uuid']})")
        else:
            ket.append(f"{tgl}: nol entri Instagram di Metricool — dualisme tidak ada")

    return temuan, ket


def _bulan_slug(tgl):
    return ["jan", "feb", "mar", "apr", "mei", "jun",
            "jul", "agu", "sep", "okt", "nov", "des"][int(tgl[5:7]) - 1]


def hari_manual(d):
    """Tanggal genap, dan tanggal 31, adalah hari tayang jalur manual.

    Keputusan pemisahan ganjil-genap 2 Januari 2027 Butir 1. Tanggal 31 masuk
    jalur manual meskipun ganjil, karena 16 tanggal ganjil + 4 YouTube = 20,
    yaitu tepat batas paket Free tanpa cadangan dan melewati batas kerja 19.
    """
    return d.day % 2 == 0 or d.day == 31


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jadwal", help="berkas keluaran getScheduledPosts, untuk uji dualisme")
    ap.add_argument("--mulai", help="YYYY-MM-DD, batas bawah tanggal paket yang diperiksa")
    ap.add_argument("--sampai", help="YYYY-MM-DD, batas atas")
    ap.add_argument("--sekarang", help="YYYY-MM-DD[THH:MM], acuan hari ini")
    # Baku 2 = hari ini dan besok, dan angkanya diturunkan dari irama produksi
    # yang berlaku, bukan dipilih. Keputusan pemisahan ganjil-genap Butir 2:
    # materi tanggal genap D dirender putaran PAGI D-1. Monev berjalan 15.23,
    # yaitu SESUDAH putaran pagi, sehingga pada saat modul ini jalan paket
    # hari ini dan paket besok keduanya seharusnya sudah berdiri. Runway 3
    # akan menuntut paket yang menurut rencana baru dirender besok pagi —
    # temuan palsu setiap hari, bentuk yang butir q peringatkan.
    ap.add_argument("--runway", type=int, default=2,
                    help="berapa hari ke depan hari tayang manual wajib sudah punya paket")
    a = ap.parse_args()

    akar = akar_repo()
    if akar is None or not (akar / "media").exists():
        print("AKAR BUKAN REPOSITORI — SEBAB PEMANGGILAN, BUKAN SEBAB KEADAAN.")
        print("Nol vonis berlaku.")
        return 3
    print(f"MANUAL — jalur manual Instagram, akar {akar}")

    mdir = akar / "manual"
    if not mdir.exists():
        print("VONIS DITAHAN: direktori manual/ tidak ada.")
        return 2
    paket = sorted(mdir.glob("IG-MANUAL-*.txt"))
    if not paket:
        print("VONIS DITAHAN: nol berkas panduan IG-MANUAL-*.txt.")
        return 2

    entri, cakupan = None, set()
    if a.jadwal:
        d = json.loads(Path(a.jadwal).read_text(encoding="utf-8"))
        entri = []
        for e in d["data"]:
            t = e["publicationDate"]["dateTime"][:10]
            entri.append({"tgl": t, "jar": e["providers"][0]["network"],
                          "draf": bool(e.get("draft")), "uuid": e["uuid"]})
            cakupan.add(t)
        if cakupan:
            lo, hi = min(cakupan), max(cakupan)
            cakupan = {date.fromordinal(o).isoformat()
                       for o in range(date.fromisoformat(lo).toordinal(),
                                      date.fromisoformat(hi).toordinal() + 1)}
            print(f"  cakupan --jadwal: {lo} s.d. {hi}")

    temuan, ket, diperiksa, luar = [], [], 0, 0
    for p in paket:
        m = re.search(r"IG-MANUAL-(\d{4}-\d{2}-\d{2})", p.name)
        if not m:
            continue
        tgl = m.group(1)
        if (a.mulai and tgl < a.mulai) or (a.sampai and tgl > a.sampai):
            print(f"  {tgl}  di luar cakupan masukan")
            luar += 1
            continue
        t, k = periksa_satu(tgl, p, akar, entri, cakupan)
        temuan += t
        ket += k
        diperiksa += 1

    # ---- HARI TAYANG MANUAL TANPA PAKET -----------------------------------
    # Separuh yang menangkap hari terlewat. Tanpa ini modul hanya memeriksa
    # paket yang KEBETULAN ada, dan hari tayang manual yang materinya tidak
    # pernah dirender tidak menghasilkan temuan di mana pun: jalur manual
    # tidak terlihat oleh getScheduledPosts, jadi kroscek.py pun buta atasnya.
    ada_tgl = {re.search(r"(\d{4}-\d{2}-\d{2})", p.name).group(1)
               for p in paket if re.search(r"(\d{4}-\d{2}-\d{2})", p.name)}
    if a.sekarang:
        kini = date.fromisoformat(a.sekarang[:10])
    else:
        kini = date.today()
    print(f"\n  HARI TAYANG MANUAL, {kini.isoformat()} s.d. {a.runway - 1} hari ke depan:")
    for i in range(max(a.runway, 1)):
        d = date.fromordinal(kini.toordinal() + i)
        if not hari_manual(d):
            continue
        t = d.isoformat()
        if t in ada_tgl:
            tanda = "paket ADA"
            if i == 0:
                tanda += " — jam baku 10.00 WIB; apakah benar-benar diposting HANYA "
                tanda += "pemilik akun yang tahu, kode tidak dapat memeriksanya"
            print(f"    {t}  {tanda}")
        else:
            temuan.append(f"{t}: HARI TAYANG MANUAL TANPA PAKET — tidak ada "
                          f"manual/IG-MANUAL-{t}.txt, dan jalur manual tidak "
                          f"terlihat oleh kroscek.py maupun penjadwal")
            print(f"    {t}  PAKET TIDAK ADA")

    print()
    for k in ket:
        print(f"  . {k}")
    print(f"\n  diperiksa {diperiksa}, di luar cakupan {luar}, temuan {len(temuan)}")
    if temuan:
        print("\nMANUAL MENEMUKAN:")
        for t in temuan:
            print(f"  - {t}")
        return 1
    if diperiksa == 0:
        # Butir o: kelulusan yang tidak dapat gagal bukan kelulusan.
        print("\nNOL PAKET DIPERIKSA — seluruhnya di luar cakupan masukan.")
        print("Ini BUKAN vonis bersih atas jalur manual.")
        return 2
    print("\nMANUAL LULUS: setiap paket jalur manual memenuhi spesifikasi Reels,")
    print("batas caption, pernyataan suara AI, rujukan bertanggal tinjau,")
    print("pertanyaan komentar, butir 5, dan nol dualisme dengan Metricool.")
    print("\nTIDAK dikerjakan modul ini: butir d (tanpa wajah) dan palet — keduanya")
    print("dijalankan sapu_media.py atas berkas yang sama.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
