"""1分コーディング解説 renderer: scenes -> 1080x1920 mp4 (still frames + Open JTalk "Mei" voice)."""
import json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
import pyopenjtalk

W, H = 1080, 1920
BG = (17, 20, 34)
YEL = (255, 176, 0)
GRAY = (150, 155, 170)
COL = {"red": (232, 62, 44), "blue": (58, 123, 232), "green": (38, 170, 74), "gray": (66, 72, 98), "yellow": (214, 150, 0)}
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
SR = 48000
SPEED = 1.02
PAD = 0.35


def font(path, size):
    return ImageFont.truetype(path, size, index=0)


def tw(d, text, f):
    b = d.textbbox((0, 0), text, font=f)
    return b[2] - b[0]


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur); cur = ""; continue
        if tw(d, cur + ch, f) > maxw and cur:
            # 行頭禁則
            if ch in "、。)」』!?ー":
                cur += ch; lines.append(cur); cur = ""; continue
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def fit(d, text, path, size, maxw, minsize=40):
    while size > minsize and max(tw(d, l, font(path, size)) for l in text.split("\n")) > maxw:
        size -= 2
    return font(path, size)


def box(d, cx, cy, text, color, w=None, fsize=44, pad=(44, 30), path=FB):
    f = font(path, fsize)
    lines = text.split("\n")
    lw = max(tw(d, l, f) for l in lines)
    lh = int(fsize * 1.35)
    bw = w or (lw + pad[0] * 2)
    if lw + 40 > bw:
        f = fit(d, text, path, fsize, bw - 40, 26); lh = int(f.size * 1.35)
    bh = lh * len(lines) + pad[1] * 2
    d.rounded_rectangle([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], 14, fill=color)
    y = cy - lh * len(lines) // 2
    for l in lines:
        d.text((cx - tw(d, l, f) // 2, y + (lh - f.size) // 2 - 6), l, font=f, fill=(255, 255, 255))
        y += lh
    return bh


def box_h(text, fsize=44, pad=30):
    return int(fsize * 1.35) * len(text.split("\n")) + pad * 2


def arrow_down(d, cx, y0, y1):
    d.line([cx, y0, cx, y1 - 14], fill=(230, 230, 235), width=8)
    d.polygon([(cx - 20, y1 - 22), (cx + 20, y1 - 22), (cx, y1)], fill=(230, 230, 235))


def draw_visual(d, v, cy=790):
    kind = v[0]
    if kind == "code":
        text = v[1]
        lines = text.split("\n")
        size = 40
        f = font(FM, size)
        while size > 24 and max(tw(d, l, f) for l in lines) > 900:
            size -= 2; f = font(FM, size)
        lh = int(size * 1.55)
        bw = min(980, max(tw(d, l, f) for l in lines) + 80)
        bh = lh * len(lines) + 60
        d.rounded_rectangle([W // 2 - bw // 2, cy - bh // 2, W // 2 + bw // 2, cy + bh // 2], 16, fill=(30, 34, 54), outline=(70, 76, 104), width=3)
        y = cy - bh // 2 + 30
        for l in lines:
            d.text((W // 2 - bw // 2 + 40, y), l, font=f, fill=(226, 230, 240)); y += lh
    elif kind == "list":
        color = COL[v[1]]; items = v[2]
        hs = [box_h(t) for t in items]; gap = 26
        total = sum(hs) + gap * (len(items) - 1)
        y = cy - total // 2
        for t, h in zip(items, hs):
            box(d, W // 2, y + h // 2, t, color, w=720); y += h + gap
    elif kind == "flow":
        items = v[1]
        cols = ["gray"] * (len(items) - 1) + ["blue"]
        if len(v) > 2:
            cols = v[2]
        hs = [box_h(t) for t in items]; gap = 70
        total = sum(hs) + gap * (len(items) - 1)
        y = cy - total // 2
        for i, (t, h) in enumerate(zip(items, hs)):
            box(d, W // 2, y + h // 2, t, COL[cols[i]], w=720)
            if i < len(items) - 1:
                arrow_down(d, W // 2, y + h + 8, y + h + gap - 8)
            y += h + gap
    elif kind == "vs":
        bad, good = v[1], v[2]
        mono = len(v) > 3 and v[3] == "code"
        p = FM if mono else FB
        fs = 36 if mono else 44
        h1, h2 = box_h(bad, fs), box_h(good, fs); gap = 90
        total = h1 + h2 + gap
        y = cy - total // 2
        box(d, W // 2, y + h1 // 2, bad, COL["red"], w=900, fsize=fs, path=p)
        arrow_down(d, W // 2, y + h1 + 10, y + h1 + gap - 10)
        box(d, W // 2, y + h1 + gap + h2 // 2, good, COL["green"], w=900, fsize=fs, path=p)
    elif kind == "box":
        box(d, W // 2, cy, v[2], COL[v[1]], w=820, fsize=50)
    elif kind == "big":
        f = fit(d, v[1], FB, 150, 940, 60)
        d.text((W // 2 - tw(d, v[1], f) // 2, cy - f.size // 2 - 60), v[1], font=f, fill=(255, 255, 255))
        if len(v) > 2:
            f2 = fit(d, v[2], FB, 48, 940, 30)
            d.text((W // 2 - tw(d, v[2], f2) // 2, cy + 90), v[2], font=f2, fill=GRAY)
    else:
        raise ValueError(kind)


def frame(no, headline, sub, visual, path):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    f = font(FR, 38); lab = f"1分コーディング解説 #{no}"
    d.text((W // 2 - tw(d, lab, f) // 2, 92), lab, font=f, fill=GRAY)
    f = fit(d, headline, FB, 74, 1000, 44)
    d.text((W // 2 - tw(d, headline, f) // 2, 236 - f.size // 2), headline, font=f, fill=YEL)
    draw_visual(d, visual)
    f = font(FB, 48)
    lines = wrap(d, sub, f, 880)
    lh = 70; bh = lh * len(lines) + 56
    top = 1262
    d.rounded_rectangle([60, top, W - 60, top + bh], 12, fill=(0, 0, 0))
    y = top + 28
    for l in lines:
        d.text((W // 2 - tw(d, l, f) // 2, y), l, font=f, fill=(255, 255, 255)); y += lh
    d.rectangle([0, H - 14, W, H], fill=(44, 48, 70))
    im.save(path)


def to_say(text, readings):
    s = text
    for k in sorted(readings, key=len, reverse=True):
        s = s.replace(k, readings[k])
    return s


def synth(say):
    x, sr = pyopenjtalk.tts(say, speed=SPEED)
    assert sr == SR
    return x


def build(video, readings, out_mp4):
    tmp = tempfile.mkdtemp(prefix="mk_")
    audio, durs, imgs, says = [], [], [], []
    for i, sc in enumerate(video["scenes"]):
        headline, sub, visual = sc[0], sc[1], sc[2]
        say = sc[3] if len(sc) > 3 else to_say(sub, readings)
        says.append(say)
        x = synth(say)
        x = np.concatenate([x, np.zeros(int(SR * PAD))])
        audio.append(x); durs.append(len(x) / SR)
        p = os.path.join(tmp, f"s{i:02d}.png")
        frame(video["no"], headline, sub, visual, p); imgs.append(p)
    a = np.concatenate(audio)
    rms = np.sqrt(np.mean(a[np.abs(a) > 200] ** 2))
    a = a * (32768 * 10 ** (-20.5 / 20) / rms)
    a = np.clip(a, -32000, 32000).astype(np.int16)
    wav = os.path.join(tmp, "a.wav"); wavfile.write(wav, SR, a)
    total = sum(durs)
    lst = os.path.join(tmp, "l.txt")
    with open(lst, "w") as f:
        for p, du in zip(imgs, durs):
            f.write(f"file '{p}'\nduration {du:.4f}\n")
        f.write(f"file '{imgs[-1]}'\n")
    raw = os.path.join(tmp, "raw.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-f", "lavfi", "-i", f"color=c=0xFFB000:s={W}x14:r=30",
                    "-filter_complex", f"[0:v]fps=30,format=yuv420p[b];[b][2:v]overlay=x='-w+w*t/{total:.3f}':y=H-14:shortest=1[v]",
                    "-map", "[v]", "-map", "1:a", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                    "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact", raw], check=True)
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-c", "copy", "-map_metadata", "-1", "-fflags", "+bitexact",
                    "-movflags", "+faststart", out_mp4], check=True)
    return total, says, imgs
