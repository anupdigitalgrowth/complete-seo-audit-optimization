# Canonicalization and duplicate URLs

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

A canonical link suggests a preferred representative URL; it is a signal, not an absolute instruction.

## Audit procedure

Group equivalent pages by content, parameters, protocol and host. Compare HTML and HTTP canonical signals, sitemap inclusion, links and GSC-selected canonical.

## Optimization playbook

Choose one indexable 200 URL per equivalent group. Use consistent links and sitemap entries; redirect obsolete equivalents when appropriate.

## Practical example (illustrative, not observed)

/seo/?utm_source=email may canonicalize to /seo/ when page content is identical. Do not canonicalize distinct service pages together.

## Acceptance criteria

Declared canonical resolves and agrees with sitemap and links; monitor GSC-selected canonical.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
