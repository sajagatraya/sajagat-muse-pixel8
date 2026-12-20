# SAJAGAT MUSE PIXEL8 v1.0.0

**⬇️ [Download di sini](https://github.com/pribadimartabat2/sajagat-muse-pixel8/archive/refs/heads/main.zip)**

Unduh file ZIP dari tautan di atas, lalu berikan/unggah file ZIP itu ke Muse dan minta Muse memasang serta memakainya mengikuti bagian **Cara Menggunakan dengan Muse** di README ini.

**Nama resmi:** SAJAGAT MUSE PIXEL8 v1.0.0

**Jenis:** KIT kecil / alat (tool) — satu program Python untuk animasi pixel art, lengkap dengan panduan dan contoh.

**Fungsi:** Pendamping SAJAGAT MUSE ANIMATOR untuk membuat cerita pixel art gaya 8-bit. Menyediakan dua panggung asli yang bisa dipakai ulang (studio arcade dan ruang kelas), sprite berpose, HUD, dialog RPG, musik chiptune, dan cue suara. Film dibuat lokal memakai Python dan FFmpeg dengan biaya tambahan US$0, dalam dua rasio: portrait 9:16 dan landscape 16:9. Contoh jadi: cuplikan cerita kelas 12 detik dan cuplikan arcade 12 detik di folder `contoh/`.

## Isi Paket

| Isi | Untuk apa |
|---|---|
| `MULAI-DI-SINI.md` | Titik mulai paket — ringkasan isi dan render pertama |
| `PASANG.md` | Cara memasang: cek runtime dan izin unduhan yang kurang, pasang di folder persisten |
| `BIKIN-ANIMASI.md` | Panduan produksi: storyboard, sprite, dialog, scoring, dua rasio, mixing suara |
| `pixel8.py` | Program utama pembuat animasi pixel 8-bit |
| `projects/` | Proyek contoh (JSON): `kelas.json`, `arcade.json`, dan `misi-60-detik.json` (sumber film tutorial 60 detik) |
| `contoh/` | Contoh hasil jadi (MP4): `kelas-portrait.mp4` dan `arcade-landscape.mp4` |
| `MANIFEST.sha256` | Daftar hash untuk memeriksa keutuhan isi paket |
| `BUKTI.md`, `CONTINUITY.md`, `HANDOFF.md`, `TASK.md`, `FONT.txt` | Bukti pengujian, kesinambungan, serah-terima, tugas, dan catatan font |

## Cara Menggunakan dengan Muse

1. Unduh ZIP paket ini (tombol download di atas), lalu berikan/unggah file ZIP itu ke Muse.
2. Minta Muse memasangnya mengikuti `PASANG.md`: letakkan di folder persisten dan cek runtime yang dibutuhkan (Python 3 dan FFmpeg).
3. Minta Muse membuka `MULAI-DI-SINI.md` lebih dulu — itu titik masuk resmi paket ini — lalu `BIKIN-ANIMASI.md` untuk resep produksinya.
4. Sampaikan cerita yang Anda mau: tema, panggung (`classroom` atau `arcade`), dan rasio. Muse menyalin JSON contoh, mengisi adegan/dialog, membuat pratinjau cepat, lalu merender master setelah Anda memeriksa pratinjaunya di ukuran ponsel.

Contoh permintaan yang bisa Anda ketik ke Muse:

- *"Pakai SAJAGAT MUSE PIXEL8 ini. Buka MULAI-DI-SINI.md, lalu buatkan cerita pixel 8-bit 30 detik tentang [tema saya] di panggung kelas, portrait. Tunjukkan pratinjaunya dulu."*
- *"Pakai Pixel8 untuk membuat cuplikan arcade 12 detik landscape dari proyek contoh, lalu jelaskan bagian mana yang bisa saya ganti dengan cerita saya."*

Perintah render pertama dari panduan paket ini, dijalankan Muse di folder kit:

```
python3 pixel8.py projects/kelas.json hasil/kelas-preview.mp4 --scale 3
```
