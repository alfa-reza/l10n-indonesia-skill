---
name: l10n-id
description: Lokalisasi bahasa Indonesia (id, id-ID) untuk antarmuka, aplikasi, gim, dokumentasi, dan katalog terjemahan. Gunakan saat menerjemahkan, mengaudit, menyunting, melakukan LQA, atau merapikan istilah dan teks UI (PO, JSON, YAML, XML, ICU, Fluent, dan lainnya).
license: CC-BY-4.0
---

# Lokalisasi bahasa Indonesia

Utamakan makna, fungsi, UX dan konvensi produk. UI umum memakai bahasa netral, alami, ringkas; dialog, merek dan komunitas dapat memiliki register berbeda. Pilih padanan yang dikenal audiens, bukan kepatuhan kaku pada kamus atau persentase kata Indonesia.

## Alur kerja

1. Pahami cakupan, audiens, domain, sumber dan konteks penggunaan. Cek glosarium, string terkait dan call site bila konteks belum jelas; gunakan referensi secara selektif.
2. **Terjemahan/perbaikan:** edit konten dalam cakupan, pertahankan identifier, placeholder, markup dan kontrak format. Pertahankan target yang sudah tepat.
3. **Audit/review:** bandingkan sumber, target dan fungsi; pisahkan kesalahan terbukti, preferensi dan kasus yang perlu konteks. Jangan menebak asal AI/MT tanpa bukti. Laporkan saja jika tugas hanya review; edit jika diminta memperbaiki.
4. Cek diff, sintaks dan perilaku relevan dengan alat proyek jika tersedia. Laporkan hasil cek teknis secara terpisah dari mutu bahasa, nyatakan bagian material yang belum terverifikasi, dan jangan mengklaim hasil sudah sempurna atau siap rilis penuh. Di akhir pekerjaan lokalisasi atau audit katalog, sarankan peninjauan ulang oleh penutur asli bahasa Indonesia dalam satu kalimat lugas tanpa frasa template, terutama untuk rasa bahasa, register, dan istilah tanpa glosarium.

## Keputusan dan eskalasi

- Untuk tugas kecil, permintaan langsung, proses batch/CI, atau saat pola proyek sudah jelas, pilih opsi terbaik secara konsisten (termasuk sinonim UX seperti `edit`/`ubah`/`sunting`, `file`/`berkas`, atau `Anda`/`kamu`) lalu catat pilihan tanpa glosarium dalam 1 baris `Asumsi:` di akhir agar mudah dikoreksi.
- Untuk katalog besar atau proyek baru tanpa glosarium dan belum ada arahan langsung, tanyakan dulu secara singkat apakah pengguna ingin membahas pilihan istilah UX yang bercabang bersama atau menyerahkannya langsung kepada agen. Jika pengguna ingin berdiskusi (atau memintanya sejak awal), kumpulkan pilihan istilah yang bercabang dalam satu bundel ringkas beserta rekomendasi default.
- Pada ambiguitas makna fungsional atau risiko tinggi (hukum, klinis, finansial, keselamatan, aksi permanen), jangan menebak; lanjutkan bagian yang jelas dan tandai item yang tertahan. Lihat [keputusan](references/kualitas/keputusan.md) dan [terminologi proyek](references/bahasa/terminologi-proyek.md) bila diperlukan.

## Referensi

Buka hanya modul yang relevan dengan tugas, format, dan domain proyek. UI umum cukup memakai `bahasa/` dan `antarmuka/`; jangan memuat seluruh kategori sekaligus. Padanan dalam tabel referensi adalah usulan berdasarkan konsep, bukan padanan wajib; ikuti glosarium dan konvensi proyek.

- **Bahasa** (bila perlu disambiguasi atau konflik istilah): [bahasa](references/bahasa/bahasa.md) (tata bahasa & larangan purisme KBBI), [gaya](references/bahasa/gaya.md) (register & modalitas), [istilah umum](references/bahasa/istilah-umum.md) (konflik UX vs KBBI), [terminologi proyek](references/bahasa/terminologi-proyek.md) (glosarium & migrasi).
- **Antarmuka** (bila menulis/meninjau microcopy UI): [UI](references/antarmuka/ui.md), [alur interaksi](references/antarmuka/alur-interaksi.md) (formulir, status, notifikasi), [bantuan](references/antarmuka/dokumentasi-bantuan.md) (tutorial, email, help), [aksesibilitas](references/antarmuka/aksesibilitas.md), [locale](references/antarmuka/locale.md).
- **Kualitas & audit** (bila melakukan review/LQA/post-editing): [anomali MT](references/kualitas/anomali-mt.md), [anomali register](references/kualitas/anomali-register.md), [LQA](references/kualitas/kategori-lqa.md), [audit katalog](references/kualitas/audit-katalog.md), [keputusan](references/kualitas/keputusan.md).
- **Format** (sesuai tipe berkas yang diedit): [format string](references/format/format-string.md), [Gettext](references/format/gettext.md), [ICU/Fluent](references/format/icu-fluent.md), [Android/iOS](references/format/android-ios.md), [Qt](references/format/qt.md), [Web/Docs/ARB/XLIFF](references/format/web-docs-arb.md), [Properties/RESX](references/format/properties-resx.md).
- **Kreatif**: [audio musik](references/kreatif/audio-musik.md), [notasi musik](references/kreatif/notasi-musik.md), [video](references/kreatif/video.md), [grafis foto](references/kreatif/grafis-foto.md), [3d cad](references/kreatif/3d-cad.md), [subtitel voice](references/kreatif/subtitel-voice.md).
- **Media & komunikasi**: [game](references/media/game.md), [media buku](references/media/media-buku.md), [web komunikasi](references/media/web-komunikasi.md), [lifestyle sosial](references/media/lifestyle-sosial.md).
- **Bisnis, administrasi & hukum**: [office data](references/bisnis/office-data.md), [bisnis hr](references/bisnis/bisnis-hr.md), [crm dukungan](references/bisnis/crm-dukungan.md), [niaga keuangan](references/bisnis/niaga-keuangan.md), [layanan publik hukum](references/bisnis/layanan-publik-hukum.md), [legal privasi](references/bisnis/legal-privasi.md).
- **Aktivitas sehari-hari**: [transportasi logistik](references/sehari-hari/transportasi-logistik.md), [kuliner hospitalitas](references/sehari-hari/kuliner-hospitalitas.md), [olahraga kebugaran](references/sehari-hari/olahraga-kebugaran.md).
- **Sains, kesehatan & pendidikan**: [pendidikan](references/sains/pendidikan.md), [kesehatan](references/sains/kesehatan.md), [navigasi gis](references/sains/navigasi-gis.md), [sains](references/sains/sains.md), [cuaca lingkungan](references/sains/cuaca-lingkungan.md).
- **Teknologi**: [sistem](references/teknologi/sistem.md), [keamanan](references/teknologi/keamanan.md), [perangkat industri](references/teknologi/perangkat-industri.md), [smart home IoT](references/teknologi/smart-home-iot.md), [developer](references/teknologi/developer.md), [ai prompt](references/teknologi/ai-prompt.md).
