# SPDX-License-Identifier: Apache-2.0
"""Offline control cases for the public source monitor. All sample text is invented."""
from copy import deepcopy
from datetime import date, timedelta
from pathlib import Path
import tempfile
import unittest

from monitor_sources import DOCUMENTS, FRESH_FOR, capture, comparison

DAY = date(2026, 12, 11)


def fixture(key, references):
    series = "S1" if key.startswith("s1") else "S2"
    rows = "".join(f'<div id="{anchor}">Demo <b>number</b>   42.</div>' for anchor in references)
    return f'<html><body><div id="IFRS-{series}_1"></div><div id="IFRS-{series}_APPA"></div>{rows}</body></html>'


class MonitorControls(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        for key, (_, references) in DOCUMENTS.items():
            (self.folder / f"{key}.html").write_text(fixture(key, references), encoding="utf-8")
        self.baseline = capture(self.folder, DAY)
        self.page = self.folder / "s2-issued.html"

    def replace(self, before, after):
        text = self.page.read_text(encoding="utf-8")
        self.assertIn(before, text)
        self.page.write_text(text.replace(before, after), encoding="utf-8")

    def compare(self):
        return comparison(self.baseline, capture(self.folder, DAY), DAY)

    def test_unchanged_and_formatting_only(self):
        self.replace("number</b>   42", "number</b> 42")
        self.assertFalse(self.compare()[0])

    def test_changed_and_missing_are_actionable(self):
        self.replace('id="IFRS-S2_C5">Demo', 'id="IFRS-S2_C5">Revised')
        self.replace('id="IFRS-S2_C3"', 'id="moved-C3"')
        flagged, report = self.compare()
        self.assertTrue(flagged)
        self.assertIn("**Changed**", report)
        self.assertIn("**Missing anchor**", report)
        self.assertIn("IFRS-S2_C5", report)
        self.assertIn("2026 report", report)
        self.assertNotIn("Revised", report)

    def test_blocked_or_missing_documents_are_unavailable(self):
        self.page.write_text("<html><body>Sign in</body></html>", encoding="utf-8")
        (self.folder / "s1-issued.html").unlink()
        flagged, report = self.compare()
        self.assertTrue(flagged)
        self.assertEqual(report.count("**Unavailable**"), 2)
        self.assertNotIn("**Changed**", report)
        self.assertNotIn("**Missing anchor**", report)

    def test_due_date_and_future_date(self):
        self.assertFalse(comparison(self.baseline, self.baseline, DAY + FRESH_FOR - timedelta(days=1))[0])
        self.assertIn("Review due", comparison(self.baseline, self.baseline, DAY + FRESH_FOR)[1])
        future = deepcopy(self.baseline)
        future["observed_on"] = (DAY + timedelta(days=1)).isoformat()
        with self.assertRaises(ValueError):
            comparison(self.baseline, future, DAY)

    def test_invalid_observation_is_rejected(self):
        invalid = deepcopy(self.baseline)
        invalid["documents"]["s2-issued"]["paragraphs"]["IFRS-S2_C4"] = "missing digest"
        with self.assertRaises(ValueError):
            comparison(self.baseline, invalid, DAY)


if __name__ == "__main__":
    unittest.main()
