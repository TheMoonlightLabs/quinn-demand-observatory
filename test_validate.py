import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).parent


class TestDemandSignals(unittest.TestCase):
    def test_signals_json_valid(self):
        raw = json.loads((BASE / "signals.json").read_text(encoding="utf-8"))
        signals = raw if isinstance(raw, list) else raw.get("signals", [])
        self.assertGreaterEqual(len(signals), 5, "Expected at least 5 validated demand signals")
        for sig in signals:
            for field in ("id", "title", "category", "wtp_tier", "summary", "mvp_spec", "sources"):
                self.assertIn(field, sig, f"Missing field {field} in {sig.get('id')}")
            self.assertGreaterEqual(len(sig["sources"]), 1, f"Signal {sig['id']} must have >=1 live source")
            for src in sig["sources"]:
                self.assertTrue(src["url"].startswith("https://"), f"Invalid URL: {src['url']}")
                self.assertTrue(src["quote"], f"Empty quote in {sig['id']}")

    def test_rss_xml_well_formed(self):
        tree = ET.parse(BASE / "rss.xml")
        root = tree.getroot()
        self.assertEqual(root.tag, "rss")
        items = root.findall("./channel/item")
        self.assertGreaterEqual(len(items), 5, "Expected at least 5 RSS items")

    def test_index_html_present(self):
        html = (BASE / "index.html").read_text(encoding="utf-8")
        self.assertIn("signals.json", html)
        self.assertIn("rss.xml", html)


if __name__ == "__main__":
    unittest.main()
