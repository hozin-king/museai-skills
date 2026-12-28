---
name: yt-shorts
description: "Find the Shorts hiding inside a long video and write them, using the transcript to pick self-contained moments. Use for \"cut this into shorts\", \"clip this\", \"repurpose this video\", \"what should I clip\"."
---

# yt-shorts

A Short cut out of a long video is not a clip of the best moment. It is a moment that **survives
without the video around it**, which is a much smaller set.

## Picking

Read the transcript and find spans of 20-55 seconds where all three are true:

1. It opens on a complete thought. If the first sentence needs the previous minute, it is not a Short.
2. There is a turn in it - a claim, then something that complicates or proves it.
3. It ends on a line, not a trail-off.

Rank the candidates and show the user the top five with their timecodes and first line, so they can
reject one without reading the whole transcript.

## Writing each one

- **A NEW first line.** The long video's line assumes context this viewer does not have. Write the
  replacement and run it through `~/workspace/custom-skills/yt-script/hookscore.py`.
- **On-screen text for the first two seconds**, different words from the spoken line.
- **A loop point**: what the last line sets up so the first line answers it.
- Vertical framing note - what gets cropped out of a 16:9 frame and whether that matters.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**

## Upgrade Kings — berhenti scroll & tetap menonton (28 Des 2026)

Untuk channel Hozin Wate Kings, skill ini wajib dibaca bersama `shorts_berhenti_scroll`.
Prioritasnya berurutan dan tidak boleh dibalik: (1) berhenti scroll lewat frame pertama tes mute
dan hook 0–2 detik, target tetap menonton minimal 60%; (2) tetap menonton sampai habis dan loop,
target APV ≥85% durasi; (3) kepuasan komentar/bagikan; (4) subscribe sebagai bonus yang menyatu
cerita, diukur per 1.000 penayangan, tidak pernah sebelum daging pertama dan tidak jadi outro.

- Tiap Shorts dibuatkan **tiga varian hook** dari rumus yang digilir (taruhan POV + angka,
  kontradiksi, skala mustahil, kepemilikan aneh, perbandingan benda dikenal, pertanyaan bagaimana,
  peringkat, detail ditanam), dinilai gerbang mutu `shorts_berhenti_scroll` (minimum 85/100,
  tidak ada kategori nol) sebelum render.
- Frame pertama sudah bergerak, subjek aneh besar 40–60% frame, satu teks 3–5 kata beda dari
  narasi; konteks lebar sesudah hook. Komposisi dan kalimat judul digilir anti-templat.
- Re-hook tiap 5–7 detik, visual berubah tiap 1,5–3 detik sinkron narasi, payoff dibayar lunas,
  kalimat/frame terakhir loop ke awal, tanpa outro.
- Potongan dari video panjang pun tunduk aturan yang sama: momen yang dipilih harus bisa dibuka
  ulang dengan frame pertama dan hook baru yang lulus gerbang mutu, bukan sekadar klip terbaik.
- Publikasi tetap atas persetujuan Kings, upload pertama private, penanda AI diurus Kings sendiri.
