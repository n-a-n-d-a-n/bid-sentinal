# PROCUREX — AI-Powered Integrated Bid Compliance Verification & Governance Platform

[![Project checks](https://github.com/n-a-n-d-a-n/bid-sentinal/actions/workflows/checks.yml/badge.svg)](https://github.com/n-a-n-d-a-n/bid-sentinal/actions/workflows/checks.yml)

> **SIH Problem Statement**: SIH26100  
> **Tagline**: Verify. Explain. Detect. Decide.

---

## Executive Summary

This repository contains the Next.js and Python implementation of PROCUREX. See the [backend tests](backend/tests/) for the workflow checks. For the separate TypeScript prototype with mock tender data, see [GeM Bid Compliance](https://github.com/n-a-n-d-a-n/gem-bid-compliance).

**PROCUREX** is a procurement decision-support prototype designed for government procurement officers on the Government e-Marketplace (GeM).

The system combines intelligent document processing, PyMuPDF text extraction, Tesseract OCR, deterministic compliance rules, government verification adapters, NetworkX entity graph intelligence, IsolationForest anomaly detection, evidence-grounded Policy RAG (GFR 2017 & GeM manual), officer decision governance, and a tamper-evident SHA-256 audit ledger.

---

## Non-Negotiable Governance Directives

1. **Deterministic Rule Supremacy**: Compliance outcomes are calculated by deterministic code rules. LLMs and ML models **never** make final qualification or disqualification decisions.
2. **Strict Guardrail Logic**:
   - `UNKNOWN ≠ PASS`
   - `UNAVAILABLE ≠ PASS`
   - `LOW CONFIDENCE ≠ PASS`
   - `MISSING DOCUMENT ≠ PASS`
3. **Advisory Signal Neutrality**: Anomaly scores and network relationships are presented strictly as advisory signals using neutral terminology (*"Potential shared-control relationship detected"*). Accusatory fraud terms are prohibited.
4. **Officer Override Governance**: System recommendations and officer decisions remain distinct. Overrides require mandatory written justification.
5. **Cryptographic Auditability**: Every system event and officer decision is recorded in an append-only SHA-256 hash chain ledger.

---

## System Architecture

```
[ NEXT.JS APP ROUTER FRONTEND ]
              │ (HTTP REST / JSON)
              ▼
    [ NGINX REVERSE PROXY ]
              │
              ▼
   [ FASTAPI BACKEND API ]
    ├── AUTH / RBAC MODULE
    ├── DOCUMENT PARSER (PyMuPDF + OCR)
    ├── COMPLIANCE ENGINE (17 Requirement Types)
    ├── VERIFICATION ORCHESTRATOR (10 Gov Adapters)
    ├── GRAPH ENGINE (NetworkX Entity Centrality)
    ├── ANOMALY ENGINE (IsolationForest Detector)
    ├── POLICY RAG (GFR 2017 Vector Retriever)
    ├── DECISION WORKFLOW (State Machine + Overrides)
    └── AUDIT LEDGER (SHA-256 Hash Chain)
              │
      ┌───────┼───────────────┐
      ▼       ▼               ▼
[POSTGRESQL] [REDIS] [MINIO STORAGE]
```

---

## Key Capabilities & Features

### 1. Document Intelligence & Provenance
- Ingests procurement PDFs, audited financial statements, and certificates.
- Validates file headers via magic bytes (`%PDF-`) and calculates SHA-256 checksums.
- Extracts structured fields with 100% traceable document page provenance.

### 2. Tender Requirement Intelligence
- Normalizes requirements across 17 canonical types (`FINANCIAL`, `TURNOVER`, `TAX`, `EXPERIENCE`, `LEGAL`, `EMD`, etc.).
- Evaluates evidence using deterministic operators (`>=`, `<=`, `==`, `REQUIRED`, `EXISTS`).

### 3. Government Verification Resilience
- Orchestrates 10 government adapters (GST, MCA, PAN, Udyam, EPFO, ESIC, DigiLocker, BIS, GeM, Debarment).
- Implements Circuit Breakers, Rate Limiters, Retry logic, and Cache Managers.

### 4. Graph & Anomaly Intelligence
- Builds NetworkX entity graphs connecting bidders, directors, addresses, bank accounts, and tenders.
- Evaluates degree/betweenness centrality and flags shared attribute patterns.
- Runs an unsupervised `IsolationForest` model across 9 feature vectors to generate an advisory **PROCUREMENT ANOMALY SCORE**.

### 5. Policy Intelligence & Evidence-Grounded RAG
- Ingests GFR 2017 & GeM Procurement Manual guidelines into 384-dimensional vector embeddings.
- Provides Policy Copilot assistance with structured policy citations. Abstains (`INSUFFICIENT_EVIDENCE`) when evidence is lacking.

### 6. Officer Decision Workflow & Tamper-Evident Audit
- Formal state machine (`PENDING_REVIEW` → `UNDER_REVIEW` → `APPROVED` / `REJECTED`).
- Records officer overrides with mandatory written justifications.
- Maintains an append-only SHA-256 hash chained audit log with automated chain verification.

### 7. Interactive Demo Center (23 Scenarios A - W)
- Repeatable evaluation environment covering 23 synthetic scenarios.
- Includes **Presentation Mode** (`/demo/presentation`) for SIH evaluator demonstrations.

---

## Run the synthetic demo locally

Use Python 3.11, Node.js 22 with npm, and Docker Compose. Start in the repository root. Use a disposable local database because the seed scripts write demo records. The [Compose file](docker-compose.yml) provides PostgreSQL with pgvector, Redis and MinIO.

```bash
docker compose up -d postgres redis minio
docker compose ps
cd backend
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. For a fresh checkout, copy [the example configuration](.env.example) to `backend/.env`. Keep the localhost service addresses, set a local `SECRET_KEY` and confirm `ENABLE_DEMO_MODE=true`. If you changed Compose credentials, match them here.

Once PostgreSQL is healthy, run these commands from `backend/`.

```bash
python scripts/sih_bootstrap.py
python -m uvicorn app.main:app --reload
```

The [demo script](backend/scripts/sih_bootstrap.py) applies Alembic migrations to an existing database and runs the [scenario and policy seeds](backend/scripts/seed_demo_all.py). It stops on migration errors. Check the database URL and service logs before retrying. Model training and service readiness are separate from seeding.

From a second terminal at the repository root, inspect the readiness response and start the UI.

```bash
curl http://localhost:8000/api/v1/system/readiness
cd frontend
npm ci
npm run dev
```

Open [the local UI](http://localhost:3000). Review individual service statuses before presenting a demo.

## Verification

From `backend/`, run `python -m unittest discover -s tests -p test_sih_bootstrap.py` for the offline setup checks used by CI. These mock migrations and seeding. Run `python -m pytest tests` with the project dependencies installed for the broader backend suite.

---

## Technology Stack

- **Backend**: Python 3.11+, FastAPI, Pydantic v2, Async SQLAlchemy, PostgreSQL 16 + pgvector, Redis, MinIO, Nginx.
- **AI & Data Engines**: PyMuPDF, Tesseract OCR, NetworkX, scikit-learn (IsolationForest), Sentence-Transformers (MiniLM), Pytest.
- **Frontend**: Next.js 14 (App Router), TypeScript, Tailwind CSS, Cytoscape.js, Recharts, TanStack React Query, Axios, Lucide icons.

---

## License & Governance Disclosure

Developed for Smart India Hackathon (SIH26100). All demonstration data generated by the synthetic data engine is clearly marked **SYNTHETIC DEMONSTRATION DATA**.
