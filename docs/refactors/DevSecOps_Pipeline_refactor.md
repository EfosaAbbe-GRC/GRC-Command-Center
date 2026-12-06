# DevSecOps pipeline: shift-left security gates, supply-chain pinning, change evidence

**Status:** DRAFT 2026-10-26, **revised the same day after a gap re-assessment (§11)**. **Phase 0
EXECUTED 2026-10-27** (owner's go; findings in §11). **D1 = (a), bot account set up
2026-10-28** (§5 item 5). **Phase 1 re-verified and revised 2026-11-30 (§12; workflow in
Appendix A); EXECUTED 2026-11-30 (owner's go; D6a, D7a; rows 48–50); PR #12 merged by the owner 2026-11-30 (`cf980bb`); E5 done (row 54).** Phase 2 awaits EXECUTE after it (GOVERNANCE.md §A). Needs **no Groq**, so it can run on a weekday. **Principle: shift left,
security first** (owner's standing rule): every gate is a test that fails before the fix, and
blocks merges after it.

**Why now:** the repo has **no CI at all**. Two outside prompts framed the gap:
- a LinkedIn GRC-engineering post: pipeline outputs as control evidence;
- Susan Shepard, *Build It in a Day, Own It Forever* (2026-10-19): a tool you build enters audit
  scope, so it needs its own IT general controls (change management, access, evidence integrity).

This draft makes Command Center produce that evidence **about itself**.

## 1. Gaps (verified 2026-10-26)

| ID | Gap | Evidence | Risk |
| --- | --- | --- | --- |
| G1 | **No CI** | no `.github/`, no workflow | every check depends on someone remembering to run it |
| G2 | **10 of 26 Python requirements unpinned** (`langchain*`, `sentence-transformers`, `sqlalchemy`, `asyncpg`, `numpy`…). The running image resolves to **153** packages. | `requirements.txt`; `pip freeze` | an image rebuild silently pulls newer versions. That's a supply-chain risk, **and a hidden benchmark variable** (already seen 2026-09-29: "rebuilds pull newer unpinned transitive deps") |
| G3 | **Base images pinned by tag, not digest:** `python:3.11-slim`, `node:20-alpine`, `nginx:alpine` (floating), `postgres:16-alpine`, `prodrigestivill/postgres-backup-local:16-alpine` | Dockerfiles, compose | the same tag can resolve to different contents |
| G4 | **The embedding model is downloaded at runtime, unpinned.** `rag.py` loads `HuggingFaceEmbeddings("all-MiniLM-L6-v2")` lazily on the **first question after each container start**, fetching the latest revision from Hugging Face. There's no revision pin, no local copy and no integrity check. | no model files anywhere in the container's filesystem after today's rebuild; the container reaches huggingface.co (HTTP 200); `rag.py:325–335` | **supply chain** (an upstream change or compromise alters every retrieval), **availability** (no internet, no RAG; a second loader hung on 2026-10-26), **reproducibility** (a silent benchmark variable). The FAISS index has a SHA-256 check; the model that reads it has none. |
| G5 | No SAST, no dependency-vulnerability scan, no image scan. **Dependabot is off.** | GitHub API, 2026-10-25 | known-vulnerable code ships unnoticed |
| G6 | **Secret scanning covers known token formats only.** GitHub push protection didn't (and wouldn't) catch the plain-text passwords removed on 2026-10-25. | that incident | the next generic secret gets pushed too |
| G7 | **`main` is unprotected;** commits go straight to it | GitHub API (404 on branch protection) | no enforced change record and no gate |
| G8 | **Tests aren't separated:** 4 unit files (`test_security_config`, `test_login_throttle`, `test_rag_grading`, `test_pii`) and 9 integration files that need the live stack, with no markers | file scan | CI can't run "the fast ones" |
| G9 | No SBOM, no build provenance | — | an auditor can't see what shipped |
| G10 | **The AI acts on GitHub as the owner.** Claude's `gh` session is the owner's own admin account. | `gh api user` | an AI-authored PR "approved" by the same identity isn't separation of duties; an admin token can also bypass any branch protection |
| G11 | **A second model is runtime-downloaded too:** the re-ranker `cross-encoder/ms-marco-MiniLM-L-6-v2` | `rag.py:351–352` | same as G4 |
| G12 | **The frontend healthcheck has never passed** (4,690 consecutive failures, ~39 h). `wget localhost` resolves to IPv6 `::1`; nginx listens on IPv4 only. The site itself serves fine (HTTP 200 on `127.0.0.1`). | `docker inspect` health log | a monitoring control that is always red is a blind one; a real outage would look identical |
| G13 | **The backend image is 7.46 GB:** `torch` ships with the full CUDA stack (15 `nvidia-*` packages + `triton`) on a CPU-only host, and `build-essential` (a compiler) stays in the runtime image | `pip freeze`; `Dockerfile.backend` | attack surface and CVE noise; the image may not fit a GitHub runner's ~14 GB free disk |
| G14 | **Public-repo basics missing:** no `SECURITY.md`; private vulnerability reporting off; secret scanning's non-provider (generic) patterns off | GitHub API | a finder has no private way to report; generic secrets go unflagged |
| G15 | **No container runtime hardening:** no `no-new-privileges`, no `cap_drop` | compose files | a compromised process keeps default Linux capabilities |

## 2. Design: four layers, cheapest first

| Layer | Where | Purpose |
| --- | --- | --- |
| **L0** | developer machine, before commit (optional `pre-commit`) | the fastest feedback: secrets and forbidden files never leave the laptop |
| **L1** | GitHub Actions on every PR and push to `main` | **the enforced gates** (§4) |
| **L2** | repository settings | gates can't be bypassed: branch protection, Dependabot |
| **L3** | scheduled weekly | new CVEs in unchanged code and images |

GitHub Actions is free for public repos. Nothing here calls Groq.

## 3. Phase 0: groundwork with no behaviour change (do first)

Each step is verified to change **nothing** at runtime, so the benchmark series stays comparable.

0. **Record the baseline first:** `pip freeze` of the running image (captured 2026-10-26, 153
   packages), the pytest count (README says 89 passed, 1 skipped; re-measured on execute), and
   the image size.
1. **Lock Python deps to exactly what runs today.** Rename the hand-written list to
   `backend/requirements.in` and compile it with pip-tools (`--generate-hashes`, constrained to
   the captured freeze) into a hashed `backend/requirements.txt`. That `.in`→`.txt` pair is the
   layout Dependabot's pip updater understands; a custom `requirements.lock` name would be
   skipped. **Compile inside `python:3.11-slim`, not on Windows**, because platform markers
   resolve differently. The Dockerfile installs `pip install --require-hashes -r requirements.txt`.
   **Verify:** `pip freeze` in the rebuilt image ≡ the baseline (empty diff).
2. **Pin base images by digest** (`image@sha256:…`). `postgres:16-alpine` and the backup image are
   still on this machine, so their in-use digests are pinned exactly. **Honest limit:**
   `python:3.11-slim`, `node:20-alpine` and `nginx:alpine` have been pruned locally, so the digest
   the current images were built from can't be recovered. Those three are pinned to today's
   registry digest. **Corrected on execution:** today's digest carries Python **3.11.18** (the old
   image had 3.11.17), a patch release. The Python packages are what matters for the benchmark,
   and those are hash-locked (step 1); old and new images give bit-identical embeddings and
   re-ranker scores (§11 row 20). OS packages may differ.
   Dependabot (L2) proposes digest bumps as reviewable PRs instead of silent drift.
3. **Bake both models into the image at pinned revisions (fixes G4, G11):**
   - a build step `snapshot_download(<repo>, revision=<commit sha>)` into `/opt/models` for
     **`sentence-transformers/all-MiniLM-L6-v2` and `cross-encoder/ms-marco-MiniLM-L-6-v2`**;
   - `HF_HOME=/opt/models` and **`HF_HUB_OFFLINE=1` at runtime**, so the backend can't fetch
     models from the internet at all;
   - `rag.py` is unchanged (same model name), which keeps benchmark isolation;
   - the revision pinned is the one Hugging Face serves today. **Resolved on execution:** the
     Hugging Face API shows each repo's `main` last changed on 2026-06-01 (embedder) and
     2026-08-09 (re-ranker), both before v8 (2026-09-27). So v8–v11 downloaded exactly the pinned
     revisions. Pins: `all-MiniLM-L6-v2@1110a243…`, `ms-marco-MiniLM-L-6-v2@233902d2…`, plus the
     sha256 of each `model.safetensors`, which the build checks (`docker/bake_models.py`);
   - **Verify:** with outbound network blocked, the first question still works (test stack, no
     Groq needed for the embedding step); and the image's model files hash-match the pinned
     revision.
4. **Test markers (G8):** `pytestmark = pytest.mark.integration` in the 9 stack-dependent files;
   register the marker in `pyproject.toml`. CI runs `-m "not integration"`.
   **Trap found on re-assessment:** markers deselect tests *after* their modules are imported, and
   `tests/_creds.py` raises at import when there is no `.env` (by design: no fallback). In CI the 9
   integration modules would crash collection before the marker could skip them. Fix: integration
   modules get credentials from a fixture that resolves them lazily (still no fallback, still
   fails loudly when the stack is actually used), plus a unit test that collection succeeds with no
   `.env` present.
4a. **Small fixes with no runtime effect:**
   - frontend healthcheck `localhost` → `127.0.0.1` in `Dockerfile.frontend` and both compose
     files (G12);
   - backend: `security_opt: [no-new-privileges:true]` and `cap_drop: [ALL]` (it already runs as a
     non-root user and needs no capabilities) (G15);
   - backend: a multi-stage build so `build-essential` stays in the builder stage (G13); verified
     by the same empty `pip freeze` diff;
   - stale text: the backend image `LABEL` still says "Gemini 2.0 Flash RAG + RBAC + SQLite", and
     the single-worker comment cites SQLite. The real reason now is that the login throttle is
     in-memory and needs one worker.
   **Not in this change:** CPU-only `torch` would cut the image by gigabytes, but it changes the
   runtime numerics library, so it's a benchmark variable. It gets its own draft and benchmark
   check after the v12 verdict (2026-11-07).
5. **New policy tests: red first, then they guard** (unit, no stack):

| Test | Asserts | Guards |
| --- | --- | --- |
| `test_compose_policy.py::test_published_ports_are_loopback` | every `ports:` entry in both compose files starts with `127.0.0.1:` | 2026-10-25 S1 |
| `…::test_backend_runtime_hardening` | backend has `no-new-privileges` and `cap_drop: [ALL]` | G15 |
| `…::test_healthchecks_use_ipv4_loopback` | no healthcheck probes `localhost` | G12 |
| `test_collection_without_env` | the test suite collects with no `.env` present | the CI trap in step 4 |
| `…::test_secrets_are_required` | every `*PASSWORD*`, `*SECRET*`, `*API_KEY*` interpolation is `${VAR:?…}`, never `:-default` | S3 |
| `test_dockerignore_policy.py` | `.env` patterns are unanchored (`**/.env`); `**/*.db` excluded | S2 |
| `test_image_hygiene` (CI image job) | the built image has no `.env`, `*.db`, `tests/`; runs as non-root; model present; `HF_HUB_OFFLINE=1` | F3 + G4 |
| `test_golden_mappings_hygiene.py` | (from the v12 draft) no benchmark question copied into a trigger | benchmark integrity |
| `test_requirements_locked` | every requirement in the compiled `requirements.txt` is `==` with `--hash` | G2 |

## 4. Phase 1: the CI workflow (`.github/workflows/security.yml`)

**Revised 2026-11-30 after a re-verification run against the real repo (§12).** The original
table is kept in §12's "what changed" list. Full proposed workflow: **Appendix A**.

Workflow default `permissions: contents: read`. Each job elevates only what it needs. **Every
action is pinned to a full commit SHA** (a tag can be moved; an SHA can't). Also:
`actions/checkout` with `persist-credentials: false`; no `pull_request_target` trigger; a fixed
runner image (`ubuntu-24.04`, not `-latest`); a timeout on every job.

**Scanners run as checksum-pinned binaries, not marketplace actions.** In March 2026 an attacker
rewrote all but one of the version tags of `aquasecurity/trivy-action` (sources count 75 of 76 or
76 of 77) to point at a credential stealer
(GHSA-69fq-xp46-6x23 / CVE-2026-33634). Anyone who pinned a tag ran it; anyone who pinned a commit
SHA didn't. So Trivy and gitleaks are downloaded from their official GitHub releases at a fixed
version and the workflow checks a sha256 written into the workflow itself (a re-published file
fails). The only actions used are GitHub's own (`actions/*`, `github/codeql-action`).
`gitleaks-action` is also out on its own terms: since v2 it's under a commercial licence (free for
repos owned by a personal account, like this one, but its terms would need tracking, and a licence
key is checked with a third party, keygen.sh, when one is needed); the gitleaks CLI is MIT.
*(QA 2026-11-30: first wording said it "sends licence data", which overstated it for a personal
account.)*

| Job | Tool | Blocks the merge when | Evidence produced |
| --- | --- | --- | --- |
| `secrets` | **gitleaks 8.30.1** CLI, full history, default rules **plus one custom rule** (`assigned-password`, §12 row 33) | any finding not in the reviewed **ignore list** (~~`.gitleaks-baseline.json`, 34 historical entries~~ `.gitleaksignore`, 33 fingerprints for 34 findings, row 48; all from before the 2026-10-25 rotation, reasons in `docs/security/accepted-findings.md`) | SARIF in the Security tab |
| `unit` | pytest `-m "not integration and not image"`, Python 3.11, installing only a small hashed set (`backend/requirements-ci.txt`, D7) | any failure | JUnit report |
| `sast` | **CodeQL** (python, javascript-typescript), `security-extended` | reports from day one; *blocking* on new high alerts needs Phase 2's code-scanning merge rule (a job can't block on its own alerts) | Security tab alerts |
| `deps` | **Trivy 0.76.2** `fs` on `backend/requirements.txt` and `package-lock.json` (one tool with severities; replaces pip-audit and npm audit, §12 row 35) | **any CRITICAL**, fixed or not, unless accepted in `.trivyignore.yaml` with owner, reason and expiry (D6). HIGH and below: reported | SARIF + JSON |
| `image` | free runner disk → build both images → `test_image_hygiene` (`-m image`) → **`test_pii.py` inside the built image** (§12 row 34) → Trivy image (vuln + secret) + Trivy config (Dockerfiles, compose) | hygiene or PII failure; any secret; any CRITICAL not accepted | SARIF + JSON |
| `sbom` | Trivy → **CycloneDX SBOM** per image; **`actions/attest`** (provenance + SBOM; it replaced `attest-build-provenance` and `attest-sbom`, which are now wrappers/deprecated, row 42), **on pushes to `main` only** | — (always produced) | signed attestations, SBOM artifacts (90-day retention) |
| `policy` | inside `unit`: new `test_ci_policy.py` (every `uses:` is a 40-hex SHA; default permissions read-only; no `pull_request_target`; `persist-credentials: false`; CI requirement pins equal the main lock) and `test_accepted_findings.py` (every exception has owner, reason, future expiry) | any failure | JUnit report |

