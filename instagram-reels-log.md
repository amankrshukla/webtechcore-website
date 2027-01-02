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

## Content direction reset (owner feedback 2027-01-02, overrides the study series and older topic habits)

Owner, verbatim intent: "your video is useless, you are going out of track, I need quality posting not generics; research what is
trending in the market: digital marketing, social media, content writing, new algorithm updates, local business, email marketing,
brand management, business outreach, website designing, AI automation".

What went wrong (honest read of our own data): from 59 to 76 almost every reel was an old psychology study (1966 to 2008). Views
swung between 4 and 181, comments, shares and saves stayed 0 on every reel, followers stayed flat at 978. Old academic studies are
not what a business owner opens Instagram for, and they are not Kryvex's services.

New rules, every video from 77 on:
1. Topic must be CURRENT and PRACTICAL: a platform or algorithm change, a new feature, a new rule, a fresh industry study, or a
   trending tactic from the last ~60 days, in one of these areas: Instagram and social media, Google Search and core updates,
   local SEO and Google Business Profile, AI search (AI Overviews, AI Mode, ChatGPT), Meta and Google ads, email marketing and
   deliverability, content writing, website design and CRO, brand management, business outreach, AI automation for small business.
2. Structure: what changed (with date) > who it hits > exactly what to do (2 to 3 concrete steps). Viewer must be able to act today.
3. Source: primary first (Google Search Central or Status Dashboard, Instagram Creators blog, Meta Business Help Center, Gmail
   sender guidelines), otherwise named trade press (Search Engine Roundtable, Search Engine Journal, Search Engine Land, PPC Land,
   Social Media Today, Adweek). Date every claim on screen. No old academic studies unless the owner asks.
4. Research a fresh trend bank with WebSearch at least every 3 days (below), drop items older than ~60 days.
5. Visuals: mock UI of the real product (phone post, Ads Manager toggle, Search Console chart, inbox), alert/news framing, no
   generic cards. End card line: "Follow for the marketing updates that actually matter."
6. Never repeat a pillar twice in a row.

Trend bank (researched 2027-01-02, verified against the sources named):
- Instagram: since Dec 2, 2026 unlabeled realistic AI photos, videos and audio are ineligible for recommendations until an AI
  label is added; repeat offenders can lose recommendations profile wide; cartoons, animation and minor edits need no label;
  label is neutral, review can be requested (Instagram Creators blog, "Evolving Our Approach to Labeling AI-Generated Content",
  Dec 2, 2026). USED in 77.
- Google: December 2026 core update ran Dec 2 to Dec 18 (16 days), targets relevant content, longer and more complex questions,
  and personalized results; a spam update ran Dec 8 to 9 inside it; a January 2027 core update is preannounced (Search Engine
  Roundtable, Dec 18, 2026; PPC Land, Dec 16, 2026). Google says wait at least a week after rollout before comparing GSC data.
- Meta ads: Meta's AI creative features added images, links, translations and website discounts to some ads advertisers had not
  approved; Meta paused new AI terms on Nov 5, 2026 that would have made advertisers "solely responsible" (Adweek, PPC Land,
  Nieman Lab, Marketing Dive, via checkoutoursite.com Nov 15, 2026). Action: open every collapsed Advantage+ creative menu,
  check Commerce Manager offer settings, re check duplicated ads.
- AI search: randomized field study of 1,065 Chrome users found AI Overviews cut outbound organic clicks 39.8% and raised zero
  click searches 34.5% (Agarwal and Sen, reported by PPC Land); preregistered study of 1,100 people found AI Mode cut publisher
  referrals 18.8 points (arXiv 2608.18352). Verify paper pages before use.
- Google Business Profile: Dec 2026 documentation: new or recently verified listings can take up to 30 days to show consistently;
  age restricted businesses need a storefront (Dec 21); logo can show next to direct "Order online" links (Search Engine
  Roundtable, Dec 18). Verify on GBP help pages before use.
- Email: standing bulk sender rules (Gmail, Yahoo since Feb 2024, Outlook since May 5, 2025): SPF, DKIM, DMARC, one click
  unsubscribe, spam rate under 0.3% (Gmail best practice under 0.1%). Verify on Google's sender guidelines page before use.

AI label fix (found 2027-01-02): our reels use a synthetic Piper voiceover, and Instagram's Dec 2, 2026 rule covers
"realistic-sounding audio". Meta's Content Publishing API supports `is_ai_generated` at container creation (Instagram Platform
changelog, June 22, 2026), and Composio's INSTAGRAM_POST_IG_USER_MEDIA exposes it. Reels 74 and 75 read back
`is_ai_generated: false`, so every voiced reel since Dec 2 went out unlabeled. It is possible (not proven) that this limited
their recommendations. RULE from 77 on: pass `is_ai_generated: true` on every voiced reel. The label is neutral per Instagram.

## Variety rules (owner instruction 2026-12-25, overrides older topic habits)

Owner: content has too little variation and no impact; explore every area of digital marketing that users are looking for,
and study @dunk.agency's reels as a style reference. Study status: blocked on 2026-12-25 (Instagram returned HTTP 429 to the
fetch tool, the Apify reel scraper needs Composio wallet credit, which is $0). Once the owner adds credit or sends reel links,
study 20 to 30 of their reels (format, hook, length, pacing, topics) and write findings here before the next video.

Topic rotation: each new video uses the next pillar, never the same pillar twice in a row, and no pillar more than twice
in any 6 posts. The last 15 posts (35 to 49) were almost all Google Search, Google Business Profile and Google Ads, so
those three are paused for the next 6 videos.
1. Instagram and social media (algorithm signals, Reels, carousels, what Meta itself publishes)
2. Meta ads (Facebook and Instagram ads: Boost vs Ads Manager, audiences, creative, Andromeda era practice)
3. AI search: AEO and GEO (AI Overviews, ChatGPT search, Perplexity, how to get cited)
4. Website and conversion (landing pages, speed, forms, trust signals, CRO)
5. Content marketing and copywriting (hooks, headlines, repurposing)
6. Email and WhatsApp marketing (open rates, deliverability rules, Gmail/Yahoo sender rules)
7. Branding and marketing psychology (pricing, social proof, scarcity, color, named biases with real studies)
8. Business owner money (CAC, ROAS, LTV math with clearly labeled example numbers)
9. Google Search, local SEO and Google Ads (paused until 6 videos from other pillars have run)

