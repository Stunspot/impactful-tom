"""Unit and adversarial boundary tests for scripts/kpi_engine.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugins" / "impactful-tom" / "skills" / "impactful-tom" / "scripts" / "kpi_engine.py"

sys.path.insert(0, str(SCRIPT.parent))
import kpi_engine  # noqa: E402


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


class TestKpiEngine(unittest.TestCase):
    def test_runway_static_growth_and_burn_multiple(self) -> None:
        # At 2% MoM growth, revenue reaches only ~46k before cash runs out -> not default alive
        res = kpi_engine.calc_runway(
            cash=180000,
            monthly_revenue=40000,
            monthly_expenses=65000,
            revenue_growth_pct=2.0,
            net_new_arr=200000,
            as_of="2026-10-01",
        )
        r = res["results"]
        self.assertEqual(r["static_net_monthly_burn"], 25000.0)
        self.assertEqual(r["static_runway_months"], 7.2)
        self.assertEqual(r["burn_multiple"], 1.5)
        self.assertFalse(r["default_alive"])
        self.assertIsNotNone(r["growth_adjusted_runway_months"])
        self.assertGreater(r["growth_adjusted_runway_months"], r["static_runway_months"])
        self.assertGreater(
            r["sensitivity_static_runway_months"]["expenses_minus_15_pct"],
            r["static_runway_months"],
        )

        # At 5% MoM growth, compounding crosses $65k expenses in month 11 with cash remaining -> default alive
        alive = kpi_engine.calc_runway(
            cash=180000,
            monthly_revenue=40000,
            monthly_expenses=65000,
            revenue_growth_pct=5.0,
            as_of="2026-10-01",
        )
        self.assertTrue(alive["results"]["default_alive"])
        self.assertIsNone(alive["results"]["growth_adjusted_runway_months"])

    def test_runway_default_alive_and_cash_positive(self) -> None:
        res = kpi_engine.calc_runway(
            cash=500000,
            monthly_revenue=45000,
            monthly_expenses=50000,
            revenue_growth_pct=5.0,
            as_of="2026-10-01",
        )
        self.assertTrue(res["results"]["default_alive"])

        pos = kpi_engine.calc_runway(
            cash=50000,
            monthly_revenue=60000,
            monthly_expenses=50000,
            as_of="2026-10-01",
        )
        self.assertEqual(pos["results"]["static_status"], "cash_flow_positive_or_breakeven")
        self.assertIsNone(pos["results"]["static_runway_months"])
        self.assertTrue(pos["results"]["default_alive"])

    def test_runway_under_6_months_emits_warning_and_rejects_bad_inputs(self) -> None:
        res = kpi_engine.calc_runway(
            cash=100000,
            monthly_revenue=20000,
            monthly_expenses=45000,
            as_of="2026-10-01",
        )
        self.assertEqual(res["results"]["static_runway_months"], 4.0)
        self.assertTrue(any("under 6 months" in w for w in res["warnings"]))
        with self.assertRaises(ValueError):
            kpi_engine.calc_runway(cash=-1, monthly_revenue=0, monthly_expenses=1000)

    def test_mrr_bridge_catches_whale_churn_and_leaky_bucket(self) -> None:
        res = kpi_engine.calc_mrr_bridge(
            start_mrr=40000,
            new_mrr=7000,
            expansion_mrr=1000,
            contraction_mrr=2000,
            churned_mrr=5500,
            start_logos=40,
            new_logos=7,
            churned_logos=1,
        )
        r = res["results"]
        self.assertEqual(r["ending_mrr"], 40500.0)
        self.assertEqual(r["net_new_mrr"], 500.0)
        self.assertEqual(r["gross_revenue_churn_pct"], 18.75)
        self.assertEqual(r["net_revenue_retention_pct"], 83.75)
        self.assertEqual(r["logo_metrics"]["logo_churn_pct"], 2.5)
        self.assertEqual(r["logo_metrics"]["churned_logo_arpa"], 5500.0)
        signals = " ".join(r["diagnostic_signals"])
        self.assertIn("Whale churn divergence", signals)
        self.assertIn("Leaky bucket", signals)

    def test_mrr_bridge_rejects_impossible_churn(self) -> None:
        with self.assertRaises(ValueError):
            kpi_engine.calc_mrr_bridge(start_mrr=10000, new_mrr=0, churned_mrr=20000)
        with self.assertRaises(ValueError):
            kpi_engine.calc_mrr_bridge(
                start_mrr=10000, new_mrr=0, start_logos=10, churned_logos=15
            )

    def test_unit_economics_positive_and_negative_margin(self) -> None:
        res = kpi_engine.calc_unit_economics(
            price=100,
            variable_cost=20,
            fixed_monthly_cost=12000,
            cac=320,
            monthly_churn_pct=4.0,
        )
        r = res["results"]
        self.assertEqual(r["contribution_margin_dollars"], 80.0)
        self.assertEqual(r["contribution_margin_pct"], 80.0)
        self.assertEqual(r["breakeven_units_monthly"], 150)
        self.assertEqual(r["cac_payback_months"], 4.0)
        self.assertEqual(r["gross_margin_ltv"], 2000.0)
        self.assertEqual(r["ltv_to_cac"], 6.25)

        neg = kpi_engine.calc_unit_economics(price=50, variable_cost=60, fixed_monthly_cost=5000, cac=100)
        self.assertIsNone(neg["results"]["breakeven_units_monthly"])
        self.assertTrue(any("<= 0" in w for w in neg["warnings"]))

    def test_experiment_gate_verdicts_and_multivariant(self) -> None:
        fast = kpi_engine.calc_experiment_gate(
            baseline_rate=0.10, target_rate=0.18, daily_traffic=250, horizon_days=7
        )
        self.assertEqual(fast["results"]["verdict"], "ADMIT_FAST_EXPERIMENT")

        slow = kpi_engine.calc_experiment_gate(
            baseline_rate=0.04, target_rate=0.05, daily_traffic=50, horizon_days=7
        )
        self.assertEqual(slow["results"]["verdict"], "SWITCH_TO_QUALITATIVE_OR_CONCIERGE")

        two_arm = kpi_engine.calc_experiment_gate(
            baseline_rate=0.05, target_rate=0.08, daily_traffic=500, horizon_days=14, variants=2
        )
        three_arm = kpi_engine.calc_experiment_gate(
            baseline_rate=0.05, target_rate=0.08, daily_traffic=500, horizon_days=14, variants=3
        )
        self.assertGreater(
            three_arm["results"]["required_total_samples"],
            two_arm["results"]["required_total_samples"],
        )

        with self.assertRaises(ValueError):
            kpi_engine.calc_experiment_gate(
                baseline_rate=0.05, target_rate=0.05, daily_traffic=100, horizon_days=7
            )

    def test_case_init_overwrite_guard_and_validate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "founder-case.md"
            p1 = run_cli(
                "case",
                "init",
                "--output",
                str(target),
                "--owner",
                "Sam",
                "--stage",
                "Traction Plateau",
                "--decision",
                "Whether to pause lead spend and fix onboarding churn",
                "--as-of",
                "2026-12-22",
                "--json",
            )
            self.assertEqual(p1.returncode, 0, p1.stderr)
            self.assertTrue(target.is_file())

            # Refuses overwrite without --force
            p2 = run_cli(
                "case",
                "init",
                "--output",
                str(target),
                "--owner",
                "Sam",
                "--decision",
                "Overwrite attempt",
                "--json",
            )
            self.assertEqual(p2.returncode, 2)

            # Validate succeeds on clean case
            pv = run_cli("case", "validate", "--input", str(target), "--json")
            self.assertEqual(pv.returncode, 0, pv.stdout)
            self.assertTrue(json.loads(pv.stdout)["valid"])

            # Validate fails cleanly when headings are removed
            target.write_text("# Broken Case\n", encoding="utf-8")
            pv_bad = run_cli("case", "validate", "--input", str(target), "--json")
            self.assertEqual(pv_bad.returncode, 1)
            payload = json.loads(pv_bad.stdout)
            self.assertFalse(payload["valid"])
            self.assertGreater(len(payload["missing_headings"]), 0)

    def test_cli_json_and_error_exit_codes(self) -> None:
        ok = run_cli(
            "mrr-bridge",
            "--start-mrr",
            "40000",
            "--new-mrr",
            "5000",
            "--churned-mrr",
            "4500",
            "--json",
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)
        data = json.loads(ok.stdout)
        self.assertEqual(data["results"]["ending_mrr"], 40500.0)

        bad = run_cli("runway", "--cash", "-10", "--monthly-revenue", "100", "--monthly-expenses", "200", "--json")
        self.assertEqual(bad.returncode, 2)
        self.assertIn("error", json.loads(bad.stderr))

    def test_runway_near_breakeven_date_overflow_handled_cleanly(self) -> None:
        proc = run_cli(
            "runway",
            "--cash",
            "10000000",
            "--monthly-revenue",
            "99900",
            "--monthly-expenses",
            "100000",
            "--as-of",
            "2026-10-01",
            "--json",
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["results"]["static_runway_months"], 100000.0)
        self.assertIsNone(data["results"]["static_zero_cash_date"])
        self.assertTrue(any("1,200 months" in w for w in data["warnings"]))

        huge = run_cli(
            "runway",
            "--cash",
            "1e12",
            "--monthly-revenue",
            "0",
            "--monthly-expenses",
            "1",
            "--as-of",
            "2026-10-01",
            "--json",
        )
        self.assertEqual(huge.returncode, 0, huge.stderr)
        self.assertIsNone(json.loads(huge.stdout)["results"]["static_zero_cash_date"])

    def test_case_init_rejects_existing_directory_with_json_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = run_cli(
                "case",
                "init",
                "--output",
                tmp,
                "--owner",
                "Sam",
                "--decision",
                "Test directory collision",
                "--force",
                "--json",
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("existing directory", json.loads(proc.stderr)["error"])

    def test_edge_warnings_for_logos_churn_and_zero_cac(self) -> None:
        res_logo = kpi_engine.calc_mrr_bridge(
            start_mrr=10000, new_mrr=5000, churned_mrr=11000, churned_logos=2
        )
        self.assertTrue(any("--start-logos" in w for w in res_logo["warnings"]))
        self.assertTrue(any("exceeds start_mrr" in w for w in res_logo["warnings"]))

        res_cac = kpi_engine.calc_unit_economics(
            price=100, variable_cost=20, cac=0, monthly_churn_pct=5.0
        )
        self.assertIsNone(res_cac["results"]["ltv_to_cac"])
        self.assertTrue(any("cac is 0" in w for w in res_cac["warnings"]))

    def test_all_documented_cli_examples_in_reference_execute_cleanly(self) -> None:
        import re
        import shlex

        ref_path = SCRIPT.parent.parent / "references" / "kpi-decision-system.md"
        ref_text = ref_path.read_text(encoding="utf-8")
        commands = re.findall(r"`python -B scripts/kpi_engine\.py ([^`]+)`", ref_text)
        self.assertGreaterEqual(len(commands), 6, "expected documented CLI examples in kpi-decision-system.md")

        with tempfile.TemporaryDirectory() as tmp:
            case_file = (Path(tmp) / "founder-case.md").as_posix()
            for raw in commands:
                replaced = raw.replace("path/to/founder-case.md", case_file)
                argv = shlex.split(replaced)
                proc = run_cli(*argv)
                self.assertEqual(proc.returncode, 0, f"Documented CLI failed: {raw}\nstderr={proc.stderr}\nstdout={proc.stdout}")


if __name__ == "__main__":
    unittest.main()
