"""Shared helpers for building the Reset Challenge video ads.

Everything is laid out per format (9x16, 4x5, 1x1), not cropped from one master.
Brand values come from Team/CMO/In Progress/Brand System/core/tokens.css:
  Midnight Grey #1F1F1F, Fire Red #FC4850, White. Display font: Work Sans Bold.
"""
import glob, os, subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", ".."))
RAW = r"G:\Shared drives\WeStretch\Marketing\Assets\Video Assets\Raw Videos"
FFMPEG = glob.glob(os.path.expandvars(
    r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\ffmpeg-*\bin\ffmpeg.exe"))[0]
FONT = os.path.join(REPO, "Team", "CMO", "In Progress", "28 Day Challenge",
                    "Static Ads", "Fonts", "WorkSans-Variable.ttf")
LOGO = os.path.join(REPO, "Team", "CMO", "In Progress", "App Store Specialist",
                    "App Store Image Creation", "Knowledge files",
                    "02_WeStretch_Logo_Do_Not_Modify.png")

MIDNIGHT = (31, 31, 31)
RED = (252, 72, 80)
WHITE = (255, 255, 255)

FORMATS = {"9x16": (1080, 1920), "4x5": (1080, 1350), "1x1": (1080, 1080)}
FPS = 30


def font(size):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name("Bold")
    return f


def run(args):
    subprocess.run([FFMPEG, "-v", "error", "-y"] + [str(a) for a in args], check=True)


def cut_segment(src, start, dur, W, H, out, crop_y=None, zoom=1.0, box=None):
    """Cut a portrait source to a W x H clip.

    The source is 1080x1920 portrait. `box` = (w, h) fits the picture into a
    smaller window (used when text sits on a solid band); `crop_y` picks which
    slice of the source is kept (0 = top, 1 = bottom, fraction of spare height).
    """
    bw, bh = box if box else (W, H)
    # scale source to cover the box, then crop
    vf = (f"scale={int(bw*zoom)}:-2:flags=lanczos,"
          f"crop={bw}:{bh}:(iw-{bw})/2:(ih-{bh})*{1.0 if crop_y is None else crop_y},"
          f"fps={FPS},setsar=1")
    if box:
        vf += f",pad={W}:{H}:0:{H-bh}:color=0x1F1F1F"
    run(["-ss", start, "-t", dur, "-i", src, "-an", "-vf", vf,
         "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", out])


def scrim(W, H, height, strength=0.80):
    """Top-down Midnight Grey gradient so white type reads on any footage."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = img.load()
    for y in range(min(height, H)):
        t = 1 - y / height
        a = int(255 * strength * (t ** 1.6))
        for x in range(W):
            px[x, y] = MIDNIGHT + (a,)
    return img


def draw_block(d, lines, f, x, y, fill, spacing=1.10):
    """Draw lines left-aligned; returns the y just below the block."""
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * spacing)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def pill(d, text, f, x, y, pad_x, pad_y, fill=RED, color=WHITE):
    """Rounded Fire Red label with white text (10% corner radius per brand). Returns bottom y."""
    w = d.textlength(text, font=f)
    asc, dsc = f.getmetrics()
    h = asc + dsc + 2 * pad_y
    d.rounded_rectangle((x, y, x + w + 2 * pad_x, y + h), radius=int(h * 0.10) + 6, fill=fill)
    d.text((x + pad_x, y + pad_y), text, font=f, fill=color)
    return y + h


def end_slate(W, H, title_lines, sub, out_png, logo=True):
    """Simple end slate: logo, big title (deliberate line breaks), one supporting line. Centred."""
    img = Image.new("RGB", (W, H), MIDNIGHT)
    d = ImageDraw.Draw(img)
    big = font(int(W * 0.105))
    small = font(int(W * 0.062))
    lh_big = sum(big.getmetrics())
    lh_small = sum(small.getmetrics())

    def centered(text, f, y, fill):
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)

    top_safe, bot_safe = (250, 350) if H == 1920 else (int(H * .08), int(H * .08))
    lg = Image.open(LOGO).convert("RGBA")
    lg = lg.crop(lg.getbbox())
    lw = int(W * 0.46)
    lgh = int(lg.height * lw / lg.width)
    lg = lg.resize((lw, lgh), Image.LANCZOS)
    gap1, gap2 = int(W * 0.07), int(W * 0.035)
    stack = (lgh + gap1 if logo else 0) + lh_big * len(title_lines) + gap2 + lh_small
    y = top_safe + ((H - top_safe - bot_safe) - stack) // 2
    if logo:
        img.paste(lg, ((W - lw) // 2, y), lg)
        y += lgh + gap1
    for ln in title_lines:
        centered(ln, big, y, WHITE)
        y += lh_big
    centered(sub, small, y + gap2, RED)
    img.save(out_png)


def still_from_video(video, t, out_png):
    run(["-ss", t, "-i", video, "-frames:v", "1", out_png])
