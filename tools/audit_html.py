"""Offline HTML audit. No networking, subprocesses, credentials or external dependencies."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

MAX_BYTES = 2_000_000

class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titles, self.h1s, self.meta, self.canonicals = [], [], {}, []
        self.images, self.links, self.jsonld = [], [], 0
        self.lang, self.capture = "", None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang") or ""
        elif tag in ("title", "h1"):
            self.capture = tag
            (self.titles if tag == "title" else self.h1s).append("")
        elif tag == "meta":
            name = (a.get("name") or "").lower()
            if name:
                self.meta.setdefault(name, []).append(a.get("content") or "")
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonicals.append(a.get("href") or "")
        elif tag == "img":
            self.images.append(a)
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.jsonld += 1
    def handle_endtag(self, tag):
        if tag == self.capture:
            self.capture = None
    def handle_data(self, data):
        if self.capture:
            target = self.titles if self.capture == "title" else self.h1s
            target[-1] += data

def audit(html):
    p = AuditParser()
    p.feed(html)
    p.close()
    findings = []
    def flag(code, severity, message):
        findings.append({"code": code, "severity": severity, "message": message})
    if len(p.titles) != 1 or not all(t.strip() for t in p.titles):
        flag("title", "high", "Review missing, empty or multiple title elements.")
    if not any(x.strip() for x in p.meta.get("description", [])):
        flag("description", "medium", "No nonempty meta description detected.")
    if len(p.h1s) != 1 or not all(h.strip() for h in p.h1s):
        flag("h1", "review", "Review primary heading clarity; multiple H1s are not inherently errors.")
    if not p.lang.strip():
        flag("lang", "medium", "Missing HTML language declaration.")
    if not any(x.strip() for x in p.meta.get("viewport", [])):
        flag("viewport", "medium", "No nonempty viewport metadata detected.")
    if len(p.canonicals) != 1 or not all(x.strip() for x in p.canonicals):
        flag("canonical", "review", "Review absent, empty or multiple canonical declarations.")
    for c in p.canonicals:
        try:
            if urlsplit(c).scheme != "https" or not urlsplit(c).netloc:
                flag("canonical-url", "review", "Review canonical URL; prefer an absolute HTTPS URL.")
        except ValueError:
            flag("canonical-url", "review", "Malformed canonical URL.")
    if any("noindex" in x.lower() or "none" in x.lower().replace(",", " ").split()
           for x in p.meta.get("robots", []) + p.meta.get("googlebot", [])):
        flag("noindex", "high", "Noindex detected; confirm this matches intended visibility.")
    missing_alt = sum("alt" not in img or img["alt"] is None for img in p.images)
    if missing_alt:
        flag("image-alt", "medium", f"{missing_alt} image(s) without an alt attribute.")
    insecure = sum(x.lower().startswith("http://") for x in p.links)
    if insecure:
        flag("http-links", "review", f"{insecure} HTTP link(s); review appropriate HTTPS alternatives.")
    return {"scope": "static HTML only", "counts": {"titles": len(p.titles), "h1": len(p.h1s),
            "images": len(p.images), "links": len(p.links), "jsonld_blocks": p.jsonld},
            "findings": findings,
            "limitations": ["No live URL, headers, rendering, link status, indexing, accessibility conformance or schema validation checks.",
                            "Findings require manual review; not a ranking or security score."]}

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("html", type=Path, help="Local HTML file you are authorized to inspect")
    args = cli.parse_args()
    try:
        if not args.html.is_file():
            raise ValueError("Input must be a regular local file")
        with args.html.open("rb") as file:
            raw = file.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("File exceeds 2 MB limit")
        result = audit(raw.decode("utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        cli.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=True))

if __name__ == "__main__":
    main()
