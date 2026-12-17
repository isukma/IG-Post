# Analisis kehabisan sumbu — dari Bagian 1 (pilihan) dan Bagian 4 (buku catatan)
OPSI = {
 "A":["layar penuh","panel atas-bawah","belah dua vertikal","kartu melayang","tumpukan bertingkat","satu elemen raksasa"],
 "B":["tiruan antarmuka","percakapan","angka raksasa","foto tanpa wajah","tipografi saja","objek digambar","diagram alur"],
 "C":["diam","dorong lambat","geser vertikal","potongan keras","bingkai berdenyut","penunjuk menyusur","dua sisi merapat"],
 "D":["bawah","atas","tengah menimpa subjek","di dalam elemen","menyusur mengikuti objek"],
 "E":["satu kata","satu frasa","satu kalimat","daftar pendek"],
 "F":["hitam-merah","hitam-hijau","putih-hitam","merah penuh","hijau penuh"],
 "G":["lambat","sedang","cepat","berubah di dalam satu materi"],
 "H":["pernyataan","pertanyaan","angka","objek dikenali","layar menyala"],
}
# tanggal, A,B,C,D,E,F,G,H  (carousel 15 Des: C dan G kosong secara sah)
BUKU = [
("6 Des","kartu melayang","foto tanpa wajah","dorong lambat","bawah","satu kalimat","hitam-merah","sedang","pernyataan"),
("7 Des","layar penuh","angka raksasa","diam","bawah","satu frasa","hitam-merah","sedang","angka"),
("8 Des","layar penuh","tiruan antarmuka","geser vertikal","di dalam elemen","daftar pendek","putih-hitam","sedang","layar menyala"),
("9 Des","panel atas-bawah","tiruan antarmuka","bingkai berdenyut","bawah","satu frasa","hitam-hijau","sedang","objek dikenali"),
("10 Des","belah dua vertikal","percakapan","potongan keras","di dalam elemen","satu kalimat","hitam-merah","sedang","pertanyaan"),
("11 Des","layar penuh","percakapan","diam","di dalam elemen","satu kalimat","hitam-merah","sedang","pernyataan"),
("12 Des","tumpukan bertingkat","objek digambar","penunjuk menyusur","menyusur mengikuti objek","satu kata","putih-hitam","cepat","angka"),
("13 Des","satu elemen raksasa","diagram alur","geser vertikal","atas","satu frasa","hitam-hijau","berubah di dalam satu materi","objek dikenali"),
("14 Des","belah dua vertikal","tiruan antarmuka","dua sisi merapat","tengah menimpa subjek","daftar pendek","hijau penuh","sedang","objek dikenali"),
("15 Des","tumpukan bertingkat","tipografi saja",None,"tengah menimpa subjek","daftar pendek","hitam-merah-hijau",None,"pernyataan"),
]
IDX={k:i+1 for i,k in enumerate("ABCDEFGH")}
print("=== NILAI SUMBU YANG BELUM PERNAH TERPAKAI ===")
for k in "ABCDEFGH":
    dipakai={r[IDX[k]] for r in BUKU if r[IDX[k]]}
    sisa=[o for o in OPSI[k] if o not in dipakai]
    print(f"  {k}: {len(dipakai)}/{len(OPSI[k])} terpakai | belum: {', '.join(sisa) if sisa else 'HABIS'}")
print()
print("=== KOMBINASI A+B ===")
pakai={(r[1],r[2]):r[0] for r in BUKU}
total=len(OPSI['A'])*len(OPSI['B'])
print(f"  {len(pakai)} dari {total} kombinasi pernah dipakai sejak 6 Des")
print("  terpakai dalam 7 hari terakhir (11-17 Des, terlarang diulang):")
for r in BUKU:
    if r[0] in ("11 Des","12 Des","13 Des","14 Des","15 Des"):
        print(f"    {r[0]}: {r[1]} + {r[2]}")
print()
print("=== FREKUENSI, PENANDA KEJENUHAN ===")
from collections import Counter
for k in "ABCDEFGH":
    c=Counter(r[IDX[k]] for r in BUKU if r[IDX[k]])
    top=c.most_common(1)[0]
    print(f"  {k}: nilai terbanyak '{top[0]}' dipakai {top[1]}x dari {sum(c.values())} tayang tercatat")
