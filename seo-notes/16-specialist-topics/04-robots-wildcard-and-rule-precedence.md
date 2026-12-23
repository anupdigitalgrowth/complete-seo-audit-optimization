# Robots wildcard and rule precedence

**Lesson 168 · Specialist SEO diagnostics and emerging workflows · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../10-resources/seo-checklist.md)

## 1. Core concept

Google's robots matching supports certain wildcards and end anchors; rules apply within selected groups.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Review path matching, case sensitivity, wildcard scope and most specific matching behavior.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A rule for /private/ targets that path prefix, while /assets/ should remain crawlable if needed.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

Different crawlers can interpret rules differently; never use robots as security boundary.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a path-versus-rule test table and check official syntax.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind robots wildcard and rule precedence?**

Google's robots matching supports certain wildcards and end anchors; rules apply within selected groups.

**Q: What should an SEO practitioner check before making a recommendation?**

Review path matching, case sensitivity, wildcard scope and most specific matching behavior.

**Q: What limitation should you explain to a client?**

Different crawlers can interpret rules differently; never use robots as security boundary.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: XML image and video sitemaps](03-xml-image-and-video-sitemaps.md) · [Next: Crawl stats report and host availability](05-crawl-stats-report-and-host-availability.md)
