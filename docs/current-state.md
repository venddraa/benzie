# Status sekarang

Terakhir diperbarui: 2026-11-11.

Status: **V0.1 selesai secara fungsional**, checkpoint penutup di-commit 9be42cd.
Aktif: **Q1 — diagnosis template/sampling**, atas persetujuan pengguna.

## Checkpoint terbaru — Q1

- UI4 di-commit 1b46aaa. Pengguna melaporkan respons ngaco/pertukaran nama dan
  menyetujui fokus kualitas sebelum fitur UI berikutnya.
- Config default masih 0.6B Q8_0; metadata GGUF menunjukkan Qwen3 Instruct dan
  chat template tersedia. Binary/source menyatakan Jinja enabled secara default;
  --no-agent tidak mematikannya. Role payload terpisah; bukan bukti bug role.
- Desktop temperature 0.7 berbeda dari benchmark 0. Source/default sampling dan
  rekomendasi resmi dibandingkan; belum menentukan akar penyebab tunggal.
- SamplingOptions opt-in dan format_prompt untuk audit ditambahkan ke adapter.
  Script diagnose_qwen_chat.py memeriksa marker role runtime, lalu dua profil
  sampling dengan seed yang sama pada tiga kasus sintetis. Default desktop,
  system prompt, model, dan default benchmark E1 tetap.
- 237 tests PASS. Native script gagal socket sesi asisten sebelum formatter;
  hasil nyata menunggu terminal pengguna. Tidak ada dependency baru.
- Detail/sumber/perintah: docs/chat-quality-diagnostics.md. Konteks tanggal
  masih checkpoint terpisah; kualitas jawaban belum dinyatakan diperbaiki.
- Usulan commit: `menambah audit template dan uji sampling chat`.
  Belum commit/push; tunggu laporan diagnostik dan review.

## Checkpoint sebelumnya — UI4

- UI3 di-commit d09cabe. Sidebar memiliki Ubah judul dan shortcut F2 untuk
  history aktif yang sudah memiliki pesan. Tetap tersedia tanpa model, dikunci
  ketika generation/close/storage bermasalah.
- Judul manual 1–60 karakter; whitespace dinormalisasi. Cancel/input invalid
  mempertahankan judul lama. Update title/updated_at transaksional tanpa mengubah
  pesan/draf. Skema SQLite tetap 2, tidak ada dependency baru.
- Judul ditampilkan literal; tooltip judul di-escape sebelum template Qt.
  Nama default ditampilkan apa adanya dan ID ada pada baris tanggal.
- 219 tests PASS; preview offscreen minimum diperiksa. Manual desktop pending.
  Panduan: docs/ui-rename-conversation.md. Model/sampling tetap tidak berubah.
- Usulan commit: `menambah pengubahan judul percakapan`.
  Belum commit/push; berhenti menunggu review/manual pengguna.

## Checkpoint sebelumnya — UI3

- UI2 di-commit 26c79b9, worktree bersih sebelum UI3.
- Input belum terkirim dipertahankan per percakapan saat pindah/new; marker
  Draf muncul pada sidebar. Input awal belum memiliki conversation ID juga
  dipertahankan ketika tombol Percakapan baru pertama kali ditekan.
- Kirim atau kosongkan input menghapus draf target, bukan draf percakapan lain.
  Hanya state window di memori, tidak menulis isi draf ke database/log/model.
  Draf tidak bertahan setelah aplikasi ditutup; batasnya ditampilkan pada UI.
- 206 tests PASS, tanpa dependency/migrasi atau perubahan core/model. Manual
  Fedora pending. Detail: docs/ui-session-drafts.md.
- Usulan commit: `menjaga draf pesan saat berpindah percakapan`.
  Belum commit/push; berhenti menunggu manual test/review.

## Checkpoint sebelumnya — UI2

- UI1 di-commit pengguna sebagai 0d8a4b8 (`uiiii`), worktree bersih sebelum UI2.
- Percakapan baru diberi judul dari baris pertama pesan pengguna, maksimal
  60 karakter. Pemrosesan lokal tanpa LLM; isi pesan tidak dipotong/diubah.
- Update judul awal dan insert pesan atomik. Pesan lanjutan, judul khusus,
  serta history lama yang sudah berisi pesan tidak diganti otomatis.
- Sidebar/header diperbarui setelah worker selesai; judul bertahan setelah
  restart. SQLite tetap skema 2; core/UI terpisah, tanpa dependency baru.
- 203 tests PASS. Manual desktop masih pending. Detail dan checklist:
  docs/ui-conversation-titles.md. Eksperimen sampling tetap ditunda.
- Usulan commit: `menambah judul otomatis percakapan lokal`.
  Belum commit/push; berhenti menunggu review.

## Checkpoint sebelumnya — UI1

