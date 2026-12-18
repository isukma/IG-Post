#!/usr/bin/env python3
"""kuota.py - anggaran kuota tayang Metricool paket Free.

Dibangun 18 Desember 2026 atas temuan putaran 17 Desember: kuota 20 tayang
per bulan paket Free berlaku LINTAS JEJARING, dan tujuh kegagalan 12 s.d. 15
Desember 2026 baru tertangkap SESUDAH terjadi karena kroscek harian hanya
memeriksa status posting, bukan menghitung sisa kuota.

Modul ini membuat pernyataan "kuota hampir habis" berupa hitungan, bukan
kesan, dan memberi peringatan SEBELUM tayang ke-20, bukan sesudahnya.

Pakai:
    python3 kuota.py <berkas-json-getScheduledPosts> [berkas lain ...]

Tiap berkas adalah keluaran mentah getScheduledPosts ({"data":[...]}).
Beberapa berkas boleh digabung; entri ganda disaring berdasarkan uuid.

Keluaran: tabel kuota bulan berjalan, sisa, dan proyeksi tanggal habis pada
irama tayang yang sedang berjalan.
"""
import json
import sys
from collections import Counter
from datetime import date

BATAS_FREE = 20          # tayang berhasil per bulan kalender, lintas jejaring
AMBANG_PERINGATAN = 15   # mulai memperingatkan di sini, bukan di 20


def muat(berkas_berkas):
    entri = {}
    for b in berkas_berkas:
        with open(b, encoding="utf-8") as f:
            isi = json.load(f)
        for pos in isi.get("data", []):
            entri[str(pos.get("uuid"))] = pos
    return list(entri.values())


def pecah(entri):
    """Kembalikan daftar (tanggal, jejaring, status, draft) per penyedia."""
    baris = []
    for pos in entri:
        tgl = pos["publicationDate"]["dateTime"][:10]
        draft = bool(pos.get("draft"))
        for p in pos.get("providers", []):
            baris.append((tgl, p.get("network"), p.get("status"), draft))
    return baris


def laporan(baris, bulan):
    bulan_ini = [b for b in baris if b[0].startswith(bulan)]
    terbit = [b for b in bulan_ini if b[2] == "PUBLISHED"]
    galat = [b for b in bulan_ini if b[2] == "ERROR"]
    menunggu = [b for b in bulan_ini if b[2] == "PENDING" and not b[3]]
    draf = [b for b in bulan_ini if b[3]]

    terpakai = len(terbit)
    sisa = BATAS_FREE - terpakai

    print(f"ANGGARAN KUOTA TAYANG — bulan {bulan}")
    print(f"  batas paket Free (lintas jejaring) : {BATAS_FREE}")
    print(f"  sudah terbit (PUBLISHED)           : {terpakai}")
    print(f"  sisa kuota                         : {sisa if sisa > 0 else 0}")
    print(f"  gagal karena kuota (ERROR)         : {len(galat)}")
    print(f"  menunggu tayang (PENDING, bukan draf): {len(menunggu)}")
    print(f"  draf (tidak menghabiskan kuota)    : {len(draf)}")

    per_jejaring = Counter(b[1] for b in terbit)
    if per_jejaring:
        rinci = ", ".join(f"{n} {j}" for j, n in sorted(per_jejaring.items(),
                                                        key=lambda x: -x[1]))
        print(f"  rincian terbit                     : {rinci}")

    print()
    if sisa <= 0:
        print("  VONIS: KUOTA HABIS. Setiap posting baru pada bulan ini akan")
        print("         berstatus ERROR 'You have reached your Metricool")
        print("         account limit'. Menjadwalkan ulang di dalam bulan yang")
        print("         sama hanya memindahkan kegagalannya.")
    elif terpakai >= AMBANG_PERINGATAN:
        print(f"  PERINGATAN: tinggal {sisa} tayang. Pada irama saat ini kuota")
        print("         habis sebelum akhir bulan. Lapor ke pemilik akun SEKARANG,")
        print("         jangan menunggu ERROR pertama.")
    else:
        print(f"  Aman: {sisa} tayang tersisa.")

    # Proyeksi: pada irama satu tayang Instagram per hari + satu YouTube per hari
    print()
    print("  PROYEKSI IRAMA TERHADAP BATAS 20 (bulan 31 hari):")
    for nama, per_hari in (("Instagram harian saja", 1),
                           ("Instagram + YouTube harian", 2)):
        total = per_hari * 31
        habis = BATAS_FREE // per_hari
        status = "MELEBIHI" if total > BATAS_FREE else "muat"
        print(f"    {nama:<28} {total:>3} tayang/bulan  {status}"
              + (f", habis pada hari ke-{habis}" if total > BATAS_FREE else ""))
    muat_harian = BATAS_FREE / 31
    print(f"    Yang muat pada paket Free      {BATAS_FREE:>3} tayang/bulan"
          f"  = {muat_harian:.2f} tayang per hari gabungan")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    baris = pecah(muat(sys.argv[1:]))
    bulan = date.today().strftime("%Y-%m")
    laporan(baris, bulan)


if __name__ == "__main__":
    main()
