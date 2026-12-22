# LQA ringkas berbasis MQM

Gunakan untuk review terstruktur, bukan kewajiban pada setiap terjemahan. Kategori ini adaptasi praktis MQM, bukan implementasi lengkap standarnya.

| Kategori | Cakupan |
| --- | --- |
| Accuracy | Salah makna, negasi/kuantitas/modalitas berubah, omission, addition, terjemahan belum diisi. |
| Terminology | Konsep keliru, melanggar termbase yang berlaku, inkonsistensi tanpa alasan konteks. |
| Linguistic | Ejaan, imbuhan, tata bahasa, frasa yang salah susun, konvensi locale. |
| Style | Register, kealamian, microcopy, keterbacaan; preferensi saja dipisahkan. |
| Technical | Placeholder/markup/parser, plural runtime, format, aksesibilitas atau pemotongan yang terbukti. |

Dampak: **kritis** bila merusak fungsi atau menyesatkan keputusan berisiko tinggi; **mayor** bila mengganggu pemahaman/tugas secara material; **minor** bila kesalahan nyata dengan dampak kecil. Nilai dampak aktual, bukan kategori otomatis. Satu akar kesalahan cukup satu temuan dengan kategori utama.

Anomali bukan otomatis kesalahan atau bukti penggunaan AI. Jika bukti konteks kurang, pisahkan dari temuan terkonfirmasi.

Status: `terkonfirmasi`, `preferensi`, `perlu konteks`, `false positive`, `diperbaiki`. Preferensi dan false positive bukan kesalahan; masalah belum terkonfirmasi tidak masuk hitungan error terkonfirmasi.

| Contoh sumber → target saat ini | Penilaian |
| --- | --- |
| `Hello %{name}` → `Halo %{nama}` | Technical: rujukan variabel berubah. |
| `Created by %{user} on %{date}` → `Pada %{date}, dibuat oleh %{user}` | Sah jika placeholder bernama mendukung perubahan urutan. |
| `File` → `File` | Tidak otomatis untranslated; istilah resmi atau serapan yang digunakan produk dapat sah. |
| `Edit profile` → `Ubah profil` | Preferensi/sah sesuai konteks, jangan paksa `Sunting profil`. |
| `Cancel renewal` → `Hapus akun` | Accuracy (kritis): tindakan dan objek keliru. |

Format ringkas jika pengguna tidak memberi format lain (tambah kolom kategori/dampak/status bila audit formal diminta):

| Lokasi | Sumber → saat ini | Usulan | Alasan |
| --- | --- | --- | --- |

Laporkan hanya cakupan yang diperiksa, jangan mengarang jumlah total atau dampak runtime. Jika memperbaiki file, catat pemeriksaan yang benar-benar dilakukan.
