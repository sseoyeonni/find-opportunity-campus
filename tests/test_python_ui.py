from html.parser import HTMLParser
from pathlib import Path
import unittest


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.external_files = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("src"):
            self.external_files.append(attrs["src"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.external_files.append(attrs.get("href"))


class PythonUITests(unittest.TestCase):
    def test_campus_has_no_separate_frontend_file_dependencies(self):
        from campus_ui import CAMPUS_HTML
        parser = AssetParser()
        parser.feed(CAMPUS_HTML)
        self.assertEqual(parser.external_files, [])
        self.assertIn("<canvas", CAMPUS_HTML)
        self.assertIn("streamlit:setComponentValue", CAMPUS_HTML)

    def test_component_writes_identical_document_outside_source_directory(self):
        from campus_component import component_directory
        from campus_ui import CAMPUS_HTML
        generated = component_directory()
        source_root = Path(__file__).resolve().parents[1]
        self.assertFalse(generated.is_relative_to(source_root))
        self.assertEqual((generated / "index.html").read_text(encoding="utf-8"), CAMPUS_HTML)
        self.assertEqual(generated, component_directory())


if __name__ == "__main__":
    unittest.main()
