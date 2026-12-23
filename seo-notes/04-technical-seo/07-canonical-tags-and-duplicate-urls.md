# Canonical tags and duplicate URLs

**Lesson 040 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Canonicalization combines signals to select representative content from duplicate or similar URLs.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Compare HTML canonical, redirect, sitemap, internal links and Google-selected canonical.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Tracking parameter /seo/?utm_source=email may canonicalize to /seo/ if equivalent.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Example document head: `<link rel="canonical" href="https://example.com/seo/">`. For /seo/?utm_source=social, compare actual content and destination. If /old-seo/ is deprecated, a permanent redirect is generally preferable to maintaining a duplicate. Never canonicalize differing content purely to force consolidation.

## 4. Advanced considerations and mistakes to avoid

A canonical is a hint; never canonicalize unrelated pages merely to reduce index count.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Document three URL variant groups and expected canonical.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind canonical tags and duplicate urls?**

Canonicalization combines signals to select representative content from duplicate or similar URLs.

**Q: What should an SEO practitioner check before making a recommendation?**

Compare HTML canonical, redirect, sitemap, internal links and Google-selected canonical.

**Q: What limitation should you explain to a client?**

A canonical is a hint; never canonicalize unrelated pages merely to reduce index count.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: XML sitemap and sitemap index](06-xml-sitemap-and-sitemap-index.md) · [Next: Crawl budget and crawl efficiency](08-crawl-budget-and-crawl-efficiency.md)
