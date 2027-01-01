# PR.SOCIAL Automation

Sumber: https://github.com/KuramoSudekai/kuramo-skills/tree/main/pr-social-automation,
commit terpin `c29c3e2bf6067633be89f1b68f2bf2c1bbd53c28` (30 Desember 2026),
versi skill 1.0.0. Repo sumber tidak menyertakan berkas lisensi. Dipasang
1 Januari 2027 atas persetujuan eksplisit Kings meski kloningnya gagal
pemeriksaan risiko eksekusi; isinya hanya dokumen, tidak ada skrip.

## Batas tegas Kings (mengalahkan semua bagian lain skill ini)

- TIDAK PERNAH dipakai pada akun Hozin Wate atau akun utama Kings mana pun
  (YouTube, Instagram, TikTok, Facebook, X, dan sejenisnya). Channel utama
  Kings adalah etalase kualitas dan tidak jadi taruhan tugas berbayar.
- Hanya boleh jalan pada akun terpisah khusus tugas yang Kings siapkan sendiri
  dan perintahkan eksplisit untuk dipakai. Tanpa akun terpisah dan perintah
  eksplisit itu, skill ini tidak menjalankan apa pun: tidak daftar, tidak
  login, tidak menyambungkan akun, tidak mengerjakan tugas.
- Tidak ada batch terjadwal yang jalan sendiri. Pemasangan skill ini bukan
  setup otomatis dan bukan izin membuat jadwal. Setiap batch hanya jalan
  sesudah perintah eksplisit Kings untuk batch itu, dengan ukuran batch dan
  akun tugas yang jelas. Jadwal hanya boleh untuk pengingat/cek baca-saja bila
  Kings memintanya.
- Tidak ada kredensial disimpan di berkas atau lewat chat: kata sandi, OTP,
  token, cookie, dan seed phrase tidak dicatat, tidak diulang, tidak ditulis
  ke ledger. Login hanya lewat alur isian aman tersimpan.
- Penarikan saldo hanya atas keputusan eksplisit Kings ke dompetnya sendiri,
  sesudah metode, minimum, dan biaya dicek ulang di halaman live.
- Berhenti seketika pada peringatan platform, blokir aksi, captcha berulang,
  atau tantangan login, lalu laporkan pesan persisnya. Akun bisa dibatasi atau
  diblokir platform karena engagement berbayar dan PR.SOCIAL tidak
  bertanggung jawab; risiko itu disampaikan apa adanya sebelum batch pertama.

## Cara mulai (hanya sesudah Kings memerintahkan)

1. Pastikan akun tugas terpisah yang Kings siapkan sudah jelas, dan baca
   keadaan akun serta akun sosial tersambungnya. Bila penyambungan belum
   selesai, pandu Kings menyelesaikan satu langkah itu, lalu berhenti menunggu
   perintah berikutnya.
2. Usulkan ukuran batch awal kecil untuk akun baru, tugas gratis saja, urutan
   bayaran per menit, jeda tidak beraturan, berhenti pada peringatan apa pun,
   laporan sesudah tiap batch. Kings menyetujui dulu sebelum batch jalan.
3. Batch pertama berupa cek baca-saja: status akun dan daftar tugas saja,
   tanpa aksi, lalu laporkan apa yang layak dikerjakan.
4. Batch berikutnya hanya jalan atas perintah Kings berikutnya. Kata "pause"
   menghentikan, "stop" mengakhiri pemakaian skill ini sampai Kings
   memerintahkan lagi.

## Purpose

Run PR.SOCIAL earning tasks as a managed system instead of manual tapping: check the account, pick the best-paying available tasks, execute them at a human pace, verify each result on the platform, and report balance and blockers honestly. The goal is steady small income without burning the account.

## Account setup gate

- Verify the account state before any task work: balance, connected social accounts, task counts per category, and whether tasks are locked. Report the exact blocker when locked instead of guessing.
- Connect social accounts only through the platform's own linking flow. When a bio code or verification step is required, place the code exactly as shown, run the platform check, and report the check result verbatim: passed, pending, or failed with the stated reason.
- One person, one PR.SOCIAL account. Never create a second account to reset limits, and never connect someone else's social account.
- A dedicated task account separate from every main account is mandatory (see
  Batas tegas Kings above). If Kings has not prepared and explicitly named
  one, stop before any linking or task work.

## Task selection

- Rank available tasks by pay per minute, not by headline pay. A small task finished in one minute beats a larger task that takes ten.
- Prefer tasks the connected accounts can actually complete and verify: follow, like, comment, repost, story view, and content posting where the brief is clear.
- Skip tasks that require payment, deposits, purchases, app installs with subscriptions, wallet connection, or sending personal documents. Paid-view schemes and view-selling are never automated.
- Read the brief before acting. When the brief demands a specific caption, hashtag, link, or disclosure, follow it exactly; when it forbids disclosure that the law or platform requires, skip the task and say why.

## Execution pace

- Work in batches the user approves, sized to the account's age and history. A fresh account starts small; an established account with clean history can run larger batches.
- Space actions with irregular human-like pauses, tens of seconds apart, never metronome timing and never simultaneous bursts across accounts.
- Vary the order of task types inside a batch so the pattern does not read as a script: mix follows, likes, and comments instead of fifty identical actions in a row.
- Stop the batch immediately on any platform warning, action block, captcha loop, or login challenge, and report the exact message. Continuing through a warning is how accounts die.
- Never unfollow or unlike completed task actions to recycle them. Completed means completed.

## Comment tasks

