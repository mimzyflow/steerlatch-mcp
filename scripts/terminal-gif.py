"""Draws assets/mac-to-linux.gif: a condensed replay of the real test of 25 December 2026.

Results are the ones published in https://www.steerlatch.com/en/news/claude-code-another-computer-mac-linux/
Usage: python3 scripts/terminal-gif.py  (needs Pillow and the macOS Menlo font)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, PAD, LINE = 960, 470, 28, 29
BG, BAR, INK, DIM = (13, 17, 20), (24, 30, 34), (232, 230, 225), (139, 148, 152)
COPPER, OK, KO = (222, 146, 78), (104, 200, 132), (240, 113, 104)
F = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 17)
SMALL = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 14)
ASK = 'With SteerLatch, run my tests on the Linux server and compare with this Mac.'
# (text parts, pause in ms)
STEPS = [
    ([('  Mac     ', DIM), ('test passed', OK)], 900),
    ([('  Linux   ', DIM), ('3 files sent, same code', INK)], 900),
    ([('  Linux   ', DIM), ('test failed', KO)], 1000),
    ([("          FileNotFoundError: No such file or directory: '…/relance.txt'", KO)], 1500),
    ([('          The file is Relance.txt. This Mac ignores capitals, Linux does not.', INK)], 2300),
    ([('  Linux   ', DIM), ('1 line fixed', INK)], 900),
    ([('  Linux   ', DIM), ('test passed', OK)], 900),
    ([('  Mac     ', DIM), ('test passed again', OK)], 4200),
]


def frame(typed, shown):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 38), fill=BAR)
    for i, c in enumerate(((236, 106, 94), (244, 191, 79), (97, 197, 84))):
        d.ellipse((18 + i * 22, 13, 30 + i * 22, 25), fill=c)
    d.text((W / 2, 19), 'Claude Code + SteerLatch', font=SMALL, fill=DIM, anchor='mm')
    y = 62
    d.text((PAD, y), '>', font=F, fill=COPPER); d.text((PAD + 22, y), typed, font=F, fill=INK)
    y += LINE + 16
    for parts in shown:
        x = PAD
        for text, color in parts:
            d.text((x, y), text, font=F, fill=color); x += d.textlength(text, font=F)
        y += LINE
    d.text((PAD, H - 30), 'Condensed replay of a real test, 25 December 2026', font=SMALL, fill=DIM)
    return im


frames, times = [], []
for n in range(0, len(ASK) + 1, 4):
    frames.append(frame(ASK[:n] + '▏', [])); times.append(70)
frames.append(frame(ASK, [])); times.append(900)
for n in range(1, len(STEPS) + 1):
    frames.append(frame(ASK, [s[0] for s in STEPS[:n]])); times.append(STEPS[n - 1][1])
out = Path(__file__).resolve().parent.parent / 'assets' / 'mac-to-linux.gif'
flat = [f.quantize(colors=48, dither=Image.Dither.NONE) for f in frames]
flat[0].save(out, save_all=True, append_images=flat[1:], duration=times, loop=0, optimize=True)
frames[-1].save('/tmp/last-frame.png')
print(out, out.stat().st_size // 1024, 'KB', len(frames), 'frames', sum(times) / 1000, 's')
