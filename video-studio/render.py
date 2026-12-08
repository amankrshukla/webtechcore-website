"""Kryvex Video Studio renderer (Python). Used in the Composio workbench.

Usage: python3 render.py <video_dir> <out.mp4> [--preview]
Needs: pip install playwright imageio-ffmpeg && python3 -m playwright install chromium
"""
import os, shutil, subprocess, sys
from playwright.sync_api import sync_playwright
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = os.path.dirname(os.path.abspath(__file__))

BED_EXPR = ("0.06*sin(2*PI*174.61*t)+0.05*sin(2*PI*220*t)+0.05*sin(2*PI*261.63*t)+0.04*sin(2*PI*329.63*t)"
            "+0.05*sin(2*PI*87.31*t)*(0.6+0.4*sin(2*PI*0.8333*t))"
            "+0.035*sin(2*PI*523.25*t)*exp(-6*mod(t,0.6))*not(eq(mod(floor(t/0.6),4),3))")


def bed(path):
    if not os.path.exists(path):
        subprocess.run([FF, "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"aevalsrc='{BED_EXPR}':s=44100:d=31",
                        "-af", "lowpass=f=2400,aecho=0.8:0.7:300:0.25,afade=t=in:d=1.2,volume=1.6",
                        "-c:a", "aac", "-b:a", "160k", path], check=True)
    return path


def render(vdir, out, preview=False):
    vdir = os.path.abspath(vdir)
    frames = out + "-frames"
    shutil.rmtree(frames, ignore_errors=True)
    os.makedirs(frames)
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--disable-dev-shm-usage"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        pg.goto("file://" + os.path.join(vdir, "scene.html"))
        pg.evaluate("document.fonts.ready.then(()=>1)")
        pg.wait_for_timeout(500)
        dur, fps = pg.evaluate("[SCENE.duration, SCENE.fps]")
        total = round(dur * fps)
        for f in range(0, total, fps if preview else 1):
            pg.evaluate(f"__seek({f / fps})")
            pg.screenshot(path=f"{frames}/f{f:05d}.jpg", type="jpeg", quality=92)
            if f % (fps * 5) == 0:
                print(f"{f / fps:.0f}s/{dur}s", flush=True)
        b.close()
    if preview:
        return frames
    audio = os.path.join(vdir, "audio.m4a")
    if not os.path.exists(audio):
        audio = bed(os.path.join(os.path.dirname(out), "bed.m4a"))
    subprocess.run([FF, "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{frames}/f%05d.jpg",
                    "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", str(fps),
                    "-c:a", "aac", "-b:a", "160k", "-af", f"afade=t=out:st={dur - 1.5}:d=1.5",
                    "-t", str(dur), out], check=True)
    shutil.rmtree(frames, ignore_errors=True)
    print("wrote", out, os.path.getsize(out), "bytes", flush=True)
    return out


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], "--preview" in sys.argv)
