# SSR SSG and client rendering

**Lesson 046 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Server rendering generates HTML per request, static generation at build time, and CSR in browser; hybrids exist.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Choose method based on freshness, complexity, public content visibility and caching needs.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Static service pages can be generated at deployment while interactive forms use JS.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

SSR alone does not guarantee performance, correct canonical or indexing.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Compare three architectures for a marketing site and write acceptance tests.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind ssr ssg and client rendering?**

Server rendering generates HTML per request, static generation at build time, and CSR in browser; hybrids exist.

**Q: What should an SEO practitioner check before making a recommendation?**

Choose method based on freshness, complexity, public content visibility and caching needs.

**Q: What limitation should you explain to a client?**

SSR alone does not guarantee performance, correct canonical or indexing.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: JavaScript rendering SEO](12-javascript-rendering-seo.md) · [Next: Mobile-first indexing](14-mobile-first-indexing.md)
