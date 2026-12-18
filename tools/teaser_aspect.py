"""Check (and with --fix, pad) publication teasers to a width/height ratio in [MIN, MAX].

Usage: python tools/teaser_aspect.py [--fix]
Images outside the range get white padding, centered, up to the nearest bound.
Videos are only reported; re-encode them by hand (ffmpeg pad) if they fail.
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

MIN, MAX = 1.6, 4.0
ROOT = Path(__file__).resolve().parent.parent


def size(p):
    if p.suffix == '.mp4':
        out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                              'stream=width,height', '-of', 'json', str(p)], capture_output=True, text=True).stdout
        s = json.loads(out)['streams'][0]
        return s['width'], s['height']
    return Image.open(p).size


def target(w, h):
    r = w / h
    if r > MAX + 0.01:
        return w, math.ceil(w / MAX)
    if r < MIN - 0.01:
        return math.ceil(h * MIN), h
    return None


def pad(p, tw, th):
    im = Image.open(p)
    x, y = (tw - im.width) // 2, (th - im.height) // 2
    if p.suffix == '.gif':  # ffmpeg keeps the file size; re-saving frames with PIL triples it
        tmp = p.with_name(p.stem + '.pad.gif')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(p), '-filter_complex',
                        f'pad={tw}:{th}:{x}:{y}:white,split[a][b];[a]palettegen=stats_mode=diff[q];'
                        '[b][q]paletteuse=dither=none:diff_mode=rectangle', '-loop', '0', str(tmp)], check=True)
        im.close()
        tmp.replace(p)
        return
    canvas = Image.new('RGB', (tw, th), 'white')
    src = im.convert('RGBA')
    canvas.paste(src, (x, y), src)
    canvas.save(p, quality=92) if p.suffix in ('.jpg', '.jpeg') else canvas.save(p, optimize=True)


def main():
    fix = '--fix' in sys.argv
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    bad = 0
    for rel in sorted(set(re.findall(r'research/teaser/[^"\']+', html))):
        p = ROOT / rel
        w, h = size(p)
        t = target(w, h)
        mark = 'ok' if t is None else f'OUT -> {t[0]}x{t[1]}'
        print(f'{rel:45s} {w}x{h} {w / h:.2f} {mark}')
        if t is None:
            continue
        if fix and p.suffix != '.mp4':
            pad(p, *t)
        else:
            bad += 1
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
