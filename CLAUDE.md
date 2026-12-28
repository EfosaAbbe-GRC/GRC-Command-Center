# GRC Command Center — CLAUDE.md

## System Reference for AI-Assisted Development

**Version:** 1.5.0 (TPRM Interview Simulator)
**Last Updated:** 2026-10-25 (security hardening + clarity cleanup; see Audit History). RAG accuracy is **92.0% (46/50), v8**, on the 2026-09-21 curated
corpus (148 files/17,123 chunks; 145/16,998 since v11, 2026-10-25; 145/16,993 since v14, 2026-12-13) under Groq/`openai/gpt-oss-120b` — see
`docs/reports/RAG_Benchmark_Report_v8.md`. It means *answered without refusing*: #12 is a wrong
answer scored as a pass, #36 a correct refusal scored as a failure. The 86% below is a stale,
pre-correction, pre-provider-migration figure. **v7's 90.0% was never valid** — 3 engine errors
scored as answers (corrected 2026-09-27, `RAG_Benchmark_Report_v7.md`); never quote it.

> Cold-start order: read `docs/session-logs/MEMORY.md` (durable facts) → `docs/session-logs/SESSION.md`
> (last session) → `docs/session-logs/task.md` (live board) → `docs/session-logs/HANDOFF.md` (what to
> do first). Moved out of root 2026-08-21 (`bd0fa34`); this line went stale for four weeks before
> being caught and fixed 2026-09-18 — see `SESSION.md`'s 2026-09-18 entry.

---

## System Overview

GRC.OS is an agentic Governance, Risk, and Compliance platform that orchestrates AI-powered document analysis, autonomous compliance checking, and real-time executive visibility. Built for high-density security auditing, the system enforces zero-trust access control, immutability of audit trails via PL/pgSQL database triggers, and a "Deny-by-Default" governance model for all agentic AI actions.

---

## Architecture

```text
GRC Command Center v1.5.0
├── Backend: FastAPI (Python 3.11, port 8001; Docker publishes it on 127.0.0.1 only)
│   ├── LLM: Groq (`openai/gpt-oss-120b`) — migrated from Gemini 2.5 Flash 2026-08-13; Groq retired
│   │        `llama-3.3-70b-versatile` days later, re-pinned 2026-08-17, see MEMORY.md
│   ├── Embeddings: all-MiniLM-L6-v2 (local HuggingFace)
│   ├── Re-Ranker: cross-encoder/ms-marco-MiniLM-L-6-v2 (k=20 → top 10)
│   │        Both baked into the image at pinned revisions + weight hashes (docker/bake_models.py);
│   │        the backend runs with HF_HUB_OFFLINE=1 and never downloads a model (2026-10-27)
│   ├── Vector Store: FAISS (with SHA-256 integrity hashing)
│   ├── Database: PostgreSQL 16 (least-privilege roles, append-only triggers, hash-chained audit tables)
│   ├── Auth: JWT (IAM-10 with Independent Account Seeding)
│   ├── Agent Registry: Zero-Trust Python Registry (Subprocess eliminated)
│   ├── Database Engine: SQLAlchemy 2.0 Async (Asyncpg + NullPool)
│   └── Policy Engine: Capability-based RBAC with Sync Bridge fallback
│
├── Frontend: React 19 + Vite 7 + Tailwind CSS v4
│   ├── UI: "Enterprise Command Authority" Design System
│   ├── Logic: AuthContext + useAuth Hook (Modularized)
│   └── Comms: Synchronous Event Bus (WebSocket @ /api/v1/stream)
│
└── Orchestration: Docker Compose (v2)
    ├── grc-backend: Python 3.11-slim
    ├── grc-frontend: Nginx Alpine (Multi-stage build)
    ├── grc-db-pg: PostgreSQL 16
    └── grc-db-backup: Automated Daily Backups
```

---

## File Structure

