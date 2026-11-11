# Keputusan teknis

Tanggal: 2026-10-11. Keputusan fondasi disetujui pengguna setelah Milestone 0.

## 001 — Python 3.12, PySide6 Widgets, SQLite

Python menjadi core/orchestration; PySide6 hanya presentation; SQLite penyimpanan
lokal. Python 3.12 sudah tersedia di Fedora pengguna. Python sistem 3.14 tidak
diubah. Baseline package dibatasi ke Python 3.12 sampai versi lain diuji.
Evaluasi upgrade sebelum dukungan Python 3.12 berakhir pada Oktober 2028.

Alternatif: Python 3.14 tersedia, tetapi tidak diperlukan untuk milestone ini.
UI web dan ORM tidak menjawab kebutuhan awal yang lebih baik dari stack pilihan.

## 002 — uv, pyproject.toml, Hatchling

uv mengelola environment dan lockfile; Hatchling membangun package standar.
PySide6 runtime, pytest development, tanpa dependency tambahan untuk fitur masa
depan. uv tidak boleh mengunduh Python otomatis. Aplikasi berjalan langsung dari
entry point environment, tanpa uv sync saat startup.

Alternatif: venv + pip valid, tetapi penguncian dependency memerlukan pengaturan
tambahan. Binary desktop bundling ditunda; belum perlu Flatpak/RPM/PyInstaller.

## 003 — Pemisahan UI/core dan SQLite sederhana

Core hanya memakai Python standard library. UI menerima hasil startup tanpa
SQL. Gunakan sqlite3, transaksi, dan user_version; tanpa ORM atau framework
migrasi. Skema 1 hanya fondasi versi, bukan history percakapan.

## 004 — Runtime dan model, khusus Milestone 2

Disetujui: llama-server lokal sebagai child process terkelola melalui
127.0.0.1, baseline CPU, GGUF lokal, tanpa cloud API. Binding Python dan CLI
dipertimbangkan; server dipilih untuk pemisahan kegagalan native dan streaming.
Versi runtime akan dipatok setelah validasi, bukan mengikuti master otomatis.

Qwen3-0.6B Q8_0 hanya smoke-test model untuk membuktikan pipeline. Bukan model
utama/identitas Benzie. Setelah pipeline stabil, bandingkan kualitas, RAM,
latency, Bahasa Indonesia/Inggris, instruksi, context, dan stabilitas beberapa
kandidat. Belum ada model yang diunduh pada Milestone 1.

## 005 — Lokasi lokal dan konfigurasi bertahap

Data mengikuti XDG; default database di ~/.local/share/benzie/benzie.sqlite3.
Model kelak di ~/.local/share/benzie/models. Config JSON kelak di
~/.config/benzie/config.json bila ada pengaturan yang perlu disimpan.
Pada Milestone 1 cukup resolusi XDG dan --data-dir; tidak membuat settings UI
atau parameter model yang belum digunakan.

## 006 — Workflow review

Setiap milestone/perubahan bermakna yang lolos test disiapkan sebagai commit
kecil. Pesan Bahasa Indonesia sederhana. Commit dan push hanya setelah review
dan persetujuan pengguna; tidak force push atau mengubah history tanpa izin.
Push dijalankan pengguna sendiri; asisten menyediakan perintah siap salin.
Repository yang diberikan pengguna: https://github.com/venddraa/benzie.git.
README cukup berisi `benzie`; panduan development tetap berada di docs/.
Satu milestone belum boleh disebut selesai jika manual smoke test wajib belum
berhasil. Kendala dependency/display harus dilaporkan, bukan dianggap PASS.

Pembaruan 2026-10-12: pengguna meminta checkpoint lebih kecil agar pekerjaan
tidak menumpuk. M2 dikerjakan per langkah yang diuji dan dapat di-commit/push
terpisah. Lifecycle subprocess memakai standard library; HTTP client baru
ditambahkan saat implementasi request inference membutuhkannya.

Pembaruan M2.3: baseline HTTP sinkron memakai http.client standard library untuk
satu request teks. HTTPX yang sebelumnya diusulkan belum diperlukan; evaluasi
ulang saat streaming/UI. API key sementara membedakan server milik engine dari
proses lain pada port sama. UI belum berubah.

M3.1, 2026-10-13: setelah transcript pengguna menunjukkan sapaan Inggris
berulang, system prompt dasar diperjelas agar menjawab permintaan langsung dan
menggunakan Bahasa Indonesia secara default; permintaan bahasa lain tetap
diikuti. Ini instruksi dasar, bukan personality kompleks. Setelah perubahan,
pengguna mengonfirmasi dua respons terkait bahasa dan nama melalui transcript
UI. Evaluasi kualitas menyeluruh belum dilakukan; Qwen3-0.6B tetap smoke test.

M3.2, 2026-10-14: cancel menghentikan child runtime milik request karena engine
masih dimuat/ditutup per pesan. UI hanya mengirim flag/sinyal; worker melakukan
cleanup/reap. Tidak memakai QThread.terminate atau menunggu proses dari UI.
Cancel saat startup disinkronkan lewat handle per request agar tidak hilang
sebelum spawn. Runtime persisten dan cancellation tanpa unload dievaluasi nanti
jika ada kebutuhan/benchmark, tidak ditambahkan pada langkah ini.

