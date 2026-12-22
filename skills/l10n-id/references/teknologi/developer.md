# Developer tools, version control dan infrastruktur

Gunakan hanya untuk domain ini. Padanan kerja; ikuti konsep dan glosarium proyek.

| Istilah | Default | Catatan |
| --- | --- | --- |
| commit | komit | Git upstream memakai komit; `git commit`, key `commit`, dan nama literal tetap. Jika glosarium resmi memilih commit, ikuti itu. |
| repository / branch | repositori / cabang | Repository/branch sesuai proyek; kode tetap. |
| merge / merge request | gabungkan (aksi) / merge request | Penggabungan (nomina); nama fitur bisa dipertahankan atau dilokalkan sesuai produk. |
| pull request | pull request | Jangan diterjemahkan menjadi merge request pada platform yang membedakannya. |
| push / pull / fetch | push / pull / fetch | Aksi Git berbeda; jangan disamaratakan menjadi kirim/ambil. |
| clone / fork | klon / fork | Clone dapat diterjemahkan sebagai klon atau gandakan; fork bukan folder/cabang. |
| rebase / revert / reset | rebase / kembalikan atau revert / reset atau atur ulang | Semantik Git berbeda; perintah literal tetap. |
| stash / cherry-pick / squash | stash / cherry-pick / squash | Nama aksi teknis; jelaskan dalam teks bantuan bila perlu. |
| tag / label | tag / label | Penanda jika konteks umum, jangan samakan objek Git dan metadata UI. |
| diff / patch | diff / patch | Perbedaan/tambalan jika konteks tidak teknis. |
| issue / work item / ticket | isu / item pekerjaan / tiket | Jika nama tipe produk ditetapkan, gunakan itu; issue tidak selalu bug. |
| release / deployment | rilis / deployment | Penerapan/deploy jika sesuai; deployment bukan selalu rilis. |
| build / job / pipeline / runner | build / job / pipeline / runner | Nama proses/fitur CI; terjemahkan kata kerja umum sesuai konteks. |
| script / shell | skrip / shell | Shell literal atau nama shell jangan diterjemahkan. |
| package / dependency / library | paket / dependensi / pustaka | Library yang dimaksud kode, bukan perpustakaan fisik. |
| framework / runtime | framework / runtime | Kerangka kerja atau lingkungan runtime jika lebih jelas. |
| debug / bug | debug / bug | Jangan paksa awakutu/kutu pada UI developer. |
| plugin / extension / add-on | plugin / ekstensi / pengaya | Nama tipe produk bisa berbeda; jangan gabungkan semuanya. |
| network / proxy / gateway / port | jaringan / proksi / gateway / port | Ikuti glosarium domain; gateway bukan selalu router. |
| container / image / volume | kontainer / image / volume | `image` untuk artefak kontainer, gambar untuk visual, citra disk jika tepat. |
| cluster / node / pod / namespace | klaster / node / pod / namespace | Kubernetes memberi contoh konvensi domain; cek produk. |
| instance / endpoint | instans / endpoint | Instance atau titik akhir sesuai audiens dan makna. |
| request / response / payload | permintaan / respons / payload | API literal tetap. |
| log / trace | log / jejak atau trace | Trace sebagai aksi: lacak; log masuk adalah frasa lain. |
| performance / throughput / latency | kinerja / throughput / latensi | Throughput bisa laju pemrosesan; jangan samakan semua dengan kecepatan. |
| index / query / transaction / deadlock | indeks / kueri / transaksi / deadlock | Jaga istilah basis data agar tidak rancu dengan transaksi keuangan. |
| replica / shard / failover / SLO / SLA | replika / shard / failover / SLO / SLA | Jangan menerjemahkan singkatan observabilitas yang menjadi kontrak teknis. |

- `Build` dapat berarti proses kompilasi atau artefak; `run` berarti jalankan/eksekusi, bukan selalu lari. `Branch` pada peta/organisasi bukan cabang Git. `Image` dalam UI kreatif bukan image kontainer.
- Pertahankan literal perintah, nama API, flag, environment variable, identifier, dan nama fitur resmi.

## CLI dan terminal

- Bedakan keluaran yang dibaca manusia dari kode keluar, output JSON/CSV, flag, subcommand dan respons interaktif yang diproses program. Jangan mengubah kontrak mesin.
- `Usage` → Penggunaan jika judul bantuan; `argument` / `option` → argumen / opsi; `command not found` berbeda dari perintah gagal; `permission denied` berbeda dari file tidak ditemukan.
- Untuk prompt `[Y/n]`, pertahankan input yang diterima parser dan nilai default. Lokalkan petunjuknya jika implementasi mendukung; jangan mengganti Y menjadi T tanpa dukungan.
