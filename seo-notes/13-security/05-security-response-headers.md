# Security response headers

**Lesson 138 · Defensive website security and privacy for SEO · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../12-security/website-security.md)

## 1. Core concept

Headers such as nosniff, frame-ancestors and Referrer-Policy help address specific browser behaviors.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inspect public response header values and intended framing, media types and referrer behavior.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A public audit page that should not be embedded may use a reviewed frame-ancestors policy.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

### Technical detail and interpretation

For a reviewed HTML response, an example setting is `X-Content-Type-Options: nosniff`. A suitable `Referrer-Policy: strict-origin-when-cross-origin` can reduce unnecessary cross-origin URL details; verify actual requirements. Apply frame policy according to permitted embedding. Never assume these controls are a complete defense.

## 4. Advanced considerations and mistakes to avoid

Headers are contextual and not a security score; API and HTML protections differ.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Create a header inventory with purpose and acceptance test.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind security response headers?**

Headers such as nosniff, frame-ancestors and Referrer-Policy help address specific browser behaviors.

**Q: What should an SEO practitioner check before making a recommendation?**

Inspect public response header values and intended framing, media types and referrer behavior.

**Q: What limitation should you explain to a client?**

Headers are contextual and not a security score; API and HTML protections differ.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: HSTS and secure redirects](04-hsts-and-secure-redirects.md) · [Next: Authentication and private page indexing](06-authentication-and-private-page-indexing.md)
