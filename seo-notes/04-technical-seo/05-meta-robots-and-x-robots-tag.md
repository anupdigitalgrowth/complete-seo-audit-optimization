# Meta robots and X-Robots-Tag

**Lesson 038 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Robots directives can affect indexing and previews; X-Robots-Tag can apply to non-HTML resources.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inspect HTML head and HTTP headers; compare directives with approved indexability inventory.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A PDF intended for private distribution requires authentication, not merely X-Robots-Tag: noindex.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

HTML example: `<meta name="robots" content="noindex, follow">`. HTTP example for a public non-HTML file: `X-Robots-Tag: noindex`. A private file instead needs authentication. Indexable content must not accidentally inherit a staging noindex header. Compare response headers and rendered head, then check inspection status after recrawl.

## 4. Advanced considerations and mistakes to avoid

Conflicting directives require resolution; blocked crawling may prevent discovery of noindex.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create test cases for public page, staging page and non-HTML resource.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind meta robots and x-robots-tag?**

Robots directives can affect indexing and previews; X-Robots-Tag can apply to non-HTML resources.

**Q: What should an SEO practitioner check before making a recommendation?**

Inspect HTML head and HTTP headers; compare directives with approved indexability inventory.

**Q: What limitation should you explain to a client?**

Conflicting directives require resolution; blocked crawling may prevent discovery of noindex.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Robots.txt syntax](04-robots-txt-syntax.md) · [Next: XML sitemap and sitemap index](06-xml-sitemap-and-sitemap-index.md)
