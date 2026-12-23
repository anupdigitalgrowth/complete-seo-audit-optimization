# Cumulative Layout Shift CLS

**Lesson 060 · Page speed and Core Web Vitals · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/page-speed.md)

## 1. Core concept

CLS quantifies unexpected layout movement over session windows.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Identify shifting elements and reserve space for images, embeds and dynamic content.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

An image without dimensions pushes a CTA below after loading.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

User-initiated shifts may be excluded; layout stability is not just image dimensions.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Add dimensions to a synthetic example and retest shifts.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind cumulative layout shift cls?**

CLS quantifies unexpected layout movement over session windows.

**Q: What should an SEO practitioner check before making a recommendation?**

Identify shifting elements and reserve space for images, embeds and dynamic content.

**Q: What limitation should you explain to a client?**

User-initiated shifts may be excluded; layout stability is not just image dimensions.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://web.dev/articles/vitals)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Interaction to Next Paint INP](03-interaction-to-next-paint-inp.md) · [Next: TTFB and server response time](05-ttfb-and-server-response-time.md)
