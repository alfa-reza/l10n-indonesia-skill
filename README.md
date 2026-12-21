# Indonesian Localization Skill

Satu Agent Skill terpadu untuk lokalisasi produk digital bahasa Indonesia (`id`, `id-ID`). Mengutamakan pengalaman pengguna, makna, fungsi, dan suara produk — bukan penerjemahan kata per kata atau kepatuhan kaku pada kamus.

| Skill | Fungsi |
| --- | --- |
| [`l10n-id`](skills/l10n-id/SKILL.md) | Terjemahkan konten baru serta audit, LQA, proofreading, dan post-editing katalog locale lintas domain. |

## Instalasi

```bash
npx skills add https://gitlab.com/alfa-reza/l10n-indonesia-skill
```

Atau unduh arsip `l10n-id-v1.0.0.zip` (atau versi terbaru) dari halaman **Releases** (di [GitLab](https://gitlab.com/alfa-reza/l10n-indonesia-skill/-/releases) atau mirror [GitHub](https://github.com/alfa-reza/l10n-indonesia-skill/releases)), lalu impor ke klien yang mendukung Agent Skills.

## Struktur

Seluruh referensi disimpan satu kali (tanpa duplikasi) di `skills/l10n-id/references/`, dikelompokkan menurut bahasa, antarmuka, kualitas, format, dan domain aplikasi. Agen hanya memuat modul yang relevan sesuai tugas (terjemahan vs audit/LQA) dan 1–2 berkas domain sesuai fitur.

## Lisensi

Creative Commons Attribution 4.0 International (CC BY 4.0).
