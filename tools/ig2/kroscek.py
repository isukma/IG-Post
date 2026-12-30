#!/usr/bin/env python3
"""kroscek.py — LANGKAH 0 sebagai kode, bukan sebagai ingatan antar-putaran.

Sebabnya dicatat pada putaran 22 Desember 2026. Kelima pemeriksaan Langkah 0
(a status ERROR, b sapu panjang caption, c tabrakan tanggal, d hari kosong,
e slot terlewat) selama ini dikerjakan dengan jq yang ditulis ulang dari
ingatan setiap putaran. Temuan 21 Desember membuktikan ingatan antar-putaran
adalah mata rantai paling rapuh: satu putaran penuh dinyatakan selesai padahal
tidak pernah sampai ke repositori. Modul ini membuat kelima pemeriksaan itu
satu perintah yang dapat gagal dengan kode keluar 1.

Pakai:
    python3 tools/ig2/kroscek.py keluaran1.json [keluaran2.json ...] \
        [--sampai 2026-12-31] [--mulai 2026-12-22] [--jejaring instagram]

Masukan: keluaran mentah getScheduledPosts, satu atau beberapa berkas, boleh
tumpang tindih — entri disaring per uuid.
"""
import sys, json, re, argparse
from datetime import date, timedelta, datetime

BATAS_RESMI = 2200      # IG User Media, Meta
SASARAN_KERJA = 2150    # sasaran kerja pemilik akun
BATAS_TAGAR = 30
BATAS_TAG_AT = 20


def muat(paths):
    entri = {}
    for p in paths:
        with open(p) as f:
            d = json.load(f)
        for it in d.get("data", []):
            entri[it["uuid"]] = it          # uuid tetap walau id berubah
    return sorted(entri.values(), key=lambda x: x["publicationDate"]["dateTime"])


def jejaring(it):
    pr = it.get("providers") or [{}]
    return pr[0].get("network", "?")


def status(it):
    pr = it.get("providers") or [{}]
    return pr[0].get("status", "?")


def tanggal(it):
    return it["publicationDate"]["dateTime"][:10]


def jam(it):
    return it["publicationDate"]["dateTime"][11:16]


def ukur_teks(t):
    t = (t or "").rstrip("\n")
    return {
        "n": len(t),
        "tagar": len(re.findall(r"#\w+", t)),
        "at": len(re.findall(r"@[\w.]+", t)),
    }


