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
| Reel pasang aplikasi tidak dikenal (semula 13 Des 23.40) | `3f6a63e6-f0f1-435c-82ba-86069826f418` | `95c0c6ac` | `d8160035-02b2-4b82-bb07-c81bae0be163` | 1 video |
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