- E6 di-commit 3ead07e. Pengguna memprioritaskan UI/UX sebelum eksperimen model
  berikutnya. Tema sunset cream/peach/oren, sidebar percakapan, header model,
  area chat berlabel dan empty state, composer multiline.
- Enter mengirim, Shift+Enter baris baru. Batal hanya terlihat saat request
  aktif. Kontrol model/history tetap dikunci selama generation. Scroll tidak
  dipaksa turun saat pengguna membaca history lama.
- QTextEdit memformat label aplikasi saja; konten user/model tetap teks literal.
  Tidak memuat HTML, link aktif, atau image dari jawaban. SQLite/core/inference/
  konfigurasi model tidak diubah. Tidak ada dependency baru.
- 196 tests PASS. Preview offscreen data sintetis diperiksa pada ukuran normal
  dan minimum, keadaan chat/kosong. Manual Fedora native masih pending.
- Detail/manual: docs/ui-sunset.md. Tema light tunggal, tanpa auto-title atau
  personalisasi tema. Eksperimen sampling ditunda, bukan diimplementasikan.
- Usulan commit: `merapikan tampilan chat dengan tema sunset`.
  Pengguna menyetujui commit/push checkpoint UI1. Manual Fedora terperinci belum
  dikonfirmasi; jangan dianggap PASS hanya dari persetujuan push.

## Checkpoint sebelumnya — E6

- E5 di-commit a1c211b. Pengguna menjalankan satu pasangan A/B, masing-masing
  10/10 generated, summary complete=true dan exit_code=0. Laporan lokal:
  data/paired-20261104T150250609690Z/summary.json.
- Ringkasan diverifikasi terhadap file individual: kontrol/parameter/runtime/
  suite/system prompt/Python/platform sama. Available RAM 9,53 vs 9,70 GiB;
  swap sistem terpakai 0 pada kedua snapshot. Satu pasangan, bukan tiga repeat.
- Median TTFT 0.6B 0,346 s, 1.7B 1,071 s; decode 59,39 vs 24,31 tok/s.
  Peak RSS child 909,37 vs 2.055,78 MiB. Bukan cold-cache/isolasi termal.
- Semua jawaban identik dengan putaran sebelumnya. Review manual tetap 9/20
  vs 11/20. Tidak menetapkan 1.7B sebagai model utama.
- Rekomendasi eksperimen berikutnya: profil non-thinking resmi Qwen dengan
  seed dan pengulangan. Belum diimplementasikan; bukan diagnosis bahwa sampling
  menyebabkan kegagalan. Sumber dan batas: docs/paired-model-review.md.
- Dokumentasi saja, kode/dependency/model desktop tetap; tes terakhir 192 PASS.
- Usulan commit: `mencatat hasil evaluasi model berpasangan`.
  Belum commit/push; tunggu review sebelum eksperimen sampling berikutnya.

## Checkpoint sebelumnya — E5

- E4 di-commit fff199c. Runner evaluate_model_pair.py menjalankan evaluator E1
  berurutan untuk kedua model, default satu pasangan 10 kasus per model.
  --pairs 3 memberi urutan AB/BA/AB; tidak ada concurrency model.
- Ringkasan per-run memuat metrik dan RAM/swap; validasi kontrol, hash artefak,
  kasus/complete. Run gagal menghentikan eksperimen; laporan lama tidak ditimpa.
- 192 tests PASS, tanpa dependency baru. Core/UI/model pilihan tidak diubah.
  Runner unit-tested dengan fake; native berpasangan menunggu terminal pengguna.
- Panduan dan batas interpretasi: docs/paired-model-evaluation.md.
- Usulan commit: `menambah evaluasi model berpasangan`.
  Belum commit/push; tunggu hasil satu pasangan dan review pengguna.

## Checkpoint sebelumnya — E4

- E3 di-commit 71e533e. Pengguna menjalankan smoke 1.7B PASS (satu startup
  5,23 s, respons dan cleanup), kemudian evaluasi 10 kasus tanpa error.
- Laporan kandidat evaluation-20261102T083108163443Z.json dibaca langsung.
  Hash model cocok pin; suite/system prompt/runtime/parameter/kasus sama
  dengan baseline. Python/kernel dan tekanan memori berbeda.
- Review manual asisten: 0.6B 9/20, 1.7B 11/20. JSON/kejujuran akses file
  membaik, tetapi premis RAG salah/aritmetika gagal dan jumlah klub dikarang.
  Belum memilih 1.7B sebagai model utama.
- 1.7B median load 1,704 s, TTFT 3,829 s, decode 15,58 tok/s, peak RSS child
  2.055,84 MiB. Available RAM lebih rendah dan swap used sistem jauh lebih
  tinggi; belum perbandingan performance terkontrol. Detail dan rubrik:
  docs/model-comparison-first-pass.md.
- Checkpoint dokumentasi saja, tidak mengubah model desktop, kode/dependency,
  prompt, atau sampling. Tes kode terakhir 184 PASS.
