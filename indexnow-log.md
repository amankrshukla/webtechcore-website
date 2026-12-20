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

- 2026-12-20: Initial key file deployed. First real submission pending
  until this commit's GitHub Pages deploy is confirmed live (the key file
  itself must be fetchable before IndexNow will accept a submission).
