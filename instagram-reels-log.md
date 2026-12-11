# @kryvexmedia Reels: playbook + daily log

Set 2026-12-08 per owner instruction: "create 3 video everyday and make them post on my
instagram account", "keep improving the video content day by day", goal = views, reach,
followers. Fully autonomous (no approval gate), same as the existing IG image routines.

Account: `@kryvexmedia` ONLY. Composio alias `instagram_enray-signer`, ig_user_id
`28121571394151100`. Never `maun_sabad`.

## Baseline (real, pulled 2026-12-08 via INSTAGRAM_GET_USER_INFO / GET_IG_USER_MEDIA)

- 977 followers, 65 media.
- Last 14 image/carousel posts (5 to 8 Dec 2026, 3 feed posts/day from the existing
  image routines): **2 to 12 views, 2 to 6 reach each**, 0 shares, 0 saves.
- Only reel on the account (26 Sep 2026): 21 views, 9 reach, 1 share, 1 save, 5
  interactions: the best share/save result of the 25 most recent posts.
- Reading: reach of ~3 on 977 followers (~0.3%) means feed images are barely being
  distributed even to followers. Reels are the format Instagram shows to non followers,
  so they are the right lever for reach. Judge this routine against this baseline.

## Pipeline (each run)

1. Write `video-studio/videos/NN-slug/scene.html` (use `lib/brand.css` + `lib/brand.js`,
   copy structure from the latest video). 20 to 30s, 1080x1920, 30fps.
2. Local check: `cd video-studio && node render.js videos/NN-slug --preview`, montage
   the frames and look at them. Fix overlap/cut-off text before shipping.
