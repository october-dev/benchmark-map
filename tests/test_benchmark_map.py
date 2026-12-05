"""Tests verifying exact Mercor snapshot counts, leaf drill-down, and multi-domain data mapping."""
from __future__ import annotations

import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "benchmark_map.py"
DATA_GZ = ROOT / "data" / "mercor_benchmark_map.json.gz"


class BenchmarkMapTests(unittest.TestCase):
    def test_snapshot_exact_mercor_totals(self) -> None:
        with gzip.open(DATA_GZ, "rt", encoding="utf-8") as f:
            snap = json.load(f)
        c = snap["meta"]["counts"]
        self.assertEqual(c["benchmarks"], 29)
        self.assertEqual(c["families"], 22)
        self.assertEqual(c["zero_coverage_families_at_5"], 6)
        self.assertEqual(c["occupations_total"], 923)
        self.assertEqual(c["occupations_covered_index_ge_5"], 208)
        self.assertEqual(c["tasks_total"], 18797)
        self.assertEqual(c["tasks_covered_index_ge_5"], 924)
        self.assertEqual(c["occupations_covered_apex_ge_5"], 34)
        self.assertEqual(c["tasks_covered_apex_ge_5"], 101)
        self.assertEqual(len(snap["occupations"]), 923)
        self.assertEqual(sum(len(o["tasks"]) for o in snap["occupations"].values()), 18797)
        # Spot-check leaf nodes
        crane = snap["occupations"]["53-7021.00"]
        self.assertEqual(crane["total_tasks"], 11)
        self.assertEqual(crane["index_tasks_ge_5"], 0)
        acct = snap["occupations"]["13-2011.00"]
        self.assertEqual(acct["total_tasks"], 29)
        self.assertEqual(acct["index_tasks_ge_5"], 19)

    def test_multi_domain_mapping_and_outputs(self) -> None:
        cases = [
            (
                "accounting",
                "GAAP financial statements, QuickBooks AP/AR ledgers, audit workpapers, tax returns",
                "Business and Financial Operations",
            ),
            (
                "healthcare",
                "ICU nursing shift handoff notes, EHR patient medication charting, bedside vitals",
                "Healthcare Practitioners and Technical",
            ),
            (
                "code",
                "Python and TypeScript software repositories, unit tests, debugging, API design, GitHub PRs",
                "Computer and Mathematical",
            ),
            (
                "cars-cranes",
                "OBD-II automotive engine fault diagnostics, J1939 tower crane load moment and hydraulic repair orders",
                "Installation, Maintenance, and Repair",
            ),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for label, desc, expected_family in cases:
                out_dir = Path(tmp) / label
                r = subprocess.run(
                    [
                        sys.executable,
                        str(SCRIPT),
                        "map",
                        "--label",
                        label,
                        "--describe",
                        desc,
                        "--out",
                        str(out_dir),
                        "--emit-llm-packet",
                    ],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(r.returncode, 0, f"{label} failed:\n{r.stderr}")
                res = json.loads((out_dir / "benchmark_map_result.json").read_text(encoding="utf-8"))
                fams = [f["family"] for f in res["matched_families"][:4]]
                self.assertIn(expected_family, fams, f"{label}: expected {expected_family} in {fams}")
                self.assertTrue((out_dir / "benchmark_map_report.md").exists())
                self.assertTrue((out_dir / "mapped_leaf_tasks.csv").exists())
                self.assertTrue((out_dir / "llm_mapping_packet.json").exists())

            # Check cars/cranes is flagged as GREENFIELD or HIGH-GAP while accounting/code have competing benchmarks
            cars_res = json.loads((Path(tmp) / "cars-cranes" / "benchmark_map_result.json").read_text(encoding="utf-8"))
            self.assertIn(cars_res["gap_summary"]["verdict"], {"GREENFIELD WHITESPACE", "HIGH-GAP / UNDERPOWERED"})
            acct_res = json.loads((Path(tmp) / "accounting" / "benchmark_map_result.json").read_text(encoding="utf-8"))
            self.assertGreaterEqual(acct_res["gap_summary"]["competing_domain_benchmarks_count"], 3)

    def test_drill_and_overview_cli(self) -> None:
        r1 = subprocess.run([sys.executable, str(SCRIPT), "overview", "--only-uncovered"], capture_output=True, text=True)
        self.assertEqual(r1.returncode, 0)
        self.assertIn("Healthcare Support", r1.stdout)
        self.assertIn("Farming, Fishing, and Forestry", r1.stdout)

        r2 = subprocess.run([sys.executable, str(SCRIPT), "drill", "--soc", "49-3023.00"], capture_output=True, text=True)
        self.assertEqual(r2.returncode, 0)
        self.assertIn("Automotive Service Technicians and Mechanics", r2.stdout)
        self.assertIn("UNCOVERED", r2.stdout)


if __name__ == "__main__":
    unittest.main()
