# Sumber

Daftar panduan resmi dan spesifikasi teknis yang menjadi acuan utama penyusunan aturan di `skills/l10n-id/`. Konvensi tiap proyek tetap mengikuti produk asalnya dan tidak otomatis berlaku untuk proyek lain.

> [!IMPORTANT]
> Isi dari sumber di bawah tidak disalin mentah ke dalam skill. Aturan di `skills/l10n-id/` sudah diolah, disaring, dan diringkas sesuai kebutuhan lokalisasi produk digital bahasa Indonesia. 

## Kaidah bahasa Indonesia

| Sumber | Cakupan |
| --- | --- |
| [EYD Edisi V](https://ejaan.kemendikdasmen.go.id) | Kaidah ejaan, tanda baca, huruf kapital, dan penulisan kata. |
| [KBBI Daring](https://kbbi.kemendikdasmen.go.id) | Lema, makna kata, dan ragam baku bahasa Indonesia. |
| [PASTI (Padanan Istilah)](https://pasti.kemendikdasmen.go.id) | Rujukan padanan istilah resmi Badan Bahasa (disesuaikan dengan konteks produk). |

## Panduan bahasa dan domain

| Sumber | Cakupan |
| --- | --- |
| [Microsoft: Indonesian Localization Style Guide](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides) | Kejelasan UI dan konvensi produk Microsoft. |
| [Mozilla: Indonesian Style Guide](https://mozilla-l10n.github.io/styleguides/id/index.html) | Register, pilihan kata, dan suara produk. |
| [LibreOffice Indonesia: Panduan Penerjemahan](https://docs.libreoffice.id/penerjemahan-and-perkakas-terjemahan/penerjemahan/panduan-penerjemahan) | Katalog, konteks, dan istilah perkantoran. |
| [GNOME: Localization Guide](https://wiki.gnome.org/TranslationProject/LocalisationGuide) | Konsistensi aplikasi desktop. |
| [KDE Indonesia](https://invent.kde.org/localization/l10n-id) | Praktik penggunaan istilah aplikasi KDE. |
| [Indonesian Translation Project](https://i14i.andika.info/index.php/Main_Page) | Ekosistem penerjemahan Indonesia. |
| [Blender: Translator Guide](https://developer.blender.org/docs/handbook/translating/translator_guide/) dan [katalog Indonesia](https://translate.blender.org/projects/blender-ui/ui/id/) | Konteks 3D dan istilah UI. |
| [MuseScore: Translation Instructions](https://musescore.org/en/handbook/administrative-guidelines/translation-instructions) | Notasi musik dan katalog. |
| [Netflix: Indonesian Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/216009727-Indonesian-Timed-Text-Style-Guide) | Subtitel, SDH, batas CPS, dan register dialog. |
| [Steamworks: Pelokalan dan Bahasa](https://partner.steamgames.com/doc/store/localization?language=indonesian) | Lokalisasi game dan toko Steam. |
| [Wikipedia Indonesia: Pedoman Gaya](https://id.wikipedia.org/wiki/Wikipedia:Pedoman_gaya) | Gaya ensiklopedik, ilmiah, satuan, dan penulisan angka. |
| [OJK Pedia](https://ojk.go.id/id/ojk-pedia/default.aspx) dan [Glosarium Bank Indonesia](https://www.bi.go.id/id/glosarium.aspx) | Terminologi keuangan, perbankan, dan sistem pembayaran Indonesia. |
| [CSIRT Indonesia](https://csirt.or.id/pengetahuan-dasar/istilah-wajib-tahu-csirt) dan [Glosarium Pajak DDTC](https://perpajakan.ddtc.co.id/id/data-informasi/glosarium?q=coretax) | Istilah keamanan siber dan perpajakan Indonesia. |
| [Perpres No. 132 Tahun 2022 (SPBE)](https://peraturan.bpk.go.id/Details/233483/perpres-no-132-tahun-2022) | Terminologi Arsitektur SPBE dan layanan pemerintahan digital. |

## Spesifikasi format dan runtime

| Sumber | Cakupan |
| --- | --- |
| [CLDR: Plural Rules](https://cldr.unicode.org/index/cldr-spec/plural-rules) | Kategori plural dan angka. |
| [FormatJS: ICU syntax](https://formatjs.github.io/docs/core-concepts/icu-syntax/) | Argumen, `plural`, dan `select`. |
| [Android: Localize your app](https://developer.android.com/guide/topics/resources/localization) | Resource locale dan fallback. |
| [Android: String resources](https://developer.android.com/guide/topics/resources/string-resource) | String XML, array, plural, dan format argumen. |
| [Apple: String Catalog](https://developer.apple.com/documentation/Xcode/localizing-and-varying-text-with-a-string-catalog) | Ekstraksi string, plural, dan variasi perangkat. |
| [Qt: Writing Source Code for Translation](https://doc.qt.io/qt-6.10/i18n-source-translation.html) | Numerus, placeholder lokal, dan mnemonic. |
| [Fluent: Selectors](https://projectfluent.org/fluent/guide/selectors.html) dan [Attributes](https://projectfluent.org/fluent/guide/attributes.html) | Varian default, selector, dan atribut pesan. |
| [Flutter Internationalization](https://docs.flutter.dev/ui/internationalization) | Format `.arb`, metadata `@key`, dan `gen-l10n`. |
| [OASIS XLIFF 2.1](https://docs.oasis-open.org/xliff/xliff-core/v2.1/xliff-core-v2.1.html) | Struktur `<unit>/<segment>` dan tag inline XLIFF. |
| [i18next Plurals](https://www.i18next.com/translation-function/plurals) dan [Rails I18n](https://guides.rubyonrails.org/i18n.html) | Pluralisasi JSON/YAML dan interpolasi web. |
| [Docusaurus i18n](https://docusaurus.io/docs/i18n/introduction) | Lokalisasi Markdown/MDX dan explicit heading ID. |