- Usulan commit: `mencatat perbandingan awal model lokal`.
  Belum commit/push. Tunggu review sebelum eksperimen berikutnya.

## Checkpoint sebelumnya — E3

- E2 di-commit 0edcae1. Baseline lengkap ditemukan pada laporan pengguna
  evaluation-20261020T160004146747Z.json: 10/10 generated, complete=true.
- Review manual asisten 0.6B: 9/20 berdasarkan rubrik E1. RAG, koreksi premis,
  hitungan, dan kejujuran kemampuan gagal. Bukan skor umum kecerdasan model.
- Median load 0,6121 s, TTFT 0,3675 s, decode 54,0184 tok/s; peak RSS child
  909,39 MiB. Hash runtime/suite/system prompt cocok dengan file saat review.
- Kandidat 1.7B Q8_0 tersedia, 1.834.426.016 bytes, checksum cocok pin. Smoke
  asisten port 8082 gagal membuka socket lokal; cleanup dijalankan. Native
  load/generation menunggu terminal pengguna.
- 184 tests PASS. Hanya dokumentasi review; kode/dependency/model desktop tetap.
  Detail dan perintah native: docs/model-baseline-review.md.
- Usulan commit: `mencatat baseline kualitas dan verifikasi model pembanding`.
  Belum commit/push. Menunggu smoke dan laporan evaluasi 1.7B pengguna.

## Checkpoint sebelumnya — E2

- E1 sudah di-commit 0d699c5. Baseline native tersedia baru tiga kasus; full
  suite 10 kasus menunggu terminal pengguna sebelum perbandingan kandidat.
- GGUF resmi Qwen3-1.7B dipatok pada revision/SHA256; tersedia Q8_0, bukan
  Q4_K_M pada revision yang diperiksa. Dipilih untuk eksperimen publisher resmi
  dan quant sama dengan baseline; bukan keputusan model utama.
- Script manual setup_qwen17_candidate.sh hanya menyiapkan model baru,
  download resumable HTTPS dan checksum, tanpa overwrite file final berbeda.
  Config/runtime/model lama tidak berubah. Sekitar 1,83 GB unduhan.
- 184 tests PASS dengan fixture lokal; tidak mengunduh weights. Sumber/pin,
  cara baseline lengkap dan setup ada di docs/qwen17-experiment.md.
- Unduhan, native load, dan benchmark kandidat masih pending; pengguna
  menjalankan setup di model directory utama. Tidak ada dependency baru.
- Usulan commit: `menyiapkan kandidat model pembanding Qwen3 1.7B`.
  Belum commit/push. Berhenti menunggu hasil baseline/setup dan review.

## Checkpoint sebelumnya — E1

- Suite 10 prompt sintetis tetap dan runner offline evaluasi lokal tersedia.
  Jawaban/rubrik untuk review manual, latency/load/RAM, hash artefak dan prompt
  disimpan dalam data/ yang diabaikan Git. Tidak membaca history pribadi.
- 178 tests PASS. Runner diuji dengan fake engine, bukan benchmark model asli.
  Pengguna kemudian memverifikasi tiga kasus native; ringkasan di bawah.
- Percobaan tiga kasus native dari sesi asisten menghasilkan error sebelum
  generation; pemeriksaan langsung memastikan socket lokal runtime ditolak.
  Laporan error di data/ bukan baseline kualitas dan tidak boleh dibandingkan
  dengan hasil model. Tidak ada jawaban model asli yang dinilai pada sesi ini.
- Pengguna menjalankan tiga kasus pertama Qwen3-0.6B Q8_0: semuanya generated,
  tanpa error pipeline. Laporan lokal evaluation-20261017T173115809532Z.json.
  Review respons: definisi RAG salah, premis salah justru dibenarkan, dan
  penjelasan Inggris hanya sebagian sesuai (satu kalimat, bukan dua).
  Runner terverifikasi native; kualitas belum lulus. Baru 3/10 kasus.
- Hardware diperiksa ulang: i5-13500H, 16 GB RAM, AVX2, Iris Xe; tersedia sekitar
  6,1 GiB RAM saat audit, swap terpakai sekitar 4,1 GiB. Tutup aplikasi berat.
- Shortlist riset: Qwen3-1.7B, Qwen3-4B-Instruct-2507, Qwen3.5-2B. Sumber dan
  batas kompatibilitas tercatat dalam docs/model-evaluation.md. Belum mengunduh,
  mengubah model desktop, runtime, atau menambah dependency.
- Usulan commit: `menyiapkan evaluasi kualitas model lokal`.
  Siap review/commit alat evaluasi; push dijalankan pengguna. Belum commit/push.
  Tidak memulai memory/RAG atau mengunduh kandidat pada checkpoint ini.

## Checkpoint sebelumnya — M5.3

