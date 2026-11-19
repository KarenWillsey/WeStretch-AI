"""Make a 1-frame-per-step contact sheet for a time window of one clip.

    python peek.py <clip path> <start sec> <end sec> <out.jpg> [step=1]

Used to pick exact cut points. Frames are labeled with source seconds.
"""
import subprocess, sys, glob, os

FFMPEG = glob.glob(os.path.expandvars(
    r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\ffmpeg-*\bin\ffmpeg.exe"))[0]

clip, start, end, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
step = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
n = int((end - start) / step) + 1
cols = 8
rows = -(-n // cols)
vf = (f"fps=1/{step},scale=150:260:force_original_aspect_ratio=decrease,"
      f"pad=150:260:(ow-iw)/2:(oh-ih)/2,"
      f"drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='%{{eif\\:{start}+n*{step}\\:d}}s':"
      f"fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6:x=3:y=3,tile={cols}x{rows}")
subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", str(start), "-t", str(end - start + step),
                "-i", clip, "-vf", vf, "-frames:v", "1", "-q:v", "4", out], check=True)
print(out)
