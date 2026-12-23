# Schema.org and JSON-LD basics

**Lesson 078 · Structured data and rich results · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/structured-data.md)

## 1. Core concept

Structured data describes entities and relationships using agreed vocabularies; JSON-LD is a common serialization.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Select supported relevant type, represent visible facts, parse JSON and test with appropriate validator.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Add Organization with actual name and official URL to an identity page.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Minimal fictional Organization:
```json
{"@context":"https://schema.org","@type":"Organization","name":"Example Agency","url":"https://example.com/"}
``
Place JSON in a script with type application/ld+json. Validate JSON syntax, recognized properties, actual visible facts and any search-specific eligibility requirements.

## 4. Advanced considerations and mistakes to avoid

Valid schema.org does not guarantee eligibility for Google rich results.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Write a minimal Organization JSON-LD using example.com and test syntax.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind schema.org and json-ld basics?**

Structured data describes entities and relationships using agreed vocabularies; JSON-LD is a common serialization.

**Q: What should an SEO practitioner check before making a recommendation?**

Select supported relevant type, represent visible facts, parse JSON and test with appropriate validator.

**Q: What limitation should you explain to a client?**

Valid schema.org does not guarantee eligibility for Google rich results.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Module index](README.md) · [Next: Organization and website schema](02-organization-and-website-schema.md)
