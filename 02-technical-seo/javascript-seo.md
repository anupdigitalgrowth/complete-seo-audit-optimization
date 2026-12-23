# JavaScript SEO and rendering

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

Client-side rendering can delay discovery or hide content from search engines if scripts fail.

## Audit procedure

Compare raw HTML, rendered DOM and GSC live inspection. Disable JS to understand dependencies; inspect status codes and route fallbacks.

## Optimization playbook

Render important text, links and metadata server-side or statically when practical. Return real 404 statuses for missing routes.

## Practical example (illustrative, not observed)

A fictional SPA returns 200 for missing /unknown paths; configure route-aware 404 and render important service content.

## Acceptance criteria

Raw and rendered metadata agree; missing route returns 404 and important content is visible.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
