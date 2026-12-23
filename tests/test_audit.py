import unittest
from tools.audit_html import audit

class AuditTests(unittest.TestCase):
    def codes(self, html):
        return {x["code"] for x in audit(html)["findings"]}
    def test_missing(self):
        self.assertTrue({"title", "description", "h1", "lang", "viewport", "canonical"} <= self.codes("<html></html>"))
    def test_complete(self):
        html = '<html lang="en"><head><title>SEO</title><meta name="description" content="Learn SEO"><meta name="viewport" content="width=device-width"><link rel="canonical" href="https://example.com/"></head><body><h1>SEO audit</h1><img src="icon.png" alt=""></body></html>'
        self.assertEqual(set(), self.codes(html))
    def test_noindex_and_missing_alt(self):
        self.assertTrue({"noindex", "image-alt"} <= self.codes('<meta name="robots" content="noindex, follow"><img src="a.png">'))
    def test_duplicates(self):
        self.assertTrue({"title", "canonical"} <= self.codes('<title>A</title><title>B</title><link rel="canonical" href=""><link rel="canonical" href="/x">'))
    def test_nested_heading(self):
        self.assertNotIn("h1", self.codes("<h1><span>Audit</span> checklist</h1>"))
    def test_googlebot_none(self):
        self.assertIn("noindex", self.codes('<meta name="googlebot" content="none">'))
    def test_empty_attributes(self):
        self.assertTrue({"title", "description", "viewport", "image-alt"} <= self.codes('<title> </title><meta name="description" content><meta name="viewport" content><img alt>'))
    def test_no_network(self):
        result = audit('<a href="http://example.com">Link</a>')
        self.assertEqual("static HTML only", result["scope"])
        self.assertIn("http-links", {x["code"] for x in result["findings"]})

if __name__ == "__main__":
    unittest.main()