```text
GRC_Command_Center/
├── backend/
│   ├── main.py                    # Root FastAPI application & endpoint registry
│   ├── core/
│   │   ├── agent.py               # Zero-Trust Registry Pattern (InternalAgentRunner)
│   │   ├── auth.py                # JWT, RBAC, and policy enforcement
│   │   ├── config.py              # Pydantic Settings & PostgreSQL connection strings
│   │   ├── database.py            # AuditLogger & Sync Bridge Pattern (NullPool enforced)
│   │   ├── models.py              # SQLAlchemy 2.0 Declarative Models
│   │   ├── logger.py              # Structured JSON logging with Correlation IDs
│   │   ├── rag.py                 # RAGEngine: Vector Indexing & LLM Orchestration
│   │   ├── tprm.py                # TPRM: 13-stage vendor egress/ingress assessment, risk acceptances
│   │   ├── interview_sim.py       # TPRM Interview Simulator: mock-interview sessions grounded in real TPRM stage content, live-graded
│   │   ├── risk_register.py       # Risk register (linked data model phase 1): entities, risks, hash-chained risk_events
│   │   ├── risk_scoring.py        # Risk criteria: 5x5 bands, review cadence, acceptance limits, CSV-safe export (pure)
│   │   ├── pii.py                 # PII redaction (Presidio + spaCy), fails closed
│   │   ├── security_config.py     # Fail-closed startup: refuses placeholder/short/public secrets and an unsafe DB role
│   │   ├── migrate.py             # One-shot schema setup as grc_owner (db-migrate service): triggers, audit chain, grants
│   │   ├── login_throttle.py      # Per-username login throttle (5 failures / 15 min)
│   │   └── ws.py                  # Sync Event Bus: WebSocket stream management
│   ├── data/
│   │   ├── fixtures.json          # Initial GRC seeding data (policies, KPIs, framework mappings)
│   │   └── seed_tprm_stages.py    # Idempotent seeding of 26 reference TPRM stages (run from lifespan)
│   ├── data_service.py            # Loads fixtures.json; serves policies/dashboard/framework mappings
│   ├── requirements.in            # Top-level backend dependencies (edit this)
│   ├── requirements.txt           # Compiled from .in: every package pinned + hashed (install this)
│   └── tests/
│       ├── smoke_test.py          # Primary functional endpoint verification
│       └── _creds.py              # Test/benchmark credentials from the secrets file (COMPOSE_ENV_FILES; never hard-coded)
│
├── src/
│   ├── App.jsx                    # Root component with Auth and Reset gates
│   ├── contexts/
│   │   ├── useAuth.js             # AuthContext creation and useAuth Hook
│   │   └── AuthContext.jsx        # AuthProvider component logic
│   ├── hooks/
│   │   ├── useWebSocket.js        # Exponential backoff telemetry hook
│   │   └── useApiData.js          # REST data fetching hook
│   ├── lib/
│   │   └── api.js                 # Unified API client with automatic refresh
│   └── terminals/
│       ├── ComplianceTerminal.jsx  # Policy management (WebSocket synced)
│       ├── ExecutiveTerminal.jsx   # High-level KPIs
│       ├── OpsTerminal.jsx        # Job oversight (WebSocket synced)
│       ├── KnowledgeTerminal.jsx  # Vector store and document metadata
│       ├── VendorRiskTerminal.jsx # TPRM: vendor risk register, stage review, sign-off (minRole analyst)
│       ├── InterviewSimTerminal.jsx # TPRM Interview Simulator: mock-interview practice, live grading (minRole analyst)
│       └── RiskRegisterTerminal.jsx # Risk register: register, heat map, history, owner acceptance (minRole viewer)
│
├── Dockerfile.backend             # Production backend build
├── Dockerfile.frontend            # Production frontend build (Nginx)
├── docker-compose-v2.yml          # Production-hardened orchestration (Postgres)
└── GOVERNANCE.md                  # Project Root: Immutable Prime Directive
```

---

## Build, Run & Test Commands

