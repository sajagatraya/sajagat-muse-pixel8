# SAJAGAT MUSE PIXEL8 v1.0.0

Pendamping Animator untuk membuat cerita pixel art gaya 8-bit. Ada dua panggung
asli yang bisa dipakai ulang, studio arcade dan ruang kelas, plus sprite
berpose, HUD, dialog RPG, musik chiptune, dan cue suara. Pembuatan film lokal
menggunakan Python dan FFmpeg dengan biaya tambahan US$0.

| Buka | Isinya |
|---|---|
| PASANG.md | Cek runtime, izin native untuk unduhan yang kurang, pasang di folder persisten |
| BIKIN-ANIMASI.md | Storyboard, sprite, dialog, scoring, dua rasio, mixing suara |
| contoh/kelas-portrait.mp4 | Cuplikan cerita, 12 detik, 9:16 |
| contoh/arcade-landscape.mp4 | Cuplikan arcade, 12 detik, 16:9 |
| projects/misi-60-detik.json | Sumber film tutorial sepanjang 60 detik |

Setelah membuka panduan pasang, render preview pertama dari direktori kit:

```
python3 pixel8.py projects/kelas.json hasil/kelas-preview.mp4 --scale 3
```

Untuk Muse: pilih isi cerita, tempo, komposisi, dan aksi sesuai brief Owner.
Periksa preview pada ukuran ponsel sebelum render master. Gunakan suara
natural milikmu atau rekaman berizin bila pengguna meminta narasi.
