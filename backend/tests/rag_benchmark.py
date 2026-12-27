#!/usr/bin/env python3
"""
GRC Command Center — RAG Accuracy Benchmarker
Evaluates retrieval and generation quality across 50 compliance queries.
Categorizes responses into ANSWERED, INSUFFICIENT_DATA, or ERROR.
"""
import requests
import json
import re
import time
import os
import sys

# Run as a script, so this directory is on sys.path. See Benchmark_Grading_refactor.md.
from rag_grading import grade, summarise

# Configuration
BASE_URL = "http://localhost:8001/api/v1"
ADMIN_USER = "admin"
OUTPUT_FILE = "rag_benchmark_results.json"

# The backend's JWT_EXPIRE_MINUTES is 15, and a paced 50-query run takes ~32 minutes, so a
# single login cannot cover a whole run. On 2026-09-26 queries 37-39 died on HTTP 401 at
# exactly 15m24s after LOGIN_SUCCESS and the abort guard ended the run at 39/50. The
# 2026-09-25 run was killed 34s short of the same fate. Re-authentication is a local DB
# round-trip costing ZERO Groq tokens, so refreshing early and often is free; the only cost
# of getting this wrong is losing the whole run.
TOKEN_MAX_AGE_SECONDS = 600  # 10 min -- a third of headroom under a 15 min expiry

# Groq binds four limits at once on openai/gpt-oss-120b (free tier): 10 RPM, 100 RPD (30 and
# 1,000 until December 2026), 8,000 TPM and 200,000 TPD -- whichever is reached first returns 429. Only RPD and TPM
# appear in response headers; there is NO TPD header, so remaining daily budget cannot be
# checked before a run. Limits are scoped to the Groq ORGANIZATION, not to this project or
# this API key, so other projects on the same account spend the same budget.
#
# This delay addresses TPM only. Cost per query, DERIVED from the v7 archive rather than
# estimated (50 real answers, avg 1,707 chars, max 5,455) plus the fixed parts of the
# request -- 10 reranked chunks x 1,000 chars of context, this module's prompt template,
# the question -- at ~4 chars/token:
#     ~3,073 tokens typical, ~4,010 worst case.
# Unpaced, the loop ran at 3.56 queries/min in v7 -- 10,900-14,300 tokens/min against an
# 8,000 TPM ceiling -- which is what produced v8's intermittent failures from query #11.
# At ~17s natural latency plus this delay the run sits at 1.54 queries/min:
#     ~4,744 tokens/min typical, ~6,191 worst case -- inside the limit with headroom.
#
# It does NOT help with TPD. A full 50-query run costs ~154,000 tokens typical and up to
# ~200,500 worst case, i.e. 77-100% of the entire 200,000/day organization-wide budget.
# That is why "no other project needs tokens today" is a hard gate, not a nicety.
#
# Note: ChatGroq is configured max_retries=2, so a throttled query can fire up to 3 calls,
# spending request budget (100 RPD) and retry tokens beyond the figures above.
# See docs/refactors/Benchmark_Pacing_refactor.md.
PACING_SECONDS = float(os.getenv("GRC_BENCH_PACING", "22"))

# /chat returns HTTP 200 with an error message in the BODY when the LLM call fails, so
# status_code alone cannot detect failure. Keep in sync with core/agent.py's
# _ENGINE_FAILURE_MARKERS -- deliberately duplicated rather than imported, because this
# script runs on the HOST against the container's exposed port and cannot import core.*
# (that pulls in langchain and the whole backend stack). Four rarely-changing strings;
# the duplication is the cheaper risk. See Benchmark_Scorer_Honesty_refactor.md.
ENGINE_FAILURE_MARKERS = (
    "i encountered an error processing your request",
    "security alert: knowledge base integrity check failed",
    "error loading index:",
    "rag engine not initialized",
)


def is_engine_failure(answer: str) -> bool:
    """An engine failure is neither a refusal nor an answer."""
    if not answer or not answer.strip():
        return True
    low = answer.lower()
    return any(m in low for m in ENGINE_FAILURE_MARKERS)


