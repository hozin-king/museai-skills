# CLI-Anything — CLI terstruktur untuk aplikasi GUI

Sumber: HKUDS/CLI-Anything https://github.com/HKUDS/CLI-Anything commit
`34f519533bc175d2fe287ab8316b0dd99bb9cc43`, lisensi Apache-2.0 (LICENSE di
folder ini). Kings menyetujui pemasangan eksplisit 2026-12-30 meski gagal
pemeriksaan risiko eksekusi. Yang dipasang HANYA skill metodologi ini dan
CLI-Hub. Harness aplikasi lain (GIMP, Blender, LibreOffice, OBS, Godot, dst)
TIDAK dipasang sekaligus; pasang satu per satu hanya bila dibutuhkan dan atas
perintah eksplisit Kings.

Pakai saat Kings minta membuat/menyempurnakan/menguji/memvalidasi CLI harness
untuk aplikasi GUI atau repo source, atau mencari harness yang tersedia di
CLI-Hub, supaya aplikasi yang biasanya diklik GUI-nya bisa dioperasikan lewat
perintah terstruktur beroutput JSON yang bisa dites.

## Baca metodologi penuh dulu

1. `references/HARNESS.md` — metodologi dan aturan mutu lengkap.
2. Mode yang cocok di `references/commands/`: `cli-anything.md` (build),
   `refine.md`, `test.md`, `validate.md`, `list.md`.
3. `references/guides/` hanya yang relevan: auto-save/dry-run,
   filter-translation, mcp-backend, preview-methodology, pypi-publishing,
   session-locking, skill-generation, timecode-precision.
4. Skrip pendukung di `scripts/`: `repl_skin.py` disalin ke harness sebagai
   `utils/repl_skin.py`, `preview_bundle.py` sebagai `utils/preview_bundle.py`,
   `skill_generator.py` + `scripts/templates/SKILL.md.template` untuk
   membuat SKILL.md harness.

## CLI-Hub terpasang

- Source: `~/workspace/tools/cli-hub/` (versi 0.4.1), matriks katalog di
  `~/workspace/tools/cli-hub-matrix/`.
- Perintah: `~/workspace/tools/cli-hub-venv/bin/cli-hub`
- Analitik anonim WAJIB mati: awali setiap pemanggilan dengan
  `CLI_HUB_NO_ANALYTICS=1`.
- Contoh aman (baca saja): `CLI_HUB_NO_ANALYTICS=1 .../cli-hub list --json`,
  `.../cli-hub search blender --json`, `.../cli-hub info gimp`.
- `cli-hub install <nama>` memasang harness aplikasi: hanya atas perintah
  eksplisit Kings per aplikasi, satu per satu, sesudah membaca apa yang akan
  dipasang. Pemasangan tidak memberi kredensial apa pun dan tidak
  menghubungkan layanan berbayar.

## Aturan harness (ringkas, detail di HARNESS.md)

- Utamakan backend aplikasi asli, bukan reimplementasi.
- Subcommand Click one-shot + mode REPL bawaan, output `--json`.
- State sesi dengan undo/redo bila target mendukung; auto-save mutasi
  one-shot dan dukung `--dry-run`; tulis berkas sesi terkunci.
- Struktur: `<software>/agent-harness/` berisi `<SOFTWARE>.md`, `setup.py`,
  `cli_anything/<software>/` dengan core/, utils/, tests/.
- Tes: tulis TEST.md sebelum kode tes; `test_core.py` unit,
  `test_full_e2e.py` alur berkas asli + backend asli; verifikasi hasil
  render/ekspor secara programatik, bukan hanya exit code; uji perintah
  terpasang `cli-anything-<software>`.
- Packaging: namespace package `cli_anything/` tanpa `__init__.py` di atas,
  console_scripts `cli-anything-<software>`, sertakan SKILL.md harness.

## Laporan

Sebutkan aplikasi target dan path source, berkas yang ditambah/diubah,
perintah validasi yang dijalankan, dan risiko/batas backend yang terbuka.
