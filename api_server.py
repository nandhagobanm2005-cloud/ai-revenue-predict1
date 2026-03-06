"""
╔══════════════════════════════════════════════════════════════╗
║   CODE RUSHERS — Flask REST API Backend (Python)            ║
║   Language: Python 3.10+                                    ║
║   Framework: Flask + Flask-CORS                             ║
║   Run: python api_server.py                                 ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
import json
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ml.forecasting_engine import (
    Subscriber, RevenueCalculator,
    RevenueForecastEngine, ChurnPredictor, InsightGenerator
)

app = Flask(__name__)
CORS(app)  # Allow frontend (HTML/JS) to call this API

# ─── IN-MEMORY DATABASE (replace with SQL in production) ──────
subscribers_db: list[dict] = [
    {"id": 1, "name": "Alice Chen",   "email": "alice@techcorp.com",   "plan": "premium", "month": "Jan 2024", "active": True},
    {"id": 2, "name": "Bob Martinez", "email": "bob@startup.io",       "plan": "medium",  "month": "Feb 2024", "active": True},
    {"id": 3, "name": "Carol Singh",  "email": "carol@designco.com",   "plan": "normal",  "month": "Mar 2024", "active": True},
    {"id": 4, "name": "David Park",   "email": "david@analytics.ai",   "plan": "premium", "month": "Mar 2024", "active": True},
    {"id": 5, "name": "Eva Brown",    "email": "eva@freelance.net",    "plan": "normal",  "month": "Apr 2024", "active": True},
    {"id": 6, "name": "Frank Liu",    "email": "frank@enterprise.com", "plan": "medium",  "month": "May 2024", "active": True},
    {"id": 7, "name": "Grace Kim",    "email": "grace@devstudio.com",  "plan": "medium",  "month": "Jun 2024", "active": True},
    {"id": 8, "name": "Henry Ford",   "email": "henry@bigco.com",      "plan": "premium", "month": "Jul 2024", "active": True},
]
next_id = 9


def db_to_subscribers() -> list[Subscriber]:
    """Convert DB records to Subscriber objects"""
    return [
        Subscriber(
            id=r["id"], name=r["name"], email=r["email"],
            plan=r["plan"], join_date=r["month"], active=r["active"]
        )
        for r in subscribers_db
    ]


def success(data: dict, status: int = 200):
    return jsonify({"status": "success", "data": data}), status


def error(message: str, status: int = 400):
    return jsonify({"status": "error", "message": message}), status


# ─── HEALTH CHECK ─────────────────────────────────────────────
@app.route("/api/health", methods=["GET"])
def health():
    return success({
        "service": "Code Rushers API",
        "version": "1.0.0",
        "language": "Python / Flask",
        "timestamp": datetime.now().isoformat()
    })


# ─── SUBSCRIBERS CRUD ─────────────────────────────────────────
@app.route("/api/subscribers", methods=["GET"])
def get_subscribers():
    """GET all subscribers"""
    active_only = request.args.get("active", "true").lower() == "true"
    data = [r for r in subscribers_db if r["active"]] if active_only else subscribers_db

    subs = db_to_subscribers()
    calc = RevenueCalculator(subs)

    return success({
        "subscribers": data,
        "total": len(data),
        "summary": calc.summary()
    })


@app.route("/api/subscribers/<int:sub_id>", methods=["GET"])
def get_subscriber(sub_id: int):
    """GET single subscriber"""
    record = next((r for r in subscribers_db if r["id"] == sub_id), None)
    if not record:
        return error(f"Subscriber {sub_id} not found", 404)

    sub = Subscriber(
        id=record["id"], name=record["name"],
        email=record["email"], plan=record["plan"],
        join_date=record["month"], active=record["active"]
    )

    predictor = ChurnPredictor()
    churn_score = predictor.score_subscriber(sub)

    return success({
        "subscriber": record,
        "mrr": sub.mrr,
        "ltv": sub.ltv,
        "churn_analysis": churn_score
    })


@app.route("/api/subscribers", methods=["POST"])
def add_subscriber():
    """POST — Add new subscriber. AI detects plan type & risk."""
    global next_id
    data = request.get_json()

    # Validate
    required = ["name", "email", "plan"]
    for field in required:
        if not data.get(field):
            return error(f"Missing required field: {field}")

    if data["plan"] not in ["normal", "medium", "premium"]:
        return error("Plan must be: normal, medium, or premium")

    if any(r["email"] == data["email"] for r in subscribers_db):
        return error("Email already exists")

    # Create subscriber
    month = data.get("month", datetime.now().strftime("%b %Y"))
    record = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"],
        "plan": data["plan"],
        "month": month,
        "active": True
    }
    subscribers_db.append(record)
    next_id += 1

    # AI detection
    sub = Subscriber(
        id=record["id"], name=record["name"],
        email=record["email"], plan=record["plan"],
        join_date=record["month"]
    )
    predictor = ChurnPredictor()
    churn_score = predictor.score_subscriber(sub)

    ai_messages = {
        "normal":  f"{sub.name} on Normal ($29/mo) — medium churn risk. Recommend welcome + feature tour.",
        "medium":  f"{sub.name} on Medium ($79/mo) — healthy profile. Upsell to Premium at month 3.",
        "premium": f"{sub.name} on Premium ($199/mo) — VIP assigned. Priority onboarding call."
    }

    return success({
        "subscriber": record,
        "mrr_contribution": sub.mrr,
        "ltv_estimate": sub.ltv,
        "ai_detection": {
            "churn_risk": churn_score["risk_level"],
            "churn_score": churn_score["churn_score"],
            "message": ai_messages[data["plan"]],
            "recommendation": churn_score["recommendation"]
        }
    }, 201)


@app.route("/api/subscribers/<int:sub_id>", methods=["PUT"])
def update_subscriber(sub_id: int):
    """PUT — Update subscriber plan or details"""
    record = next((r for r in subscribers_db if r["id"] == sub_id), None)
    if not record:
        return error(f"Subscriber {sub_id} not found", 404)

    data = request.get_json()
    allowed = ["name", "email", "plan", "active"]
    for key in allowed:
        if key in data:
            record[key] = data[key]

    return success({"subscriber": record, "updated": True})


@app.route("/api/subscribers/<int:sub_id>", methods=["DELETE"])
def delete_subscriber(sub_id: int):
    """DELETE — Remove subscriber"""
    global subscribers_db
    original_len = len(subscribers_db)
    subscribers_db = [r for r in subscribers_db if r["id"] != sub_id]

    if len(subscribers_db) == original_len:
        return error(f"Subscriber {sub_id} not found", 404)

    return success({"deleted_id": sub_id, "message": "Subscriber removed"})


# ─── REVENUE DASHBOARD ────────────────────────────────────────
@app.route("/api/revenue/summary", methods=["GET"])
def revenue_summary():
    """GET revenue KPIs and plan breakdown"""
    subs = db_to_subscribers()
    calc = RevenueCalculator(subs)
    return success(calc.summary())


@app.route("/api/revenue/kpis", methods=["GET"])
def revenue_kpis():
    """GET key performance indicators"""
    subs = db_to_subscribers()
    calc = RevenueCalculator(subs)
    mrr = calc.compute_mrr()
    total = len([s for s in subs if s.active])

    return success({
        "mrr": mrr,
        "arr": mrr * 12,
        "arpu": round(mrr / total, 2) if total > 0 else 0,
        "total_subscribers": total,
        "avg_ltv": round(calc.compute_avg_ltv(), 2),
        "nrr": calc.net_revenue_retention(),
        "churn_risk_summary": calc.churn_risk_summary()
    })


# ─── FORECASTING ──────────────────────────────────────────────
@app.route("/api/forecast", methods=["GET"])
def get_forecast():
    """
    GET /api/forecast?months=12&scenario=base
    Forecast revenue for N months ahead
    """
    months = int(request.args.get("months", 12))
    scenario = request.args.get("scenario", "base")

    if months < 1 or months > 60:
        return error("months must be between 1 and 60")
    if scenario not in ["base", "best", "worst"]:
        return error("scenario must be: base, best, or worst")

    subs = db_to_subscribers()
    engine = RevenueForecastEngine(subs)
    forecast = engine.forecast(months=months, scenario=scenario)
    return success(forecast)


@app.route("/api/forecast/month", methods=["POST"])
def forecast_specific_month():
    """
    POST /api/forecast/month
    Body: { "target_month": "Mar 2025", "scenario": "base" }
    """
    data = request.get_json()
    target_month = data.get("target_month", "")
    scenario = data.get("scenario", "base")

    if not target_month:
        return error("target_month is required (e.g. 'Mar 2025')")

    subs = db_to_subscribers()
    engine = RevenueForecastEngine(subs)
    result = engine.forecast_specific_month(target_month, scenario)
    return success(result)


@app.route("/api/forecast/plans", methods=["GET"])
def forecast_by_plan():
    """GET per-plan revenue forecast"""
    months = int(request.args.get("months", 6))
    subs = db_to_subscribers()
    engine = RevenueForecastEngine(subs)
    forecast = engine.forecast(months=months)
    return success({
        "months": months,
        "plan_forecast": forecast["plan_forecast"],
        "total_projected_mrr": forecast["total_projected_mrr"]
    })


# ─── CHURN ANALYSIS ───────────────────────────────────────────
@app.route("/api/churn/scores", methods=["GET"])
def churn_scores():
    """GET churn risk scores for all subscribers"""
    subs = db_to_subscribers()
    predictor = ChurnPredictor()
    scores = predictor.score_all(subs)
    at_risk_rev = predictor.at_risk_revenue(subs)

    high_risk = [s for s in scores if s["risk_level"] == "HIGH"]
    medium_risk = [s for s in scores if s["risk_level"] == "MEDIUM"]
    low_risk = [s for s in scores if s["risk_level"] == "LOW"]

    return success({
        "scores": scores,
        "summary": {
            "high_risk_count": len(high_risk),
            "medium_risk_count": len(medium_risk),
            "low_risk_count": len(low_risk),
            "at_risk_revenue": at_risk_rev
        }
    })


@app.route("/api/churn/scores/<int:sub_id>", methods=["GET"])
def churn_score_single(sub_id: int):
    """GET churn score for one subscriber"""
    record = next((r for r in subscribers_db if r["id"] == sub_id), None)
    if not record:
        return error(f"Subscriber {sub_id} not found", 404)

    sub = Subscriber(
        id=record["id"], name=record["name"],
        email=record["email"], plan=record["plan"],
        join_date=record["month"]
    )
    predictor = ChurnPredictor()
    return success(predictor.score_subscriber(sub))


# ─── AI INSIGHTS ──────────────────────────────────────────────
@app.route("/api/insights", methods=["GET"])
def get_insights():
    """GET AI-generated revenue insights and recommendations"""
    subs = db_to_subscribers()
    gen = InsightGenerator(subs)
    insights = gen.generate_insights()
    return success(insights)


# ─── PLANS INFO ───────────────────────────────────────────────
@app.route("/api/plans", methods=["GET"])
def get_plans():
    """GET plan definitions and live stats"""
    subs = db_to_subscribers()
    calc = RevenueCalculator(subs)
    breakdown = calc.plan_breakdown()

    plans = {
        "normal": {
            "name": "Normal",
            "price": 29,
            "description": "Basic access · Core features",
            "ltv": 348,
            "churn_rate": "5.5%",
            "risk": "MEDIUM",
            "icon": "⭐",
            **breakdown.get("normal", {})
        },
        "medium": {
            "name": "Medium",
            "price": 79,
            "description": "Pro access · Advanced features",
            "ltv": 948,
            "churn_rate": "2.5%",
            "risk": "LOW",
            "icon": "🚀",
            **breakdown.get("medium", {})
        },
        "premium": {
            "name": "Premium",
            "price": 199,
            "description": "Full access · Priority support",
            "ltv": 2388,
            "churn_rate": "1.0%",
            "risk": "VERY LOW",
            "icon": "👑",
            **breakdown.get("premium", {})
        }
    }
    return success({"plans": plans})


# ─── START SERVER ─────────────────────────────────────────────
if __name__ == "__main__":
    print("╔══════════════════════════════════════════╗")
    print("║  Code Rushers — API Server Starting     ║")
    print("║  Language  : Python / Flask             ║")
    print("║  Endpoint  : http://localhost:5000/api  ║")
    print("╚══════════════════════════════════════════╝")
    app.run(host="0.0.0.0", port=5000, debug=True)