Format rotation, add new ones, never repeat a format within 3 posts: hot take with a strong opinion, mistakes list,
before/after, this vs that, myth vs fact, guess the number, red pen rewrite, 3 step framework, case breakdown of a real
public campaign (sourced), POV or skit style text story, checklist, trend news ("what changed this week and what it means
for you"), meme format with a real lesson. Hook must land in the first second, on screen and spoken.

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
| 2026-12-12 11:23 | 11-gbp-name | split screen spot the violation, 15s | https://www.instagram.com/reel/Dg1mQiEBjjt/ | ig_media_id 18215394313369148, verified VIDEO/Reel |
| 2026-12-12 16:47 | 12-load-time | live counter stat reveal, 13s | https://www.instagram.com/reel/Dg2LT9pyDYi/ | ig_media_id 18113967020218194, verified VIDEO/Reel |
| 2026-12-12 21:18 | 13-ig-signals | numbered countdown 3/2/1, 16s, sends CTA | https://www.instagram.com/reel/Dg2qV6chxKE/ | ig_media_id 18383237185244794, verified VIDEO/Reel. Test: does the countdown repeat 08 (5.2s avg watch), and does the sends CTA move shares off 0 |
| 2026-12-13 11:22 | 14-seo-myths-2 | myth vs fact flip cards, 15s | https://www.instagram.com/reel/Dg4K5iMBdmk/ | ig_media_id 17983149179922714, verified VIDEO/Reel |
| 2026-12-13 16:49 | 15-rsa-teardown | annotated UI teardown, 16s | https://www.instagram.com/reel/Dg4wRCvTeKU/ | ig_media_id 17974492724966077, verified VIDEO/Reel |
| 2026-12-13 21:17 | 16-site-search | "try this now" typing tutorial, 15s | https://www.instagram.com/reel/Dg5O_TqOIsw/ | ig_media_id 17963742612266398, verified VIDEO/Reel |
| 2026-12-14 16:48 | 17-gbp-complete | progress bar unlock, 18s | https://www.instagram.com/reel/Dg7VCI6A4us/ | ig_media_id 18114639053262624, verified VIDEO/Reel (slot 1 attempt failed with Instagram 500 twice, posted in slot 2) |
| 2026-12-14 21:19 | 18-read-lighthouse | tool demo explainer, 22s | https://www.instagram.com/reel/Dg7z_ErMBxi/ | ig_media_id 17888263953523262, verified VIDEO/Reel |
| 2026-12-15 11:24 | 19-seo-quiz | guess the number quiz, 19s | https://www.instagram.com/reel/Dg9Ut81B3jM/ | ig_media_id 17961582072273946, verified VIDEO/Reel (first publish call timed out at IN_PROGRESS, second succeeded) |
| 2026-12-15 16:48 | 20-ads-myths | myth vs fact, 15s | https://www.instagram.com/reel/Dg95xABIq4t/ | ig_media_id 17999187063027117, verified VIDEO/Reel |
| 2026-12-15 21:18 | 21-review-rules | checklist countdown, 18s | https://www.instagram.com/reel/Dg-YupChYdK/ | ig_media_id 17903092704398899, verified VIDEO/Reel (thumb_offset 1500 instead of cover 0.6, so the thumbnail shows the headline) |
| 2026-12-16 11:22 | 22-ad-spy | "try this now" typing tutorial, 15s | https://www.instagram.com/reel/Dg_5WqohAuY/ | ig_media_id 17919085539515749, verified VIDEO/Reel |
| 2026-12-16 16:48 | 23-new-searches | live counter, 15s | https://www.instagram.com/reel/DhAeo2NMVGi/ | ig_media_id 18153722608563957, verified VIDEO/Reel |
| 2026-12-16 21:18 | 24-near-me-day | progress bar unlock, 18s | https://www.instagram.com/reel/DhA9eHTySa6/ | ig_media_id 18091051343713796, verified VIDEO/Reel |
| 2026-12-17 11:23 | 25-quiz-2 | guess the number quiz #2, 19s | https://www.instagram.com/reel/DhCeL34SGTb/ | ig_media_id 17977623180073031, verified VIDEO/Reel |
| 2026-12-17 16:50 | 26-google-picks | A/B "which one would Google pick?", 19s | https://www.instagram.com/reel/DhDDoNZgYa9/ | ig_media_id 17931868137439644, verified VIDEO/Reel, thumb_offset 3400. Render needed `pip install imageio-ffmpeg` in a fresh sandbox; first publish call timed out at IN_PROGRESS, second succeeded |
| 2026-12-17 21:17 | 27-ig-myths | myth vs fact, 15s | https://www.instagram.com/reel/DhDiK_OBRey/ | ig_media_id 18086305211428417, verified VIDEO/Reel, thumb_offset 3500 |
| 2026-12-18 11:22 | 28-gbp-rewrite | red pen rewrite, 17s | https://www.instagram.com/reel/DhFC6bws4gU/ | ig_media_id 18184468612435234, verified VIDEO/Reel, thumb_offset 5200 |
| 2026-12-18 16:47 | 29-client-dms | client DM chat thread, 18s | https://www.instagram.com/reel/DhFoFvYIAt3/ | ig_media_id 18108747872373130, verified VIDEO/Reel, thumb_offset 1200 |
| 2026-12-18 21:18 | 30-ig-slots | fill the blank slot reel, 18s | https://www.instagram.com/reel/DhGHDJHOAoQ/ | ig_media_id 18085700144446117, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-19 11:24 | 31-quiz-3 | guess the number quiz #3, 19s | https://www.instagram.com/reel/DhHn1i1h51W/ | ig_media_id 18125559580969084, verified VIDEO/Reel, thumb_offset 3400 |
| 2026-12-19 (slot 2) | none | skipped | | Owner asked for a style change mid-day; the voiceover generation call was left waiting on an approval prompt, so nothing posted this slot |
| 2026-12-20 11:15 (slot 3 of 2026-12-19, delayed by a worker restart) | 35-maps-explainer | animated explainer v2 (map motion graphics, kinetic word-by-word captions), 25s | https://www.instagram.com/reel/DhKLtlXBvmw/ | ig_media_id 18124120439118196, verified VIDEO/Reel, thumb_offset 400. First reel in the new style; posted ahead of queue order per owner request |
| 2026-12-20 20:25 (slot 2, delayed by worker restarts) | 36-maps-fixes | animated explainer v2, part 2 of 35, 24s | https://www.instagram.com/reel/DhLKnA8Bsy_/ | ig_media_id 18347782684260186, verified VIDEO/Reel, thumb_offset 400. Slot 1 of 2026-12-20 did not post (32's post call was interrupted by a worker restart) |
| 2026-12-20 21:19 (slot 3) | 37-slow-site | quiz explainer (guess the number + explainer v2), 19s | https://www.instagram.com/reel/DhLQzeOOghf/ | ig_media_id 18123955277591400, verified VIDEO/Reel, thumb_offset 400. First workbench render hung at 0s and was restarted; publish call timed out once, container published on retry (one reel, checked via the media list) |
| 2026-12-21 11:23 | 38-gbp-allowed | verdict quiz (allowed or not allowed, stamp reveal), 21s | https://www.instagram.com/reel/DhMxYPqTfjR/ | ig_media_id 18003835037826524, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-21 16:52 (slot 2) | 39-ads-truth | A/B explainer (which one is TRUE), 21s | https://www.instagram.com/reel/DhNXBPbB6uk/ | ig_media_id 18195045370410747, verified VIDEO/Reel, thumb_offset 400. First container (18132977300512383) stayed IN_PROGRESS: the upload ran before the render had finished writing the MP4 (3.8MB partial vs 4.6MB full); re-uploaded the finished file, new container published in 9.5s. The stuck container was never published and expires unused |
| 2026-12-21 21:20 (slot 3) | 40-not-on-google | animated problem to fix explainer, 22s | https://www.instagram.com/reel/DhN1tzPsGLZ/ | ig_media_id 17970495674980708, verified VIDEO/Reel, thumb_offset 400. Workbench render hung once at browser install and was restarted |
| 2026-12-22 11:26 | 41-service-area | guess the number on a map, FIRST VOICED reel (Piper), 21s | https://www.instagram.com/reel/DhPWdB9Czmq/ | ig_media_id 18136260961805377, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-22 16:49 (slot 2) | 42-review-myths | myth vs fact card flip, voiced, 21s | https://www.instagram.com/reel/DhP7iFCTkNa/ | ig_media_id 18504755275098237, verified VIDEO/Reel, thumb_offset 400. First publish call timed out IN_PROGRESS, second call published (one reel) |
| 2026-12-22 21:19 (slot 3) | 43-title-redpen | red pen rewrite on a Google result card, voiced, 21s | https://www.instagram.com/reel/DhQaZOauxRg/ | ig_media_id 18102095612673222, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-23 11:26 (slot 1) | 44-ads-leaks | explainer v2, voiced, 21s | https://www.instagram.com/reel/DhR7SushXEs/ | ig_media_id 18144946354621474, verified VIDEO/Reel, thumb_offset 400. First publish call timed out IN_PROGRESS, second call published (one reel) |
| 2026-12-23 16:48 (slot 2) | 45-url-ab | A/B which would Google prefer, voiced, 21s | https://www.instagram.com/reel/DhSgMkAuUvF/ | ig_media_id 17998471364852985, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-23 21:19 (slot 3) | 46-seo-myths | myth vs fact card flip, voiced, 21s | https://www.instagram.com/reel/DhS_OEfh7P2/ | ig_media_id 18134078353868686, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-24 11:24 (slot 1) | 47-meta-redpen | red pen rewrite of a meta description, voiced, 21s | https://www.instagram.com/reel/DhUf3xSuHhA/ | ig_media_id 18119071847464456, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-24 16:49 (slot 2) | 48-number-quiz | guess the number, voiced, 21s | https://www.instagram.com/reel/DhVFGG9RUZG/ | ig_media_id 18137862463685149, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-24 21:20 (slot 3) | 49-ads-defaults | explainer v2, voiced, 21s | https://www.instagram.com/reel/DhVkDo0hMY0/ | ig_media_id 18655848112051471, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-25 11:25 (slot 1) | 50-local-myths | myth vs fact card flip, voiced, 21s | https://www.instagram.com/reel/DhXEyEZh6e5/ | ig_media_id 18115992062234826, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-25 16:51 (slot 2) | 51-reels-stuck | mistakes list, voiced, Instagram pillar, 21s | https://www.instagram.com/reel/DhXqELCpcDY/ | ig_media_id 18421810735093185, verified VIDEO/Reel, thumb_offset 400. First publish call timed out IN_PROGRESS, second published (one reel) |
| 2026-12-25 21:19 (slot 3) | 52-gmail-spam | checklist, voiced, email pillar, 21s | https://www.instagram.com/reel/DhYIzafgM1E/ | ig_media_id 18088885556709777, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-26 11:26 (slot 1) | 53-ai-seo-vs | this vs that, voiced, AI search pillar, 21s | https://www.instagram.com/reel/DhZppgVzAo_/ | ig_media_id 18109914143382691, verified VIDEO/Reel, thumb_offset 400. Workbench tip: the sandbox only runs while a call is open, so poll in long (up to 170s) calls; the hard limit is 180s, not 60s |
| 2026-12-26 16:49 (slot 2) | 54-jam-study | case breakdown, voiced, psychology pillar, 21s | https://www.instagram.com/reel/DhaOovAxmtJ/ | ig_media_id 18151399792598429, verified VIDEO/Reel, thumb_offset 400. First publish call timed out IN_PROGRESS, second published (one reel). Workbench calls also time out client side at 60s, so keep polls under ~40s |
| 2026-12-26 21:19 (slot 3) | 55-speed-quiz | number quiz, voiced, website pillar, 21s | https://www.instagram.com/reel/Dhatis1gP_8/ | ig_media_id 18398469472238116, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-27 11:25 (slot 1) | 56-trial-reels | 3 step framework, voiced, Instagram pillar, 21s | https://www.instagram.com/reel/DhcOVw0JQ3A/ | ig_media_id 18130587107478250, verified VIDEO/Reel, thumb_offset 400. First publish call timed out IN_PROGRESS, second published (one reel) |
| 2026-12-27 16:49 (slot 2) | 57-copy-rewrite | before/after, voiced, content and copy pillar, 21s | https://www.instagram.com/reel/DhczchNhKzj/ | ig_media_id 17988423941899015, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-27 21:19 (slot 3) | 58-decoy-price | case breakdown, voiced, pricing psychology, 21s | https://www.instagram.com/reel/DhdSXFCtS8f/ | ig_media_id 18121741109038082, verified VIDEO/Reel, thumb_offset 400. First test of the 54 study pattern |
| 2026-12-28 11:25 (slot 1) | 59-because-quiz | number quiz on a real study, voiced, persuasion and copy, 21s | https://www.instagram.com/reel/DhezJekha9X/ | ig_media_id 17964956427296271, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-28 16:49 (slot 2) | 60-towel-proof | this vs that on a real study, voiced, branding and psychology, 21s | https://www.instagram.com/reel/DhfYSO-B51R/ | ig_media_id 18131825444313109, verified VIDEO/Reel, thumb_offset 400. First follow series end card. First publish call timed out IN_PROGRESS, second published (one reel) |
| 2026-12-28 21:19 (slot 3) | 61-music-wine | myth vs fact on a real study, voiced, local store sales, 21s | https://www.instagram.com/reel/Dhf3HrKqw-U/ | ig_media_id 17962167186325327, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-29 11:26 (slot 1) | 62-head-start | before/after on a real study, voiced, retention and loyalty, 21s | https://www.instagram.com/reel/DhhYDEQAkgg/ | ig_media_id 17987414900912599, verified VIDEO/Reel, thumb_offset 400. First publish call timed out IN_PROGRESS, second published (one reel) |
| 2026-12-29 16:50 (slot 2) | 63-anchor-quiz | guess the number on a real study, voiced, pricing psychology, 21s | https://www.instagram.com/reel/Dhh9Ll2x19o/ | ig_media_id 18140783368737610, verified VIDEO/Reel, thumb_offset 400 |
| 2026-12-29 21:18 (slot 3) | 64-button-test | case breakdown on a real A/B test, voiced, website and conversion, 21s | https://www.instagram.com/reel/Dhib0iFh4tz/ | ig_media_id 18224872552346301, verified VIDEO/Reel, thumb_offset 400. First publish call IN_PROGRESS, second published (one reel) |
| 2026-12-30 11:25 (slot 1) | 65-two-signs | this vs that on a real field test, voiced, copywriting and social proof, 21s | https://www.instagram.com/reel/Dhj8yaoJ_Jb/ | ig_media_id 18022638509978318, verified VIDEO/Reel via account media list (workbench call timed out client side after publishing; one reel only) |
| 2026-12-30 16:49 (slot 2) | 66-default-box | myth vs fact on a real experiment, voiced, website forms and UX defaults, 21s | https://www.instagram.com/reel/Dhkh4casP9z/ | ig_media_id 18118405430177727, verified VIDEO/Reel, thumb_offset 400. Two 15s publish calls hit IN_PROGRESS, a third with 35s wait published (one reel) |
| 2026-12-30 21:19 (slot 3) | 67-mug-quiz | guess the number on a real experiment, voiced, offers and free trials, 21s | https://www.instagram.com/reel/DhlAwqZsCPJ/ | ig_media_id 18097990805233319, verified VIDEO/Reel, thumb_offset 400. First publish (35s wait) IN_PROGRESS, second published (one reel) |
| 2026-12-31 11:25 (slot 1) | 68-plan-prompt | before/after on a real field experiment, voiced, email and reminder marketing, 21s | https://www.instagram.com/reel/DhmhhC4uz_B/ | ig_media_id 18147675652613337, verified VIDEO/Reel, thumb_offset 400. First caption test of a comment CTA ('Comment A or B before you watch') |
| 2026-12-31 16:51 (slot 2) | 69-price-placebo | this vs that on a real experiment, voiced, pricing and discounting, 21s | https://www.instagram.com/reel/DhnG0AKyatl/ | ig_media_id 18106069862558059, verified VIDEO/Reel, thumb_offset 400. Comment CTA in caption. First publish IN_PROGRESS, second published (one reel) |
| 2026-12-31 21:19 (slot 3) | 70-one-option | myth vs fact on a real field experiment, voiced, direct mail and offer design, 21s | https://www.instagram.com/reel/DhnlmAUOPTq/ | ig_media_id 18092513420718201, verified VIDEO/Reel, thumb_offset 400. Comment CTA in caption |
| 2027-01-01 11:26 (slot 1) | 71-penny-quiz | guess the number on a real experiment, voiced, CTA copywriting, 21s | https://www.instagram.com/reel/DhpGgjxhwOh/ | ig_media_id 17946678633392761, verified VIDEO/Reel, thumb_offset 400. Comment CTA in caption. First publish IN_PROGRESS, second published (one reel) |
| 2027-01-01 16:50 (slot 2) | 72-hard-font | before/after on a real experiment, voiced, web design and readability, 21s | https://www.instagram.com/reel/DhprmPwysLl/ | ig_media_id 17919950847489277, verified VIDEO/Reel, thumb_offset 400. Comment A or B CTA in caption. Published first try |
| 2027-01-01 21:20 (slot 3) | 73-cold-hand | this vs that on a real experiment, voiced, customer experience and retention, 21s | https://www.instagram.com/reel/DhqKblxIFyV/ | ig_media_id 18119746688174892, verified VIDEO/Reel, thumb_offset 400. Comment A or B CTA in caption. Published first try |
| 2027-01-02 11:25 (slot 1) | 74-small-yes | case breakdown of a real experiment, voiced, lead generation and funnels, 21s | https://www.instagram.com/reel/DhrrG6uPo4p/ | ig_media_id 18098402018221076, verified VIDEO/Reel, thumb_offset 400. Comment YES or NO CTA in caption. Published first try |
| 2027-01-02 16:50 (slot 2) | 75-save-tomorrow | guess the number on a real field study, voiced, offer design and subscriptions, 21s | https://www.instagram.com/reel/DhsQXMAtZRm/ | ig_media_id 18049190996896090, verified VIDEO/Reel, thumb_offset 400. Comment your guess CTA in caption. First publish IN_PROGRESS, second published (one reel) |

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
| 2026-12-12 11:19 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 04-web-vitals (20s) | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 05-ad-glossary (20s) | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 07-stop-homepage (18s) | 10 | 8 | 3038 | 77.8% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 08-gmail-rules (18s, ~24h) | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 09-google-rewrites (18s, ~18h) | 8 | 5 | 1901 | 83.3% | 0 | 0 | 978 |
| 2026-12-12 11:19 IST | 10-robots-trap (10s, ~14h) | 8 | 7 | 1947 | 85.7% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 04-web-vitals (20s) | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 05-ad-glossary (20s) | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 07-stop-homepage (18s) | 11 | 8 | 3038 | 70% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 08-gmail-rules (18s) | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 09-google-rewrites (18s) | 8 | 5 | 1901 | 83.3% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 10-robots-trap (10s) | 8 | 7 | 1947 | 85.7% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 11-gbp-name (15s, ~24h) | 13 | 10 | 2070 | 90% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 12-load-time (13s, ~18h) | 31 | 24 | 2117 | 87.5% | 0 | 0 | 978 |
| 2026-12-13 11:20 IST | 13-ig-signals (16s, ~14h) | 8 | 8 | 1109 | 87.5% | 0 | 0 | 978 |

Snapshot skipped (2026-12-14 11:20 IST): INSTAGRAM_GET_IG_MEDIA_INSIGHTS returned views 0 and reach 0 for every reel, including 08 and 12, which showed 32 and 31 lifetime views yesterday. Lifetime views cannot fall, so this is an API anomaly, not data; pulled twice, numbers not logged. Followers (GET_USER_INFO): 978, flat. Retried in slot 2 the same day: the API recovered and returned the real numbers below.

| Pulled | Video | Views | Reach | Avg watch (ms) | Skip rate | Shares | Saves | Followers |
|---|---|---|---|---|---|---|---|---|
| 2026-12-14 16:45 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 04-web-vitals (20s) | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 05-ad-glossary (20s) | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 07-stop-homepage (18s) | 11 | 9 | 2801 | 80% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 08-gmail-rules (18s) | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 09-google-rewrites (18s) | 11 | 7 | 2613 | 75% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 10-robots-trap (10s) | 10 | 8 | 2136 | 77.8% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 11-gbp-name (15s) | 13 | 10 | 2070 | 90% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 12-load-time (13s) | 32 | 25 | 2121 | 84% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 13-ig-signals (16s) | 13 | 13 | 1865 | 84.6% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 14-seo-myths-2 (15s, ~25h) | 23 | 15 | 4039 | 75% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 15-rsa-teardown (16s, ~20h) | 11 | 7 | 1793 | 88.9% | 0 | 0 | 978 |
| 2026-12-14 16:45 IST | 16-site-search (15s, ~16h) | 5 | 4 | 3505 | 75% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 04-web-vitals (20s) | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 05-ad-glossary (20s) | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 07-stop-homepage (18s) | 11 | 9 | 2801 | 80% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 08-gmail-rules (18s) | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 09-google-rewrites (18s) | 11 | 7 | 2613 | 75% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 10-robots-trap (10s) | 10 | 8 | 2136 | 77.8% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 11-gbp-name (15s) | 15 | 11 | 2436 | 90.9% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 12-load-time (13s) | 32 | 25 | 2121 | 84% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 13-ig-signals (16s) | 13 | 13 | 1865 | 84.6% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 14-seo-myths-2 (15s) | 23 | 15 | 4039 | 75% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 15-rsa-teardown (16s) | 12 | 8 | 1771 | 90% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 16-site-search (15s, ~32h) | 6 | 5 | 3929 | 60% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 17-gbp-complete (18s, ~13h) | 13 | 8 | 3977 | 88.9% | 0 | 0 | 978 |
| 2026-12-15 11:20 IST | 18-read-lighthouse (22s, ~9h) | 6 | 4 | 2971 | 75% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 04-web-vitals (20s) | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 05-ad-glossary (20s) | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 07-stop-homepage (18s) | 11 | 9 | 2801 | 80% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 08-gmail-rules (18s) | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 09-google-rewrites (18s) | 11 | 7 | 2613 | 75% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 10-robots-trap (10s) | 10 | 8 | 2136 | 77.8% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 11-gbp-name (15s) | 15 | 11 | 2436 | 90.9% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 12-load-time (13s) | 32 | 25 | 2121 | 84% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 13-ig-signals (16s) | 13 | 13 | 1865 | 84.6% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 14-seo-myths-2 (15s) | 23 | 15 | 4039 | 75% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 15-rsa-teardown (16s) | 12 | 8 | 1771 | 90% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 16-site-search (15s) | 6 | 5 | 3929 | 60% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 17-gbp-complete (18s) | 13 | 8 | 3977 | 88.9% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 18-read-lighthouse (22s, ~33h) | 10 | 8 | 2854 | 62.5% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 19-seo-quiz (19s, ~24h) | 112 | 100 | 5765 | 49.5% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 20-ads-myths (15s, ~18h) | 3 | 3 | 1197 | 100% | 0 | 0 | 978 |
| 2026-12-16 11:20 IST | 21-review-rules (18s, ~14h) | 3 | 2 | 3841 | 100% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 01-free-audit (25s) | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 02-seo-myths (25s) | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 03-maps-ranking (25s) | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 04-web-vitals (20s) | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 05-ad-glossary (20s) | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 06-mobile-pov (20s) | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 07-stop-homepage (18s) | 11 | 9 | 2801 | 80% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 08-gmail-rules (18s) | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 09-google-rewrites (18s) | 11 | 7 | 2613 | 75% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 10-robots-trap (10s) | 10 | 8 | 2136 | 77.8% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 11-gbp-name (15s) | 15 | 11 | 2436 | 90.9% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 12-load-time (13s) | 32 | 25 | 2121 | 84% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 13-ig-signals (16s) | 13 | 13 | 1865 | 84.6% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 14-seo-myths-2 (15s) | 24 | 16 | 4252 | 70.6% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 15-rsa-teardown (16s) | 12 | 8 | 1771 | 90% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 16-site-search (15s) | 6 | 5 | 3929 | 60% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 17-gbp-complete (18s) | 13 | 8 | 3977 | 88.9% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 18-read-lighthouse (22s) | 10 | 8 | 2854 | 62.5% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 19-seo-quiz (19s, ~48h) | 112 | 100 | 5765 | 49.5% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 20-ads-myths (15s, ~42h) | 4 | 4 | 1071 | 100% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 21-review-rules (18s, ~38h) | 4 | 4 | 3615 | 100% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 22-ad-spy (15s, ~24h) | 10 | 6 | 2184 | 83.3% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 23-new-searches (15s, ~18h) | 3 | 3 | 2541 | 33.3% | 0 | 0 | 978 |
| 2026-12-17 11:20 IST | 24-near-me-day (18s, ~14h) | 7 | 3 | 5453 | 66.7% | 0 | 0 | 978 |
| 2026-12-18 11:20 IST | 01-free-audit | 11 | 6 | 9295 | 50% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 02-seo-myths | 21 | 14 | 6391 | 64.3% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 03-maps-ranking | 16 | 13 | 4115 | 78.6% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 04-web-vitals | 28 | 26 | 2322 | 92.3% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 05-ad-glossary | 23 | 16 | 1487 | 90% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 06-mobile-pov | 10 | 6 | 3270 | 100% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 07-stop-homepage | 11 | 9 | 2801 | 80% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 08-gmail-rules | 32 | 17 | 5154 | 81% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 09-google-rewrites | 11 | 7 | 2613 | 75% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 10-robots-trap | 10 | 8 | 2136 | 77.8% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 11-gbp-name | 15 | 11 | 2436 | 90.9% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 12-load-time | 32 | 25 | 2121 | 84% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 13-ig-signals | 13 | 13 | 1865 | 84.6% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 14-seo-myths-2 | 24 | 16 | 4252 | 70.6% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 15-rsa-teardown | 12 | 8 | 1771 | 90% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 16-site-search | 6 | 5 | 3929 | 60% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 17-gbp-complete | 13 | 8 | 3977 | 88.9% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 18-read-lighthouse | 10 | 8 | 2854 | 62.5% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 19-seo-quiz | 112 | 100 | 5765 | 49.5% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 20-ads-myths | 4 | 4 | 1071 | 100% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 21-review-rules | 4 | 4 | 3615 | 100% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 22-ad-spy | 10 | 6 | 2184 | 83.3% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 23-new-searches | 4 | 4 | 2273 | 50% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 24-near-me-day | 10 | 6 | 3164 | 83.3% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 25-quiz-2 (~24h) | 6 | 5 | 4331 | 80% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 26-google-picks (~18h) | 113 | 107 | 5620 | 63.5% | 0 | 0 | 977 |
| 2026-12-18 11:20 IST | 27-ig-myths (~14h) | 6 | 3 | 6133 | 100% | 0 | 0 | 977 |
| 2026-12-19 11:20 IST | 01-free-audit | 11 | 6 | 9295 | 50% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 02-seo-myths | 21 | 14 | 6391 | 64.3% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 03-maps-ranking | 16 | 13 | 4115 | 78.6% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 04-web-vitals | 28 | 26 | 2322 | 92.3% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 05-ad-glossary | 23 | 16 | 1487 | 90% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 06-mobile-pov | 10 | 6 | 3270 | 100% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 07-stop-homepage | 11 | 9 | 2801 | 80% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 08-gmail-rules | 32 | 17 | 5154 | 81% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 09-google-rewrites | 11 | 7 | 2613 | 75% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 10-robots-trap | 10 | 8 | 2136 | 77.8% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 11-gbp-name | 15 | 11 | 2436 | 90.9% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 12-load-time | 32 | 25 | 2121 | 84% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 13-ig-signals | 13 | 13 | 1865 | 84.6% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 14-seo-myths-2 | 24 | 16 | 4252 | 70.6% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 15-rsa-teardown | 12 | 8 | 1771 | 90% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 16-site-search | 6 | 5 | 3929 | 60% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 17-gbp-complete | 13 | 8 | 3977 | 88.9% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 18-read-lighthouse | 10 | 8 | 2854 | 62.5% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 19-seo-quiz | 112 | 100 | 5765 | 49.5% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 20-ads-myths | 4 | 4 | 1071 | 100% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 21-review-rules | 4 | 4 | 3615 | 100% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 22-ad-spy | 10 | 6 | 2184 | 83.3% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 23-new-searches | 4 | 4 | 2273 | 50% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 24-near-me-day | 10 | 6 | 3164 | 83.3% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 25-quiz-2 | 6 | 5 | 4331 | 80% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 26-google-picks | 113 | 107 | 5620 | 63.5% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 27-ig-myths (~38h) | 9 | 6 | 3218 | 100% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 28-gbp-rewrite (~24h) | 10 | 7 | 3664 | 66.7% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 29-client-dms (~18h) | 10 | 7 | 4610 | 75% | 0 | 0 | 978 |
| 2026-12-19 11:20 IST | 30-ig-slots (~14h) | 6 | 6 | 1090 | 100% | 0 | 0 | 978 |
| 2026-12-20 11:20 IST | 31-quiz-3 (~24h) | 125 | 103 | 5450 | 59.6% | 0 | 0 | 978 |
| 2026-12-20 11:20 IST | 29-client-dms (~42h) | 14 | not recorded | 6600 | not recorded | 0 | 0 | 978 |
| 2026-12-20 11:20 IST | 30-ig-slots (~38h) | 7 | not recorded | 1280 | 100% | 0 | 0 | 978 |
| 2026-12-20 11:20 IST | 26-google-picks | 114 | not recorded | not recorded | not recorded | 0 | 0 | 978 |
| 2026-12-20 11:20 IST | 19-seo-quiz | 113 | not recorded | not recorded | not recorded | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 14-seo-myths-2 | 25 | 17 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 15-rsa-teardown | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 16-site-search | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 17-gbp-complete | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 18-read-lighthouse | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 19-seo-quiz | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 20-ads-myths | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 21-review-rules | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 22-ad-spy | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 23-new-searches | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 24-near-me-day | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 25-quiz-2 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 26-google-picks | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 27-ig-myths | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 28-gbp-rewrite | 11 | 9 | 3272 | 80% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 29-client-dms | 14 | 10 | 6601 | 58.3% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 30-ig-slots | 7 | 7 | 1283 | 100% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 31-quiz-3 | 126 | 103 | 5407 | 60% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 35-maps-explainer (~10h) | 12 | 9 | 5709 | 70% | 0 | 0 | 978 |
| 2026-12-20 21:20 IST | 36-maps-fixes (~1h) | 8 | 2 | 28317 | 50% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 01 | 12 | 7 | 8463 | 55.6% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 02 | 22 | 15 | 6131 | 66.7% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 03 | 17 | 14 | 3975 | 80% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 04 | 29 | 27 | 2313 | 92.6% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 05 | 24 | 17 | 1501 | 90.5% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 06 | 11 | 7 | 3127 | 100% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 07 | 12 | 10 | 2700 | 81.8% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 08 | 33 | 18 | 5009 | 81.8% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 09 | 12 | 8 | 2527 | 77.8% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 10 | 11 | 9 | 2112 | 80% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 11 | 16 | 12 | 2495 | 83.3% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 12 | 33 | 26 | 2137 | 84.6% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 13 | 15 | 15 | 1897 | 86.7% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 14 | 25 | 18 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 15 | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 16 | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 17 | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 18 | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 20 | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 21 | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 22 | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 23 | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 24 | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 25 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 27 | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 28 | 11 | 9 | 3272 | 80% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 29 | 14 | 10 | 6601 | 58.3% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 30 | 7 | 7 | 1283 | 100% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 31 | 127 | 103 | 5423 | 59.4% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 35-maps-explainer (~24h) | 15 | 10 | 7148 | 58.3% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 36-maps-fixes (~15h) | 12 | 6 | 10453 | 66.7% | 0 | 0 | 978 |
| 2026-12-21 11:20 IST | 37-slow-site (~14h) | 18 | 12 | 6193 | 69.2% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 01 | 12 | 7 | 8463 | 55.6% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 02 | 22 | 15 | 6131 | 66.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 03 | 17 | 14 | 3975 | 80% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 04 | 29 | 27 | 2313 | 92.6% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 05 | 24 | 17 | 1501 | 90.5% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 06 | 11 | 7 | 3127 | 100% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 07 | 12 | 10 | 2700 | 81.8% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 08 | 33 | 18 | 5009 | 81.8% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 09 | 12 | 8 | 2527 | 77.8% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 10 | 11 | 9 | 2112 | 80% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 11 | 16 | 12 | 2495 | 83.3% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 12 | 33 | 26 | 2137 | 84.6% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 13 | 15 | 15 | 1897 | 86.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 14 | 25 | 18 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 15 | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 16 | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 17 | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 18 | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 20 | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 21 | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 22 | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 23 | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 24 | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 25 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 27 | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 28 | 12 | 9 | 3654 | 72.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 29 | 16 | 10 | 6376 | 61.5% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 30 | 9 | 7 | 3625 | 87.5% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 31 | 129 | 103 | 5412 | 59.8% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-22 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 38-gbp-allowed (~24h) | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 39-ads-truth (~18h) | 7 | 4 | 3745 | 60% | 0 | 0 | 978 |
| 2026-12-22 11:20 IST | 40-not-on-google (~14h) | 15 | 7 | 2329 | 80% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 01 | 12 | 7 | 8463 | 55.6% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 02 | 22 | 15 | 6131 | 66.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 03 | 17 | 14 | 3975 | 80% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 04 | 29 | 27 | 2313 | 92.6% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 05 | 24 | 17 | 1501 | 90.5% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 06 | 11 | 7 | 3127 | 100% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 07 | 12 | 10 | 2700 | 81.8% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 08 | 33 | 18 | 5009 | 81.8% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 09 | 12 | 8 | 2527 | 77.8% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 10 | 11 | 9 | 2112 | 80% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 11 | 16 | 12 | 2495 | 83.3% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 12 | 33 | 26 | 2137 | 84.6% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 13 | 15 | 15 | 1897 | 86.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 14 | 25 | 18 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 15 | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 16 | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 17 | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 18 | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 20 | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 21 | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 22 | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 23 | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 24 | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 25 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 27 | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 28 | 12 | 9 | 3654 | 72.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 29 | 16 | 10 | 6376 | 61.5% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 30 | 9 | 7 | 3625 | 87.5% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 31 | 129 | 103 | 5412 | 59.8% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-23 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 38 | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 39 | 8 | 5 | 3334 | 66.7% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 40 | 16 | 7 | 2228 | 81.8% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 41-service-area voiced (~24h) | 3 | 3 | 6728 | 33.3% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 42-review-myths voiced (~18h) | 5 | 4 | 11562 | 50% | 0 | 0 | 978 |
| 2026-12-23 11:20 IST | 43-title-redpen voiced (~14h) | 3 | 2 | 7866 | 50% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 01 | 12 | 7 | 8463 | 55.6% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 02 | 22 | 15 | 6131 | 66.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 03 | 17 | 14 | 3975 | 80% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 04 | 29 | 27 | 2313 | 92.6% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 05 | 24 | 17 | 1501 | 90.5% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 06 | 11 | 7 | 3127 | 100% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 07 | 12 | 10 | 2700 | 81.8% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 08 | 33 | 18 | 5009 | 81.8% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 09 | 12 | 8 | 2527 | 77.8% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 10 | 11 | 9 | 2112 | 80% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 11 | 16 | 12 | 2495 | 83.3% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 12 | 33 | 26 | 2137 | 84.6% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 13 | 15 | 15 | 1897 | 86.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 14 | 25 | 18 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 15 | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 16 | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 17 | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 18 | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 20 | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 21 | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 22 | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 23 | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 24 | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 25 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 27 | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 28 | 12 | 9 | 3654 | 72.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 29 | 16 | 10 | 6376 | 61.5% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 30 | 9 | 7 | 3625 | 87.5% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-24 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 38 | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 39 | 8 | 5 | 3334 | 66.7% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 40 | 16 | 7 | 2228 | 81.8% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 41 | 3 | 3 | 6728 | 33.3% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 42 | 5 | 4 | 9879 | 50% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 43 | 3 | 2 | 7866 | 50% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 44-ads-leaks voiced (~24h) | 13 | 8 | 5463 | 87.5% | 0 | 1 | 978 |
| 2026-12-24 11:20 IST | 45-url-ab voiced (~18h) | 8 | 7 | 4812 | 62.5% | 0 | 0 | 978 |
| 2026-12-24 11:20 IST | 46-seo-myths voiced (~14h) | 5 | 5 | 1538 | 100% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 01 | 12 | 7 | 8463 | 55.6% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 02 | 22 | 15 | 6131 | 66.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 03 | 17 | 14 | 3975 | 80% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 04 | 29 | 27 | 2313 | 92.6% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 05 | 24 | 17 | 1501 | 90.5% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 06 | 11 | 7 | 3127 | 100% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 07 | 12 | 10 | 2700 | 81.8% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 08 | 33 | 18 | 5009 | 81.8% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 09 | 12 | 8 | 2527 | 77.8% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 10 | 11 | 9 | 2112 | 80% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 11 | 16 | 12 | 2495 | 83.3% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 12 | 33 | 26 | 2137 | 84.6% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 13 | 16 | 16 | 2432 | 81.3% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 14 | 25 | 18 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 15 | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 16 | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 17 | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 18 | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 20 | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 21 | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 22 | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 23 | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 24 | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 25 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 27 | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 28 | 12 | 9 | 3654 | 72.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 29 | 16 | 10 | 6376 | 61.5% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 30 | 9 | 7 | 3625 | 87.5% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-25 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 38 | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 39 | 8 | 5 | 3334 | 66.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 40 | 16 | 7 | 2228 | 81.8% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 41 | 3 | 3 | 6728 | 33.3% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 42 | 5 | 4 | 9879 | 50% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 43 | 3 | 2 | 7866 | 50% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 44 | 13 | 8 | 5463 | 87.5% | 0 | 1 | 978 |
| 2026-12-25 11:20 IST | 45 | 8 | 7 | 4812 | 62.5% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 46 | 5 | 5 | 1538 | 100% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 47-meta-redpen voiced (~24h) | 8 | 4 | 4034 | 75% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 48-number-quiz voiced (~18h) | 7 | 3 | 7003 | 66.7% | 0 | 0 | 978 |
| 2026-12-25 11:20 IST | 49-ads-defaults voiced (~14h) | 2 | 2 | 2830 | 50% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 01 | 12 | 7 | 8463 | 55.6% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 02 | 22 | 15 | 6131 | 66.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 03 | 17 | 14 | 3975 | 80% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 04 | 29 | 27 | 2313 | 92.6% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 05 | 24 | 17 | 1501 | 90.5% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 06 | 11 | 7 | 3127 | 100% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 07 | 12 | 10 | 2700 | 81.8% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 08 | 33 | 18 | 5009 | 81.8% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 09 | 12 | 8 | 2527 | 77.8% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 10 | 11 | 9 | 2112 | 80% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 11 | 16 | 12 | 2495 | 83.3% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 12 | 33 | 26 | 2137 | 84.6% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 13 | 16 | 16 | 2432 | 81.3% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 14 | 25 | 18 | 4168 | 72.2% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 15 | 13 | 9 | 1773 | 90.9% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 16 | 7 | 6 | 3552 | 66.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 17 | 14 | 9 | 3777 | 90% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 18 | 11 | 9 | 2880 | 55.6% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 20 | 5 | 5 | 1324 | 100% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 21 | 5 | 5 | 3466 | 100% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 22 | 11 | 7 | 2179 | 85.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 23 | 5 | 5 | 2196 | 60% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 24 | 11 | 7 | 2994 | 85.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 25 | 7 | 6 | 4016 | 83.3% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 27 | 10 | 7 | 3077 | 100% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 28 | 12 | 9 | 3654 | 72.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 29 | 16 | 10 | 6376 | 61.5% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 30 | 9 | 7 | 3625 | 87.5% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-26 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 38 | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 39 | 8 | 5 | 3334 | 66.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 40 | 16 | 7 | 2228 | 81.8% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 41 | 3 | 3 | 6728 | 33.3% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 42 | 5 | 4 | 9879 | 50% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 43 | 3 | 2 | 7866 | 50% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 44 | 13 | 8 | 5463 | 87.5% | 0 | 1 | 978 |
| 2026-12-26 11:20 IST | 45 | 8 | 7 | 4812 | 62.5% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 46 | 5 | 5 | 1538 | 100% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 47 | 8 | 4 | 4034 | 75% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 48 | 8 | 4 | 5280 | 75% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 49 | 3 | 3 | 2072 | 66.7% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 50-local-myths voiced (~24h) | 5 | 4 | 3390 | 75% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 51-reels-stuck voiced, Instagram pillar (~18h) | 15 | 10 | 2810 | 81.8% | 0 | 0 | 978 |
| 2026-12-26 11:20 IST | 52-gmail-spam voiced, email pillar (~14h) | 5 | 3 | 1998 | 80% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-27 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 38 | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 39 | 8 | 5 | 3334 | 66.7% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 40 | 16 | 7 | 2228 | 81.8% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 41 | 3 | 3 | 6728 | 33.3% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 42 | 5 | 4 | 9879 | 50% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 43 | 3 | 2 | 7866 | 50% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 44 | 13 | 8 | 5463 | 87.5% | 0 | 1 | 978 |
| 2026-12-27 11:20 IST | 45 | 8 | 7 | 4812 | 62.5% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 46 | 5 | 5 | 1538 | 100% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 47 | 8 | 4 | 4034 | 75% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 48 | 8 | 4 | 5280 | 75% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 49 | 3 | 3 | 2072 | 66.7% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 50 | 6 | 5 | 2887 | 80% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 51 | 16 | 11 | 2663 | 83.3% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 52 | 6 | 4 | 1919 | 83.3% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 53-ai-seo-vs voiced, AI search (~24h) | 6 | 4 | 3678 | 60% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 54-jam-study voiced, psychology case breakdown (~18h) | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2026-12-27 11:20 IST | 55-speed-quiz voiced, website quiz (~14h) | 12 | 8 | 2511 | 87.5% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 35 | 17 | 10 | 6948 | 61.5% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 36 | 15 | 7 | 8578 | 75% | 0 | 1 | 978 |
| 2026-12-28 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 38 | 10 | 7 | 5101 | 85.7% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 39 | 8 | 5 | 3334 | 66.7% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 40 | 16 | 7 | 2228 | 81.8% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 41 | 3 | 3 | 6728 | 33.3% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 42 | 5 | 4 | 9879 | 50% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 43 | 3 | 2 | 7866 | 50% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 44 | 13 | 8 | 5463 | 87.5% | 0 | 1 | 978 |
| 2026-12-28 11:20 IST | 45 | 8 | 7 | 4812 | 62.5% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 46 | 5 | 5 | 1538 | 100% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 47 | 8 | 4 | 4034 | 75% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 48 | 8 | 4 | 5280 | 75% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 49 | 3 | 3 | 2072 | 66.7% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 50 | 6 | 5 | 2887 | 80% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 51 | 16 | 11 | 2663 | 83.3% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 52 | 6 | 4 | 1919 | 83.3% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 53 | 6 | 4 | 3678 | 60% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 54 | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 55 | 14 | 10 | 3277 | 70% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 56-trial-reels voiced, Instagram framework (~24h) | 88 | 80 | 2585 | 88.6% | 0 | 1 | 978 |
| 2026-12-28 11:20 IST | 57-copy-rewrite voiced, copy before/after (~18h) | 5 | 3 | 2447 | 100% | 0 | 0 | 978 |
| 2026-12-28 11:20 IST | 58-decoy-price voiced, pricing study (~14h) | 104 | 89 | 6680 | 59.6% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 37 | 23 | 13 | 5597 | 70.6% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 44 | 13 | 8 | 5463 | 87.5% | 0 | 1 | 978 |
| 2026-12-29 11:20 IST | 51 | 16 | 11 | 2663 | 83.3% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 52 | 6 | 4 | 1919 | 83.3% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 53 | 6 | 4 | 3678 | 60% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 54 | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 55 | 14 | 10 | 3277 | 70% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 56 | 90 | 81 | 2599 | 87.5% | 0 | 1 | 978 |
| 2026-12-29 11:20 IST | 57 | 10 | 7 | 4486 | 75% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 58 | 124 | 103 | 7113 | 57.7% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 59-because-quiz voiced, study quiz (~24h) | 140 | 118 | 8939 | 37.5% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 60-towel-proof voiced, study this vs that (~18h) | 15 | 14 | 5877 | 64.3% | 0 | 0 | 978 |
| 2026-12-29 11:20 IST | 61-music-wine voiced, study myth vs fact (~14h) | 2 | 2 | 1803 | 100% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 54 | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 56 | 90 | 81 | 2599 | 87.5% | 0 | 1 | 978 |
| 2026-12-30 11:20 IST | 57 | 10 | 7 | 4486 | 75% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 58 | 124 | 103 | 7113 | 57.7% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 59 | 141 | 119 | 8935 | 37.2% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 60 | 18 | 16 | 5340 | 68.8% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 61 | 3 | 3 | 1397 | 100% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 62-head-start voiced, study before/after (~24h) | 20 | 10 | 11090 | 80% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 63-anchor-quiz voiced, study number quiz (~18h) | 51 | 47 | 5225 | 51% | 0 | 0 | 978 |
| 2026-12-30 11:20 IST | 64-button-test voiced, study case breakdown (~14h) | 2 | 2 | 1584 | 100% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 19 | 113 | 101 | 5740 | 49% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 26 | 114 | 108 | 5587 | 63.8% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 31 | 130 | 104 | 5368 | 60.2% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 54 | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 56 | 90 | 81 | 2599 | 87.5% | 0 | 1 | 978 |
| 2026-12-31 11:20 IST | 58 | 124 | 103 | 7113 | 57.7% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 59 | 141 | 119 | 8935 | 37.2% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 60 | 18 | 16 | 5340 | 68.8% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 61 | 3 | 3 | 1397 | 100% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 62 | 20 | 10 | 11090 | 80% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 63 | 97 | 88 | 5708 | 52.7% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 64 | 8 | 8 | 1271 | 100% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 65-two-signs voiced, study this vs that, guess opener (~24h) | 181 | 160 | 9587 | 29.4% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 66-default-box voiced, study myth vs fact, guess opener (~18h) | 118 | 107 | 7853 | 41.1% | 0 | 0 | 978 |
| 2026-12-31 11:20 IST | 67-mug-quiz voiced, study number quiz (~14h) | 15 | 13 | 6446 | 69.2% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 54 | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 58 | 124 | 103 | 7113 | 57.7% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 59 | 141 | 119 | 8935 | 37.2% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 60 | 18 | 16 | 5340 | 68.8% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 62 | 20 | 10 | 11090 | 80% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 63 | 97 | 88 | 5708 | 52.7% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 64 | 8 | 8 | 1271 | 100% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 65 | 181 | 160 | 9587 | 29.4% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 66 | 118 | 107 | 7853 | 41.1% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 67 | 18 | 16 | 6044 | 68.8% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 68-plan-prompt voiced, study before/after, guess opener (~24h) | 10 | 9 | 1875 | 88.9% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 69-price-placebo voiced, study this vs that, guess opener (~18h) | 129 | 118 | 8046 | 43.6% | 0 | 0 | 978 |
| 2027-01-01 11:20 IST | 70-one-option voiced, study myth vs fact, guess opener (~14h) | 6 | 6 | 2650 | 83.3% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 54 | 122 | 103 | 8121 | 39% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 58 | 124 | 103 | 7113 | 57.7% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 59 | 141 | 119 | 8935 | 37.2% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 60 | 18 | 16 | 5340 | 68.8% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 62 | 20 | 10 | 11090 | 80% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 63 | 97 | 88 | 5708 | 52.7% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 64 | 8 | 8 | 1271 | 100% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 65 | 181 | 160 | 9587 | 29.4% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 66 | 118 | 107 | 7853 | 41.1% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 67 | 18 | 16 | 6044 | 68.8% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 68 | 10 | 9 | 1875 | 88.9% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 69 | 137 | 126 | 7790 | 43.2% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 70 | 7 | 7 | 2407 | 85.7% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 71-penny-quiz voiced, study number quiz, slot 1 (~24h) | 16 | 11 | 5729 | 72.7% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 72-hard-font voiced, study before/after, slot 2 (~18h) | 4 | 2 | 1429 | 100% | 0 | 0 | 978 |
| 2027-01-02 11:20 IST | 73-cold-hand voiced, study this vs that, slot 3 (~14h) | 130 | 115 | 8277 | 38.3% | 0 | 0 | 978 |

Learning (2026-12-09): reel 01 held viewers 6.5s of 25s on average and half skipped early. Applied to video 04: hook text on screen at frame 0 (no fade from empty), first payoff by 3s, 20s total. Keep testing shorter runtimes with an early payoff.

Learning (2026-12-10, small samples so treat as direction, not proof): reels reach 6 to 22 accounts each vs 2 to 6 for the account's recent image posts, so the format is getting wider distribution. But retention is weak: skip rate 50% to 91%, 0 saves, 0 shares, followers 977 to 976. Video 04 got the most reach (22) and the worst skip rate (90.9%, 2.4s avg watch): its opening frame was a static block of text, which likely reads as an image and gets swiped. Applied to video 07: a big moving word slam visible from frame 0, hook of 6 words or fewer, 18s. Next test: compare 07's skip rate against 04. If motion hooks win, retrofit openings for queued videos.

Learning (2026-12-11, still tiny samples): the motion hook test is inconclusive. 07 (STOP slam at frame 0) skipped 85.7% vs 04's 92%, avg watch 2.7s vs 2.3s: a small gain, not a fix. Every reel from 03 to 07 now sits at 78% to 100% skip and under 4.2s avg watch, while 01 (a website scan demo) still holds the best watch time (9.3s) and lowest skip (50%). Reach stays 6 to 25, so distribution is not the bottleneck; the first 3 seconds are. Two tests queued: 09 shows a mock search result UI by 4.4s (closer to 01's demo style, though it still opens on a headline), and 10 is a 10s loop to see if a short runtime lifts watch time and completion. Followers 976 to 977.

