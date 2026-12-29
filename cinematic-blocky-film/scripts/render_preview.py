"""Encode rendered PNG frames to MP4 + contact sheet (ffmpeg).
Usage: python3 render_preview.py --frames DIR --out preview.mp4 [--fps 30]
Windows PC: use RENDER-PREVIEW.bat template in templates/ instead.
"""
import argparse, glob, os, subprocess, sys
p = argparse.ArgumentParser(); p.add_argument("--frames", required=True)
p.add_argument("--out", required=True); p.add_argument("--fps", type=int, default=30)
a = p.parse_args()
pngs = sorted(glob.glob(os.path.join(a.frames, "frame_*.png")))
assert pngs, f"no frames in {a.frames}"
subprocess.run(["ffmpeg","-y","-framerate",str(a.fps),"-i",
                os.path.join(a.frames,"frame_%04d.png"),
                "-c:v","libx264","-pix_fmt","yuv420p","-crf","19",a.out],
               check=True, capture_output=True)
sheet = os.path.splitext(a.out)[0] + "-contact.jpg"
step = max(1, len(pngs)//6)
sel = pngs[::step][:6]
subprocess.run(["ffmpeg","-y"] + sum([["-i",s] for s in sel],[]) +
               ["-filter_complex",f"hstack=inputs={len(sel)}",sheet],
               check=True, capture_output=True)
print("PREVIEW_OK", a.out, len(pngs), "frames", sheet)
