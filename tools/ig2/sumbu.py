#!/usr/bin/env python3
"""sumbu.py — analisis kehabisan nilai sumbu tampilan.

Ditulis ulang 25 Desember 2026. Versi 17 Desember menanam buku catatan dan
daftar pilihan DI DALAM kode, dan itu menghasilkan dua cacat yang dikutip
delapan putaran berturut-turut:

  1. BUKU berhenti di 15 Des. Baris 1 Jan 2027 yang dirender 24 Des tidak
     pernah masuk hitungan, dan modul ini tidak punya cara menyatakan bahwa
     masukannya basi — ia tetap menjawab dengan angka. Bentuknya persis
     cacat kuota.py 24 Des: rumusnya benar, masukannya kurang.
  2. Pecahan "x/y terpakai" menghitung nilai yang TIDAK terdaftar di OPSI
     sebagai terpakai, sehingga satu baris dapat berbunyi "F: 5/5 terpakai |
     belum: merah penuh" — saling bertentangan pada baris yang sama.

Keduanya diperbaiki di sini. Buku dan pilihan dipindah ke buku.json, dan
nilai yang dipakai tetapi tidak terdaftar dilaporkan sebagai TEMUAN
tersendiri, bukan ditelan ke dalam pecahan.

Pakai:
    python3 tools/ig2/sumbu.py [--buku tools/ig2/buku.json] \
        [--baris-terbaru 2027-01-01]

--baris-terbaru: tanggal baris terakhir yang SEHARUSNYA ada. Kalau buku.json
menyatakan baris terbaru lebih lama dari itu, vonis DITAHAN dan kode keluar 2.
"""
import json
import os, argparse, sys
from collections import Counter

SUMBU = "ABCDEFGH"
NAMA = {"A":"komposisi","B":"subjek","C":"gerak","D":"teks","E":"kepadatan",
        "F":"warna","G":"irama","H":"pembuka"}


# Jalan buku diturunkan dari letak SKRIP ini, bukan dari direktori kerja.
# Disapukan dari butir gg (cadangan.py, 2 Jan 2027): jalan relatif membuat
# pemeriksa gagal atau, lebih berbahaya, meluluskan pohon yang keliru.
_DEFAULT_BUKU = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "buku.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buku", default=_DEFAULT_BUKU)
    ap.add_argument("--baris-terbaru", dest="terbaru", default=None)
    a = ap.parse_args()

    d = json.load(open(a.buku))
    OPSI, BUKU = d["opsi"], d["buku"]
    idx = {k: i + 1 for i, k in enumerate(SUMBU)}

    print(f"ANALISIS KEHABISAN SUMBU — {a.buku}")
    print(f"  baris buku catatan      : {len(BUKU)}  (terakhir: {BUKU[-1][0]})")
    print(f"  baris_terbaru tercatat  : {d.get('baris_terbaru','TIDAK DICATAT')}")
    print(f"  total nilai terdaftar   : {sum(len(v) for v in OPSI.values())}")
    print()

    if a.terbaru and d.get("baris_terbaru") != a.terbaru:
        print(f"  VONIS DITAHAN. buku.json menyatakan baris terbaru "
              f"{d.get('baris_terbaru')!r}, diminta {a.terbaru!r}.")
        print("  Hitungan di bawah ini pasti kurang masukannya dan TIDAK boleh")
        print("  dibaca sebagai kehabisan sumbu. Lengkapi buku.json lebih dulu.")
        return 2

    # --- nilai yang dipakai tetapi tidak terdaftar: TEMUAN tersendiri ---
    liar = {}
    for k in SUMBU:
        dipakai = {r[idx[k]] for r in BUKU if r[idx[k]]}
        asing = sorted(v for v in dipakai if v not in OPSI[k])
        if asing:
            liar[k] = asing

    print("=== NILAI SUMBU YANG BELUM PERNAH TERPAKAI ===")
    total_terdaftar = total_terpakai = 0
    for k in SUMBU:
        dipakai = {r[idx[k]] for r in BUKU if r[idx[k]]}
        sah = dipakai & set(OPSI[k])            # hanya yang terdaftar
        sisa = [o for o in OPSI[k] if o not in dipakai]
        total_terdaftar += len(OPSI[k])
        total_terpakai += len(sah)
        print(f"  {k} {NAMA[k]:10s}: {len(sah)}/{len(OPSI[k])} terpakai | "
              f"belum: {', '.join(sisa) if sisa else 'HABIS'}")
    print(f"  ---- {total_terpakai} dari {total_terdaftar} nilai terdaftar terpakai ----")
    print()

    if liar:
        print("=== TEMUAN: NILAI DIPAKAI TETAPI TIDAK TERDAFTAR DI BAGIAN 1 ===")
        for k, v in liar.items():
            print(f"  {k} {NAMA[k]}: {', '.join(v)}")
        print("  Daftar pilihan Bagian 1 tertinggal dari buku catatan. Selama")
        print("  selisih ini ada, angka kehabisan sumbu di atas mengukur daftar")
        print("  yang tidak lengkap. Promosikan nilainya ke buku.json lebih dulu.")
        print()

    print("=== KOMBINASI A+B ===")
    pakai = {(r[1], r[2]): r[0] for r in BUKU}
    total = len(OPSI['A']) * len(OPSI['B'])
    print(f"  {len(pakai)} dari {total} kombinasi pernah dipakai sejak {BUKU[0][0]}")
    print("  tujuh baris terakhir (terlarang diulang dalam 7 hari):")
    for r in BUKU[-7:]:
        print(f"    {r[0]:8s}: {r[1]} + {r[2]}")
    print()

    print("=== FREKUENSI, PENANDA KEJENUHAN ===")
    for k in SUMBU:
        c = Counter(r[idx[k]] for r in BUKU if r[idx[k]])
        top = c.most_common(1)[0]
        print(f"  {k} {NAMA[k]:10s}: terbanyak {top[0]!r} {top[1]}x dari "
              f"{sum(c.values())} tayang tercatat")

    return 1 if liar else 0


if __name__ == "__main__":
    sys.exit(main())
