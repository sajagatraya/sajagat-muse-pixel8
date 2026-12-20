"""Render pixel art on an integer grid and encode locally with FFmpeg."""
import argparse
import json
import math
import os
from pathlib import Path
import random
import shutil
import struct
import subprocess
import tempfile
import wave

ROOT = Path(__file__).resolve().parent
FONT = dict((key, rows) for key, *rows in
            (line.split() for line in (ROOT / "FONT.txt").read_text().splitlines()))
PALETTE = (
    '14112c','28204a','443369','685689','252441','355579','427d89','72bca1',
    'f5c461','e7894e','94524c','56343a','f5e0aa','fff1d1','c3b1ce','f56f74',
    'd84671','a0d4fa','55413c','ab7956','284e45','50466a','98a88d','36314a',
)
COLORS = tuple(bytes.fromhex(color) for color in PALETTE)
POSES = ('idle', 'talk', 'cheer', 'run')


class Canvas:
    def __init__(self, width, height, color):
        self.width, self.height = width, height
        self.pixels = bytearray(COLORS[color] * width * height)

    def rect(self, x, y, width, height, color):
        left, top = max(0, x), max(0, y)
        right, bottom = min(self.width, x + width), min(self.height, y + height)
        if right <= left or bottom <= top:
            return
        row = COLORS[color] * (right - left)
        for dy in range(top, bottom):
            offset = (dy * self.width + left) * 3
            self.pixels[offset:offset + len(row)] = row

    def label(self, text, x, y, color=13, scale=1):
        for letter in text.upper():
            glyph = FONT.get(letter)
            if glyph is None:
                x += scale * 3
                continue
            for dy, row in enumerate(glyph):
                for dx, dot in enumerate(row):
                    if dot == '#':
                        self.rect(x + dx * scale, y + dy * scale, scale, scale, color)
            x += (len(glyph[0]) + 1) * scale


def width_of(text, scale=1):
    return (sum(len(FONT[letter][0]) + 1 if letter in FONT else 3
                for letter in text.upper()) - 1) * scale


def panel(canvas, x, y, width, height, edge, fill):
    canvas.rect(x, y, width, height, edge)
    canvas.rect(x + 1, y + 1, width - 2, height - 2, fill)


def studio(canvas, arcade, frame):
    w, h = canvas.width, canvas.height
    cx = w // 2
    floor = h * 73 // 100
    r = canvas.rect
    if arcade:
        r(0, 10, w, floor - 10, 1)
        for stripe in range(8, w, 16):
            r(stripe, 10, 1, floor - 10, 2)
        r(0, 52, w, 1, 2)
        panel(canvas, cx + 19, 20, 20, 26, 19, 0)
        r(cx + 28, 21, 1, 24, 19)
        r(cx + 20, 32, 18, 1, 19)
        r(cx + 32, 23, 4, 4, 8)
        for x, y in [(21, 28), (24, 38), (35, 36), (34, 29)]:
            r(cx + x, y, 1, 1, 17)
    else:
        r(0, 10, w, floor - 10, 22)
        r(0, floor - 5, w, 5, 18)
        r(0, floor - 15, w, 10, 20)
        board = floor * 36 // 100
        panel(canvas, cx - 31, board, 62, 24, 18, 20)
        canvas.label('PIXEL CLUB', cx - 18, board + 5, 13)
        r(cx - 17, board + 14, 23, 1, 22)
        r(cx - 13, board + 18, 14, 1, 22)
        panel(canvas, cx - 54, board + 9, 17, 25, 18, 17)
        r(cx - 47, board + 10, 1, 23, 13)
        r(cx - 53, board + 20, 15, 1, 13)
        door = floor - 44
        r(cx + 33, door, 17, 44, 18)
        panel(canvas, cx + 36, door + 4, 11, 13, 19, 23)
        r(cx + 36, door + 24, 2, 2, 8)
        r(cx - 25, board - 15, 18, 2, 13)
        r(cx + 7, board - 15, 18, 2, 13)
    r(0, floor, w, h - floor, 21 if arcade else 18)
    for y in range(floor + 8, h, 10):
        r(0, y, w, 1, 1)
        for x in range((y % 2) * 9, w, 20):
            r(x, y - 8, 1, 8, 1)
    if arcade:
        panel(canvas, cx - 35, floor - 28, 37, 25, 5, 0)
        canvas.label('PIXEL', cx - 28, floor - 22, 17)
        canvas.label('LAB', cx - 25, floor - 12, 8)
        r(cx - 20, floor - 3, 6, 3, 5)
        r(cx - 41, floor, 82, 4, 19)
        r(cx + 36, floor + 4, 3, 13, 10)
    else:
        for x in (cx - 35, cx + 7):
            r(x + 1, floor + 4, 2, 13, 23)
            r(x + 23, floor + 4, 2, 13, 23)
            panel(canvas, x, floor - 1, 27, 5, 18, 19)
    return floor


