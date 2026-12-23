# Robots.txt syntax

**Lesson 037 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Robots.txt communicates crawling rules to compliant crawlers, not authorization or reliable noindex.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inspect groups, Allow/Disallow and sitemap declarations at origin root; match important paths.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

User-agent: * with Disallow: /internal-search/ restricts crawling by compliant bots; public service pages remain allowed.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Example file (public demo):
```text
User-agent: *
Disallow: /internal-search/
Sitemap: https://example.com/sitemap.xml
``
The /internal-search/ prefix is disallowed for compliant crawlers; /services/ is not covered by this rule. A URL blocked from fetching can still be known through links. For an already indexed page you want publicly accessible but absent from Search, use a suitable noindex directive while allowing fetching.

## 4. Advanced considerations and mistakes to avoid

Google must crawl a page to see page-level noindex. Never list private secrets in robots.txt.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a fictional robots.txt and test allowed/blocked URL cases.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind robots.txt syntax?**

Robots.txt communicates crawling rules to compliant crawlers, not authorization or reliable noindex.

**Q: What should an SEO practitioner check before making a recommendation?**

Inspect groups, Allow/Disallow and sitemap declarations at origin root; match important paths.

**Q: What limitation should you explain to a client?**

Google must crawl a page to see page-level noindex. Never list private secrets in robots.txt.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Redirects 301 302 307 308](03-redirects-301-302-307-308.md) · [Next: Meta robots and X-Robots-Tag](05-meta-robots-and-x-robots-tag.md)
