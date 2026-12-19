# GNU gettext (PO/POT)

- Edit hanya `msgstr` / `msgstr[n]`, bukan `msgid`, `msgid_plural`, `msgctxt`, referensi sumber, atau header yang tidak relevan. Bersihkan flag `fuzzy` hanya pada entri yang sudah ditinjau/diterjemahkan.
- `Plural-Forms: nplurals=1; plural=0;` lazim untuk katalog baru Indonesia. Jangan otomatis migrasikan katalog aktif — misalnya Git upstream `po/id.po` memakai dua indeks plural dengan teks yang sama; ikuti kontrak proyek.
- Jangan menerjemahkan prefiks disambiguasi (`Context|Label`) bila fungsi penerjemah membuangnya; pertahankan bila parser membutuhkannya di target.
- Validasi dengan `msgfmt --check --check-format -o /dev/null id.po` atau validator proyek. Ini tidak memeriksa placeholder khusus maupun kualitas linguistik.
