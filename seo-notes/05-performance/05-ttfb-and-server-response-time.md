# TTFB and server response time

**Lesson 061 · Page speed and Core Web Vitals · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/page-speed.md)

## 1. Core concept

TTFB measures time until first byte, including connection and server overhead; it is diagnostic, not a Core Web Vital.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inspect timing waterfall, cache status, network conditions, origin processing and redirects.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A static portfolio page serves through CDN while dynamic endpoints remain appropriately uncached.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

Test cold and warm cache; geography and network affect comparisons.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Record five runs and compare median TTFB, cache and location.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind ttfb and server response time?**

TTFB measures time until first byte, including connection and server overhead; it is diagnostic, not a Core Web Vital.

**Q: What should an SEO practitioner check before making a recommendation?**

Inspect timing waterfall, cache status, network conditions, origin processing and redirects.

**Q: What limitation should you explain to a client?**

Test cold and warm cache; geography and network affect comparisons.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://web.dev/articles/vitals)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Cumulative Layout Shift CLS](04-cumulative-layout-shift-cls.md) · [Next: Lighthouse PageSpeed Insights and CrUX](06-lighthouse-pagespeed-insights-and-crux.md)
