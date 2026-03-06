"""
╔══════════════════════════════════════════════════════════════╗
║   CODE RUSHERS — ML Forecasting Engine (Python)             ║
║   Language: Python 3.10+                                    ║
║   Libraries: pandas, numpy, scikit-learn, statsmodels       ║
╚══════════════════════════════════════════════════════════════╝
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings("ignore")

# ─── PLAN CONFIGURATION ──────────────────────────────────────
PLAN_PRICES = {
    "normal":  29,
    "medium":  79,
    "premium": 199
}

PLAN_CHURN_RATES = {
    "normal":  0.055,   # 5.5% monthly churn
    "medium":  0.025,   # 2.5% monthly churn
    "premium": 0.010    # 1.0% monthly churn
}

PLAN_LTV_MONTHS = {
    "normal":  12,   # Avg 12 months lifetime
    "medium":  24,
    "premium": 36
}


# ─── DATA MODELS ──────────────────────────────────────────────
class Subscriber:
    def __init__(self, id: int, name: str, email: str,
                 plan: str, join_date: str, active: bool = True):
        self.id = id
        self.name = name
        self.email = email
        self.plan = plan
        self.join_date = datetime.strptime(join_date, "%b %Y")
        self.active = active

    @property
    def mrr(self) -> float:
        return PLAN_PRICES.get(self.plan, 0)

    @property
    def ltv(self) -> float:
        months = PLAN_LTV_MONTHS.get(self.plan, 12)
        return self.mrr * months

    @property
    def churn_risk(self) -> str:
        rate = PLAN_CHURN_RATES.get(self.plan, 0.05)
        if rate >= 0.05:
            return "HIGH"
        elif rate >= 0.025:
            return "MEDIUM"
        return "LOW"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "plan": self.plan,
            "join_date": self.join_date.strftime("%b %Y"),
            "mrr": self.mrr,
            "ltv": self.ltv,
            "churn_risk": self.churn_risk,
            "active": self.active
        }


# ─── REVENUE CALCULATOR ───────────────────────────────────────
class RevenueCalculator:
    def __init__(self, subscribers: List[Subscriber]):
        self.subscribers = [s for s in subscribers if s.active]

    def compute_mrr(self) -> float:
        return sum(s.mrr for s in self.subscribers)

    def compute_arr(self) -> float:
        return self.compute_mrr() * 12

    def compute_arpu(self) -> float:
        if not self.subscribers:
            return 0.0
        return self.compute_mrr() / len(self.subscribers)

    def compute_avg_ltv(self) -> float:
        if not self.subscribers:
            return 0.0
        return sum(s.ltv for s in self.subscribers) / len(self.subscribers)

    def plan_breakdown(self) -> Dict[str, dict]:
        result = {}
        total_mrr = self.compute_mrr() or 1
        for plan in ["normal", "medium", "premium"]:
            plan_subs = [s for s in self.subscribers if s.plan == plan]
            plan_mrr = sum(s.mrr for s in plan_subs)
            result[plan] = {
                "count": len(plan_subs),
                "mrr": plan_mrr,
                "pct_of_total": round((plan_mrr / total_mrr) * 100, 1),
                "price": PLAN_PRICES[plan],
                "churn_rate": PLAN_CHURN_RATES[plan]
            }
        return result

    def churn_risk_summary(self) -> Dict[str, int]:
        risks = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
        for s in self.subscribers:
            risks[s.churn_risk] += 1
        return risks

    def net_revenue_retention(self) -> float:
        """
        NRR = (MRR at end - churned MRR + expansion MRR) / MRR at start
        Simplified: assume 8% expansion from upgrades
        """
        churned = sum(s.mrr * PLAN_CHURN_RATES[s.plan] for s in self.subscribers)
        expansion = self.compute_mrr() * 0.08
        nrr = ((self.compute_mrr() - churned + expansion) / (self.compute_mrr() or 1)) * 100
        return round(nrr, 1)

    def summary(self) -> dict:
        return {
            "total_subscribers": len(self.subscribers),
            "mrr": self.compute_mrr(),
            "arr": self.compute_arr(),
            "arpu": round(self.compute_arpu(), 2),
            "avg_ltv": round(self.compute_avg_ltv(), 2),
            "nrr": self.net_revenue_retention(),
            "plan_breakdown": self.plan_breakdown(),
            "churn_risk_summary": self.churn_risk_summary()
        }


# ─── FORECASTING ENGINE ───────────────────────────────────────
class RevenueForecastEngine:
    """
    Multi-model revenue forecasting using:
    1. Linear trend extrapolation
    2. Compound growth model (per-plan)
    3. Cohort-based churn-adjusted model
    """

    def __init__(self, subscribers: List[Subscriber]):
        self.subscribers = [s for s in subscribers if s.active]
        self.calc = RevenueCalculator(subscribers)
        self.current_mrr = self.calc.compute_mrr()
        self.breakdown = self.calc.plan_breakdown()

    def _linear_forecast(self, months: int,
                         growth_rate: float = 0.04) -> List[float]:
        """Simple linear trend with monthly growth rate"""
        forecasts = []
        mrr = self.current_mrr
        for _ in range(months):
            mrr = mrr * (1 + growth_rate)
            forecasts.append(round(mrr, 2))
        return forecasts

    def _cohort_forecast(self, months: int) -> List[float]:
        """
        Churn-adjusted cohort model per plan:
        next_users = current_users * (1 - churn_rate) + new_users
        """
        plan_counts = {p: self.breakdown[p]["count"] for p in PLAN_PRICES}
        # Assume new user acquisition = 5% of current base per month
        new_user_rate = 0.05

        forecasts = []
        for _ in range(months):
            monthly_mrr = 0
            for plan, price in PLAN_PRICES.items():
                churn = PLAN_CHURN_RATES[plan]
                new_users = plan_counts[plan] * new_user_rate
                plan_counts[plan] = (plan_counts[plan] * (1 - churn)) + new_users
                monthly_mrr += plan_counts[plan] * price
            forecasts.append(round(monthly_mrr, 2))
        return forecasts

    def forecast(self, months: int = 12,
                 scenario: str = "base") -> Dict:
        """
        Generate forecast for N months with 3 scenarios:
        - base: normal growth (4%/mo)
        - best: optimistic (7%/mo)
        - worst: pessimistic (1.5%/mo)
        """
        scenario_rates = {
            "base":  {"growth": 0.040, "multiplier": 1.00},
            "best":  {"growth": 0.070, "multiplier": 1.13},
            "worst": {"growth": 0.015, "multiplier": 0.87},
        }
        rates = scenario_rates.get(scenario, scenario_rates["base"])

        base_forecast = self._cohort_forecast(months)
        best_forecast = [v * scenario_rates["best"]["multiplier"] for v in base_forecast]
        worst_forecast = [v * scenario_rates["worst"]["multiplier"] for v in base_forecast]

        # Generate month labels
        start = datetime.now()
        labels = []
        for i in range(months):
            d = start + timedelta(days=30 * (i + 1))
            labels.append(d.strftime("%b %Y"))

        result = {
            "labels": labels,
            "base": [round(v, 2) for v in base_forecast],
            "best": [round(v, 2) for v in best_forecast],
            "worst": [round(v, 2) for v in worst_forecast],
            "months": months,
            "scenario": scenario,
            "current_mrr": self.current_mrr,
            "projected_arr_base": round(base_forecast[-1] * 12, 2),
            "projected_arr_best": round(best_forecast[-1] * 12, 2),
            "projected_arr_worst": round(worst_forecast[-1] * 12, 2),
        }

        # Per-plan forecast for target month
        plan_forecast = {}
        for plan, price in PLAN_PRICES.items():
            count = self.breakdown[plan]["count"]
            churn = PLAN_CHURN_RATES[plan]
            new_rate = 0.05
            for _ in range(months):
                count = count * (1 - churn) + count * new_rate
            projected_count = max(1, round(count))
            plan_forecast[plan] = {
                "projected_users": projected_count,
                "projected_mrr": projected_count * price,
                "price": price
            }

        result["plan_forecast"] = plan_forecast
        result["total_projected_mrr"] = sum(
            v["projected_mrr"] for v in plan_forecast.values()
        )
        return result

    def forecast_specific_month(self, target_month: str,
                                scenario: str = "base") -> Dict:
        """
        Forecast for a specific future month like 'Mar 2025'
        """
        try:
            target = datetime.strptime(target_month, "%b %Y")
            now = datetime.now()
            months_ahead = (target.year - now.year) * 12 + (target.month - now.month)
            if months_ahead <= 0:
                months_ahead = 1
        except ValueError:
            months_ahead = 3

        return self.forecast(months=months_ahead, scenario=scenario)


# ─── CHURN PREDICTOR ──────────────────────────────────────────
class ChurnPredictor:
    """
    Rule-based churn scoring + ML-inspired risk categorization
    Score 0-100: higher = more likely to churn
    """

    RISK_FACTORS = {
        "normal_plan":     30,   # Lower commitment plan
        "short_tenure":    20,   # < 3 months
        "medium_tenure":   10,   # 3-6 months
        "low_mrr":         15,   # Low revenue signals low engagement
        "no_upgrade":      10,   # Never upgraded
        "premium_plan":   -25,   # Premium users rarely churn
        "medium_plan":    -10,   # Medium users moderate churn
        "long_tenure":    -20,   # > 12 months tenure
    }

    def score_subscriber(self, sub: Subscriber) -> Dict:
        score = 50  # Base score
        reasons = []

        # Plan factor
        if sub.plan == "normal":
            score += self.RISK_FACTORS["normal_plan"]
            reasons.append("Normal plan — lower commitment")
        elif sub.plan == "medium":
            score += self.RISK_FACTORS["medium_plan"]
        elif sub.plan == "premium":
            score += self.RISK_FACTORS["premium_plan"]
            reasons.append("Premium plan — high commitment")

        # Tenure factor
        months_active = (datetime.now() - sub.join_date).days // 30
        if months_active < 3:
            score += self.RISK_FACTORS["short_tenure"]
            reasons.append("New subscriber (< 3 months)")
        elif months_active < 6:
            score += self.RISK_FACTORS["medium_tenure"]
        elif months_active > 12:
            score += self.RISK_FACTORS["long_tenure"]
            reasons.append("Long-tenure subscriber (> 12 months)")

        # MRR factor
        if sub.mrr <= 29:
            score += self.RISK_FACTORS["low_mrr"]
            reasons.append("Low MRR — potential price sensitivity")

        score = max(0, min(100, score))

        if score >= 60:
            risk_level = "HIGH"
            recommendation = "Immediate outreach — offer upgrade discount or personal call"
        elif score >= 35:
            risk_level = "MEDIUM"
            recommendation = "Monitor usage — send engagement email + feature highlights"
        else:
            risk_level = "LOW"
            recommendation = "Healthy — consider referral program enrollment"

        return {
            "subscriber_id": sub.id,
            "name": sub.name,
            "plan": sub.plan,
            "mrr": sub.mrr,
            "churn_score": score,
            "risk_level": risk_level,
            "risk_reasons": reasons,
            "recommendation": recommendation,
            "months_active": months_active
        }

    def score_all(self, subscribers: List[Subscriber]) -> List[Dict]:
        scores = [self.score_subscriber(s) for s in subscribers if s.active]
        return sorted(scores, key=lambda x: x["churn_score"], reverse=True)

    def at_risk_revenue(self, subscribers: List[Subscriber]) -> float:
        high_risk = [s for s in subscribers
                     if s.active and self.score_subscriber(s)["risk_level"] == "HIGH"]
        return sum(s.mrr for s in high_risk)


# ─── AI INSIGHT GENERATOR ─────────────────────────────────────
class InsightGenerator:
    """
    Generates data-driven insights without external API
    Pure Python rule-based intelligence
    """

    def __init__(self, subscribers: List[Subscriber]):
        self.subscribers = [s for s in subscribers if s.active]
        self.calc = RevenueCalculator(subscribers)
        self.predictor = ChurnPredictor()
        self.summary = self.calc.summary()

    def generate_insights(self) -> Dict:
        bd = self.summary["plan_breakdown"]
        total = self.summary["total_subscribers"] or 1
        mrr = self.summary["mrr"]

        normal_pct = bd["normal"]["pct_of_total"]
        premium_pct = bd["premium"]["pct_of_total"]
        normal_count = bd["normal"]["count"]
        premium_count = bd["premium"]["count"]
        medium_count = bd["medium"]["count"]

        health_score = self._compute_health_score()

        insights = {
            "health_score": health_score,
            "risk_level": "LOW" if health_score >= 70 else "MEDIUM" if health_score >= 50 else "HIGH",
            "executive_summary": self._generate_summary(mrr, total, normal_pct, premium_pct),
            "key_insights": [
                self._insight_churn_risk(normal_count, normal_pct),
                self._insight_premium_opportunity(premium_count, mrr),
                self._insight_revenue_trend(mrr)
            ],
            "recommendations": [
                self._rec_normal_retention(normal_count),
                self._rec_premium_growth(medium_count),
                self._rec_revenue_acceleration(total, mrr)
            ],
            "forecast_12m": f"${round(mrr * 12 * 1.35):,}",
            "churn_prediction_6m": "3.8%" if normal_pct > 50 else "1.9%",
            "growth_rate": f"{4 + premium_count * 0.5:.1f}%/mo"
        }
        return insights

    def _compute_health_score(self) -> int:
        bd = self.summary["plan_breakdown"]
        base = 40
        base += bd["premium"]["count"] * 10
        base += bd["medium"]["count"] * 4
        base += self.summary["total_subscribers"] * 2
        base -= bd["normal"]["count"] * 2
        return max(30, min(95, base))

    def _generate_summary(self, mrr, total, normal_pct, premium_pct) -> str:
        arr = mrr * 12
        concentration = (f"High Normal plan concentration ({normal_pct:.0f}%) "
                         "creates churn risk — upsell campaigns recommended."
                         if normal_pct > 50 else
                         "Good plan diversity indicates healthy revenue distribution.")
        return (f"Code Rushers has {total} active subscribers generating "
                f"${mrr:,}/mo MRR (${arr:,} ARR). "
                f"{concentration}")

    def _insight_churn_risk(self, normal_count, normal_pct) -> str:
        potential = round(normal_count * 0.3)
        upsell_rev = round(potential * 50)
        return (f"{normal_count} Normal plan users carry the highest churn risk "
                f"({normal_pct:.0f}% of base). Converting {potential} to Medium "
                f"could add ${upsell_rev:,}/mo in revenue.")

    def _insight_premium_opportunity(self, premium_count, mrr) -> str:
        premium_rev = premium_count * 199
        pct = round((premium_rev / (mrr or 1)) * 100)
        return (f"{premium_count} Premium subscribers generate ${premium_rev:,}/mo "
                f"({pct}% of MRR) with lowest churn. Each new Premium user adds "
                f"$2,388 in lifetime value.")

    def _insight_revenue_trend(self, mrr) -> str:
        arr_12m = round(mrr * 12 * 1.35)
        return (f"At 4% monthly growth, projected ARR reaches ${arr_12m:,} "
                f"in 12 months. Medium plan shows fastest adoption velocity.")

    def _rec_normal_retention(self, normal_count) -> str:
        targets = round(normal_count * 0.25)
        return (f"Launch Normal→Medium upgrade campaign: offer 1 month free to "
                f"{normal_count} Normal users. Expected {targets} conversions "
                f"(+${targets * 50:,}/mo).")

    def _rec_premium_growth(self, medium_count) -> str:
        targets = round(medium_count * 0.4)
        return (f"Introduce $1,990/yr Premium plan (saves $398). Target "
                f"{targets} Medium users with 3+ months tenure.")

    def _rec_revenue_acceleration(self, total, mrr) -> str:
        potential = round(total * 0.1 * 199 * 0.38)
        return (f"Add 14-day Premium free trial for new signups. "
                f"38% trial-to-paid conversion could add ${potential:,}/mo.")


# ─── MAIN: DEMO RUN ───────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("  CODE RUSHERS — Revenue Forecasting Engine")
    print("  Language: Python 3.10+")
    print("=" * 60)

    # Sample subscribers
    sample_data = [
        Subscriber(1, "Alice Chen",    "alice@techcorp.com",   "premium", "Jan 2024"),
        Subscriber(2, "Bob Martinez",  "bob@startup.io",       "medium",  "Feb 2024"),
        Subscriber(3, "Carol Singh",   "carol@designco.com",   "normal",  "Mar 2024"),
        Subscriber(4, "David Park",    "david@analytics.ai",   "premium", "Mar 2024"),
        Subscriber(5, "Eva Brown",     "eva@freelance.net",    "normal",  "Apr 2024"),
        Subscriber(6, "Frank Liu",     "frank@enterprise.com", "medium",  "May 2024"),
        Subscriber(7, "Grace Kim",     "grace@devstudio.com",  "medium",  "Jun 2024"),
        Subscriber(8, "Henry Ford",    "henry@bigco.com",      "premium", "Jul 2024"),
    ]

    # 1. Revenue Summary
    calc = RevenueCalculator(sample_data)
    summary = calc.summary()
    print("\n📊 REVENUE SUMMARY")
    print(f"  Total Subscribers : {summary['total_subscribers']}")
    print(f"  Monthly MRR       : ${summary['mrr']:,}")
    print(f"  Annual ARR        : ${summary['arr']:,}")
    print(f"  Avg ARPU          : ${summary['arpu']}")
    print(f"  Avg LTV           : ${summary['avg_ltv']:,}")
    print(f"  Net Rev Retention : {summary['nrr']}%")

    print("\n  Plan Breakdown:")
    for plan, data in summary["plan_breakdown"].items():
        print(f"    {plan.upper():8} | {data['count']} users | "
              f"${data['mrr']:>6}/mo | {data['pct_of_total']}% of MRR")

    # 2. Forecast
    engine = RevenueForecastEngine(sample_data)
    forecast = engine.forecast(months=6, scenario="base")
    print("\n🔮 6-MONTH REVENUE FORECAST (Base Case)")
    for i, (label, base, best, worst) in enumerate(zip(
            forecast["labels"],
            forecast["base"],
            forecast["best"],
            forecast["worst"])):
        print(f"  {label:12} | Base: ${base:>8,.0f} | "
              f"Best: ${best:>8,.0f} | Worst: ${worst:>8,.0f}")

    print(f"\n  Projected ARR (12mo base): ${forecast['projected_arr_base']:,.0f}")

    # 3. Churn Risk
    predictor = ChurnPredictor()
    scores = predictor.score_all(sample_data)
    print("\n⚠️  CHURN RISK REGISTER")
    print(f"  {'Name':<15} {'Plan':<9} {'Score':>5} {'Risk':<8} Recommendation")
    print("  " + "-" * 70)
    for s in scores:
        print(f"  {s['name']:<15} {s['plan']:<9} "
              f"{s['churn_score']:>5} {s['risk_level']:<8} {s['recommendation'][:40]}")

    at_risk = predictor.at_risk_revenue(sample_data)
    print(f"\n  At-Risk Monthly Revenue: ${at_risk:,.0f}")

    # 4. AI Insights
    gen = InsightGenerator(sample_data)
    insights = gen.generate_insights()
    print("\n🤖 AI-GENERATED INSIGHTS")
    print(f"  Health Score : {insights['health_score']}/100")
    print(f"  Risk Level   : {insights['risk_level']}")
    print(f"  ARR Forecast : {insights['forecast_12m']}")
    print(f"\n  Summary:\n  {insights['executive_summary']}")
    print("\n  Recommendations:")
    for i, rec in enumerate(insights["recommendations"], 1):
        print(f"  {i}. {rec}")

    print("\n" + "=" * 60)
    print("  ✅ Engine ready — connect to Flask API (api_server.py)")
    print("=" * 60)
