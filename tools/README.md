# Offline SEO HTML checker

Requires Python 3.10+; no third-party packages or network requests.

From repository root:
```sh
python -m tools.audit_html examples/before.html
python -m tools.audit_html examples/after.html
python -m unittest discover -s tests -v
```

Accepts a UTF-8 local HTML file up to 2 MB. It prints a JSON report to standard output with counts and heuristic findings; it does not expose raw HTML. Use only authorized local HTML. Do not publish private inputs or outputs. It does not crawl, render JavaScript, inspect headers, validate schema, determine search indexing or perform a vulnerability scan. Manual review is mandatory.
