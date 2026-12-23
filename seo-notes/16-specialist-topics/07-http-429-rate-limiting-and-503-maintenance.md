# HTTP 429 rate limiting and 503 maintenance

**Lesson 171 · Specialist SEO diagnostics and emerging workflows · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../10-resources/seo-checklist.md)

## 1. Core concept

429 and 503 indicate temporary request/service limitations; persistent failures can reduce crawl and availability.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Review approved logs and public status behavior; coordinate maintenance and Retry-After where appropriate.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A brief planned maintenance returns 503 rather than serving empty page with 200.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

Long-term 503 can affect search availability; never load-test production without approval.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Write a maintenance response plan and expected status transitions.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind http 429 rate limiting and 503 maintenance?**

429 and 503 indicate temporary request/service limitations; persistent failures can reduce crawl and availability.

**Q: What should an SEO practitioner check before making a recommendation?**

Review approved logs and public status behavior; coordinate maintenance and Retry-After where appropriate.

**Q: What limitation should you explain to a client?**

Long-term 503 can affect search availability; never load-test production without approval.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: HTTP canonical and non-HTML files](06-http-canonical-and-non-html-files.md) · [Next: Lazy loaded content and infinite scroll rendering](08-lazy-loaded-content-and-infinite-scroll-rendering.md)
