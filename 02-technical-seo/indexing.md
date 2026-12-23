# Indexability and Google indexing

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

An indexable URL can still be absent from Google's index. Indexing requires accessible content and is not guaranteed.

## Audit procedure

Inspect a representative page set in Search Console; record declared and selected canonical, last crawl, status, robots directives and rendered HTML. Compare indexed URLs with the approved inventory.

## Optimization playbook

Remove accidental noindex only from intended public pages. Keep private resources behind authentication. Resolve duplicate/canonical conflicts and thin content rather than repeatedly requesting indexing.

## Practical example (illustrative, not observed)

A demo service page has noindex copied from staging. Remove it only after release approval and request inspection of the live URL.

## Acceptance criteria

Live test shows page accessible; monitor indexing report later, not just the test result.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/block-indexing
