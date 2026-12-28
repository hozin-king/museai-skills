---
name: yt-retention
description: "Read a YouTube Studio audience-retention export and find where viewers actually leave, then say what to change. Use for \"why do people stop watching\", \"my retention is bad\", a pasted retention chart or CSV, or \"fix my pacing\"."
---

# yt-retention

The retention graph is the only honest feedback YouTube gives you. Almost nobody exports it.

```bash
python3 ~/workspace/custom-skills/yt-retention/retention.py retention.csv --duration 600
python3 ~/workspace/custom-skills/yt-retention/retention.py retention.csv --transcript transcript.srt
```

Getting the file: Studio -> a video -> Analytics -> Engagement -> the audience-retention chart ->
the download icon -> "Audience retention".

## Three different problems

- **HOOK LEAK** - what is lost in the first 30 seconds. Under 25% is healthy. This is always the
  first thing to fix and it is always the first fifteen seconds of script, never the edit.
- **CLIFFS** - single steep drops. A cliff is a moment: a topic change with no signposting, a
  sponsor read, a long setup. With `--transcript` the tool prints what was being said there, which
  is what makes the report actionable instead of interesting.
- **SLIDE** - the steady bleed across the middle. A flat slide is pacing. The fix is cutting, not
  rewriting.

## What to hand back

Name the single biggest leak and one change for it. Not a list of five. Then, only if asked, the
rest. And if the hook leak is healthy and the slide is flat, say the video is fine and the problem
is packaging - send them to `/yt-package`.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**

## Upgrade Kings — retensi Shorts Hozin Wate (28 Des 2026)

Untuk Shorts channel Kings, baca retensi bersama `shorts_berhenti_scroll` dengan dua metrik utama
Studio, bukan grafik video panjang saja:

- **Tetap menonton** (viewed vs. swiped away) = berhasil menghentikan scroll. Target Kings
  minimal 60% baru lumayan, 70% kuat, 80% kelas viral mapan. Patokan channel: Danau Nyos naik
  45,8% → 56,4%; Danau Ranau 48,3% sampel awal kecil. Sampel kecil jangan dijadikan vonis dan
  selalu bandingkan pada umur video yang sama.
- **Rata-rata durasi tonton vs durasi (APV)** = berhasil menahan sampai habis. Target internal
  ≥85% untuk Shorts 25–35 detik; di atas 100% berarti loop bekerja.
- **Subscribe per 1.000 penayangan** dicatat sebagai bonus sesudah dua metrik di atas; ajakan
  subscribe yang menurunkan APV dipindah ke titik puas atau dihapus.

Diagnosis baku (satu variabel diubah tiap video, dicatat di log eksperimen paket hook):
tetap menonton rendah + APV tinggi = perbaiki frame pertama/hook; tetap menonton tinggi + APV
rendah = potong tengah dan rapatkan re-hook 5–7 detik; keduanya rendah = ganti sudut/topik;
keduanya tinggi tapi penayangan berhenti = ulangi tipenya dengan topik baru dan uji jam lain,
jangan buang format; penayangan tinggi + subscribe rendah = perbaiki janji seri dan ajakan
menyatu cerita, bukan hook-nya. Penanda AI tidak disentuh, live tidak pernah dihentikan.