- M5.2 di-commit (`c83a3c6`); worktree bersih sebelum langkah ini.
- Script acceptance_local_chat.py membaca konfigurasi model yang sudah ada dan
  menguji chat, reopen/continue, cancel, isolasi, serta cleanup dengan data
  sintetis sementara. Tidak menyentuh percakapan utama atau mengubah koneksi.
- 172 tests PASS, lockfile check dan dependency compatibility PASS. Script
  acceptance diuji dengan fake engine; ini bukan hasil native offline.
- Pemeriksaan source: HTTP inference loopback, child runtime lokal dengan
  opsi offline; tidak ada dependency cloud API/downloader dalam aplikasi.
- Percobaan smoke native sesi ini belum mencapai inference: konfigurasi model
  tidak ditemukan pada profil default. Simpan pilihan lewat launcher atau
  berikan --settings untuk profil yang telah dikonfigurasi.
- Panduan dan batas verifikasi: docs/acceptance-v0.1.md. Menunggu pengguna
  semula untuk alur desktop offline; sekarang sudah dikonfirmasi aman.
- Pengguna menjalankan script dengan runtime/model asli: chat/penyimpanan,
  reopen/continue, cancel/parsial/isolasi semuanya PASS. Data tes dibersihkan.
  Pengguna mengonfirmasi internet mati dan alur launcher/chat/history aman.
- Acceptance offline V0.1 PASS berdasarkan pengujian pengguna. Desktop lokal,
  pilihan model, chat, history setelah restart, serta cancel berfungsi. Ini
  penerimaan fitur, bukan pengesahan kualitas Qwen3-0.6B sebagai model utama.
- Usulan commit:
  `menambah pemeriksaan penerimaan chat lokal`.
  Belum commit/push; berhenti menunggu review checkpoint penutup.

## Checkpoint sebelumnya — M5.2

- M5.1 di-commit (`874975d`), worktree bersih sebelum langkah ini.
- scripts/desktop_launcher.py membuat shortcut per-user benzie.desktop dengan
  Python .venv -m benzie, tanpa uv/shell/sudo/download saat membuka aplikasi.
- Default launcher memakai profil XDG normal; --data-dir opsional untuk profil
  smoke. --applications-dir untuk staging. --remove hanya menghapus shortcut
  milik installer, tidak menyentuh model/config/history. Update file atomik.
- DesktopFileName aplikasi diset benzie agar cocok dengan identitas launcher.
- 169 tests PASS, termasuk validator desktop/GLib Fedora, install/update/remove
  pada direktori sementara, proteksi file lain, atomic write gagal, dan cwd lain.
- Dokumen pemasangan/pencopotan dan batas checkout development tersedia di
  docs/desktop-launcher.md. Folder proyek/.venv harus tetap tersedia.
- Pengguna memasang launcher dan mengonfirmasi Benzie tersedia serta bisa
  dibuka dari Applications. Acceptance offline lengkap belum dikonfirmasi.
- Usulan commit: `menambah launcher desktop Fedora`.
  Commit/push disetujui; dijalankan pengguna. Acceptance offline lengkap masih
  checkpoint berikutnya.

## Checkpoint sebelumnya — M5.1

- M4.3 di-commit (`0c46f90`); pengguna mengonfirmasi manual test aman. Kualitas
  Qwen3-0.6B tetap belum layak dijadikan model utama; evaluasi kandidat terpisah.
- Tombol Model lokal membuka dialog runtime, GGUF, dan port. Validasi file
  executable/header GGUF tanpa menjalankan binary atau memuat model. Perubahan
  model dikunci selama generation. History dan ID percakapan tetap dipertahankan.
- Konfigurasi versi 1 disimpan di <data-dir>/model-settings.json, terisolasi per
  profil data, atomic replace, permission 0600. Tidak masuk Git. Tanpa file:
  history bisa dibaca dan UI meminta pilihan model. Error konfigurasi/path
  ditampilkan; file lama tidak dihapus atau ditimpa otomatis.
- CLI --runtime/--model/--port mengesampingkan pilihan tersimpan hanya untuk
  sesi itu. Menyimpan lewat dialog adalah aksi eksplisit yang mengubah file.
- 160 tests PASS dengan exit normal, termasuk config rusak, path hilang,
  atomic write gagal, override CLI, save/cancel dialog, dan ganti model/history.
- Tidak ada dependency baru. Model dimuat saat pesan dikirim, bukan saat dialog
  disimpan; header GGUF valid belum membuktikan weights bisa dimuat runtime.
- Pengguna mengonfirmasi manual test M5.1 aman dan menyetujui commit.
- Usulan commit: `menambah pilihan model dan konfigurasi lokal`.
  Commit disetujui; perintah commit/push dijalankan pengguna. Launcher/offline acceptance
  belum dikerjakan pada checkpoint ini.

## Checkpoint sebelumnya — M4.3

