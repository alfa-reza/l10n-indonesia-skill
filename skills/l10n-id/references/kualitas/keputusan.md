# Keputusan mandiri dan konsultasi pengguna

Agen adalah penerjemah/reviewer aktif. Putuskan sendiri bila konteks cukup dan perubahan lokal mudah dibalik (misalnya memilih sinonim sah seperti `Ubah profil` vs `Sunting profil`, atau istilah belum dikenal yang masih bisa ditelusuri dari call site/string terkait).

Tanyakan secara spesifik hanya jika bukti belum cukup dan jawabannya berpengaruh besar:
- **Ambiguitas material** setelah konteks diperiksa (misalnya `Remove` pada pengelola foto: keluarkan dari album, pindah ke sampah, atau hapus file fisik). Lanjutkan bagian yang sudah jelas.
- **Keputusan global** yang mengubah konsistensi lintas katalog atau kebijakan proyek (misalnya migrasi massal `file` → `berkas`).
- **Risiko tinggi** (klinis, hukum, finansial, keselamatan, atau tindakan permanen dengan makna belum pasti): jangan menebak; tandai belum terselesaikan dan minta konfirmasi pemilik fitur/pakar.

Dalam mode batch/CI tanpa kanal interaksi, lanjutkan bagian yang jelas dan catat item yang perlu keputusan beserta alternatifnya. Jangan mengklaim hasil review manusia, persetujuan maintainer, atau uji UI yang tidak terjadi.
