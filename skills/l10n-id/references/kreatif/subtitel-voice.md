# Subtitel (takarir), caption, voice-over dan TTS

Bedakan lokalisasi antarmuka editor dari penerjemahan isi media. Istilah UI dapat memakai `subtitel` atau `takarir` sesuai konvensi produk.

- Pertahankan karakter, hubungan, tingkat formalitas, maksud dialog, fakta, humor, penanda budaya, dan informasi plot. Gunakan ragam lisan yang alami jika cocok; jangan otomatis mengganti `aku/kamu` dengan `Anda`. Ikuti panduan nama dan lore proyek.
- Untuk SRT/VTT/ASS, pertahankan timecode, cue ID, tag, style, speaker, dan markup yang digunakan. Ubah waktu hanya jika tugas meliputi spotting/retiming. Pecah baris di batas frasa alami; hindari memisahkan nama, kata depan dengan objek, dan negasi dengan predikat. Periksa durasi, kecepatan baca, overlap dan kesesuaian suara.
- Untuk caption aksesibel/SDH, bedakan dialog dan deskripsi bunyi, mis. `[musik berhenti]`, `[pintu terbanting]` bila sumber atau tugas memuatnya. Jangan mengarang bunyi dari teks saja. Ikuti format speaker dan tag yang ditetapkan.
- Batas Netflix untuk subtitel Indonesia adalah contoh spesifikasi platform (mis. 42 karakter per baris, kecepatan baca bergantung jenis konten). Jangan menerapkannya otomatis pada semua subtitle; periksa spesifikasi target, termasuk perbedaan SDH dan subtitel biasa.
- Voice-over: tulis agar enak diucapkan, sesuaikan tempo dengan visual, dan pertahankan terminologi yang terlihat di UI. Akronim, singkatan, nama produk dan angka perlu pelafalan sesuai audiens; URL atau simbol dibaca bila fungsional. Pelafalan baku Inggris dapat diadaptasi jika bentuk Indonesia sudah lazim. Jangan mengganti bentuk tulisan UI hanya demi TTS; gunakan pronunciation/SSML yang didukung.
- Uji melalui bacaan/preview audio bila tersedia. Jangan menambahkan informasi atau menghilangkan instruksi penting demi sinkronisasi. Jika terjemahan terlalu panjang, ringkas struktur sebelum isi.
