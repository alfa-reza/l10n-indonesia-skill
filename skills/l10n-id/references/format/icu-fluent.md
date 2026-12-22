# ICU MessageFormat dan Fluent

Periksa parser/versi yang digunakan proyek; contoh berikut untuk ICU MessageFormat klasik dan Fluent.

- ICU: pertahankan nama argumen, jenis argumen, skeleton, markup yang ditangani runtime, offset dan cabang eksplisit yang bermakna. Bahasa Indonesia memakai kategori plural CLDR `other`; `=0` dan `=1` dapat menyatakan kasus jumlah persis. Jangan menghapus cabang yang diperlukan kontrak proyek.
- `{count, plural, one {# file} other {# files}}` dapat menjadi `{count, plural, other {# file}}` jika proyek mengizinkan pengurangan kategori. Jika kontrak mengharuskan cabang sama, pertahankan `one` dengan teks Indonesia yang benar. Uji 0, 1, 2 dan angka desimal sesuai tipe data.
- Dalam plural ICU, `#` menampilkan angka dengan memperhitungkan offset. Hilangnya `#` atau `{count}` dapat menghilangkan informasi jumlah. `select` berbeda dari plural: nilai seperti `admin` atau `pending` bukan teks bebas untuk diterjemahkan.
- Perhatikan apostrof, kurung kurawal, dan nested plural/select. Jangan memvalidasi kontrak ICU hanya dengan menghitung placeholder menggunakan regex.
- Fluent: pertahankan message ID, term ID, atribut (mis. `.label`, `.aria-label`), referensi pesan, variabel `$count`, fungsi dan varian default (`*`). Variasi tata bahasa menyesuaikan locale, angka persis dan nilai aplikasi tetap sesuai kontrak.
- Jika sumber memecah satu kalimat menjadi fragmen yang tidak dapat disusun secara alami, laporkan masalah i18n; perbaiki sumber hanya jika masuk cakupan.

Gunakan validator, parser, ekstraksi atau tes runtime proyek. Sintaks valid bukan bukti makna benar.
