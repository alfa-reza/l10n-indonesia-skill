# Audit katalog dan verifikasi konteks

Pilih pemeriksaan sesuai masalah dan cakupan; gunakan parser daripada pencarian teks untuk kontrak format.

| Gejala | Bukti yang dicari |
| --- | --- |
| Target tampak fasih tetapi tidak terkait | Sumber terbaru, konteks pemanggilan, riwayat fuzzy/TM. |
| Istilah berbeda | Apakah merujuk objek, tindakan, dan jenis pengguna yang sama? |
| Label Inggris masih muncul | Istilah resmi, target kosong, key hilang, locale fallback, hardcoded string, artefak lama. |
| Jumlah/parameter hilang | Argumen sumber, parser, cabang yang tercapai, hasil substitusi. |
| UI dan bantuan berbeda | Nama fitur pada versi/platform yang sama. |
| Duplikasi atau tombol tidak jelas | Call site, screenshot, komponen, urutan interaksi dan ruang tampilan. |
| Terjemahan tidak berubah setelah edit | Sumber katalog vs output generate, pipeline ekstraksi, cache, runtime. |

Pada audit diff, bandingkan sumber lama/baru dan target; pesan yang kehilangan informasi setelah perubahan sumber perlu diperiksa meski tidak ditandai fuzzy. Pada audit penuh, catat cakupan aktual dan perluas pemeriksaan keluarga string jika pola berulang.

Pisahkan kesalahan bahasa dari bug i18n sumber, preferensi gaya, dan kekurangan bukti. Jangan menyimpulkan kegagalan runtime dari dugaan atau menganggap validator lulus berarti teks benar. Temuan dapat menyertakan lokasi/key, bukti, dampak, usulan, dan status; gunakan [kategori LQA](kategori-lqa.md) jika diminta.

Jika file hasil generate ditemukan, telusuri sumber yang berwenang sebelum edit dan ikuti proses regenerasi proyek. Untuk perbaikan, periksa perubahan key, placeholder, markup, status terjemahan, dan diff yang tidak terkait. Jangan menambah klaim hasil pengujian yang belum dilakukan.
