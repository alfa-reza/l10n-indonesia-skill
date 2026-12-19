---
name: l10n-id
description: "Lokalisasi produk digital bahasa Indonesia (id, id-ID): terjemahkan konten baru maupun audit, proofreading, LQA, dan post-editing katalog locale atau terjemahan mesin/AI (PO/JSON/YAML/XML/FTL). Utamakan ketepatan konsep, UX, register, dan konvensi produk. Use for Indonesian UI/app localization, translation, LQA, and post-editing."
---

# Lokalisasi bahasa Indonesia

- Utamakan konsep, fungsi UI, dan register produk, bukan terjemahan kata per kata atau kepatuhan kaku pada KBBI.
- Default UI umum: netral, ringkas, alami. Pertahankan suara karakter, kutipan, atau gaya produk yang disengaja. Jangan mengganti string yang sudah tepat.
- **Jangan menebak** bila menghadapi ambiguitas material, migrasi massal istilah inti lintas katalog tanpa glosarium (mis. mengubah ribuan label `file`/`berkas` atau `commit`/`komit`), atau aksi berisiko (hukum, finansial, keamanan, penghapusan permanen). Baca [keputusan](references/kualitas/keputusan.md), tanyakan dengan 2 opsi + rekomendasi dan dampaknya, lalu selesaikan bagian lain tanpa menunggu.

## Alur kerja

Pilih mode sesuai tugas (boleh digabung untuk katalog campuran):

**Terjemahkan / lengkapi**
1. Cek glosarium dan string eksisting proyek terlebih dahulu agar konsisten dengan konvensi yang sudah dipakai.
2. Terjemahkan atau lengkapi sesuai cakupan dengan menjaga identifier, placeholder, markup, dan kontrak format.
3. Periksa diff dan sintaks jika alat tersedia; catat keputusan material atau bagian yang belum terverifikasi.

**Audit / LQA / post-editing** *(muat [anomali mt](references/kualitas/anomali-mt.md) dan [kategori lqa](references/kualitas/kategori-lqa.md) hanya pada mode ini)*
1. Bandingkan target dengan sumber dan fungsi string; pisahkan kesalahan terkonfirmasi, preferensi, dan kasus yang perlu konteks. Jangan menebak kepengarangan AI.
2. Untuk review saja, laporkan temuan. Jika diminta memperbaiki, edit langsung dalam cakupan tanpa merusak kontrak format.
3. Periksa diff dan sintaks pada perubahan; gunakan kategori LQA hanya saat audit terstruktur dibutuhkan.

## Referensi (muat hanya yang relevan)

Jangan membaca semua referensi. Muat hanya modul inti yang relevan + **0–2 berkas domain** sesuai fitur yang dikerjakan (0 berkas domain sah untuk UI umum). Baca [keputusan](references/kualitas/keputusan.md) setiap kali ragu atas pilihan istilah material.

- Bahasa & istilah: [bahasa](references/bahasa/bahasa.md) *(tata bahasa/EYD)*, [gaya](references/bahasa/gaya.md) *(register/makna)*, [istilah umum](references/bahasa/istilah-umum.md) *(konflik istilah UI)*.
- UI & locale: [ui](references/antarmuka/ui.md) *(microcopy/tombol/galat)*, [aksesibilitas](references/antarmuka/aksesibilitas.md) *(screen reader/TTS)*, [locale](references/antarmuka/locale.md) *(angka/satuan/zona waktu/plural)*.
- Kualitas & eskalasi: [keputusan](references/kualitas/keputusan.md), [anomali register](references/kualitas/anomali-register.md), [anomali mt](references/kualitas/anomali-mt.md) *(audit/post-editing)*, [kategori lqa](references/kualitas/kategori-lqa.md) *(audit terstruktur)*.
- Format katalog: [format string](references/format/format-string.md) *(placeholder/ICU/markup)*, [gettext](references/format/gettext.md) *(PO/POT)*.
- Kreatif: [audio musik](references/kreatif/audio-musik.md), [notasi musik](references/kreatif/notasi-musik.md), [video](references/kreatif/video.md), [grafis foto](references/kreatif/grafis-foto.md), [3d cad](references/kreatif/3d-cad.md), [subtitel voice](references/kreatif/subtitel-voice.md).
- Media & komunikasi: [game](references/media/game.md), [media buku](references/media/media-buku.md), [web komunikasi](references/media/web-komunikasi.md), [lifestyle sosial](references/media/lifestyle-sosial.md), [ai prompt](references/media/ai-prompt.md).
- Bisnis & produktivitas: [office data](references/bisnis/office-data.md), [bisnis hr](references/bisnis/bisnis-hr.md), [niaga keuangan](references/bisnis/niaga-keuangan.md), [layanan publik hukum](references/bisnis/layanan-publik-hukum.md).
- Aktivitas sehari-hari: [transportasi logistik](references/sehari-hari/transportasi-logistik.md), [kuliner hospitalitas](references/sehari-hari/kuliner-hospitalitas.md), [olahraga kebugaran](references/sehari-hari/olahraga-kebugaran.md).
- Sains & kesehatan: [pendidikan](references/sains/pendidikan.md), [kesehatan](references/sains/kesehatan.md), [navigasi gis](references/sains/navigasi-gis.md), [sains](references/sains/sains.md), [cuaca lingkungan](references/sains/cuaca-lingkungan.md).
- Teknologi: [sistem](references/teknologi/sistem.md), [keamanan](references/teknologi/keamanan.md), [perangkat industri](references/teknologi/perangkat-industri.md), [developer](references/teknologi/developer.md).
