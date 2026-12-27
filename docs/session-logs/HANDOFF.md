# GRC Command Center — Session Handoff (v1.5.0)

**Date:** 2026-12-27 (Sun, Groq used). **v15 is live on dev and on `main`** (PR #27 merged, `fdc33a3`; PR #26 merged,
`c211ccd`): two new prompt lines and a guard on the "verified reference" label, `core/rag_prompt.py`. The 11 before and 30
after calls ran the same day, 0 errors, passages identical on both sides (`audit_logs` 600–610 and 611–640).
**▶ Next: (1) a fresh session reads the 61 answers blind; (2) the owner settles its borderline cases; (3) only then is the
key opened and §6 of the draft scored; (4) full run (50 calls) Sat 2027-01-02, Mufasa off.** Row results are deliberately
not written down here until (3). Rollback: `git revert` of `de57d9b`; the old image is kept as
`grc_command_center-backend:pre-v15` until the verdict. The `test` stack is stopped.
First dated deadline: PyJWT **and** `orjson` removal, 2027-01-15 (T01, T03; keep LangSmith tracing off until then).
What happened on earlier dates: `SESSION.md` (newest first) and `task.md`. Date line compacted 2026-12-26.
**If this file starts accumulating update blocks again, rewrite it — do not append another.**

This is the **briefing**: current state and what to do first. The ledger with full history is
`task.md`; the narrative is `SESSION.md`.

---

## Where things stand

**Version 1.5.0.** TPRM complete (all tiers). RAG P3 Execution Monitor, Agent Registry de-stubbing,
the Interview Simulator Tier 1, and all honesty fixes are built and browser-verified. LLM is Groq
`openai/gpt-oss-120b`. **PII redaction is live on dev** (2026-10-04). **It was broken from
2026-10-26 22:11 UTC until the 2026-10-27 redeploy** (a yanked spaCy dependency pulled by an
unpinned rebuild; it failed closed, so every chat/interview answer was refused and nothing
leaked). Python packages are now hash-locked, so a rebuild can't do that again, and `/health`
reports `pii_redaction`.

**Baselines:**

