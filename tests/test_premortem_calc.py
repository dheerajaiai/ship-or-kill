"""Hand-computed expectations for scripts/premortem_calc.py."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CALC = Path(__file__).resolve().parents[1] / "scripts" / "premortem_calc.py"

TASKS = [
    {"id": "A", "o": 2, "m": 4, "p": 6},
    {"id": "B", "o": 6, "m": 10, "p": 20, "deps": ["A"]},
    {"id": "C", "o": 3, "m": 5, "p": 13, "deps": ["A"]},
    {"id": "D", "o": 5, "m": 9, "p": 13, "deps": ["B", "C"]},
]


class CalcTest(unittest.TestCase):
    def run_calc(self, *args, data=None, flag=None):
        with tempfile.TemporaryDirectory() as d:
            extra = []
            if data is not None:
                f = Path(d) / "in.json"
                f.write_text(json.dumps(data))
                extra = [flag, str(f)]
            r = subprocess.run([sys.executable, str(CALC), *args, *extra, "--json"],
                               capture_output=True, text=True, check=True)
            return json.loads(r.stdout)

    def test_pert(self):
        r = self.run_calc("pert", data=TASKS, flag="--tasks")
        # expected: A 4, B 11, C 6, D 9
        self.assertAlmostEqual(r["sum_expected"], 30.0)
        # sd: 4/6, 14/6, 10/6, 8/6 -> sqrt(376)/6
        self.assertAlmostEqual(r["sigma"], 376 ** 0.5 / 6)

    def test_cpm(self):
        r = self.run_calc("cpm", data=TASKS, flag="--tasks")
        self.assertAlmostEqual(r["duration"], 24.0)
        self.assertEqual(r["critical_path"], ["A", "B", "D"])
        self.assertAlmostEqual({x["id"]: x["float"] for x in r["rows"]}["C"], 5.0)

    def test_montecarlo_bounds_and_slip(self):
        base = self.run_calc("montecarlo", "--hours-per-week", "10", data=TASKS, flag="--tasks")
        e = base["effort"]
        self.assertTrue(16 <= e["p50"] <= e["p80"] <= e["p90"] <= 52)
        self.assertAlmostEqual(e["p50"], 30, delta=1.5)
        self.assertAlmostEqual(base["weeks"]["p80"], e["p80"] / 10)
        slipped = self.run_calc("montecarlo", "--slip", "2", data=TASKS, flag="--tasks")
        self.assertAlmostEqual(slipped["effort"]["p80"], 2 * e["p80"])

    def test_cocomo(self):
        r = self.run_calc("cocomo", "--kloc", "10")
        self.assertAlmostEqual(r["effort_pm"], 2.4 * 10 ** 1.05)
        self.assertAlmostEqual(r["duration_months"], 2.5 * r["effort_pm"] ** 0.38)

    def test_risks_ranked(self):
        r = self.run_calc("risks", data=[{"risk": "low", "p": 0.1, "impact": 2},
                                         {"risk": "high", "p": 0.5, "impact": 5}], flag="--risks")
        self.assertEqual([x["risk"] for x in r], ["high", "low"])
        self.assertEqual(r[0]["exposure"], 2.5)

    def test_capacity(self):
        r = self.run_calc("capacity", "--hours", "12", flag="--projects",
                          data=[{"name": "x", "remaining_hours": 30, "deadline_weeks": 2},
                                {"name": "parked", "remaining_hours": 99, "deadline_weeks": 1, "active": False}])
        self.assertAlmostEqual(r["load_ratio"], 1.25)
        self.assertEqual((r["status"], r["active"]), ("RED", 1))

    def test_evm(self):
        r = self.run_calc("evm", "--bac", "100", "--pv", "40", "--ev", "25", "--ac", "35")
        self.assertEqual((r["SV"], r["CV"]), (-15, -10))
        self.assertAlmostEqual(r["SPI"], 0.625)
        self.assertAlmostEqual(r["EAC"], 140)


if __name__ == "__main__":
    unittest.main()
