# HTTP canonical and non-HTML files

**Lesson 170 · Specialist SEO diagnostics and emerging workflows · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../10-resources/seo-checklist.md)

## 1. Core concept

Canonical signals may be provided via HTTP Link header for appropriate resources, including non-HTML.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inspect headers and representative duplicate resources; ensure canonical destination is relevant and accessible.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Equivalent PDF and HTML resources may designate appropriate preferred URL after editorial review.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Illustrative HTTP response header: `Link: <https://example.com/guide/>; rel="canonical"`. Verify it on the relevant response. This is not the same as redirecting the browser; use redirects when users should actually go to a replacement. Keep representative URL available and consistent.

## 4. Advanced considerations and mistakes to avoid

Avoid conflicting header and HTML canonical signals; search engine support varies.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Draft an example response header and corresponding validation test.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind http canonical and non-html files?**

Canonical signals may be provided via HTTP Link header for appropriate resources, including non-HTML.

**Q: What should an SEO practitioner check before making a recommendation?**

Inspect headers and representative duplicate resources; ensure canonical destination is relevant and accessible.

**Q: What limitation should you explain to a client?**

Avoid conflicting header and HTML canonical signals; search engine support varies.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Crawl stats report and host availability](05-crawl-stats-report-and-host-availability.md) · [Next: HTTP 429 rate limiting and 503 maintenance](07-http-429-rate-limiting-and-503-maintenance.md)
