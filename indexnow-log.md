# IndexNow Setup & Submission Log

## Setup (2026-12-20)

Generated a real IndexNow key and hosted the key file at the domain root,
per the IndexNow protocol (https://www.indexnow.org/documentation):

- Key: `81d172a102a94dbcb273caba44706f41`
- Key file: `https://kryvexmedia.com/81d172a102a94dbcb273caba44706f41.txt`
  (file contains exactly the key string, nothing else)
- Host: `kryvexmedia.com`
- API endpoint used for submissions: `https://api.indexnow.org/indexnow`
  (a single submission there propagates to Bing, Yandex, and other
  IndexNow-participating search engines that share the same key-file
  verification)

This complements, not replaces, Google Search Console sitemap resubmission
(Google does not participate in IndexNow) — the existing GSC resubmission
step in the daily blog automation stays as-is.

## How to submit URLs (for future automation)

Bulk submission (up to 10,000 URLs per request):

```bash
curl -s -X POST https://api.indexnow.org/indexnow \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{
    "host": "kryvexmedia.com",
    "key": "81d172a102a94dbcb273caba44706f41",
    "keyLocation": "https://kryvexmedia.com/81d172a102a94dbcb273caba44706f41.txt",
    "urlList": ["https://kryvexmedia.com/path-one/", "https://kryvexmedia.com/path-two/"]
  }'
```

A 200 or 202 response means the submission was accepted. This should only
be called with real, currently-live URLs — never invented ones — and only
after the key file itself is confirmed reachable (it must deploy before the
first submission will verify).

## Submission history

- 2026-12-20: Initial key file deployed (commit `81d172a10`, verified live
  via GitHub Actions `conclusion: success`). First real submission sent
  the same day after deploy confirmation: 28 real URLs (homepage, about,
  contact, free-audit, the new industries hub + its spokes, 8 service
  pages, the 7 newly-expanded country pages, and sitemap.xml), all pages
  actually changed in that day's audit-fix commits. API response:
  `HTTP 202 Accepted`.