def _save(results, summary, aborted_at=None, complete=False):
    """Write results to disk. Called after EVERY query, not just at the end.

    A run killed at query 33 on 2026-09-25 lost all 33 completed results and
    ~100k tokens of an organization-wide daily budget, because the only write
    happened after the loop. Partial data is recoverable data; an absent file
    is a wasted day. `complete` distinguishes a finished run from a snapshot so
    a partial file can never be mistaken for a real measurement.
    """
    done = len(results)
    snap = dict(summary)
    # `complete` from the caller only means "the script reached the end". It does NOT mean
    # every query ran -- an aborted run reaches the end too. Conflating the two produced a
    # 39/50 archive on 2026-09-26 stamped `complete: true` with `accuracy_percentage: 64.0`,
    # a citable-looking figure for a run that never finished. Coverage is what matters, so
    # require BOTH before any accuracy number is emitted.
    full = (done == snap["total"])
    snap["queries_completed"] = done
    snap["complete"] = bool(complete and full)
    snap["accuracy_percentage"] = (
        round((snap["answered"] / snap["total"]) * 100, 2) if (complete and full) else None
    )
    snap["rate_on_completed"] = round((snap["answered"] / done) * 100, 2) if done else 0.0
    if not complete:
        # Mid-run snapshot. A short FINAL run keeps the caller's more specific reason.
        snap["valid"] = False
        snap["invalid_reason"] = (
            f"PARTIAL SNAPSHOT -- {done}/{snap['total']} queries. "
            "Not a measurement; do not cite."
        )
    with open(OUTPUT_FILE, "w") as f:
        json.dump({"summary": snap, "results": results}, f, indent=4)


# 50 Targeted GRC Queries
QUERIES = [
    # NIST AI RMF / CSF 2.0
    "What are the four core functions of the NIST AI Risk Management Framework?",
    "What is the difference between AI-specific risks and traditional IT risks according to NIST AI RMF?",
    "How does NIST CSF 2.0 address supply chain risk management?",
    "List the core outcomes of the 'Govern' function in NIST AI RMF.",
    "Explain the 'Map' function in NIST AI RMF 1.0.",
    "What are the Tier 1 thru Tier 4 implementation levels in NIST CSF 2.0?",
    "How should organizations manage bias in AI models according to NIST?",
    "What is the role of 'Measure' in the AI RMF lifecycle?",
    
    # ISO 27001 / 42001
    "What are the key changes in ISO 27001:2022 compared to the 2013 version?",
    "Explain the purpose of Annex A.5.7 (Threat Intelligence) in ISO 27001.",
    "What is ISO/IEC 42001 and how does it relate to AI Management Systems?",
    "List the mandatory documentation required for ISO 27001 certification.",
    "How does ISO 27001:2022 address cloud security controls?",
    "What is the significance of Clause 4 (Context of the Organization) in ISO 27001?",
    "What are the key AI governance controls specified in ISO 42001?",
    
    # EU AI Act / OWASP
    "What are the four risk categories defined in the EU AI Act?",
    "What constitutes a 'High-Risk' AI system under the EU AI Act?",
    "Explain the OWASP Top 10 for LLMs (Large Language Models).",
    "How does the EU AI Act handle generative AI like ChatGPT?",
    "What are the transparency requirements for AI systems targeting humans?",
    "What are the penalties for non-compliance with the EU AI Act?",
    "List three strategies to mitigate Prompt Injection according to OWASP.",
    "What is 'Model Inversion' in the context of OWASP AI security?",
    
    # GDPR / Privacy
    "How does GDPR apply to automated decision-making and profiling?",
    "What is a DPIA (Data Protection Impact Assessment) and when is it required?",
    "List the seven core principles of GDPR.",
    "How does 'Privacy by Design' apply to AI model training?",
    "What are the requirements for cross-border data transfers under GDPR?",
    
    # TPRM
    "What are the key steps in the TPRM lifecycle?",
    "How should an organization assess the security of an AI SaaS vendor?",
    "What is a SOC 2 Type II report and why is it important for TPRM?",
    "List the primary risk factors when onboarding a fourth-party vendor.",
    "How do you verify GDPR compliance for a non-EU third party?",
    
    # GRC Engineering / IT Audit
    "What are ITGC (IT General Controls) and give three examples.",
    "Explain the 'Three Lines of Defense' model in GRC.",
    "How do you perform a gap assessment between NIST CSF and ISO 27001?",
    "What is the difference between a Key Risk Indicator (KRI) and a KPI?",
    "What are the common pitfalls in SOX internal controls implementation?",
    "List the steps for an effective incident response plan per NIST 800-61.",
    "How do you manage evidence chain-of-custody during a compliance audit?",
    
    # Emerging AI Risks / Strategy
    "What is 'Shadow AI' and how can organizations detect it?",
    "What are the ethical considerations for using AI in hiring processes?",
    "How can organizations ensure data quality for AI readiness?",
    "Explain 'Adversarial Machine Learning' and its impact on security.",
    "What are the benefits of using AI agents for compliance monitoring?",
    "How does 'Model Poisoning' differ from 'Data Poisoning'?",
    "What is a 'Risk Heat Map' and how is it used in GRC?",
    "What are the 6 pillars for AI-ready security?",
    "How does the EU AI Act impact open-source AI development?",
    "What is the significance of the AI Audit Booklet for CISA auditors?"
]