def periksa(entri, mulai, sampai, jar_filter, sekarang, irama=None):
    temuan = []

    # ---- a. STATUS ERROR -------------------------------------------------
    err = [e for e in entri if status(e) == "ERROR"]
    print(f"\na. STATUS ERROR — {len(err)}")
    for e in err:
        d = (e.get("providers") or [{}])[0].get("detailedStatus", "") or ""
        print(f"   {tanggal(e)} {jam(e)} {jejaring(e):9s} {d[:60]:60s} {e['uuid']}")
    if err:
        temuan.append(f"{len(err)} posting berstatus ERROR")

    # ---- b. SAPU PANJANG CAPTION ----------------------------------------
    # Disapukan ke SELURUH entri yang belum pernah tayang, bukan hanya PENDING:
    # entri ERROR juga belum pernah tayang dan teksnya masih akan dipakai.
    belum = [e for e in entri if status(e) != "PUBLISHED"]
    print(f"\nb. SAPU PANJANG CAPTION — {len(belum)} teks yang belum pernah tayang")
    lewat_resmi, lewat_sasaran, ada_at = [], [], []
    for e in belum:
        u = ukur_teks(e.get("text"))
        tanda = ""
        if jejaring(e) == "instagram":
            if u["n"] > BATAS_RESMI:
                tanda = "  <-- LEWAT BATAS RESMI"; lewat_resmi.append(e)
            elif u["n"] > SASARAN_KERJA:
                tanda = "  <-- di atas sasaran kerja"; lewat_sasaran.append(e)
            if u["tagar"] > BATAS_TAGAR or u["at"] > BATAS_TAG_AT:
                tanda += "  <-- TAGAR/TAG @ LEWAT"; lewat_resmi.append(e)
        if u["at"]:
            tanda += f"  <-- {u['at']} TANDA @"; ada_at.append(e)
        draf = " [draf]" if e.get("draft") else ""
        print(f"   {tanggal(e)} {jam(e)} {jejaring(e):9s} {u['n']:5d} kar  "
              f"{u['tagar']:2d} tagar  {u['at']:2d} tag@{draf}{tanda}")
    if lewat_resmi:
        temuan.append(f"{len(lewat_resmi)} caption melewati batas resmi Meta")
    if ada_at:
        temuan.append(f"{len(ada_at)} caption memuat tanda @")
    if lewat_sasaran:
        print(f"   catatan: {len(lewat_sasaran)} di atas sasaran kerja {SASARAN_KERJA}, "
              f"masih di bawah batas resmi {BATAS_RESMI}")

    # ---- c. TABRAKAN TANGGAL --------------------------------------------
    # Hanya entri yang MASIH dapat tayang. Dua tayang pada satu tanggal yang
    # sudah lewat adalah sejarah, bukan pelanggaran yang dapat diperbaiki.
    print("\nc. TABRAKAN TANGGAL — dua rencana tayang pada satu tanggal dan jejaring")
    per = {}
    for e in entri:
        if e.get("draft") or status(e) == "PUBLISHED":
            continue
        per.setdefault((tanggal(e), jejaring(e)), []).append(e)
    tabrak = {k: v for k, v in per.items() if len(v) > 1}
    for (t, j), v in sorted(tabrak.items()):
        print(f"   {t} {j}: {len(v)} posting — " + ", ".join(f"{jam(x)}/{status(x)}" for x in v))
        temuan.append(f"tabrakan {t} {j}")
    if not tabrak:
        print("   tidak ada")
    lalu = {}
    for e in entri:
        if status(e) == "PUBLISHED":
            lalu.setdefault((tanggal(e), jejaring(e)), []).append(e)
    lalu = {k: v for k, v in lalu.items() if len(v) > 1}
    if lalu:
        print(f"   catatan sejarah, sudah tayang, tidak dapat diperbaiki: "
              + ", ".join(f"{t} {j} ({len(v)})" for (t, j), v in sorted(lalu.items())))
    draf = [e for e in entri if e.get("draft")]
    print(f"   draf yang ada (tidak tayang, dilaporkan saja): {len(draf)}")
    for e in draf:
        print(f"     {tanggal(e)} {jam(e)} {jejaring(e)} {e['uuid']}")

    # ---- d. HARI KOSONG --------------------------------------------------
    # 29 Des 2026: hari kosong TIDAK lagi berarti "setiap tanggal". Pemilik akun
    # memutuskan 28 Des 2026 menurunkan irama agar muat di kuota Metricool Free
    # 20 tayang per bulan: Instagram tanggal GANJIL, YouTube tanggal 2/10/18/26.
    # Tanpa --irama, modul ini mengukur aturan yang sudah dicabut — bentuk
    # "angka yang mengukur hal yang bukan aturannya" (Bagian 3 aturan teknis).
    print(f"\nd. HARI KOSONG — {mulai} s.d. {sampai}")
    if irama:
        print(f"   irama yang diuji: {irama}")
    else:
        print("   PERINGATAN: --irama tidak diberikan, jadi SETIAP tanggal dihitung")
        print("   sebagai hari tayang. Sejak keputusan 28 Des 2026 itu BUKAN aturan")
        print("   yang berlaku, sehingga angka di bawah akan terlalu besar.")
    jars = sorted({jejaring(e) for e in entri}) if not jar_filter else [jar_filter]
    for j in jars:
        terisi = {tanggal(e) for e in entri
                  if jejaring(e) == j and not e.get("draft")}
        kosong, d = [], mulai
        while d <= sampai:
            if _hari_tayang(j, d, irama) and d.isoformat() not in terisi:
                kosong.append(d.isoformat())
            d += timedelta(days=1)
        print(f"   {j:9s}: {len(kosong)} hari tayang kosong" +
              (f" — {', '.join(kosong)}" if kosong else ""))
        if j == "instagram" and kosong:
            temuan.append(f"{len(kosong)} hari tayang Instagram kosong")

    # ---- e. SLOT TERLEWAT ------------------------------------------------
    print(f"\ne. SLOT TERLEWAT — PENDING bukan draf yang waktunya sudah lewat ({sekarang:%Y-%m-%d %H:%M})")
    lewat = [e for e in entri
             if status(e) == "PENDING" and not e.get("draft")
             and datetime.fromisoformat(e["publicationDate"]["dateTime"]) < sekarang]
    for e in lewat:
        print(f"   {tanggal(e)} {jam(e)} {jejaring(e)} {e['uuid']}")
        temuan.append(f"slot terlewat {tanggal(e)} {jam(e)}")
    if not lewat:
        print("   tidak ada")

    return temuan