3. Commit + push to `claude/determined-brown-tx2hrh` (never `main`: it deploys the site).
4. Composio workbench (session `firm` if still valid): `pip install playwright
   imageio-ffmpeg && python3 -m playwright install --with-deps chromium` if missing;
   download the files from
   `https://raw.githubusercontent.com/amankrshukla/webtechcore-website/<commit sha>/video-studio/...`
   (render.py, lib/*, the video folder) into `/home/user/vs`; run
   `python3 render.py videos/NN-slug out/NN-slug.mp4` in the background (nohup; one
   cell is capped at 180s; a 25s render takes a few minutes) and poll the log.
5. `upload_local_file(mp4)` -> `s3_url`. `INSTAGRAM_POST_IG_USER_MEDIA` (account
   `instagram_enray-signer`, `ig_user_id` 28121571394151100, `video_url` = s3_url,
   `media_type` REELS, `share_to_feed` true, `thumb_offset` = SCENE.cover*1000, caption).
   Then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (`max_wait_seconds` 300). Verify with
   `INSTAGRAM_GET_IG_MEDIA` (real permalink) before logging "posted".
6. Append a row below; commit + push.

## Content rules (non negotiable)

- Every factual claim traces to a real source, cited in the scene's header comment and
  on screen (`.src` line) when it is a third party fact. Kryvex claims only from
  kryvexmedia.com copy (free 48h audit, free 30 min call, no lock in contracts, free
  Lighthouse scan, monthly reporting, one team). No invented stats, clients, results,
  testimonials, follower counts or "as seen on".
- Any illustrative number (e.g. example audit scores) is labelled EXAMPLE on screen.
- No sentence dashes in on-screen copy or captions (site rule, 2026-11-11).
- No copyrighted music, memes, characters or brand logos. Music = synthesized bed
  (`render.py bed()`), so audio is always original.
- Don't repeat a topic or hook used in the last 14 days (check this log + the last 15
  posts on the account, since the image routines also post).

## Creative standards (what "better every day" means)

- Hook in the first 1.0s: a contrarian statement, a "you" problem, or a number from a
  real source. No logo intro.
- Text big enough to read on a phone at arm's length (body >= 44px, headlines >= 88px),
  inside the safe zone (top 220px, bottom 400px clear).
- One idea per video. Re-hook mid way (new scene, counter, reveal) around 8 to 12s.
- End on a CTA that also loops visually back to the opening.
- Rotate formats so each day has 3 different ones: myth vs fact, "N checks in 20s"
  tutorial, contrarian take, POV/relatable, mock UI demo (audit, SERP, ads manager),
  before/after (labelled example), quiz ("which ad converts?" + answer with source),
  glossary in 20s, checklist countdown.
- Caption: hook line, 2 to 3 short value lines, a question to drive comments, CTA
  kryvexmedia.com, 3 to 5 specific hashtags as plain `#` (never `%23`).

## Learning loop (every run, before making new videos)

Pull `views, reach, saved, shares, total_interactions, ig_reels_avg_watch_time,
reels_skip_rate` for every reel posted by this routine (INSTAGRAM_GET_IG_USER_MEDIA with
`insights.metric(...)`), plus followers_count. Record real numbers in the Performance
table. After ~2 weeks (enough reels to compare), rank by views and avg watch time vs
duration, and shift the format mix toward what is actually winning. Never claim a format
"works" without the numbers in this file to back it.

## Post log

| Date (IST) | Video | Format | Permalink | Notes |
|---|---|---|---|---|
| 2026-12-09 00:41 (posted manually on owner request, ahead of the schedule) | 01-free-audit | mock UI demo | https://www.instagram.com/reel/DgsuVnLO9cl/ | ig_media_id 18125132417318502, verified via INSTAGRAM_GET_IG_MEDIA (REELS). Late night IST slot, so compare its early numbers with caution |
| 2026-12-09 11:22 | 02-seo-myths | myth vs fact | https://www.instagram.com/reel/Dgt3vh2hULp/ | ig_media_id 18062277737569197, verified REELS |
| 2026-12-09 16:49 | 03-maps-ranking | contrarian hook + explainer | https://www.instagram.com/reel/DgudIL2hUFZ/ | ig_media_id 18007835043036017, verified REELS. Workbench render took ~6 min this run (slower sandbox), allow for it |
| 2026-12-09 21:18 | 04-web-vitals | quiz/reveal, 20s (first video with hook at frame 0) | https://www.instagram.com/reel/Dgu74a_hnri/ | ig_media_id 18122771057089902, verified REELS. Compare avg watch/skip vs 25s videos 01 to 03 |
| 2026-12-10 11:22 | 05-ad-glossary | glossary with worked math, 20s | https://www.instagram.com/reel/DgwckSIoVdB/ | ig_media_id 18045280121641939, verified REELS |
| 2026-12-10 16:48 | 06-mobile-pov | POV before/after, 20s (opening retrofitted with motion) | https://www.instagram.com/reel/DgxB3wfgvKV/ | ig_media_id 18085268402378269, verified REELS |
| 2026-12-10 21:19 | 07-stop-homepage | stop doing this, 18s, STOP slam at frame 0 | https://www.instagram.com/reel/Dgxg2TksiLY/ | ig_media_id 18117101101867870, verified VIDEO/Reel. Test: skip rate vs 04 (90.9%) |
| 2026-12-11 11:24 | 08-gmail-rules | checklist countdown, 18s | https://www.instagram.com/reel/DgzBi6wMIo4/ | ig_media_id 18116833166238325, verified VIDEO/Reel |
| 2026-12-11 16:49 | 09-google-rewrites | mock UI demo (search result), 18s | https://www.instagram.com/reel/Dgzms3vPAFK/ | ig_media_id 18112566031965008, verified VIDEO/Reel |
| 2026-12-11 21:17 | 10-robots-trap | 10s short loop myth trap | https://www.instagram.com/reel/Dg0FZP6O7I4/ | ig_media_id 18122574481953227, verified VIDEO/Reel. Test: avg watch and skip vs the 18 to 25s cuts |

## Performance snapshots

| Pulled | Video | Views | Reach | Avg watch (ms) | Skip rate | Shares | Saves | Followers |
|---|---|---|---|---|---|---|---|---|
| 2026-12-09 11:17 IST | 01-free-audit (~10.5h live, posted 00:41 IST) | 8 | 5 | 6543 | 50% | 0 | 0 | 977 (unchanged vs 2026-12-08) |
| 2026-12-10 11:17 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 976 |
| 2026-12-10 11:17 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 976 |
| 2026-12-10 11:17 IST | 03-maps-ranking (25s) | 14 | 9 | 5410 | 58.3% | 0 | 0 | 976 |
| 2026-12-10 11:17 IST | 04-web-vitals (20s) | 24 | 22 | 2371 | 90.9% | 0 | 0 | 976 |
| 2026-12-11 11:18 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 977 |
| 2026-12-11 11:18 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 977 |
| 2026-12-11 11:18 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 977 |
| 2026-12-11 11:18 IST | 04-web-vitals (20s) | 27 | 25 | 2348 | 92% | 0 | 0 | 977 |
| 2026-12-11 11:18 IST | 05-ad-glossary (20s) | 22 | 16 | 1533 | 89.5% | 0 | 0 | 977 |
| 2026-12-11 11:18 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 977 |
| 2026-12-11 11:18 IST | 07-stop-homepage (18s, ~14h live) | 8 | 7 | 2742 | 85.7% | 0 | 0 | 977 |

Learning (2026-12-09): reel 01 held viewers 6.5s of 25s on average and half skipped early. Applied to video 04: hook text on screen at frame 0 (no fade from empty), first payoff by 3s, 20s total. Keep testing shorter runtimes with an early payoff.

Learning (2026-12-10, small samples so treat as direction, not proof): reels reach 6 to 22 accounts each vs 2 to 6 for the account's recent image posts, so the format is getting wider distribution. But retention is weak: skip rate 50% to 91%, 0 saves, 0 shares, followers 977 to 976. Video 04 got the most reach (22) and the worst skip rate (90.9%, 2.4s avg watch): its opening frame was a static block of text, which likely reads as an image and gets swiped. Applied to video 07: a big moving word slam visible from frame 0, hook of 6 words or fewer, 18s. Next test: compare 07's skip rate against 04. If motion hooks win, retrofit openings for queued videos.

Learning (2026-12-11, still tiny samples): the motion hook test is inconclusive. 07 (STOP slam at frame 0) skipped 85.7% vs 04's 92%, avg watch 2.7s vs 2.3s: a small gain, not a fix. Every reel from 03 to 07 now sits at 78% to 100% skip and under 4.2s avg watch, while 01 (a website scan demo) still holds the best watch time (9.3s) and lowest skip (50%). Reach stays 6 to 25, so distribution is not the bottleneck; the first 3 seconds are. Two tests queued: 09 shows a mock search result UI by 4.4s (closer to 01's demo style, though it still opens on a headline), and 10 is a 10s loop to see if a short runtime lifts watch time and completion. Followers 976 to 977.

## Queue (ready to post, rendered and checked)

- 11-gbp-name (split screen spot the violation, 15s, opens on mock map listings at frame 0, EXAMPLE label, source: GBP Help 3038177)
- 12-load-time (live counter stat reveal, 13s, numbers moving from frame 0, CTA to /free-audit/, sources: Think with Google / Google SOASTA 2017 + web.dev LCP)
