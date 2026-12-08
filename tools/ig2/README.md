# Mesin render @15ukma

Salinan cadangan mesin render Instagram. Kontainer kerja tidak permanen dan
sudah terhapus dua kali (7 dan 8 Desember 2026); berkas di sini supaya tidak
perlu dibangun ulang dari nol lagi.

Pemakaian:

    mkdir -p /home/claude/ig2
    cp tools/ig2/*.py /home/claude/ig2/
    cd /home/claude/ig2 && python3 bed.py     # membuat bed_layar.wav

Isi:

- `brand.py` — palet Brand Kit Canva `kAHZE4nGRXo`, huruf, lima gaya bingkai
  pembuka (`gaya_kartu`, `gaya_angka`, `gaya_pita`, `gaya_bandingan`,
  `gaya_kuis`), kelas `Aliran` yang mengalirkan bingkai langsung ke ffmpeg,
  dan `periksa()` untuk verifikasi integritas berkas.
- `chat.py` — tampilan percakapan: `gelembung()` dan `papan()`.
- `bed.py` — musik latar 30 detik, A minor, 84 BPM, dibuat sendiri.
- `render_09des.py` — contoh render lengkap yang terkunci ke waktu per kata
  dari ElevenLabs.

Huruf diambil dari `/mnt/skills/examples/canvas-design/canvas-fonts/`
(Bricolage Grotesque Bold, Instrument Sans, JetBrains Mono Bold).

Catatan: `ui.py` (tampilan layar pengaturan) belum dibangun ulang.
