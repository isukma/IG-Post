# Jalur tayang vidIQ — verifikasi dan draf siap, 19 Desember 2026

Dibuat pada putaran harian 19 Desember 2026. Tujuannya satu: menyimpan
identitas draf supaya tidak hilang ketika kontainer putaran berikutnya kosong.
Tanpa berkas ini, `postId` dan `revision` di bawah hanya ada di transkrip.

## Status: EMPAT DRAF SIAP, NOL TAYANG, NOL KREDIT

Tidak ada yang ditayangkan. Penayangan menunggu keputusan pemilik akun.

## Verifikasi kemampuan jalur, seluruhnya 0 kredit

| Yang diuji | Alat | Hasil |
|---|---|---|
| Akun IG tersambung dan boleh menayangkan | `vidiq_social_account_list` | `connectionActive: true`, `canPublish: true`, cakupan `instagram_business_content_publish`, id `28411396898563254`, username `15ukma` |
| Unggah video dari alamat raw GitHub | `vidiq_video_upload` | 3 dari 3 `status: ready`, 0 kredit |
| Unggah JPEG dari alamat raw GitHub | `vidiq_upload_image` | 9 dari 9 masuk pustaka, 0 kredit |
| **Carousel sembilan slide** | `vidiq_social_post_draft_create` | **`ready: true`, `images: 9`** — satu-satunya hal yang belum teruji pada Pilihan E, sekarang terjawab |
| Label AI Instagram | parameter `isAiGenerated` | didukung per tujuan, dipasang `true` pada ketiga reel |
| Biaya penayangan Instagram | `vidiq_social_post_publish` | **gratis**; hanya X yang berbiaya kredit |
| Kuota bulanan | — | tidak ada batas tayang bulanan pada jalur ini, berbeda dari batas 20/bulan paket Free Metricool |

## Draf yang sudah berdiri

Seluruhnya `status: draft`, `scheduledFor: null` — tidak ada yang dapat tayang
dengan sendirinya. Jam tayang belum dipasang, dan itu disengaja: jam adalah
kewenangan pemilik akun.

| Materi | postId | revision | publicationId | media |
|---|---|---|---|---|
| Reel izin baca SMS (semula 12 Des 23.40) | `1a213327-1776-4e08-b167-306fc72a7f47` | `d732b83a` | `f4c131df-aa4e-4d29-8341-ffa7ef2f3f3f` | 1 video |
| Reel pasang aplikasi tidak dikenal (semula 13 Des 23.40) | `3f6a63e6-f0f1-435c-82ba-86069826f418` | `fcdbd511` | `d8160035-02b2-4b82-bb07-c81bae0be163` | 1 video |
| Reel cek izin edar cekbpom (semula 14 Des 10.00) | `20ed89a4-0d24-47ea-97a8-a62766854491` | `9a7c6991` | `8abe27c1-98d6-4c74-ab32-7d695d052346` | 1 video |
| Carousel kesepakatan keluarga (semula 15 Des 10.00) | `5b8a6ee2-7bb4-4374-94a3-d5f87b478925` | `2128da60` | `5545f324-df35-4a18-85ee-ad42c8fdf7ef` | 9 JPEG |

`revision` berubah setiap kali draf disunting. Sebelum menayangkan, baca ulang
dengan `vidiq_social_post_draft_get` dan pakai revisi terbaru.

## Id media di pustaka vidIQ

Video `uploadId`:
- izin baca SMS: `7380ce32-09a7-4f29-9eb9-c4b91461c8fb`
- pasang aplikasi tidak dikenal v2: `9d54319d-c87f-4dc6-b230-2b3f0dde63e6`
- cek izin edar v2: `d91d5b80-d179-48d7-a9d4-086729e4b923`

Slide carousel `imageId`, urut 01 s.d. 09:
`9d255659-da5a-4f51-8ec7-159290a1dca7`, `d079ace8-0fc1-4c28-ad37-29fd9e3d0683`,
`55188237-e096-4546-aa6a-b02b92366dfd`, `d2f36b62-3a20-4e80-ac5d-4eca9e3b1f1c`,
`bb5c94d9-2540-44bd-b062-539ff4a124f9`, `d02ef695-1f80-45ca-a876-4ab00c7ca06c`,
`46ed73df-7fab-4776-88a6-ae19d961cdc2`, `7d2382a6-7882-476c-90b0-6af3e3a1648d`,
`3040acea-8529-4d8c-bb4d-9b5bd8b9d2c3`

