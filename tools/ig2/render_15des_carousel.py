# -*- coding: utf-8 -*-
"""Bangun ulang carousel 15 Desember 2026 ke palet Brand Kit, tanpa baris
kredensial. Isi teks dipertahankan kata per kata dari versi November 2026;
yang berubah hanya warna, latar, dan baris kaki sampul.

Sebab pembangunan ulang (monev 14 Desember 2026, Temuan 4 dan 5):
  - sembilan slide berlatar #081325 biru dongker dengan aksen sian,
    di luar palet wajib Brand Kit;
  - slide sampul memuat "DARI 20 TAHUN DI KEAMANAN SIBER", yaitu baris
    kredensial yang dilarang Aturan Format butir 3 sekaligus klaim yang
    tidak dapat diverifikasi dari sisi tugas ini.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kartu

KELUAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/keluar15"
os.makedirs(KELUAR, exist_ok=True)

BUTIR = [
    (2, 1, "Semua perangkat mengisi daya di", "ruang bersama.",
     "Termasuk milik orang tua. Aturan yang berlaku satu arah jarang bertahan "
     "sampai pekan kedua, dan anak selalu memperhatikan mana yang adil."),
    (3, 2, "Kode enam digit tidak pernah", "dibagikan.",
     "Kepada siapa pun, termasuk kepada anggota keluarga sendiri, dan terutama "
     "kepada yang mengaku petugas resmi."),
    (4, 3, "Kami punya satu kata sandi", "keluarga.",
     "Satu kata yang tidak pernah ditulis di mana pun dan tidak pernah muncul "
     "di media sosial. Ditanyakan setiap ada permintaan uang yang mendesak."),
    (5, 4, "Permintaan uang selalu", "ditelepon balik.",
     "Ke nomor yang sudah tersimpan sendiri, bukan nomor yang menghubungi. "
     "Berlaku untuk pesan maupun panggilan, tanpa pengecualian."),
    (6, 5, "Tidak ada aplikasi yang", "dipasang dari chat.",
     "Undangan, tagihan, atau surat yang berakhiran .apk bukan dokumen. "
     "Dokumen asli tidak perlu dipasang."),
    (7, 6, "Kalau ada yang aneh, bilang.", "Tidak ada yang dimarahi.",
     "Ini butir yang paling menentukan. Anak maupun orang tua yang takut "
     "disalahkan akan menyembunyikan masalah sampai terlambat."),
    (8, 7, "Ditinjau ulang setiap enam", "bulan.",
     "Anak bertambah usia dan kebutuhannya berubah. Kesepakatan yang tidak "
     "pernah ditinjau akan ditinggalkan diam-diam."),
]

gambar = [
    kartu.sampul(
        "// SATU HALAMAN UNTUK DITEMPEL DI KULKAS",
        "Kesepakatan digital keluarga", "untuk 2027.",
        "Bukan daftar larangan. Tujuh butir yang disepakati bersama, berlaku "
        "untuk semua anggota keluarga, termasuk orang tuanya.",
        "RUJUKAN OJK · BPOM · KOMDIGI"),
]
for ns, nb, p, a, b in BUTIR:
    gambar.append(kartu.butir(ns, nb, p, a, b))

gambar.append(kartu.kartu_nomor(
    "// NOMOR DARURAT, SIMPAN DI SATU TEMPAT",
    "Tempel di kulkas.", "Dibaca tanpa perlu dicari.",
    [("PENIPUAN KEUANGAN",
      "iasc.ojk.go.id · Kontak OJK 157 · WA 081-157-157-157"),
     ("OBAT DAN MAKANAN",
      "cekbpom.pom.go.id · HALO BPOM 1500533"),
     ("ADUAN KONTEN", "aduankonten.id")],
    "Simpan, cetak, lalu tempel. Ditinjau 9 November 2026."))

kartu.lembar_kontak(gambar, os.path.join(KELUAR, "lembar_kontak.jpg"))
for i, g in enumerate(gambar, 1):
    kartu.simpan(g, os.path.join(
        KELUAR, "15ukma_15des_kesepakatan2027_v2_slide%02d.jpg" % i))
print("slide:", len(gambar), "->", KELUAR)
