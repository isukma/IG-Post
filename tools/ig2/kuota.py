#!/usr/bin/env python3
"""kuota.py - anggaran kuota tayang Metricool paket Free.

Dibangun 18 Desember 2026 atas temuan putaran 17 Desember: kuota 20 tayang
per bulan paket Free berlaku LINTAS JEJARING, dan tujuh kegagalan 12 s.d. 15
Desember 2026 baru tertangkap SESUDAH terjadi karena kroscek harian hanya
memeriksa status posting, bukan menghitung sisa kuota.

Modul ini membuat pernyataan "kuota hampir habis" berupa hitungan, bukan
kesan, dan memberi peringatan SEBELUM tayang ke-20, bukan sesudahnya.

Pakai:
    python3 kuota.py <berkas-json-getScheduledPosts> [berkas lain ...] [--bulan YYYY-MM]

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
# Ambang temuan berkode keluar, ditambahkan 30 Desember 2026 sore.
# Prompt tugas monev menyatakan "sisa di bawah tiga adalah temuan, bukan
# catatan kaki". Sampai hari ini modul ini mencetak kalimat KUOTA HABIS lalu
# keluar dengan kode 0, sehingga putaran.py menandai Langkah 2 sebagai LULUS
# justru pada keadaan yang modul ini dibangun untuk menangkapnya. Satu-satunya
# keadaan yang pernah dapat menggagalkannya adalah cakupan masukan yang tidak
# utuh — syarat yang baru ditambahkan 24 Desember. Itu bentuk butir k: sebuah
# pemeriksaan berupa angka yang tidak dapat gagal pada aturannya sendiri.
AMBANG_TEMUAN = 3        # sisa di bawah ini: kode keluar 1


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


def cakupan_cukup(baris, bulan):
    """Apakah masukan benar-benar mencakup SELURUH bulan kalender?

    Ditambahkan 24 Desember 2026 setelah modul ini melaporkan "sisa kuota 4"
    pada keadaan yang sebenarnya nol. Sebabnya bukan hitungannya melainkan
    MASUKANNYA: berkas keluaran getScheduledPosts hari itu mulai 4 Desember,
    sehingga empat tayang pada 1 s.d. 3 Desember tidak ikut terhitung dan
    modul ini menjawab dengan angka yang menenangkan, bukan dengan penolakan.

    Itu bentuk kegagalan yang sudah tercatat dua kali di proyek ini: sebuah
    angka yang mengukur hal yang bukan aturannya, dan "tidak terperiksa"
    terbaca sama dengan "bersih". Karena itu modul ini sekarang MENOLAK
    memberi vonis kalau tanggal paling awal yang terlihat pada bulan itu
    bukan tanggal 1, kecuali memang tidak ada entri sama sekali sebelumnya.
    """
    tanggal = sorted(b[0][:10] for b in baris if b[0].startswith(bulan))
    if not tanggal:
        return False, f"nol entri pada {bulan}"
    if tanggal[0] != f"{bulan}-01":
        return False, (f"entri paling awal {tanggal[0]}, bukan {bulan}-01 — "
                       f"jendela masukan tidak mencakup awal bulan")
    return True, f"{tanggal[0]} s.d. {tanggal[-1]}"


def laporan(baris, bulan):
    bulan_ini = [b for b in baris if b[0].startswith(bulan)]
    terbit = [b for b in bulan_ini if b[2] == "PUBLISHED"]
    galat = [b for b in bulan_ini if b[2] == "ERROR"]
    menunggu = [b for b in bulan_ini if b[2] == "PENDING" and not b[3]]
    draf = [b for b in bulan_ini if b[3]]

    terpakai = len(terbit)
    sisa = BATAS_FREE - terpakai

    print(f"ANGGARAN KUOTA TAYANG — bulan {bulan}")
    cukup, catatan = cakupan_cukup(baris, bulan)
    print(f"  cakupan masukan                    : {catatan}")
    if not cukup:
        print()
        print("  VONIS DITAHAN — CAKUPAN MASUKAN TIDAK UTUH.")
        print("  Hitungan di bawah PASTI kurang dari keadaan sebenarnya dan")
        print("  TIDAK BOLEH dibaca sebagai sisa kuota. Ambil ulang")
        print("  getScheduledPosts mulai tanggal 1 bulan ini, lalu jalankan lagi.")
        print()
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

    # Ditambahkan 30 Des 2026 sore. "sisa kuota" menghitung PUBLISHED saja,
    # sebagaimana aturannya. Tetapi entri PENDING yang sudah berdiri di
    # penjadwal SUDAH TERIKAT pada kuota bulan itu, sehingga baris "Aman: 20
    # tersisa" dapat terbaca sebagai 20 slot bebas padahal sebagiannya sudah
    # dipesan. Angka yang dipakai merencanakan adalah yang di bawah ini.
    sisa_setelah = sisa - len(menunggu)
    print(f"  sisa SESUDAH antrean hidup tayang  : {sisa_setelah if sisa_setelah > 0 else 0}"
          f"   ({len(menunggu)} PENDING sudah memesan kuota bulan ini)")
    if 0 < sisa and sisa_setelah < 0:
        print(f"  TEMUAN: antrean hidup bulan ini ({len(menunggu)}) MELEBIHI sisa kuota "
              f"({sisa}). {abs(sisa_setelah)} entri terakhir akan ERROR.")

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


def sisa_kuota(baris, bulan):
    terbit = [b for b in baris if b[0].startswith(bulan) and b[2] == "PUBLISHED"]
    return BATAS_FREE - len(terbit)


def main():
    arg = sys.argv[1:]
    bulan = None
    berkas = []
    i = 0
    while i < len(arg):
        if arg[i] == "--bulan":
            # Ditambahkan 30 Des 2026 sore. Sebelumnya bulan diambil dari
            # date.today() tanpa jalan lain, sehingga modul ini TIDAK DAPAT
            # diuji terhadap bulan mana pun selain bulan berjalan — yaitu
            # syarat pengujian butir k sendiri tidak dapat dipenuhi.
            i += 1
            if i >= len(arg):
                print("--bulan menuntut nilai YYYY-MM")
                sys.exit(1)
            bulan = arg[i]
        else:
            berkas.append(arg[i])
        i += 1
    if not berkas:
        print(__doc__)
        sys.exit(1)
    if bulan is None:
        bulan = date.today().strftime("%Y-%m")
    baris = pecah(muat(berkas))
    laporan(baris, bulan)
    cukup, _ = cakupan_cukup(baris, bulan)
    if not cukup:
        sys.exit(2)
    sisa = sisa_kuota(baris, bulan)
    if sisa < AMBANG_TEMUAN:
        print()
        print(f"  TEMUAN: sisa kuota {sisa if sisa > 0 else 0}, di bawah ambang "
              f"{AMBANG_TEMUAN}. Kode keluar 1.")
        sys.exit(1)


if __name__ == "__main__":
    main()