def authenticate():
    """Acquire JWT token for the benchmarker."""
    # Imported here, not at module top: test_pii imports QUERIES from this module in the
    # secret-free unit run. A missing password still fails loudly, before any query.
    from _creds import ADMIN_PASS
    print(f"Authenticating as {ADMIN_USER}...")
    try:
        r = requests.post(f"{BASE_URL}/auth/login", json={
            "username": ADMIN_USER,
            "password": ADMIN_PASS
        }, timeout=10)
        if r.status_code == 200:
            return r.json().get("access_token")
        else:
            print(f"Auth failed: {r.text}")
            return None
    except Exception as e:
        print(f"Connection error: {e}")
        return None

class _Token:
    """Holds the JWT and re-acquires it before it can age out mid-run."""

    def __init__(self):
        self.value = None
        self.issued_at = 0.0

    def get(self, force=False):
        if force or self.value is None or (time.time() - self.issued_at) > TOKEN_MAX_AGE_SECONDS:
            tok = authenticate()
            if not tok:
                return None
            self.value = tok
            self.issued_at = time.time()
        return self.value

    def headers(self, force=False):
        tok = self.get(force=force)
        return {"Authorization": f"Bearer {tok}"} if tok else None


def _ask(token, query):
    """One /chat call. Returns (outcome, latency, sources_count, answer, latency_counted).

    `latency_counted` is False only when the request itself raised: the full run has never
    added those latencies to `total_latency`, and archives stay comparable.
    """
    start_time = time.time()
    counted = False
    try:
        headers = token.headers()
        r = requests.post(f"{BASE_URL}/chat", json={"query": query}, headers=headers, timeout=60)
        # Belt and braces: if the token still aged out (clock skew, a changed
        # JWT_EXPIRE_MINUTES, an unusually slow query), re-auth once and retry rather
        # than scoring an infrastructure failure as a result. The 401 itself never
        # reached the LLM, so this costs no Groq tokens.
        if r.status_code == 401:
            retry_headers = token.headers(force=True)
            if retry_headers:
                r = requests.post(f"{BASE_URL}/chat", json={"query": query},
                                  headers=retry_headers, timeout=60)
        latency = round(time.time() - start_time, 2)
        counted = True

        if r.status_code != 200:
            return f"ERROR ({r.status_code})", latency, 0, "", True
        data = r.json()
        answer = data.get("response", "")
        sources_count = len(data.get("sources", []))

        # Substring check, not startswith: the model sometimes leads with a
        # preamble ("Based on the provided context:") and states
        # INSUFFICIENT_DATA later for only part of a multi-part question --
        # a strict prefix check let those slip through as false ANSWERED
        # (found 2026-08-05, present in every prior run, see
        # RAG_Benchmark_Report_v6.md and MEMORY.md).
        # Checked BEFORE the INSUFFICIENT_DATA / length branches: an engine
        # failure is neither a refusal nor an answer. /chat returns HTTP 200
        # with the error in the BODY, so status_code cannot detect it, and the
        # 44-char error string satisfied `len(answer) > 20` -- which scored 32
        # rate-limit errors as correct and produced a fake 96% on 2026-08-17.
        # See Benchmark_Scorer_Honesty_refactor.md.
        if is_engine_failure(answer):
            outcome = "ERROR (Engine Failure)"
        elif "INSUFFICIENT_DATA" in answer:
            outcome = "INSUFFICIENT_DATA"
        elif len(answer) > 20:
            outcome = "ANSWERED"
        else:
            outcome = "ERROR (Empty Response)"
        return outcome, latency, sources_count, answer, True
    except Exception:
        return "ERROR (Timeout/Exc)", round(time.time() - start_time, 2), 0, "", counted


