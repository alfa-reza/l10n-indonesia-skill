# Aksesibilitas, pembaca layar dan input alternatif

- Label aksesibel menyatakan fungsi dan objek, bukan bentuk ikon (`Close` → `Tutup`, ikon `X` pada daftar bisa berarti `Hapus …`). Jangan mengarang deskripsi visual yang tidak tersedia.
- Bedakan name, role, state, value, dan description; peran kontrol yang dibacakan platform tidak perlu diulang di namanya.
- Jangan menukar gestur screen reader dengan gestur biasa.
- Dekorasi dapat memakai `alt=""` sesuai kontrak; jangan mengisi semua `alt` secara otomatis. Pertahankan caption suara/identitas pembicara.
- Perhatikan pelafalan pembaca layar/TTS bahasa Indonesia: hindari singkatan ambigu tanpa konteks, pemisahan huruf bergaya (`S E L E S A I`), atau simbol yang dibaca harfiah (`/`, `&`) bila mengganggu pemahaman; tulis label alami dan biarkan pengucapan teknis ditangani platform/SSML.
