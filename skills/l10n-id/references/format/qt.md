# Qt Linguist (TS)

- Pertahankan `context`, `source`, disambiguasi, komentar, lokasi dan ID pesan. Edit `translation` atau `numerusform` sesuai format katalog.
- Placeholder `%1`, `%2`, `%L1`, `%n`, dan `%Ln` memiliki kontrak berbeda. Urutan dapat berubah jika referensi tetap benar; `%L1` menyatakan pemformatan lokal.
- Jangan samakan `&` mnemonic dengan `&&` literal (mengikuti aturan umum mnemonic pada modul format string).
- Tinjau plural berdasarkan aturan Qt dan katalog yang digunakan. Hapus status `unfinished` hanya setelah entri diperiksa; jangan menghidupkan pesan obsolete/vanished tanpa alasan.
- Gunakan Qt Linguist, `lrelease` atau validator proyek. Jika `.qm` dihasilkan dari TS, ikuti alur generate proyek.