def _count(summary, outcome):
    if outcome == "ANSWERED":
        summary["answered"] += 1
    elif outcome == "INSUFFICIENT_DATA":
        summary["insufficient_data"] += 1
    else:
        summary["error"] += 1


# --- Repeated-sample subset runs (Golden_Mapping_Leakage_v12_refactor.md §6) -----------------
# Generation is sampled (temperature 0.7, the ChatGroq default), so one run per version can't
# separate an effect from chance. These ask chosen questions several times. Test tooling only:
# the same /chat call, scoring and pacing as the full run. A subset result is written to its
# own file and is never a full-run measurement.
GENERATION_MODEL = "openai/gpt-oss-120b"   # core/rag.py GROQ_MODEL
GENERATION_TEMPERATURE = 0.7               # ChatGroq default (verified in the image, 1.1.3)


def subset_config(env=None, cwd=None):
    """None for a full run, else {ids, repeat, label, output}. Raises ValueError on bad input."""
    env = os.environ if env is None else env
    only = env.get("GRC_BENCH_ONLY", "").strip()
    repeat_s = env.get("GRC_BENCH_REPEAT", "").strip()
    label = env.get("GRC_BENCH_LABEL", "").strip()
    if not only:
        if repeat_s or label:
            raise ValueError("GRC_BENCH_REPEAT/GRC_BENCH_LABEL need GRC_BENCH_ONLY")
        return None
    try:
        ids = [int(x) for x in only.split(",")]
        repeat = int(repeat_s) if repeat_s else 1
    except ValueError:
        raise ValueError(f"GRC_BENCH_ONLY / GRC_BENCH_REPEAT must be numbers: {only!r} {repeat_s!r}")
    if any(not 1 <= n <= len(QUERIES) for n in ids):
        raise ValueError(f"question ids must be 1-{len(QUERIES)}: {ids}")
    if len(set(ids)) != len(ids):
        raise ValueError(f"duplicate question ids: {ids}")
    if repeat < 1:
        raise ValueError("GRC_BENCH_REPEAT must be at least 1")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", label):
        raise ValueError("GRC_BENCH_LABEL is required: letters, digits, _ and - only")
    output = os.path.join(str(cwd) if cwd else os.getcwd(), f"rag_benchmark_repeats_{label}.json")
    if os.path.exists(output):
        raise ValueError(f"{output} exists; pick a new GRC_BENCH_LABEL (archives are never overwritten)")
    return {"ids": ids, "repeat": repeat, "label": label, "output": output}


def _save_subset(cfg, results, complete):
    planned = len(cfg["ids"]) * cfg["repeat"]
    summary = {
        "subset": True,
        "valid_full_run": False,
        "label": cfg["label"],
        "ids": cfg["ids"],
        "repeat": cfg["repeat"],
        "planned": planned,
        "completed": len(results),
        "complete": bool(complete and len(results) == planned),
        "errors": sum(1 for r in results if r["outcome"].startswith("ERROR")),
        "model": GENERATION_MODEL,
        "temperature": GENERATION_TEMPERATURE,
        "pacing_seconds": PACING_SECONDS,
        "note": "Repeated samples of chosen questions. Not a benchmark score; never cite as accuracy.",
    }
    with open(cfg["output"], "w") as f:
        json.dump({"summary": summary, "results": results}, f, indent=4)