## 007 — History lokal, skema 2 (2026-10-14)

Gunakan sqlite3 standard library dan ConversationStore tanpa ORM/dependency baru.
Migrasi transaksional menambah conversations/messages; foreign key mencegah pesan
yatim. ID integer mengurutkan pesan meski timestamp sama. Timestamp UTC merekam
aktivitas; status completed/cancelled/failed membedakan hasil parsial dari lengkap.
Tidak menyimpan system prompt atau mengekstrak personal memory. Koneksi pendek
per operasi menghindari berbagi koneksi SQLite lintas thread. Integrasi UI/core
dan kebijakan konteks multi-turn dikerjakan pada checkpoint berikutnya.

M4.2: input disimpan sebelum inference; hasil/status sesudah cleanup, keduanya
di worker. New/open dinonaktifkan selama request untuk menjaga target history.
Error storage mengunci send/history dan membatalkan auto-close; pengguna bisa
menyalin teks yang belum tersimpan. Tidak menyimpan exception mentah ke database.
Konteks multi-turn dipisahkan agar batas context dapat ditangani eksplisit.

M4.3: kirim pasangan turn selesai dari percakapan aktif, bukan personal memory.
Hitung token dengan formatter/tokenizer runtime, bukan perkiraan karakter.
Source lokal llama.cpp v0.6.0 tools/server/README.md serta handler
post_apply_template di server-context.cpp diperiksa: /apply-template memakai
parser chat yang sama, termasuk chat_template_kwargs. Budget menyisakan output
dan 32 token. Saat penuh, tolak dengan penjelasan; pemilihan/pemotongan history
otomatis ditunda agar konteks tidak hilang diam-diam. Tidak ada dependency baru.

## 008 — Pilihan model lokal per profil data (2026-10-15)

M5.1 memakai JSON kecil versi 1 di <data-dir>/model-settings.json, bersama profil
history. Ini memperjelas isolasi --data-dir untuk smoke/development; rencana
~/.config/benzie/config.json belum digunakan. Hanya runtime/model/port yang
diperlukan sekarang. Context/threads tetap default ServerConfig; parameter lain
belum menjadi settings UI. JSON stdlib dan Widgets bawaan cukup.
Save memvalidasi dan mengganti file atomik dengan permission 0600. Load tidak
mengeksekusi binary, mengunduh model, atau memuat weights. UI hanya mengaktifkan
engine factory untuk pesan berikutnya. CLI tetap override sementara.

## 009 — Launcher development per-user (2026-10-15)

Gunakan desktop entry standar yang menunjuk Python .venv absolut dan -m benzie.
Tidak memakai uv run karena membuka aplikasi tidak boleh memicu dependency
resolution/download. Belum membuat RPM/bundle: checkout/.venv harus tetap ada.
Installer offline standard library, update atomik, menolak file asing/symlink.
Pencopotan hanya shortcut. Ikon bawaan sistem cukup untuk scope saat ini.
Exec quoting mengikuti spesifikasi freedesktop dan diperiksa validator/parser
GLib lokal; path persen/kontrol ditolak agar tidak menjadi field-code/injeksi.

## 010 — Evaluasi kualitas lokal terpisah dari aplikasi (2026-10-18)

Gunakan suite sintetis tetap, rubrik manusia, dan runner standard library.
Simpan respons evaluasi secara sengaja hanya pada laporan data/ ignored; tidak
memakai percakapan pribadi atau cloud judge. Kontrol context/output/sampling,
catat hash artefak dan bedakan status generated dari skor jawaban. Restart per
kasus mengikuti lifecycle aplikasi; tidak mengubah prompt/sampling desktop
atau memilih model utama dari benchmark internet. Unduhan kandidat terpisah.

E2, 2026-10-20: Qwen3-1.7B eksperimen awal memakai Q8_0 resmi karena Q4_K_M
tidak tersedia pada revision resmi yang diperiksa. Quant sama dengan baseline
memisahkan eksperimen ini dari perubahan tingkat quantization, tetapi ukuran
RAM/weights tidak dibuat sama. Setup terpisah mematok revision dan SHA256;
download tidak pernah dipanggil aplikasi. Tidak mengganti pilihan desktop.

## 011 — UI sunset sederhana (2026-11-04)

Pengguna menyetujui arah cream/peach/oren dan sidebar, memprioritaskan UI sebelum
sampling. Gunakan Widgets yang sudah ada dan stylesheet kecil, tanpa framework
atau font baru. Transcript QTextEdit memberi jarak/warna pada heading; isi
tetap insertText agar HTML dari model tidak menjadi konten aktif. Composer
multiline memakai Enter/Shift+Enter yang terlihat di petunjuk. Core tetap Qt-free.

## 012 — Diagnosis kualitas sebelum mengganti default (2026-11-11)

Audit formatter runtime dan uji profil sampling opt-in dengan seed tercatat,
tanpa mengubah desktop/E1 terlebih dahulu. Jinja memang default enabled pada
binary pinned; jangan menambahkan flag atas diagnosis yang salah. Bedakan
benchmark greedy dari desktop temperature 0.7. Hanya fixture sintetis, tanpa
cloud judge atau history pengguna. Tanggal lokal menjadi checkpoint terpisah.
