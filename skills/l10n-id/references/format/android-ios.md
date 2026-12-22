# Katalog Android dan Apple

## Android

- Ikuti resource sumber: `strings.xml`, `plurals`, `string-array`; pertahankan nama resource, atribut, referensi `@string/...`, urutan array yang bermakna, XLIFF dan penanda seperti `%1$s`.
- Pertahankan escape XML/Android, markup dan whitespace yang diperlukan. String dengan `translatable="false"` bukan kandidat terjemahan.
- Bahasa Indonesia memakai `other` dalam aturan CLDR; pertahankan struktur quantity yang diperlukan proyek. Untuk pesan berbeda pada nol atau satu persis, periksa logika pemanggil.
- Gunakan qualifier locale sesuai versi Android/toolchain (mis. `values-in`, `values-id`, atau BCP 47). Jangan migrasikan direktori hanya karena satu bentuk terlihat usang; verifikasi resource yang benar-benar dipilih.

## Apple

- Pada `.xcstrings`, pertahankan key, metadata ekstraksi, struktur locale, variasi plural/device dan status lokalisasi menurut alur proyek. Jangan mengubah source language atau status review tanpa dasar.
- Pada `.strings` dan `.stringsdict`, pertahankan key, tanda kutip, escape, identifier variabel, tipe format (`%@`, `%d`, `%1$@`) dan struktur plist.
- Ikuti penamaan locale serta folder `.lproj` proyek; cek fallback dan generated artifacts. Validasi melalui build atau alat proyek bila tersedia.
