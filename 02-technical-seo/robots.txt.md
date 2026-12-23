# Robots.txt and crawl controls

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

Robots.txt controls crawler access; it is not authentication or reliable removal from search.

## Audit procedure

Check /robots.txt for syntax, user-agent groups and accidentally blocked CSS, JS or important paths. Compare against approved public inventory.

## Optimization playbook

Allow public content and assets; restrict nonessential crawling where appropriate. Use authenticated access for private content; allow crawling of a URL if a crawler must see its noindex.

## Practical example (illustrative, not observed)

Example: User-agent: * followed by Disallow: /internal-search/ and Sitemap: https://example.com/sitemap.xml on separate lines.

## Acceptance criteria

Test representative allowed and blocked paths and inspect rendered page.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/robots/intro