**Phase 1 alone doesn't enforce anything.** Until Phase 2 turns on branch protection with
required checks, a red job is a warning a person can ignore. Phase 1 makes the evidence; Phase 2
makes it binding.

**Honest limit on attestations:** the images aren't published anywhere. The laptop builds its own,
so the attestations describe what *CI* built, not byte-for-byte what runs locally. The lock file
and digest pins make the two builds the same inputs; they don't make them the same artifact. The
real fix, "build once in CI, push to a registry, compose pulls by digest", is named in §7 for after
the image is slimmed.

**Image hygiene scope:** "runs as non-root" applies to the backend. The frontend's stock
`nginx:alpine` starts its master process as root, so it's a recorded exception with an expiry
until it moves to an unprivileged nginx image (§7).
| `frontend` | `npm ci` + `eslint` | lint errors | log |

**Exceptions are risk acceptances, not silence.** Any accepted finding goes in `.trivyignore` /
`.gitleaks.toml` with **an owner, a justification and an expiry date**, the same discipline as the
TPRM module's `risk_acceptances`. Expired entries fail the build. Trivy enforces expiry natively
(`exp:` in `.trivyignore`); gitleaks has no expiry field, so a small checker test reads the
owner, reason and expiry from each allowlist entry and fails on any missing or past date.

