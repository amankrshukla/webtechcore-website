"""Kryvex Video Studio renderer (Python). Used in the Composio workbench.

Usage: python3 render.py <video_dir> <out.mp4> [--preview]
       python3 render.py <video_dir> --vo-check   (Piper voiceover timing check)
Voiceover: a scene that sets window.VO (list of [start, end, caption, spoken text?]) gets a Piper TTS voice track
(pip install piper-tts; the voice model downloads on first use). NO_VOICE=1 skips it; videos/NN/audio.m4a overrides it.
Needs: pip install playwright imageio-ffmpeg && python3 -m playwright install chromium
"""
import os, shutil, subprocess, sys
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


VOICE = os.environ.get("PIPER_VOICE", os.path.expanduser("~/tts/en_US-ryan-high.onnx"))
VOICE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/"


def voice_model():
    if not os.path.exists(VOICE):
        os.makedirs(os.path.dirname(VOICE), exist_ok=True)
        for ext in ("", ".json"):
            subprocess.run(["curl", "-sL", "-o", VOICE + ext, VOICE_URL + os.path.basename(VOICE) + ext], check=True)
    return VOICE


def wav_len(path):
    import wave
    with wave.open(path) as w:
        return w.getnframes() / w.getframerate()


def voiceover(vo, workdir, dur, check_only=False):
    """vo: list of [start, end, caption, spoken?]. One Piper clip per line, placed at its start time over a quiet bed."""
    os.makedirs(workdir, exist_ok=True)
    model = voice_model()
    clips, ok = [], True
    for i, line in enumerate(vo):
        start, end, text = line[0], line[1], (line[3] if len(line) > 3 and line[3] else line[2])
        wav = os.path.join(workdir, f"vo{i:02d}.wav")
        subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", wav, "--length-scale", "0.9"],
                       input=text.encode(), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        n = wav_len(wav)
        fits = start + n <= end + 0.25
        ok = ok and fits
        print(f"VO {i}: {start:.1f}-{end:.1f}s window {end - start:.1f}s, speech {n:.1f}s {'ok' if fits else 'TOO LONG'} | {text}", flush=True)
        clips.append((start, wav))
    if check_only:
        return ok
    music = bed(os.path.join(workdir, "bed.m4a"))
    ins, flt = ["-i", music], ["[0:a]volume=0.35[m]"]
    for i, (start, wav) in enumerate(clips):
        ins += ["-i", wav]
        ms = int(start * 1000) + 120
        flt.append(f"[{i + 1}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=1.3[v{i}]")
    flt.append("[m]" + "".join(f"[v{i}]" for i in range(len(clips))) + f"amix=inputs={len(clips) + 1}:normalize=0:duration=first,alimiter=limit=0.9[a]")
    out = os.path.join(workdir, "voice_mix.m4a")
    subprocess.run([FF, "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "[a]",
                    "-t", str(dur), "-c:a", "aac", "-b:a", "160k", out], check=True)
    return out


def render(vdir, out, preview=False):
    from playwright.sync_api import sync_playwright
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
        vo = pg.evaluate("window.VO || null")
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
    if not os.path.exists(audio) and vo and os.environ.get("NO_VOICE") != "1":
        audio = voiceover(vo, out + "-vo", dur)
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


def vo_check(vdir):
    """Speak each VO line and report whether it fits its caption window, without rendering frames."""
    import json
    vdir = os.path.abspath(vdir)
    js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          f"await p.goto('file://{vdir}/scene.html');console.log(JSON.stringify(await p.evaluate('[window.VO||null,SCENE.duration]')));await b.close()}})()")
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto("file://" + os.path.join(vdir, "scene.html"))
            vo, dur = pg.evaluate("[window.VO || null, SCENE.duration]")
            b.close()
    except ImportError:
        vo, dur = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    if not vo:
        print("no window.VO in scene")
        return False
    return voiceover(vo, "/tmp/vo-check", dur, check_only=True)


if __name__ == "__main__":
    if "--vo-check" in sys.argv:
        sys.exit(0 if vo_check(sys.argv[1]) else 1)
    render(sys.argv[1], sys.argv[2], "--preview" in sys.argv)
