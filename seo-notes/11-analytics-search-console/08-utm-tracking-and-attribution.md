# UTM tracking and attribution

**Lesson 121 · SEO measurement, Search Console and GA4 · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../06-google-search-console/gsc-analysis.md)

## 1. Core concept

UTM parameters label acquisition links; they should not be added to internal navigation because they can disrupt attribution.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Define naming convention for external campaigns; compare source/medium/campaign reporting.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

LinkedIn promotion uses utm_source=linkedin&utm_medium=social with an agreed campaign.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Example: `https://example.com/seo/?utm_source=linkedin&utm_medium=social&utm_campaign=seo_launch`. Document consistent lowercase naming and use tags on external campaign links, not site navigation. Do not place identifiable client or user information in campaign URLs.

## 4. Advanced considerations and mistakes to avoid

Campaign parameters are not secret; avoid user identifiers and unnecessary indexable variants.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a naming table and five example campaign URLs using example.com.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind utm tracking and attribution?**

UTM parameters label acquisition links; they should not be added to internal navigation because they can disrupt attribution.

**Q: What should an SEO practitioner check before making a recommendation?**

Define naming convention for external campaigns; compare source/medium/campaign reporting.

**Q: What limitation should you explain to a client?**

Campaign parameters are not secret; avoid user identifiers and unnecessary indexable variants.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://support.google.com/webmasters/answer/7576553)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Conversions key events and lead quality](07-conversions-key-events-and-lead-quality.md) · [Next: SEO dashboards and Looker Studio](09-seo-dashboards-and-looker-studio.md)