def actor(canvas, x, feet, shirt, hair, pose, frame, flip=False):
    turn = -1 if flip else 1
    phase = (frame // 2) % 4
    bounce = (0, -2, -1, 0)[phase] if pose in ('run', 'cheer') else 0
    y = feet - 23 + bounce
    r = canvas.rect
    r(x - 6, feet - 1, 13, 2, 23)
    r(x - 5, y + 1, 10, 9, 11)
    r(x - 4, y, 8, 11, hair)
    r(x - 3, y + 4, 8, 7, 12)
    r(x + 3 * turn, y + 6, 1, 2, 0)
    if frame % 29 not in (0, 1):
        r(x - turn, y + 6, 1, 2, 0)
    r(x + turn, y + 9, 2, 2 if pose == 'talk' and phase % 2 else 1, 10)
    r(x - 5, y + 11, 10, 7, shirt)
    r(x - 4, y + 17, 8, 3, 5)
    gesture = (-4 if pose == 'cheer' else phase - 2 if pose == 'run' else 0)
    for side in (-1, 1):
        r(x + side * 6 - 1, y + 12 + gesture * side, 3, 4, shirt)
        r(x + side * 6 - 1, y + 15 + gesture * side, 3, 2, 12)
    stride = (-3, 0, 3, 0)[phase] if pose == 'run' else 0
    for side in (-1, 1):
        leg = x + side * (3 + stride) - 1
        r(leg, y + 19, 3, 3, 5)
        r(leg, y + 22, 4, 2, 13)


def frame_of(canvas, scene, frame, level):
    w, h = canvas.width, canvas.height
    cx = w // 2
    seconds = frame / 12
    arcade = scene['style'] == 'arcade'
    floor = studio(canvas, arcade, frame)
    pose = scene.get('pose', 'idle')
    offset = int(min(28, seconds * 9)) if pose == 'run' else 0
    if arcade:
        actor(canvas, cx + 14 + offset, floor + 11, 7, 18, pose, frame)
    else:
        actor(canvas, cx - 21 + offset, floor + 5, 8, 18, pose, frame)
        actor(canvas, cx + 18 + offset // 2, floor + 5, 15, 0, pose, frame + 4, True)
    canvas.rect(0, 0, w, 10, 0)
    canvas.label('SCORE' if arcade else 'STUDIO', 3, 2, 13)
    info = f"{level * 100 + min(99, frame):04}" if arcade else 'PIXEL 8'
    canvas.label(info, w - width_of(info) - 3, 2, 8)
    cue = scene.get('cue', 'none')
    if cue == 'bell' and frame < 30:
        x = cx + (-1 if frame % 4 < 2 else 1)
        y = max(13, floor * 36 // 100 - 18)
        panel(canvas, x - 5, y, 11, 8, 10, 15)
        canvas.rect(x - 2, y + 8, 5, 2, 8)
        for side in (-1, 1):
            canvas.rect(x + side * (8 + frame % 3), y + 2, 1, 5, 13)
    if cue == 'clear' and frame > 5:
        for index in range(22):
            x = (index * 41 + frame * (index % 3 + 1)) % w
            y = (index * 17 + frame * (index % 2 + 1)) % (h - 19)
            canvas.rect(x, y + 10, 2, 2, (8, 16, 17, 7)[index % 4])
    title = scene['title']
    if frame >= 2:
        scale = 2 if frame >= 5 and width_of(title, 2) <= w - 10 else 1
        x = (w - width_of(title, scale)) // 2
        y = max(21, floor - 35)
        canvas.label(title, x + 1, y + 2, 0, scale)
        canvas.label(title, x, y, 8 if arcade else 13, scale)
    lines = scene.get('dialogue', [])
    if lines:
        y = h - 22
        panel(canvas, 3, y, w - 6, 19, 17, 0)
        remaining = max(0, int(seconds * 17))
        for line in lines:
            canvas.label(line[:remaining], 7, y + 3, 13)
            remaining -= min(remaining, len(line))
            y += 7
    return canvas.pixels


def tempo_audio(path, scenes):
    rate = 22050
    rng = random.Random(19)
    with wave.open(str(path), 'wb') as output:
        output.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
        for scene in scenes:
            pcm = bytearray()
            bpm = scene.get('bpm', 120)
            cue = scene.get('cue')
            for i in range(round(rate * scene['seconds'])):
                t = i / rate
                step = int(t * bpm / 60 * 2)
                phase = t - step * 30 / bpm
                note = (220, 261.63, 329.63, 392, 293.66, 349.23, 440, 329.63)[step % 8]
                lead = (1 if t * note % 1 < .29 else -1) * math.exp(-12 * phase)
                kick = math.sin(2 * math.pi * 57 * phase) * math.exp(-24 * phase)
                hat = rng.uniform(-1, 1) * math.exp(-90 * phase)
                sfx = 0.0
                if cue in ('bell', 'clear') and t < .65:
                    pitch = (620 if cue == 'bell' else (523, 659, 784, 1047)[min(3, int(t * 8))])
                    sfx = math.sin(t * math.tau * pitch) * math.exp(-6 * t)
                amp = (.075 * lead + .15 * kick * (step % 2 == 0) + .045 * hat + .22 * sfx)
                end = scene['seconds'] - t
                pcm.extend(struct.pack('<h', int(32767 * amp * min(1, end * 25, t * 120))))
            output.writeframesraw(pcm)


def load_project(path, width):
    data = json.loads(path.read_text(encoding='utf-8'))
    scenes = data['scenes']
    if not isinstance(scenes, list) or not 1 <= len(scenes) <= 40:
        raise ValueError('Proyek harus berisi 1–40 adegan.')
    for scene in scenes:
        seconds = scene['seconds']
        if type(seconds) is not int or not 2 <= seconds <= 20:
            raise ValueError('Durasi setiap adegan harus bilangan bulat 2–20 detik.')
        if scene['style'] not in ('arcade', 'classroom') or scene.get('pose', 'idle') not in POSES:
            raise ValueError('Gaya atau pose belum tersedia.')
        if scene.get('cue', 'none') not in ('none', 'bell', 'clear'):
            raise ValueError('Cue harus none, bell, atau clear.')
        if type(scene.get('bpm', 120)) is not int or not 60 <= scene.get('bpm', 120) <= 180:
            raise ValueError('BPM harus bilangan bulat 60–180.')
        lines = scene.get('dialogue', [])
        if not isinstance(lines, list) or len(lines) > 2:
            raise ValueError('Dialog maksimum dua baris per adegan.')
        for line in [scene['title'], *lines]:
            if (not isinstance(line, str) or not line.strip()
                    or any(c not in FONT and c != ' ' for c in line.upper())
                    or width_of(line) > width - 15):
                raise ValueError(f'Teks terlalu panjang atau karakter belum ada di FONT.txt: {line!r}')
    return scenes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--ratio', choices=('portrait', 'landscape'), default='portrait')
    parser.add_argument('--scale', type=int, choices=(3, 4, 6, 9), default=6)
    parser.add_argument('--voice', type=Path, help='WAV natural lokal, mulai di detik 0')
    parser.add_argument('--ffmpeg', default='ffmpeg', help='Path FFmpeg yang disetujui')
    args = parser.parse_args()
    if args.output.suffix.lower() != '.mp4' or args.output.exists():
        parser.error('Pilih nama MP4 baru.')
    if args.voice and (args.voice.suffix.lower() != '.wav' or not args.voice.is_file()):
        parser.error('Pilih satu WAV narasi lokal yang sudah ada.')
    binary = shutil.which(args.ffmpeg)
    if binary is None:
        parser.error('FFmpeg belum ditemukan. Ikuti PASANG.md.')
    width, height = (126, 224) if args.ratio == 'portrait' else (192, 108)
    try:
        scenes = load_project(args.project, width)
    except (OSError, TypeError, KeyError, ValueError) as exc:
        parser.error(str(exc))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.pixel8-', dir=args.output.parent) as temp:
        mix = Path(temp) / 'score.wav'
        output = Path(temp) / 'video.mp4'
        tempo_audio(mix, scenes)
        command = [
            binary, '-nostdin', '-loglevel', 'error', '-filter_threads', '1',
            '-filter_complex_threads', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
            '-s', f'{width}x{height}', '-r', '12', '-i', 'pipe:0',
            '-protocol_whitelist', 'file', '-f', 'wav', '-i', str(mix),
        ]
        if args.voice:
            command += [
                '-protocol_whitelist', 'file', '-f', 'wav', '-i', str(args.voice.resolve()),
                '-filter_complex', '[1:a]volume=0.22[m];[2:a]volume=0.85[v];'
                '[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]',
                '-map', '0:v', '-map', '[a]',
            ]
        else:
            command += ['-map', '0:v', '-map', '1:a']
        command += [
            '-vf', f'scale={width * args.scale}:{height * args.scale}:flags=neighbor,'
            'setsar=1,fps=24', '-c:v', 'libx264', '-preset', 'veryfast',
            '-threads', '2', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
            '-b:a', '96k', '-movflags', '+faststart', str(output),
        ]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            try:
                for level, scene in enumerate(scenes, start=1):
                    for frame in range(12 * scene['seconds']):
                        encoder.stdin.write(frame_of(Canvas(width, height, 0), scene, frame, level))
            except BrokenPipeError:
                pass
            finally:
                encoder.stdin.close()
            if encoder.wait() != 0:
                raise SystemExit('FFmpeg gagal. Cek encoder libx264 dan AAC.')
        os.link(output, args.output)
    print(args.output)


if __name__ == '__main__':
    main()
