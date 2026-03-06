"""
╔══════════════════════════════════════════════════════════════╗
║   CODE RUSHERS — Test Suite (Python unittest)               ║
║   Language: Python 3.10+                                    ║
║   Run: python -m pytest tests/ -v                           ║
╚══════════════════════════════════════════════════════════════╝
"""

import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ml.forecasting_engine import (
    Subscriber, RevenueCalculator, RevenueForecastEngine,
    ChurnPredictor, InsightGenerator, PLAN_PRICES
)


# ─── FIXTURES ─────────────────────────────────────────────────
def make_subscribers():
    return [
        Subscriber(1, "Alice",  "alice@a.com",  "premium", "Jan 2024"),
        Subscriber(2, "Bob",    "bob@b.com",    "medium",  "Feb 2024"),
        Subscriber(3, "Carol",  "carol@c.com",  "normal",  "Mar 2024"),
        Subscriber(4, "David",  "david@d.com",  "normal",  "Apr 2024"),
        Subscriber(5, "Eva",    "eva@e.com",    "premium", "May 2024"),
    ]


# ─── SUBSCRIBER TESTS ─────────────────────────────────────────
class TestSubscriber(unittest.TestCase):

    def test_mrr_normal(self):
        s = Subscriber(1, "Test", "t@t.com", "normal", "Jan 2024")
        self.assertEqual(s.mrr, 29)

    def test_mrr_medium(self):
        s = Subscriber(1, "Test", "t@t.com", "medium", "Jan 2024")
        self.assertEqual(s.mrr, 79)

    def test_mrr_premium(self):
        s = Subscriber(1, "Test", "t@t.com", "premium", "Jan 2024")
        self.assertEqual(s.mrr, 199)

    def test_ltv_premium_higher(self):
        p = Subscriber(1, "P", "p@p.com", "premium", "Jan 2024")
        n = Subscriber(2, "N", "n@n.com", "normal",  "Jan 2024")
        self.assertGreater(p.ltv, n.ltv)

    def test_churn_risk_normal_is_high(self):
        s = Subscriber(1, "T", "t@t.com", "normal", "Jan 2024")
        self.assertEqual(s.churn_risk, "HIGH")

    def test_churn_risk_premium_is_low(self):
        s = Subscriber(1, "T", "t@t.com", "premium", "Jan 2024")
        self.assertEqual(s.churn_risk, "LOW")

    def test_to_dict_has_required_keys(self):
        s = Subscriber(1, "Test", "t@t.com", "medium", "Jan 2024")
        d = s.to_dict()
        for key in ["id", "name", "email", "plan", "mrr", "ltv", "churn_risk"]:
            self.assertIn(key, d)


# ─── REVENUE CALCULATOR TESTS ─────────────────────────────────
class TestRevenueCalculator(unittest.TestCase):

    def setUp(self):
        self.subs = make_subscribers()
        self.calc = RevenueCalculator(self.subs)

    def test_mrr_calculation(self):
        # 2 premium (199x2) + 1 medium (79) + 2 normal (29x2)
        expected = 199 * 2 + 79 * 1 + 29 * 2
        self.assertEqual(self.calc.compute_mrr(), expected)

    def test_arr_is_12x_mrr(self):
        self.assertEqual(self.calc.compute_arr(), self.calc.compute_mrr() * 12)

    def test_arpu_positive(self):
        self.assertGreater(self.calc.compute_arpu(), 0)

    def test_plan_breakdown_has_all_plans(self):
        bd = self.calc.plan_breakdown()
        self.assertIn("normal", bd)
        self.assertIn("medium", bd)
        self.assertIn("premium", bd)

    def test_plan_breakdown_counts(self):
        bd = self.calc.plan_breakdown()
        self.assertEqual(bd["normal"]["count"], 2)
        self.assertEqual(bd["medium"]["count"], 1)
        self.assertEqual(bd["premium"]["count"], 2)

    def test_pct_sums_to_100(self):
        bd = self.calc.plan_breakdown()
        total = sum(v["pct_of_total"] for v in bd.values())
        self.assertAlmostEqual(total, 100.0, delta=1.0)

    def test_nrr_above_100(self):
        # Healthy business should have NRR > 100%
        self.assertGreater(self.calc.net_revenue_retention(), 100)

    def test_empty_subscribers(self):
        calc = RevenueCalculator([])
        self.assertEqual(calc.compute_mrr(), 0)
        self.assertEqual(calc.compute_arr(), 0)
        self.assertEqual(calc.compute_arpu(), 0)

    def test_summary_has_required_keys(self):
        s = self.calc.summary()
        for key in ["total_subscribers", "mrr", "arr", "arpu",
                    "avg_ltv", "nrr", "plan_breakdown"]:
            self.assertIn(key, s)


