# Pasang di kamar Muse

## Jalur utama

1. Gunakan kemampuan native untuk menempatkan ZIP kiriman Owner di
   `~/workspace` dan mengekstraknya ke folder baru. Kerjakan di folder
   proyek sendiri. Simpan versi lama bila sudah ada.
2. Baca `pixel8.py` sebelum menjalankan. Kit menjalankan FFmpeg lokal melalui
   argumen proses langsung. Folder hasil berisi MP4 baru, dan audio sementara
   dibersihkan setelah render. Periksa checksum dari dalam folder kit.
3. Dalam kemampuan terminal native yang sudah diizinkan, jalankan langkah
   terpisah di bawah. Spesifikasi kamar Muse mencatat Python 3.12 dan FFmpeg 8.1.2.
   Untuk kit ini perlu Python 3.9+ dan FFmpeg dengan encoder libx264 dan AAC.
   Cek versi aktual di kamar.
   
```
sha256sum -c MANIFEST.sha256
python3 --version
ffmpeg -version
ffmpeg -hide_banner -encoders
```

Cari `libx264` dan `aac` pada daftar encoder. Integritas internal memakai
SHA-256. Manifest ikut berada di ZIP, jadi cocokkan hash ZIP dari pesan
Owner bila perlu memastikan sumber rilis.

4. Jalankan preview pertama dari `MULAI-DI-SINI.md`, lalu buka hasilnya.
   Uji dialog, gerak, dan audio. Untuk memverifikasi decode seluruh file:

```
ffmpeg -v error -xerror -i hasil/kelas-preview.mp4 -f null -
```

## Bila biner memang belum tersedia

| Yang kurang | Sumber yang dicek | Pasang dengan kemampuan native |
|---|---|---|
| FFmpeg atau encoder | [Halaman resmi FFmpeg](https://ffmpeg.org/download.html) menautkan build Linux. Pilih build Linux x86_64 dari penyedia yang ditautkan dan menyertakan libx264 serta AAC. | Minta izin untuk satu arsip dengan versi dan arsitektur jelas. Cocokkan checksum/tanda tangan dari penyedianya, tinjau isi arsip, ekstrak biner yang disetujui ke folder alat pengguna di `~/workspace`. Jalankan `-version` dan `-encoders` dari path tersebut, lalu pakai `--ffmpeg /path/yang/disetujui/ffmpeg`. |
| Python 3 | [Paket Python 3 Ubuntu 24.04](https://packages.ubuntu.com/noble/python3) | Minta kemampuan native pengelola kamar menyediakan runtime sistem dari repo resmi. Lanjutkan setelah `python3 --version` berhasil. |
| Editor sprite manual, opsional | [Rilis resmi LibreSprite](https://github.com/LibreSprite/LibreSprite/releases) | Jika perlu editor dan akses desktop tersedia, minta izin untuk satu rilis Linux yang cocok. Periksa checksum atau signature bila disediakan, simpan di folder alat pengguna, buka lewat kemampuan native yang disetujui, lalu gunakan untuk membuat sprite/pose sendiri. |

Contoh permintaan izin dari Muse: “FFmpeg tersedia tetapi encoder libx264
belum ada. Boleh saya pakai unduhan native untuk build Linux x86_64 versi
yang disebutkan di tautan resmi ini, lalu verifikasi dan simpan di workspace
saya?” Sertakan URL lengkap build yang dipilih. Bila izin tertahan, gunakan
waktu untuk storyboard dan desain sprite.

Langkah pemasangan adalah cek, unduh bila diperlukan, verifikasi, ekstrak,
dan uji. Seluruh langkah bisa memakai kemampuan native. Paket tidak
menyertakan installer `.sh`, paket npm/pip, atau biner pihak ketiga.