def run_subset(cfg):
    token = _Token()
    if not token.get():
        sys.exit(1)
    plan = [(s, n) for s in range(1, cfg["repeat"] + 1) for n in cfg["ids"]]
    print(f"\nSubset run '{cfg['label']}': questions {cfg['ids']} x {cfg['repeat']} "
          f"= {len(plan)} calls, pacing {PACING_SECONDS}s -> {cfg['output']}\n")
    results = []
    consecutive_errors = 0
    for k, (sample, n) in enumerate(plan):
        outcome, latency, sources_count, answer, _ = _ask(token, QUERIES[n - 1])
        g, g_detail = grade(n, outcome, answer)
        results.append({"id": n, "sample": sample, "query": QUERIES[n - 1], "outcome": outcome,
                        "grade": g, "grade_detail": g_detail, "latency": latency,
                        "sources_count": sources_count, "answer": answer})
        print(f"s{sample} #{n:<3} | {outcome:<18} | {g:<8} | {latency:<8} | {sources_count}", flush=True)
        _save_subset(cfg, results, complete=False)
        consecutive_errors = consecutive_errors + 1 if outcome.startswith("ERROR") else 0
        if consecutive_errors >= 3:
            print("\n!! ABORTING -- 3 consecutive failures. Check /api/v1/readiness and the logs.")
            break
        if PACING_SECONDS > 0 and k < len(plan) - 1:
            time.sleep(PACING_SECONDS)
    _save_subset(cfg, results, complete=True)
    errors = sum(1 for r in results if r["outcome"].startswith("ERROR"))
    print(f"\nSUBSET DONE: {len(results)}/{len(plan)} calls, {errors} errors -> {cfg['output']}")
    if errors or len(results) != len(plan):
        sys.exit(1)