Learning (2026-12-12): 08 (checklist countdown, numbered 3/2/1) is the best performer since 02: most views of any reel (32), 5.2s avg watch, reach 17, in its first day. The two format tests from 2026-12-11 did not win so far: 09 (mock UI demo after a headline) 1.9s avg watch, and 10 (10s loop) 1.9s avg watch with 85.7% skip, so a shorter runtime alone does not lift watch time (both under 24h live, recheck tomorrow). Pattern across 01, 02, 08 (the three best watch times): each promises a concrete payoff structure up front (a scan result, myth vs fact pairs, 3 numbered rules). Applied to 13: numbered 3/2/1 countdown with the first number on screen and moving at frame 0, and a CTA asking for sends (Mosseri names sends per reach as a top signal for reaching non followers). Followers 977 to 978. Still 0 saves and 0 shares across all 10 reels.

Learning (2026-12-13): 12 (live counter, a number moving at frame 0) pulled 31 views and reach 24 in under a day, second only to 08 (32), but its avg watch is 2.1s, so the number hook wins the impression, not the watch. 13 (countdown, same family as 08) did not repeat 08: 8 views, 1.1s avg watch after ~14h. Views and watch time are not moving together: the most viewed reels (08, 12, 04) all open on a number; the best watch times (01, 02) are the original 25s reels with a demo and myth pairs. No format has lifted skip rate below 70% yet, and saves, shares and comments are still 0 on all 13 reels, so no reel has earned a winner label. Followers flat at 978. Applied to 16: a "try this now" typing tutorial (text being typed in a search box at frame 0, which the viewer can repeat), testing whether a usable action holds watch time better than a stat.

