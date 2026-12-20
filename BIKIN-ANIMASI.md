# Produksi animasi 8-bit

## Dari referensi ke storyboard

- **Cerita karakter.** Video kelas menahan latar, lalu mengganti ekspresi dan
  pose saat bel muncul. Bangun antisipasi dengan jeda, tampilkan cue, buka
  dialog bertahap, lalu pindahkan karakter untuk menutup aksi.
- **Arcade.** Video arcade memakai area skor tetap, level yang naik, dan
  payoff berupa efek perayaan. Angka, kontras HUD, dan aksen pendek bisa
  menjelaskan kemajuan dengan cepat.
- Contoh kit memakai ruang dan karakter asli. Ambil teknik dari referensi
  dan buat cerita, sprite, judul, serta musik sesuai brief.

## Resep untuk Muse

1. Buat hook visual dalam dua detik. Catat aksi utama per shot dan apa
   yang berubah ketika cut berikutnya terjadi.
2. Salin JSON contoh. `style` bisa `classroom` atau `arcade`.
   `seconds` bernilai bulat 2–20 per adegan. Set `pose` ke `idle`,
   `talk`, `cheer` atau `run`. Isi `title`, maksimum dua baris
   `dialogue` dan gunakan `bpm` 60–180. Pilih `cue` `bell`, `clear`,
   atau `none`. Dialog visual muncul bertahap. Cue bunyi muncul saat shot
   dimulai. Untuk satu menit, pakai contoh delapan adegan sebagai kerangka.
3. Buat siluet terbaca. Grid portrait 126×224 dan landscape 192×108.
   Renderer menggambar 12 pose/detik, menyalin pose ke keluaran 24 fps,
   dan memperbesar dengan nearest neighbor. `--scale 3` untuk review
   cepat. `--scale 6` menghasilkan 756×1344 atau 1152×648.
   Untuk mengedit sprite bawaan, modifikasi `actor()` pada salinan
   `pixel8.py`. Pakai persegi berkoordinat bulat serta indeks warna
   `PALETTE`. Mulai dari pose diam, antisipasi, pose aksi dan pose mendarat.
   Untuk elemen gambar dari editor lain, ekspor sprite sheet PNG dengan
   ukuran sel tetap sebagai sumber untuk pekerjaan komposit berikutnya.
   Contoh renderer ini menggambar lewat kode dan memakai JSON untuk staging.
4. Pakai fungsi `studio()` untuk dekor/latar. Taruh objek dekat kamera
   lebih rendah dan batasi warna aktif per adegan. Buat penonton tahu
   fokusnya dari siluet dan kontras. Jangan memakai angka atau teks
   yang menutupi wajah pada resolusi ponsel. Ubah staging jika ekspor
   landscape dan portrait butuh ruang berbeda.
5. Beri satu bunyi saat aksi penting. Kit membuat chiptune lokal dengan
   nada pendek, kick dan hi-hat sederhana. Untuk musik eksternal, ekspor
   campuran berizin ke WAV. Cocokkan durasi, dan ganti audio MP4 lewat FFmpeg
   bila memang membutuhkan skor eksternal sebagai pengganti seluruh mix.
   Untuk narasi, susun satu WAV suara natural dari detik nol sesuai
   storyboard dan pakai `--voice suara.wav`. Kit merendahkan chiptune
   sebelum mencampurnya dengan narasi. Dialog layar tetap berasal dari JSON,
   jadi selaraskan naskah dan timing sebelum mengambil suara. Periksa izin
   gambar, musik, karakter dan suara sebelum distribusi.
6. Putar hasil, uji awal, tengah, akhir dan bandingkan dengan storyboard.
   Periksa audio pada speaker ponsel, dan simpan MP4 serta JSON sumber.
   Gunakan nama keluaran baru untuk setiap revisi.

## Contoh produksi

```
python3 pixel8.py projects/misi-60-detik.json hasil/misi-portrait.mp4 --scale 6
python3 pixel8.py projects/misi-60-detik.json hasil/misi-landscape.mp4 --ratio landscape --scale 6
python3 pixel8.py projects/misi-60-detik.json hasil/misi-narasi.mp4 --voice suara.wav
```
