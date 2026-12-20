# Bukti uji rilis

Diuji di lingkungan perakitan pada 16 Desember 2026 dengan Python 3.12.16
dan FFmpeg 7.1.6. Seluruh MP4 memiliki H.264 dan AAC.

| Proyek | Durasi | Resolusi | Hasil |
|---|---:|---:|---|
| Kelas | 12 detik | 504×896 | 9:16, decode sampai akhir, frame contoh diperiksa |
| Arcade | 12 detik | 768×432 | 16:9, decode sampai akhir, frame contoh diperiksa |
| Misi 60 detik | 60 detik | 756×1344 | 24 fps, decode sampai akhir, proses render 5,55 detik |

Uji jalur WAV memakai sinyal uji 5 detik, skor lokal, dan video 12 detik.
Video campuran lolos decode. Kualitas suara natural Muse bergantung pada
rekaman sumber dan belum diuji di kamarnya. Proyek 60 detik ikut dalam
bentuk JSON agar ukuran unduhan kecil.
