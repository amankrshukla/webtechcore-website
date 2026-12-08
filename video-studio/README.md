# Kryvex Video Studio

Local pipeline for 20 to 30 second branded vertical videos (1080x1920, 30fps, H.264 + AAC).
Scenes are HTML/CSS animated on a deterministic timeline, captured frame by frame with
Playwright, and encoded with ffmpeg. No paid tools, no stock licensing.

## Make a video
1. Copy `videos/01-free-audit/` to `videos/NN-topic/` and edit `scene.html`
   (`SCENE.duration`, copy, and the `render(t)` timeline).
2. Quick check: `node render.js videos/NN-topic --preview` (1 frame per second).
3. Final: `node render.js videos/NN-topic` → `out/NN-topic.mp4` (about 2 min for 25s).

Audio: `audio/bed.m4a` (synthesized by `audio/make_bed.sh`). Drop an `audio.m4a`
(voiceover or licensed track) into a video folder to override.

## AI layer (optional)
- Canva `create-video` (AI footage + generated voice, 5 to 30s, 9:16) for live-action b-roll.
- Porter `creative.*` / `audio.*` for AI images and text-to-speech voiceover.
Composite AI clips as a background `<video>` in a scene, or as a separate shot in ffmpeg.

## Content rules
Same as the site: no invented stats, results or testimonials; every on-screen claim
must trace to a real source (cite it in the scene's header comment); no sentence dashes.

`out/` is gitignored. Do not merge rendered videos to `main` (it deploys to GitHub Pages).