Jangan mengunggah ulang berkas yang sudah ada di tabel ini: tiap unggahan
menambah salinan baru di pustaka.

## Risiko yang harus tetap dinyatakan

Keempat materi ini juga masih berdiri sebagai entri ERROR di penjadwal
Metricool. Kalau pemilik akun kelak menaikkan paket Metricool lalu
menjadwalkan ulang keempatnya di sana, sementara draf di sini juga
ditayangkan, materinya **tayang dua kali**. Penayangan tidak dapat ditarik
kembali. Karena itu kedua jalur tidak boleh dijalankan bersamaan: pilih satu.

---

## Pembaruan 20 Desember 2026 — reel 12 Des diganti berkas yang patuh palet

Pelanggaran 2 insiden 18 Desember (amber `#E8982A` sebagai bidang) diperbaiki
pada berkas videonya. Draf reel izin baca SMS kini menunjuk ke berkas baru.

| Yang berubah | Nilai lama | Nilai baru |
|---|---|---|
| Berkas media | `15ukma_12des_izinbacasms.mp4` | **`15ukma_12des_izinbacasms_v2.mp4`** |
| `uploadId` video | `7380ce32-09a7-4f29-9eb9-c4b91461c8fb` | **`266290cb-c785-4f3d-b638-870ea27016b4`** |
| `revision` draf | `d732b83a` | **`163d44a7`** |

Revisi draf lain yang berubah sejak 19 Des sore (penyisipan Aturan Format
butir 5), dibaca ulang hari ini dengan `vidiq_social_post_draft_get`:

| Materi | postId | revision 20 Des | caption |
|---|---|---|---|
| Reel izin baca SMS | `1a213327-1776-4e08-b167-306fc72a7f47` | `163d44a7` | 2.100 |
| Reel pasang aplikasi tidak dikenal | `3f6a63e6-f0f1-435c-82ba-86069826f418` | `95c0c6ac` | 2.134 |
| Reel cek izin edar cekbpom | `20ed89a4-0d24-47ea-97a8-a62766854491` | `9a7c6991` | 2.139 |
| Carousel kesepakatan keluarga | `5b8a6ee2-7bb4-4374-94a3-d5f87b478925` | `d6f0b78e` | 2.124 |

Seluruhnya `status: draft`, `scheduledFor: null`. Sebelum menayangkan, baca
ulang dengan `vidiq_social_post_draft_get` dan pakai revisi terbaru.

---

## Pembaruan 21 Desember 2026 — revisi dibaca ulang, dan satu berkas dipulihkan

Keempat draf dibaca ulang dengan `vidiq_social_post_draft_get`, 0 kredit.
Perbaikan 20 Desember **sore** terbukti selamat di sisi peladen walaupun
commit-nya tidak pernah sampai ke repositori.

| Materi | postId | revision 21 Des | caption | media |
|---|---|---|---|---|
| Reel izin baca SMS | `1a213327-1776-4e08-b167-306fc72a7f47` | `163d44a7` | 2.100 | 1 video |
| Reel pasang aplikasi tidak dikenal | `3f6a63e6-f0f1-435c-82ba-86069826f418` | `95c0c6ac` | 2.134 | 1 video |
| Reel cek izin edar cekbpom | `20ed89a4-0d24-47ea-97a8-a62766854491` | **`22fda880`** | **2.122** | 1 video |
| Carousel kesepakatan keluarga | `5b8a6ee2-7bb4-4374-94a3-d5f87b478925` | `d6f0b78e` | 2.124 | 9 JPEG |

Seluruhnya `ready: true`, `credits: 0`, `status: draft`, `scheduledFor: null`.

Caption reel cek izin edar revisi `22fda880` dipulihkan ke
`tools/ig2/caption/15ukma_14des_ceknomorizinedar_caption_butir5_20des.txt`
(2.122 karakter, 5 tagar, 0 tag @), karena berkas yang putaran 20 Desember sore
nyatakan sudah dicadangkan ternyata tidak pernah ada di repositori.

### Sapuan mundur Bagian 2 butir n — SELURUH entri penjadwal yang belum pernah tayang

