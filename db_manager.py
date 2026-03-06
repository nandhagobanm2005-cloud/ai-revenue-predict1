"""
╔══════════════════════════════════════════════════════════════╗
║   CODE RUSHERS — Database Manager (Python + SQLite)         ║
║   Language: Python 3.10+                                    ║
║   DB: SQLite (dev) / PostgreSQL (production)                ║
╚══════════════════════════════════════════════════════════════╝
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional, Any
from contextlib import contextmanager

DB_PATH = os.path.join(os.path.dirname(__file__), "coderushers.db")


# ─── DATABASE CONNECTION ──────────────────────────────────────
@contextmanager
def get_connection():
    """Context manager for SQLite connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row   # Returns dict-like rows
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# ─── INITIALISE SCHEMA ────────────────────────────────────────
def init_db():
    """Create all tables and seed data"""
    with get_connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS plans (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                name          TEXT NOT NULL UNIQUE,
                display_name  TEXT NOT NULL,
                price_monthly REAL NOT NULL,
                price_annual  REAL,
                description   TEXT,
                churn_rate    REAL DEFAULT 0.030,
                ltv_months    INTEGER DEFAULT 12,
                icon          TEXT,
                active        INTEGER DEFAULT 1,
                created_at    TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS subscribers (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                email       TEXT NOT NULL UNIQUE,
                plan_name   TEXT NOT NULL,
                join_date   TEXT NOT NULL DEFAULT CURRENT_DATE,
                status      TEXT DEFAULT 'active',
                churn_date  TEXT,
                notes       TEXT,
                created_at  TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at  TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (plan_name) REFERENCES plans(name)
            );

            CREATE TABLE IF NOT EXISTS revenue_snapshots (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_date TEXT DEFAULT CURRENT_DATE,
                total_mrr     REAL NOT NULL,
                total_arr     REAL NOT NULL,
                total_subs    INTEGER NOT NULL,
                normal_subs   INTEGER DEFAULT 0,
                medium_subs   INTEGER DEFAULT 0,
                premium_subs  INTEGER DEFAULT 0,
                arpu          REAL DEFAULT 0,
                created_at    TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS churn_scores (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                subscriber_id INTEGER NOT NULL,
                scored_at     TEXT DEFAULT CURRENT_TIMESTAMP,
                churn_score   INTEGER NOT NULL,
                risk_level    TEXT NOT NULL,
                recommendation TEXT,
                months_active  INTEGER,
                FOREIGN KEY (subscriber_id) REFERENCES subscribers(id)
            );

            CREATE TABLE IF NOT EXISTS ai_insights (
                id                INTEGER PRIMARY KEY AUTOINCREMENT,
                generated_at      TEXT DEFAULT CURRENT_TIMESTAMP,
                health_score      INTEGER,
                risk_level        TEXT,
                executive_summary TEXT,
                forecast_12m      TEXT,
                churn_prediction  TEXT,
                growth_rate       TEXT
            );
        """)

        # Seed plans
        conn.executemany("""
            INSERT OR IGNORE INTO plans
                (name, display_name, price_monthly, price_annual,
                 description, churn_rate, ltv_months, icon)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            ("normal",  "Normal",  29.0,  290.0,  "Basic access, core features",   0.055, 12, "⭐"),
            ("medium",  "Medium",  79.0,  790.0,  "Pro access, advanced features",  0.025, 24, "🚀"),
            ("premium", "Premium", 199.0, 1990.0, "Full access, priority support",  0.010, 36, "👑"),
        ])

        # Seed subscribers
        conn.executemany("""
            INSERT OR IGNORE INTO subscribers (name, email, plan_name, join_date)
            VALUES (?, ?, ?, ?)
        """, [
            ("Alice Chen",   "alice@techcorp.com",   "premium", "2024-01-01"),
            ("Bob Martinez", "bob@startup.io",       "medium",  "2024-02-01"),
            ("Carol Singh",  "carol@designco.com",   "normal",  "2024-03-01"),
            ("David Park",   "david@analytics.ai",   "premium", "2024-03-01"),
            ("Eva Brown",    "eva@freelance.net",     "normal",  "2024-04-01"),
            ("Frank Liu",    "frank@enterprise.com", "medium",  "2024-05-01"),
            ("Grace Kim",    "grace@devstudio.com",  "medium",  "2024-06-01"),
            ("Henry Ford",   "henry@bigco.com",       "premium", "2024-07-01"),
        ])

    print(f"✅ Database initialised at: {DB_PATH}")


