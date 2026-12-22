# Indonesian Localization Skill

[![Rilis](https://img.shields.io/gitlab/v/release/alfa-reza/l10n-indonesia-skill?label=rilis)](https://gitlab.com/alfa-reza/l10n-indonesia-skill/-/releases)
[![Locale: id | id-ID](https://img.shields.io/badge/locale-id%20%7C%20id--ID-red)](skills/l10n-id/SKILL.md)

Satu Agent Skill terpadu ([`l10n-id`](skills/l10n-id/SKILL.md)) untuk lokalisasi produk digital bahasa Indonesia (`id`, `id-ID`). Mencakup terjemahan baru hingga audit, LQA, *proofreading*, dan *post-editing* katalog locale lintas domain, dengan mengutamakan pengalaman pengguna, makna, fungsi, dan suara produk dibanding terjemahan kata per kata.

## Instalasi

```bash
npx skills add https://gitlab.com/alfa-reza/l10n-indonesia-skill
```

Atau unduh arsip ZIP terbaru dari halaman **Releases** (di [GitLab](https://gitlab.com/alfa-reza/l10n-indonesia-skill/-/releases) atau mirror [GitHub](https://github.com/alfa-reza/l10n-indonesia-skill/releases)), lalu impor ke klien yang mendukung Agent Skills.

## Penggunaan

Setelah terpasang, minta agen menggunakan `l10n-id` sesuai tugas. Contoh:

- `"Terjemahkan string baru di id.po ke bahasa Indonesia yang alami untuk UI aplikasi ini."`
- `"Audit file locale berikut dengan l10n-id: pisahkan kesalahan terbukti dari preferensi gaya."`

## Cakupan & Struktur

Seluruh 47 file referensi disimpan di `skills/l10n-id/references/` dalam 10 kategori, dan dimuat agen secara selektif sesuai konteks:

- **Bahasa, antarmuka, dan kualitas:** `bahasa/`, `antarmuka/`, `kualitas/`
- **Format katalog:** `format/` (Gettext, ICU/Fluent, Android/iOS, Qt, Flutter ARB, JSON/YAML/i18next, XLIFF, MDX, dan format string umum)
- **Domain aplikasi:** `bisnis/`, `kreatif/`, `media/`, `sains/`, `sehari-hari/`, `teknologi/`

> [!IMPORTANT]
> Skill ini membantu proses lokalisasi menggunakan LLM. Sumber rujukan telah diolah sebelum digunakan, dan hasil terjemahan maupun audit tetap memerlukan peninjauan oleh penutur asli bahasa Indonesia.

Daftar rujukan resmi: [sumber/README.md](sumber/README.md).

## Lisensi

Seluruh konten dilisensikan di bawah **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Lihat [LICENSE](LICENSE).

[![License: CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/)
