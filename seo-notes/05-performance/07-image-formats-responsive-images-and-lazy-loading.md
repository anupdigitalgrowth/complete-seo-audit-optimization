# Image formats responsive images and lazy loading

**Lesson 063 · Page speed and Core Web Vitals · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/page-speed.md)

## 1. Core concept

Appropriate encoding and responsive sizing reduce transfer while preserving visual quality.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inspect actual rendered and downloaded dimensions; use srcset/sizes and width/height; lazy-load below-fold images.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A 2000px hero displayed at 500px may need responsive variants.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Example: `<img src="hero-800.webp" srcset="hero-400.webp 400w, hero-800.webp 800w" sizes="(max-width: 600px) 100vw, 800px" width="800" height="450" alt="Sample dashboard">`. Browser selection considers viewport/device. For below-fold images consider loading="lazy"; do not apply to critical hero automatically.

## 4. Advanced considerations and mistakes to avoid

Do not force one format or lazy-load everything; test browser support and visual output.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Plan variants for three images and compare measured transfer size.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind image formats responsive images and lazy loading?**

Appropriate encoding and responsive sizing reduce transfer while preserving visual quality.

**Q: What should an SEO practitioner check before making a recommendation?**

Inspect actual rendered and downloaded dimensions; use srcset/sizes and width/height; lazy-load below-fold images.

**Q: What limitation should you explain to a client?**

Do not force one format or lazy-load everything; test browser support and visual output.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://web.dev/articles/vitals)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Lighthouse PageSpeed Insights and CrUX](06-lighthouse-pagespeed-insights-and-crux.md) · [Next: CSS JavaScript and critical rendering path](08-css-javascript-and-critical-rendering-path.md)