Learning (2026-12-14): no new performance data today (insights API returned zeros, see snapshot note). Applied the 2026-12-13 direction to 19: a guess the number quiz, so a number question sits on screen at frame 0 (the hook family that wins views) and the answer is withheld for 3s per question behind a draining timer (a payoff the viewer has to stay for, testing watch time). CTA asks for a score in the comments, testing whether a low effort reply breaks the 0 comments streak.

Post skipped (2026-12-14 slot 1): 17-gbp-complete rendered fine (4.4MB) but INSTAGRAM_POST_IG_USER_MEDIA returned Instagram API error 500 twice ("An unexpected error has occurred"). Skipped per the fail twice rule; 17 stays first in the queue for slot 2.

Learning (2026-12-14 slot 2, from the 16:45 IST snapshot): 14 (myth vs fact, 15s) reached 23 views and 4.0s avg watch with 75% skip after ~25h, the best combination of the new reels and 2s above 12 (32 views, 2.1s). 16 (typing tutorial) holds 3.5s avg watch but only 5 views so far. 15 (teardown) is weakest: 1.8s, 88.9% skip. Likes now 1 to 2 on most reels; comments, shares and saves still 0 everywhere, followers 978. Applied to 20: a second myth vs fact (Google Ads), same structure as 14, MYTH stamp at frame 0. Pausing teardown after one try.

