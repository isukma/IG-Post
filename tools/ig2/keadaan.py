#!/usr/bin/env python3
"""keadaan.py — adu shorts/state.json dengan keadaan penjadwal yang sebenarnya.

Sebabnya, dan ini temuan monev 28 Desember 2026 sore. `jalur.py` (butir x)
sudah mengadu daftar sasaran `tools/ig2/antrean.json` dengan entri penjadwal
yang hidup. Tetapi kanal YouTube menyimpan catatan KEDUA atas kenyataan yang
sama — `shorts/state.json`, langkah 7 RUNBOOK-SHORTS — dan catatan kedua itu
tidak pernah sekali pun diadu dengan penjadwal.

Akibatnya terukur pada putaran ini: ketiga Shorts s008 s.d. s010 dijadwalkan
ulang 26 Desember 2026 sore dari 12/13/14 Des 19.00 ke 1/2/3 Jan 2027 19.00,
dan `updateScheduledPost`/`createScheduledPost` memberi id baru. `state.json`
tetap mencatat slot Desember dan post_id yang sudah mati selama dua hari,
tanpa satu pun pemeriksaan yang dapat menemukannya — bentuk butir t (data yang
tidak dapat menyatakan dirinya basi) pada berkas yang berbeda.

Ini bukan sekadar pembukuan. Langkah 6 RUNBOOK menyuruh tugas produksi
YouTube memeriksa `getScheduledPosts` supaya tidak ganda, tetapi slot yang
DIANGGAP sudah terpakai dibacanya dari `state.json`. Catatan yang berhenti di
14 Des dengan `schedule_end` 31 Des tidak punya cara memberi tahu bahwa 1, 2
dan 3 Januari 19.00 sudah terisi.

Pemakaian:
  python3 tools/ig2/keadaan.py --jadwal <keluaran getScheduledPosts>... \
      [--state shorts/state.json]

Kode keluar: 0 lulus, 1 ada temuan, 2 vonis DITAHAN (masukan tidak cukup).
Pola kode 2 mengikuti kuota.py, sumbu.py dan jalur.py: lebih baik menahan
vonis daripada meluluskan tanpa bahan (butir o).
"""
import argparse, json, os, sys

AKAR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def muat_jadwal(berkas):
    entri = {}
    for b in berkas:
        with open(b, encoding='utf-8') as f:
            d = json.load(f)
        for e in d.get('data', []):
            entri[str(e['id'])] = {
                'id': str(e['id']),
                'tanggal': e['publicationDate']['dateTime'],
                'jejaring': (e.get('providers') or [{}])[0].get('network'),
                'status': (e.get('providers') or [{}])[0].get('status'),
                'draft': e.get('draft', False),
                'uuid': str(e.get('uuid', '')),
            }
    return entri


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jadwal', nargs='*', default=[])
    ap.add_argument('--state', default=os.path.join(AKAR, 'shorts', 'state.json'))
    a = ap.parse_args()

    if not a.jadwal:
        print('VONIS DITAHAN: --jadwal tidak diisi, keadaan penjadwal tidak terbaca.')
        print('Catatan ini BUKAN kelulusan (butir o).')
        return 2

    entri = muat_jadwal(a.jadwal)
    if not entri:
        print('VONIS DITAHAN: berkas --jadwal tidak memuat satu pun entri.')
        return 2

    with open(a.state, encoding='utf-8') as f:
        st = json.load(f)
    shorts = st.get('shorts', {})
    if not shorts:
        print('TEMUAN: shorts/state.json tidak memuat satu pun Short.')
        return 1

    tgl = sorted(e['tanggal'][:10] for e in entri.values())
    cak_a, cak_b = tgl[0], tgl[-1]
    print(f'KEADAAN SHORTS — {len(shorts)} Short tercatat, {len(entri)} entri penjadwal')
    print(f'  cakupan masukan penjadwal : {cak_a} s.d. {cak_b}')
    print()

    temuan, diperiksa, luar = [], 0, 0
    slot_terakhir = ''
    for slug in sorted(shorts):
        d = shorts[slug]
        slot, pid = d.get('slot', ''), str(d.get('post_id', ''))
        slot_terakhir = max(slot_terakhir, slot[:10])
        if not pid or pid == 'None':
            temuan.append(f'{slug}: TIDAK MENYEBUT post_id')
            print(f'  {slug:30s} TEMUAN — tidak menyebut post_id')
            continue
        if not (cak_a <= slot[:10] <= cak_b):
            luar += 1
            print(f'  {slug:30s} di luar cakupan masukan ({slot[:10]}) — tidak divonis')
            continue
        diperiksa += 1
        e = entri.get(pid)
        if e is None:
            temuan.append(f'{slug}: post_id {pid} tidak ada di penjadwal')
            print(f'  {slug:30s} TEMUAN — post_id {pid} TIDAK ADA di penjadwal '
                  f'(slot tercatat {slot[:16]})')
            continue
        catat = []
        if e['tanggal'][:16] != slot[:16]:
            catat.append(f"SLOT BASI — tercatat {slot[:16]}, penjadwal {e['tanggal'][:16]}")
        if e['jejaring'] != 'youtube':
            catat.append(f"JEJARING TIDAK COCOK — penjadwal {e['jejaring']}")
        if catat:
            for c in catat:
                temuan.append(f'{slug}: {c}')
            print(f'  {slug:30s} TEMUAN — ' + '; '.join(catat))
        else:
            print(f'  {slug:30s} cocok — {e["status"]} pada {e["tanggal"][:16]} (id {pid})')

    se = st.get('schedule_end', '')
    print()
    if se and slot_terakhir and se < slot_terakhir:
        temuan.append(f'schedule_end {se} lebih awal dari slot terakhir {slot_terakhir}')
        print(f'  schedule_end {se} TEMUAN — lebih awal dari slot terakhir {slot_terakhir}')
    else:
        print(f'  schedule_end {se} — tidak lebih awal dari slot terakhir {slot_terakhir}')

    print()
    print(f'  divonis {diperiksa}, di luar cakupan {luar}, temuan {len(temuan)}')
    if temuan:
        print('\nKEADAAN MENEMUKAN:')
        for t in temuan:
            print('  -', t)
        return 1
    print('\nKEADAAN LULUS: setiap Short yang masuk cakupan menunjuk entri penjadwal '
          'yang ada, pada slot yang sama.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
