# Core Web Vitals and performance

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

Field thresholds at the 75th percentile: good LCP ≤2.5s, INP ≤200ms, CLS ≤0.1. Lab results diagnose problems but are not field measurements.

## Audit procedure

Measure representative URLs with PageSpeed Insights, Lighthouse and Chrome Performance. Record device, date, field/lab distinction; inspect critical requests, main thread and layout shifts.

## Optimization playbook

Optimize hero image and critical CSS, reduce unnecessary JavaScript, define image dimensions and lazy-load below-fold images; do not lazy-load the LCP image.

## Practical example (illustrative, not observed)

A fictional 1 MB hero slows LCP. Resize to appropriate dimensions, use efficient format, and measure again under comparable conditions.

## Acceptance criteria

Compare repeated lab tests and later 28-day field data; no performance improvement is claimed until measured.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://web.dev/articles/vitals