def run_benchmark():
    token = _Token()
    if not token.get():
        sys.exit(1)

    results = []
    consecutive_errors = 0
    aborted_at = None
    summary = {
        "total": len(QUERIES),
        "answered": 0,
        "insufficient_data": 0,
        "error": 0,
        "total_latency": 0
    }

    print(f"\n🚀 Starting RAG Benchmark ({len(QUERIES)} queries, "
          f"pacing {PACING_SECONDS}s between queries)...\n")
    print(f"{'#':<3} | {'Outcome':<18} | {'Latency':<8} | {'Sources':<8}")
    print("-" * 50)

    for i, query in enumerate(QUERIES):
        outcome, latency, sources_count, answer, latency_counted = _ask(token, query)
        if latency_counted:
            summary["total_latency"] += latency
        _count(summary, outcome)

        # Log to list. `outcome` is the legacy refused/answered call, kept unchanged so every
        # archive stays comparable; `grade` is what the answer actually got right.
        g, g_detail = grade(i + 1, outcome, answer)
        results.append({
            "id": i + 1,
            "query": query,
            "outcome": outcome,
            "grade": g,
            "grade_detail": g_detail,
            "latency": latency,
            "sources_count": sources_count,
            "answer": answer
        })
        
        # Live feedback
        # flush=True: without it Python block-buffers to a redirected file and 14
        # minutes of progress output is lost if the process is killed (2026-09-25).
        print(f"{i+1:<3} | {outcome:<18} | {latency:<8} | {sources_count:<8}", flush=True)

        # Persist immediately. Costs ~2 ms against a 22 s pacing sleep.
        _save(results, summary)

        # Once the backend is down or the daily token budget is exhausted, every
        # remaining query fails too. Stop rather than manufacture dozens of
        # meaningless rows and a polluted archive (2026-08-17: 40 such rows).
        if outcome.startswith("ERROR"):
            consecutive_errors += 1
            if consecutive_errors >= 3:
                print(f"\n!! ABORTING after {i+1} queries -- 3 consecutive engine failures.")
                print("!! Check GET /api/v1/readiness and the backend logs (rate limit?).")
                aborted_at = i + 1
                break
        else:
            consecutive_errors = 0

        # Stay under the 8,000 TPM bucket. Skipped after the final query so pacing never
        # inflates the wall-clock of the run itself.
        if PACING_SECONDS > 0 and i < len(QUERIES) - 1:
            time.sleep(PACING_SECONDS)

    # Calculate final accuracy
    accuracy_pct = round((summary["answered"] / summary["total"]) * 100, 2)
    avg_latency = round(summary["total_latency"] / summary["total"], 2)

    summary["accuracy_percentage"] = accuracy_pct
    summary["avg_latency"] = avg_latency
    # Recorded so a future reader can tell a paced run from an unpaced one. `latency` and
    # `avg_latency` remain REQUEST latency only and exclude this sleep, so they stay
    # directly comparable with v1-v7.
    summary["pacing_seconds"] = PACING_SECONDS

    # Graded score alongside the legacy one -- never instead of it. Only a full run gets a
    # percentage, for the same reason _save() withholds accuracy_percentage from partials.
    graded = summarise(results)
    if len(results) != summary["total"]:
        graded["graded_percentage"] = None
    summary.update(graded)

    # A run containing ANY engine error is not a comparable measurement: the
    # denominator is intact but the numerator is contaminated. Flag it in the JSON so
    # a future reader cannot mistake it for a real data point.
    # The `len(results) == total` clause means a run that ends early for ANY reason
    # is invalid by construction -- not only one that trips the engine-error guard.
    # The 2026-09-25 run was killed while perfectly healthy at query 33/50.
    summary["valid"] = (summary["error"] == 0 and aborted_at is None
                        and len(results) == summary["total"])
    if not summary["valid"]:
        # "failed quer(y/ies)", not "engine failure(s)": on 2026-09-26 three HTTP 401s
        # (an expired JWT) were reported as engine failures in this summary line while the
        # per-query outcomes correctly said ERROR (401). Don't assert a cause here.
        summary["invalid_reason"] = (
            f"{summary['error']} failed quer(y/ies)"
            + (f"; aborted at query {aborted_at}/{summary['total']}" if aborted_at else "")
            + (f"; only {len(results)}/{summary['total']} queries completed"
               if len(results) != summary["total"] else "")
        )

    _save(results, summary, aborted_at=aborted_at, complete=True)

    print("\n" + "=" * 50)
    print(f"BENCHMARK COMPLETE")
    print(f"Answer rate (legacy): {accuracy_pct}% ({summary['answered']}/{summary['total']})")
    print(f"Graded:               {summary['graded_percentage']}% "
          f"({summary['graded_pass']}/{summary['total']}) -- checkable "
          f"{summary['checked_pass']}/{summary['checked_total']}, {summary['ungraded']} ungraded")
    print(f"Avg Latency: {avg_latency}s")
    print(f"Insufficient Data: {summary['insufficient_data']}")
    print(f"System Errors: {summary['error']}")
    print(f"Full results saved to {OUTPUT_FILE}")
    print("=" * 50)

    if not summary["valid"]:
        print("!! RUN INVALID -- DO NOT QUOTE THIS ACCURACY FIGURE")
        print(f"!! {summary['invalid_reason']}")
        print("!! Engine failures are NOT answers. Re-run once the backend is healthy;")
        print("!! on Groq's free tier the daily token budget (200k TPD) allows roughly")
        print("!! one full 50-query run per day, shared with all other LLM features.")
        print(f"!! There is ALSO an 8,000 tokens/MINUTE cap. This run paced at {PACING_SECONDS}s")
        print("!! between queries. The failure SHAPE identifies which limit was hit:")
        print("!!   intermittent, with some queries recovering -> TPM. Raise the pacing and")
        print("!!   retry the same day:  GRC_BENCH_PACING=30 python backend/tests/rag_benchmark.py")
        print("!!   sustained from one query onward, no recovery -> TPD. Needs a fresh day.")
        print("!! Limits are scoped to the whole Groq ORGANIZATION -- other projects on the")
        print("!! same account spend the same budget, and there is no TPD header to check.")
        print("=" * 50)
        sys.exit(1)

if __name__ == "__main__":
    try:
        _subset = subset_config()
    except ValueError as e:
        sys.exit(f"Bad subset settings: {e}")
    if _subset:
        run_subset(_subset)
    else:
        run_benchmark()
