# Ringkasan Sederhana: Agent Trust Shield

## Apa Ini?

Agent Trust Shield adalah MVP untuk membantu perusahaan memakai AI agent dengan lebih aman.

AI agent bisa membantu membaca dokumen, membuat ringkasan, menulis email, mengecek server, menganalisis data, atau membantu pekerjaan operasional. Tetapi banyak perusahaan takut karena AI agent bisa melihat data sensitif.

Contoh data sensitif:

- angka keuangan;
- daftar customer;
- kontrak;
- dokumen pajak;
- email internal;
- kode program;
- password, API key, dan akses server.

Agent Trust Shield membantu membuat batas yang jelas:

- data apa yang boleh dilihat AI agent;
- data apa yang tidak boleh dilihat;
- aksi apa yang harus minta izin manusia dulu;
- provider apa saja yang menerima data;
- risiko server atau workspace apa yang harus dicek sebelum AI agent dipakai.

## Masalah Yang Diselesaikan

Banyak bisnis ingin pakai AI, tapi takut:

- data bocor;
- informasi keuangan tersebar;
- password masuk ke prompt atau log;
- AI agent bisa mengirim email tanpa izin;
- AI agent bisa menghapus file;
- AI agent bisa mengubah server produksi;
- data masuk ke provider luar tanpa kontrol;
- suatu saat data bisa diminta oleh pihak regulator, pemerintah, pajak, atau provider.

Project ini tidak mengatakan bahwa semua risiko hilang. Project ini membantu membuat sistem kontrol yang masuk akal dan bisa diaudit.

## Cara Kerja MVP

1. Perusahaan mengisi file intake sederhana.
2. Project menilai risiko awal.
3. Project membuat report Markdown.
4. Report menunjukkan:
   - risiko utama;
   - rekomendasi;
   - data yang harus diblokir;
   - aksi yang perlu persetujuan manusia;
   - provider yang perlu dicek kebijakan datanya.

## Contoh Command

```bash
python3 scripts/ats_assess.py examples/company-intake.example.yml
```

## Output

Project membuat report seperti:

```text
reports/agent-trust-assessment-YYYYMMDD-HHMMSS.md
```

## Status

Ini MVP awal. Belum produk final. Tapi sudah bisa menjadi dasar:

- framework konsultasi;
- GitHub open-source starter kit;
- SaaS security questionnaire;
- tool audit awal untuk perusahaan yang mau memakai AI agent.

