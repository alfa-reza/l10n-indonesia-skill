# Video editor, animasi linimasa dan pemutar video

Pilihan di bawah merupakan usulan berdasarkan konsep, bukan padanan wajib. Ikuti definisi dan termbase proyek.

| Sumber | Padanan atau pertimbangan |
| --- | --- |
| timeline / track / clip / sequence | linimasa atau timeline / trek / klip / sekuens; bukan daftar lagu. |
| frame / frame rate / keyframe | frame atau bingkai / laju frame / keyframe atau bingkai kunci; frame rate bukan durasi. |
| playhead / seek / scrub | playhead atau penunjuk pemutaran / lompat ke posisi / geser untuk menelusuri; seek bukan pencarian teks. |
| trim / cut / split / crop | pangkas durasi / potong / bagi klip / pangkas area gambar; cut clipboard berbeda. |
| ripple delete / lift / extract | hapus dan rapatkan / angkat atau hapus dengan celah / ekstrak sesuai operasi; cek apakah waktu bergeser. |
| transition / dissolve / fade | transisi / dissolve atau larut silang / fade atau pudar; efek dan arah berbeda. |
| aspect ratio / resolution / scale | rasio aspek / resolusi / skala; 16:9 bukan ukuran piksel. |
| render / export / encode / transcode | render atau merender / ekspor / enkode / transkode; periksa apakah pratinjau atau keluaran final. |
| proxy / preview / source footage | proxy atau media proksi / pratinjau / rekaman sumber; proxy media bukan proxy jaringan. |
| speed / duration / reverse | kecepatan / durasi / putar balik; reverse playback bukan undo. |
| stabilize / motion tracking | stabilkan / pelacakan gerak; tracking bukan trek. |
| caption / subtitle / closed captions | keterangan atau takarir sesuai fungsi / subtitel atau takarir / takarir tertutup; bedakan dukungan aksesibilitas. |
| codec / container / bitrate | kodek / kontainer atau format wadah / laju bit; MP4 dan H.264 bukan jenis yang sama. |
| in point / out point / marker | titik masuk / titik keluar / penanda; cek konvensi editor. |

Contoh: `Trim clip to playhead` → `Pangkas klip hingga posisi playhead` jika tepat; `Crop to 16:9` → `Pangkas ke rasio 16:9`. Jaga timecode, fps, resolusi, codec, zona render, dan perbedaan penyuntingan destruktif/nondestruktif. Untuk teks subtitel aktual, gunakan referensi [subtitel-voice](subtitel-voice.md), bukan sekadar istilah UI.
