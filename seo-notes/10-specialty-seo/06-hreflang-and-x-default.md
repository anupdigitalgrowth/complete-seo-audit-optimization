# Hreflang and x-default

**Lesson 106 · Ecommerce, international and platform SEO · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../11-advanced-seo/ecommerce-seo.md)

## 1. Core concept

Hreflang signals equivalent language or regional versions; references should be reciprocal and valid.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Check self-reference, alternate reciprocity, canonical status and language-region codes.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

en-IN and hi-IN variants point to each other; x-default if a real default suits users.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Example for actual equivalent versions:
```html
<link rel="alternate" hreflang="en-IN" href="https://example.com/en/seo/">
<link rel="alternate" hreflang="hi-IN" href="https://example.com/hi/seo/">
``
Both versions include self and reciprocal links; each has a self-canonical when independently indexable. Use x-default only for an appropriate real fallback.

## 4. Advanced considerations and mistakes to avoid

Do not use alternate markup for unrelated pages or canonicalize all variants to one language.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a fictional alternate mapping matrix and validate reciprocal links.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind hreflang and x-default?**

Hreflang signals equivalent language or regional versions; references should be reciprocal and valid.

**Q: What should an SEO practitioner check before making a recommendation?**

Check self-reference, alternate reciprocity, canonical status and language-region codes.

**Q: What limitation should you explain to a client?**

Do not use alternate markup for unrelated pages or canonicalize all variants to one language.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: International SEO and country targeting](05-international-seo-and-country-targeting.md) · [Next: Multilingual content localization](07-multilingual-content-localization.md)
