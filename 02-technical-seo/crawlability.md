# Crawlability and HTTP status codes

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

Crawling means discovering and fetching URLs, not guaranteeing indexing.

## Audit procedure

Export crawl data with URL, status, final URL, link count and depth. Start with homepage and sitemap URLs; cap crawl rate and scope to assets you own. Identify 4xx, 5xx, redirect loops, blocked resources and orphan candidates. Compare sitemap URLs against internal discovery.

## Optimization playbook

Replace internal links to redirected URLs with their final destination; restore important accidentally missing pages or return genuine 404/410 for removed pages. Avoid redirecting every missing URL to the homepage.

## Practical example (illustrative, not observed)

A fictional /seo-services/ link returns 404 after renaming to /seo/. Update navigation and add a permanent redirect if the replacement is relevant.

## Acceptance criteria

Final URL returns 200, internal link points directly to it and Google URL Inspection can fetch it.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/http-network-errors