Butir n (yang diperiksa adalah berkas yang benar-benar akan tayang **pada jalur
itu**) dijalankan 20 Desember hanya terhadap satu entri. Hari ini disapukan ke
seluruh tiga belas berkas media milik entri yang belum pernah tayang. Tiap
salinan `static.metricool.com/planner/…` diunduh lalu dicocokkan md5-nya
terhadap berkas repositori.

| Entri penjadwal | Salinan Metricool | Cocok dengan |
|---|---|---|
| IG 12 Des 23.40 izin baca SMS | `10b3ea90…` | **berkas LAMA yang melanggar palet** |
| IG 13 Des 23.40 pasang aplikasi | `c1dd8170…` | `…pasangtidakdikenal_v2.mp4` ✓ |
| IG 14 Des 10.00 cek izin edar | `4819f7de…` | `…ceknomorizinedar_v2.mp4` ✓ |
| IG 15 Des 10.00 carousel, 9 slide | kesembilannya | `jpg/15des_kesepakatan2027_v2/` ✓ |
| YT 12 Des 19.00 maskapai palsu | `167ddb32…` | `yt-shorts/s008…` ✓ |
| YT 13 Des 19.00 tagihan tol | `b36aa9ed…` | `yt-shorts/s009…` ✓ |
| YT 14 Des 19.00 lowongan musiman | `4546cc26…` | `yt-shorts/s010…` ✓ |

**Dua belas dari tiga belas berkas mutakhir.** Satu-satunya yang basi tetap
entri 12 Desember, dan sebabnya sudah tercatat: ia dijadwalkan sebelum berkas
v2 ada, dan memperbaikinya di Metricool menuntut tanggal baru di masa depan,
sedangkan 12 Des 23.40 adalah titik data uji jam tayang.

Sapuan palet dijalankan terhadap salinan Metricool itu sendiri, bukan terhadap
berkas repositori: carousel nol gugus pada kesembilan slide, reel 13 dan 14 Des
nol gugus, reel 12 Des `#E49C24` **0,40 % luas puncak** — pelanggaran yang sama,
pada berkas yang memang akan dikirim jalur itu.

---

## Pembaruan 21 Desember 2026 sore — salinan pustaka vidIQ TIDAK TERVERIFIKASI

Monev lintas platform 21 Des 15.23 menemukan celah pada pemeriksaannya sendiri.
Bagian 2 butir n mewajibkan pemeriksaan dijalankan terhadap berkas yang akan
dikirim **oleh jalur itu**. Pada 21 Des pagi butir itu disapukan ke seluruh 13
berkas jalur Metricool. **Jalur ini tidak pernah ikut disapu, satu kali pun.**

Dan dengan alat yang ada tidak dapat disapu:

| Alat | Yang dikembalikan | Cukup? |
|---|---|---|
| `vidiq_social_post_draft_get` | `media: {videos: 1}` | tidak — tanpa `uploadId`, tanpa alamat |
| `vidiq_media_file_info` | metadata dari `videoUrl` | tidak — `videoUrl` tidak tersedia dari `uploadId` |
| unggah ulang lalu bandingkan | salinan baru di pustaka | dilarang catatan ini sendiri |

Akibatnya, untuk reel 12 Des — satu-satunya berkas antrean yang pernah diganti:

- DAPAT dibuktikan: revisi draf memang `163d44a7`; berkas v2 di repositori memang
  bersih palet (0 gugus di luar Brand Kit, md5 `45fba50a798c5331cf621776893f5af5`).
- TIDAK dapat dibuktikan: bahwa `uploadId` `266290cb-c785-4f3d-b638-870ea27016b4`
  memuat bita v2, dan bahwa draf `163d44a7` menunjuk ke sana, bukan masih ke
  `7380ce32-09a7-4f29-9eb9-c4b91461c8fb`.
- Durasi tidak memisahkannya: berkas lama dan v2 sengaja sama persis 28,325011
  detik supaya waktu per kata narasi tidak bergeser. Pembedanya hanya bita.

**Pegangan sampai alat pembacanya tersedia:** kemutakhiran salinan pustaka di sini
dilaporkan **tidak terverifikasi**, bukan bersih. Kelulusan yang tidak dapat gagal
bukan kelulusan (Bagian 2 butir k), dan di sini pegangan itu berlaku atas
pemeriksaan monev sendiri.

