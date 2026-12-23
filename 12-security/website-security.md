# Website security checks for SEO audits

## Scope and safe method
Review only authorized public responses and configurations. No exploitation, active vulnerability probes, brute force or intrusive scans. A failed fetch means unknown, not vulnerable.

| Control | Defensive review | Validation |
|---|---|---|
| TLS | Confirm valid hostname, trusted certificate and HTTPS redirects | Browser security panel |
| Mixed content | Serve assets and forms through HTTPS | Browser console |
| CSP | Restrict script and resource origins; use report-only rollout then reviewed enforcement | Functional and console tests |
| Frame protection | Prefer appropriate CSP frame-ancestors; legacy X-Frame-Options where needed | Confirm intentional embed behavior |
| MIME sniffing | Configure X-Content-Type-Options: nosniff | Inspect response and correct content types |
| Referrer policy | Select privacy-appropriate policy | Inspect response; test integrations |
| HSTS | Introduce after HTTPS review; cautiously expand duration and subdomain scope | Verify all affected hosts |
| Access control | Authenticate private pages; robots.txt is not access control | Review permissions in staging |
| Forms | Validate input server-side, apply rate limits, CSRF protections where relevant | Authorized functional testing |
| Dependencies | Review supported versions and updates, review lockfiles where relevant | Test updates in staging |
| Monitoring | Check unexpected index URLs and Search Console security issues | Review verified property only |

## Deployment example
A static service website can start with a report-only CSP designed for the site's actual dependencies. Do not copy a universal CSP or HSTS preload setting into production; test analytics, forms, styles and embeds first. Keep a rollback plan.

## Response plan
If suspicious content appears: preserve evidence privately, restrict access as needed, involve the authorized owner, remediate root cause, rotate compromised credentials and validate recovery. Request review in Search Console when relevant. Do not expose sensitive details in public reports.

References: [OWASP HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) and [Google Search documentation](https://developers.google.com/search/docs).
