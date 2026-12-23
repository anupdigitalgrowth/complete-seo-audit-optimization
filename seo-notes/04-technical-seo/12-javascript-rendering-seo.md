# JavaScript rendering SEO

**Lesson 045 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Raw HTML and rendered DOM may differ; JS resources must load for content dependent on rendering.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Compare source, rendered DOM and URL Inspection; inspect network failures and route status.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

An SPA initially emits empty body; prerender public service page text and links.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

Hydration, blocked assets and client-only metadata changes can introduce inconsistency.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Save synthetic raw/rendered HTML and record differences.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind javascript rendering seo?**

Raw HTML and rendered DOM may differ; JS resources must load for content dependent on rendering.

**Q: What should an SEO practitioner check before making a recommendation?**

Compare source, rendered DOM and URL Inspection; inspect network failures and route status.

**Q: What limitation should you explain to a client?**

Hydration, blocked assets and client-only metadata changes can introduce inconsistency.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: URL parameters and faceted navigation](11-url-parameters-and-faceted-navigation.md) · [Next: SSR SSG and client rendering](13-ssr-ssg-and-client-rendering.md)
