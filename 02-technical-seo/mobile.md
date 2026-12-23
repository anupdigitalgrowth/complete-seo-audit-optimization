# Mobile-first indexing and accessibility

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

Google primarily uses mobile content for indexing; responsive layouts should maintain equivalent primary content and metadata.

## Audit procedure

Test mobile viewport, navigation, form labels, contrast, keyboard access, tap targets, content parity and rendered HTML. Check screenshots at 320px and desktop widths.

## Optimization playbook

Use responsive CSS, descriptive labels, accessible semantic links and stable layout. Keep primary content present on mobile instead of hiding it.

## Practical example (illustrative, not observed)

A contact button overlaps the footer on 320px screens. Use a wrapping flex layout and retest form submission.

## Acceptance criteria

No horizontal overflow or blocked primary content; test keyboard and mobile navigation manually.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