**Baseline policy** (revised 2026-11-30, D6; the original is in §12):

- secrets, unit, policy and hygiene gates **block from day one**;
- vulnerability gates block **every CRITICAL** from day one. The original rule, "CRITICAL *with a
  fix*", would have let today's only critical through silently: `python-jose` (the JWT library)
  has an unfixed critical (§12 row 36). A finding with no fix now needs a written, expiring
  acceptance instead of passing by default;
- HIGH is reported, not blocking, **until the dependency-remediation draft lands** (§12 row 35:
  32 HIGH-with-fix Python findings and 8 npm today). Then HIGH-with-fix becomes blocking. That's a
  dated condition, not "the first week", because a week wouldn't fix 40 findings.

That avoids a gate that is red on every PR (which teaches everyone to ignore it) without leaving
it open-ended.

## 5. Phase 2: repository guardrails (owner approves each; applied via `gh api`)

1. **Dependabot** alerts and security updates on. `.github/dependabot.yml` for pip, npm, docker and
   github-actions, weekly, grouped.
   **Benchmark rule:** a runtime dependency bump changes what the benchmark measures. So security
   fixes merge any time and are logged in the benchmark history; non-security bumps wait until
   between benchmark series (~~not during v12: 10-31 to 11-07~~; *updated 2026-11-30:* not before
   the v13.1 run on Sat 2026-12-05).
2. **Branch protection on `main`:** require a PR; required status checks = the §4 jobs; 1
   approving review from a code owner; dismiss stale approvals; approval of the most recent push
   required; no force-push; no deletion; **admins included**. Break-glass means the owner
   temporarily lifts protection, which GitHub records in the audit log, and the reason is noted in
   `SESSION.md`.
3. **`CODEOWNERS`:** the owner owns `.github/`, `.gitleaks.toml`, `.trivyignore`, the policy
   tests, both Dockerfiles and both compose files. **That stops anyone, the AI included, from
   quietly weakening a gate in the same PR that would have failed it.**
4. **Public-repo basics (G14):** add `SECURITY.md` (how to report a vulnerability privately);
   turn on private vulnerability reporting and the generic (non-provider) secret-scanning
   patterns.
5. **Decision D1: the change flow.**
   - **(a) PR-based with a separate identity for the AI, recommended.** Re-assessment found the
     original wording overclaimed: Claude's `gh` login *is* the owner's admin account (G10), so a
     PR it opened would show the owner as author and approver, and its token could bypass
     protection. Real separation of duties needs **a second GitHub account for the AI** (GitHub
     allows one free machine account per person) with write access to this one repo and no
     admin. It can push branches and open PRs; it can't approve its own PR, merge past
     protection, or change settings. Then the record is honest: the bot proposed, the owner
     approved, the checks passed. That's real CM-3 / AC-5 evidence, and Shepard's "AI proposes,
     human commits" enforced by the platform.
     **DONE 2026-10-28 (owner at the keyboard, guided):** bot account **`Grcbot2026`** (2FA on),
     repo collaborator (write, not admin). The drafted "fine-grained token" was **not possible**
     (§11 row 29), so it holds a **classic** token, scopes `repo` + `read:org` + `workflow`,
     **expires 2027-01-26** (90 days; renew before then; *regenerated 2026-11-01, now expires 2027-01-31*). Its reach is this repo only because
     **the bot is never added to any other repo** (standing condition). The owner's admin login
     was removed from this machine's `gh` and credential store, so the AI has no stored admin
     credential; the owner approves, merges and changes settings in the browser. Commits from
     this clone carry the bot's identity (repo-local `git config`).
   - **(a′) PR-based, same identity:** if the owner prefers not to create a second account, the
     PR flow still gives gates and a change record. But separation of duties is then
     **procedural** (commit trailers say who wrote what), not enforced, and the docs will say so.
   - **(b)** Keep direct pushes; checks run after the fact. A weaker gate: CI reports, but can't
     block.

## 6. Phase 3 (optional): local `pre-commit` (L0)

gitleaks + a block on committing `.env` / `*.db` / files over 5 MB + the unit tests. CI is the
enforced backstop; this only makes failures arrive sooner.

## 7. Later (named so they aren't forgotten)

- **Integration tests in CI.** They need a synthetic corpus and index fixture (the real corpus
  isn't in the repo, by design) and compose in CI with throwaway secrets. This is also where the
  database-hardening tests from the owner's pending security change will run.
- **L3 schedule:** a weekly Trivy rescan of the published images, so new CVEs appear in code that
  didn't change.
- **DAST:** an OWASP ZAP baseline scan against the test stack in CI.
- Signed commits.
- **CPU-only `torch`** (G13): its own draft with a benchmark check, after the v12 verdict.
- **Build once, deploy the same artifact:** CI pushes images to GHCR, compose pulls by digest, so
  the attestation covers what actually runs.
- **Frontend on an unprivileged nginx image**, which clears the non-root exception.
- **Egress allow-list:** once the models are baked in, the backend needs outbound access only to
  the Groq API. Restrict the rest (defense in depth).
- **OpenSSF Scorecard** as an outside measure of the repo's security practices.
- **Test tooling in the runtime image.** `pytest` is in the lock because the documented PII test
  runs inside the container (the host has no spaCy). A separate test image (runtime + pytest)
  would keep it out of production.
- **`pip` 24.0 from the base image** stays in the runtime image. Leave it for Phase 1's dependency
  audit to report, so that gate is seen failing on a real finding before the fix.

## 8. Control evidence it produces (supports, does not by itself satisfy; mappings hand-reviewed)

| NIST SP 800-53 | Evidence from this pipeline |
| --- | --- |
| CM-3 Configuration change control | PR record: draft cited, checks passed, owner's merge (D1a) |
| AC-5 Separation of duties | bot identity authors, owner approves; enforced only under D1(a), procedural under D1(a′) |
| CM-2 / CM-6 Baseline and settings | policy tests on ports, secrets and images |
| CM-8 Component inventory | CycloneDX SBOM per build |
| RA-5 Vulnerability monitoring | Trivy, pip-audit, npm audit, Dependabot, CodeQL |
| SI-2 Flaw remediation | Dependabot PRs + expiring exceptions |
| SA-11 Developer testing | unit + policy tests + SAST on every change |
| SR-3 / SR-4 / SR-11 Supply chain, provenance | digest/hash pinning, pinned model revision, build-provenance attestations |
| IA-5(7) No embedded static authenticators | gitleaks with generic rules |
| AC-6 Least privilege | read-only default token; per-job permissions |

## 9. Verification: prove each gate fails before trusting that it passes

On a throwaway branch, open **deliberately bad PRs**. Each must go **red**, then be closed:

| Bad change | Gate that must fail |
| --- | --- |
| add `API_PASSWORD=Sup3rS3cret!x9` to a tracked file | `secrets` (**default rules alone pass it**, verified 2026-11-30; needs the custom rule, §12 row 33) |
| add `ADMIN_PASSWORD=…` (`.txt`), `POSTGRES_PASSWORD: …` (`.yml`) | `secrets` (same) |
| add a GitHub action by tag (`uses: x/y@v1`) | `unit` (`test_ci_policy.py`) |
| a CRITICAL finding with no acceptance entry | `deps` |
| change a compose port to `"8001:8001"` | `unit` (`test_published_ports_are_loopback`) |
| add a `:-defaultpw` fallback to a secret | `unit` (`test_secrets_are_required`) |
| copy benchmark #16 into a trigger | `unit` (golden hygiene) |
| remove `**/.env` from `.dockerignore` and add a dummy `backend/.env` | `image` (hygiene) |
| unpin a requirement | `unit` (`test_requirements_locked`) |
| change a workflow file from the bot account | merge blocked until code-owner review (`CODEOWNERS`) |
| the bot tries to approve or merge its own PR | refused by the platform (D1a only) |
| add an exception with a past expiry date | `unit` (exception checker) |

Then:
- one clean PR goes fully green;
- **after Phase 0:** `pip freeze` diff is empty; **both** models work with egress blocked; the
  pytest count equals the recorded baseline plus the new tests; readiness is ready; the frontend
  shows **healthy**.

## 10. Order and timing

**Updated 2026-11-30:** Phase 0 done (10-27). **Phase 1 on a weekday this week**, as its own
PR from the bot. It changes no runtime code (one lint-only line in `AgentStatus.jsx`, §12 row 37,
which needs no redeploy), so Saturday's v13.1 run (2026-12-05) still measures exactly what's
deployed. Saturday's run PR is then the first real change to go through the workflow (reporting
only). **Phase 2** after that, with the owner in the browser. **Dependency remediation** and the
**`python-jose` → PyJWT** move get their own drafts after Saturday (both touch runtime).