# ─── SUBSCRIBER QUERIES ───────────────────────────────────────
class SubscriberDB:

    @staticmethod
    def get_all(active_only: bool = True) -> List[Dict]:
        with get_connection() as conn:
            query = "SELECT * FROM subscribers"
            if active_only:
                query += " WHERE status = 'active'"
            query += " ORDER BY created_at DESC"
            rows = conn.execute(query).fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def get_by_id(sub_id: int) -> Optional[Dict]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM subscribers WHERE id = ?", (sub_id,)
            ).fetchone()
            return dict(row) if row else None

    @staticmethod
    def get_by_email(email: str) -> Optional[Dict]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM subscribers WHERE email = ?", (email,)
            ).fetchone()
            return dict(row) if row else None

    @staticmethod
    def create(name: str, email: str, plan: str,
               join_date: Optional[str] = None) -> Dict:
        if not join_date:
            join_date = datetime.now().strftime("%Y-%m-%d")

        with get_connection() as conn:
            cursor = conn.execute("""
                INSERT INTO subscribers (name, email, plan_name, join_date)
                VALUES (?, ?, ?, ?)
            """, (name, email, plan, join_date))

            sub_id = cursor.lastrowid
            row = conn.execute(
                "SELECT * FROM subscribers WHERE id = ?", (sub_id,)
            ).fetchone()
            return dict(row)

    @staticmethod
    def update(sub_id: int, **kwargs) -> Optional[Dict]:
        allowed = {"name", "email", "plan_name", "status", "notes"}
        updates = {k: v for k, v in kwargs.items() if k in allowed}
        if not updates:
            return None

        updates["updated_at"] = datetime.now().isoformat()
        set_clause = ", ".join(f"{k} = ?" for k in updates)
        values = list(updates.values()) + [sub_id]

        with get_connection() as conn:
            conn.execute(
                f"UPDATE subscribers SET {set_clause} WHERE id = ?", values
            )
            row = conn.execute(
                "SELECT * FROM subscribers WHERE id = ?", (sub_id,)
            ).fetchone()
            return dict(row) if row else None

    @staticmethod
    def delete(sub_id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM subscribers WHERE id = ?", (sub_id,)
            )
            return cursor.rowcount > 0

    @staticmethod
    def get_by_plan(plan: str) -> List[Dict]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM subscribers WHERE plan_name = ? AND status = 'active'",
                (plan,)
            ).fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def count_by_plan() -> Dict[str, int]:
        with get_connection() as conn:
            rows = conn.execute("""
                SELECT plan_name, COUNT(*) as count
                FROM subscribers WHERE status = 'active'
                GROUP BY plan_name
            """).fetchall()
            result = {"normal": 0, "medium": 0, "premium": 0}
            for row in rows:
                result[row["plan_name"]] = row["count"]
            return result


# ─── REVENUE QUERIES ──────────────────────────────────────────
class RevenueDB:

    PRICES = {"normal": 29, "medium": 79, "premium": 199}

    @classmethod
    def get_current_mrr(cls) -> float:
        counts = SubscriberDB.count_by_plan()
        return sum(counts[p] * cls.PRICES[p] for p in cls.PRICES)

    @classmethod
    def get_plan_breakdown(cls) -> Dict:
        counts = SubscriberDB.count_by_plan()
        total_mrr = cls.get_current_mrr() or 1
        result = {}
        for plan, price in cls.PRICES.items():
            rev = counts[plan] * price
            result[plan] = {
                "count": counts[plan],
                "mrr": rev,
                "pct": round((rev / total_mrr) * 100, 1)
            }
        return result

    @classmethod
    def save_snapshot(cls) -> Dict:
        counts = SubscriberDB.count_by_plan()
        total_subs = sum(counts.values())
        mrr = cls.get_current_mrr()
        arpu = mrr / total_subs if total_subs > 0 else 0

        with get_connection() as conn:
            cursor = conn.execute("""
                INSERT INTO revenue_snapshots
                    (total_mrr, total_arr, total_subs,
                     normal_subs, medium_subs, premium_subs, arpu)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (mrr, mrr * 12, total_subs,
                  counts["normal"], counts["medium"], counts["premium"],
                  round(arpu, 2)))

            row = conn.execute(
                "SELECT * FROM revenue_snapshots WHERE id = ?",
                (cursor.lastrowid,)
            ).fetchone()
            return dict(row)

    @classmethod
    def get_snapshots(cls, limit: int = 12) -> List[Dict]:
        with get_connection() as conn:
            rows = conn.execute("""
                SELECT * FROM revenue_snapshots
                ORDER BY snapshot_date DESC LIMIT ?
            """, (limit,)).fetchall()
            return [dict(r) for r in rows]


# ─── CHURN SCORE DB ───────────────────────────────────────────
class ChurnScoreDB:

    @staticmethod
    def save_score(subscriber_id: int, score: int, risk: str,
                   recommendation: str, months_active: int) -> Dict:
        with get_connection() as conn:
            cursor = conn.execute("""
                INSERT INTO churn_scores
                    (subscriber_id, churn_score, risk_level,
                     recommendation, months_active)
                VALUES (?, ?, ?, ?, ?)
            """, (subscriber_id, score, risk, recommendation, months_active))

            row = conn.execute(
                "SELECT * FROM churn_scores WHERE id = ?",
                (cursor.lastrowid,)
            ).fetchone()
            return dict(row)

    @staticmethod
    def get_latest_scores() -> List[Dict]:
        with get_connection() as conn:
            rows = conn.execute("""
                SELECT cs.*, s.name, s.email, s.plan_name
                FROM churn_scores cs
                JOIN subscribers s ON cs.subscriber_id = s.id
                WHERE cs.scored_at = (
                    SELECT MAX(scored_at)
                    FROM churn_scores
                    WHERE subscriber_id = cs.subscriber_id
                )
                ORDER BY cs.churn_score DESC
            """).fetchall()
            return [dict(r) for r in rows]


# ─── MAIN: DEMO ───────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  CODE RUSHERS — Database Manager")
    print("  Language: Python + SQLite")
    print("=" * 55)

    # Initialise
    init_db()

    # Show subscribers
    subs = SubscriberDB.get_all()
    print(f"\n👥 Subscribers ({len(subs)} active):")
    for s in subs:
        print(f"  [{s['id']}] {s['name']:<15} | {s['plan_name']:<8} | {s['email']}")

    # Revenue breakdown
    breakdown = RevenueDB.get_plan_breakdown()
    mrr = RevenueDB.get_current_mrr()
    print(f"\n💰 Revenue Breakdown (MRR: ${mrr:,}):")
    for plan, data in breakdown.items():
        print(f"  {plan.upper():<10} | {data['count']} users | "
              f"${data['mrr']:>6}/mo | {data['pct']}%")

    # Save snapshot
    snapshot = RevenueDB.save_snapshot()
    print(f"\n📸 Snapshot saved: ${snapshot['total_mrr']:,}/mo MRR")
    print("✅ Database ready")
