# County Content Expansion Log

## Why this exists (2027-01-02)

Google Search Console confirms core pages (homepage, /about/, /blog/,
/services/*, country hubs like /uk/) are "Submitted and indexed." The
~45,000 US county, US county x service, UK, Canada, Russia, and world-
services pages are mostly "Discovered - currently not indexed" or
"URL is unknown to Google." Direct inspection of sample pages
(georgia/fulton/, florida/miami-dade/local-seo/) plus real word counts
confirm why: most of these pages are still at the original thin
template baseline (~600-630 words, high cross-page similarity), the
same issue flagged in this site's original audit. Google is crawling
some of them and declining to index at scale due to thin/near-duplicate
content, not a sitemap-submission or technical-access problem (the
sitemap is resubmitted daily and accepted cleanly every time).

The fix that has already worked: Florida's 67 counties were expanded to
genuine 1,500+-word pages (real local-economy section, marketing-
relevance section, locally-grounded FAQ, built from real per-county
research, zero fabricated facts) and are the only ones of this tier
confirmed indexed. Per owner instruction (2027-01-02), this same method
is now being applied to the remaining ~45,000 pages, starting with the
3,075 remaining US counties, then US county x service pages, then the
UK/Canada/Russia/world-services tiers.

**Important caveat, stated honestly up front:** indexing is Google's
decision based on crawl budget, content quality, and site-wide signals.
Making every page genuinely 1,500+ words of real, non-fabricated,
non-duplicate content is the one lever fully in our control and the one
that has demonstrably worked so far. It does not guarantee that all
52,000 pages end up indexed; it gives every page a real, honest chance
to be.

## Scope and batching

- Remaining US counties: 3,075 (Florida's 67 already done). Batched
  into 154 batches of 20 counties each, ordered alphabetically by state
  then county. Batch list: `/tmp/claude-0/s/387566486749/scratchpad/county-expansion/batches.json`
  (scratchpad, not durable — if lost, regenerate from the 50-state
  directory listing excluding Florida, alphabetical, 20 per batch).
- After US counties: US county x service pages (18,852, sitemap-us-county-services.xml).
- After that: UK counties (101) + UK county x service (808), Canada
  divisions (184) + division x service (1,104), Russia services (498),
  world-services tiers 1-4 (18,648 combined).

## Method (same as the Florida 67-county pass)

1. One background research+write agent per batch of ~20 counties.
2. Real per-county research via WebSearch: named employers, industry
   employment figures, population/growth data, anything locally
   verifiable. Anti-fabrication rule applies without exception — if a
   fact can't be verified, it's left out.
3. Each page gets: a real local-economy section, a marketing-relevance
   section (why local digital marketing/SEO/PPC matters for that
   county's actual business mix), and a locally-grounded FAQ. Target
   1,500+ words in `<main>`, verified via the standard strip-tags word
   count script before commit.
4. No dashes used as sentence punctuation (compound words fine), per
   the standing no-dashes rule.
5. Batch committed together, pushed to
   `claude/webtech-core-current-work-rsmbri`, fast-forwarded to `main`,
   deploy verified via `gh api` (GitHub MCP is retired for this org) to
   `conclusion: success` before anything is logged as live.
6. One dated entry appended to this log per batch: which counties, word
   counts, commit SHA, deploy run id + conclusion, any research gaps.
7. Next batch launched immediately after each one reports done — this
   runs continuously in the background, log-only, no chat report for a
   clean batch (same rule as the daily blog automation), escalate only
   if something is badly broken.

## Progress

- 2027-01-02: Plan set up, batching generated (154 batches x 20
  counties = 3,075). Batch 1 (Alabama: autauga through covington) and
  Batch 2 (Alabama: crenshaw through lawrence) launched.

- 2027-01-02: Batch 2 complete (Alabama: crenshaw, cullman, dale,
  dallas, dekalb, elmore, escambia, etowah, fayette, franklin, geneva,
  greene, hale, henry, houston, jackson, jefferson, lamar, lauderdale,
  lawrence). All 20 pages expanded from the ~600-630 word baseline to
  1,498-1,592 words in `<main>` (crenshaw 1,592, cullman 1,529, dale
  1,553, dallas 1,546, dekalb 1,513, elmore 1,556, escambia 1,558,
  etowah 1,539, fayette 1,506, franklin 1,566, geneva 1,538, greene
  1,545, hale 1,534, henry 1,517, houston 1,564, jackson 1,533,
  jefferson 1,553, lamar 1,531, lauderdale 1,507, lawrence 1,575),
  verified with the standard strip-tags word count script plus checks
  for noindex absence, balanced `<main>` tags, valid JSON-LD, and zero
  em/en dashes or hyphen-as-punctuation.
  Each county's economy section is grounded in real, cited sources
  found via WebSearch: Census Bureau QuickFacts/2020 census figures and
  Data USA 2024 industry-employment breakdowns for every county, plus
  named real employers and county-specific context from Business
  Alabama's county economic-engine profiles, the Encyclopedia of
  Alabama, city/county government sites (Dothan, Elmore County), USDA
  /ACES aquaculture data for Hale County's catfish industry, and local
  news (Franklin County Times on the Pilgrim's Pride plant expansion).
  No fabricated facts; where a ranked employer list wasn't available in
  search results (e.g. a current headcount ranking for several smaller
  counties), that gap was stated honestly in the research rather than
  invented.
  Also fixed pre-existing em-dash punctuation in this batch's shared
  template sections (hero subhead, process steps, fake-review
  disclaimer) since these 20 files were already being edited, per the
  "fix opportunistically" allowance in the no-dashes rule.
  Committed as `456141a8e3a095ac873a1161b785b7e103fd44f0`, pushed to
  `claude/webtech-core-current-work-rsmbri`. Batch 1 (the concurrent
  autauga-covington run) landed on top shortly after
  (`fd4614d364c11bfcbb811690203184b26d90e43a`); both commits are now on
  `main`. Combined deploy (GitHub Actions run `53297566134`, head_sha
  `fd4614d364...`, covering both batches) confirmed `conclusion:
  success`.
- 2027-01-02: **Batch 1 complete** (Alabama: autauga, baldwin, barbour,
  bibb, blount, bullock, butler, calhoun, chambers, cherokee, chilton,
  choctaw, clarke, clay, cleburne, coffee, colbert, conecuh, coosa,
  covington). Word counts in `<main>`: 1,410 to 1,616 before final
  top-up, all 20 verified at 1,500+ after top-up (min 1,500, max 1,616).
  Content added: a real local-economy section, a marketing-relevance
  section, and a locally-grounded FAQ per county, inserted into the
  existing template without touching header/nav/footer/CSS/schema.
  Research sources (WebSearch, no fabricated facts): Census Bureau
  QuickFacts and USAFacts for population/growth; Data USA for 2023-2024
  industry-employment figures; Business Alabama, Encyclopedia of
  Alabama, and NAIDA/county chamber pages for named employers (e.g.
  International Paper in Autauga, Baldwin Co. Board of Education and
  the Novelis investment in Bay Minette, Anniston Army Depot in
  Calhoun, Adient in Chilton, Georgia-Pacific's Naheola Mill in
  Choctaw, North American Lighting in Colbert). Research gap, noted
  honestly rather than filled with invented figures: clarke, cleburne,
  conecuh, and coosa had sparser named-employer data available; their
  pages lean more on verified GDP, income, and industry-share figures
  for those four. Verified per page: 1,500+ words in `<main>`, balanced
  HTML tags, valid JSON-LD where present, no noindex tag, zero em/en
  dashes or spaced hyphens used as sentence punctuation in the new
  content. Committed `fd4614d364` (one commit, all 20 files), pushed to
  `claude/webtech-core-current-work-rsmbri`, fast-forwarded to `main`.
  Deploy run `53297566134`, `conclusion: success`, confirmed live.
  Note: commit `456141a8e3` ("batch 2", Alabama crenshaw through
  lawrence) landed on the branch from a separate background agent
  before this batch's push; this batch's commit only touches the 20
  files listed above and does not overlap with batch 2's files.
- 2027-01-02: **Batch 3 complete** (Alabama: lee, limestone, lowndes,
  macon, madison, marengo, marion, marshall, mobile, monroe,
  montgomery, morgan, perry, pickens, pike, randolph, russell, shelby,
  st-clair, sumter). Word counts in `<main>`, all verified 1,500+ after
  top-up: lee 1,550, limestone 1,540, lowndes 1,542, macon 1,503,
  madison 1,570, marengo 1,505, marion 1,519, marshall 1,505, mobile
  1,514, monroe 1,538, montgomery 1,525, morgan 1,500, perry 1,506,
  pickens 1,526, pike 1,532, randolph 1,528, russell 1,537, shelby
  1,520, st-clair 1,546, sumter 1,552. Content added: a real
  local-economy section, a marketing-relevance section, and a
  locally-grounded FAQ per county, inserted into the existing template
  without touching header/nav/footer/CSS/schema.
  Research sources (WebSearch, no fabricated facts): Census Bureau
  QuickFacts/2020 census and USAFacts for population/growth; Data USA
  2024 industry-employment figures; Business Alabama's county
  economic-engine profiles, the Encyclopedia of Alabama, and county
  economic-development pages for named employers (e.g. Auburn
  University in Lee, Mazda Toyota Manufacturing in Limestone, Redstone
  Arsenal/NASA in Madison, poultry processors in Marshall, Austal USA
  in Mobile, Troy University and Lockheed Martin/Kimber Manufacturing
  in Pike, Shelby County Board of Education in Shelby). Research gaps,
  stated honestly in the copy rather than filled with invented figures:
  Lowndes, Perry, Pickens, and Sumter are small, sparsely populated
  counties where a current ranked employer list was not available in
  search results, and several sources gave conflicting population or
  employer figures (noted in-page where material, e.g. Perry's Marion
  population estimate, St. Clair's two county-seat population figures).
  Verified per page: 1,500+ words in `<main>`, balanced HTML tags,
  valid JSON-LD, no noindex tag, zero em/en dashes or hyphen-as-
  punctuation in the new content. Also fixed pre-existing em-dash
  sentence punctuation in this batch's 20 shared template sections
  (hero subhead meta description, diff cards, process steps,
  testimonial disclaimer, neighborhood-band copy) since these files
  were already being edited, per the no-dashes rule's "fix
  opportunistically" allowance.
  Committed `29000c0240` (one commit, all 20 files), pushed to
  `claude/webtech-core-current-work-rsmbri`, fast-forwarded to `main`.
  Deploy run `53299361352`, head_sha `29000c0240`, `conclusion:
  success`, confirmed live.
- 2027-01-02: **Batch 4 complete, this completes Alabama (67/67) and
  starts Alaska.** Alabama (finishing the state): talladega,
  tallapoosa, tuscaloosa, walker, washington, wilcox, winston. Alaska
  (starting, 13 of its boroughs/census areas): aleutians-east,
  aleutians-west, anchorage, bethel, bristol-bay, denali, dillingham,
  fairbanks-north-star, haines, hoonah-angoon, juneau-city-and,
  kenai-peninsula, ketchikan-gateway. Word counts in `<main>`, all
  verified 1,500+ after top-up: talladega 1,517, tallapoosa 1,547,
  tuscaloosa 1,501, walker 1,548, washington 1,524, wilcox 1,533,
  winston 1,509, aleutians-east 1,539, aleutians-west 1,535, anchorage
  1,531, bethel 1,544, bristol-bay 1,541, denali 1,508, dillingham
  1,514, fairbanks-north-star 1,535, haines 1,532, hoonah-angoon
  1,523, juneau-city-and 1,514, kenai-peninsula 1,510,
  ketchikan-gateway 1,536. Content added per page: a real
  local-economy section, a marketing-relevance section, and a
  locally-grounded FAQ, inserted into the existing template without
  touching header/nav/footer/CSS/schema.
  All 13 Alaska slugs matched real on-disk directory names exactly as
  listed in the task (including `juneau-city-and`); no renamed
  directories were found.
  Research sources (WebSearch, no fabricated facts): for Alabama,
  Census Bureau QuickFacts/Vintage population estimates, USAFacts, and
  FRED; Data USA for industry employment; Business Alabama's county
  spotlight series and the Encyclopedia of Alabama for named employers
  (Honda Manufacturing of Alabama in Talladega, the Korean automotive
  supplier cluster led by SL Alabama in Tallapoosa, the University of
  Alabama and Mercedes-Benz U.S. International in Tuscaloosa, Warrior
  Met Coal and Mar-Jac Poultry in Walker, International Paper in
  Wilcox, Clayton Homes and Regional Builders Group in Winston). For
  Alaska, the Alaska Department of Labor and Workforce Development's
  Economic Trends publications, Data USA, NOAA community socioeconomic
  profiles, SWAMC regional economic profiles, and borough/census area
  government sites (military economic impact in Fairbanks North Star;
  state government's historical 25% share of Juneau jobs and wages;
  the four-pillar government/oil and gas/tourism/fishing economy of
  Kenai Peninsula Borough; the seafood-processing-dominant economies
  of Aleutians East and Aleutians West).
  Research gaps stated honestly rather than filled with invented
  figures: several small, remote Alaska communities (Aleutians East,
  Aleutians West, Bristol Bay, Denali, Bethel, Hoonah-Angoon, Haines)
  have sparse, decades-old, or conflicting named-employer and
  population data across sources; each affected page states this
  explicitly (e.g. Bethel's largest-employer figure is from a 2013
  state report with no more current ranking found; Aleutians East's
  71%-of-jobs seafood processing figure is from 2007, the last year
  before the data were suppressed).
  Also fixed all pre-existing em/en dash sentence punctuation in these
  20 files' shared template sections (meta descriptions, hero subhead,
  diff cards, process steps, testimonial disclaimer) per the no-dashes
  rule's "fix opportunistically" allowance; zero em/en dashes remain
  in any of the 20 files. Verified per page: 1,500+ words in `<main>`,
  balanced `<section>`/`<main>` tags, valid JSON-LD, no noindex tag.
  Committed `91226d3efb` (one commit, all 20 files), pushed to
  `claude/webtech-core-current-work-rsmbri`, fast-forwarded to `main`.
  Deploy run `53301191678`, head_sha `91226d3efb`, `conclusion:
  success`, confirmed live.
- 2027-01-02: **Batch 5 complete, this completes Alaska (29/29) and starts
  Arizona.** Alaska (finishing the state): kodiak-island,
  lake-and-peninsula, matanuska-susitna, nome, north-slope,
  northwest-arctic, petersburg, prince-of-wales-hyder, sitka-city-and,
  skagway, southeast-fairbanks, valdez-cordova, wade-hampton,
  wrangell-city-and, yakutat-city-and, yukon-koyukuk. Arizona (starting):
  apache, cochise, coconino, gila. Word counts in `<main>`, all verified
  1,500+ after top-up: kodiak-island 1,510, lake-and-peninsula 1,558,
  matanuska-susitna 1,502, nome 1,558, north-slope 1,564, northwest-arctic
  1,528, petersburg 1,555, prince-of-wales-hyder 1,535, sitka-city-and
  1,525, skagway 1,545, southeast-fairbanks 1,525, valdez-cordova 1,501,
  wade-hampton 1,526, wrangell-city-and 1,550, yakutat-city-and 1,588,
  yukon-koyukuk 1,589, apache 1,548, cochise 1,529, coconino 1,564, gila
  1,533. Content added per page: a real local-economy section, a
  marketing-relevance section, and a locally-grounded FAQ, inserted into
  the existing template without touching header/nav/footer/CSS/schema.
  All 20 on-disk directory slugs matched the task's listed names exactly
  (including Alaska's irregular `-city-and` folder names); no renamed
  directories were found, so `ls` checks confirmed the task's listed
  slugs were already correct.
  Research sources (WebSearch, no fabricated facts): for Alaska, the
  Alaska Department of Labor and Workforce Development's Economic Trends
  publications, Data USA 2024 industry-employment figures, Census Bureau
  QuickFacts and 2020 census/2024-25 population estimates, USAFacts, the
  Interior Department's Revenue Data DOI North Slope case study, SWAMC
  regional economic profiles, borough/city economic-development pages
  (Wrangell's 2022 economic conditions report, Petersburg's and
  Cordova's city sites), and local news (KCAW's 2024 report on Sitka's
  fishing wages and mixed sector recovery, Alaska Beacon/ADN/Alaska
  Public Media's 2024 reporting on Red Dog Mine's declining ore reserves
  and the Northwest Arctic Borough's revenue risk, a 2024 Nome Nugget
  population report). For Arizona, Arizona Department of Transportation
  AEIS county brochures naming Fort Huachuca (Cochise), Northern Arizona
  University and W.L. Gore (Coconino), the county's four hospitals
  (Apache), and ASARCO (Gila) as largest employers, the Arizona Commerce
  Authority's county profiles, Census Bureau QuickFacts, Data USA 2024
  figures, and USAFacts GDP data.
  Research gaps stated honestly rather than filled with invented figures:
  several small, remote Alaska communities (Lake and Peninsula, Yakutat,
  Wade Hampton) have sparse, dated (in some cases 1990s or 2008-2013), or
  conflicting named-employer and population data across sources; each
  affected page states this explicitly rather than picking one figure
  and presenting it as settled. Two naming/boundary notes handled per
  the task's instructions: Wade Hampton Census Area was renamed Kusilvak
  in 2015, and this page's content notes that rename explicitly while
  keeping the Wade Hampton name in the page itself for consistency with
  the rest of this site, since that is the name already used throughout
  the existing template; the Valdez-Cordova Census Area was formally
  abolished in 2019 and split into the Chugach and Copper River Census
  Areas, and this page's content states that explicitly while keeping
  the combined Valdez-Cordova page per the site's existing structure.
  Also fixed all pre-existing em-dash sentence punctuation in these 20
  files' shared template sections (meta descriptions, hero subhead, diff
  cards, process steps, testimonial disclaimer, neighborhood-band copy)
  per the no-dashes rule's "fix opportunistically" allowance; zero em/en
  dashes or spaced hyphens remain in any of the 20 files. Verified per
  page: 1,500+ words in `<main>`, balanced `<section>`/`<div>` tags,
  valid JSON-LD, no noindex tag.
  Committed `52d78409ee` (one commit, all 20 files), pushed to
  `claude/webtech-core-current-work-rsmbri`, fast-forwarded to `main`.
  Deploy run `53302921352`, head_sha `52d78409ee9b2329a571cd26b5c1b8e4dcf757c3`,
  `conclusion: success`, confirmed live.
