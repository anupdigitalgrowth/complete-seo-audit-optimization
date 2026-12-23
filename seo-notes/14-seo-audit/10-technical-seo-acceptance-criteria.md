# Technical SEO acceptance criteria

**Lesson 153 · Full SEO audit and optimization workflow · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../07-optimization/optimization-checklist.md)

## 1. Core concept

Acceptance tests make project completion verifiable at page and template levels.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Write expected status, canonical, index directive, rendered primary content, path links and security checks.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A moved URL should redirect to equivalent 200 canonical and no internal links point to obsolete path.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Sample issue: SEO-001, old service URL returns unexpected 404. Acceptance: 1) relevant replacement approved; 2) old URL redirects permanently; 3) destination serves 200 and intended canonical; 4) sitemap excludes old URL; 5) navigation links directly to destination; 6) regression test passes. Search visibility is measured separately.

## 4. Advanced considerations and mistakes to avoid

Indexing and rankings cannot be promised by an implementation test.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Build a QA checklist for five page templates.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind technical seo acceptance criteria?**

Acceptance tests make project completion verifiable at page and template levels.

**Q: What should an SEO practitioner check before making a recommendation?**

Write expected status, canonical, index directive, rendered primary content, path links and security checks.

**Q: What limitation should you explain to a client?**

Indexing and rankings cannot be promised by an implementation test.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: 30 60 90 day strategy](09-30-60-90-day-strategy.md) · [Next: SEO routine maintenance](11-seo-routine-maintenance.md)
