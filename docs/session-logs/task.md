# GRC Command Center — Active Task Board (v1.4 Sprint)

**Created:** 2026-07-18 | **Supersedes:** RAG Diagnostic checklist of 2026-05-24 (all phases complete — see `diagnostic_results.v1_uncalibrated.json` & `NIST_Gap_Analysis_Report.md`)

---

## 2026-12-13 — v14 GDPR text layer: executed and run, outcome C as written; M1 = (a) keep

- [x] Draft `GDPR_Text_Layer_refactor.md`; damage measured on the live index first (13.4 % of tokens are fragments under pypdf 4.0.1; "supervisory authority" 0 intact / 447 broken). **The 09-27 table was pypdf 6.5.0** → dated callouts added (09-27 draft, this file's Decision 3, HANDOFF, SESSION).
- [x] Owner "Execute as recommended" (L1–L5); Mufasa off. Index backed up before and after (`C:\Users\efosb\grc-backups\`).
- [x] Copy made + verified by `scripts/reextract_pdf_text_layer.py` (pypdf 4.0.1: 88 pages, letters/digits identical per page; negative control refused). Original → `Excluded Docs/`.
- [x] Re-ingest: 145 files, 0 errors, 16,993 chunks. Row 1: 0 broken forms. Row 2: non-GDPR chunks identical. Row 3: probe = `audit_logs` 18/18 twice.
- [x] Runs `v14_before` / `v14_after` (6 GDPR questions × 3): 36/36, 0 errors. Regulation chunks #28 1 → 7, #24 2 → 4, #25 7 → 8; #26 COMPLETE 3/3.
- [x] Report `RAG_Benchmark_Report_v14.md`; archives + both probe outputs in `docs/reports/`.
- [x] **Owner: M1 → decided (a) keep, 2026-12-13** ("go with your recommendation and fix #24 safeguard gap as its own change"). Was: (a) keep v14 (recommended) or (b) restore. Row 6 tripped on #33 (Recital 77 misattribution, unchanged source); #24 lost Art. 22(3)'s safeguards 3 of 3 (omission, caused by the change).
- [x] #24 Art. 22(3) gap: measured (the safeguards chunk ranks 3,511th, not "just below the cut"; correction in the v14 report) and drafted as **v14.1**, `GDPR_Art22_Card_refactor.md`; two accuracy passes (12 corrections, dated); **EXECUTED 2026-12-13** (no Groq): card appended, tests 235, fires #24 only, dev + test hash `6d4052b2…`; committed to PR #20.
- [x] ~~Owner: merge PR #20~~ merged 2026-12-13 (`6679328`). v14.1 run 23:37 EST: 5/5; safeguards 5 of 5 (fixed); misattribution 2 → 0; **row 2a trips** (E1 3/5, E2 3/5, E3 2/5) → **outcome C as written**. Report `RAG_Benchmark_Report_v14.1.md`.
- [x] **Owner: R1 → decided (a) revert, 2026-12-13.** `fae0eec`; dev + test rebuilt, hash back to `a45ad960…`, readiness 6/6, unit 233.
- [x] ~~Owner: merge PR #21~~ merged 2026-12-14 (`d7dffe4`); `main` = dev = test hash `a45ad960…`.
- [x] **v14.2 draft** 2026-12-14: `GDPR_Art22_Card_v14_2_refactor.md` (three edits to v14.1's card, one per error family E1–E3; rows 2a card-text vs 2b paraphrase; expected unit 240).
- [x] **v14.2 EXECUTED** 2026-12-18 (Fri, no Groq; owner's QA request, then "Yes go ahead": Q1–Q4 as recommended, Recital 71 test narrowed to the card text + citations). Branch `rag/v14.2-art22-card`, data commit `e620406`; 7 red → green, 7 of 7 mutations caught; CI unit **240**; 13 of 13 clauses with pypdf 4.0.1 + poppler; fires for #24 only; mapping hash **`891ca4c5…`** repo = dev = test; readiness 6/6 both; retrieval probe byte-identical. Draft §9.
- [x] **v14.2 PR #24 merged** by the owner (`9a74e13`, 2026-12-19).
- [x] **v14.2 RUN** Sat 2026-12-19 11:24–11:27 EST (#24 × 5, Mufasa off): 5/5, 0 errors; row 1 5 of 5; E2 0, E3 0, E1 1 (s1) → **outcome A on the reading stated**; s4 borderline E1 (counted → C). `RAG_Benchmark_Report_v14.2.md`, archive in `docs/reports/`. Groq now reports a 100-request daily limit (was 1,000).
- [x] **W1 decided (a)** 2026-12-19 ("i will go with your recommendation"): s4 not E1, **outcome A, card kept** (hash `891ca4c5…`).
- [x] ~~Owner: merge PR #25~~ merged 2026-12-19 (`49cf323`).
- [x] **v15 DRAFTED** 2026-12-26 (no Groq): `Prompt_Precedence_Scope_v15_refactor.md`. Two prompt instructions (verified cards take precedence; rules keep their scope) + a label guard. Baselines on today's exact context, from `audit_logs`: #12 4 of 4, #49 3 of 3, #33 2 of 3. Limits confirmed on Groq's page: 10 a minute, 100 a day, 200k tokens a day.
- [x] **Record corrected:** #12's item isn't invented; it is copied from a machine-translated ISACA Germany guide (5.2 e = the policy, listed twice). Dated notes in the v9–v13 reports and the grader draft; grade unchanged. Code comments follow at v15's execution.
- [x] **v15 second look** 2026-12-26 (owner's request, before approval): label guard beaten by a nested label, precedence wording too strong for abridged cards, row 2's limit too loose, no rule for failed calls. All fixed in the draft (§10); prototype 19 of 19, guard changes 0 of 16,993 chunks. Expected CI unit now 260.
- [x] **Owner: O1 → (a), 2026-12-26** (`Orjson_CVE_refactor.md`): CVE-2026-120506 accepted until 2027-01-15 as T03, on PR #26. Condition: LangSmith tracing stays off.
- [ ] **Remove `orjson` with the PyJWT change, by 2027-01-15** (T01 and T03 expire that day and CI goes red): drop the unused `langchain`, leave `orjson` out of the lock.
- [x] **Owner: v15 P1–P4 as recommended + EXECUTE, 2026-12-26.** Conditions: PR #26 merged, Mufasa off.
- [x] **v15, Sun 12-27:** PR #26 merged (`c211ccd`) → 11 before calls → dev rebuilt → PR #27 merged by the owner (`fdc33a3`) → 30 after calls. 41 of 41 answered, 0 errors, passages identical on both sides.
- [x] **v15 blind reading** 2026-12-27/28: 61 answers, 20 borderline questions ruled by the owner, marks frozen, key opened → **outcome C** (row 1 met; row 2 6 → 8 of 10; two regressions). `RAG_Benchmark_Report_v15.md`.
- [x] ~~v15 full run Sat 2027-01-02~~ cancelled: nothing left to test.
- [x] **Owner: revert v15, 2026-12-28.** `005bb4e` on `rag/v15-run`; dev rebuilt, old instructions confirmed, CI unit 240.
- [ ] **▶ Owner: merge the v15 revert PR** (`main` still has v15 until then). Then remove the `pre-v15` image tag.
- [ ] **Grader:** check bullets as list items on #12 (it passed `audit_logs` 608, which lists the extra "guideline" as a bullet). Tests first; re-grade the archives and note any change.
- [ ] **v15.1 draft:** precedence only, no "that list is complete", guard included, length as a row, new errors confirmed on fresh samples.
- [ ] Lead for the corpus authority review: `Implementation Guide ISO 27001.pdf` is a machine translation that renames the policy "guideline" (263 chunks).
- [ ] Art. 5 qualifiers (`GDPR_ART5_PRINCIPLES`, L3), own change.
- [ ] Small: join line-end soft-hyphen breaks in the re-extract script (38 remain), re-ingest.
- [ ] Next pre-registration: split "new error, source changed" from "new error, source unchanged"; say whether omissions count.
- [ ] Leads for the next full run: #21 now retrieves one GDPR chunk (end of Recital 147, start of 148 on fines); #35 one chunk swapped.
- [ ] Weekday job: corpus-wide text-layer scan with pypdf 4.0.1 (EU AI Act PDF has the same defect class).
- [x] Owed record fixes: PR #19 merged 2026-12-06 (`1a62b73`); PR #17's merge was already recorded.

## ✅ 2026-12-05 — v13.1 run: outcome A (error family 0 of 10; #16 COMPLETE 5/5)

- [x] Pre-flight: checkout = `origin/main` (`b14c329`), mapping hash `a45ad960…` repo = container, readiness 6/6, Groq 999/1000.
- [x] Run `GRC_BENCH_ONLY=16,17` × 5: 10/10, 0 errors. `audit_logs` 544–553: new sentence in 10/10 contexts; #16 one block, #17 two.
- [x] Checklist (draft §5): row 1 **0 of 10**, row 3 **5/5**, row 4 **0** → **outcome A**. Row 2: 4 of 5 #17 answers give the Art. 43 routes, all correct. `RAG_Benchmark_Report_v13.1.md`; archive `rag_benchmark_repeats_v13_1_after.json`.
- [x] **Owner: F1 → decided (a), 2026-12-05.** Queued after v14: 6(3) card edit, own draft, tests first, new-error scope stated. Was: #17 s2/s3 summary lines invert Art. 6(3) (2 of 5, bodies correct; outside row 4's scope as written — read broadly it would trip, but a revert doesn't touch 6(3)); the card's 6(3) sentence omits the profiling override + 6(4). Recommended (a): keep v13.1, queue a one-variable 6(3) card edit after v14. (b) leave for v15; (c) revert.
- [x] ~~Owner: merge **PR #15**~~ Merged 2026-12-05 (`4a550a7`, owner's account).
- [ ] Queued after v14: **6(3) card edit** (F1 (a)).
- [ ] Next pre-registration: state whether the new-error row covers only the changed sentences or any new error in answers that got the changed card, with a threshold for each.

## ✅ 2026-11-30 — DevSecOps pipeline Phase 1 EXECUTED (PR #12, merged 2026-11-30)

- [x] Draft re-verified against the repo (§12 rows 32–40), same-day QA pass (rows 41–47, six claims corrected in place), executed (rows 48–50). Owner's go: D6a (two acceptances), D7a.
- [x] Red first: 2 new test files (26 tests) red on 6/6 real-file checks, then 26/26; CI unit command 216 passed / 1 skipped / 5 deselected.
- [x] PR #12: all 10 checks green (secrets, unit, sast ×2, deps, frontend, image incl. hygiene 5/5 + PII 23/23 in the image).
- [x] E3: 13 bad changes red for the right reason locally (controls green); throwaway PR #13 red on `secrets` + `unit` on GitHub, closed unmerged, branch deleted.
- [x] E4: Trivy 0.76.2 Sigstore signature verified (negative control rejected).
- [x] Owner merged PR #12 (`cf980bb`); first `main` run 7/7 green. E5: attestations name `grc-backend` at the CI-built image ID `sha256:9980f2f7…` (draft §12 row 54); laptop image ID differs, as expected.
- [ ] Phase 2 question: attest the frontend image too (scanned, not attested today).
- [x] ~~By 2026-12-15: nginx digest bump~~ **DONE 2026-12-05** (owner "Execute", G1–G3): nginx 1.31.10, CRITICAL gate red→green, T02 → Closed list, dev frontend rebuilt + verified. `Frontend_Base_Digest_refactor.md`, row 55.
- [x] PR #16 merged 2026-12-05 (`6589398`, owner's account). Owner's QA pass the same day: corrected the backend comparison (first run against the db-migrate image by mistake; same result) and, on the owner's go, `Dockerfile.frontend` line 2, which said "Dependabot proposes bumps" though no `dependabot.yml` exists yet (Phase 2).
- [x] PR #17 (that comment fix) merged 2026-12-05 (`3ded01b`, owner's account); `main` run 7/7 green.
- [ ] Small follow-up (own change, red test first): `**/.pytest_cache/` in `.dockerignore` (local backend builds copy `backend/.pytest_cache/`).
- [x] ~~By 2026-12-31: deny-list~~ **DONE 2026-12-05** (owner "Execute", H1–H3): inventory 6 values, 2 missing; new fingerprint test red → green (3 files 81 passed); list 5 → 7 (plain strings, H1); dev backend rebuilt `--no-deps`, readiness 6/6, no `PUBLIC_PASSWORD_DETECTED`, no account flagged (H2); test-stack image rebuilt; register G03/G04/G08/G13/G14 → 2027-11-30 (H3). `Deny_List_Completion_refactor.md`, row 56. Branch `security/deny-list-completion`.
- [x] ~~Owner: merge the deny-list PR~~ PR #18 merged 2026-12-05 (`e54bb3b`, owner's account).
- [x] ~~Owner's call: a unit test for the startup account scan~~ **DONE 2026-12-06** (owner "Execute", J1–J2): extracted to `flag_public_password_accounts`, 10 tests red → green, 5 mutations each red; positive control on the test stack (event 2840, viewer flagged, restored, logs in); dev rebuilt `--no-deps`, no event. `Account_Scan_Test_refactor.md`, row 57. Branch `security/account-scan-test`.
- [x] Pre-merge review (owner's request) found one gap: an empty account list left every test green. **K (a) executed 2026-12-06**: the scan fails closed unless it sees each seeded account once; red → green (3 files 95 passed, CI unit 233), 4 mutations red; test stack: normal boot passes, broken lookup refuses to start; dev rebuilt, no event. Draft §7–§8, row 58.
- [x] ~~Owner: merge PR #19.~~ Merged 2026-12-06 (`1a62b73`, owner's account); `main` run green.
- [ ] By 2027-01-15: PyJWT replaces `python-jose` (row 36).
- [ ] Dependency-remediation draft (32 HIGH-with-fix Python, 8 npm, Node 20 EOL); then HIGH-with-fix blocks.
- [ ] Phase 2 (branch protection + required checks, code-scanning rule, CODEOWNERS, Dependabot, SECURITY.md).

## 2026-11-16 — Linked data model §2a: control assessment (planning only)

- [x] §2a drafted: risk → control links with design/operating assessment, evidence required for "effective", `deficiency_type` on issues, reporting tier in Phase 4.
- [ ] Owner: decision 4 (approve §2a; no interim free-text controls field).

## ✅ 2026-11-08 — Linked data model Phase 1: risk register EXECUTED

- [x] Blueprint drafted (`Linked_Data_Model_refactor.md`); Phase 1 drafted, re-assessed (9 corrections), executed red → green.
- [x] Dev deployed: readiness 6/6, chain 6/6, smoke 47/47, register empty. Record: `Risk_Register_refactor.md` §10.
- [ ] Owner's acceptance test: enter practice-scenario risks (one mitigated, one accepted, one closed); log worked / friction / couldn't.
- [x] 3 pre-existing issues (§10) **fixed the same night** after a re-assessment that found 4 more (upload/export token refresh after 15 idle min, unbounded refresh recursion, unreadable validation errors, unhandled export errors): `Client_Export_Hardening_refactor.md`. Pytest 293/1; dev ready, chain 6/6.
- [ ] Phase 1b (gap → risk) after the Vendor Risk walkthrough; Phase 2 (issues + corrective actions) after that.

## ✅ 2026-11-21 — v13 run: golden-text fix confirmed (outcome A on the checklist; D5 → (a), kept)

- [x] D5 decided (a) by the owner, 2026-11-21.
- [x] **Drafted v13.1:** `Risk_Tiers_Conformity_refactor.md` (risk-tiers card says who carries out the conformity assessment, Art. 43(1)–(3), 16(f); tier-1 checked; E1–E3 for the owner).
- [x] **EXECUTED v13.1 Sun 11-22** (owner "Execute"; E1–E3 as recommended): test red → data → green (pytest 307/6, no Groq tests) → both backends rebuilt (hash `a45ad960…`) → committed to PR #11's branch. Draft §9.
- [x] ~~**Owner: merge PR #11.**~~ Merged 2026-11-23. Weekend run done **Sat 12-05** (moved from 11-28): outcome A, see the 12-05 heading.

See the v13 items at the end of the v12 entry below (same draft).

## ✅ 2026-11-15 — v12 COMPLETE: outcome C final (3 of 3 on both sides)

- [x] Full run (after-sample 1): 48/50, identical to v11; #16/#19/#49 outcome C (fire via paraphrase).
- [x] **After samples done Sun 11-15** (Sat slot missed): 10/10, 0 errors, firing unchanged → 3-v-3 rule met, outcome C final; golden-text errors repeated in every #19/#49 sample. Report "Final verdict"; archive `rag_benchmark_repeats_v12_after.json`.
- [x] Maintenance, same morning: test stack rebuilt to `main` → smoke **47/47** (first 47 on the test stack); full pytest **305 passed, 6 skipped**, nothing deselected.
- [x] **Drafted 2026-11-15:** `Golden_Reference_Correction_refactor.md` (all 7 entries audited; 3 EU AI Act entries to correct; D1–D4 for the owner).
- [x] **EXECUTED 2026-11-15 as v13** (§10): 3 EU entries corrected, `verified` on all 7, 12 new tests, pytest 305/1/17, both backends rebuilt (hash `eb4c6411…`).
- [x] **Ran Sat 11-21** (5 × 3, 15/15, 0 errors): checklist **outcome A**, every pre-registered error gone 3/3, #16 COMPLETE 3/3. `RAG_Benchmark_Report_v13.md`; archive `rag_benchmark_repeats_v13_after.json`.
- [x] **Owner: D5** — new 1-of-3 elaboration in #17 ("notified body"; Art. 43(2) says none for Annex III 2–8). **Decided (a) 2026-11-21**: keep v13; precision edit drafted as v13.1 (see the 11-21 heading above).
- [ ] Found 11-21, pre-existing: #21 presents Art. 100 EDPS fines (€1.5M/€750k, Union institutions) as general fines, 9/9 samples since v12; Art. 99(5) €7.5M/1% missing. Proposed: penalties entry or retrieval look, after v14.
- [ ] Queued: GDPR qualifiers (with v14 GDPR re-extract); #49 checkable grade (own change). Original scope: correct `EU_AI_ACT_OPEN_SOURCE` and `EU_AI_ACT_GPAI_GENERATIVE` against the Regulation; audit every other golden entry against tier-1 text; consider a checkable grade for #49.

---

## ✅ DONE 2026-10-31 — Secrets out of OneDrive, least-privilege DB roles, tamper-evident audit chain

`docs/refactors/Secrets_DB_Privilege_refactor.md` (owner's EXECUTE 2026-10-31; §11 = execution record).
- [x] Red first: posture 30 failed / 9 passed; 7 new policy rules failed; creds 3/4 failed; guard tests failed at import.
- [x] Secrets file outside OneDrive (`COMPOSE_ENV_FILES`), owner-only ACL; `_creds.py` refuses OneDrive paths;
  repo `.env` deleted. Everything that touched OneDrive rotated except the Groq key (owner).
- [x] Roles `grc_owner` / `grc_app` / `grc_backup` (`docker/db-init/10-roles.sh`); backend runs as `grc_app`
  and refuses to start otherwise; schema setup moved to the one-shot `db-migrate` (`core/migrate.py`), which
  gates the backend.
- [x] SHA-256 hash chain on all 5 evidence tables (`fn_verify_chain`); `security_events` now append-only;
  `/readiness` `audit_chain`; `scripts/verify_audit_chain.py`.
- [x] Verified: posture 39/39 (test), negative boots refused, fresh-volume drill, backup restore drill,
  **pytest 186 passed / 6 skipped (nothing deselected)**, smoke 44/44 test + dev, `test_pii` 23/23 dev.
  This also closes HANDOFF §0 (the 2026-10-25 hardening's Groq checks).
- [x] **Owner, 2026-11-01:** the stray credential (the bot's token) regenerated; Groq key reissued into the
  secrets file and the old key deleted (both backends recreated, the key verified with a no-token `/models`
  call); old `.env` and `backend/.env` deleted from OneDrive's recycle bin; `gh auth logout -u <owner>` done.
- [ ] **Owner:** keep a copy of the secrets file in a password manager (none set up yet). Low stakes: every
  value can be reset or reissued from this machine; it saves a recovery chore.
- [ ] **Owner:** revoke the unused `GOOGLE_API_KEY` that was in the old `.env` (its Cloud project only).
- [x] 2026-11-01: repo `.env` and `backend/.env` still gone.
- [x] PR #2 merged 2026-11-01 (`488a653`). **GitHub records the merge as the bot's**: the browser used was
  signed in as the bot. Nothing enforces owner-only merges yet; Phase 2's branch protection (required
  owner approval) closes that.

## ✅ DONE 2026-10-27 — DevSecOps Phase 0 (groundwork); PII outage found and fixed

- [x] Python deps hash-locked: `requirements.in` → `requirements.txt` (uv, 154 entries, every one
  hashed); image freeze equals the pre-change freeze except `preshed` 3.0.14 → 3.0.15.
- [x] Base images digest-pinned (backend, frontend, postgres, backup). Python 3.11.17 → 3.11.18
  (new base digest); embeddings and re-ranker scores bit-identical old vs new.
- [x] Both models baked at pinned revisions + weight sha256 (`docker/bake_models.py`);
  `HF_HUB_OFFLINE=1`. Multi-stage build (no compiler at runtime; 7.46 → 7.34 GB).
- [x] Backend `cap_drop: [ALL]` + `no-new-privileges`; healthchecks on `127.0.0.1` (frontend healthy).
- [x] `integration` / `image` markers; unit run needs no stack or secrets; 17 new tests
  (`test_repo_policy.py` 10, `test_suite_hygiene.py` 2, `test_image_hygiene.py` 5), red-verified.
- [x] **PII outage (2026-10-26 22:11 UTC → 10-27 redeploy):** the 10-26 rebuild pulled yanked
  `preshed 3.0.14`; every redaction raised, so every chat/interview answer was refused (fail-closed,
  no leak) while `/health` said healthy. Fixed in the lock; `/health` + `/readiness` now report
  `pii_redaction`; image test runs redaction in the built image.
- [x] Test + dev stacks redeployed. pytest 107 passed / 6 skipped (Groq test deselected); unit-only
  58 / 6; image 5/5; `test_pii` 22/22 on the test stack.
- [x] Morning review (owner's request): `/health` now follows live redaction calls; image tests
  clean up after a timeout; `init: true` on both backends (zombie processes had blocked container
  stops). `test_pii` 23/23 on test **and dev**; image 5/5; deployed image ≡ lock.
- [x] D1a *(2026-10-28)*: bot account `Grcbot2026` (2FA, collaborator with write), classic token
  `repo`/`read:org`/`workflow` expiring **2027-01-26** (fine-grained can't write to a repo the
  bot doesn't own: pipeline draft §11 row 29); ~~owner's admin login removed from this machine~~
  **Corrected 2026-10-31:** `gh auth status` still lists the owner's account (inactive; the bot is
  active). Owner: `gh auth logout -u <owner>` to finish D1a. **Done 2026-11-01:** only the bot remains.
- [ ] Renew the bot token before **2027-01-31** (regenerated 2026-11-01; was 2027-01-26).
- [x] ~~EXECUTE Phase 1 (CI workflow)~~ done 2026-11-30 (PR #12; see top). - [ ] Phase 2 (repo guardrails).
- [ ] Later: CPU-only `torch` (unblocked: the v12 verdict landed 11-15); pip 24.0 in the image.

## ✅ DONE 2026-10-25 — v11 benchmark: personal files removed (criterion not met, by design)

- [x] Three personal files → `GRC_Analyst/Excluded Docs/`; re-ingest **145 files / 16,998 chunks**, 0 errors.
- [x] **v11 run**: legacy 96.0% (48/50), graded 96.0% (48/50, checkable 8/10), 0 errors, avg 4.1 s.
  Archive `rag_benchmark_results.v11_personal_files_removed.json`; report
  `docs/reports/RAG_Benchmark_Report_v11.md`. **Not quotable as accuracy.**
- [x] Only flip: **#39 COMPLETE → INCOMPLETE** (missing post-incident). v10's #39 had retrieved a
  removed file (`audit_logs`); 1/50 v10 answers touched one, 0/50 in v11. Files stay removed.
- [x] Regrade `benchmark_regrade_2026-10-25.json`: v1–v10 unchanged.
- [x] `fa6ee8d`: stopped tracking `backend/backend/data/grc_audit.db`; unanchored `*.db` ignore rules.
- [x] **Security hardening EXECUTED** (`Security_Hardening_refactor.md`): ports, images, secrets,
  fail-closed boot, throttle, password policy, creds out of tests, full rotation. pytest 76 + 1
  skipped (all but interview-sim).
- [ ] Groq-day verification: `test_interview_sim.py` (12), smoke test + dev (44/44 each), `test_pii` (21/21).
- [x] **Clarity cleanup EXECUTED** (`Clarity_Cleanup_refactor.md`): skills retired, dead code and
  scripts removed, stale strings fixed, launcher repaired.
- [ ] Follow-up: point `create_snapshot.py` at the `grc-faiss` volume instead of a local folder.
- [x] **v12 part 1 EXECUTED 2026-11-01** (`Golden_Mapping_Leakage_v12_refactor.md` §9): guard + harness tests, before-samples 15/15, data change, both backends rebuilt (hash = repo).
- [x] v12 full benchmark (ran 11-08); after-samples (ran 11-15) → 3-v-3 verdict: outcome C, final.
- [x] **Answered 2026-10-26:** `rag.py` downloads the model from Hugging Face, unpinned, on the
  **first question after each container start** (lazy load in `query()`). There are no model files
  on disk after a rebuild, and the container reaches huggingface.co. Fix in
  `DevSecOps_Pipeline_refactor.md` Phase 0 (bake a pinned revision into the image, HF offline at
  runtime).
- [ ] **DevSecOps pipeline drafted 2026-10-26**: Phase 0 done 2026-10-27 (above); ~~Phases 1–2 await EXECUTE + D1.~~ Phase 1 executed 2026-11-30 (PR #12); Phase 2 next.
- [ ] *(Original question, kept for history)* Where the embedding model `all-MiniLM-L6-v2` comes
  from at runtime. It's not in the image (`Dockerfile.backend` has no model step) and there's no HF
  cache readable by `grcuser`. A second process loading it inside the container hangs at about
  0% CPU, even with `HF_HUB_OFFLINE=1`. If it's downloaded unpinned at startup, that's a
  supply-chain and availability gap (SBOM, pinning, offline builds).
- [ ] Undecided: #39 targets 800-61 r2's four phases while the corpus has r3 (CSF 2.0 structure).

## ✅ DONE 2026-10-17 — v10 benchmark: OWASP descriptions measured (criterion met)

- [x] **v10 run** — legacy 96.0% (48/50), graded 98.0% (49/50, checkable 9/10), 0 errors, avg
  3.70 s. One variable verified (no `backend/` commit since `c4b03a5`; container mapping file
  byte-identical, SHA-256 `dbc03e1d…`). Archive `rag_benchmark_results.v10_owasp_descriptions.json`;
  report `docs/reports/RAG_Benchmark_Report_v10.md`. **Not quotable as accuracy** — citable figure
  stays 42% → 92%.
- [x] Answer read in full: **#18 now ANSWERED / COMPLETE**, all ten 2025 risks with descriptions
  matching the mapping, no `INSUFFICIENT_DATA`. Only flip; #12 still `UNSUPPORTED_ITEM` (v14's job).
- [x] Regrade `benchmark_regrade_2026-10-17.json`: v1–v9 unchanged.
- [x] **v11** (weekend of 10-24/25) — personal files out, re-ingest, benchmark. **Done 2026-10-25**, above.

## ✅ DONE 2026-10-04 — v9 benchmark: Golden Mapping measured (3 of 4 targets)

- [x] **v9 run** — legacy 94.0% (47/50), graded 98.0% (49/50, checkable 9/10), 0 errors, avg 3.81 s
  (#1 cold start 33.5 s). One variable verified (image predates PII commit; mapping file
  byte-identical). Archive `rag_benchmark_results.v9_golden_enumerations.json`; report
  `docs/reports/RAG_Benchmark_Report_v9.md`. **Not quotable as accuracy** — citable figure stays
  42% → 92%.
- [x] Answers read in full: **#4 and #26 correct**; **#12 complete + one invented item**
  ("information security guideline, 5.2 e" — not in the standard, checked against the official
  text); **#18 still WRONG_REFUSAL** — list now correct, 7 of 10 explanations refused (query says
  "Explain"; mapping holds names only). All other 46 grades unchanged.
- [x] **Decision (Efosa): #18** — descriptions (2026-10-04).
- [x] **Decision (Efosa): #12's invented item** — grader route (2026-10-04). Prompt tightening
  remains an optional later variable.
- [x] **`Grader_Hyphen_refactor.md`** — EXECUTED 2026-10-04: pytest 66 + 1 skipped; regrade of
  v1–v9 identical except v9 #12 detail (11/11).
- [x] **`Golden_Mapping_OWASP_Descriptions_refactor.md`** (#18) — EXECUTED 2026-10-04, live on dev;
  fires on #18 only. **Measured by v10 (next weekend)**; corpus removal moves to v11.
- [x] **`Grader_Unsupported_Items_refactor.md`** (#12, Efosa's choice) — EXECUTED 2026-10-04: v9
  graded 49 → 48 (report corrected); v1–v8 unchanged; pytest 71 + 1 skipped.
- [x] **`Smoke_TPM_Pacing_refactor.md`** — EXECUTED 2026-10-04: dev smoke 44/44.
- [ ] **Test-stack smoke re-check** on a fresh Groq day — the 2026-10-04 run hit the daily cap
  (199,708 / 200,000), not a code fault.
- [x] README: PII-redaction line added to Security & Governance (2026-10-04).

## ✅ DONE 2026-10-04 — PII redaction live on dev *(entry backfilled: built 2026-09-29)*

- [x] **Drafted** 2026-09-28 (`78a1cfc`, `PII_Redaction_refactor.md`); **executed on the test stack**
  2026-09-29 (`1c18214`): Presidio + spaCy `lg`, fails closed (503), test_pii 21/21, smoke 44/44.
- [x] **Deployed to dev** 2026-10-04 after v9: test_pii 21/21 in-container; live chat redacted
  name/email/phone; `audit_logs` holds placeholders only (0 rows with originals).
- [x] **Smoke on dev was 43/44** (Groq per-minute 429) — fixed by `Smoke_TPM_Pacing_refactor.md`, 44/44.
- [ ] **Corpus: remove three personal files** — approved 2026-09-29; **v11** (after v10), HANDOFF 0b.
- [x] **v10 benchmark** — DONE 2026-10-17 (see top).

## ✅ EXECUTED 2026-09-27 — Golden Mapping for enumeration queries #4, #12, #18, #26 · ✅ v9 done 2026-10-04

- [x] `Golden_Mapping_Enumerations_refactor.md` executed: 4 entries (NIST AI RMF GOVERN, OWASP LLM
  Top 10 2025, GDPR Art. 5, ISO/IEC 27001:2022 documented information), official sources with page
  citations; ISO entry paraphrased (copyrighted standard, public repo). Live matcher: each fires on
  its own query only; untouched rewordings 6/8. pytest 65/65.
- [x] **v9 benchmark** — done 2026-10-04 (see section above).
- [ ] **Decision 2 (Efosa):** v6 EU AI Act entries use exact benchmark wording as triggers **and
  misfire on #17 and #21**. Recommended: fix + re-test in a separate change after v9.
  **DECIDED 2026-10-12: fix it** (queued as v12, after v10/v11; see HANDOFF).
- [ ] **Decision 3 (Efosa):** official `GDPR_Regulation_Text.pdf` text layer is damaged ("purpose":
  0 intact / 261 broken; *corrected 2026-12-13: that was pypdf 6.5.0; the index's 4.0.1 breaks
  other words, e.g. "supervisory authority" 0 / 447; `GDPR_Text_Layer_refactor.md` §1.2*). Recommended: re-extract or replace, re-ingest (~36.5 min), benchmark.
  **DECIDED 2026-10-12: do it** (queued as v13).
- [ ] **Decision 4 (Efosa):** list-only instruction for golden mappings (#12's invented item).
  **DECIDED 2026-10-12: do it** (queued as v14).

## ✅ DONE 2026-09-27 — benchmark grading (scorer fix), Parts A–D · ✅ Part E done

- [x] `Benchmark_Grading_refactor.md` A–D executed (`047cbc0`): `rag_grading.py`, graded fields in
  `rag_benchmark.py`, `scripts/rescore_benchmarks.py`, `test_rag_grading.py` (15 tests from real
  archived answers). pytest **65/65**. v8 graded **46/50 (92%)**, checkable 6/10.
- [x] **Part E — correct the v7 record. DONE 2026-09-27, approved by Efosa.** v7 stored 3 engine
  errors as ANSWERED (#35/#39/#45) → 42/50, invalid. Corrected (strikethrough + dated callouts) in
  the v7 and v8 reports, `MEMORY.md`, `CLAUDE.md`.

## ✅ DONE 2026-09-27 — clean v8 benchmark: 92.0% (46/50)

*Set as first priority by Efosa, 2026-09-21. Completed on the third attempt.*

> **✅ v8 COMPLETE, 2026-09-27 — 92.0% (46/50), 0 system errors, avg 3.76 s, 50/50 valid.**
> Launched detached 11:20:19, finished 11:41:40 (~21 min). Both fixes held: two mid-run re-logins,
> zero 401s, zero 429s. Archived `docs/reports/rag_benchmark_results.v8_curated_corpus.json`;
> report `docs/reports/RAG_Benchmark_Report_v8.md`. Bundled reading (corpus refresh + curation).
> **Spot-check of flipped answers changed the reading:** #6 a real, stable gain; **#12 scored ✅
> but the answer is wrong** (claims one mandatory ISO 27001 document); **#4 answered this run but
> refused in both partials** — variance, and incomplete (omits GOVERN 3 and 6); #26 and #36 refuse
> (#36 correctly). Zero-source answers: v7 had 3, v8 has **0**. Latency 16.86 s → 3.76 s confirms
> v7 was throttled. **Next: fix the scorer** — see `HANDOFF.md` §0.
> Pre-flight also established that `mufasa_backend` holds a **different** Groq key (same Groq org
> unknown); Efosa confirmed it idle for this run.

> **⚠ ATTEMPTED AND LOST, 2026-09-25.** The run was launched with every pre-flight gate green
> (RPD 999/1000, readiness 4/4, live index confirmed as the curated 148-file/17,123-chunk build by
> byte arithmetic). It completed **33 of 50 queries, all HTTP 200, zero 429s, zero engine
> failures** — and was then **killed externally** at 14m26s, mid-pacing-sleep. Because the script
> wrote its results only once, after the loop, **it saved nothing**: ~100–130k tokens, half to
> two-thirds of the organization-wide daily budget, for no file.
>
> **All 33 queries were recovered from `audit_logs`** (32 of them — #13 was lost to the NUL-byte
> audit bug, now fixed) and re-scored with the module's own scorer at zero token cost. Archived as
> `docs/reports/rag_benchmark_results.v8_PARTIAL_recovered_2026-09-25.json` —
> `valid: false`, `accuracy_percentage: null`. **It is not a v8 and must not be cited.**
>
> **⚠ ATTEMPT 2 ALSO FAILED, 2026-09-26 — and it was NOT the token budget.** Budget had fully
> refilled (999/1000), every gate green. Aborted at **39/50** on three HTTP 401s: the harness
> authenticated **once**, `JWT_EXPIRE_MINUTES` is **15**, and a paced run takes **~32 minutes**, so
> the token died at 15m24s. Ruled out as rate limiting on evidence — zero 429s, and a Groq probe
> straight afterwards returned HTTP 200 with 964/1000 left. Those 401s cost **zero Groq tokens**
> (rejected at auth in 0.02 s, never reached the LLM).
> **Fixed** (`Benchmark_TokenRefresh_refactor.md`, EXECUTED 2026-09-26, 13/13): the token refreshes
> every 10 min and retries once on a 401. **Both failures share one cause** — the 2026-09-21 pacing
> change took the run from ~3 min to ~32 and broke two time-bound assumptions four days apart.
> Attempt 1 was doomed either way: killed 34 s short of the same expiry.
> **On the next run, watch query 36** — the point both attempts died at or before.
> Archived: `rag_benchmark_results.v8_PARTIAL_jwt_expiry_2026-09-26.json`, `valid: false`,
> `accuracy_percentage: null`. **Not a v8; do not cite.**
>
> **Also fixed 2026-09-26 — a hole in the durability fix itself.** The first real *aborted* run
> came out stamped `complete: true` with `accuracy_percentage: 64.0`, the exact miscitable artifact
> that refactor exists to prevent; its 21 checks had covered a clean run and a mid-run snapshot but
> never an abort. `_save()` now requires **coverage** (`len(results) == total`) before emitting any
> accuracy figure. Re-verified 11/11 against a stub reproducing the 39/50 abort.
>
> **Durability is fixed** (`Benchmark_Durability_refactor.md`, EXECUTED 2026-09-25, 21/21 checks):
> the benchmark now saves after every query, so an interruption costs one query, not the day.
> **Run it detached from now on** — a tool session ending must not be able to kill it:
> ```powershell
> $env:PYTHONUTF8 = "1"
> Start-Process -FilePath python -ArgumentList "-u","backend/tests/rag_benchmark.py" `
>   -WorkingDirectory "<repo root>" -RedirectStandardOutput "bench_run.log" `
>   -RedirectStandardError "bench_run.err" -NoNewWindow
> ```
>
> **What the two partials tell us — DIAGNOSED 2026-09-26, and it reversed an earlier reading.**
> Same-subset vs v7: 29/32 on the 09-25 sample, **32/36 vs 32/36 on the larger 09-26 sample.** The
> raw delta reads break-even; that is wrong. Diagnosis at zero token cost from `audit_logs`'
> retrieved-source history — `docs/reports/Curation_Regression_Diagnosis_2026-09-26.md`:
> **the curation was correct and should stand; do not restore `Notes from Study +.pdf`.**
>
> - **#6, #12 — real gains.** Under v7 the actual standard `NIST CSF 2.0 (CSWP 29).pdf` was
>   **never retrieved** for #6; `Notes from Study +.pdf` and `B0DF8Z5HTT.pdf` held its slots. #12
>   had a byte-identical duplicate burning a second slot.
> - **#26 — exposed, not caused.** `GDPR_Regulation_Text.pdf` is live, indexed, and retrieved for
>   three sibling GDPR queries that all answer; it loses to checklists only on this *enumeration*
>   query. **Joins Golden Mapping — the list is #4, #18, #26.**
> - **#36 — an improvement scored as a loss.** No CSF↔ISO crosswalk exists in the corpus (zero
>   `27001` hits in the CSF paper). v7 extrapolated a generic gap-analysis methodology into a
>   framework-specific table its sources did not support; today it correctly refuses. Needs an
>   authoritative crosswalk document, **not** a query-time fix.
> - **⬆ Consequence:** the binary scorer cannot tell a correct refusal from a failure, and that one
>   mis-score is the entire reason the curation read as break-even. Promoted out of "not urgent".
>   **It does not block v8** — archives store full answer text, so a scorer change can be applied
>   retroactively to every run at once, exactly as the 2026-08-05 correction was.

- [x] **DONE 2026-09-27 (third attempt) — 92.0%, see above.** **Run it, detached, on a day with a fresh Groq budget** (~32 min). Everything is staged — the
  pacing prerequisite is applied and pushed (`96502f1`), durability applied 2026-09-25, and the
  corpus and index are in sync as of the 2026-09-21 re-ingest. **Nothing left to build or approve;
  this is purely the run.**
  - **Gate before starting:** the Groq budget is **organization-wide**. Confirm no other project
    needs tokens that day — a 50-query run costs ~100–200k of a 200,000/day cap, and there is no
    TPD header to check remaining budget with. Pre-flight proxy:
    `x-ratelimit-remaining-requests` should read at or near 1,000.
  - **During the run:** nothing else Groq-backed — no interactive `/chat`, no agent runs, no
    Interview Simulator grading, no LLM-touching smoke tests.
  - **Why it matters beyond this project:** until it runs, the citable **90.0%** figure describes
    an index that no longer exists (153 files → 148). That number is quoted outside this project,
    so until then it needs a qualifier wherever it's cited.
  - **Afterwards:** archive as `rag_benchmark_results.v8_curated_corpus.json`, write the report,
    and label it explicitly as measuring the corpus refresh *and* the 2026-08-18 curation together
    — a deliberate bundling, accepted to avoid spending a second full day's budget on a corpus
    state already abandoned. One unattributable reading, recorded as such.
  - **If it aborts:** the failure shape names the limit — intermittent-with-recovery = TPM (raise
    `GRC_BENCH_PACING`, retry the same day); sustained-with-no-recovery = TPD (needs a fresh day).
  - Full procedure: `HANDOFF.md` §0.

---

## P0 — Infrastructure Health Verification (system idle since May 24)

- [x] **Phase 0.1: Container Stack Revival** *(2026-07-18)*
  - [x] `docker compose -f docker-compose-v2.yml ps` — 4 containers found (stopped 5 weeks)
  - [x] Stack booted from existing images — all containers healthy
- [x] **Phase 0.2: Baseline Re-verification** *(2026-07-18)*
  - [x] `smoke_test.py` — **27/27 GREEN** (PL/pgSQL trigger blocked DELETE on audit row 184)
  - [x] FAISS `.integrity` manifest — "Verified OK" in backend logs on cold load
  - [x] `/api/v1/readiness` — overall "ready" (DB, FAISS, API key, JWT all green)

## P1 — Retrieval Fix Sprint (root cause: 28/28 failures diagnosed C1 — ranking, not corpus)

> Evidence: all 28 `INSUFFICIENT_DATA` failures had answers present in the corpus and visible
> at k=20, but buried below the production k=5 cutoff (e.g. AI RMF Appendix B at rank 10).
> Zero corpus gaps (A), zero LLM over-refusals (C2). Fix the ranker, win the benchmark.

- [x] **Phase 1.1: Draft** — `Retrieval_Tuning_refactor.md` produced *(2026-07-18)*
  - [x] Raise `k` from 5 → 10 in `rag.py` `query()`
  - [x] Re-chunk corpus: 600 → 1000 chars (overlap 60 → 100) — framework definitions are being truncated mid-clause
  - [x] (Stretch) Cross-encoder re-rank of wide k=20 → top 10 (no new deps; proposed as measured A/B step)
- [x] **Phase 1.2: Review** — human "EXECUTE" received *(2026-07-18)*; Changes 1–2 approved, Change 3 (re-ranker) held for A/B
- [x] **Phase 1.3: Deploy & Re-index** *(2026-07-18)* — `rag.py` tuned, backend rebuilt, re-ingested in 11.4 min: 11,884 splits from 149/156 files (7 OneDrive-dehydrated skips, same as baseline)
  - [x] **BUG FOUND & FIXED en route:** `_hash_index()` included the stale `.integrity` manifest when re-signing after re-ingest → guaranteed verify failure on any index rebuild. One-line exclusion added; manifest re-signed; readiness green. *Likely true root cause of FAISS-INT-001 (previously blamed on a Docker volume race).*
- [x] **Phase 1.4: Measure** *(2026-07-18)* — **72.0% (36/50), +28 pts over 44% baseline. GATE MET.** 0 errors, avg latency 4.05s (+0.38s)
  - [x] Target ≥70% — achieved: NIST 8/8, ISO 7/7, TPRM 1/5→4/5; 14 residual failures traced to dehydrated files (~5), image-only PDFs (~2), EU AI Act depth (~4), chunking regressions (2, GRC-Eng)
  - [x] `RAG_Benchmark_Report_v2.md` published with before/after scorecard

## P2 — Measurement Integrity

- [x] **Corpus Hydration & Repair** *(2026-07-18)* — root cause CORRECTED: the 7 skipped PDFs were not OneDrive-dehydrated but **truncated at acquisition** (no `%%EOF`; snapshot copies identically broken, so damaged since before 2026-05-24)
  - [x] `GRC_Analyst/` pinned always-keep-on-device (guards against future dehydration)
  - [x] 7 corrupt files quarantined (renamed `*.pdf.corrupt` — reversible)
  - [x] `Owasp AI Exchange.pdf` restored from official source (owaspai.org, CC0) — 11.5 MB valid vs 294 KB truncated
  - [x] ~~Re-source 6 corrupt originals~~ — **user green-lit public substitutes instead** *(2026-07-18)*. Acquired 8 official documents into corpus:
    - OWASP Top 10 for LLM Applications 2025 (owasp.org) → targets failing query #18
    - SEC 33-8810 Management Guidance on ICFR (sec.gov) → SOX substitute, targets #38
    - NIST SP 800-30r1 + SP 800-39 → Information-security-risk-management substitutes
    - NISTIR 8286 (Cyber Risk ↔ ERM / Risk Registers) → Understanding_Risk_Registers substitute
    - NIST AI 600-1 Generative AI Profile → AI_Governance substitute
    - NIST SP 800-37r2 RMF + SP 800-53r5 Controls Catalog → net-new GRC framework depth
    - (GRC_Cybersecurity_Guidebook / GRC_MBA retired without substitute — zero load-bearing queries)
  - [x] Re-ingest (150 valid PDFs, 12,548 splits, **first zero-error ingest**) + re-benchmark → **v3: 78.0% (39/50)**, +6 pts over v2; OWASP queries #22/#23/#46 flipped as predicted (`RAG_Benchmark_Report_v3.md`)
- [x] **Judge Calibration** *(2026-08-05)* — old `v1_uncalibrated` data (May 24) was stale, predating the whole retrieval-tuning sprint and Golden Mapping; re-ran the diagnostic pipeline fresh, found only 4 current C1/C2 candidates (down from 28), human-labeled all 4 (full population, not a sample), got **4/4 agreement with the "locked" second-stage judge** (`validate_diagnostic.py`'s ANSWERED/REFUSED/HALLUCINATED classifier) — **promoted to v2_calibrated**. Separate finding: the first-pass discriminator (`diagnose_rag.py`) shares the exact `.startswith("INSUFFICIENT_DATA")` bug fixed in the benchmark scorer above — wrong on 3/4 cases — flagged, not fixed (low urgency, real decisions should use the calibrated second-stage judge). See `JUDGE_CALIBRATION_v2.md`.
- [x] **Golden Mapping Metadata** *(2026-08-05)* — 3 hand-curated, source-cited entries (`backend/data/golden_mappings.json`) covering the EU AI Act risk-tiers/GPAI-generative/open-source cluster (#16/#19/#49), matched at query time via cosine similarity against the already-loaded `all-MiniLM-L6-v2` embeddings (`rag.py`'s new `_match_golden_mappings`) — no new ML dependency, no re-ingestion. Benchmark went from a corrected 84.0% baseline to **92.0%** (see next item — the 86%/94% numbers originally cited here were later found to be off by one query each; corrected across the whole historical trajectory). Zero regressions. **smoke 42/42**, **pytest 32/32**.
- [x] **Benchmark scorer bug fix + historical correction** *(2026-08-05)* — found while reviewing Golden Mapping's results: `rag_benchmark.py`'s `.startswith("INSUFFICIENT_DATA")` check missed inline refusals not in the first token, and had done so in **every prior run** (v1 #31, v2 #6, v3/v4/v5 #35, v6 #6) — every historical topline (44/72/78/82/86/94%) was inflated by exactly one query. Fixed the scorer (substring check), corrected every archived `rag_benchmark_results.v*.json` (with an audit-trail `_correction_note` field, nothing silently overwritten) and the `RAG_Benchmark_Report.md`/`_v2`/`_v3`/`_v5` files (correction callouts + true numbers: 42/70/76/80/84/92%). Trend and every inter-run delta unchanged. **Also found and fixed** (separate from the scorer bug, traced and resolved same session): v1's report's category-breakdown table didn't match its own raw archive on 6/7 rows — confirmed isolated to v1 only (v2 matched exactly; v3/v5 don't have this table format), errors summed to zero (estimated-to-total, not computed) — corrected by direct computation from the archive. Still parked: `EU AI ACT 2024_Doc.pdf`'s text-mangling defect (isolated to that one file, confirmed — no other corpus PDF shares its producer).

- [x] **Corpus curation applied to the index** *(2026-09-21)* — the 2026-08-18 curation pass (22 PDFs
  moved to `GRC_Analyst/Excluded Docs/`) had never reached the index, because no re-ingest had run
  since. Found by verifying the benchmark's preconditions rather than trusting the handoff. Old
  index archived with provenance to `GRC Inspector/_archive/faiss_index_2026-09-21_pre_curation_reingest/`
  (43 MB, outside this repo deliberately), then re-ingested: **153 files/17,498 chunks → 148
  files/17,123 chunks**, the −375 delta matching the pre-run prediction exactly. Verified
  bidirectionally (no `Excluded Docs` leakage, nothing in the corpus missing from the index),
  manifest re-signed, readiness green. Four of the five dropped documents are secondary/marketing;
  the fifth is a **byte-identical duplicate** (MD5 match) of a file still present, and was
  load-bearing for query #37 — support preserved by the surviving twin. **Timing correction:
  2,191 s (36.5 min), not the ~11 min quoted in P1.3 below** (that was the July ingest of 149
  files); the backend is unresponsive throughout and the triggering HTTP request times out, which
  is expected.
- [ ] **Clean v8 benchmark — staged, deliberately postponed** *(2026-09-21)*. Not run because other
  projects on the same Groq organization were consuming the shared token budget that day.
  Prerequisite **EXECUTED 2026-09-21** (`docs/refactors/Benchmark_Pacing_refactor.md`): inter-query
  pacing is live in `rag_benchmark.py` — default 22 s, `GRC_BENCH_PACING` override,
  `pacing_seconds` recorded in the results JSON, `latency` left request-only for comparability.
  Verified token-free: compiles, both config paths resolve, final-query sleep skipped, and the
  arithmetic lands at 1.56 q/min ≈ 5,500–7,000 tok/min inside the 8,000 TPM cap (v7's unpaced
  3.56 q/min would have been 12,500–16,000 — over by 1.5–2×, which is the v8 failure explained).
  **Nothing left to apply; the run itself is the only outstanding step.** Full procedure in
  `HANDOFF.md` §0. **Rate limits, corrected and expanded:** `openai/gpt-oss-120b` free tier binds
  **30 RPM · 1,000 RPD · 8,000 TPM · 200,000 TPD** simultaneously; only RPD and TPM appear in
  response headers, and limits are scoped to the **Groq organization**, not to a project or API key
  — so other projects spend the same daily budget and extra keys do not raise the ceiling. **Until
  this runs, the citable 90.0% (v7) figure describes a superseded corpus** — say so when quoting it.
- [x] **Correction to `Benchmark_Scorer_Honesty_refactor.md`** *(2026-09-21)* — its claim that
  "queries #11–50 all returned 429" is wrong; 8 queries after #11 succeeded (#12–16, #18, #19, #32)
  and unbroken failure begins at #33. The headline "32 engine errors scored as correct" is accurate
  and unchanged. Original left struck through with a dated correction note, per convention.

## P3 — Platform Debt & Features

- [x] **Execution Monitor UI**: real-time agent job monitor on the WebSocket telemetry bus. **Scoped 2026-08-05, built 2026-08-06** — see `Execution_Monitor_UI_Roadmap.md` for the cold investigation and `ExecutionMonitor_refactor.md` for the executed diff. All three open decisions confirmed with the user (build now not after De-stubbing; stay synchronous; add audit-trail logging). Shipped: new `AgentRun` model with a real PENDING/RUNNING/COMPLETED/FAILED lifecycle, `/run-agent` now persists + calls `log_security_event` (closing a real gap — agent execution previously wrote zero audit-trail entries, confirmed via grep before fixing) + broadcasts `JOB_STATUS`, `GET /ops/jobs` reads real data instead of a hardcoded fixture, `OpsTerminal.jsx`'s console panel renders real `result`/`error` instead of fabricated "SCANNING_RESOURCE"/"CRITICAL_THREAD_ABORT" text, and the "Run Agent" button (previously fully broken — bad field name, unregistered agent id, and even after fixing those, checked for a `stdout` field neither stub handler has ever returned) now actually populates the grid. Verified: smoke 43/43 (grew from 42 — added a real `/run-agent` check since `/ops/jobs` moving off the fixture broke the old "≥1 item" assertion on a fresh boot), pytest 32/32, manual curl round-trip, confirmed real `AGENT_EXECUTE` audit rows, and a two-tab Playwright regression proving the actual real-time claim — triggering a run in tab 1 populated tab 2's grid via WS push with zero manual interaction on tab 2 (5/5 checks, zero console errors either tab).
- [x] **Agent Registry De-stubbing** *(2026-08-06)*: `active-auditor` / `policy-analyzer` handlers in `agent.py` used to return canned responses regardless of input — see `AgentRegistry_DeStubbing_Roadmap.md` for the cold scoping and `AgentRegistry_DeStubbing_refactor.md` for the executed diff. Four decisions confirmed (fixed NIST AI RMF question set; real RBAC `Policy` table; stay synchronous; no new frontend input). `active-auditor` now runs 4 canonical NIST AI RMF questions through the real `rag_engine.query()` pipeline (the same one behind `/chat`, 92% benchmark accuracy) and returns real per-question answers, real source citations, and severity computed from actual corpus coverage. `policy-analyzer` now inspects the real `Policy` table and reports the genuine gap sitting there — all 13 seeded policies missing `source_doc`. `execute_agent` converted to `async` to support the RAG call (confirmed safe against the existing `_run_async` sync-bridge pattern); also fixed a second caller, `tests/security_audit.py`, which would have silently broken otherwise. **Two things the draft estimated wrong, corrected after measuring:** `active-auditor`'s real duration is **~43s, not the ~16s estimated** (steady-state, not a cold-start artifact — measured twice, cold and warm, both ~43s); and the blocking scope is **the entire backend, not just the triggering request** — FAISS similarity search and the cross-encoder reranker run synchronously on the single event loop with no executor offload (pre-existing `/chat` behavior, now exercised at ~10x duration via a button). Not re-litigated — Decision #3 ("stay synchronous") was already explicitly confirmed and the system is low-traffic/personal — but corrected on the record rather than left standing. Verified: smoke 43/43, pytest 32/32 (both clean in isolation — a first smoke pass failed at 180s from an accidental concurrent-curl confound while testing, not a real defect), curl round-trips, `security_audit.py` re-verified (3/4 pass, the 1 fail is a pre-existing stale test-case id unrelated to this change), Playwright browser pass triggering both real agents from the UI (7/7 checks, zero console errors).
- [x] **`ComplianceTerminal.jsx` misleading "live scanning" UI** *(2026-08-06)*: found while scoping Agent Registry De-stubbing — the fixture-fake 5-policy grid also had two buttons (`Update Policy`, `REMEDIATE_NOW`/`TRIGGER_RESCAN`) that both silently called `/ingest` (RAG re-indexing) regardless of the policy selected, and an "OPERATIONAL_EVIDENCE_STREAM" panel that showed hardcoded fake incident logs (e.g. "Security policy threshold breach (Found: 644)") for any `FAIL`-status policy, static, never real. Since there's no real cloud/infrastructure backing these 5 named controls in this project, "de-stubbing" the way TPRM/Execution Monitor/Agent Registry were wasn't achievable — user confirmed the honest fix instead: added a `REFERENCE_CATALOG` badge, removed both misleading buttons (replaced with a static "no live scan/remediate actions" note), and replaced the fake incident log with an honest static explanation. See `ComplianceGrid_Honesty_refactor.md` for the executed diff. No backend/schema changes — frontend-only. Verified: rebuilt `grc-frontend`, Playwright pass confirming the badge, honest notes, and absence of the old fake content, plus untouched functionality (search, CSV export, real `DATA_STRUCTURE_VIEW`/`Framework_Mappings`) still works (10/10 checks, zero console errors).
- [x] **`Framework_Mappings` panel honesty caption** *(2026-08-13)*: closed the loop the compliance-grid fix deliberately left open. Re-investigated cold rather than assumed the same fix applied — found it's a materially smaller problem: no misleading buttons, no fabricated logs, just static hand-curated control-mapping content (a legitimate GRC artifact, not a lie the way a fake "REMEDIATE_NOW" button was). Added one honest caption line under the panel header so it's unambiguous standalone rather than relying on neighboring panels' labels by inference. See `FrameworkMappings_Honesty_refactor.md`. Frontend-only, no backend/schema risk. Verified: rebuilt `grc-frontend`, Playwright pass (5/5 checks, zero console errors, zero failed requests).
- [x] **Documentation Drift**: GOVERNANCE.md/CLAUDE.md cited `fn_prevent_audit_modification`/`fn_prevent_evidence_modification` (real fn is `fn_prevent_immutability_violation`) and a nonexistent `data_fixtures.py`; TPRM module was undocumented in CLAUDE.md's file tree — all fixed *(2026-08-02, commit `2268d2d`)*. ~~CLAUDE.md claims `text-embedding-004`/Gemini 2.0 Flash~~ — re-checked 2026-08-02, CLAUDE.md already correctly says `all-MiniLM-L6-v2`/`gemini-2.5-flash`; this line was stale, leaving struck through rather than deleting silently.

## P4 — TPRM Tier 1 (security & parity gaps)

- [x] **Draft & Review** — `TPRM_Tier1_refactor.md` produced and EXECUTE'd *(2026-08-02)*
- [x] **1.1 Audit-log privileged TPRM actions** — `approve_integration` (clean/with-exceptions/blocked) and `create_risk_acceptance` now call `log_security_event`
- [x] **1.2 Read-back for risk acceptances + stage evidence** — new `GET .../risk-acceptances`; `StageOut` widened with `evidence_notes`/`reviewed_by`/`reviewed_at`
- [x] **1.3 Expired-acceptance detection** — new `GET /tprm/acceptances/expiring`, read-only/computed-live (design call: no persisted status flip — flagged for Tier 3 UI surfacing instead)
- [x] **1.4 `BEFORE TRUNCATE` triggers** — added to `audit_logs`, `evidence_chain`, `risk_acceptances`, verified live via `pg_trigger`
- [x] **1.5 Per-tier reassessment cadence** — `REASSESSMENT_DAYS_BY_TIER` (CRITICAL 90d / HIGH 180d / MEDIUM+LOW 365d) replaces flat 365d
- [x] **Verify** *(2026-08-02)* — 6 new tests added to `test_tprm.py`; **smoke 42/42**, **pytest 21/21** (16 TPRM + 5 IAM regression check)
- [x] **2.4 Method applicability + `NOT_APPLICABLE` status** *(2026-08-02)* — seed data fixed (egress #4/#6 marked `file`-only; DB reconciled on boot), stage fan-out filter, justification-required N/A with audit logging, summary fix (N/A counts as completed). **Bug found & fixed live:** Postgres `stagestatus` enum needed `ALTER TYPE ... ADD VALUE` — `create_all()` doesn't alter an existing enum type for new Python enum members. 4 new tests; **smoke 42/42**, **pytest 25/25** (20 TPRM + 5 IAM)
- [x] **2.1 Surface stage guidance in the UI** *(2026-08-02)* — `StageOut` widened with `guidance`/`review_questions`/`evidence_to_collect`; `VendorRiskTerminal.jsx` stage rows expand into a detail panel. No schema risk (additive read-only fields). **smoke 42/42**, **pytest 25/25**, manual API content check passed
- [x] **2.2 UI risk-acceptance form (admin)** *(2026-08-02)* — frontend-only (`RiskAcceptanceModal`, acceptance status embedded in the GAP stage detail panel). **smoke 42/42**, **pytest 25/25**, manual end-to-end sign→list check passed
- [x] **2.3 Vendor-level risk rollup** *(2026-08-03)* — `_recompute_vendor_tier` (max-severity across a vendor's integrations) hooked into `create_integration` + both `approve_integration` success paths; `VendorRiskTerminal.jsx` gained a vendor-portfolio strip + tiered dropdown labels. New `test_tprm_vendor_rollup`. **smoke 42/42**, **pytest 26/26**, live API check confirmed real tier distribution (was 100% `unscored`). **Browser-verified 2026-08-06** — portfolio strip renders all 435 real vendor chips with correct tier coloring, zero console errors. **Tier 2 now fully complete.**

## P5 — TPRM Tier 3 (lifecycle & reporting)

- [x] **3.1 Reassessment surfacing** *(2026-08-03)* — `_broadcast_reassessment_status` (bare WS signal, no payload) hooked into `create_integration`/`create_risk_acceptance`/both `approve_integration` paths; `VendorRiskTerminal.jsx` header badge + expandable panel. Event-driven only (no backend scheduler exists in this repo — accepted limitation: a due-date lapsing with zero TPRM activity won't push live). **Bonus fix:** `OpsTerminal.jsx`'s WebSocket had never actually connected (`user?.access_token` doesn't exist) — fixed via new `api.getAccessToken()`. **smoke 42/42**, **pytest 26/26**, WS broadcast confirmed live via a one-off client script. **Browser-verified 2026-08-06** — the WS-push → refetch pipeline fires correctly on every qualifying action (6 GETs matching 1 mount + 2 broadcasting actions exactly); badge itself not visually confirmed since current data has 0 overdue/0 expiring (nothing old enough yet), but the mechanism behind it is proven live.
- [x] **3.2 TPRM assessment report export** *(2026-08-03)* — `GET /tprm/export`, three-section CSV (Integrations/Stage Assessments/Risk Acceptances), gated by existing `EVIDENCE_EXPORT` capability. **Bonus fix:** `ComplianceTerminal.jsx`'s export button was silently 401ing (`window.location.href` sends no auth header) — fixed via new shared `api.downloadFile()` helper, used by both buttons. **smoke 42/42**, **pytest 28/28**, manual curl check confirmed headers/data/RBAC. **Browser-verified 2026-08-06** — real download via Chromium, correct filename/headers/content including a freshly-created row.
- [x] **3.3 Evidence linkage to `evidence_chain`** *(2026-08-04)* — full file-upload architecture: new `StageEvidenceLink` append-only table + `POST/GET .../stages/{stage_id}/evidence`, `log_evidence` widened to return the row id. **Real infra bug found & fixed:** new Docker volume mounted root-owned (uploads 500'd under non-root `grcuser`) — fixed in `Dockerfile.backend` (matched the proven `faiss_index` chown pattern), volume recreated, durability re-verified via upload-then-rebuild round trip. **smoke 42/42**, **pytest 32/32**. **Browser-verified 2026-08-06** — real file upload via Chromium, evidence entry appeared with correct filename/size/hash/uploader. **TPRM roadmap (Tier 1+2+3) now fully complete.**

---

## Browser verification pass (2026-08-06)

All four previously-API-only-tested TPRM UI surfaces (2.3, 3.1, 3.2, 3.3) driven live through
Chromium via Playwright (admin session): create integration → mark stage gap → attach evidence →
sign risk acceptance → export CSV. **All four confirmed working** — zero console errors, zero
failed network requests across the run. Full detail and the one real finding (see below) in
`TPRM_Roadmap.md`'s dated entry.

**One real, previously-undiscovered UX bug found — fixed same day:**
`VendorRiskTerminal.jsx`'s `openIntegration()` reset `expandedStage` to `null` on every call, and
it was called after every stage-status button click and after signing a risk acceptance — so the
detail panel collapsed right after the action just taken, forcing a re-click. **Fixed 2026-08-06**
(`PanelCollapse_refactor.md`, EXECUTED): `openIntegration` now takes a `{ resetExpanded = true }`
option, `false` on the two refresh-after-action call sites. Rebuilt `grc-frontend`; smoke 42/42,
pytest 32/32; dedicated Playwright regression confirmed the panel now stays open through both
actions (7/7 checks, zero console errors) while switching integrations still correctly resets.

**Also:** re-ran pytest twice — the first pass right after the browser session had one transient
`ReadTimeout` on `test_tprm_export_csv` (dataset has grown large: 435 vendors, 429+ integrations
from accumulated smoke/pytest/verification runs); reproduced as a clean pass in isolation and on a
full clean rerun (**32/32**), so not a regression — just reinforces the existing Tier 4 test-data
hygiene item below as worth doing sooner rather than later.

---

**Active item:** GOLDEN MAPPING + JUDGE CALIBRATION COMPLETE *(2026-08-05)* — corrected trajectory
**42% → 70% → 76% → 80% → 84% → 92%** (EU AI Act cluster #16/#19/#49 closed via query-time metadata
match, zero re-ingestion, zero regressions; numbers corrected same day after a scorer bug was found
affecting every prior run — see `RAG_Benchmark_Report_v6.md` §3a, and MEMORY.md's "Key numbers"
section). Judge calibration promoted the locked judge prompt to `v2_calibrated` (4/4 human agreement
on the full current C1/C2 population) — see `JUDGE_CALIBRATION_v2.md`. Remaining 4 open benchmark
failures, all confirmed genuine (not diagnostic artifacts) via this session's calibration exercise:
CISA booklet (#50, missing source), CSF tiers table (#6, structured-extraction gap), gap-assessment
methodology (#36, was misdiagnosed "prompt too strict" — actually hallucination), AI-agent benefits
(#45, genuinely a too-strict-prompt case, the one true C1).
**TPRM roadmap complete as of 2026-08-04** (Tier 1 + Tier 2 + Tier 3, all items). **TPRM's UI
surfaces browser-verified 2026-08-06**, and the one bug found in that pass (panel-collapse) was
**fixed the same day**. **RAG P3 Execution Monitor UI also built and browser-verified 2026-08-06**
(Tier 0+1+2, all three open decisions confirmed) — real agent-run persistence, real audit logging,
real WebSocket-pushed grid updates, confirmed live across two browser tabs. **Agent Registry
De-stubbing also built and browser-verified the same day** — both handlers do real work now
(RAG-grounded NIST AI RMF audit, real RBAC policy gap analysis), with one corrected estimate on the
record (`active-auditor` genuinely takes ~43s and blocks the whole backend meanwhile, not the ~16s/
single-request framing originally presented — see the task line above for detail). Every item on
the post-TPRM pivot menu since 2026-08-05 is now closed. **`ComplianceTerminal.jsx`'s misleading
"live scanning" buttons and fake incident log were also fixed the same day** (see task line above)
— real cloud scanning wasn't achievable (no infrastructure to back it), so the fix was honesty: a
`REFERENCE_CATALOG` label and removing the two buttons that silently did something unrelated to what
they claimed.

**Session closed with a full professional assessment of the system against real market GRC tools**
(user asked, got an honest one — strong on TPRM domain modeling and process discipline, behind
category leaders on infrastructure integration/multi-tenancy/scale, none of which is news to the
user). **Durable outcome, also in `MEMORY.md`:** this is a progressive project, production is the
eventual goal but not imminent, and the known gaps are already priced in. Before any real production
push, the ask is a genuine hands-on, rigorous personal-use pass — real end-to-end workflows, not
isolated feature verification. **Next session:** that dogfooding pass is the standing recommendation
whenever there's no strong pull toward a specific build; otherwise, TPRM Tier 4 (test-data hygiene —
real fix likely needs a dedicated test schema/DB, not a simple cleanup script, since
`RiskAcceptance` rows and any `Integration` that has one are protected by a DB-level immutability
trigger; found scoping this, not yet fully investigated), `Framework_Mappings`' own separate
fixture-fake data source (same underlying issue as the policy grid just fixed), or revisit
`active-auditor`'s synchronous execution now that its real cost is known precisely (optional, not a
defect). HANDOFF.md refreshed at session close.

- [x] **TPRM Tier 4: test-data hygiene** *(2026-08-13)*: confirmed live (not assumed) — 608
  vendors/607 integrations/126 risk-acceptances, 100% test-generated (every vendor name matched a
  known test pattern), and confirmed via `pg_trigger` why a cleanup script can't work (DELETE/UPDATE/
  TRUNCATE all blocked on `risk_acceptances`/`evidence_chain`/`stage_evidence_links`, every FK `NO
  ACTION`). Two-part fix, both approved together: **(a)** targeted volume reset (`grc-db-data` +
  `grc-tprm-evidence` only — FAISS and backups untouched, no re-ingest) — dev stack now genuinely at
  0 vendors/integrations. **(b)** new isolated `docker-compose.test.yml` (own DB, port 8002, reuses
  the real FAISS index read-only) that `smoke_test.py`/`pytest` now target *by default* — a bare test
  run no longer touches dev-stack data. **Two real bugs found and fixed during verification, not
  drafting:** hardcoded `docker exec grc-db-pg` immutability probes in `test_tprm.py`/`smoke_test.py`/
  `conftest.py` (the last one an autouse fixture running on every single test) were still hitting the
  dev stack regardless of the new HTTP-layer switch; and the test compose file's missing `name:`
  caused a project-name collision that flagged the dev stack's containers as "orphans." Both fixed.
  See `TPRM_Tier4_TestDataHygiene_refactor.md` for full detail. Verified: pytest 32/32 and
  smoke_test.py 43/43 against the isolated test stack (both immutability probes passing for real),
  dev-stack vendor count confirmed at 0 throughout.

- [x] **Genuine TPRM dogfooding pass (API layer)** *(2026-08-13)*: first judgment-driven, non-fixture
  data the app has held — one fictional-but-realistic vendor (`Meridian Cloud Storage`) with two
  integrations (CRITICAL-tier egress PII backup, LOW-tier ingress DR-test return), 26 stages each
  individually reasoned (not scripted placeholders), 2 evidence files, 3 risk acceptances,
  RBAC-boundary probes (unauthenticated/viewer/analyst all correctly denied where expected). **Zero
  application bugs found** — risk tiering, deny-by-default approval, RBAC, vendor-tier rollup,
  evidence linking, CSV export all correct under real use; DB state and backend logs cross-checked,
  not just API responses trusted. See `TPRM_Dogfooding_Pass_2026-08-13.md`. **Explicitly partial:**
  no browser-automation tool was available this session, so this covers the API surface only, not
  the actual React UI — a real browser pass against this same data is still an open item.
  → **CLOSED 2026-08-16/17**, see the next item.

- [x] **Corpus refresh (user-led) + the benchmark scorer that reported a fake 96%** *(2026-08-17)*:
  the user proposed cleaning the corpus manually, wanting "original standardized documents." Auditing
  it validated that hard (`Corpus_Audit_2026-08-17.md`): **90 MB yielded ZERO retrievable text** —
  image/carousel exports that look healthy in a listing and are invisible to RAG, including a file
  named `ISO_27001_2022_the_significance_of_Clause_4.pdf` that was clearly added to serve query #14
  and contributed nothing. Eleven more were text-starved (50-300 chars/page) with queries pointing at
  them, and several "framework" files were commentary — `Nist Csf 2.0.pdf` was a third-party **audit
  checklist**, which explained why #6 had failed since v1. Ran as a gated procedure
  (`Corpus_Refresh_Runbook.md`): remove the provably useless → stage in `_incoming/` → **validate at
  the gate** (valid PDF, `%%EOF`, >300 chars/page, page 1 confirms publication not summary) → retire
  superseded only once replacements are in → **one** ingest. **12 authoritative docs admitted** (NIST
  CSF 2.0 CSWP 29, SP 800-61 r2+r3, SP 800-171r3, GDPR regulation text, AICPA TSC, IIA Three Lines,
  PCI DSS 4.0.1, CMMC, ENISA NIS2, both EU Implementing Regulation parts). Net **158 → 153 files,
  684 → 460 MB, but chunks UP 17,088 → 17,498** — dense text replacing images. Index rebuilt,
  integrity signed, readiness green.
  → **Then the measurement lied.** v8 reported **96.0%, the best score ever — and it was false.**
  Groq's free tier caps at **200k tokens/day**; the run exhausted it at query #11 and every query
  after returned `429`. `/chat` returns HTTP **200 with the error in the body**, so `status_code == 200`
  passed and the 44-char error string satisfied `len(answer) > 20` → **ANSWERED**. **32 errors scored
  as correct.** Same defect class fixed twice earlier the same day (`active-auditor`, `smoke_test.py`)
  — all three asked *"is there a response?"* instead of *"is the response real?"* Fixed
  (`Benchmark_Scorer_Honesty_refactor.md`): errors checked first → ERROR, 3 consecutive failures abort,
  any error stamps `"valid": false` + DO-NOT-QUOTE banner, script **exits non-zero**. **Verified by
  reproducing the failure first** (bogus-model trick, zero tokens): old code 96%, new code aborts at
  query 3 and exits 1.
  → **STATE: the corpus refresh is done and sound; its measurement does not exist.** **v7's 90%
  remains the current figure.** Bad archive quarantined as
  `rag_benchmark_results.v8_INVALID_rate_limited.json` — never cite it. Only #1-10 salvageable:
  **9/10 vs v7's 8/10, #6 recovered** (confirmed live, citing the new CSF doc). #4 still fails, as
  predicted — enumeration/chunking, needs Golden Mapping. **Also confirmed v7's open latency
  hypothesis:** 6.6s → 16.86s was throttling, not a slower model.

- [x] **RAG outage: Groq retired the model; fixed, plus the four checks that missed it; benchmark v7
  run** *(2026-08-17)*: went to re-run `rag_benchmark.py` (oldest open item) and found the **core RAG
  engine had been dead for up to four days** — Groq retired `llama-3.3-70b-versatile`, 404 on every
  call. The user confirmed Groq had sent advance notice naming `openai/gpt-oss-120b` as successor, so
  the outage was foreseeable; **the real failure is that nothing noticed.** `/readiness` said "ready"
  (key-string check only), `smoke_test.py` said 43/43 twice (field-presence check only), `pytest`
  doesn't cover `/chat`, and `active-auditor` reported *"4/4 core functions substantiated, severity
  LOW"* from four failed queries. Fixed all four + a fifth found by the negative test (`/run-agent`
  detected only an `"error"` *key*, so a self-reported `status: "error"` still logged `COMPLETED`).
  Model id centralised as `GROQ_MODEL` in `core/rag.py`; `/readiness` validates it against Groq's live
  model list; smoke asserts substance; `active-auditor` refuses to issue an opinion when the engine
  fails. **Model chosen by testing four candidates against the module's own prompt before knowing
  Groq's recommendation — both converged.** Every fix proven with a **deliberate negative test**
  against a bogus model id. See `RAG_Model_Outage_refactor.md`. **Verified:** smoke **43 → 44**
  (44/44), pytest 38/38, live `/chat` with real citations, `active-auditor` 31s with 4 real sources.
  → **Then the benchmark ran: `RAG_Benchmark_Report_v7.md`, 90.0% (45/50)** — first Groq-era number,
  archived `rag_benchmark_results.v7_groq_gptoss120b.json`. vs v6's Gemini 92% that's one query
  (noise), but the failure set churned: #36 (a confirmed Gemini **hallucination**) and #45 recovered;
  #4/#12/#18 newly fail, all "list/enumerate" queries that **refused despite successful retrieval** —
  `gpt-oss-120b` looks stricter about completeness, arguably better auditing but invisible to a binary
  scorer. **Open from this run:** (a) **#18 retrieves only 1 source** on a doc added specifically to
  fix it — reads as a retrieval regression, most actionable; (b) latency 6.6s → 16.86s is
  **unconfirmed as a model property** (isolated calls ran 1.0-1.3s; the run's shape suggests free-tier
  rate limiting) — needs a paced re-run; (c) three answers with **zero sources** (#35/#39/#45) can't be
  classified because `validate_diagnostic.py` is still Gemini-pinned and dead — that gap has now
  blocked analysis twice.

- [x] **5-terminal empty-state audit + Executive fabricated-KPI honesty fix** *(2026-08-17)*: ran a
  hypothesis-driven audit before writing the requested screen tests — deliberately in that order, since
  tests written against untested code encode current behaviour as correct, and this codebase has a
  documented history of fabricated data. **The hypothesis (that the two 2026-08-16 bugs were one "no
  data" class with more instances hiding) came back clean:** all five terminals render honest empty
  states under empty list payloads, zero crashes, zero JS errors, controls reachable. The Ops deadlock
  was the only instance. **But the audit surfaced something bigger:** `ExecutiveTerminal` — the most
  stakeholder-facing screen — was serving `fixtures.json` as live governance KPIs *with trend deltas
  implying a historical baseline that does not exist*, including **142 active users against 3 real
  accounts**, 8 open findings against 3 real gaps, 98% coverage, a fabricated 6-month trend chart,
  invented budget figures, a hardcoded `UNIT_HEALTH: OPTIMAL`, a frozen `Q3_FY2026`, and
  `1M/3M/6M/YTD` buttons with no `onClick`. Same class as the ComplianceTerminal (2026-08-06) and
  Framework_Mappings (2026-08-13) fixes — the last and largest instance. Fixed per the user's chosen
  approach (*wire what's real, label the rest*): three footer metrics now live-computed and badged
  **Live**, four unbackable panels badged **Reference** with honest captions, `UNIT_HEALTH` reading the
  real `/readiness` endpoint, `FISCAL_CONTEXT` computed, dead period buttons removed. The two genuinely
  real sections (identity audit, policy engine) untouched. `policy_coverage` now honestly reads **0%** —
  true, and matching `policy-analyzer`'s independent finding. See `ExecutiveHonesty_refactor.md`.
  **Verified:** new `tests/test_executive.py` (**pytest 33 → 38**), smoke **43/43**, 15/15 browser
  checks, audit re-run clean. **One self-correction worth carrying:** a verification check gave a false
  pass (`"READY" in page_text` matched the unrelated AUDIT_STATE card while the tile actually rendered
  `--`); a screenshot caught it. That is the **second** false pass from whole-page assertions in two
  days — recorded in `MEMORY.md` gotchas.

- [x] **TPRM dogfooding pass (UI/browser layer) + both bugs it found, fixed** *(2026-08-16/17)*:
  closed the open item above. **The "no browser tooling" conclusion from 2026-08-13 was wrong** — the
  host's Python `playwright` package works with zero setup (Chromium 141); check that before
  concluding otherwise. Drove the real React UI as `admin` against the *same* `Meridian Cloud Storage`
  data (no throwaway data created). **Zero console errors, zero failed requests, zero 4xx/5xx across
  every run.** Verified good: vendor strip tier colour-coding, both integrations' tier badges,
  `13/13 STAGES REVIEWED` + open-gap count, `approved_with_exceptions` → PARTIAL badge, all 26 stage
  rows, both genuine N/A stages, the RISK ACCEPTED block with signer + expiry, evidence rendering with
  hash/uploader, **CSV export downloading end-to-end from the browser**, and the 2026-08-06
  panel-collapse fix still holding. See `TPRM_Dogfooding_UI_Pass_2026-08-16.md`.
  **Two real bugs found — both invisible to the API-layer pass, both now fixed and verified:**
  - **Stage evidence-notes wipe (data loss).** Clicking `pass`/`gap`/`review` silently destroyed that
    stage's `evidence_notes` — the UI omits the field for those statuses, and the handler assigned it
    unconditionally, turning "not sent" into "erase the audit rationale". Confirmed at the DB layer
    (26 → 25 notes) *and* as a user-visible symptom. Fixed by gating on `payload.model_fields_set`, so
    omission preserves and an explicit null still clears. New pytest regression test →
    **pytest 33/33**. See `StageNotes_Preservation_refactor.md`.
  - **Operations terminal deadlock.** `OpsTerminal.jsx`'s `!activeJob` early return sat *above* the
    **Run Agent** button, so with zero agent runs there was no UI path to create the first one —
    permanently stuck. Reachable precisely because Tier 4 + a restart left `agent_runs` genuinely
    empty. Fixed by scoping the empty state to the console pane. **That fix also had to remove a
    fabricated stats default** (`{running: 2, failed: 2}`, only recomputed when `jobs.length > 0`)
    which was invisible *only because* the early return hid the header — shipping the obvious fix
    alone would have put invented operational activity on screen, the same class of problem the
    ComplianceTerminal honesty work removed. See `OpsTerminal_EmptyState_refactor.md`.
  **Verification:** smoke **43/43**, pytest **33/33**, plus a 16/16 browser pass covering both fixes
  (notes surviving a status click on real data; zero-run Ops rendering a working runner with honest
  0/0/0 stats; the non-empty path unregressed and Run Agent creating a real COMPLETED run). Meridian
  dataset backed up to CSV before any mutation and diffed **byte-identical** afterwards.
  **Still open:** no *frontend* regression test for either bug (zero frontend component tests exist
  project-wide — both bugs here were frontend-triggered, which is a fair argument that gap now costs
  something); and a follow-up the notes fix surfaced — **the UI has no way to author a note for a
  pass/gap/review stage at all** (read-only display; only the N/A prompt creates one), so an analyst
  working purely in the browser cannot write the rationale for a control they just passed. Needs a UI
  decision, deliberately not bundled into a data-loss fix.

- [x] **LLM provider migration: Gemini → Groq** *(2026-08-13)*: user stopped paying for the Google
  Cloud project behind `GOOGLE_API_KEY`, which had started returning `403 PERMISSION_DENIED` and the
  free tier's `429 RESOURCE_EXHAUSTED` (20 req/day) — the direct cause of the ~23-minute backend
  block logged as a gotcha the day before. Migrated `core/rag.py`'s LLM call (embeddings/reranker/
  FAISS all stayed local, untouched) from `ChatGoogleGenerativeAI` to `ChatGroq`
  (`llama-3.3-70b-versatile`), a small change since both are LangChain chat-model interfaces. **Also
  closed the actual reliability gap, not just swapped providers:** the old integration had no
  `max_retries`/`timeout`, which is what let one bad API response cascade into a 23-minute block;
  the new client is explicitly bounded (`max_retries=2, timeout=30`). Updated `requirements.txt`,
  `config.py`, `main.py`'s readiness/root-endpoint text, both `docker-compose*.yml` files' env
  passthrough, and `CLAUDE.md`'s architecture header. See `LLM_Groq_Migration_2026-08-13.md`.
  **Verified live, not just import-clean:** readiness green on both stacks, a real `/chat` call
  answered correctly with real corpus citations, rebuilt both backend images, **smoke 43/43** and
  **pytest 32/32** against the Groq-backed test stack — including a live `active-auditor` run
  completing in ~31s (back to the documented baseline, confirming the block was the API key, not
  the architecture). **Open:** `diagnose_rag.py`/`validate_diagnostic.py` (parked RAG-diagnostic
  tooling) still pinned to Gemini and now non-functional, not migrated (out of scope, low priority);
  `rag_benchmark.py`'s 92% figure not yet re-run against Groq to confirm it still holds.

- [x] **TPRM Interview Simulator, Tier 1** *(2026-08-18)*: new module, not a fix to an existing one.
  Picked up a "GRC Analyst Agent" idea from an earlier claude.ai conversation (never recorded in
  this project's own doc chain, which is why it wasn't in `MEMORY.md`) — scoped down from that
  blueprint's OpenRouter/Crawl4AI stack to reuse what this repo already has. New
  `backend/core/interview_sim.py`: two tables (`interview_sessions`, `interview_turns`), questions
  drawn from the real 26 seeded TPRM stages' `guidance`/`review_questions`/`evidence_to_collect`
  (vendor-scoped sessions interview against a vendor's actual open GAP/IN_REVIEW stages; method-
  scoped sessions use the real `applies_to_methods` filtering `create_integration` already uses —
  session length varies by real data, no fixed question count). Live Groq grading (same
  `max_retries=2, timeout=30` client config as `rag.py`) returns a 3-dimension rubric + feedback;
  an explicit `grading_failed` state means a failed grading call is never reported as a fabricated
  score — same honesty pattern as `_is_engine_failure`/ExecutiveHonesty. New `INTERVIEW_RUN`
  capability (analyst role), new `InterviewSimTerminal.jsx` registered in `App.jsx` +
  `TerminalSwitcher.jsx`. Full design rationale, the "why this is smaller than it looks" reuse
  argument, and the Tier 2/3 backlog (Framework Mapper hook, more scenario sources, session
  analytics) are in `Interview_Simulator_Roadmap.md`.
  **Verified, not just claimed:** smoke **44/44** (no regression), full pytest **50/50** (38 prior +
  12 new — deliberately LLM-call-frugal given the shared Groq daily token budget), and a Playwright
  browser pass (9/9 checks, zero console errors, zero failed requests) — the meaningful evidence
  there is a *screenshot*: an intentionally weak, off-topic test answer was graded **5/100** across
  all three rubric dimensions with specific feedback naming exactly what was missing, not a
  rubber-stamped high score. Committed and pushed (`0e60631`).
