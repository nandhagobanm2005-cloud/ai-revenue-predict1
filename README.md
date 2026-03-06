# ⚡ Code Rushers — AI Revenue Forecasting System
## Complete Multi-Language Technical Guide

---

## 🗂️ PROJECT STRUCTURE

```
coderushers/
│
├── frontend/
│   └── index.html          ← HTML + CSS + JavaScript (browser UI)
│
├── backend/
│   └── api_server.py       ← Python Flask REST API
│
├── ml/
│   └── forecasting_engine.py ← Python ML engine (forecasting + churn)
│
├── database/
│   ├── schema.sql          ← SQL (PostgreSQL/SQLite schema)
│   └── db_manager.py       ← Python database layer
│
├── tests/
│   └── test_engine.py      ← Python unit tests
│
└── config/
    └── requirements.txt    ← Python package list
```

---

## 🌐 LANGUAGES USED & WHY

### 1. 🐍 Python — Core Language (Backend + ML)
**Files:** `api_server.py`, `forecasting_engine.py`, `db_manager.py`, `test_engine.py`

**Why Python:**
- Best ecosystem for data science (NumPy, Pandas, scikit-learn)
- Simple and readable syntax for financial calculations
- Flask makes REST APIs fast to build
- Native SQLite support (no install needed)

**What it does:**
- Revenue calculations (MRR, ARR, ARPU, LTV, NRR)
- Churn prediction scoring (0–100 risk score)
- Multi-scenario forecasting (base/best/worst)
- AI insight generation
- REST API endpoints for the frontend

---

### 2. 🌍 HTML — Page Structure (Frontend)
**File:** `frontend/index.html`

**Why HTML:**
- Defines all UI elements: buttons, tables, cards, forms
- Runs directly in any browser — no install needed
- Works offline

**What it does:**
- 5-tab dashboard layout
- User input forms (add subscribers)
- Data display containers (charts, tables, KPI cards)

---

### 3. 🎨 CSS — Styling (Frontend)
**File:** Embedded in `index.html` `<style>` block

**Why CSS:**
- Controls all visual design: colors, layout, animations
- CSS variables for consistent dark theme
- Responsive grid layouts

**What it does:**
- Dark blue/purple color scheme
- Animated loading states
- Plan card hover effects
- AI toast notification styling

---

### 4. ⚙️ JavaScript — Interactivity (Frontend)
**File:** Embedded in `index.html` `<script>` block

**Why JavaScript:**
- Only language that runs in browsers natively
- Handles user interactions (click, type, submit)
- Chart.js for data visualization
- Fetch API to call Python backend

**What it does:**
- Real-time KPI updates when users are added
- Chart rendering (MRR trends, plan donut, churn bars)
- Future month revenue calculator
- AI analysis trigger + result display
- Tab switching, toast notifications

---

### 5. 🗄️ SQL — Database (Data Layer)
**File:** `database/schema.sql`

**Why SQL:**
- Standard language for structured data storage
- Relationships between subscribers, plans, snapshots
- Powerful aggregation queries (GROUP BY, SUM, COUNT)
- Works with both SQLite (dev) and PostgreSQL (production)

**What it does:**
- Stores all subscriber records
- Revenue snapshots over time
- Churn risk scores history
- AI insights history
- Views for common queries

---

## 🚀 HOW TO RUN

### Frontend Only (No install needed)
```bash
# Just open the HTML file in your browser
open frontend/index.html
```

### Full Stack (Python Backend)
```bash
# 1. Install Python dependencies
pip install -r config/requirements.txt

# 2. Initialize the database
python database/db_manager.py

# 3. Start the API server
python backend/api_server.py
# → API running at http://localhost:5000/api

# 4. Run the ML engine demo
python ml/forecasting_engine.py

# 5. Run all tests
python tests/test_engine.py
# or: python -m pytest tests/ -v
```

---

## 🔌 API ENDPOINTS (Python Flask)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/health | Server health check |
| GET | /api/subscribers | Get all subscribers |
| POST | /api/subscribers | Add subscriber (AI detects risk) |
| PUT | /api/subscribers/:id | Update subscriber |
| DELETE | /api/subscribers/:id | Remove subscriber |
| GET | /api/revenue/kpis | MRR, ARR, ARPU, NRR |
| GET | /api/forecast?months=12 | Revenue forecast |
| POST | /api/forecast/month | Forecast specific month |
| GET | /api/churn/scores | All churn risk scores |
| GET | /api/insights | AI-generated insights |
| GET | /api/plans | Plan definitions + stats |

---

## 🧠 ML MODELS (Python)

| Model | Class | Algorithm |
|-------|-------|-----------|
| Revenue Forecast | `RevenueForecastEngine` | Cohort-based compound growth |
| Churn Prediction | `ChurnPredictor` | Rule-based scoring (0–100) |
| Scenario Analysis | `RevenueForecastEngine.forecast()` | ±13% multiplier bands |
| Insight Generation | `InsightGenerator` | Statistical rules |

---

## 📊 DATA FLOW

```
User adds subscriber (JS form)
        ↓
POST /api/subscribers (JavaScript fetch)
        ↓
Flask receives request (Python)
        ↓
Validate & save to SQLite (Python + SQL)
        ↓
Run ChurnPredictor score (Python ML)
        ↓
Return JSON response with AI detection
        ↓
JavaScript updates UI (charts + toast)
        ↓
User clicks "Forecast" → Python runs projection
        ↓
Charts update with future revenue data
```

---

## 🔑 LANGUAGE SUMMARY TABLE

| Language | Role | Files | Lines |
|----------|------|-------|-------|
| Python | Backend + ML + DB + Tests | 4 files | ~700 |
| HTML | Page structure | 1 file | ~300 |
| CSS | Visual styling | 1 file (embedded) | ~400 |
| JavaScript | Frontend logic + charts | 1 file (embedded) | ~500 |
| SQL | Database schema + queries | 1 file | ~200 |
| **Total** | | **7 files** | **~2,100** |

---

*Code Rushers AI Finance Platform — Built with Python, JavaScript, HTML, CSS & SQL*
