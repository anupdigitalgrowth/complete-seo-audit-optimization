# XML sitemaps

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

A sitemap is a discovery hint, not a promise of indexation.

## Audit procedure

Fetch sitemap from the verified origin, validate XML and list URLs. Compare with canonical, indexable 200 pages; exclude redirects, noindex and errors. Check Search Console submission status.

## Optimization playbook

Generate absolute canonical URLs and accurate lastmod when pages meaningfully change. Split large inventories into sitemap indexes if necessary.

## Practical example (illustrative, not observed)

List https://example.com/seo/ and https://example.com/contact/ only if intended for search, not /admin/ or redirected variants.

## Acceptance criteria

Sitemap parses, intended URLs return 200, canonical agrees and GSC reads it successfully.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