**Pengaman praktis:** kalau penayangan diizinkan lewat jalur ini, **reel 12 Des
bukan yang ditayangkan lebih dulu.** Tiga materi lain tidak pernah diganti
berkasnya dan tidak terkena ketidakpastian ini sama sekali.

## Perubahan revisi sesudah 19 Desember

| Tanggal | Materi | Revisi | Sebab |
|---|---|---|---|
| 20 Des | Reel cek izin edar | `9a7c6991` → `22fda880` | butir 5, Bagian 2 butir l |
| 20 Des | Reel izin baca SMS | `d732b83a` → `163d44a7` | berkas v2 tanpa amber di luar palet |
| 19 Des | Carousel kesepakatan keluarga | `2128da60` → `d6f0b78e` | butir 5 |
| **22 Des** | **Reel pasang aplikasi tidak dikenal** | **`95c0c6ac` → `fcdbd511`** | **butir 5 syarat 2: "orang tua Anda, atau…" → "satu orang yang biasa memasangkan aplikasi di ponsel orang tuanya"; 2.134 → 2.125 karakter** |

Sebelum menayangkan, baca ulang dengan `vidiq_social_post_draft_get` dan pakai
revisi terbaru. Periksa butir 5 dengan `python3 tools/ig2/butir5.py`.

---

## Pembaruan 23 Desember 2026 — berkas repositori diadu dengan teks draf, identik

Keempat draf dibaca ulang dengan `vidiq_social_post_draft_get`, 0 kredit, lalu
teksnya **diadu byte-per-byte** dengan berkas caption di repositori. Ini
pertama kalinya kedua sisi dibandingkan; sebelumnya kesamaannya hanya
diasumsikan.

| Materi | postId | revision 23 Des | Karakter draf | Berkas repositori | Identik |
|---|---|---|---|---|---|
| Reel izin baca SMS | `1a213327-1776-4e08-b167-306fc72a7f47` | `163d44a7` | 2.100 | `caption/15ukma_12des_izinbacasms_caption_butir5_19des.txt` | **ya** |
| Reel pasang aplikasi tidak dikenal | `3f6a63e6-f0f1-435c-82ba-86069826f418` | **`fcdbd511`** | **2.125** | `caption/15ukma_13des_pasangtidakdikenal_caption_butir5_22des.txt` | **ya** |
| Reel cek izin edar cekbpom | `20ed89a4-0d24-47ea-97a8-a62766854491` | `22fda880` | 2.122 | `caption/15ukma_14des_ceknomorizinedar_caption_butir5_20des.txt` | **ya** |
| Carousel kesepakatan keluarga | `5b8a6ee2-7bb4-4374-94a3-d5f87b478925` | `d6f0b78e` | 2.124 | `caption/15ukma_15des_kesepakatankeluarga_caption_butir5_19des.txt` | **ya** |

Seluruhnya `ready: true`, `credits: 0`, `status: draft`, `scheduledFor: null`.

**Koreksi terhadap tabel 20 dan 21 Desember di atas:** revisi reel pasang
aplikasi tidak dikenal kini `fcdbd511` dengan caption 2.125 karakter, bukan
`95c0c6ac` 2.134. Monev 22 Desember sore menyisipkan Aturan Format butir 5 dan
memperbarui drafnya; laporan putaran 22 Desember pagi mendahului perubahan itu.

Revisi di atas kini juga tersimpan di `tools/ig2/antrean.json` sebagai
`vidiq_revisi_terakhir_dibaca`. Putaran berikutnya wajib membaca ulang draf dan
membandingkannya dengan kolom itu: **kalau revisinya berbeda, berkas caption di
repositori sudah basi dan sapu caption `putaran.py` sedang mengukur teks yang
bukan teks yang akan tayang.** Perbandingan ini tidak dapat dikerjakan oleh kode
karena menuntut panggilan MCP.

## Catatan nama repositori, 23 Desember 2026

`git push` dijawab peladen dengan `This repository moved. Please use the new
location: https://github.com/isukma/IG-Post.git`. Nama repositori kini berhuruf
besar. Push dan `ls-remote` tetap berhasil lewat nama lama karena GitHub
mengalihkannya, dan keempat alamat raw huruf kecil tetap HTTP 200. Risikonya
dicatat sebagai butir keputusan nomor 9: kalau pengalihan itu dicabut, keempat
alamat media akan 404 sekaligus sementara draf vidIQ sudah memegang alamat lama.