def _hari_tayang(jar, d, irama):
    """Apakah tanggal d adalah hari tayang bagi jejaring jar menurut irama.

    irama berbentuk "instagram=ganjil;youtube=2,10,18,26". Tanpa irama,
    setiap tanggal dianggap hari tayang (perilaku lama, kini terlalu longgar).
    """
    if not irama:
        return True
    aturan = {}
    for bagian in irama.split(";"):
        if "=" in bagian:
            k, v = bagian.split("=", 1)
            aturan[k.strip()] = v.strip()
    spek = aturan.get(jar)
    if spek is None:
        return False
    if spek == "ganjil":
        return d.day % 2 == 1 and d.day != 31
    if spek == "genap":
        return d.day % 2 == 0
    if spek == "harian":
        return True
    return d.day in {int(x) for x in spek.split(",") if x.strip()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("berkas", nargs="+")
    ap.add_argument("--mulai", default=None, help="YYYY-MM-DD, default hari ini")
    ap.add_argument("--sampai", default=None, help="YYYY-MM-DD, default akhir bulan berjalan")
    ap.add_argument("--jejaring", default=None)
    ap.add_argument("--sekarang", default=None, help="YYYY-MM-DDTHH:MM, untuk uji")
    ap.add_argument("--irama", default=None,
                    help='irama tayang, mis. "instagram=ganjil;youtube=2,10,18,26". '
                         'Tanpa ini, SETIAP tanggal dihitung sebagai hari tayang, '
                         'yaitu aturan yang dicabut pemilik akun 28 Des 2026.')
    a = ap.parse_args()

    # Entri penjadwal membawa dateTime POLOS (tanpa offset) dalam waktu
    # setempat Asia/Jakarta, sedangkan --sekarang sering diberikan BEROFFSET
    # ("2026-12-30T07:18:00+07:00") karena prompt tugas menuntut zona
    # Asia/Jakarta. Membandingkan keduanya melempar TypeError dan MEMATIKAN
    # pemeriksaan e di tengah jalan — ditemukan 30 Des 2026. Kedua bentuk
    # diterima, lalu offsetnya dilepas supaya pembandingannya setara.
    sekarang = datetime.fromisoformat(a.sekarang) if a.sekarang else datetime.now()
    if sekarang.tzinfo is not None:
        sekarang = sekarang.replace(tzinfo=None)
    mulai = date.fromisoformat(a.mulai) if a.mulai else sekarang.date()
    if a.sampai:
        sampai = date.fromisoformat(a.sampai)
    else:
        n = mulai.replace(day=28) + timedelta(days=4)
        sampai = n - timedelta(days=n.day)

    entri = muat(a.berkas)
    print(f"KROSCEK LANGKAH 0 — {len(entri)} entri unik per uuid, "
          f"dari {len(a.berkas)} berkas keluaran")
    temuan = periksa(entri, mulai, sampai, a.jejaring, sekarang, a.irama)

    print("\n" + "=" * 68)
    if temuan:
        print("KROSCEK MENEMUKAN:")
        for t in temuan:
            print("  - " + t)
        sys.exit(1)
    print("KROSCEK BERSIH: kelima pemeriksaan lolos.")
    sys.exit(0)


if __name__ == "__main__":
    main()