Learning (2026-12-14 slot 3): no new pull (slot 2 snapshot is today's). Countdown 08 still leads views (32, tied with 12) and holds 5.2s avg watch, the best watch of any number hook reel, while 13 (the only other countdown) stalled at 13 views, 1.9s. One repeat is not enough to judge the format, so 21 retests the countdown with a different topic (Google review rules) and the same 08 structure: motion hook at frame 0, 6 word headline, 3/2/1 cards with one source line.

Learning (2026-12-15): 16 (typing tutorial) now has the lowest skip rate of any reel since 01 (60%) and 3.9s avg watch, but only 6 views; 17 (progress bar) reached 13 views and 4.0s avg watch in ~13h, the best first half day watch time since 14. 18 (Lighthouse demo, 22s) is slow so far: 6 views, 3.0s after ~9h. Views still cluster on number hooks (08 and 12 at 32 each); watch time now leans to usable how to content (16, 17, 14 all near 4s). Followers flat at 978 for 4 days, and comments, shares and saves still 0 on all 18 reels, so no winner. Applied to 22: a second typing tutorial (Google's Ads Transparency Center, a free tool the viewer can open right away), testing whether 16's low skip rate repeats with a competitor research hook.

Learning (2026-12-15 slot 2): no new pull (slot 1 snapshot is today's). 12 (live counter) is still tied with 08 for the most views (32) but its 2.1s watch says the number alone does not hold people. 23 reuses the counter hook and adds what the 4s watch reels (14, 16, 17) share: a concrete thing to do next (3 example questions the viewer can map to their own business).

Learning (2026-12-15 slot 3): no new pull. 17 (progress bar) had the best first half day watch of the week (4.0s at ~13h), so 24 reuses the progress bar with a local search topic: a 24 hour clock fills from frame 0 and unlocks two Google figures, testing whether the format holds watch with a different subject. Queue after this run: 22 tutorial, 23 counter, 24 progress bar.

Learning (2026-12-16): 19 (guess the number quiz) is the clear outlier: 112 views, reach 100, 5.8s avg watch and 49.5% skip after ~24h, 3.5x the previous best views (32) and the first reel ever under 50% skip. It combines the two things the data kept pointing at: a number question on screen at frame 0 (wins impressions) and a withheld answer behind a 3s timer (holds watch). Still 0 comments despite the CTA asking for a score, 0 shares and saves, followers flat at 978, so this is one reel's result, not a proven format; the test is whether a second quiz repeats it. 20 (myth vs fact, Ads) and 21 (countdown) are weak so far: 3 views each and 100% skip at under 18h. Applied to 25: quiz #2 with the same structure and three new questions (GBP description limit, Search Console data window, RSA headlines).

Learning (2026-12-16 slot 2): no new pull. To test whether 19's result comes from the quiz mechanic or from its topic, 26 keeps the mechanic (question at frame 0, 3s timer, green reveal) but changes the question type to a two option "which one would Google pick?" with real Google doc examples, and varies which position is correct so the answer is not predictable. 25 (quiz #2, same as 19) is already queued, so the next few days compare quiz #1, quiz #2 and the A/B variant.

Learning (2026-12-16 slot 3): no new pull. 25 and 26 (quiz variants) are already queued, so 27 avoids a third quiz in a row and goes back to myth vs fact (14 holds 4.0s avg watch) with the topic moved to Instagram itself (hashtags and reposting), testing whether a platform native topic lifts reach for an Instagram audience. 20 (myth vs fact on Google Ads) was weak in its first day, so this also checks whether the topic or the format was the problem.

Learning (2026-12-17): 19 stopped at 112 views (no change in the last 24h), so its lift came in one burst, most likely one wider distribution test that it passed, not steady growth. The reels posted since (20 to 24) are back to 3 to 10 views each, so 19's reach did not carry over to the account. Watch time on the newest reels is decent on small samples: 24 (progress bar) 5.5s avg watch after ~14h, second only to 01/02/19, and 23 (counter) 33% skip on 3 views (too few to read). Followers still flat at 978 for 6 days; comments, shares and saves still 0 across all 24 reels. Applied to 28: a new "red pen rewrite" format (a flawed Google profile description on screen at frame 0, problems struck through one by one, then the fixed version), keeping the frame 0 tension plus withheld payoff pattern behind 19 and 24.

### 2026-12-17 slot 2: new format, client DM chat (29-client-dms)
- Why: the last 3 posts were progress bar (24), quiz (25), A/B (26); queued 27/28 are myth vs fact and red pen. Only reel 19 (quiz, an interactive "answer before the reveal" format) broke out of single digits, so 29 keeps the withheld payoff mechanic but in a chat UI: the question bubble is on screen at frame 0 and typing dots delay the answer about 2s.
- Questions are framed as generic "business owner asks", not quotes from real Kryvex clients (anti-fabrication). All 3 answers use Google's own wording: no #1 guarantee and 4 months to a year (Do you need an SEO?), pages found automatically by crawlers (How Search works).
- Watch next: does a chat UI hold avg watch above the 4 to 6s range the non-quiz formats sit in?

### 2026-12-17 slot 3: new format, fill the blank slot reel (30-ig-slots)
- Why: last 3 posts were quiz (25), A/B (26), myth vs fact (27); queued 28/29 are red pen and chat thread. Reel 19 (quiz) is still the only reel past 100 views, so 30 keeps "guess before the reveal" but swaps the layout: a sentence with a "? ? ?" blank at frame 0, then a slot reel spins and decelerates onto the answer (about 2.2s of withheld payoff per round).
- First preview showed a wrong option ("2 min") in the blank at frame 0, which would have been the thumbnail; fixed to "? ? ?" before committing.
- Facts: Reels limit raised from 90 seconds to 3 minutes (Mosseri, Jan 2025, via Engadget/Business Today); trial reels go to non-followers first and can be auto-shared to followers based on views in the first 72 hours (Instagram Creators blog / Meta Newsroom, Dec 2024).

### 2026-12-18 slot 1: 26 matched 19, quiz #3 queued (31-quiz-3)
- Snapshot 2026-12-18 11:20 IST: 26-google-picks (A/B "which would Google pick?") reached 113 views, reach 107, 5.6s avg watch, 63.5% skip in ~18h, level with 19 (112 views). These two interactive "pick an option" reels on technical Google Search facts are the only ones past 100 views; no other reel has passed 32. 25-quiz-2 (same quiz layout, GBP/Search Console/Ads facts) has only 6 views after ~24h, so this is not proof the layout alone works; topic (Google Search technical facts) may matter as much. Followers 977 (978 yesterday). Shares, saves, comments still 0 on every reel.
- Applied: 31 is quiz #3, back on technical Google Search facts like 19 and 26 (meta description length, sitemap URL limit, sitemap index files), correct options varied (c, b, a). If 31 also passes 100, weight the mix toward Search fact quizzes; if it lands near 25, topic or timing is the variable.

### 2026-12-18 slot 2: A/B #2 queued (32-google-picks-2)
- Why: 26 (A/B) reached 113 views in ~18h, level with 19 (quiz); A/B is not in the last 3 posts (27 myth vs fact, 28 red pen, 29 chat). 32 keeps the 26 layout and Google Search Central topic area: keyword-stuffed vs descriptive title, boilerplate vs unique titles, rel=canonical vs robots.txt for duplicates. Correct options a, b, a.
- Accuracy: a planned "JSON-LD vs Microdata" round was dropped after research: Google's structured data intro now says JSON-LD is generally advised but Microdata and RDFa are fully supported, so a single "right" pick would mislead.
- With 30 (slot reel), 31 (quiz #3) and 32 (A/B #2) queued, the next 3 posts test whether the interactive pick format repeats past 100 views.

### 2026-12-18 slot 3: new format, spot the mistake code review (33-spot-bug)
- Why: last 3 posts after 30 are red pen (28), chat (29), slot reel (30); quiz and A/B are already queued (31, 32). 33 keeps the "answer before the reveal" mechanic and the technical Google Search topic of the only two reels past 100 views (19, 26), in a new layout: a robots.txt or HTML head snippet on screen at frame 0, a 3s timer, then the wrong line lights red with the fix.
- Rounds: Noindex line in robots.txt (unsupported since Sept 1 2019), Disallow used to hide a page (robots.txt is not a way to keep pages out of Google), relative rel=canonical (Google recommends absolute URLs). All snippets are example.com illustrations.

### 2026-12-19 slot 1: 26 stalled, slot reel failed at frame 0, true/false queued (34-true-false)
- Snapshot 2026-12-19 11:20 IST: 26 flat at 113 views (no growth in 24h, same stall pattern as 19 after its first day). 27 to 30 at 6 to 10 views each. 30 (slot reel) is the clearest miss so far: 1.09s avg watch, 100% skip; its frame 0 was a long serif sentence with a small "? ? ?" box, so viewers had nothing to react to in the first second. 29 (chat) held 4.6s avg watch on 10 views. Followers 978 (+1 vs yesterday). Shares, saves, comments still 0 on every reel.
- Applied: 34 is rapid fire TRUE or FALSE (new format, not in the last 3: 29 chat, 30 slot, 31 quiz). One short statement in big type plus two big TRUE/FALSE chips at frame 0, a 2.2s timer, then the stamp; 4 rounds in 18s, all technical Google Search facts like 19/26. Next watch: whether 31 (quiz #3, posted today) and 32 (A/B #2) repeat the 100+ pattern.

### 2026-12-19/20: OWNER DIRECTION CHANGE, explainer style (35-maps-explainer)
- Owner, 2026-12-19: these text-card reels are not generating engagement (best is ~100 views); make more engaging explainer videos with animation graphics, and use a face if needed. Data agrees: 30 reels, median ~11 views, 0 shares/saves/comments total, followers 977 to 978 over 10 days.
- Diagnosis: every reel so far was silent text over a generated music bed, aimed at marketers (sitemap limits, robots.txt) rather than the business owners who buy. No voice, no face, no character.
- New standard from 35 on: (1) topic is a business owner problem ("why your competitor shows first on Maps"), (2) animated scene graphics that illustrate each point (map pins, search bar, radius ring, review counter), (3) big word-by-word kinetic captions with highlighted keywords, (4) full hook readable at frame 0, (5) caption ends with a low-effort comment prompt ("comment 1, 2 or 3").
- OWNER DECISIONS (answered 2026-12-20): presenter = AI avatar via HeyGen (owner connecting a HeyGen account through Composio; Instagram "AI info" label required on every avatar reel); voiceover = English; topics = business owner problems; old-style 32/33/34 = post as fillers on slots where no new explainer is ready. Until HeyGen is active, explainers ship as animated graphics + English ElevenLabs voiceover + kinetic captions.
- Earlier note (2026-12-19), kept for history: pending owner decisions were whose face presents (owner on camera / HeyGen AI avatar, which needs the owner's paid HeyGen connection and an AI label / animated character), voiceover language (Hinglish / English), and voiceover itself (ElevenLabs via Composio instant account, about $0.03 per 25s video; the first attempt sat on an approval prompt and did not run).
- Queue: 32, 33, 34 are old-style text cards; held behind new-style explainers until the owner decides, not deleted.

Learning (2026-12-20): slot 1's insights pull ran but its log write was lost to a worker restart, so slot 2 records the numbers it kept (other columns marked not recorded, nothing estimated). 31 (quiz #3) reached 125 views and 103 reach in ~24h, the third Google Search interactive reel past 100 (19 quiz 113, 26 A/B 114, 31 quiz 125); every other format stays under ~32. Shares, saves, comments still 0 everywhere, followers flat at 978. Read: the Search quiz/A/B mechanic is the only repeatable reach driver so far. 35 (first explainer v2) is too new to read. Slot 2 posts 36 (part 2 of 35, closing its open loop the same day) instead of filler 32; slot 1 never posted 32 (its post call was interrupted), so 32 stays at the head of the fillers.

Learning (2026-12-20 slot 2): 37 merges the two signals: the quiz mechanic (3 options at frame 0, green reveal), which is the only format past 100 views (19, 26, 31), with the owner's explainer direction (business owner problem, animated phone, kinetic captions). Topic: a slow website, with a real free tool CTA. Caught on preview: a counter climbing from 32 to 123 showed in between values like +58% at 5s that no source supports, so the number now jumps straight to +123% when the timer hits 10s.

Learning (2026-12-20 slot 3): 38 is a new verdict quiz (stamp reveal), not used in the last 3 posts (35, 36 explainers; 37 number quiz). It keeps the frame 0 question and timer that drove 19/26/31, moves the topic to profile mistakes business owners actually make, and varies the answer (not allowed, not allowed, allowed).

Learning (2026-12-21): first real read on the new explainer style. Views are still low (35: 15, 36: 12, 37: 18 at 14 to 24h, same band as most older reels), but avg watch is the best block the account has had: 36 10.5s (on a 24s reel), 35 7.1s, 37 6.2s, versus 5.4 to 5.7s for the quiz reels that reached 100+ (19, 26, 31) and 1.3 to 4s for most old-style text reels. So the explainer style holds people; it has not yet won distribution. Likes 0 to 2, comments, shares, saves still 0 everywhere, followers 978 (flat 2 weeks). Applied: 38 (posting now) and 39 put the frame 0 quiz question (the distribution signal) inside the explainer visual and caption style (the retention signal). 39 is an A/B on Google Ads money questions business owners ask: does the top bid win, can Google overspend a daily budget, is the month capped.

Learning (2026-12-21 slot 2): 40 goes back to the problem to fix explainer (not in the last 3 posts: 37 number quiz, 38 verdict quiz, 39 A/B), the style with the best avg watch so far (36 10.5s, 35 7.1s). Frame 0 shows the problem state on screen ("Your site: nowhere" under example results) so the hook is visual as well as in the caption.

Studio note (2026-12-21): never upload until the render log line "wrote out/NN.mp4" is present; a wait loop that times out must stop, not fall through to the upload. A partial MP4 gets a container that sits IN_PROGRESS forever.

Learning (2026-12-21 slot 3): 41 is a guess the number quiz (last used in 37, not in the last 3 posts) on a topic for service businesses, with an animated map carrying each answer (chips counting to 20, a drive time ring, a crossed radius). Caught on preview: answer boxes used ids o1/o2, which brand.js owns for its ambient orbs, so they rendered blank and glowing; renamed. Rule extended: never use ids grid, bg, o1, o2 or bar.

Learning (2026-12-22): first save on any reel this routine has posted: 36-maps-fixes (explainer v2, part 2) now has saved 1, after 0 saves across reels 01 to 35. 36 also keeps the best avg watch of the new block (8.6s on 15 views). The quiz shells applied to owner topics did not reproduce the 100+ view runs: 37 23 views, 38 10, 39 7, 40 15 at 14 to 41h; 19/26/31 stay at 113/114/129. Watch on 40 (explainer, 2.3s, 80% skip) is the weakest of the new block; its frame 0 is a busy phone screen with small text, versus 36's single bold card. Applied: 42 (myth vs fact card flip, now voiced) uses one big card per round with large type, and from 41 on every reel has a voiceover, the first change in the audio track since the account started. Followers 978, still flat.

Learning (2026-12-23): first read on the voiced reels. Retention is the best the account has had: 42 (myth vs fact) 11.6s avg watch and 50% skip, 43 (red pen) 7.9s and 50%, 41 (map quiz) 6.7s and 33.3% skip (lowest skip rate of any reel). Unvoiced reels sit at 55 to 100% skip. But reach is the lowest yet: 41 3 views, 42 5, 43 3 at 14 to 24h, so Instagram has not pushed them past a first tiny test audience. Read: the voice holds the few people who see it; the hook still is not winning the first distribution test. Samples are 2 to 4 accounts, so this is direction only. Applied to 45: A/B mechanic (26's format, 114 views) with the voice, question spoken in the first second. Followers 978, unchanged.

Learning (2026-12-24): 44 (voiced explainer, Google Ads money leaks) got the second save ever (saved 1) and the most views of the voiced reels so far (13 views, 8 reach, 5.5s watch) at ~24h. Both saves are explainers on a money or customer problem (36, 44), so practical how-to keeps earning saves. 46 (myth vs fact on SEO myths) was the weakest: 5 views, 1.5s watch, 100% skip; the same format on reviews (42) held 9.9s, so the topic (SEO jargon: meta keywords, duplicate content) likely lost viewers, not the format. 45 (A/B URLs) 8 views, 4.8s. Applied: keep owner-money topics (ads, reviews, profile) over SEO jargon; 48 is a number quiz on Google profile limits. Followers 978, unchanged.

Learning (2026-12-25): reach keeps falling. 47 8 views, 48 7, 49 2 at 14 to 24h; followers flat at 978 for 2+ weeks. Retention on voiced reels stays better than old unvoiced ones (48 7.0s, 47 4.0s), so the problem is distribution and topic pull, not watching. Instagram's own guidance says reels that are majority text are shown less, which describes most of our reels: on screen text is the main visual. Applied: owner's 2026-12-25 variety rules (new pillars, Google paused), 51 is an Instagram pillar mistakes list. Next: less text per frame, more motion and visuals, and study @dunk.agency once access is available.

Learning (2026-12-26): first read on the new variety rotation. 51 (Instagram pillar, "Reels stuck at 100 views?") got 15 views and 10 reach at ~18h, the most of any reel since 44 and 3x the Google reels before it (49 3 views, 50 5). Its watch time is short (2.8s) and skip is 81.8%, so the hook pulled people in but the body didn't hold them. 52 (email checklist) 5 views at ~14h, too early to read. One reel is not a trend; keep the rotation and watch whether the Instagram/social pillar keeps reaching more people. Followers 978, unchanged.

Learning (2026-12-27): 54-jam-study (a real study told as a story: 24 jams vs 6, with a reveal) got 122 views and 103 reach in ~18h, 8.1s average watch time and a 39% skip rate. That's the most views on any reel in this account's history (the previous best was 31 at 130 views after weeks), the lowest skip rate of any reel with real reach, and the second longest watch time. Every other reel since 19 has stayed under 25 views. What's different about 54: a famous, surprising study (not a platform rule), a guess first question in the hook, very few words on screen (jars, then 2 bars), and a counterintuitive twist. Action: make the next ~3 videos in this style (real, well known study or experiment, visual first, a reveal), across different pillars, and check whether it repeats before calling it a winner. This snapshot pulled only reels 19 onward (01 to 18 and 20 to 30 have been flat for weeks). Followers 978, unchanged.

Learning (2026-12-28): the study pattern repeated. 58-decoy-price (real experiment, guess first, reveal) reached 104 views and 89 reach at ~14h, with 6.7s average watch and 59.6% skip. That's the second reel in a row in this style to pass 100 views, and the 2026-12-27 test bar was 15. 56-trial-reels also got reach (88 views, 80 reach, 1 save) but didn't hold people: 2.6s watch, 88.6% skip. 57-copy-rewrite, a practical before/after, sat at 5. Decision per the weekly entry: the real study/experiment pattern (54, 58) becomes the default for most videos. Keep one practical explainer a day for variety, and keep checking whether 59 (a quiz version of the pattern) holds up too. Followers still 978: the reach isn't turning into follows yet, so end cards should give a clear reason to follow (a series promise) instead of only a comment prompt.

Learning (2026-12-29): 59-because-quiz is the new best reel: 140 views, 118 reach, 8.9s average watch, 37.5% skip at ~24h. That makes 3 of the 4 study reels so far past 100 views (54 122, 58 124, 59 140). The exceptions: 60-towel-proof has 15 views at ~18h (5.9s watch, so the people who saw it watched), and 61-music-wine has 2 at ~14h. 60 and 61 are also the first two with the new follow series end card, but the end card only shows after 18s, so it can't explain low reach in the first hours. More likely the first second: 54, 58 and 59 each open on one big, simple visual with a direct question (jars, price list, a quote and a ?), while 60 opens on two dimmed, text-heavy signs. Action: keep the study pattern; open on ONE bold visual and a question in the first second; keep the follow end card for now and recheck 60 and 61 at ~48h before judging. Followers 978, still flat.

Learning (2026-12-30): the number quiz is the clearest repeat winner. 59-because-quiz reached 141 views and 63-anchor-quiz has 51 at ~18h, the best of the last 5 posts; 55 (speed quiz) was the only quiz that flopped. Formats that reveal the result without asking the viewer to guess first (60 this vs that 18, 61 myth vs fact 3, 64 case breakdown 2 at ~14h) are low so far. 62-head-start has only 20 views but an 11.1s average watch, the longest on the account: the people who saw it watched almost all of it, so the content held and the opening didn't win distribution. Action: open EVERY format with a guess prompt in the first second ('Guess which...', 'What would you pay...'), not just quizzes; give the number quiz a slot every day; keep the study pattern. Followers 978, still flat.

Learning (2026-12-31): the guess question opener works across formats, not just quizzes. 65-two-signs (this vs that, opening 'Which sign made more people steal?') is the new best reel: 181 views, 160 reach, 9.6s average watch, 29.4% skip (the lowest skip rate yet) at ~24h. 66-default-box (myth vs fact, opening 'Guess: does a pre-ticked box change answers?') has 118 at ~18h. Compare the same formats without a direct question opener: 60 this vs that 18, 61 myth vs fact 3. 63-anchor-quiz kept growing to 97. 64 (case breakdown, opening a plain question but with a dense button visual) is still at 8. Action: every reel opens on a 'Which...?' or 'Guess...' question with ONE big visual, any format. Shares and saves are still 0 and followers flat at 978, so views alone aren't converting: next step, test a caption CTA that asks viewers to comment their guess.

Learning (2027-01-01): posting slot now looks like the biggest single factor. Study reels 54 to 70 (views at the latest snapshot), by slot: slot 1 (~11:25 IST) 90, 141, 20, 181, 10, median 90; slot 2 (~16:50 IST) 122, 10, 18, 97, 118, 129, median 107.5; slot 3 (~21:19 IST) 14, 124, 3, 8, 18, 6, median 11. Five of six slot 3 reels stayed under 20 views even with the guess opener (67 mug quiz 18, 70 one option 6), while the same formats in slots 1 and 2 reached 97 to 181. 69-price-placebo (slot 2) has 129 at ~18h. Caveat: only 6 data points per slot, and the account may simply get one distributed reel per day; still, slot 3 is the weakest by a wide margin. Recommendation for the owner: move slot 3 from ~21:19 IST to a daytime time (for example ~14:00 IST), or drop to 2 reels a day; not changed without owner approval, since the schedule is the owner's call. Shares, saves and comments are still 0 across all reels, including the two with a comment CTA (68, 69), and followers are flat at 978.

Learning (2027-01-02): yesterday's slot 3 theory does not hold up. 73-cold-hand was posted in slot 3 (~21:20 IST) and reached 130 views, 38.3% skip and 8.3s watch in ~14h, while the same day's slot 1 (71, 16 views) and slot 2 (72, 4 views) stalled. Across the last 7 days a clearer pattern is that roughly one study reel per day breaks out (100+ views) and the other two stay under 20, whichever slot it lands in: 12-29 59, 12-30 63 and 66, 12-31 65 and 69, 01-01 73. What the breakouts share so far: a concrete, physical hook you can picture in one frame (three-thieves sign, cold water, 52 anchor keyboard, default box), plus an A or B choice. The ones that stalled lean on abstract or copy-only visuals (72 font card, 70 loan table, 68 calendar prompt, 64 button grid). Withdrawn: the recommendation to move slot 3; no schedule change is needed on current data. Next: keep every opener to one concrete physical scene, and keep the A or B question. Comments and shares are still 0 on every reel, followers flat at 978.

Voiceover (2026-12-21, owner asked for voiced videos): options checked. HeyGen connected but its API wallet is $0. Porter audio is a paid add-on (premium_required). Composio ElevenLabs instant works at $0.08 per 1,000 characters (about $0.03 per reel) but the Composio wallet is empty. Piper (open source TTS, voice en_US-ryan-high) runs free in the workbench: pip install piper-tts, voice files from huggingface.co/rhasspy/piper-voices, a 210 character test rendered 12.7s of clear English. Plan from the next slot: every new reel gets a Piper voiceover, one clip per caption line placed at that line's start time (ffmpeg adelay + amix over the quieter music bed) and written to videos/NN/audio.m4a before render.py runs; caption windows are sized to the spoken clip lengths. Switch to ElevenLabs or HeyGen once credit exists.

Voiceover LIVE (2026-12-21, owner chose the free voice): render.py now voices any scene that sets window.VO = [[start, end, caption, spoken text], ...] with Piper (voice en_US-ryan-high, auto downloaded), one clip per line at its start time, mixed over the music bed at 35% with a limiter. Workbench setup adds `pip install -q piper-tts`. Before committing a new scene run `python3 render.py videos/NN --vo-check` locally (needs PIPER_VOICE pointing at a downloaded model) and fix any line marked TOO LONG by shortening the spoken text or widening its caption window. Spoken text spells numbers as words (Twenty, two hours) so Piper reads them naturally. Every new reel from 41 on carries a voiceover; captions stay on screen for sound-off viewers.

## What's working (weekly, 2026-12-27, from the 2026-12-27 11:20 IST snapshot of reels 37 to 55)

Ranked by views (avg watch time, skip rate), reels posted this week (37 to 55), numbers from the snapshot above:
1. 54-jam-study, case breakdown of a real study, psychology: 122 views, 103 reach (8.1s, 39% skip), at ~18h.
2. 37: 23 views (5.6s, 70.6%).
3. 51-reels-stuck, Instagram mistakes list: 16 views (2.7s, 83.3%).
4. 40: 16 views (2.2s, 81.8%).
5. 44-ads-leaks: 13 views (5.5s, 87.5%), 1 save.
Everything else this week: 3 to 12 views. Longest watch times: 42 (9.9s, 5 views), 54 (8.1s), 43 (7.9s, 3 views), 41 (6.7s, 3 views).

Read: one clear outlier, 54, at roughly 5x the next best reel of the week. It's one data point, so it isn't a proven winner yet, but it's the only reel since 31 to break 25 views and it combined reach with low skip, which nothing else did. Platform rule explainers (Google, Meta, Gmail, Instagram rules) stayed at 3 to 16 views whatever the format. Followers flat at 978 all week.

Format mix for next week: about half the videos test the 54 pattern (a real, well known study or experiment, guess first hook, visual first, a reveal), across different pillars (58-decoy-price and 59-because-quiz are the first two tests); the other half keep the rotation of practical explainers. If 58 and 59 also beat 15 views at ~24h, make the study pattern the default; if they don't, 54 was topic luck (jam/choice) and go back to the rotation.

## What's working (weekly, 2026-12-20, from the 2026-12-20 21:20 IST pull of reels 14 to 36)

By views: 31-quiz-3 126, 26-google-picks 114, 19-seo-quiz 113, 14-seo-myths-2 25, 17-gbp-complete 14, 29-client-dms 14, 15-rsa-teardown 13, 35-maps-explainer 12, 18-read-lighthouse 11, 22-ad-spy 11, 24-near-me-day 11, 28-gbp-rewrite 11, 27-ig-myths 10, 36-maps-fixes 8, 16-site-search 7, 25-quiz-2 7, 30-ig-slots 7, 20-ads-myths 5, 21-review-rules 5, 23-new-searches 5.
By avg watch (36 excluded, 1h old and 2 reach, its 28.3s avg is replays on a tiny sample): 29 6.6s, 19 5.7s, 35 5.7s, 26 5.6s, 31 5.4s, 14 4.2s, 25 4.0s, 17 3.8s, 16 3.6s, 21 3.5s, 28 3.3s, 27 3.1s, 24 3.0s, 18 2.9s, 23 2.2s, 22 2.2s, 15 1.8s, 20 1.3s, 30 1.3s.
Read: three reels (19 quiz, 26 Google A/B, 31 quiz) took 353 of the 529 views these 20 reels have, and also hold 5.4 to 5.7s avg watch (near the top, with 29 at 6.6s and 35 at 5.7s); all three put a Google Search question with a withheld answer on screen at frame 0. Everything else sits at 5 to 25 views. Likes are 0 to 4 per reel; shares, saves and comments are 0 on every reel; followers flat at 978 all week. That is a reach pattern, not a proven winner: no format has converted a viewer into a follower or a comment yet.
Format mix for next week: lead with the quiz/A/B mechanic applied to business owner problems (37 speed quiz, 38 allowed or not allowed), keep the explainer v2 style for visuals and captions, post old-style fillers 32 to 34 only when no new video is ready. Drop: 10s loops, slot fill reels (30: 7 views, 100% skip), countdowns (21), myth vs fact on Ads (20). Retest the explainer once 35/36 have 48h of data. Voiceover still blocked (ElevenLabs no credit, OpenAI keys invalid, HeyGen not connected), so all reels stay caption-driven.

## What's working (weekly, 2026-12-13, from the 2026-12-13 11:20 IST snapshot of reels 01 to 13)

By views: 08 gmail-rules 32, 12 load-time 31, 04 web-vitals 28, 05 ad-glossary 23, 02 seo-myths 21, 03 maps-ranking 16, 11 gbp-name 13, 01 free-audit 11, 07 stop-homepage 11, 06 mobile-pov 10, 09 google-rewrites 8, 10 robots-trap 8, 13 ig-signals 8.
By avg watch: 01 9.3s, 02 6.4s, 08 5.2s, 03 4.1s, 06 3.3s, 07 3.0s, 04 2.3s, 12 2.1s, 11 2.1s, 10 1.9s, 09 1.9s, 05 1.5s, 13 1.1s.
Caveats: samples are 8 to 32 views per reel, the newest reels have had less time live, and saves, shares and comments are 0 on every reel, so there is no proven winner yet. Followers 977 to 978 across the week.
Direction only: reels that open on a number (08 countdown, 12 counter, 04 quiz) collect the most views; the 25s originals with a demo or myth pairs (01, 02) hold attention longest. Format mix for next week: keep number hooks for reach, pair them with a longer demo or myth payoff (17 progress bar, 18 Lighthouse demo are the first tries), keep myth vs fact in rotation. Pause: 10s loops (10), glossary (05), POV (06) and headline first mock UI (09), which sit at the bottom on both lists. Studio note: never use element ids grid, bg, o1, o2 or bar in a scene, brand.js owns them (caught on 18's preview).

## Queue (ready to post, rendered and checked)

- [TREND NEWS, voiced, pillar: Instagram and social media, post with is_ai_generated true] 77-ai-label (Instagram AI label rule of Dec 2, 2026, 22s, cover 0.3 so thumb_offset 300: unlabeled realistic AI not recommended, repeat offenders lose profile wide recommendations, lifelike photo/video/voice need a label, cartoons and minor edits do not, switch on Add AI label, label is neutral, request a review; source: Instagram Creators blog Dec 2, 2026)
- [FILLER, old style] 32-google-picks-2 (A/B "which one would Google pick?" #2, 19s, keyword stuffed vs descriptive title, boilerplate vs unique titles, canonical vs robots.txt, sources: Google Search Central title links, consolidate duplicate URLs)
- [FILLER, old style] 33-spot-bug (spot the mistake code review, 19s, robots.txt noindex, Disallow to hide a page, relative canonical, sources: Google Search Central blog July 2019, robots.txt intro, canonical URL docs)
- [FILLER, old style] 34-true-false (rapid fire TRUE or FALSE, 18s, 4 rounds: Ads and organic ranking, robots.txt and indexing, mobile-first indexing, duplicate content penalty, sources: Google Ads Help, Search Central robots.txt intro, Search Central blog Oct 2023, Google guidance via SEL/Sistrix and Mueller via SEJ)

Retired from queue 2027-01-02 (owner feedback, off track): 76-gold-award (old study, kept in repo, not to be posted).