- Instagram Comment tasks are part of the automation when the owner approves them, alongside Follow tasks. Verified live on 30 Dec 2026: a comment campaign paid $0.0057 per task, far above a Follow, but slots were taken by other users within seconds and both attempts were rejected with "all slots taken", so zero comment tasks completed that day. Treat comment slots as a race: start immediately when one appears, and record a lost slot as attempted-but-rejected, never as completed.
- Comment briefs are not free text. The flow is: copy the exact comment text PR.SOCIAL provides, open the post, post that exact text from the task account, then upload a full-screen unedited screenshot showing the comment on the named page. Never edit the screenshot, never substitute your own wording when the brief supplies text, and skip the task if the supplied text is misleading, abusive, or forbids required disclosure.
- When the brief does allow free text, write a short natural comment matching the post, in the post's language, varied every time, no template repetition, no links, no income promises.
- Pace comment tasks in small batches of at most 5, with irregular pauses of roughly 10-20 seconds, mixed with Follow tasks where sensible so the pattern does not read as a script. Stop on any platform warning, captcha loop, or verification challenge.
- Verify each comment task on the dashboard afterwards: paid, under review, rejected, or slot lost. A comment visible on Instagram without a PR.SOCIAL record earns nothing and is reported as unrecorded, not completed.

## Like tasks

- Instagram Like tasks are part of the automation when the owner approves them, alongside Follow and Comment. Verified live on 30 Dec 2026: one Like task paid $0.001, completed and verified under review on the dashboard. Likes are simple but pay the least, so rank them below Comment and Follow by pay per minute and use them to fill gaps when Follow slots are exhausted.
- Never unlike a completed Like task to recycle it. Verify each Like on the dashboard afterwards: paid, under review, or rejected.

## Content tasks

- For posting tasks, prepare the media and caption first, quality-check the exact file and text, and show the user the finished package before posting unless the user has granted standing posting permission for this platform.
- Captions must read like the account owner wrote them: short, specific, no template filler, no engagement bait, no income promises.
- Verify the post is live on the social account, then submit the link to PR.SOCIAL and confirm the submission status changed. A post that exists but was never submitted earns nothing.

## Verification and reporting

- After each batch, re-read the platform state: tasks completed, tasks pending verification, balance before and after. Report numbers from the dashboard, never from memory of what was attempted.
- Distinguish four states plainly: done and paid, done awaiting verification, attempted but rejected with reason, and blocked before starting. Never round a partial batch up to complete.
- Keep a simple ledger per day: date, batch size, task types, balance change, warnings received. The ledger is what proves whether the system earns or just moves.
- When balance does not move after verified completions, check the platform's payout threshold, hold period, and verification delay before promising money. Small balances are not income until withdrawable.

## Automation boundaries

- Automate checking, ranking, pacing, verification, and reporting freely. The social actions themselves stay at human pace inside the user's approved batch size.
- Scheduling is allowed for checks and reminders. Scheduled unattended action bursts are not: a batch runs when the user starts it or under a standing schedule the user explicitly set with batch size and pace named.
- Login uses the saved credential through the secure flow. Passwords never travel through chat, and a login failure is reported with the exact step that failed instead of retried in a loop.
- Support tickets, account deletion, relinking a social account, and withdrawal requests stop for the user's explicit decision, with the options and consequences stated first.

## Pre-run checklist

Before every batch, confirm in order: account state read from the dashboard, connected social account matches the recorded task account, task list filtered to free completable tasks, batch size and pace approved by the owner, no active warning or block on the account, and the ledger open to record results. Any unchecked item stops the batch before it starts.

Comments and posts drafted by the agent wait in an approval queue unless the owner granted standing permission. Sensitive steps always stop for the owner: login challenges, account linking, withdrawal, payment details, and any request for password, OTP, seed phrase, cookie, or token, none of which are ever stored or repeated.

## Bot verification and slot races

- A stuck bot verification (Cloudflare or similar) is a stop sign for that route, not a puzzle to brute-force. Verified live 29-30 Dec 2026: the cloud browser repeatedly failed PR.SOCIAL human verification, while the owner's phone in-app browser, where the session already lives, worked. Run PR.SOCIAL in the owner's device browser when their session lives there, never move a stuck login to another browser or account to get around verification, and never create a second account because verification is stuck.
- Linking verification is separate from bot verification: a bio code that will not pass is fixed by checking the code is exact in the task account bio and pressing the platform Check once, then reporting the verbatim result. Repeated Check presses, relinking, or deleting the attempt need the owner's decision.
- Slots are a race. "All slots taken" on Start means another user took the slot in seconds; it is not a block and not a completed task. Reload the task list and try the next task instead of stopping at the first rejection. Stop only after several reloads show Follow, Comment and Like all exhausted, or a real warning appears.
- Tasks refill through the day as advertisers add slots; there is no official refill hour. An empty list now is not proof the day is over. Report the balance, under-review count, and that the owner can say "gas" again later.
- Withdrawal facts verified 29 Dec 2026: USDT BEP20 minimum $0.10 with no fee was the cheapest route, a five-minute security delay applies before the payout queue, and the form accepts whole cents only. Always recheck methods, minimums and fees on the live page before withdrawing, and withdraw only on the owner's explicit decision to their own wallet.

## Failure handling

- A locked task list usually means an unlinked account, an unfinished verification, or a platform-side restriction. Diagnose from the dashboard text, present the fix options, and let the user choose before deleting or relinking anything.
- When the platform balance stays at zero across verified work, say so plainly and recommend pausing or quitting with the evidence, instead of running more batches on hope.
- Record every warning, block, and rejected task in the ledger with its date, so the next batch size is set from evidence, not optimism.