~~**Phase 0 → 1 → 2 this week (no Groq).** Then **Saturday's security change becomes the first change
to go through the pipeline as a PR**, which proves the gates on a real change.~~ *(Original
2026-10-26 plan; Phases 1–2 didn't happen that week, see HANDOFF.)*

*Original 2026-10-26 note, still true for Phase 0:* Phase 0 rebuilds the images, but with identical Python packages and models pinned to the revision
served today (verified, §3), so the v12 benchmark series isn't disturbed. If the bot account
(D1a) isn't ready by Saturday, Saturday's change goes in under documented break-glass rather than
waiting.

## 11. Re-assessment log (2026-10-26, before any execution)

The owner asked for a gap check before EXECUTE. Read-only checks against the live system found:

| # | Finding | Draft change |
| --- | --- | --- |
| 1 | D1 overclaimed: the AI's GitHub identity is the owner's admin account | G10; D1 split into (a)/(a′); AC-5 row; `CODEOWNERS` |
| 2 | A second runtime-downloaded model (re-ranker) | G11; step 3 covers both |
| 3 | CI would crash at test collection (`_creds` raises at import) | step 4 trap + fix + guard test |
| 4 | Frontend healthcheck failing for ~39 h (IPv6 `localhost`) | G12; step 4a; policy test |
| 5 | Three base-image digests unrecoverable (pruned locally) | step 2 honest limit |
| 6 | 7.46 GB image: CUDA torch + compiler in runtime | G13; multi-stage now; CPU torch later |
| 7 | A `requirements.lock` name that Dependabot wouldn't update | step 1: `.in` → `.txt` |
| 8 | gitleaks' first run would go red on already-public history | baseline file, not allowlist |
| 9 | gitleaks has no expiry field, so "expired fails" was unenforceable | checker test |
| 10 | Dependabot bumps would silently move the benchmark | benchmark rule in §5 |
| 11 | Attestations overclaimed: they describe CI's build, not the laptop's | honest limit + §7 |
| 12 | No `SECURITY.md`, private reporting off, generic secret patterns off | G14; §5 item 4 |
| 13 | No `no-new-privileges` / `cap_drop` | G15; step 4a |
| 14 | Stale facts: test count (77 vs README 89), "Gemini … SQLite" label | step 0; step 4a |

### Found during Phase 0 execution (2026-10-27)

| # | Finding | Action |
| --- | --- | --- |
| 15 | **G2 happened for real.** The 2026-10-26 rebuild (security fixes A/B) re-resolved the unpinned requirements and pulled `preshed 3.0.14`, a spaCy dependency released 10-24 and **yanked upstream** ("Loading issue"). Every spaCy tokenizer call raised `OverflowError`, so PII redaction failed for every input. Redaction fails closed, so **no unredacted text left the system, but every chat question and interview answer was refused** from 2026-10-26 22:11 UTC. Reproduced in the old and new image; `preshed 3.0.15` (upstream's fix) and the older 3.0.13 set both work. | lock moved to `preshed==3.0.15` (one package; benchmark questions are untouched by redaction, by design); `preshed!=3.0.14` in `requirements.in` with the reason |
| 16 | **The system reported "healthy" all night during that outage.** A failed PII warm-up was only logged. | warm-up now runs a real redaction probe; `/health` and `/readiness` report `pii_redaction`, so the outage shows as degraded |
| 17 | Nothing short of running redaction **inside the built image** would have caught #15 (the host has no spaCy) | `test_image_hygiene.py::test_pii_redaction_works_in_image`; CI's image job runs it |
| 18 | The bake left one model cache file the app user couldn't read; the library logged "Permission denied" and carried on | cache made world-readable; the image test fails on that warning |
| 19 | `cap_drop: [ALL]` means even `docker exec -u root` can't delete read-only files it didn't make writable, which broke the documented PII test cleanup | `chmod` added to the documented procedure; the hardening stays |
| 20 | Pinned models confirmed against live use: the running container's own cache held exactly the pinned revisions, and old vs new image give **bit-identical** embeddings (max diff 0.0) and re-ranker scores | — |
| 21 | The new base digest carries Python 3.11.18 (old image 3.11.17); step 2 had claimed 3.11.17 | step 2 corrected; row 20 covers the benchmark effect |
| 22 | Policy tests landed as `test_repo_policy.py` (10 tests), `test_suite_hygiene.py` (2) and `test_image_hygiene.py` (5, `-m image`), not the file names in step 5. Red check: 12 failed against the pre-Phase-0 files; the 5 that passed guard the 2026-10-25 fixes | — |
| 23 | Step 4's credential fixture wasn't needed: `conftest.py` skips importing the 9 integration modules when the run excludes `integration`, and a full run without secrets still fails loudly (both tested) | — |
| 24 | Image 7.46 → 7.34 GB (compiler gone); CUDA `torch` is the rest, deferred as planned | — |

### Found in the 2026-10-27 morning review (owner asked to review and verify before moving on)

| # | Finding | Action |
| --- | --- | --- |
| 25 | Row 16's fix only reported the **start-up** probe: a redaction failure later would still show "healthy", and a one-off warm-up glitch would show "error" forever | `redact()` records every real call's outcome; `test_pii.py::test_status_follows_live_calls_not_just_warm_up` (red first, then 23/23 on test and dev) |
| 26 | A timed-out image test left its container running (killing the docker CLI doesn't stop it) | containers are named and removed on timeout; timeout 300 → 600 s (the host is shared, and the models took > 5 min to load under load) |
| 27 | **Zombie processes:** uvicorn as PID 1 doesn't reap orphans. Twice, after an in-container test run, the test backend couldn't be stopped until Docker force-killed it (exit 137), and compose left a half-renamed container | `init: true` on both backends; policy test extended. Checked both ways: orphan probe gives 1 zombie without init, 0 with; the container now exits on SIGTERM (143) |
| 28 | Deployed dev image vs lock: identical (154 pinned packages), plus `pip`/`wheel` from the base image | — |

### Found while setting up D1a (2026-10-28, checked before the owner made the token)

| # | Finding | Action |
| --- | --- | --- |
| 29 | **D1a as drafted couldn't work.** GitHub's docs list, as a known gap, using a fine-grained token "to contribute to repositories where the user is an outside or repository collaborator". The bot is a collaborator on a repo owned by another personal account, so a fine-grained token can't push here. | classic token instead (owner's choice over a GitHub App or same identity); reach is held to this repo by the standing condition in §5 item 5 |
| 30 | A `public_repo`-only classic token would still fail: `gh auth login` requires `repo` and `read:org` (`HeaderHasMinimumScopes` in the gh source). The only way round it is a plain-text `GH_TOKEN` environment variable. | `repo` + `read:org` (the bot owns no repos and is in no orgs, so the real reach is unchanged) and `workflow`, which Phase 1 needs to push `.github/workflows/`; Phase 2's `CODEOWNERS` gates those files |
| 31 | `gh auth logout` for the owner left a `gh:github.com:<owner>` entry in Windows Credential Manager, and a second owner token from another GitHub client sat there too | both deleted (the second only via the Windows API; `cmdkey` rejects targets containing `/`); `gh api user` → `Grcbot2026`. Not airtight: the AI runs as the owner's Windows user, so this removes the stored path to admin rather than every path |

## 12. Phase 1 re-verification (2026-11-30, before EXECUTE)

The draft was five weeks old, so each Phase 1 claim was checked against the real repo before
asking for EXECUTE. All checks were **read-only or in throwaway containers**: a fresh clone of
`main` (`598f8b8`) in a scratch folder, the pinned `python:3.11-slim` base image, no secrets file.
Nothing was committed, pushed or changed on GitHub.

### Findings

| # | Finding | Draft change |
| --- | --- | --- |
| 32 | **Repo state unchanged since October:** no `.github/`; `main` unprotected (`protected: false`, no rulesets); private vulnerability reporting off. ~~Dependabot alerts endpoint 404~~ *(QA: a 404 there is also what a non-admin gets, so it doesn't prove Dependabot is off)*. The bot gets 403 on the Actions settings (write access can't read them) | Phase 2 still needed as drafted. Owner checks in the browser: Dependabot alerts on/off; Actions → "workflow permissions: read" and "require approval for outside contributors" |
| 33 | **The secrets gate as drafted would have missed the main thing it was for.** gitleaks' default rules on the full history (148 commits) found 5 items, all from April. Probed with four plain-text passwords, **defaults caught 1 of 4** (only a quoted Python string). §9's first bad PR, `API_PASSWORD=Sup3rS3cret!x9`, would have gone **green**. A custom rule (Appendix B) catches **4 of 4**; on today's tree it flags 1 line (`test_security_config.py:58`, a deliberately public, deny-listed old password used to test the deny-list) and on history 34 lines ~~(the passwords from before the 2026-10-25 rotation)~~ *(QA 2026-11-30, each hit checked against the deny-list, values masked: 26 are deny-listed values; 2 are April test-run JWTs signed with a key rotated since; **6 are two values the deny-list doesn't contain**, row 41)*. A first, simpler version of the rule flagged 72 lines of ordinary code in today's tree; the second filters out variable names, `true`/`false` and constants. **Baseline checked:** with the 34 recorded as a redacted baseline, the history scan is clean, and a new probe password committed on top is caught | custom rule; baseline of 34 with reasons; three more bad PRs in §9. ~~one inline `gitleaks:allow` for the test line~~ *(QA: not needed. The commit that added that line is already in the history baseline, so CI won't re-flag it; an inline allow only matters for a Phase 3 pre-commit scan)* |
| 34 | **Unit job simulated with no secrets:** 17 packages (the exact hashed lines from `requirements.txt` that the unit tests need) → **190 passed, 1 skipped, 5 deselected in 12 s**; `pip check` clean. **The one skip is all of `test_pii.py`** (it skips when Presidio isn't installed), so the module guarding the October PII outage would never run in CI. Run inside the built image instead: **23/23 passed in 26 s, with no network** (checked today on the dev image) | `unit` installs `backend/requirements-ci.txt`; `image` job runs `test_pii.py` inside the image (D7) |
| 35 | **Dependencies on day one** (Trivy 0.76.2, cross-checked with pip-audit 2.10.1). **Python: 94 findings**: 1 CRITICAL, 33 HIGH, 51 MEDIUM, 9 LOW. HIGH with a fix: **32**, in `pypdf` 20, `pyasn1` 4, `python-multipart` 4, `cryptography` 2, `starlette` 2. ~~Two matter most for this app because it takes uploads~~ The app does take uploads (`tprm.py` evidence upload, FastAPI `UploadFile`), so two go first in the remediation draft: `python-multipart` arbitrary file write by path traversal (CVE-2026-24486, fixed in 0.0.22; we run 0.0.9) and a `starlette` form-size limit that's silently ignored (DoS). *(QA: whether either is reachable through our upload route isn't verified; the first wording implied it was.)* pip-audit agrees (93 unique) but gives **no severities**, so it can't drive a severity gate. **npm: 11** (8 HIGH, 3 MEDIUM), all fixable, all build-time tools (`nanoid`, `browserslist`, `postcss`, `source-map-js`) that aren't shipped to the browser. ~~The base image's own `pip` 24.0 and `setuptools` 79 add 15 more~~ *(QA: 15 counted duplicates, and `setuptools` 79.0.1 is in `requirements.txt`, so it's already in the 94.)* The base image's own `pip` 24.0 adds 6 more (predicted in §7) | Trivy alone for `deps` (pip-audit and npm audit dropped: same data, no severity). HIGH reported until a **dependency-remediation draft** (own draft, after Saturday). `pypdf` is used only when the index is built (`rag.py` `initialize_index`), so a bump changes answers only after a re-ingest; and `starlette` 0.50 → 1.x is a major version, so both get care in that draft |
| 36 | **`python-jose` 3.5.0, the JWT library behind every login:** CRITICAL CVE-2026-85394 (algorithm confusion: an attacker signs a token using a public key as if it were the HMAC secret), **no fixed version exists**; its `ecdsa` dependency adds a HIGH with no fix (Minerva timing attack). `auth.py` uses one HMAC secret and a fixed `algorithms=[…]` list and has no public key, so it's *likely* not exploitable here. **Likely isn't verified:** that check belongs in its own draft. ~~The library is unmaintained~~ Its last release is 3.5.0 (2025-05-28, PyPI) and this critical has no fix, so the real fix is moving to PyJWT | the original rule ("CRITICAL **with a fix** blocks") would have let this pass silently. New rule: every CRITICAL blocks unless it has an expiring acceptance (D6). One entry: owner Efosa, expiry 2027-01-15, tied to the PyJWT draft |
| 37 | **ESLint: 1 error today** (`src/components/AgentStatus.jsx:20`, an unused `err` in a `catch`). The frontend job would be red on its first run | fix in the Phase 1 PR (`catch {`); behaviour identical, no redeploy |
| 38 | **Versions pinned** (looked up 2026-11-30; each at least 2 weeks old when pinned, so the community has time to spot a bad release; the trivy-action tag hijack was live for about 12 hours): `actions/checkout` v7.0.1, `setup-python` v7.1.0, `setup-node` v7.1.0, `upload-artifact` v7.0.2, `codeql-action` **v4.39.3** (v4.39.4/.5 skipped, under 2 weeks old), ~~`attest-build-provenance` v4.2.2, `attest-sbom` v4.1.0~~ **`actions/attest` v4.2.2 (2026-08-04)** (row 42), gitleaks 8.30.1, Trivy 0.76.2. Both binaries' sha256 matched their release checksums on download | Appendix A. **Limit:** a checksum from the same release page proves the file isn't swapped *later*; it doesn't prove today's file is clean. E4 checks Trivy's Sigstore signature once |
| 39 | Stale text: the `deps` row named `requirements.lock`, a file Phase 0 decided against (`.in` → `.txt`) | fixed |
| 40 | CodeQL can't fail a job on its own alerts; blocking on a new high alert is a repository rule (code-scanning merge protection) | `sast` row says so; Phase 2 item |

