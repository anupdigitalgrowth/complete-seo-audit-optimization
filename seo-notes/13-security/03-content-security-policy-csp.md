# Content Security Policy CSP

**Lesson 136 · Defensive website security and privacy for SEO · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../12-security/website-security.md)

## 1. Core concept

CSP defines permitted content sources and can mitigate certain injection risks when correctly configured.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Inventory actual script/style/image/connect dependencies, test report-only policy in staging, review reports then enforce.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

A demo site restricts sources to needed legitimate origins; inline scripts require appropriate reviewed strategy.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

A copied universal policy may break forms and cannot replace input validation.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Document CSP directives and expected functionality rather than applying blindly.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind content security policy csp?**

CSP defines permitted content sources and can mitigate certain injection risks when correctly configured.

**Q: What should an SEO practitioner check before making a recommendation?**

Inventory actual script/style/image/connect dependencies, test report-only policy in staging, review reports then enforce.

**Q: What limitation should you explain to a client?**

A copied universal policy may break forms and cannot replace input validation.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: TLS certificates HTTPS and mixed content](02-tls-certificates-https-and-mixed-content.md) · [Next: HSTS and secure redirects](04-hsts-and-secure-redirects.md)
