# Locale Indonesia: guardrails teknis

- Gunakan tag locale sesuai runtime (`id`, `id-ID`, `id_ID`). Jangan tertukar dengan Melayu (`ms`). Gunakan formatter CLDR/platform untuk data dinamis.
- Jangan ubah literal mesin menjadi format lokal: nomor versi `2.4.1`, IP, JSON numeric `1.5`, koordinat mesin, timecode video `01:02:03:12`, nota musik `A4`, kode produk, dan token pola tanggal (`yyyy`, `MM`, `dd`).
- Jangan konversi mata uang, satuan, atau ukuran kertas (USD → IDR, Letter → A4, mil → km, °F → °C) tanpa fitur konversi. Pertahankan kapitalisasi simbol satuan (`Hz`, `kHz`, `dB`, `kB`/`KiB`, `MHz`/`mHz`).
- Bedakan zona WIB, WITA, WIT dan offset sumber; `id-ID` bukan zona waktu.
- Spasi tak terputus (`&nbsp;`/`\u00a0`) dapat digunakan pada tampilan angka+satuan bila format mendukung; jangan sisipkan pada input atau data yang diproses parser.
- CLDR Indonesia hanya memakai kategori plural `other` untuk kardinal/ordinal; `=0` dan `=1` dapat tetap dipakai untuk kasus jumlah persis. Periksa aturan runtime dan format katalog.