# ─── FORECASTING ENGINE TESTS ─────────────────────────────────
class TestForecastEngine(unittest.TestCase):

    def setUp(self):
        self.subs = make_subscribers()
        self.engine = RevenueForecastEngine(self.subs)

    def test_forecast_returns_correct_months(self):
        f = self.engine.forecast(months=6)
        self.assertEqual(len(f["base"]), 6)
        self.assertEqual(len(f["best"]), 6)
        self.assertEqual(len(f["worst"]), 6)
        self.assertEqual(len(f["labels"]), 6)

    def test_best_always_higher_than_base(self):
        f = self.engine.forecast(months=6)
        for b, best in zip(f["base"], f["best"]):
            self.assertGreater(best, b)

    def test_worst_always_lower_than_base(self):
        f = self.engine.forecast(months=6)
        for b, worst in zip(f["base"], f["worst"]):
            self.assertLess(worst, b)

    def test_forecast_grows_over_time(self):
        f = self.engine.forecast(months=6)
        self.assertGreater(f["base"][-1], f["base"][0])

    def test_forecast_has_plan_breakdown(self):
        f = self.engine.forecast(months=3)
        self.assertIn("plan_forecast", f)
        for plan in ["normal", "medium", "premium"]:
            self.assertIn(plan, f["plan_forecast"])

    def test_specific_month_forecast(self):
        f = self.engine.forecast_specific_month("Jan 2026", "base")
        self.assertIn("base", f)
        self.assertGreater(f["total_projected_mrr"], 0)

    def test_12_month_forecast(self):
        f = self.engine.forecast(months=12)
        self.assertEqual(len(f["labels"]), 12)
        self.assertIn("projected_arr_base", f)


# ─── CHURN PREDICTOR TESTS ────────────────────────────────────
class TestChurnPredictor(unittest.TestCase):

    def setUp(self):
        self.predictor = ChurnPredictor()
        self.subs = make_subscribers()

    def test_score_between_0_and_100(self):
        for sub in self.subs:
            score = self.predictor.score_subscriber(sub)
            self.assertGreaterEqual(score["churn_score"], 0)
            self.assertLessEqual(score["churn_score"], 100)

    def test_normal_higher_score_than_premium(self):
        normal  = Subscriber(1, "N", "n@n.com", "normal",  "Jan 2024")
        premium = Subscriber(2, "P", "p@p.com", "premium", "Jan 2024")
        n_score = self.predictor.score_subscriber(normal)["churn_score"]
        p_score = self.predictor.score_subscriber(premium)["churn_score"]
        self.assertGreater(n_score, p_score)

    def test_score_has_recommendation(self):
        sub = self.subs[0]
        score = self.predictor.score_subscriber(sub)
        self.assertIn("recommendation", score)
        self.assertTrue(len(score["recommendation"]) > 0)

    def test_score_all_returns_sorted(self):
        scores = self.predictor.score_all(self.subs)
        for i in range(len(scores) - 1):
            self.assertGreaterEqual(
                scores[i]["churn_score"],
                scores[i + 1]["churn_score"]
            )

    def test_at_risk_revenue_non_negative(self):
        rev = self.predictor.at_risk_revenue(self.subs)
        self.assertGreaterEqual(rev, 0)

    def test_risk_level_valid_values(self):
        for sub in self.subs:
            score = self.predictor.score_subscriber(sub)
            self.assertIn(score["risk_level"], ["HIGH", "MEDIUM", "LOW"])


# ─── INSIGHT GENERATOR TESTS ──────────────────────────────────
class TestInsightGenerator(unittest.TestCase):

    def setUp(self):
        self.gen = InsightGenerator(make_subscribers())
        self.insights = self.gen.generate_insights()

    def test_health_score_in_range(self):
        self.assertGreaterEqual(self.insights["health_score"], 0)
        self.assertLessEqual(self.insights["health_score"], 100)

    def test_risk_level_valid(self):
        self.assertIn(self.insights["risk_level"], ["LOW", "MEDIUM", "HIGH"])

    def test_has_3_insights(self):
        self.assertEqual(len(self.insights["key_insights"]), 3)

    def test_has_3_recommendations(self):
        self.assertEqual(len(self.insights["recommendations"]), 3)

    def test_summary_non_empty(self):
        self.assertTrue(len(self.insights["executive_summary"]) > 20)

    def test_forecast_has_dollar_sign(self):
        self.assertTrue(self.insights["forecast_12m"].startswith("$"))


# ─── RUN TESTS ────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  CODE RUSHERS — Running Test Suite")
    print("  Language: Python unittest")
    print("=" * 55 + "\n")

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    for cls in [
        TestSubscriber,
        TestRevenueCalculator,
        TestForecastEngine,
        TestChurnPredictor,
        TestInsightGenerator
    ]:
        suite.addTests(loader.loadTestsFromTestCase(cls))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    total = result.testsRun
    passed = total - len(result.failures) - len(result.errors)
    print(f"\n{'='*55}")
    print(f"  Results: {passed}/{total} tests passed")
    if result.wasSuccessful():
        print("  ✅ All tests PASSED")
    else:
        print("  ❌ Some tests FAILED")
    print("=" * 55)
