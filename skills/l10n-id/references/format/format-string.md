# Integritas string dan katalog

- Pertahankan rujukan dan tipe placeholder (`%s`, `%d`, `%{name}`, `{0}`, `{{count}}`, `%(key)s`, `${var}`, ICU/Fluent). Placeholder bernama/berindeks boleh ditata ulang bila runtime mendukung; placeholder posisi tak bernomor harus mempertahankan urutan argumen, bahkan jika tipenya sama.
- Pertahankan nesting tag, URL tujuan, sintaks Markdown, escape wajib, key, flag, path, dan identifier. Terjemahkan hanya teks tampilan.
- Bedakan `%` literal dari format specifier, newline literal dari `\n`, dan HTML entity dari karakter tampilan.
- Accelerator/mnemonic (`&File`, `_File`) boleh dipindah ke huruf pada label target bila toolkit mendukung dan tidak bentrok. Jangan terjemahkan input CLI seperti `[y/n]` bila parser mengharuskannya.
- Untuk ICU/Fluent, jaga nama argumen, tipe, selector, dan cabang wajib.
- Jika string dirangkai saat runtime atau dipakai untuk beberapa konteks berbeda sehingga tidak bisa benar secara gramatikal, tandai sebagai bug i18n pada sumber.
