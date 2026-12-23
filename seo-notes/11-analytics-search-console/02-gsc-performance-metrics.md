# GSC performance metrics

**Lesson 115 · SEO measurement, Search Console and GA4 · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../06-google-search-console/gsc-analysis.md)

## 1. Core concept

Clicks, impressions, CTR and average position have specific Search Console aggregation rules.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Choose consistent search type, dates, filters and dimensions; export approved aggregate data.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Synthetic 150 clicks / 6,000 impressions = 2.5% CTR.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

If page A has 90 clicks/1,000 impressions (9%) and B has 10/1,000 (1%), total CTR is 100/2,000 = 5%. If denominators differ, average row CTR is usually wrong: 90/1,000 plus 10/9,000 yields total 100/10,000 = 1%, not roughly 4.56%.

## 4. Advanced considerations and mistakes to avoid

Average position is not a universal rank; query totals may omit anonymized queries.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Calculate weighted CTR in a sample dataset.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind gsc performance metrics?**

Clicks, impressions, CTR and average position have specific Search Console aggregation rules.

**Q: What should an SEO practitioner check before making a recommendation?**

Choose consistent search type, dates, filters and dimensions; export approved aggregate data.

**Q: What limitation should you explain to a client?**

Average position is not a universal rank; query totals may omit anonymized queries.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://support.google.com/webmasters/answer/7576553)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Search Console setup and ownership](01-search-console-setup-and-ownership.md) · [Next: Query and page segmentation](03-query-and-page-segmentation.md)