- **Secrets first:** every secret lives in a file **outside the repo and outside OneDrive**,
  found through the `COMPOSE_ENV_FILES` user environment variable (since 2026-10-31; the repo
  `.env` is gone). Compose and the backend both refuse to start without real values; the tests
  refuse a secrets file inside OneDrive. See README "Quick Start".
- **Database roles (2026-10-31):** the backend connects as `grc_app` (append + read on the five
  evidence tables, no owner rights); `grc_owner` runs `core/migrate.py` in the one-shot
  `db-migrate` service; `grc_admin` is break-glass only. Audit chain check:
  `python scripts/verify_audit_chain.py [--test]`.
- **Production Boot (Hardened):** `docker compose -f docker-compose-v2.yml up --build`
- **Backend Dev:** `cd backend && python main.py` (Port 8001; needs the same secrets in the environment)
- **Frontend Dev:** `npm run dev` (Port 3006)
- **Deployment Smoke Test:** `python backend/tests/smoke_test.py`
- **Lints:** `flake8 backend/`, `npm run lint`

---

## Key technical Decisions

### 1. High-Concurrency Infrastructure

- **PostgreSQL 16 Migration**: Replaced SQLite with a production-grade PostgreSQL stack to support multi-agent concurrency and row-level locking.
- **NullPool Fix**: Implemented `sqlalchemy.pool.NullPool` to resolve the "Different Loop" runtime error caused by asyncpg connections binding to discarded import-time loops.
- **Sync Bridge Pattern**: Established `_run_async` helpers in `database.py` to allow legacy synchronous middleware and seeding tasks to interface with the new Async engine.

### 2. Zero-Trust Security & Immutability

- **Subprocess Eradication**: Eliminated all `subprocess.run()` calls. Agents are now hardcoded Python functions in the `AGENT_REGISTRY`.
- **Hardened Triggers**: Implemented native PL/pgSQL `SECURITY DEFINER` triggers, all bound to a single shared function (`fn_prevent_immutability_violation`), that block all `UPDATE` and `DELETE` operations on `audit_logs`, `evidence_chain`, and `risk_acceptances` at the database layer.
- **Least privilege + tamper evidence (2026-10-31, `Secrets_DB_Privilege_refactor.md`)**: the triggers used to be the only barrier, and the backend's own superuser login could switch them off. Now the backend's role can't (it owns nothing and has no UPDATE/DELETE/TRUNCATE on the six evidence tables: those three plus `stage_evidence_links`, `security_events` and, since 2026-11-08, `risk_events`; and no DELETE on `risks`/`entities`), it refuses to start if that changes, and each of those tables carries a SHA-256 hash chain (`fn_verify_chain`) so an edit by anyone who gets past the triggers is detectable.
- **Independent Seeding**: Refactored the `lifespan` startup to check for `admin`, `analyst`, and `viewer` accounts independently, ensuring 100% RBAC test coverage on every boot.

### 3. Real-Time Telemetry

- **WebSocket Event Bus**: Replaced high-latency polling with a low-latency event stream at `/api/v1/stream`.
- **Telemetry Isolation**: Decoupled WebSocket state from `useAuth` to ensure stable UI updates without triggering AuthContext cascading re-renders.

---

## Audit History