| | Status | Last verified |
| --- | --- | --- |
| `smoke_test.py` (test stack, `:8002`) | **47/47** (stack rebuilt to `main` first) | 2026-11-15 |
| `smoke_test.py` (dev, `:8001`) | **47/47** (3 read-only risk-register checks added) | 2026-11-08 |
| `test_pii.py` (in the container) | **23/23** on dev | 2026-10-31 |
| `pytest` (from `backend/`) | **307 passed, 6 skipped** with `--ignore=tests/test_interview_sim.py` (its 12 Groq tests left out; v13.1's 2 new tests in). Last full run incl. Groq: 305/6 on 11-15 | 2026-11-22 |
| CI `unit` job (no stack, no secrets; `.github/workflows/security.yml`) | **260 passed, 1 skipped** (PII, run in the image job), 5 deselected (240 before v15's 20 prompt checks) | 2026-12-26 (local, v15 branch) |
| `test_image_hygiene.py` (`GRC_IMAGE=…`, `-m image`) | **5/5** in CI on a fresh build; `test_pii.py` inside that image **23/23**, no network | 2026-11-30 (PR #12) |
| RAG, citable | **42% → 92%** (v8, 46/50) | 2026-09-27 |
| RAG, latest full run | v12: legacy 96% (48/50), graded 96% (48/50), identical to v11 — **not citable as accuracy**; 3-v-3 verdict final 11-15 | 2026-11-08 / 11-15 |
| RAG, latest subset | v14 (GDPR text layer): 36/36, 6 GDPR questions × 3 before and after; Regulation chunks #28 1 → 7, #24 2 → 4, #25 7 → 8; #26 COMPLETE 3/3; row 6 tripped on #33 (unchanged source) → outcome C, kept (M1 (a)); no score | 2026-12-13 |
| Index | curated; GDPR text layer clean since v14: **145 files / 16,993 chunks**; backups of the before/after index in `C:\Users\efosb\grc-backups\` | re-ingested 2026-12-13 |

**How to quote the RAG figure:** *"42% → 92%"*. v11's 96% leaves 40 of 50 answers ungraded, and
the legacy figure counts #12's **extra item** (copied from a secondary guide) and #39's incomplete list as passes — see
`docs/reports/RAG_Benchmark_Report_v11.md`. v7's 90% was never valid. Never quote 90%.

**The live index is the `grc-faiss` Docker volume.** The April decoy `faiss_index/` folder that
used to sit in the repo folder was archived to the owner's workspace on 2026-10-25. If one
reappears, it's stale (OneDrive has restored deleted files here before). Known follow-up:
`backend/tests/create_snapshot.py` still copies that local path rather than the volume, so it now
fails loudly instead of silently snapshotting the wrong index.

---

> **The guided Vendor Risk walkthrough is still open** (TPRM, no Groq use), tracked in the owner's
> private workspace: add evidence notes to the 11 stage verdicts on the cloud-host vendor's
> "(corrected)" integration, then the second vendor. **Don't change TPRM code until it finishes.**
> The agreed fix list and order are in `SESSION.md` 2026-10-12.

## ▶ Benchmark: v15 merged and sampled 2026-12-27, blind reading next

Groq is **weekend-only**: the owner's other project spends the shared organisation budget on
weekdays. Weekdays are for drafting.

- **▶ v15** (`docs/refactors/Prompt_Precedence_Scope_v15_refactor.md`): two instructions added to the
  prompt (verified cards win over other passages; rules keep their scope, summaries included), plus a
  guard so no document or question can forge the "verified reference" label. **Sequential:** EXECUTE →
  11 before calls (old prompt) → code + tests → owner merges → 30 after calls, same day → full run
  (50 calls) at least 24 h later. Mufasa off on both days. Proposed: Sun 12-27, then Sat 2027-01-02.
  **Done 12-27:** everything up to the 30 after calls (draft §11). Reading kit and key are kept outside the repo.
  **Found while drafting:** #12's extra item was never invented; it is copied from a machine-translated
  ISACA Germany guide in the corpus (v9–v13 records corrected). The queued "list-only" wording would
  probably have failed. #17's Art. 6(3) error comes from our card (F1's edit), not the prompt.
  Rebuilding today's contexts from the index shows 39 of 50 unchanged since v12's full run.

- **✅ v14 executed and run Sun 2026-12-13** (`docs/refactors/GDPR_Text_Layer_refactor.md`, report
  `docs/reports/RAG_Benchmark_Report_v14.md`). Copy of the official GDPR PDF with a clean text layer
  (verified letter for letter per page), original in `Excluded Docs/`, index rebuilt (16,993
  chunks; non-GDPR chunks byte-identical). Regulation chunks in top 10: #28 1 → 7, #24 2 → 4, #25
  7 → 8. Gone: #24's garbled safeguard, #25's public-monitoring misattribution; new and correct:
  Art. 45/44 on #28, Art. 36 on #25. **Row 6 tripped on #33** ("as required by Recital 77", 2 of 3;
  same source chunk at the same position in all six contexts, so not caused by the change). **#24
  lost Art. 22(3)'s safeguards in 3 of 3** (an omission, outside row 6 as written; caused by the
  change: the Regulation displaced a secondary summary; ~~the 22(3) chunk falls just below the top
  10~~ corrected after M1: the safeguards chunk ranks 3,511th, see the v14 report). **Also found:** the 09-27 damage table was
  pypdf 6.5.0, not the index's 4.0.1; corrected with dated callouts.
- **✅ M1 decided (a), keep v14, 2026-12-13.** ~~(b) restore~~ not taken; `faiss_pre-v14_2026-12-13.tar`
  stays as the rollback point. **✅ v14.1 EXECUTED 2026-12-13 (no Groq, §12 of `GDPR_Art22_Card_refactor.md`):**
  Art. 22 card appended (8 entries), tests red → green, CI unit 235 passed, card clauses checked
  with pypdf 4.0.1 and poppler, fires for #24 only; dev + test rebuilt, **mapping hash `6d4052b2…`**
  (was `a45ad960…`), readiness 6/6 both; retrieval probe identical. Committed to PR #20.
  ~~▶ Owner: merge PR #20, then the run~~ **PR #20 merged (`6679328`); run 2026-12-13 23:37 EST**
  (`RAG_Benchmark_Report_v14.1.md`): 5/5, 0 errors; all three 22(3) safeguards **5 of 5** (was 0);
  "meaningful information" misattribution 2 → 0; **row 2a trips** in summaries: safeguards stated
  for every exception 3/5, Recital 71's explanation as an obligation 3/5, 22(4) widened 2/5 →
  **outcome C as written.** **✅ R1 decided (a), revert, 2026-12-13:** `fae0eec` (on PR #21), dev + test
  rebuilt, **mapping hash back to `a45ad960…`**, readiness 6/6 both. ~~▶ Owner: merge PR #21.~~ **Merged
  2026-12-14 (`d7dffe4`)**; `main` = dev = test hash `a45ad960…`.
  ~~▶ Next (weekday, no Groq): v14.2 draft~~ **✅ Drafted 2026-12-14**
  (`docs/refactors/GDPR_Art22_Card_v14_2_refactor.md`): v14.1's card with three edits only, each tied
  to a measured error family: E1, a sentence scoping 22(3) to (a)/(c) and pointing (b) to the
  authorising law (22(2)(b)); E3, 22(4)'s two Art. 9(2) points named verbatim (p38); E2, the Recital 71
  sentence removed (`audit_logs`: the card was the only source of "explanation", 0 of 3 v14 contexts,
  1 in each of 5 v14.1 contexts). Rows 2a (card-text) and 2b (paraphrase) now separate. Expected CI
  unit 240 (re-count at execution). ~~▶ Owner: Q1–Q4 + EXECUTE~~ **PR #23 merged 2026-12-14 (`a88cbe7`).
  ✅ EXECUTED 2026-12-18** (Fri, no Groq; draft §9): branch `rag/v14.2-art22-card`, data commit
  `e620406`; tests 7 red → green, 7 of 7 mutations caught, CI unit **240**; 13 of 13 clauses with
  pypdf 4.0.1 + poppler; fires for #24 only (0.896); **mapping hash `891ca4c5…`** repo = dev = test;
  readiness 6/6 both; retrieval probe byte-identical to v14's. Dev/test serve the card before merge.
  ~~▶ Owner: merge the v14.2 PR, then the weekend run~~ **PR #24 merged (`9a74e13`). ✅ RUN Sat
  2026-12-19** 11:24–11:27 EST, Mufasa off (`RAG_Benchmark_Report_v14.2.md`, draft §10): 5/5, 0
  errors; card verbatim in 5/5 contexts, retrieved part = v14's; row 1 **5 of 5**; E2 **0** (was 3),
  E3 **0** (was 2), E1 **1** (was 3; s1); leads: 22(1) as objection 1, information exception
  miscited 1; row 3 0. **Outcome A on the reading stated; s4's summary is borderline E1 (counted:
  2 of 5 → C).** ~~▶ Owner: W1~~ **✅ W1 decided (a), 2026-12-19: s4 not E1, outcome A, card kept
  (hash `891ca4c5…`).** ~~▶ Owner: merge PR #25~~ **merged 2026-12-19 (`49cf323`).** Groq probe now reports a **100-request daily limit**
  (1,000 before; tokens/min unchanged); confirmed on Groq's public limits page 2026-12-26 (also 10
  requests a minute, was 30).

- **✅ v13.1 run Sat 2026-12-05** (`docs/reports/RAG_Benchmark_Report_v13.1.md`). 10/10, 0
  errors; the conformity-assessment error family **0 of 10** (was 2 of 6), #16 COMPLETE 5/5, no new
  error in the changed sentences → **outcome A**. 4 of 5 #17 answers now give the Art. 43 routes
  correctly. **Last Groq call ≈ 13:14 EST 12-05** (draft's estimate ≈ 35k tokens; Groq has no
  daily-usage header, so not measured).
- **✅ F1 decided (a), 2026-12-05** (owner, after merging PR #15): keep v13.1; the 6(3) card edit
  gets its own draft after v14, with the new-error row's scope stated explicitly. The finding:
  ~~**▶ Owner: F1.**~~ Outside the change's scope as written: #17 s2/s3 summary lines turn Art. 6(3)'s
  exception into a condition ("provided it presents a significant risk"), bodies correct; and the
  card's unchanged 6(3) sentence omits the profiling override and 6(4). Read broadly, row 4 would
  trip (2 of 5), but a revert wouldn't touch 6(3). Recommended **(a)**: keep v13.1, queue a
  one-variable 6(3) card edit after v14. (b): leave it for v15 to measure. (c): read row 4
  broadly and revert (not recommended).
- **Next run:** v15 (top of this section).

- **✅ v12 final 2026-11-15** (outcome C, 3 of 3 both sides; `RAG_Benchmark_Report_v12.md`).
- **✅ v13 run Sat 2026-11-21** (`docs/reports/RAG_Benchmark_Report_v13.md`; draft
  `Golden_Reference_Correction_refactor.md` §11). 5 × 3 subset, 15/15, 0 errors; golden blocks per
  question unchanged and carrying the corrected text. **Every pre-registered card error gone in 3
  of 3; #16 COMPLETE 3/3 → checklist outcome A.** No percentage moves (ungraded questions).
  **Last Groq call ≈ 14:20 EST 11-21.**
- **✅ D5 decided (a), 2026-11-21: keep v13.** #17 s1 and #16 s3 said every high-risk system is
  assessed by a notified body / third party (Art. 43(2): none for Annex III points 2–8); the card
  is silent on who does the assessment.
- **✅ v13.1 EXECUTED Sun 2026-11-22** (owner "Execute"; E1–E3 as recommended),
  `docs/refactors/Risk_Tiers_Conformity_refactor.md` §9: four sentences from Art. 43(1)–(3) and
  16(f) replace one in `EU_AI_ACT_RISK_TIERS`. New test red → green; full pytest (no Groq interview
  tests) 307 passed / 6 skipped; **both backends rebuilt, mapping hash `a45ad960…`**, readiness 6/6
  (test stack was stopped since 11-15, now back up). Committed to **PR #11's branch** (one merge
  for v13 results + D5 + v13.1). No Groq used on 11-22.
- ~~**▶ 1. Owner: merge PR #11** in the browser.~~ **Merged 2026-11-23** (`598f8b8`); `main`, dev and test all hash `a45ad960…`. **✅ Ran Sat 2026-12-05** (moved from 11-28; see top of section): pre-flight
  (checkout = `origin/main`, repo and container hash `a45ad960…`, readiness, Groq probe), run
  `GRC_BENCH_ONLY=16,17 GRC_BENCH_REPEAT=5 GRC_BENCH_LABEL=v13_1_after` (10 calls, ≈ 35k tokens),
  read against draft §5 (error pooled over 10 must be 0) → `RAG_Benchmark_Report_v13.1.md`.
  ~~Sequential: 2 needs 1. Until the merge, the running containers serve a card that isn't on `main`
  yet (they were built from the PR branch).~~ **No image or runtime change before this run** (the
  post-Saturday queue in the pipeline section below waits for it).
- **Found, pre-existing:** #21 lists Art. 100's EDPS fines on Union institutions (€1.5M / €750k)
  as general fines in 9 of 9 samples since v12, and omits Art. 99(5) (€7.5M / 1 %). Not v13's
  variable; queued after v14.
- **Then, sequential (one variable per run):** ~~**v13.1** run~~ (done 12-05) → ~~**v14** GDPR
  PDF re-extract + re-ingest~~ (run 12-13, kept) → ~~**v14.1** Art. 22 card (#24)~~ (run 12-13, outcome C, reverted) → ~~**v14.2** reworked card~~ (run 12-19, kept) → **v15** prompt: precedence + scope (drafted 12-26) → #21 penalties / #49 checkable grade (D3) /
  F1's 6(3) card edit if (a).

## ▶ Linked data model: Phase 1 (risk register) EXECUTED 2026-11-08

`docs/refactors/Risk_Register_refactor.md` §10. New **Risk Register** terminal (viewer+): entities,
risks (5×5, bands, derived status, review dates), hash-chained `risk_events` (6th protected table),
owner acceptance recorded by an admin who didn't propose it. The dev register is **empty** (smoke is
read-only on it by design). **Owner next:** enter practice-scenario risks as the acceptance test.
**Added 2026-11-16 (planning only):** blueprint §2a, control assessment on every risk (control → design/operating
assessment → evidence; deficiency type on issues); owner's decision 4 pending. Rides on Phases 2, 3 and 5.
Then Phase 1b (gap → risk) after the Vendor Risk walkthrough. The three pre-existing issues found
there were **fixed the same night** (`Client_Export_Hardening_refactor.md`): export formula guard on
every CSV (TPRM export touched, export function only), viewer lands on the Risk Register, safe
retries (writes never resent), readable errors, and uploads/exports now survive a 15-minute idle.

## ▶ DevSecOps pipeline: Phase 0 DONE 2026-10-27; Phase 1 EXECUTED 2026-11-30 (PR #12); Phase 2 next

`docs/refactors/DevSecOps_Pipeline_refactor.md`. Phase 0 (owner's go, 2026-10-26): hash-locked
Python deps (`requirements.in` → `requirements.txt`, compiled with `uv` inside python:3.11-slim;
command in the `.in` header), digest-pinned base images, both models baked at pinned revisions with
`HF_HUB_OFFLINE=1`, multi-stage backend build, `cap_drop: [ALL]` + `no-new-privileges`, IPv4
healthchecks (the frontend is healthy for the first time since the change), integration/image test
markers, and 17 new policy/hygiene tests (red-verified). The same-day review added `init: true`
(zombie processes blocked container stops) and made `/health` follow live redaction calls, not
just the start-up probe (§11 rows 25–28). Both stacks redeployed on it. Findings
during execution, including the PII outage: §11 rows 15–24.

**Next:** 1 and 2 are done (PR #12 merged 2026-11-30). **3 and 4 are independent of each other;
3's items are unblocked** (Saturday's run is done, 12-05); ~~the nginx bump is the first deadline
(12-15)~~ ~~the deny-list (12-31)~~ **nginx and deny-list done 12-05; PyJWT (2027-01-15) is now the first deadline**. 4 can start any
weekday.
1. ~~D1a~~ **DONE 2026-10-28.** The AI now acts on GitHub as **`Grcbot2026`** (write, not admin;
   classic token, regenerated 2026-11-01, **expires 2027-01-31**). The owner's admin login is gone from this machine (**logged out 2026-11-01**), so
   the owner approves, merges and changes settings **in the browser**. Commits from this clone
   carry the bot's identity. **Until Phase 2's branch protection is on, nothing enforces "no
   direct pushes to `main`" yet: the AI pushes branches and opens PRs only.** Why classic, not
   fine-grained: pipeline draft §11 rows 29–31.
2. ~~**EXECUTE Phase 1**~~ **EXECUTED 2026-11-30** (owner's go; D6a, D7a): **PR #12**, all 10 checks
   green on GitHub (image job 11m39s). Draft §12 rows 32–50: gitleaks + custom password rule
   (defaults caught 1 of 4), 33 history findings ignored by fingerprint (`.gitleaksignore`; the JSON
   baseline would have needed the owner's email), every CRITICAL blocks unless accepted with an
   expiry (`docs/security/accepted-findings.md`). E3: 13 bad changes red for the right reason
   locally; on GitHub, throwaway PR #13 went red on `secrets` and `unit`, closed unmerged.
   E4: Trivy 0.76.2's Sigstore signature verified. ~~Owner: merge PR #12~~ **merged 2026-11-30
   (`cf980bb`)**; first `main` run 7/7 green. **E5 (row 54):** both attestations name `grc-backend`
   at the Docker image ID CI built (`sha256:9980f2f7…`), logged in Sigstore; the laptop's image ID
   differs, as expected (they prove what CI built, not what runs locally). Open for Phase 2: the
   frontend image is scanned but not attested.
3. **Dated by the register (each expiry turns CI red if missed), unblocked since the 12-05 run:**
   - ~~**by 2026-12-15:** bump the `nginx:alpine` digest (frontend CRITICAL `brotli-libs`, row 47);~~
     **DONE 2026-12-05** (`Frontend_Base_Digest_refactor.md`, row 55): nginx 1.31.10, 0 CRITICAL,
     register T02 closed, dev frontend rebuilt. 13 HIGH remain (base image) → dependency draft.
     Small follow-up found: `backend/.pytest_cache/` leaks into locally built backend images
     (`.dockerignore` matches it at the root only); use `--no-deps` for single-service rebuilds;
   - ~~**by 2026-12-31:** add the two public historical passwords to the startup deny-list;~~
     **DONE 2026-12-05** (`Deny_List_Completion_refactor.md`, row 56): failing test first (holds
     the history inventory as fingerprints), list 5 → 7, register rows → 2027-11-30, dev backend
     rebuilt (`--no-deps`), no seeded account matched. Follow-up found: the startup account scan
     had **no test and no recorded firing**; **done 2026-12-06** (`Account_Scan_Test_refactor.md`,
     row 57: unit tests + one real firing on the test stack);
   - **by 2027-01-15:** PyJWT replaces `python-jose` (CRITICAL, no fix; row 36);
   - dependency-remediation draft: 32 HIGH-with-fix Python + 8 npm (`python-multipart` path
     traversal first), Node 20 EOL (rows 35, 44); then HIGH-with-fix becomes blocking (D6a).
4. **EXECUTE Phase 2** (Dependabot, branch protection, CODEOWNERS, SECURITY.md, private
   vulnerability reporting, non-provider secret patterns) — owner approves each setting.
   **Proof it's needed (2026-11-01):** PR #2 was merged from a browser still signed in as the bot,
   and GitHub allowed it. Branch protection must require the owner's approval before a merge.
   Also (§12): make the PR #12 checks required, the code-scanning merge rule for CodeQL, and the
   owner checks in the browser whether Dependabot alerts are on (the bot can't see it).
5. ~~Saturday's security change then goes through the pipeline as its first gated PR.~~ Phases 1–2
   weren't done midweek, so it went in as an ordinary bot PR on 2026-10-31 (its tests run locally).

**Rebuild note:** a cold backend build now takes ~10 min on this connection (pip downloads ~3 GB
of wheels; `--retries 10` and a BuildKit cache mount make it survive and speed up repeats). A
changed `requirements.txt` hash must match, or the build stops.

## ▶ 0. Verify the 2026-10-25 security hardening (Saturday's Groq pass)

**Executed 2026-10-25** (`docs/refactors/Security_Hardening_refactor.md`): loopback-only ports,
secrets out of images, required secrets in compose, fail-closed startup, login throttling, password
policy, no credentials in tests, and every exposed secret rotated. Everything verifiable without
Groq passed (see that file's table). **Still to run, in this order, on a day with Groq budget:**

1. `pytest tests/test_interview_sim.py` (from `backend/`) → 12 pass.
2. `smoke_test.py` on the test stack → **44/44**, then on dev (`GRC_TEST_BASE=http://localhost:8001`) → **44/44**.
3. `test_pii` in the dev container → **23/23** (procedure in its docstring; `chmod` first, since
   the backend now drops all capabilities).

**✅ All three ran green on 2026-10-31** (with the security change below): pytest 186/6 with nothing
deselected, smoke 44/44 on both stacks, `test_pii` 23/23 on dev.

**What changed for anyone running things:** ~~all secrets live in the repo-root `.env`~~ **since
2026-10-31 the secrets live outside OneDrive, found through `COMPOSE_ENV_FILES`** (MEMORY.md).
`backend/.env` is gone. Tests and the benchmark read passwords via `backend/tests/_creds.py`;
nothing is hard-coded. The stack answers on `127.0.0.1` only. Five wrong logins pause that username
for 15 minutes.

### Done 2026-10-25

- **v11 ran clean. Criterion ("no grade changes") not met, by design.** #39 COMPLETE → INCOMPLETE:
  v10's pass had retrieved a removed personal file (`audit_logs`). 1/50 v10 answers touched one;
  0/50 in v11. Files stay removed. Report `RAG_Benchmark_Report_v11.md`.
- **`fa6ee8d`**: a stray April SQLite file was tracked (slash-anchored ignore rule). Untracked;
  `*.db` now ignored anywhere.
- **Open, undecided:** #39's check uses withdrawn 800-61 **r2**'s four phases; the corpus also has
  **r3** (CSF 2.0 structure, no such phase names). Re-word the query/check, or keep r2 as the
  definition. It's a one-variable change, so it gets its own run, after v14.

### Decided 2026-10-12 (Efosa: "go with the recommendation"): all three, one variable per benchmark

Each one still gets its own draft first and waits for EXECUTE (GOVERNANCE.md). They queue **after**
§0's verification. The order is sequential because each benchmark should measure one change:

- **v12: remove the v6 entries' exact-wording triggers** (they also fire on #17/#21). Code-only,
  no re-ingest. **Expect #16/#19/#49 to drop:** their passes were inflated by design. The
  citable "42% → 92%" is v8's historical result and is unaffected.
- **v13: re-extract or replace the damaged GDPR PDF** ("purpose" 0 intact / 261 broken; *corrected 2026-12-13: measured with the wrong pypdf; see `GDPR_Text_Layer_refactor.md` §1.2*), then
  re-ingest (~36.5 min). This affects every GDPR query, not just #26.
- **v14: tell the model to list only what a golden mapping lists** (the cure for #12's ~~invented~~
  extra item; the grader only measures it). *Now v15, reworded: see the top of the benchmark section.*

---

## The rest of the queue — independent of each other, except where noted

**0b. ~~Remove three personal (non-GRC) files from the corpus~~ — DONE 2026-10-25 (v11).**

**0a. PII redaction — DONE, live on dev 2026-10-04.** Rebuilt `backend frontend` (~10 min: pip
cache had been evicted; spaCy `lg` downloaded fine). Verified on dev: `test_pii` 21/21; live chat
with a made-up name/email/phone → `redactions: {PHONE_NUMBER:1, EMAIL_ADDRESS:1, PERSON:1}`;
`audit_logs.query` stored `[PERSON] ([EMAIL_ADDRESS], [PHONE_NUMBER])`, **0** rows with the
originals. Dev smoke 43/44 at deploy (Groq TPM inside the smoke test); 44/44 after `Smoke_TPM_Pacing_refactor.md`. Execution record: `docs/refactors/PII_Redaction_refactor.md`.
Groq **Zero Data Retention** enabled 2026-09-29 (org-wide).

**1. ~~Golden Mapping for the enumeration queries — #4, #12, #18, #26.~~ DONE — executed
2026-09-27, measured by v9 2026-10-04 (3 of 4; follow-ups are §0 a/b).** Root cause it addressed:
1000-char chunking shatters multi-page enumerations. **Do not re-diagnose #18 as a retrieval bug**
— disproved, `RAG_Benchmark_Report_v7.md` §Correction.

**2. Acquire an authoritative NIST CSF ↔ ISO 27001 crosswalk** (NIST Informative References) for
query #36. Corpus gap, not a code fix. Until then, refusing is correct.

**3. Decide A/B/C on audit-write failure.** `except Exception` still swallows unknown audit
failures. Options in `AuditLog_NulByte_refactor.md`; **B recommended** (return
`audit_logged: false`). Response-schema change — needs its own draft.

**4. Minimum-content/quality filter before re-ranking.** ~30% of #18's context budget went to a
mojibake sponsors page and two sub-150-char stubs. Length threshold + non-ASCII-ratio guard.

**5. Corpus authority review — user-led, human judgement.** Supported by the 2026-09-26 diagnosis
(#6: secondary docs displaced the actual standard). Caveat: a removal can expose an enumeration
weakness it was masking (#26), so benchmark after each removal. Re-run the name heuristic first
(its 33-of-158 count predates the refresh). Re-ingest is ~36.5 min.

**6. Frontend component test harness** (Vitest + RTL). Zero frontend component tests exist.
Touches `package.json`; needs its own draft.

**7. Interview Simulator Tier 2** — only on a specific pull toward it.

**Lower priority:** migrate `diagnose_rag.py` / `validate_diagnostic.py` off the dead Gemini key —
the calibrated judge is the only way to grade the 43 unchecked answers, so this rises if §0's
rule-based check proves too coarse. `ChatGroq(max_retries=2)` can fire three calls per throttled
query.

**Standing recommendation, not a queued item:** this is a *progressive* project. The known gaps
versus real GRC tools (no live infrastructure integration, no multi-tenancy/SSO, single-process, no
frontend tests) are priced in — don't re-raise them as new findings.

---

## Running a benchmark (when one is next needed)

The procedure that worked on 2026-09-27, first try:

1. **Groq budget is organization-wide: 200,000 tokens/day; one run costs 77–100% of it.** Confirm
   nothing else Groq-backed will run. **Confirmed 2026-09-28: `mufasa_backend` is in the SAME Groq
   organization** — a different key (SHA-256 fingerprint), but one ~90-token probe per key showed a
   shared counter (`x-ratelimit-remaining-requests` 999 → 998, reset timer 1m26s → 2m52s). So
   **every benchmark needs Mufasa's AI analysis paused**, which is Efosa's call. Mufasa reports its own
   daily Groq spend at `GET localhost:8000/api/admin/costs` inside `mufasa_backend`; subtract it from
   200k for a rough "left today" (the only estimate available, as Groq has no TPD header). No other
   container has a Groq variable (re-checked 2026-09-28, 18 containers).
2. **Pre-flight:** `x-ratelimit-remaining-requests` near **100** (1,000 until 2026-12-19; a one-word probe from inside
   `grc-backend` costs ~80 tokens).
3. **Launch detached:**

   ```powershell
   $env:PYTHONUTF8 = "1"
   Start-Process -FilePath python `
     -ArgumentList "-u", "backend/tests/rag_benchmark.py" `
     -WorkingDirectory "C:\Users\efosb\OneDrive\Desktop\GRC Inspector\GRC_Command_Center" `
     -RedirectStandardOutput "bench_run.log" -RedirectStandardError "bench_run.err" -NoNewWindow
   ```

   ~21 minutes at 22 s pacing. Results save after every query; the JWT refreshes every 10 min.
4. **Nothing else Groq-backed, and nothing CPU-heavy, for the duration** — the re-ranker runs on
   the host CPU.
5. **Archive** `rag_benchmark_results.json` → `docs/reports/rag_benchmark_results.vN_<change>.json`
   and **spot-check every flipped query's answer text** before writing the report. That is what
   caught #12 and #4 on v8; the summary numbers alone would not have.

---

## Quick status commands

```powershell
docker compose -f docker-compose-v2.yml ps
docker compose -f docker-compose.test.yml ps
$env:PYTHONUTF8=1; python backend/tests/smoke_test.py   # expect 47/47 (hits :8002)
cd backend; python -m pytest -q; cd ..                   # expect 305 passed, 6 skipped (Groq tests incl.) -- MUST run from backend/
python scripts/rescore_benchmarks.py                     # re-grade all archives, zero tokens
Invoke-RestMethod http://localhost:8001/api/v1/readiness # dev stack health, read-only, safe anytime
```

**Notes:**

- Backend source is **not** bind-mounted. Any change to `backend/` needs
  `docker compose -f docker-compose-v2.yml up -d --build backend` (~20 s warm, ~15 min if the pip
  layer cache has been evicted). The test stack needs the same via `docker-compose.test.yml`.
- Healthchecks probe `127.0.0.1`, never `localhost` (which resolved to IPv6 and kept
  `grc-frontend` "unhealthy" until 2026-10-27); `test_repo_policy.py` enforces it.
- `/health` includes `pii_redaction`: `loading` for ~1–2 min after a start, then `healthy`. Anything
  else means chat and interviews are refusing every request.
- `smoke_test.py` / `pytest` target `:8002` by default. For the dev stack set
  `GRC_TEST_BASE=http://localhost:8001` first.
- `smoke_test.py` calls `/chat` three times (~9k Groq tokens). Don't run it on a benchmark day.
- This repo is the one deliberate exception to the workspace's "local-only" rule: public remote
  `EfosaAbbe-GRC/GRC-Command-Center`. Since 2026-10-28 the AI commits as the bot `Grcbot2026`
  on a branch and opens a PR; the owner merges in the browser (corrected 2026-11-21: this line
  still said "straight to `main`").
