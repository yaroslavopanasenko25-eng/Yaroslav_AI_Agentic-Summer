# GuardianEye: Ukraine Air Raid Defense Analytics

GuardianEye is a production-oriented full-stack analytics platform for understanding and forecasting Ukraine air raid activity. The platform combines defense data engineering, time series analytics, and AI-assisted reasoning to transform historical alerts into actionable predictive intelligence.

---

## 1) Project Overview

### Mission
GuardianEye is designed to help analysts and decision-makers answer critical operational questions:

- **When** are air raid alerts most likely to occur?
- **Where** are alerts concentrated geographically?
- **What threat types** are becoming more frequent?
- **How effective** are interception responses over time?

The core mission is to analyze alert timestamps, alert durations, threat categories, and interception rates to produce clear situational awareness and next-day risk probabilities.

### Key Functional Outcomes

- Historical air raid timeline analysis by hour/day/week.
- Region-level heat insights for defense prioritization.
- Threat profile tracking (missile, drone, mixed, unknown).
- Interception performance analytics from launch vs. shot-down metrics.
- AI-assisted predictive forecasting using Grok with structured prompt contexts.

---

## 2) System Architecture (3-Tier)

GuardianEye follows a clean, scalable **3-tier architecture**:

1. **Frontend (Presentation Layer)**
   - Technology: **Next.js 13+ App Router**, React, Tailwind CSS.
   - Purpose: Dashboard, visual exploration, charts, and operator settings.

2. **Backend (Application Layer)**
   - Technology: **FastAPI**.
   - Purpose: API orchestration, analytics computation, AI forecast service integration, ETL orchestration.

3. **Database (Data Layer)**
   - Technology: **Supabase (PostgreSQL)**.
   - Purpose: Durable storage of alerts and interception metrics, and the historical dataset used for analytics and AI forecasting.

### High-Level Request Flow

1. Frontend requests analytics and forecast endpoints from FastAPI.
2. FastAPI fetches and aggregates historical records from Supabase.
3. FastAPI runs analytics modules and optionally calls Grok forecasting service.
4. API response returns chart-ready values, risk probabilities, and supporting metadata to the frontend.

---

## 3) Database Schema Guide

The platform uses two foundational tables:

### `alerts`

| Column | Type | Description |
|---|---|---|
| `id` | UUID / BIGINT | Primary key for each alert event |
| `start_time` | TIMESTAMP | Alert start timestamp |
| `end_time` | TIMESTAMP | Alert end timestamp |
| `duration` | INTEGER / FLOAT | Computed alert duration (minutes) |
| `region` | TEXT | Geographic region of alert |
| `threat_type` | TEXT | Threat classification (e.g., missile/drone/mixed) |
| `risk_level` | TEXT | Operational risk score/category |

### `interceptions`

| Column | Type | Description |
|---|---|---|
| `id` | UUID / BIGINT | Primary key for interception record |
| `alert_id` | UUID / BIGINT | Foreign key to `alerts.id` |
| `missiles_launched` | INTEGER | Number of hostile missiles launched |
| `missiles_shot_down` | INTEGER | Number of missiles intercepted |
| `drone_stats` | JSONB / TEXT | Drone metrics payload (detected/intercepted/etc.) |

### Recommended Indexing Strategy

- `alerts(start_time)` for temporal queries.
- `alerts(region, start_time)` for regional heat analytics.
- `interceptions(alert_id)` for join performance.

---

## 4) AI Forecasting Core (Grok)

GuardianEye includes a Grok API service template that:

1. Pulls historical alert vectors (time, duration, region, threat type, risk level).
2. Formats them into a structured prompt context.
3. Sends the prompt to Grok with clear forecasting instructions.
4. Parses a machine-readable output containing:
   - Next-day risk probabilities (global + per-region)
   - Primary expected threat modes
   - Confidence / rationale summary

### Forecasting Intent

The AI layer supplements statistical signals (seasonality, frequency spikes, region concentration) with narrative reasoning and uncertainty-aware predictions.

---

## 5) Repository Structure

```text
.
├── README.md
├── backend
│   ├── main.py
│   ├── database.py
│   ├── data_loader.py
│   ├── analytics.py
│   ├── ai_service.py
│   └── requirements.txt
└── frontend
    ├── package.json
    ├── app
    │   ├── layout.tsx
    │   └── page.tsx
    └── components
        ├── LiveMap.tsx
        ├── TimeSeriesChart.tsx
        └── Settings.tsx
```

---

## 6) Installation & Setup

## Prerequisites

- Python **3.10+**
- Node.js **18+**
- npm **9+**
- Supabase project (URL + service key)
- Grok API key

### A) Backend Setup (FastAPI)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

Start API server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### B) Frontend Setup (Next.js)

```bash
cd frontend
npm install
npm run dev
```

Default frontend URL: `http://localhost:3000`

### C) Environment Configuration

Create `.env` in `backend/`:

```env
SUPABASE_URL=https://<your-project>.supabase.co
SUPABASE_KEY=<your-supabase-service-key>
GROK_API_KEY=<your-grok-api-key>
GROK_API_URL=https://api.x.ai/v1/chat/completions
FRONTEND_ORIGIN=http://localhost:3000
ALERTS_API_URL=https://api.alerts.in.ua/v1/alerts
```

Optional frontend `.env.local` in `frontend/`:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

---

## 7) API Baseline Endpoints

- `GET /health` — service heartbeat.
- `GET /api/v1/health` — versioned API heartbeat.

---

## 8) Operational Notes

- Use UTC timestamps for all database writes.
- Validate nullable fields (`end_time`, threat metadata).
- Apply retries/timeouts when calling external APIs.
- Never commit real credentials; use environment variables only.

---

## 9) Future Enhancements

- Background ETL scheduler (Celery/APScheduler).
- Materialized views for heavy analytics.
- Region-level anomaly detection pipeline.
- Alert confidence calibration dashboard.

GuardianEye is intentionally scaffolded for production growth: clean boundaries, explicit configuration, and analytics-first design.