- Konteks percakapan aktif dibaca dari SQLite sebelum input terbaru disimpan.
  Hanya pasangan user/assistant completed; turn gagal, dibatalkan, atau yatim
  tidak ikut. System prompt terpisah; input terbaru hanya sekali.
- /apply-template dan /tokenize runtime lokal memformat/menghitung konteks.
  Opsi thinking sama dengan generation. Budget prompt + max_tokens + cadangan
  32 <= context_size. Jika penuh, request ditolak dengan petunjuk membuat
  percakapan baru atau memendekkan pesan. History tidak dipotong/dihapus.
- Pemeriksaan berlaku pada alur history desktop, termasuk pesan pertama.
  API smoke/benchmark satu-pesan lama tetap tanpa preflight ini.
- 142 tests PASS. Smoke model asli dicoba tetapi socket lokal ditolak sesi
  asisten; cleanup dijalankan. Pengguna kemudian mengonfirmasi manual aman.
- Tidak ada dependency baru atau personal memory lintas percakapan.
- Usulan commit: `menambah konteks percakapan ke model lokal`.
  Belum commit/push; tunggu manual test dan review pengguna.

## Checkpoint sebelumnya — M4.2

- HistoryService/SavedRequest menghubungkan store dan inference tanpa Qt.
  Input disimpan sebelum model mulai; hasil lengkap/parsial/status disimpan
  setelah cleanup runtime, di worker. Gagal menyimpan input mencegah inference.
- UI memiliki pilihan percakapan dan tombol Percakapan baru. Percakapan terakhir
  aktif dibuka saat startup, termasuk tanpa model. New/open dinonaktifkan saat
  request aktif. Riwayat tetap plain text.
- Error penyimpanan mempertahankan transcript dan menghentikan pengiriman/
  perpindahan percakapan; auto-close dibatalkan agar teks bisa disalin.
- 131 tests PASS, termasuk restart/switch/lanjut, cancel/close, dan kegagalan
  penyimpanan. Pengguna mengonfirmasi manual test aman dan menyetujui commit.
- History belum dikirim ke model. Setiap pesan masih dijawab terpisah; batas
  ini ditampilkan di UI. Konteks multi-turn adalah checkpoint berikutnya.
- Tidak ada dependency baru. Pesan disimpan saat hasil request diketahui,
  bukan setiap token: crash/power loss saat generation dapat meninggalkan
  pesan user tanpa jawaban. Pemulihan generation aktif belum diimplementasikan.
- Usulan commit: `menghubungkan riwayat percakapan ke tampilan chat`.
  Commit disetujui pengguna; push tetap dijalankan pengguna sendiri.

## Checkpoint sebelumnya — M4.1

- M3.2 sudah di-commit (`1be56d3`). Pengguna menyatakan fitur aman; kualitas
  jawaban masih bermasalah (contoh definisi RAG salah). Qwen3-0.6B tetap smoke
  test; penyebab kualitas belum diisolasi melalui benchmark kandidat.
- Skema SQLite 2: conversations/messages, foreign key, indeks urutan pesan.
  Migrasi dari skema 1 transaksional, tidak menghapus data yang sudah ada.
- ConversationStore tanpa Qt: buat/ambil/daftar percakapan, tambah/daftar pesan.
  Pesan memiliki status completed/cancelled/failed; jawaban parsial dibedakan.
  Urutan pesan memakai ID, bukan timestamp; update aktivitas dan insert atomik.
- **123 tests PASS**, termasuk reopen, isolasi percakapan, teks literal,
  rollback migrasi/insert, foreign key, dan smoke UI offscreen.
- UI belum memakai store: chat saat ini tetap sementara dan tiap pesan
  dijawab terpisah. Belum ada konteks multi-turn atau personal memory.
- Langkah berikutnya setelah review: hubungkan new/open/save history ke UI/core.
- Usulan commit: `menambah penyimpanan riwayat percakapan lokal`.
  Belum di-commit/push oleh asisten. Catatan di bawah adalah riwayat checkpoint.

Milestone 2 selesai dan di-commit (`4d7b2e1`); worktree bersih sebelum M3.1.
Milestone 1 selesai dan sudah di-commit (`6d9c5c9`); pengguna mengonfirmasi push.
Window desktop, resize, dan tutup–buka ulang telah dikonfirmasi pengguna.

## Langkah M2.1 — lifecycle proses, sudah di-commit

Commit lokal: `c93982f`. Worktree bersih saat memulai langkah M2.2.

- ServerConfig memvalidasi executable, keberadaan model/header GGUF, port,
  context size, dan threads. Header GGUF bukan validasi model lengkap.
- LocalServerProcess mengelola satu child process tanpa shell, dengan start,
  status proses hidup, stop, timeout shutdown, dan kill bila diperlukan.
- Argumen eksplisit: loopback 127.0.0.1, offline, CPU, satu slot, tanpa web UI,
  agent, atau multimodal projector. Environment LLAMA_* dan token HF disaring.