### QA pass on this section (2026-11-30, same day, owner asked for a gap check)

Every claim above was re-checked, not re-read. Corrections are struck through in place, with the
reason next to them. New findings:

| # | Finding | Draft change |
| --- | --- | --- |
| 41 | **Older gap the new rule surfaced: the 2026-10-25 deny-list is incomplete.** Two values that are public in git history aren't in `KNOWN_PUBLIC_PASSWORDS`, and the backend's own `password_problem()` would **accept both** (each is 12+ characters and not listed). One was **the admin password in the April IAM tests** (`test_iam_07.py`/`test_iam_08.py` at `f3db1ca`, 2026-04-04, used in logins that assert HTTP 200; replaced two days later in `ae37fc7`). The other is a placeholder from the April `.env.example` (since deleted). The deny-list's comment says it holds "every password value that has ever been public", which isn't true. Every account was rotated on 10-25, so this is no known current exposure, but nothing stops someone setting one of these again. *Not checked against the live password hashes; that's the owner's call.* | **Not in Phase 1** (it changes a runtime file and needs a rebuild, so after Saturday): add both values to the deny-list, failing test first, and correct the comment. This is the custom rule's first real catch. **Done 2026-12-05 (row 56)** |
| 42 | `actions/attest-sbom` is **deprecated** in favour of `actions/attest` (warning in its README), and `attest-build-provenance` v4 is "simply a wrapper on top" of it | one action, `actions/attest` v4.2.2 (`1e69f48a…`, 2026-08-04), used twice (provenance, then SBOM) |
| 43 | Two workflow mistakes found on re-read: `cancel-in-progress: true` would cancel a running `main` run when the next push lands, losing that run's evidence; and attestations ran on **every PR push**, each one written to the public Sigstore transparency log | cancel only PR runs; attest on pushes to `main` only (Appendix A) |
| 44 | **Node 20 reached end of life on 2026-04-30** (nodejs/Release schedule): no security fixes since. It builds the frontend (`Dockerfile.frontend`'s builder stage), and the CI lint job uses the same version | dependency-remediation draft: Node 22 (supported to 2027-04-30) or 24 (to 2028-04-30); CI follows the Dockerfile |
| 45 | Frontend job simulated on a clean clone in the pinned `node:20-alpine`: `npm ci --ignore-scripts` works and ESLint gives the same single error as row 37 | confirms row 37 in CI conditions |
| 46 | **Trivy's expiry check, tested:** with a valid acceptance (expiry 2027-01-15) the CRITICAL gate passes; with the same entry dated 2026-11-01 it fails; with no file it fails. §4's "expired entries fail the build" is true for Trivy; gitleaks still needs the checker test | — |
| 47 | **The image gate would have been red on day one; the draft expected green.** Both deployed images scanned with Trivy 0.76.2 (from saved image files, offline). **Backend** (Debian 13.7): 370 findings (268 OS packages, 102 Python), **0 secrets**, and its only CRITICAL is `python-jose` (row 36, already accepted). **Frontend** (`nginx:alpine` pinned 2026-10-26, Alpine 3.24.3): 84 findings, 0 secrets, and **1 CRITICAL with a fix: `brotli-libs` CVE-2026-111497**, plus HIGHs with fixes in `curl`/`libcurl`, `libexpat`, `libxml2`, `libxslt`. CI builds from the same pinned digest, so it would find the same. *Process note: a timed-out scan left its container running and holding Trivy's cache, the same trap as row 26; containers are now named and stopped explicitly* | **D6 now means two acceptances:** `python-jose` (to 2027-01-15) and `brotli-libs` (**short expiry, 2026-12-15**: a fix exists, so this is a deferral, not a risk acceptance). Fix = bump the `nginx:alpine` digest, first runtime change after Saturday (the frontend doesn't affect benchmark answers, but no image changes before the run). E2's expectation corrected below |

