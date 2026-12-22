# Audit terjemahan mesin/AI dan post-editing

Nilai produk akhir, bukan dugaan pembuatnya. Terjemahan otomatis, TM, komunitas dan reviewer manusia dapat membuat kesalahan serupa. Label MT/AI hanya jika metadata, catatan kontributor atau riwayat yang dapat diverifikasi mendukungnya. Jangan memakai detektor AI atau gaya tulisan sebagai bukti kepengarangan.

| Pola risiko | Periksa / contoh Indonesia |
| --- | --- |
| Polisemi tanpa konteks | `Escape` pada tombol keyboard bukan `Melarikan diri`; `Forward` pada pemutar bukan teruskan pesan; `Score` pada partitur bukan skor. |
| Salah aksi/status atau pelaku | `Load` tombol → `Muat`, bukan `Muatan`; `You were removed` bukan `Anda menghapus`. |
| Negasi, lingkup dan modalitas | `Not all files` bukan `Semua file tidak`; `must not` bukan `sebaiknya tidak`; `up to` bukan `setidaknya`. |
| Hallucination, penghilangan dan pemanis | `Delete permanently` kehilangan `permanen`; `Payment pending` ditambah jaminan berhasil; `Error` ditambah sebab yang tidak diketahui. |
| Jawaban AI masuk katalog | Prefiks `Terjemahannya:`, `Berikut versi ...`, catatan reviewer, penolakan, backticks tambahan, pilihan `A/B`, alasan, ringkasan atau tag Markdown yang tidak ada pada sumber. Bedakan teks yang sengaja ditampilkan. |
| Kontaminasi bahasa atau antar-string | Frasa Melayu, Mandarin, Inggris, atau dari entri sebelah tanpa fungsi; teks sebelumnya tersalin ke label lain; identifikasi berdasarkan sumber, bukan sekadar huruf. |
| Sinonim tidak stabil dan overtranslation | Satu fitur disebut 3 nama tanpa alasan; merek, shortcut, format, kode atau istilah industri diterjemahkan meski kontraknya tetap. |
| TM/fuzzy lama yang tampak benar | Nilai, versi, negasi, objek dan tindakan berubah di sumber; target lama tetap lancar tetapi usang. Jangan mempercayai 100% TM tanpa konteks pada string pendek. |
| Dislokasi fragmen/markup | Tautan, kunci interpolasi, whitespace bermakna, plural, tombol atau nama menu di dokumentasi tidak cocok dengan UI; periksa hasil setelah substitusi. |
| Register dan verbose | Lihat [anomali register](anomali-register.md): gaya percakapan berlebihan, slang tanpa konteks, bahasa kaku atau kata serapan yang tidak dimengerti. |
| Konversi data dan klaim budaya | Nominal USD diubah menjadi Rp, satuan/nomor/alamat/negara diganti, tanggal berubah, stereotip atau karakterisasi ditambahkan. |

## Saat menemukan pola berulang

- Periksa sampel yang mewakili tindakan, status, pesan berisiko, string pendek, teks panjang, markup, domain dan register. Jika masalah berulang, perluas pemeriksaan ke keluarga string dan konteks yang sama; jangan hanya mengganti kata dengan regex. Untuk audit lengkap, lakukan seluruh cakupan yang diminta; sampel bukan bukti seluruh katalog bersih.
- Bandingkan sumber dan hasil target, lihat konteks aktual, cek entri sekitar atau riwayat jika membantu. Tinjau seluruh kalimat setelah koreksi agar tidak menghasilkan kesalahan baru. Bedakan terjemahan salah, bug i18n atau fallback locale, sumber salah, dan preferensi. Jangan mengubah source diam-diam untuk menyelesaikan masalah target.
- Jika kontaminasi luas, pertimbangkan menerjemahkan ulang segmen terdampak, bukan seluruh locale tanpa dasar. Pertahankan terjemahan benar (termasuk exact TM match yang masih akurat). Jika pola sistemik membutuhkan perubahan global atau konteks belum cukup, ikuti [keputusan](keputusan.md).
- Untuk masalah lintas katalog, fallback atau sumber berubah, lihat [audit katalog](audit-katalog.md). Gunakan parser dan validator proyek untuk masalah deterministik; hasil lint bukan bukti akhir kesalahan linguistik. Jangan menyimpulkan semua perbaikan berhasil bila aplikasi belum diuji.
