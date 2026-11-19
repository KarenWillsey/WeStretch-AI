"""Ad 2: Somehow you slept wrong again. B-roll + text, ~11 s.

    python build_ad2.py 9x16|4x5|1x1 [version]

Copy is approved wording from references/Ad Specs.md. All text is on screen for
the whole main section (no sentence-by-sentence reveal), then a 3 s end slate.
"""
import os, sys
from PIL import Image, ImageDraw
from wsad import *

fmt = sys.argv[1]
ver = sys.argv[2] if len(sys.argv) > 2 else "v01"
W, H = FORMATS[fmt]

K = os.path.join(RAW, "Karen")
SEGS = [  # (file, start, dur, crop_y): crop_y 1.0 = keep bottom of the tall frame
    (os.path.join(K, "IMG_1036.MOV"), 1.8, 2.6),    # lying leg stretch (hips); low in frame
    (os.path.join(K, "IMG_0021.MOV"), 18.0, 2.9),   # down-dog to child's pose, outdoors
    (os.path.join(K, "IMG_1036.MOV"), 98.8, 3.0),   # child's pose into cat (back)
]
MAIN = sum(s[2] for s in SEGS)
END = 3.0

# Per-format layout. Sizes are tuned by eye for each canvas, not scaled.
LAYOUT = {
    "9x16": dict(x=84, y=290, big=84, mid=52, scrim=1300, crop=1.0, box=None),
    # 4:5 and 1:1: text sits on a solid Midnight Grey band, footage below it,
    # so type never lands on Karen. `crop` picks the slice of the tall frame
    # (0 = top, 1 = bottom) that holds the floor poses.
    "4x5":  dict(x=76, y=56,  big=60, mid=38, scrim=0, crop=0.867, box=(1080, 720)),
    "1x1":  dict(x=70, y=40,  big=50, mid=32, scrim=0, crop=0.81,  box=(1080, 540)),
}[fmt]

work = os.path.join(ROOT, "Source Footage", "work", f"ad2_{fmt}")
os.makedirs(work, exist_ok=True)
out_dir = os.path.join(ROOT, "Output")
os.makedirs(out_dir, exist_ok=True)

# 1. footage
parts = []
for i, (src, ss, dur) in enumerate(SEGS):
    p = os.path.join(work, f"seg{i}.mp4")
    cut_segment(src, ss, dur, W, H, p, crop_y=LAYOUT["crop"], box=LAYOUT["box"])
    parts.append(p)
lst = os.path.join(work, "list.txt")
open(lst, "w").write("".join(f"file '{p.replace(chr(92), '/')}'\n" for p in parts))
main_raw = os.path.join(work, "main_raw.mp4")
run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", main_raw])

# 2. text overlay (one static PNG for the whole main section)
if LAYOUT["box"]:
    band = H - LAYOUT["box"][1]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for yy in range(80):  # soft edge where the band meets the footage
        ImageDraw.Draw(ov).line([(0, band + yy), (W, band + yy)], fill=MIDNIGHT + (int(230 * (1 - yy / 80) ** 1.6),))
else:
    ov = scrim(W, H, LAYOUT["scrim"])
d = ImageDraw.Draw(ov)
fb, fm = font(LAYOUT["big"]), font(LAYOUT["mid"])
x, y = LAYOUT["x"], LAYOUT["y"]
y = draw_block(d, ["Your back is stiff.", "Your hips are tight.", "And somehow you", "slept wrong again."],
               fb, x, y, WHITE, 1.06)
y += int(LAYOUT["big"] * 0.45)
y = draw_block(d, ["Maybe it’s time to stop", "waiting for it to go away."],
               fm, x, y, WHITE, 1.12)
y += int(LAYOUT["mid"] * 0.55)
pill(d, "28 days. 15 minutes a day.", fm, x, y, int(LAYOUT["mid"] * 0.5), int(LAYOUT["mid"] * 0.22))
ov_png = os.path.join(work, "overlay.png")
ov.save(ov_png)

main_txt = os.path.join(work, "main_txt.mp4")
run(["-i", main_raw, "-i", ov_png, "-filter_complex", "[0:v][1:v]overlay=0:0,format=yuv420p",
     "-c:v", "libx264", "-crf", "14", "-preset", "fast", main_txt])

# 3. end slate
slate_png = os.path.join(work, "slate.png")
end_slate(W, H, ["28-Day Reset", "Challenge"], "Starts October 26th", slate_png)
slate = os.path.join(work, "slate.mp4")
run(["-loop", "1", "-framerate", FPS, "-t", END, "-i", slate_png, "-vf", f"fps={FPS},format=yuv420p",
     "-c:v", "libx264", "-crf", "14", slate])

# 4. join (silent for now; music is added in a later pass)
lst2 = os.path.join(work, "list2.txt")
open(lst2, "w").write("".join(f"file '{p.replace(chr(92), '/')}'\n" for p in (main_txt, slate)))
out = os.path.join(out_dir, f"Ad2_Slept-Wrong_{fmt}_{ver}.mp4")
run(["-f", "concat", "-safe", "0", "-i", lst2, "-c:v", "libx264", "-crf", "16", "-preset", "slow",
     "-pix_fmt", "yuv420p", "-movflags", "+faststart", out])
print(out, f"{MAIN + END:.1f}s")

# 5. check stills
for t in (0.5, 4.0, 7.5, MAIN + 1.0):
    still_from_video(out, t, os.path.join(work, f"still_{t:.1f}.png"))
