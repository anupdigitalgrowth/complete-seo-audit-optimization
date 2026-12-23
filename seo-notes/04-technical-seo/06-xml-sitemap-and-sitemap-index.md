# XML sitemap and sitemap index

**Lesson 039 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Sitemaps provide canonical URL discovery hints and optional accurate lastmod; indexing is not guaranteed.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Validate XML, URLs, response codes and canonical status; submit verified sitemap through GSC.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A small site lists five indexable public URLs and omits redirected variants.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

A minimal illustrative sitemap:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://example.com/seo/</loc></url>
</urlset>
``
Use a sitemap index with individual sitemap URLs for large inventories. Escape XML characters; use absolute URLs. Include only intended representative URLs and prefer real significant modification dates over artificial daily lastmod.

## 4. Advanced considerations and mistakes to avoid

A sitemap has a 50,000 URL or 50 MB uncompressed limit; split when required.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a 5-URL sample sitemap and validate with an XML parser.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind xml sitemap and sitemap index?**

Sitemaps provide canonical URL discovery hints and optional accurate lastmod; indexing is not guaranteed.

**Q: What should an SEO practitioner check before making a recommendation?**

Validate XML, URLs, response codes and canonical status; submit verified sitemap through GSC.

**Q: What limitation should you explain to a client?**

A sitemap has a 50,000 URL or 50 MB uncompressed limit; split when required.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Meta robots and X-Robots-Tag](05-meta-robots-and-x-robots-tag.md) · [Next: Canonical tags and duplicate URLs](07-canonical-tags-and-duplicate-urls.md)
