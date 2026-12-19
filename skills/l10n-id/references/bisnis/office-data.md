# Dokumen, spreadsheet, presentasi, PDF dan data

Pilihan di bawah merupakan usulan berdasarkan konsep, bukan padanan wajib. Ikuti definisi dan termbase proyek.

| Sumber | Padanan atau pertimbangan |
| --- | --- |
| document / file / page / sheet | dokumen / berkas atau file / halaman / lembar; bukan objek yang sama. |
| workbook / worksheet / spreadsheet | buku kerja / lembar kerja / spreadsheet atau lembar bentang; bedakan wadah dan lembar. |
| cell / row / column / range | sel / baris / kolom / rentang; row dan column tidak boleh tertukar. |
| formula / function / reference | rumus / fungsi / referensi; formula mesin mengikuti parser. |
| sort / filter / pivot table | urutkan / filter atau saring / tabel pivot; pivot bukan sekadar tabel biasa. |
| chart / plot / axis / legend | bagan atau grafik / plot / sumbu / legenda; chart tidak selalu tabel. |
| font / typeface / style / format | fon atau font / rupa huruf atau jenis huruf / gaya / format; tidak identik. |
| bold / italic / underline | tebal / miring / garis bawah; fungsi pemformatan. |
| alignment / justify / indent | perataan / rata kanan-kiri / inden atau penjorokan; justify bukan membenarkan. |
| header / footer / heading / title | kepala halaman atau header / kaki halaman atau footer / tajuk atau judul bagian / judul; heading bukan header halaman. |
| margin / gutter / padding | margin atau batas tepi / margin jilid / jarak dalam; konteks dokumen/desain. |
| track changes / comment / revision | lacak perubahan / komentar / revisi; jangan samakan dengan riwayat versi. |
| slide / deck / presentation | slide atau salindia / kumpulan slide / presentasi; ikuti pilihan produk. |
| print / print preview / page break | cetak / pratinjau cetak / hentian halaman atau pemisah halaman; status printing = mencetak. |
| merge cells / split cells / freeze panes | gabungkan sel / pisahkan sel / bekukan panel; jangan samakan dengan merge file. |
| redact / highlight / annotate | redaksi atau hapus informasi sensitif secara permanen / sorot / anotasi; menutup visual bukan redaction permanen. |
| record / field / dataset | rekaman atau catatan / bidang atau kolom data / set data; record sebagai aksi berbeda. |

Pertahankan formula, nama fungsi, referensi sel (`A1`, `$B$2`), delimiter CSV dan unit kecuali locale/parser resmi mendukung perubahan. `Freeze top row` → `Bekukan baris teratas`; `Print selection` → `Cetak pilihan` atau `Cetak area terpilih`.
