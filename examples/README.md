# Reproducible SEO audit example

These fixtures use example.com as a fictional website and are not copies of any real site.

Run from root:
```sh
python -m tools.audit_html examples/before.html
python -m tools.audit_html examples/after.html
```
Expected tested output: before fixture has seven heuristic findings (description, lang, viewport, canonical, noindex, image-alt, http-links); after fixture has none from this limited checker. This does not establish site security, ranking or full SEO quality. The image is an illustrative reference; no external asset is required for analysis.
