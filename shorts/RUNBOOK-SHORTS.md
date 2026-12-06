# RUNBOOK — YouTube Shorts @15ukma (English, tanpa narasi)

Keputusan pemilik (6 Des 2026): channel YouTube @15ukma beralih ke **YouTube Shorts berbahasa Inggris**, 25–45 detik, **tanpa voice-over**, teks kinetik + musik sintesis sendiri. Video panjang berbahasa Indonesia (yt/) DIHENTIKAN sampai ada keputusan baru.

Metricool: blogId `7328338`, zona `Asia/Jakarta`, channel `UC2Hl31l68Kl5cW5W25lcreA`.
Slot tayang harian: **19.00 WIB** (12.00 UTC). Short #1 tayang 6 Des 2026 10.40 WIB (Metricool ID 456016455).

## Alur satu Short
1. Pilih topik berikutnya dari daftar di bawah yang belum ada di `shorts/specs/`.
2. Riset: minimal 2 sumber resmi berbahasa Inggris (FTC, FBI IC3/PSA, CISA, NCSC UK, Scamwatch AU, Action Fraud UK, Get Safe Online, pusat bantuan resmi Google/Apple/WhatsApp/Meta/Microsoft). Buka halamannya, jangan hanya cuplikan pencarian. Catat tanggal cek.
3. Tulis `shorts/specs/sNNN-slug.json` mengikuti `s001-apk-parcel.json`: 6–8 adegan, total 30–45 detik (maks 59), hook ≤ 8 kata di adegan 1, kalimat pendek, angka hanya bila bersumber, `src` diisi pada adegan berisi klaim. `description` memuat daftar sumber + tautan + tanggal cek + disclaimer. `title` ≤ 70 karakter, diakhiri `#shorts`. 10 tag.
4. Render: `python3 shorts/render_short.py shorts/specs/sNNN.json --bg-dir shorts/backgrounds --out shorts/_out` (bila `shorts/backgrounds/` tidak ada, latar bawaan dipakai). Lihat 4 frame (detik 2, ~35%, ~70%, akhir); pastikan teks tidak terpotong dan berada di zona aman.
5. Salin MP4 ke `media/yt-shorts/`, commit + push, pastikan URL raw HTTP 200.
6. `createScheduledPost`: providers youtube, media [raw URL], text = description, `youtubeData {title, type:"short", privacy:"public", tags, category:"EDUCATION", madeForKids:false, isAiGeneratedContent:false}`, autoPublish true, tanpa videoThumbnailUrl. Periksa `getScheduledPosts` dulu agar tidak ganda.
7. Catat di `shorts/state.json`: slug, tanggal slot, ID Metricool.

## Aturan kepatuhan (wajib, tanpa pengecualian)
- **Fakta**: setiap klaim dan angka dari sumber resmi yang dibuka langsung; bila ragu, buang klaimnya. Tidak menebak menu aplikasi; tulis "menu names vary" bila perlu.
- **Hak cipta**: teks ditulis sendiri (tanpa menyalin kalimat sumber lebih dari frasa pendek); font Inter (SIL OFL); musik disintesis sendiri oleh `render_short.py`; tanpa logo, tangkapan layar, atau video pihak lain; latar Canva Pro hanya dari desain milik pemilik.
- **Merek**: nama produk hanya disebut sebagai fakta (nominatif), tanpa logo, tanpa kesan afiliasi; disclaimer "Not affiliated with..." di deskripsi.
- **Pencemaran nama baik / UU ITE**: jangan menuduh perusahaan, orang, atau negara tertentu sebagai pelaku. Pakai contoh generik atau contoh yang dipublikasikan lembaga resmi. Tanpa hoaks, tanpa SARA, tanpa politik, tanpa ujaran kebencian.
- **Data pribadi / UU PDP**: tanpa nama, nomor telepon, rekening, email, wajah, atau data pribadi siapa pun, termasuk contoh "nyata" dari media sosial.
- **Keamanan**: hanya edukasi pencegahan dan pemulihan; jangan pernah menjelaskan cara melakukan penipuan atau membuat malware.
- **YouTube**: konten edukasi orisinal, bukan reupload; variasikan struktur, warna aksen, dan hook antar video untuk menghindari kesan konten massal; jangan menargetkan anak-anak (madeForKids false); tanpa data internal BPOM.

