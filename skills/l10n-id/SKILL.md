---
name: l10n-id
description: "Lokalisasi bahasa Indonesia (id, id-ID) untuk UI, aplikasi, game, dokumentasi, katalog locale dan konten digital. Gunakan untuk terjemahan baru, audit, proofreading, LQA, konsistensi istilah, post-editing MT/AI, atau penyesuaian microcopy Indonesia (PO, JSON, YAML, XML, ICU, Fluent, dan format lain). Indonesian localization, translation and review."
license: CC-BY-4.0
---

# Lokalisasi bahasa Indonesia

Utamakan makna, fungsi, UX dan konvensi produk. UI umum memakai bahasa netral, alami, ringkas; dialog, merek dan komunitas dapat memiliki register berbeda. Pilih padanan yang dikenal audiens, bukan kepatuhan kaku pada kamus atau persentase kata Indonesia.

## Alur kerja

1. Pahami cakupan, audiens, domain, sumber dan konteks penggunaan. Cek glosarium, string terkait dan call site bila konteks belum jelas; gunakan referensi secara selektif.
2. **Terjemahan/perbaikan:** edit konten dalam cakupan, pertahankan identifier, placeholder, markup dan kontrak format. Pertahankan target yang sudah tepat.
3. **Audit/review:** bandingkan sumber, target dan fungsi; pisahkan kesalahan terbukti, preferensi dan kasus yang perlu konteks. Jangan menebak asal AI/MT tanpa bukti. Laporkan saja jika tugas hanya review; edit jika diminta memperbaiki.
4. Cek diff, sintaks dan perilaku relevan dengan alat proyek jika tersedia. Nyatakan bagian material yang belum terverifikasi.

Putuskan sendiri jika bukti cukup. Tanyakan hanya jika ambiguitas material, pilihan global, atau risiko tinggi belum dapat diselesaikan dari konteks; lanjutkan bagian yang jelas. Lihat [keputusan](references/kualitas/keputusan.md) dan [terminologi proyek](references/bahasa/terminologi-proyek.md) bila diperlukan.

## Referensi

Pilih berdasarkan fitur, format dan masalah, bukan seluruh kategori. Mulai dengan modul yang paling relevan; tambah modul jika cakupan lintas domain atau bukti belum cukup. UI umum tidak selalu memerlukan referensi domain.

- Bahasa: [bahasa](references/bahasa/bahasa.md) (tata bahasa), [gaya](references/bahasa/gaya.md) (register), [istilah umum](references/bahasa/istilah-umum.md) (konflik istilah), [terminologi proyek](references/bahasa/terminologi-proyek.md) (konsistensi dan migrasi).
- Antarmuka: [UI](references/antarmuka/ui.md) (microcopy), [alur interaksi](references/antarmuka/alur-interaksi.md) (formulir, status, notifikasi), [bantuan](references/antarmuka/dokumentasi-bantuan.md) (tutorial, email, help), [aksesibilitas](references/antarmuka/aksesibilitas.md), [locale](references/antarmuka/locale.md).
- Audit: [anomali MT](references/kualitas/anomali-mt.md) (post-editing), [anomali register](references/kualitas/anomali-register.md), [LQA](references/kualitas/kategori-lqa.md) (review terstruktur), [audit katalog](references/kualitas/audit-katalog.md) (sumber berubah, fallback, konteks, false positive).
- Format: [format string](references/format/format-string.md), [Gettext](references/format/gettext.md), [ICU/Fluent](references/format/icu-fluent.md), [Android/iOS](references/format/android-ios.md), [Qt](references/format/qt.md).
- Kreatif: [audio musik](references/kreatif/audio-musik.md), [notasi musik](references/kreatif/notasi-musik.md), [video](references/kreatif/video.md), [grafis foto](references/kreatif/grafis-foto.md), [3d cad](references/kreatif/3d-cad.md), [subtitel voice](references/kreatif/subtitel-voice.md).
- Media & komunikasi: [game](references/media/game.md), [media buku](references/media/media-buku.md), [web komunikasi](references/media/web-komunikasi.md), [lifestyle sosial](references/media/lifestyle-sosial.md), [ai prompt](references/media/ai-prompt.md).
- Bisnis & produktivitas: [office data](references/bisnis/office-data.md), [bisnis hr](references/bisnis/bisnis-hr.md), [niaga keuangan](references/bisnis/niaga-keuangan.md), [layanan publik hukum](references/bisnis/layanan-publik-hukum.md).
- Aktivitas sehari-hari: [transportasi logistik](references/sehari-hari/transportasi-logistik.md), [kuliner hospitalitas](references/sehari-hari/kuliner-hospitalitas.md), [olahraga kebugaran](references/sehari-hari/olahraga-kebugaran.md).
- Sains & kesehatan: [pendidikan](references/sains/pendidikan.md), [kesehatan](references/sains/kesehatan.md), [navigasi gis](references/sains/navigasi-gis.md), [sains](references/sains/sains.md), [cuaca lingkungan](references/sains/cuaca-lingkungan.md).
- Teknologi: [sistem](references/teknologi/sistem.md), [keamanan](references/teknologi/keamanan.md), [perangkat industri](references/teknologi/perangkat-industri.md), [developer](references/teknologi/developer.md).