### Found during Phase 1 execution (2026-11-30, owner's "Execute" = D6a with two acceptances, D7a)

| # | Finding | Action |
| --- | --- | --- |
| 48 | **gitleaks' JSON baseline only matches if it stores each commit's author name and email.** Tested: the same 34 entries with `Author`/`Email` (or more) removed stop matching, and all 34 come back. Committing the baseline would have copied the owner's personal email into a file in a public repo | switched to **`.gitleaksignore`**: 33 bare fingerprints (`commit:path:rule:line`; the two JWTs share one line). Tested: all suppressed; remove one line and exactly that finding returns; a new password committed on top is still caught. No email, no secret. `.gitleaks-baseline.json` is not created |
| 49 | Red first: the two new test files (26 tests) failed 6 of 6 checks on the real files before those files existed; the 20 checks that feed the checkers bad examples passed (they prove each checker can fail). After adding the files: **26/26**, and the CI unit command in a clean container: **216 passed, 1 skipped (PII, row 34), 5 deselected** (190 before + 26) | — |
| 50 | Register expiries: history findings whose values are deny-listed expire **2027-11-30** (yearly review); the 5 groups holding a value **not** on the deny-list (row 41) expire **2026-12-31**, so the unit job goes red if the deny-list fix hasn't landed by then | `docs/security/accepted-findings.md` G01–G16, T01–T02 |
| 51 | **E2, PR #12 on GitHub: 10 of 10 checks green.** Logs read, not just ticks: `unit` 216 passed / 1 skipped / 5 deselected (same as local); `secrets` 149 commits, no leaks, checksum OK; `image` hygiene **5 passed (none skipped)** and **PII 23/23 inside the fresh image, no network**, Trivy gate passed with the two acceptances, attestation steps **skipped on the PR as designed**; CodeQL extracted the source and reported 0 alerts for both languages (0 alerts isn't proof of no flaws). Image job 11m39s. The runner had **102 GB free** before the "free disk" step, so G13's disk worry doesn't apply to this runner; the step stays, as it's cheap insurance | — |
| 52 | **E3.** Locally, on throwaway copies of the branch: **13 bad changes, each red for the right reason** (the script checks the failure text, not just the exit code), with the unchanged branch green as a control. *The first attempt was invalid:* the script deleted the folder it was standing in, so every "red" came from broken setup; the control (which should have been green) exposed it, and it was discarded, not counted. On GitHub: throwaway PR #13 (fake password + open port) went red on `secrets` (1 leak, `assigned-password`) and `unit` (`test_published_ports_are_loopback`); closed unmerged, branch deleted. Not yet testable: `CODEOWNERS` and the bot approving its own PR (Phase 2) | — |
| 53 | **E4:** Trivy 0.76.2's tarball verified with cosign v3.1.4 against its Sigstore bundle: signed by `aquasecurity/trivy`'s GitHub Actions release workflow at tag `v0.76.2`. Negative control: a different file against the same bundle is rejected. gitleaks 8.30.1 publishes no signature, so its pin rests on the checksum alone | — |
| 54 | **E5, first `main` run** (run 46568695965 on merge `cf980bb`; all 7 jobs green). Two attestations created, each signed and entered in the public Sigstore log (Rekor index 4194551470 provenance, 4194551594 SBOM; GitHub attestation IDs 74421082, 74421093). **Both name `grc-backend` at `sha256:9980f2f731a7…07e11f6`: the Docker image ID of the image CI built in that run**, not a registry digest (nothing is pushed). Decoded: provenance is SLSA v1 and records `.github/workflows/security.yml` on `refs/heads/main`; the SBOM is CycloneDX. The laptop's `grc_command_center-backend:latest` has a different ID (`191ec8ff41e2`), as §4's honest limit predicts: the attestation proves what CI built and scanned, not what runs locally. **Open:** the frontend image is built and scanned but not attested (Appendix A attests only the backend); decide in Phase 2. Also found: two `.gitleaks-baseline.json` mentions (workflow header comment, §4 table) outlived row 48's switch; corrected | `security.yml` line 3, §4 |
| 55 | **T02 closed 2026-12-05** (owner's "Execute", G1–G3 as recommended; `Frontend_Base_Digest_refactor.md`). `nginx:alpine` digest bumped to that day's build (`sha256:7fc0fb4a…`, nginx 1.31.10, Alpine 3.24.4). Red first: without T02 the CRITICAL gate **fails** on the old base and **passes** on the new (Trivy 0.76.2, checksum-verified). Built frontend image: secret gate pass, CRITICAL gate pass with the repo's ignore file, **0 CRITICAL / 13 HIGH** (all from the base, all fixed in Alpine but not yet upstream: G2 leaves them to the dependency-remediation draft). Dev frontend rebuilt: healthy, `/` 200, readiness 6/6 through nginx's proxy. **Found on the way:** `up --build frontend` also rebuilds the backend (a dependency); only its `COPY backend/` layer changed, and the only file differences were `requirements-ci.txt` and a local `backend/.pytest_cache/` (`.dockerignore`'s `.pytest_cache/` only matches at the root; CI images unaffected; hygiene gap, not fixed here) | register T02 moved to a **Closed** list; `.trivyignore.yaml` entry removed |
| 56 | **Row 41 fixed 2026-12-05** (owner's "Execute", H1–H3 as recommended; `Deny_List_Completion_refactor.md`). Inventory first: every `assigned-password` finding in `.gitleaksignore` read back from history (values never printed): 6 distinct values, exactly the 2 from row 41 missing; all 32 password fingerprints yielded a value. Red first: a new unit test holds the inventory as PBKDF2 fingerprints and failed naming both by commit; green once both values were added (as plain strings, H1: the startup account scan bcrypt-checks stored hashes against them). Dev backend rebuilt with `--no-deps`: healthy, readiness 6/6, no new `PUBLIC_PASSWORD_DETECTED` event, no account flagged (H2). Test-stack backend image rebuilt, not started | register G03/G04/G08/G13/G14 expiry 2026-12-31 → **2027-11-30**, standard reason (H3) |
| 57 | **Row 56's limit closed 2026-12-06** (owner's "Execute", J1–J2 as recommended; `Account_Scan_Test_refactor.md`). The startup account scan had no test and had never fired, so row 56's "no event" couldn't tell "no match" from "dead scan". Extracted to `security_config.flag_public_password_accounts` (behaviour unchanged); 10 unit tests red → green, and 5 deliberate breaks each turned them red. Positive control on the test stack: viewer set to a listed value → one `PUBLIC_PASSWORD_DETECTED` event and a forced change, no value in event or log; restored, the viewer logs in. Dev backend rebuilt `--no-deps`, no event | no new CI dependency (J2); `Security_Hardening_refactor.md` §S5 annotated |
| 58 | **Pre-merge review of row 57 found a gap, closed 2026-12-06** (owner's "Execute K(a)"). Handing the scan an empty account list left every test green: a silent no-op again. The scan now **fails closed**: it raises before checking anything unless it sees each seeded account exactly once, and `lifespan` uses one tuple for both the lookup and the check. Red → green, 4 mutations red; on the test stack a normal boot passes and the broken lookup stops the backend from starting (`Startup account scan refused`) | behaviour change only when the lookup is broken |

### What changed from the original §4

Scanners as pinned binaries, not marketplace actions; gitleaks gets a custom rule; `deps` uses
Trivy only and blocks every un-accepted CRITICAL (was: CRITICAL with a fix); HIGH stays
report-only until remediation (was: one week); PII tests move into the image job; the unit job
installs a 17-package hashed subset; a `policy` test file guards the workflow itself.

### Decisions for the owner

- **D6, day-one vulnerability rule.**
  **(a) Recommended:** every CRITICAL blocks unless accepted in writing with an expiry; HIGH is
  reported until the remediation draft lands, then HIGH-with-fix blocks. Today that means ~~one
  acceptance~~ two (`python-jose`, expiry 2027-01-15; `brotli-libs` in the frontend image, expiry 2026-12-15, row 47; **closed 2026-12-05, row 55**: one acceptance left).
  **(b) The original rule:** CRITICAL-with-fix blocks, HIGH blocks after a week. `python-jose`
  passes silently, and a week later every PR is red until 40 findings are fixed.
  **(c) Strict:** HIGH-with-fix blocks now. Every PR is red, Saturday's included.
- **D7, what the unit job installs.**
  **(a) Recommended:** `backend/requirements-ci.txt`, the 17 exact hashed lines copied from
  `requirements.txt` (a policy test fails if they ever differ). 12 seconds.
  **(b) The full lock:** about 3 GB (CUDA `torch`), roughly 10 minutes per PR, for the same 190
  tests. The PII tests run in the image job either way.

### Files the EXECUTE adds or changes

`.github/workflows/security.yml` · `.gitleaks.toml` · ~~`.gitleaks-baseline.json` (34, redacted)~~ `.gitleaksignore` (33 fingerprints, row 48) ·
`.trivyignore.yaml` ~~(1)~~ (2, row 47) · `docs/security/accepted-findings.md` (owner, reason and expiry for every
exception) · `backend/requirements-ci.txt` · `backend/tests/test_ci_policy.py` ·
`backend/tests/test_accepted_findings.py` · one line in `src/components/AgentStatus.jsx` ~~and in
`test_security_config.py` (the inline allow)~~. **No backend runtime code, no Dockerfile, no compose
file, no image rebuild.**

### EXECUTE steps

- **E1 (red first):** write the two new test files and run them before the files they check
  exist: red. Add the files: green. Full unit run in the clean container = 190 + the new tests.
- **E2:** the bot pushes a branch and opens the PR. **Expected (written down before the run):**
  `secrets` green, `unit` green, `deps` green (one acceptance), `sast` reports, `frontend` green
  after the lint fix, `image` ~~green~~ green **only with row 47's second acceptance** (without it, red on `brotli-libs`). If `image` fails only on runner disk or time, Phase 1 still
  merges and that job isn't made "required" in Phase 2 until it's green on three runs in a row.
- **E3:** §9's bad PRs on throwaway branches; each must go red on its named gate, then be closed.
- **E4:** verify Trivy 0.76.2's Sigstore signature once (cosign in a throwaway container).
- **E5:** record what the attestations actually name as their subject (the images aren't pushed). **Done 2026-11-30, row 54.**
- **E6:** HANDOFF, task, SESSION; the owner merges in the browser.

## Rollback

Workflow and policy files: `git revert`. Branch protection: removed by the owner in the repo's
browser settings (no admin login is stored on this machine since D1a). Lock and
digest pinning: revert plus rebuild returns to tag- and range-based resolution (not recommended).

## Appendix A: proposed `.github/workflows/security.yml` (as drafted)

*Executed 2026-11-30: the live file is `.github/workflows/security.yml`. Only difference: the gitleaks step uses `--gitleaks-ignore-path .gitleaksignore` instead of `--baseline-path` (row 48).*

SHAs resolved from the release tags on 2026-11-30 (row 38). E1/E2 run it for real; anything that
doesn't behave as written here gets a §12 row, not a silent fix.

```yaml
name: security

on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read            # every job starts read-only; jobs below elevate only what they need

concurrency:
  group: security-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}   # never cancel a main run: its record is the evidence

env:
  GITLEAKS_VERSION: "8.30.1"
  GITLEAKS_SHA256: "551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb"
  TRIVY_VERSION: "0.76.2"
  TRIVY_SHA256: "bc0fc726e017b8927a62b2d3531d7a84ee01769daf5c99ed866dced54089fdbf"

jobs:
  secrets:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    permissions:
      contents: read
      security-events: write          # SARIF upload only
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          fetch-depth: 0                # full history, every run
          persist-credentials: false
      - name: Install gitleaks (pinned version, checksum-verified)
        run: |
          curl -fsSLo gl.tgz "https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/gitleaks_${GITLEAKS_VERSION}_linux_x64.tar.gz"
          echo "${GITLEAKS_SHA256}  gl.tgz" | sha256sum -c -
          tar xzf gl.tgz gitleaks && sudo install -m 0755 gitleaks /usr/local/bin/gitleaks
      - name: Scan full history; fail on anything not in the reviewed baseline
        run: >
          gitleaks git . --config .gitleaks.toml
          --baseline-path .gitleaks-baseline.json
          --redact --no-banner
          --report-format sarif --report-path gitleaks.sarif
      - if: always()
        uses: github/codeql-action/upload-sarif@33d7b85da1a04171e211befe2c739303b9a4c066  # v4.39.3
        with:
          sarif_file: gitleaks.sarif
          category: gitleaks

  unit:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0  # v7.1.0
        with:
          python-version: "3.11"
      - name: Install the hashed CI subset (D7)
        run: pip install --require-hashes --no-deps -r backend/requirements-ci.txt && pip check
      - name: Unit + policy tests (no stack, no secrets)
        working-directory: backend
        run: python -m pytest -m "not integration and not image" -rs --junitxml=junit-unit.xml
      - if: always()
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9  # v7.0.2
        with:
          name: junit-unit
          path: backend/junit-unit.xml

  sast:
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    permissions:
      contents: read
      security-events: write
    strategy:
      fail-fast: false
      matrix:
        language: [python, javascript-typescript]
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - uses: github/codeql-action/init@33d7b85da1a04171e211befe2c739303b9a4c066  # v4.39.3
        with:
          languages: ${{ matrix.language }}
          build-mode: none
          queries: security-extended
      - uses: github/codeql-action/analyze@33d7b85da1a04171e211befe2c739303b9a4c066  # v4.39.3
        with:
          category: codeql-${{ matrix.language }}

  deps:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    permissions:
      contents: read
      security-events: write
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - name: Install Trivy (pinned version, checksum-verified)
        run: |
          curl -fsSLo trivy.tgz "https://github.com/aquasecurity/trivy/releases/download/v${TRIVY_VERSION}/trivy_${TRIVY_VERSION}_Linux-64bit.tar.gz"
          echo "${TRIVY_SHA256}  trivy.tgz" | sha256sum -c -
          tar xzf trivy.tgz trivy && sudo install -m 0755 trivy /usr/local/bin/trivy
      - name: Full report (all severities, never fails)
        run: trivy fs --scanners vuln --format sarif -o deps.sarif --exit-code 0 .
      - name: Gate - any CRITICAL not accepted in .trivyignore.yaml (D6)
        run: >
          trivy fs --scanners vuln --severity CRITICAL
          --ignorefile .trivyignore.yaml --exit-code 1 .
      - if: always()
        uses: github/codeql-action/upload-sarif@33d7b85da1a04171e211befe2c739303b9a4c066  # v4.39.3
        with:
          sarif_file: deps.sarif
          category: trivy-deps

  frontend:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-node@949feb2413d6458794dcd2491c4babbbce0c15c1  # v7.1.0
        with:
          node-version: "20"
      - run: npm ci --ignore-scripts      # no install scripts from the dependency tree
      - run: npx eslint .

  image:
    runs-on: ubuntu-24.04
    timeout-minutes: 60
    permissions:
      contents: read
      security-events: write
      id-token: write                 # attestations only
      attestations: write
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - name: Free runner disk (backend image is ~7.3 GB)
        run: sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc && df -h /
      - name: Build both images
        run: |
          docker build -f Dockerfile.backend  -t grc-backend:ci .
          docker build -f Dockerfile.frontend -t grc-frontend:ci .
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0  # v7.1.0
        with:
          python-version: "3.11"
      - run: pip install --require-hashes --no-deps -r backend/requirements-ci.txt
      - name: Image hygiene (no .env/db/tests, non-root, models offline, PII probe)
        working-directory: backend
        env:
          GRC_IMAGE: grc-backend:ci
        run: python -m pytest -m image tests/test_image_hygiene.py -rs
      - name: PII tests inside the built image, no network (row 34)
        run: >
          docker run --rm --network none
          -v "$PWD/backend/tests:/app/tests:ro"
          grc-backend:ci python -m pytest -q -p no:cacheprovider tests/test_pii.py
      - name: Install Trivy (pinned version, checksum-verified)
        run: |
          curl -fsSLo trivy.tgz "https://github.com/aquasecurity/trivy/releases/download/v${TRIVY_VERSION}/trivy_${TRIVY_VERSION}_Linux-64bit.tar.gz"
          echo "${TRIVY_SHA256}  trivy.tgz" | sha256sum -c -
          tar xzf trivy.tgz trivy && sudo install -m 0755 trivy /usr/local/bin/trivy
      - name: Image and config scan reports (never fail)
        run: |
          trivy image --scanners vuln,secret --format sarif -o image-backend.sarif --exit-code 0 grc-backend:ci
          trivy config --format sarif -o config.sarif --exit-code 0 .
      - name: Gate - secrets in images, or a CRITICAL not accepted
        run: |
          for img in grc-backend:ci grc-frontend:ci; do
            trivy image --scanners secret --exit-code 1 "$img"
            trivy image --scanners vuln --severity CRITICAL --ignorefile .trivyignore.yaml --exit-code 1 "$img"
          done
      - name: CycloneDX SBOM per image
        run: |
          trivy image --format cyclonedx -o sbom-backend.cdx.json  grc-backend:ci
          trivy image --format cyclonedx -o sbom-frontend.cdx.json grc-frontend:ci
          echo "BACKEND_ID=$(docker image inspect grc-backend:ci --format '{{.Id}}')" >> "$GITHUB_ENV"
      # Attestations only for what reaches main (a PR run would publish one per push to the public log)
      - name: Build provenance attestation
        if: github.event_name == 'push'
        uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6  # v4.2.2
        with:
          subject-name: grc-backend          # E5: images aren't pushed; record what this names
          subject-digest: ${{ env.BACKEND_ID }}
      - name: SBOM attestation
        if: github.event_name == 'push'
        uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6  # v4.2.2
        with:
          subject-name: grc-backend
          subject-digest: ${{ env.BACKEND_ID }}
          sbom-path: sbom-backend.cdx.json
      - if: always()
        uses: github/codeql-action/upload-sarif@33d7b85da1a04171e211befe2c739303b9a4c066  # v4.39.3
        with:
          sarif_file: image-backend.sarif
          category: trivy-image
      - if: always()
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9  # v7.0.2
        with:
          name: sbom-and-scans
          path: |
            sbom-*.cdx.json
            *.sarif
          retention-days: 90
```

**Open at E1/E2 (not assumed):** whether `config.sarif` should be uploaded too (a second
`category`); whether `actions/attest` accepts a local image ID as the digest; whether the image job fits the runner's disk and the 60-minute limit (a cold backend
build is ~10 min here, pip downloads ~3 GB).

## Appendix B: the custom gitleaks rule (`.gitleaks.toml`)

Tested 2026-11-30 against 4 probes (4/4), today's tree (1 hit, row 33) and full history (34).

```toml
[extend]
useDefault = true            # keep every built-in rule

[[rules]]
id = "assigned-password"
description = "A literal assigned to a *PASSWORD* / *SECRET* / *PASSWD* name (env, YAML, Python, JSON)"
regex = '''(?i)\b[a-z0-9_]*(?:password|passwd|secret)[a-z0-9_]*["']?\s*[:=]\s*["']?([A-Za-z0-9!@#%^&*+\-_.~]{8,})(?:["']|\s|,|$)'''
secretGroup = 1
entropy = 3.0
keywords = ["password", "passwd", "secret"]

[[rules.allowlists]]
regexTarget = "secret"
# variable names, CONSTANT_NAMES and booleans are code, not secrets
regexes = ['''^[a-z_][a-z0-9_.]*$''', '''^[A-Z][A-Z0-9_]*$''', '''^(?i)(true|false|none|null)$''']
```

Known blind spot, recorded rather than hidden: a password made only of lower-case letters,
underscores and dots (`hunter_two_xyz`) looks like a variable name and passes. The deny-list and
the startup length/placeholder checks still refuse weak values at runtime.