## Daftar topik (urut)
2. Family emergency call with a cloned voice — the family code word
3. Never share a verification code (OTP), even with "support"
4. Messaging-app takeover via a 6-digit code + turn on two-step verification
5. "Your account is compromised, move money to a safe account" bank impersonation
6. Unpaid road toll / parking fine text scam
7. Paid-to-like "task" job scams
8. Deepfake celebrity investment ads
9. Recovery scams after you've been scammed
10. Passkeys vs passwords
11. Turn on 2-step verification for your email first
12. QR code scams (quishing)
13. Fake marketplace "payment received" links
14. Crypto romance / "pig butchering" investment scams
15. Fake tech-support pop-ups
16. Anyone demanding gift cards is a scammer
17. SIM swap warning signs
18. Public Wi-Fi: what's actually risky
19. Things you should never type into an AI chatbot
20. How to spot AI-generated images
21. Fake customer-service numbers in search results
22. Government impersonation calls
23. Check if your email was in a data breach
24. 2-minute app permissions audit
25. Read the real domain in a link
26. Fake invoice / business email compromise
27. Why software updates matter
28. Lock screen + Find My Device setup
29. Where to report a scam (IC3, ReportFraud, Action Fraud, Scamwatch)
30. Recap: 10 scams to warn your family about


## PEMBARUAN 6 Des 2026 — Mesin v2 (WAJIB dipakai mulai Short #3)

Mesin: `shorts/render_short.py` (v2). Versi lama tidak dipakai lagi.

### Aturan format (mengikuti pola Shorts yang sedang naik)
1. Durasi 15–30 detik (maksimal 35). Total `dur` semua adegan < 35.
2. Adegan 1 = hook gaya peringatan: `card` dengan `"big": true`, kicker "WARNING" / "SCAM ALERT" / "STOP", teks ≤ 8 kata.
3. Setiap video wajib memuat minimal 3 tipe adegan berbeda dari: `card`, `chat`, `quiz`, `count`, `myth`.
4. Tampilkan contoh pesan penipuan dengan `chat` (fiktif, beri label red flag) bila topiknya pesan/telepon.
5. Rotasi tema berurutan per video: alert → cyber → mint → violet → sunset → ulang. Rotasi mood: tense → upbeat → calm.
6. Adegan terakhir: ajakan berbagi + "Follow @15ukma" (mendorong putar ulang dan share).
7. Prioritas topik musiman Desember: belanja liburan, paket/kurir, kartu hadiah, amal palsu, tiket/travel.

### Kepatuhan (tetap)
- Fakta hanya dari sumber resmi (FTC, FBI IC3, CISA, NCSC UK, Scamwatch AU, Google/Apple/Microsoft help); sebut sumber di adegan (`src`) dan deskripsi.
- Nomor, nama, akun, tautan dalam `chat` harus fiktif; jangan logo/merek pihak lain; tanpa politik; tanpa data instansi.
- Cek frame sebelum unggah: tidak ada teks keluar zona aman, tidak ada teks terpotong.

Contoh spec v2: `shorts/specs/s002-voice-clone-family.json`.

### Latar Canva (aktif sejak 6 Des 2026)
- Domain ekspor Canva sudah dibuka. Latar dari desain Canva `DAHc66mPvbw` disimpan di `shorts/bg/`: `alert.png` (kuning/peringatan), `cyber.png` (sian), `sunset.png` (merah).
- Render SELALU dengan: `python3 shorts/render_short.py <spec> --bg-dir shorts/bg --out out`.
- Tema `alert`, `cyber`, `sunset` otomatis memakai latar Canva; `mint` dan `violet` memakai latar buatan mesin. Urutan rotasi tetap: alert → cyber → mint → violet → sunset.
- Ekspor ulang dari Canva (tanpa memakai jatah AI) hanya bila desain latar diubah.
