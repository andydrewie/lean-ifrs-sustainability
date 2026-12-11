# SPDX-License-Identifier: Apache-2.0
"""Public CLI controls. Run from the repository root with the pinned Lean on PATH."""

import csv
import io
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "examples" / "scope3" / "run.sh"


class Scope3CLI(unittest.TestCase):
    def run_cli(self, *args, exit_code=0):
        result = subprocess.run(
            ["sh", str(RUNNER), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=90,
        )
        self.assertEqual(result.returncode, exit_code, result.stderr or result.stdout)
        return result

    def row(self, *facts, current="shown", comparative="omitted"):
        result = self.run_cli(
            "--tsv", "--current", current, "--comparative", comparative, *facts
        )
        rows = list(csv.DictReader(io.StringIO(result.stdout), delimiter="\t"))
        self.assertEqual(len(rows), 1, result.stdout)
        return rows[0]

    def test_eligibility_and_continuation_are_separate_inputs(self):
        baseline = self.row()
        self.assertEqual(baseline["currentDecision"], "required")
        self.assertEqual(baseline["comparativeDecision"], "optional")
        self.assertEqual(baseline["overall"], "pass")
        for fact in ("--used-relief", "--continue-relief"):
            with self.subTest(fact=fact):
                changed = self.row(fact, "no")
                self.assertEqual(changed["currentAction"], "pass")
                self.assertEqual(changed["comparativeDecision"], "required")
                self.assertEqual(changed["comparativeAction"], "fail")
                self.assertEqual(changed["overall"], "fail")

    def test_missing_election_evidence_only_blocks_the_omission(self):
        missing = ("--used-relief", "unknown")
        omitted = self.row(*missing)
        self.assertEqual(omitted["comparativeDecision"], "unknown")
        self.assertEqual(omitted["overall"], "unresolved")
        shown = self.row(*missing, comparative="shown")
        self.assertEqual(shown["overall"], "pass")
        neither = self.row(*missing, current="omitted")
        self.assertEqual(neither["currentAction"], "fail")
        self.assertEqual(neither["comparativeDecision"], "not-triggered")
        self.assertEqual(neither["overall"], "fail")

    def test_relief_follows_the_emissions_year_within_one_edition(self):
        # The 2025 comparative now follows an initial 2024 reporting period.
        later = self.row("--first-year", "2024")
        self.assertEqual(later["comparativeDecision"], "required")
        self.assertEqual(later["overall"], "fail")
        both = self.row("--first-year", "2024", comparative="shown")
        self.assertEqual(both["overall"], "pass")

    def test_scope_and_edition_limits_even_when_both_figures_are_present(self):
        cases = [
            (("--comparative-year", "2024"), "outside"),
            (("--practicable", "no"), "outside"),
            (("--early-amendments", "yes"), "outside"),
            (("--early-amendments", "unknown"), "unresolved"),
            (("--report-year", "2027", "--current-year", "2027",
              "--comparative-year", "2026"), "outside"),
        ]
        for facts, expected in cases:
            with self.subTest(facts=facts):
                self.assertEqual(self.row(*facts, comparative="shown")["overall"], expected)

    def test_explanation_identifies_relevant_provisions_in_the_result_row(self):
        rendered = self.run_cli(
            "--continue-relief", "no", "--current", "shown", "--comparative", "omitted"
        ).stdout
        results = [line for line in rendered.splitlines() if line.startswith("| Y2-PAIR-A ")]
        self.assertEqual(len(results), 1, rendered)
        self.assertIn("S2.29(a)(i)(3)", results[0])
        self.assertIn("S1.70", results[0])
        self.assertIn("**fail**", results[0])

    def test_argument_errors_report_failure_to_the_caller(self):
        bad_args = [
            ("--continue-relief", "sometimes"),
            ("--report-year", "later"),
            ("--search", "--current", "omitted"),
        ]
        for args in bad_args:
            with self.subTest(args=args):
                result = self.run_cli(*args, exit_code=2)
                self.assertTrue(result.stderr.strip())
                self.assertNotIn("currentDecision", result.stdout)


if __name__ == "__main__":
    unittest.main()
