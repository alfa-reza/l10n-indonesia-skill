# Foto, gambar raster, vektor dan ilustrasi

Pilihan di bawah merupakan usulan berdasarkan konsep, bukan padanan wajib. Ikuti definisi dan termbase proyek.

| Sumber | Padanan atau pertimbangan |
| --- | --- |
| image / picture / photo / canvas | gambar / gambar / foto / kanvas; kanvas bukan selalu gambar final. |
| layer / mask / layer mask / clipping mask | lapisan atau layer / masker atau mask / masker lapisan / clipping mask atau masker pemotong; konsep berbeda. |
| opacity / transparency / alpha | opasitas / transparansi / alfa; 100% opasitas bukan 100% transparansi. |
| blend mode / fill / stroke | mode baur atau blending / isian / goresan atau garis tepi; stroke kuas beda dari garis vektor. |
| crop / resize / resample / scale | pangkas / ubah ukuran / resampling atau sampel ulang / skalakan; crop bukan resize, resample dapat mengubah piksel. |
| rotate / flip / mirror | putar / balik / cerminkan; bedakan horizontal dan vertikal. |
| selection / deselect / invert selection | seleksi atau pilihan / batalkan pilihan / balik seleksi; invert warna bukan invert seleksi. |
| brush / hardness / flow / pressure | kuas / kekerasan / aliran / tekanan; flow tidak selalu opasitas. |
| eraser / clone / heal | penghapus / klon / healing atau perbaiki; alat retouch berbeda. |
| feather / edge / anti-aliasing | perhalus tepi atau feather / tepi / antialiasing; bukan bulu secara literal. |
| hue / saturation / lightness / luminance | rona / saturasi / kecerahan HSL / luminans; jangan samakan semua dengan brightness. |
| exposure / contrast / highlights / shadows | pencahayaan atau eksposur / kontras / area terang / bayangan; exposure bukan resolusi. |
| levels / curves / white balance | level atau tingkat / kurva / keseimbangan putih; istilah fitur mengikuti proyek. |
| sharpen / blur / denoise | pertajam / buramkan / kurangi derau; sharpen bukan tingkatkan resolusi. |
| vector path / node / anchor point | jalur vektor / node atau simpul / titik jangkar; path ini bukan jalur file. |
| rasterize / flatten / merge layers | rasterisasi / ratakan gambar / gabungkan lapisan; cek apakah lapisan asli hilang. |
| DPI / PPI / pixel / color profile | DPI / PPI / piksel / profil warna; DPI dan PPI berbeda. |

Contoh: `Invert layer mask` → `Balik masker lapisan`; `Merge visible layers` → `Gabungkan lapisan yang terlihat` (bukan semua lapisan). Jaga profil ICC, RGB/CMYK, nilai kanal, kedalaman warna dan metadata; jangan ubah spesifikasi atau hilangkan informasi efek destruktif.
