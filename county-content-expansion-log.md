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