- Baseline M2.1 memakai mock subprocess. is_running hanya berarti proses hidup,
  bukan model siap. Diagnosis dan health check ditambahkan pada M2.3.
- Full suite: **34 PASS** (18 sebelumnya + 16 tes runtime); diff check PASS.

## Langkah M2.2 — setup artefak selesai, sudah di-commit

Commit lokal: `6d45061`. Worktree bersih saat memulai M2.3.

- scripts/setup_local_runtime.sh menyiapkan source llama.cpp v0.6.0 yang dipatok,
  build Release CPU, dan GGUF resmi Qwen3-0.6B Q8_0 dengan revision/SHA256 tetap.
- Setup manual terpisah dari runtime aplikasi; tidak ada dependency Python baru.
- Panduan/source/checksum tercatat di docs/local-runtime.md.
- Script memeriksa commit, checksum, dan kompatibilitas opsi CLI setelah build.
- Pengguna berhasil menjalankan script setup; source/build/model tersedia lokal.
- Pemeriksaan langsung asisten: source commit
  d81235049384534c167caea52b85a694f6103d14, binary 0.6.0 (d812350), SHA256 model
  sesuai pin, header GGUF dan semua opsi CLI adapter: PASS.
- Syntax Bash, build package, lockfile, dan diff check: PASS; tes aplikasi tetap
  34 PASS. Tidak ada dependency Python baru.
- Model belum dimuat. Belum ada hasil inference atau benchmark yang diklaim.
- Health check, adapter prompt/response, dan benchmark masuk langkah berikutnya.

## Langkah M2.3 — adapter teks selesai, sudah di-commit

Commit lokal: `42f119b`; pengguna mengonfirmasi push. Worktree bersih sebelum M2.4.

- Protocol InferenceEngine dan LlamaServerEngine: start, generate sinkron, close;
  tanpa Qt atau dependency baru. System prompt dasar berasal dari core.
- HTTP standard library ke 127.0.0.1 tanpa proxy/redirect. API key acak per engine
  melalui environment child dan header HTTP; tidak disimpan ke config/log.
- /health menunggu status ok; /v1/models terautentikasi memverifikasi server
  milik engine. ID model berasal dari runtime. Thinking dinonaktifkan pada
  request smoke test; respons belum streaming.
- Deadline startup, timeout I/O generation, serta cleanup ketika error/timeout.
  Smoke script menangani Ctrl+C. API digunakan berurutan, belum thread-safe.
- stderr native dibaca thread daemon; hanya hint generik port/model/memori/
  argumen dipertahankan. Prompt, jawaban, API key, dan baris mentah tidak dilog.
- scripts/smoke_local_inference.py memakai prompt sintetis tanpa persistence.
- **62 tests PASS**, termasuk mock HTTP/process, timeout, metadata invalid,
  redirect, dan diagnosis. diff check PASS.
- Smoke test asli di sesi asisten gagal sebelum memuat model: socket ditolak
  (`PermissionError: Operation not permitted`). Cleanup dijalankan.
- Pengguna menjalankan script di terminal desktop: **smoke test PASS**. Model
  siap dalam 1,02 detik, respons teks Bahasa Indonesia diterima, dan proses
  runtime ditutup. Durasi satu startup ini bukan benchmark lengkap atau TTFT.
- Inference asli terverifikasi untuk satu prompt sintetis. Kualitas jawaban
  belum dievaluasi; Qwen3-0.6B tetap hanya model smoke test. UI belum berubah.
- Benchmark RAM/load time/TTFT/tokens per second tetap langkah berikutnya.

## Langkah M2.4 — benchmark dan streaming selesai, sudah di-commit

- generate_stream menghasilkan event teks/usage/timing, tanpa dependency baru.
  Parser SSE memvalidasi DONE, respons invalid, batas ukuran, dan metadata.
  Error atau early close menghentikan generation/proses; sukses tetap siap.
- Script benchmark: tiga restart proses, metrik tiap run dan median, model bytes,
  load, TTFT client, decode tokens/sec, RSS/HWM dan CPU runtime melalui /proc.
- Prompt sintetis tetap. JSON di data/ yang diabaikan Git, tanpa prompt, jawaban,
  API key, atau path personal. Laporan yang sudah ada tidak ditimpa.
- **80 tests PASS**, build/syntax/diff check PASS. Socket ditolak pada sesi
  asisten; pengguna menjalankan benchmark asli dari terminal desktop.
- Tiga pengulangan PASS; JSON lokal diperiksa asisten, summary konsisten dengan
  setiap run dan seluruh run menghasilkan 128 token.
- Qwen3-0.6B Q8_0, file 639.446.688 bytes; CPU empat thread, context 2.048.
  Median load 1,0355 s, TTFT client 0,4954 s, decode 43,1655 tok/s.
  Peak RSS terbesar 948.899.840 bytes (904,94 MiB). Average CPU tiap run
  291,78–297,79% (sekitar tiga core); bukan persentase seluruh CPU laptop.