- **Dec 2026**: **v15** (Dec 27 run, Dec 28 read blind and reverted): two prompt instructions; #12 fixed, the second target missed, two new errors → outcome C (`RAG_Benchmark_Report_v15.md`). **v14** (Dec 13): the GDPR PDF's damaged text layer replaced by a verified clean copy of the same official file and the index rebuilt; Regulation chunks for #28 went 1 → 7 of 10; outcome C as written, owner kept it (M1 (a), same day); #24's lost Art. 22(3) safeguards: v14.1, a verified Art. 22 card, executed and run the same day: safeguards 5 of 5, but summaries over-generalise (3 error families at 2–3 of 5) → outcome C, reverted per the rule (R1 (a)); v14.2 queued (`RAG_Benchmark_Report_v14.1.md`) (`RAG_Benchmark_Report_v14.md`, `GDPR_Art22_Card_refactor.md`). **v14.2** (Dec 18 executed, Dec 19 run): the reworked card scopes 22(3) to (a)/(c), names 22(4)'s two Art. 9(2) points and drops Recital 71; safeguards 5 of 5, the explanation and Art. 9(2) errors 0 of 5, the scope error 1 of 5 on the stated reading → outcome A, card kept (owner decision W1 (a) on one borderline summary) (`RAG_Benchmark_Report_v14.2.md`). **v13.1** (Dec 5 run): the risk-tiers card now says who carries out the conformity assessment (Art. 43(1)–(3), 16(f)); the "notified body for every high-risk system" error went from 2 of 6 samples to 0 of 10 (`RAG_Benchmark_Report_v13.1.md`). Frontend base `nginx:alpine` bumped (Dec 5): CRITICAL `brotli-libs` cleared, register exception T02 closed (`Frontend_Base_Digest_refactor.md`). Startup deny-list completed (Dec 5): the two public historical passwords added, a fingerprint test now checks the list against the history scan's inventory, register G03/G04/G08/G13/G14 re-dated (`Deny_List_Completion_refactor.md`). Startup account scan (Dec 6): extracted, unit-tested, shown to fire once on the test stack, and made to fail closed if it doesn't see all three seeded accounts (`Account_Scan_Test_refactor.md`).
- **Nov 2026**: v12 benchmark (Nov 8, provisional; golden reference texts found wrong vs the EU AI Act); **risk register** (Nov 8, linked data model phase 1: entities, risks, hash-chained `risk_events`, owner acceptance; `Risk_Register_refactor.md`); v12 final (Nov 15, outcome C); **v13** (Nov 15 data change, Nov 21 run): the three EU AI Act golden entries corrected against the Regulation, every pre-registered error gone in 3 of 3 samples (`RAG_Benchmark_Report_v13.md`); **DevSecOps pipeline Phase 1** (Nov 30, PR #12: secret scanning, SAST, dependency and image scans, attestations).
- **Aug–Oct 2026**: Groq migration (Aug 13); benchmark v8–v11 with an honest grader (citable
  figure **42% → 92%**, v8); PII redaction live (Oct 4); security hardening (Oct 25: loopback-only
  ports, fail-closed secrets, login throttle, full rotation; `Security_Hardening_refactor.md`);
  clarity cleanup (Oct 25: dead code and stale docs removed, April skills retired).
- **Interview Simulator Sprint (Aug 18)**: TPRM Interview Simulator Tier 1 shipped
  (`interview_sim.py` + `InterviewSimTerminal.jsx`) — mock-interview practice grounded in real
  seeded TPRM stage content and real vendor GAP data, live Groq grading with an honest
  `grading_failed` state (never a fabricated score). Smoke 44/44, pytest 50/50, browser-verified.
- **Retrieval Sprint (Jul 18)**: RAG accuracy 44% → **86%** (k=10, 1000-char chunks, corpus repaired/expanded to 158 official docs, cross-encoder re-ranker). Fixed latent `.integrity` signer bug (true root cause of FAISS-INT-001). Corpus pinned against OneDrive dehydration; 7 truncated PDFs quarantined and substituted with official NIST/SEC/OWASP sources.
- **Hardening Sprint (Apr 11)**: PostgreSQL 16 migration complete. Baseline smoke test reached **27/27 GREEN**. Implemented NullPool stability and independent user seeding.
- **Zero-Trust (Apr 10)**: Registry pattern implemented in `agent.py`. All subprocess paths neutralized. 
- **WebSocket Bus (Apr 10)**: Transitioned UI to Synchronous Event Bus telemetry. Resolved React 19 ref-lifecycle conflicts.
- **Legacy Phase**: SQLite foundation and initial RAG orchestration (v1.0.0).
