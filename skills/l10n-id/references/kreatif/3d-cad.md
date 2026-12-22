# Pemodelan 3D, CAD, animasi dan desain teknik

Pilihan di bawah merupakan usulan berdasarkan konsep, bukan padanan wajib. Ikuti definisi dan termbase proyek.

| Sumber | Padanan atau pertimbangan |
| --- | --- |
| mesh / vertex / edge / face | mesh atau jaring / verteks atau titik sudut / rusuk / muka; konsep topologi berbeda. |
| object / instance / collection | objek / instans / koleksi; instance tidak selalu salinan independen. |
| scene / viewport / camera | adegan / viewport atau area pandang / kamera; scene bukan selalu klip video. |
| material / texture / shader | material / tekstur / shader; shader bukan tekstur. |
| rig / armature / bone / joint | rig / armatur / tulang / sendi; periksa terminologi animasi proyek. |
| extrude / bevel / inset | ekstrusi atau ekstrud / bevel atau serongkan tepi / inset atau masukkan ke dalam; operasi geometris berbeda. |
| subdivision / remesh / decimate | subdivisi / remesh atau buat ulang mesh / kurangi poligon; bukan resize. |
| origin / pivot / transform | titik asal / titik pivot / transformasi; bedakan pusat objek dari titik rotasi. |
| render / bake / composite | render / bake atau prahitung ke data / komposisi; bake bukan panggang secara literal. |
| constraint / dimension / tolerance | kendala atau constraint / dimensi / toleransi; pertahankan arti teknis. |
| assembly / part / sketch | rakitan / komponen / sketsa; assembly di CAD bukan bahasa assembly. |

Pertahankan koordinat, satuan, sumbu X/Y/Z, matriks, konvensi tangan, toleransi, parameter dan nama modifier resmi. `Apply scale` → `Terapkan skala` bukan `Ubah ukuran` jika tindakan sebenarnya menerapkan transformasi.

## EDA / desain elektronik

`Schematic` = skema rangkaian, `footprint` = footprint atau pola tapak komponen, `net` = net/jaringan koneksi, `trace` = jalur PCB, `via` = via penghubung lapisan. Bedakan `ground` sebagai referensi listrik dari bidang ground; `clearance` jarak bebas, `width` lebar jalur. `DRC`, `ERC`, nomor pin dan nama net adalah kontrak teknis; jangan mengganti identifier.