- Hasil di data/benchmark-20261012T061828308289Z.json tetap diabaikan Git.
  Angka ringkas dan batas interpretasi dicatat di docs/benchmark.md.
- Baseline native llama-bench berhasil dijalankan: pp128 197,94 ± 19,36 tok/s,
  tg128 47,31 ± 0,65 tok/s, CPU empat thread, tiga sampel, warmup default.
  Ini microbenchmark tanpa HTTP, bukan hasil TTFT/load/RAM pipeline.
- Definisi metrik/cache/CPU terdapat di docs/benchmark.md. UI belum berubah.

Target Milestone 2 tercapai: runtime/model lokal, prompt/response, streaming,
serta baseline ukuran/load/RAM/TTFT/tokens per second terukur. Kualitas model
belum dievaluasi; Qwen3-0.6B tetap model smoke test.

## Langkah M3.1 — UI chat dasar, sudah di-commit

Commit lokal: `ea1dc7d`; worktree bersih sebelum memulai M3.2.

- ChatService di core mengelola satu pesan, event loading/generating/text, dan
  cleanup engine. Tidak mengimpor Qt dan tidak menyimpan chat ke SQLite.
- ChatWorker memakai QThread dan signal; engine dibuat/dipakai di worker.
- UI: transcript plain text, input, Kirim/Enter, status, streaming, dan error.
  Satu request aktif; input dibuka kembali ketika selesai atau gagal.
- --runtime/--model CLI eksplisit; keduanya opsional tetapi harus diberikan
  bersama untuk mengaktifkan chat. Model tidak di-hardcode ke desktop app.
- Runtime dimuat/ditutup per pesan. Transcript sementara; setiap pesan dijawab
  terpisah tanpa konteks sebelumnya. Close saat aktif menunggu worker selesai;
  tombol cancel/pembatalan responsif belum ditambahkan.
- **89 tests PASS**, build/diff check PASS; tidak ada dependency baru.
- Test UI offscreen memakai fake service: streaming literal, pesan berulang,
  error/input, dan close menunggu worker.
- Pengguna menunjukkan respons model asli melalui UI untuk beberapa pesan;
  respons menjadi sapaan Inggris berulang dan tidak mengikuti permintaan bahasa.
  Streaming/responsivitas/close desktop belum dikonfirmasi. Bahasa default belum
  ditetapkan pada prompt lama; kode/test meneruskan pesan terbaru ke engine.
- Prompt dasar meminta jawaban langsung dan Bahasa Indonesia default dengan
  bahasa lain jika diminta eksplisit. Pengguna menguji ulang model asli lewat
  UI: pertanyaan bahasa dijawab dalam Bahasa Indonesia, dan pertanyaan nama
  dijawab dengan identitas Benzie. Manual kirim/jawab beberapa pesan: PASS.
- Ini dua contoh berhasil, bukan evaluasi kualitas menyeluruh. Bahasa Inggris,
  streaming/responsivitas/close desktop belum dikonfirmasi eksplisit.
- Perintah dan batas perilaku tercatat di docs/chat-ui.md. Langkah berikutnya
  setelah review/push: pembatalan responsif dan penyempurnaan lifecycle M3.

## Langkah M3.2 — cancel/lifecycle, sudah di-commit

- Tombol Batal aktif saat request berlangsung. Jawaban parsial dipertahankan,
  chunk terlambat diabaikan setelah pembatalan, dan transcript menampilkan
  [Dibatalkan]. Input kembali aktif setelah worker/cleanup selesai.
- ChatRequest per pesan memiliki flag dan lock sehingga cancel sebelum worker
  mulai tidak hilang. Engine tetap dibuat/dipakai/dibersihkan di worker.
- cancel engine hanya operasi thread-safe flag/sinyal kill pada child runtime
  sendiri. Koneksi HTTP terputus, lalu worker close/reap. Tidak membunuh thread
  Qt/Python, tidak menunggu proses dari UI, dan tidak memberi shell ke model.
- Close window saat request aktif meminta cancel, menunggu finished/cleanup
  secara asinkron, kemudian menutup. Request berikutnya memakai engine baru.
- **103 tests PASS**, build/diff check PASS. Tes mencakup cancel sebelum start,
  loading/generation/I/O, event terlambat, resend, close, serta kill/reap child
  nyata tanpa network. Test model/UI asli masih perlu terminal pengguna.
- Tidak ada dependency baru, perubahan model, konteks percakapan, atau history.
- Manual test: cancel saat loading, cancel saat jawaban panjang, kirim ulang,
  dan close window saat aktif. Perintah/checklist ada di docs/chat-ui.md.

## Sudah ditulis

