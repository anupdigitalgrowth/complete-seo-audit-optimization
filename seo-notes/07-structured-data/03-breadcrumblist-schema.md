# BreadcrumbList schema

**Lesson 080 · Structured data and rich results · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/structured-data.md)

## 1. Core concept

BreadcrumbList represents a site's logical navigation hierarchy.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Create a visible hierarchy, assign sequential positions and valid linked URLs.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Home > Services > SEO Audit with three ListItem objects.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Minimal illustrative JSON-LD:
```json
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://example.com/"},{"@type":"ListItem","position":2,"name":"SEO Audit","item":"https://example.com/seo/"}]}
``
Check visible navigation and correct URLs; do not add steps that don't exist.

## 4. Advanced considerations and mistakes to avoid

Use real page hierarchy; not every URL segment needs a crumb.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Write a JSON-LD breadcrumb example and validate it.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind breadcrumblist schema?**

BreadcrumbList represents a site's logical navigation hierarchy.

**Q: What should an SEO practitioner check before making a recommendation?**

Create a visible hierarchy, assign sequential positions and valid linked URLs.

**Q: What limitation should you explain to a client?**

Use real page hierarchy; not every URL segment needs a crumb.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Organization and website schema](02-organization-and-website-schema.md) · [Next: Article and blog posting schema](04-article-and-blog-posting-schema.md)
