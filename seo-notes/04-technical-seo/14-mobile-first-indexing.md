# Mobile-first indexing

**Lesson 047 · Technical SEO: crawling, indexing and architecture · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../02-technical-seo/technical-audit.md)

## 1. Core concept

Google typically uses mobile content for indexing; primary content, links and metadata should match intent across devices.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Check mobile viewport, navigation, content visibility, lazy loading and rendered metadata.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

Mobile layout hides an entire service description; make it accessible on both devices.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

Sample viewport: `<meta name="viewport" content="width=device-width, initial-scale=1">`. Investigate responsive breakpoints, CSS overflow, collapsed menus, tab focus, lazy-loaded content and equivalent metadata. A responsive screenshot is not evidence that Google rendered all content.

## 4. Advanced considerations and mistakes to avoid

Responsive design is not proof of usability; mobile crawler may see a different state.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Test at 320, 375 and 768 px widths and record evidence.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind mobile-first indexing?**

Google typically uses mobile content for indexing; primary content, links and metadata should match intent across devices.

**Q: What should an SEO practitioner check before making a recommendation?**

Check mobile viewport, navigation, content visibility, lazy loading and rendered metadata.

**Q: What limitation should you explain to a client?**

Responsive design is not proof of usability; mobile crawler may see a different state.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: SSR SSG and client rendering](13-ssr-ssg-and-client-rendering.md) · [Next: HTTPS migration](15-https-migration.md)
