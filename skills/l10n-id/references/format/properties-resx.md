# Java `.properties` dan .NET `.resx`

- **Java `.properties`:** pertahankan kunci, separator (`=`/`:`), dan escape Unicode (`\uXXXX`) bila proyek memakainya. Jika nilai diproses oleh `MessageFormat`, tanda kutip tunggal (`'`) berfungsi sebagai karakter escape; tulis dua kali (`''`) untuk menampilkan apostrof literal agar placeholder `{0}` tidak rusak. Jangan menghapus spasi signifikan yang di-escape atau baris lanjutan (`\`).
- **.NET `.resx`:** edit hanya isi elemen `<value>` di dalam `<data>`; pertahankan atribut `name`, `xml:space="preserve"`, tipe/metadata sumber daya non-string, dan `<comment>` konteks. Pertahankan placeholder indeks komposit (`{0}`, `{1:N2}`, `{0:d}`) beserta specifier formatnya; urutan boleh disesuaikan jika sintaks tetap utuh.
