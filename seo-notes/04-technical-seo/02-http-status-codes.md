# HTTP status codes

**Lesson 035 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

200 indicates successful response, 3xx redirects, 4xx client-side errors and 5xx server errors; indexing behavior depends on context.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Record status and final destination for an approved URL inventory; investigate unexpected errors and soft 404s.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A removed page returns 404; a moved equivalent page returns 301 to the replacement.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Decision table:

| Case | Desired behavior |
|---|---|
| Active landing page | 200 with useful content |
| Permanently moved equivalent | 301 or 308 |
| Temporarily redirected | 302 or 307 |
| Removed without replacement | 404 or 410 |
| Temporary maintenance | 503 when appropriate |

For a live check use browser Network on an authorized URL, recording initial and final status separately.

## 4. Advanced considerations and mistakes to avoid

A 200 response with error-like content can be interpreted as soft 404; not all 404s are problems.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a status matrix with expected response for live, moved and removed pages.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind http status codes?**

200 indicates successful response, 3xx redirects, 4xx client-side errors and 5xx server errors; indexing behavior depends on context.

**Q: What should an SEO practitioner check before making a recommendation?**

Record status and final destination for an approved URL inventory; investigate unexpected errors and soft 404s.

**Q: What limitation should you explain to a client?**

A 200 response with error-like content can be interpreted as soft 404; not all 404s are problems.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Website architecture and crawl depth](01-website-architecture-and-crawl-depth.md) · [Next: Redirects 301 302 307 308](03-redirects-301-302-307-308.md)
