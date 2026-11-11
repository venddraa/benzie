# Q1 — audit template dan eksperimen sampling

2026-11-11. Pengguna melaporkan respons mengulang pertanyaan dan menukar nama
pengguna/asisten. Prioritas dialihkan dari UI ke diagnosis kualitas percakapan.
Jangan menyatakan penyebab tunggal atau mengganti model/sampling tanpa bukti.

## Bukti yang diperiksa

- Konfigurasi default saat audit memilih Qwen3-0.6B Q8_0. CLI override atau
  window yang telah berjalan bisa berbeda; ini pembacaan config, bukan tracing
  request screenshot pengguna. History pribadi tidak dibaca untuk audit.
- Metadata file lokal: GGUF v3, architecture qwen3, nama Qwen3 0.6B Instruct.
  tokenizer.chat_template tersedia dengan marker im_start/im_end dan cabang
  enable_thinking=false. Tidak tampak salah memilih base model.
- Binary v0.6.0 --help menyatakan Jinja default enabled. common/common.h dan
  common/arg.cpp source terpasang mengonfirmasi default server itu. --no-agent
  mematikan tools/proxy; tidak mematikan Jinja. Jadi absennya --jinja eksplisit
  bukan bukti formatter dinonaktifkan.
- Payload aplikasi memisahkan role, mengirim history pasangan selesai dan
  enable_thinking=false. Source server memakai parser/template sama untuk
  /apply-template dan generation. Format aktual tetap perlu diuji native.
- Desktop memakai temperature 0.7; E1/E5 memakai 0 untuk pembanding terkendali.
  Default binary: top_p 0.95, top_k 40, min_p 0.05, seed acak. Jangan menuduh
  benchmark greedy sebagai penyebab langsung screenshot desktop.
- Card resmi Qwen menyarankan non-thinking temperature 0.7, top_p 0.8, top_k
  20, min_p 0: [0.6B](https://huggingface.co/Qwen/Qwen3-0.6B#best-practices),
  [1.7B](https://huggingface.co/Qwen/Qwen3-1.7B#best-practices), diperiksa
  2026-11-11. Larangan greedy eksplisit pada card terkait mode thinking;
  tidak dijadikan diagnosis otomatis untuk mode non-thinking kita.

## Perubahan terukur, bukan penggantian desktop

Adapter menerima SamplingOptions opsional yang memvalidasi top_p/top_k/min_p
dan seed. Jika tidak diberikan, payload lama tetap. Public format_prompt
memakai pembentuk pesan/formatter yang sama untuk diagnostik sintetis.
evaluate_case menerima opsi sampling eksplisit tanpa mengubah default E1.
Core/UI, system prompt, pilihan model, dan konfigurasi desktop tetap.

Script diagnose_qwen_chat.py melakukan:

1. Memuat model lokal, memformat empat pesan sentinel system/user/assistant/user.
2. Memeriksa urutan/keunikan role, prefix generation assistant, dan penutup
   empty-thinking sesuai template Qwen yang ditargetkan. Mismatch menghentikan
   generation; ini kegagalan pola audit, bukan otomatis bukti role aplikasi salah.
3. Menguji identitas sintetis Nara/Benzie, aritmetika, dan koreksi premis RAG
   pada dua profil. Fixture history sama; tidak memakai data percakapan pribadi.

| Profil | Temp | Top-p | Top-k | Min-p | Seed awal |
| --- | --- | --- | --- | --- | --- |
| desktop-controlled | 0.7 | 0.95 | 40 | 0.05 | 42 |
| qwen-recommended | 0.7 | 0.8 | 20 | 0 | 42 |

desktop-controlled mematok default binary yang diperiksa, ditambah seed agar
dapat diulang; bukan salinan bit-for-bit UI yang memakai random seed.
Semua inference non-thinking, context 2048, output max 256, CPU empat thread,
restart per case. Hash cases/prompt/model/runtime dan parameter/seed tercatat.
Tidak ada skor kualitas otomatis. Tiga kasus ini diagnostik, bukan skor suite
E1 10 kasus; jangan langsung membandingkan total skornya dengan 9/20 atau 11/20.

## Menjalankan

Tutup Benzie/aplikasi berat, lalu dari root proyek:

```bash
.venv/bin/python scripts/diagnose_qwen_chat.py
```

Default memeriksa 0.6B lokal yang dipakai konfigurasi saat masalah dilaporkan.
Output data/chat-diagnostics-<timestamp>.json berisi format sentinel dan jawaban
sintetis untuk review; tetap ignored Git, tidak menimpa laporan lama. Tidak
mengunduh model/dependency atau mengubah history/config pribadi. Tidak perlu
internet karena artefak sudah tersedia.

Setelah initial run berhasil, pengulangan eksplisit tersedia:

```bash
.venv/bin/python scripts/diagnose_qwen_chat.py --seeds 42 43 44
```

Model pembanding bisa diuji kemudian melalui --model path GGUF 1.7B yang telah
terverifikasi. Jangan mengubah beberapa faktor sekaligus saat membandingkan.
Seed mengurangi variasi pengulangan, bukan jaminan identik lintas backend/mesin.
Metrik resource adalah pembantu; profil berurutan tidak mengisolasi OS/termal.

## Hasil dan batas sekarang

237 tests PASS: validasi sampling, payload opt-in, formatter roles/thinking,
marker tertukar/duplikat, prefix salah, cleanup, profil/seed dan laporan gagal.
Tes lama lifecycle/history/UI tetap lulus. Tidak ada dependency baru.
Native script dicoba asisten tetapi gagal membuka socket lokal sebelum audit
formatter. Laporan parsial bertanda template pending/complete=false; bukan hasil
kualitas. Native audit/jawaban menunggu terminal pengguna.

Belum ada bukti profil rekomendasi memperbaiki respons. Sesudah hasilnya ada,
review isi jawaban dan tentukan apakah mengubah sampling desktop atau mencoba
kandidat lain. Konteks tanggal/jam lokal ditangani pada checkpoint terpisah;
sekarang model masih tidak diberi sumber tanggal hari ini. Tidak membuat jawaban
khusus untuk pertanyaan benchmark atau mengklaim kemampuan tools/memory baru.
