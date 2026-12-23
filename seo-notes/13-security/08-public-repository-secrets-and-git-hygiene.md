# Public repository secrets and Git hygiene

**Lesson 141 · Defensive website security and privacy for SEO · Intermediate to advanced**

[All lessons](../README.md) · [Module index](README.md) · [Audit reference](../../12-security/website-security.md)

## 1. Core concept

Secrets committed to Git can persist in history; ignoring files prevents only future untracked additions.

**Learning outcome:** explain this concept accurately, choose relevant evidence and apply it in an SEO audit rather than assuming a tool metric proves success.

## 2. Implementation and audit procedure

Keep tokens out of repo, review staged diff, enable available scanning/protection, use least privilege and MFA.

For production work start with an approved scope and baseline, record observation date and source, then distinguish what is confirmed from what needs investigation. Implement a change only when the evidence and page's intended behavior justify it; retain the before state and retest the same check.

## 3. Worked example

If a token is exposed, revoke/rotate it and coordinate history remediation with owner.

This is an illustrative scenario, not an observed result from Indian Digital Growth, PM Networking or a client. Record the expected state, observed state and action if reproducing it on an authorized site.

## 4. Advanced considerations and mistakes to avoid

Deleting HEAD copy does not revoke a credential; don't publish secret scan output.

Explain why the change matters for the intended audience or technical requirement. Avoid promising search visibility based solely on implementation. If evidence is missing, label the result unknown rather than treating it as a failure or pass.

## 5. Practical exercise and deliverable

Review sample .gitignore and prepare a secret-response plan.

Submit your work as an original portfolio artifact. Include the exact scope, the chosen tool or data source, assumptions, expected behavior and actual evidence (or label synthetic inputs). Use the [issue register](../../07-optimization/issue-register.csv) when recording an actionable issue. A reviewer should be able to reproduce your conclusion and distinguish the example from a real observation.

## 6. Interview revision

**Q: What is the key principle behind public repository secrets and git hygiene?**

Secrets committed to Git can persist in history; ignoring files prevents only future untracked additions.

**Q: What should an SEO practitioner check before making a recommendation?**

Keep tokens out of repo, review staged diff, enable available scanning/protection, use least privilege and MFA.

**Q: What limitation should you explain to a client?**

Deleting HEAD copy does not revoke a credential; don't publish secret scan output.

## 7. Completion checklist

- [ ] I can explain the term and its purpose without promising rankings.
- [ ] I can reproduce the practical exercise and document the expected outcome.
- [ ] I can distinguish verified evidence, hypotheses and synthetic examples.
- [ ] I can describe the limitation and validation step.

## Further learning

- [Relevant official documentation](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)

---

[Previous: Hacked content and SEO incident response](07-hacked-content-and-seo-incident-response.md) · [Next: Privacy safe analytics and reporting](09-privacy-safe-analytics-and-reporting.md)
