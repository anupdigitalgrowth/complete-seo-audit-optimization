# HTTPS and transport security

[Repository home](../README.md) · [Audit tracker](../07-optimization/issue-register.csv)

## Fundamentals

HTTPS protects data in transit when TLS is correctly configured; it does not by itself make a site secure.

## Audit procedure

On an authorized site, inspect certificate validity and hostname, HTTP-to-HTTPS redirects, mixed content and browser warnings. Review response headers using the security checklist.

## Optimization playbook

Use valid managed certificates, HTTPS-only links and canonical URLs. Test HSTS carefully after confirming every affected HTTPS host works; avoid preload until reviewed.

## Practical example (illustrative, not observed)

A service page loads an image over HTTP. Serve image through HTTPS and retest browser console.

## Acceptance criteria

No mixed content errors, certificate valid, HTTPS canonical and redirect behavior correct. Do not publish sensitive headers or tokens.

## Evidence and status

Live result: **not verified**. Record actual URL, timestamp, tool, evidence, severity, assigned owner and retest status in the issue register. A missing tool result is unknown, not a confirmed problem. Do not apply production changes without authorization.

## Official reference

https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
