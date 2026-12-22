# Microcopy berdasarkan kondisi interaksi

Terjemahkan pesan sesuai apa yang pengguna lihat, lakukan, dan perlu ketahui. Bentuk tombol, status, pengumuman dan instruksi tidak harus seragam.

| Kondisi | Contoh sumber → target | Pertimbangan |
| --- | --- | --- |
| Formulir | `Required` → `Wajib diisi` | Bedakan label, petunjuk format dan pesan validasi. |
| Validasi | `Invalid email address` → `Alamat email tidak valid` | Jangan menyatakan email tidak terdaftar jika hanya formatnya salah. |
| Onboarding | `Skip for now` → `Lewati untuk saat ini` | Bedakan menunda, membatalkan dan menyelesaikan. |
| Loading | `Waiting for connection…` → `Menunggu koneksi…` | Jangan menyiratkan transfer sudah berjalan. |
| Empty state | `No results` → `Tidak ada hasil` | Berbeda dari data belum dibuat, filter aktif, atau kegagalan memuat. |
| Offline | `Saved on this device` → `Disimpan di perangkat ini` | Jangan menyatakan telah tersinkron. |
| Galat | `Couldn't save changes` → `Gagal menyimpan perubahan` | Jaga objek, penyebab dan opsi pemulihan yang benar-benar tersedia. |
| Izin | `Access denied` → `Akses ditolak` | Bukan akun dinonaktifkan atau kredensial salah. |
| Berhasil | `Payment submitted` → `Pembayaran diajukan` | Jangan menyatakan pembayaran berhasil diproses. |
| Destruktif | `Remove from playlist` → `Keluarkan dari daftar putar` | Tidak sama dengan menghapus lagu. |
| Pemulihan | `Undo deletion` → `Urungkan penghapusan` | Berbeda dengan restore dari sampah atau retry. |

Periksa rangkaian label, dialog, status dan pesan sesudah aksi sebagai satu alur. Jika UI sumber kurang jelas, laporkan masalahnya; jangan menambah solusi, janji, tombol atau instruksi yang tidak tersedia. Cek hasil di ruang tampilan dan dengan data realistis bila memungkinkan.