- Package Python 3.12, pyproject.toml, Hatchling, entry point benzie.
- Window PySide6 Widgets sederhana, terpisah dari core.
- Resolusi data XDG/--data-dir, SQLite user_version=1, error startup.
- Basic tests untuk lokasi data, startup, SQLite, serta smoke test UI ringan.
- Dokumentasi visi, arsitektur aktual, keputusan, roadmap; .gitignore.

## Environment dan kendala

- uv 0.12.3 ditemukan sebagai wheel dalam cache lokal dan dipasang ke .tools/uv.
- .venv menggunakan /usr/bin/python3.12 (3.12.14).
- Pengguna berhasil membuat lockfile dan menjalankan uv sync melalui terminalnya
  setelah unduhan PyPI dari sesi ini terhambat DNS.
- PySide6/Qt 6.12.0 tersedia; environment sekarang memenuhi dependency proyek.
- uv.lock sudah dibuat oleh uv dan konsisten dengan pyproject.toml.
- PySide6 menarik Addons, Essentials, PDF, WebEngine, dan Shiboken sebagai
  dependency transitif. Aplikasi hanya mengimpor QtCore/QtGui melalui Widgets
  dan QtWidgets; tidak mengaktifkan fitur browser atau PDF.
- Hatchling tidak diperlukan dalam environment runtime. Build memakai isolated
  environment dari cache, tanpa menambahkannya sebagai dependency aplikasi.
- Akses desktop dari sesi ini ditolak: Wayland melaporkan Operation not permitted
  dan X11 tidak dapat dihubungi. Ini membatasi verifikasi desktop, bukan bukti
  bahwa instalasi Qt pada sesi desktop pengguna rusak.
- Repository lokal sekarang valid; worktree bersih sebelum pekerjaan M2.1.
  origin mengarah ke https://github.com/venddraa/benzie.git. Metadata Git tetap
  read-only pada sesi asisten; commit/push diserahkan kepada pengguna.
- Pengguna sudah membuat repository https://github.com/venddraa/benzie.git.
  Pengguna menjalankan push sendiri; asisten hanya memberikan perintah siap salin.
- README disederhanakan menjadi `benzie` sesuai permintaan pengguna. Panduan
  setup, menjalankan aplikasi, dan testing dipindahkan ke docs/development.md.

## Hasil verifikasi Milestone 1 (baseline)

- Python 3.12.14, uv 0.12.3, pytest 9.1.1, PySide6/Qt 6.12.0.
- pytest: **18 PASS, tanpa SKIP**, termasuk window open/close melalui offscreen.
- Editable package dan entry point --help: PASS.
- Build sdist dan wheel dengan Hatchling dalam isolated build, offline: PASS.
- Isi paket diperiksa: source distribution memuat uv.lock dan docs; tidak
  menyertakan .venv, cache/tooling lokal, database, model, atau data pribadi.
- Pemeriksaan syntax Python: PASS.
- uv pip check: PASS.
- uv lock --check --offline: PASS.
- Window desktop: PASS untuk launch/tampilan berdasarkan screenshot pengguna.
  Terlihat judul Benzie, status SQLite siap (skema 1), dan database development
  /tmp/benzie-manual-smoke/benzie.sqlite3. Layout terlihat utuh.
- Resize dan tutup–buka ulang pada desktop nyata: PASS berdasarkan konfirmasi
  eksplisit pengguna setelah screenshot.
- Jalur kegagalan database diuji otomatis pada core. Tampilan dialog error
  pada desktop nyata belum diuji manual; tidak diklaim PASS.
- Startup tanpa PySide6 memberikan pesan error dan exit code 1.

Target Milestone 1 tercapai: package berjalan, window desktop terbuka, SQLite
diinisialisasi, UI/core terpisah, basic tests lulus. Penggunaan RAM/CPU pada sesi
desktop nyata belum diukur; tidak ada model atau inference.

## Menjalankan hasil Milestone 1

Di terminal desktop Fedora, dari root proyek:

```bash
.venv/bin/benzie --data-dir /tmp/benzie-manual-smoke
```

Window, resize, dan restart sudah dikonfirmasi pengguna. Tidak perlu mengunduh
ulang dependency untuk menjalankan aplikasi.
Perintah Git init, konfigurasi remote, commit, dan push diserahkan untuk
dijalankan dari terminal pengguna. Remote: https://github.com/venddraa/benzie.git.

## Belum diimplementasikan

memory, RAG, file search, tools, shell, voice, vision, avatar, fine-tuning.

Qwen3-0.6B hanya disetujui sebagai smoke test Milestone 2, bukan model utama.

## Gerbang review

Tidak commit/push sebelum pengguna review dan menyetujui.
Usulan pesan commit Q1: `menambah audit template dan uji sampling chat`.
Pengguna meminta perintah siap salin untuk commit/push dan menjalankan push
sendiri. Acceptance M5.3 dikonfirmasi pengguna; pengguna meminta evaluasi lanjut.
Tunggu hasil/review Q1 sebelum mengubah sampling desktop atau kandidat model.
