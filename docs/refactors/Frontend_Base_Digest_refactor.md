# Frontend base image: bump the `nginx:alpine` digest (register T02, due 2026-12-15)

**Status: EXECUTED 2026-12-05** (owner: "Execute, G1–G3 as recommended"); record in §6. Drafted
the same day (GOVERNANCE.md §A). Parent:
`DevSecOps_Pipeline_refactor.md` §12 row 47. Built shift-left: the gate is shown red on today's image
before the change, green on the new one, with the scans below run before anything is edited.

## 0. In plain English

The frontend runs on a ready-made web server image (`nginx:alpine`) that we pin to one exact build,
so it can't change under us. The pinned build (from October) contains a library with a **critical**
security bug (`brotli-libs`, CVE-2026-111497). A fixed library exists, so on 11-30 we wrote that down
as a **deferral with a deadline**, not an acceptance: "fix after the 12-05 benchmark, by 12-15". If
the deadline passes, the security checks turn red on every change.

The fix is to move the pin to the current build of the same image, which already contains the fixed
library, and to take the deferral off the books. Like replacing a recalled part with the current
model of the same part: same fitting, same job, the defect gone.

**What changes for a user of the app:** nothing visible. Same nginx line (1.31.8 → 1.31.10), same
configuration file, same port.

## 1. Evidence (gathered 2026-12-05, before any change)

All scans: Trivy **0.76.2**, the CI version, its tarball checked against the workflow's SHA-256, run
in a throwaway container against saved image files.

| | Pinned today | Proposed |
| --- | --- | --- |
| Index digest | `sha256:a3554c0d…7417` | `sha256:7fc0fb4af7bf006aeb31aea88069976060f8f0a0a86b667126742cc17f4e31ae` |
| nginx / Alpine | 1.31.8 / 3.24.3 | 1.31.10 / 3.24.4 |
| Image built | 2026-10-21 | 2026-11-23 |
| CRITICAL | **1** (`brotli-libs` 1.2.0-r1, fix 1.2.1-r0) | **0** |
| HIGH | 23 | 13 (all with a fix in Alpine; see §4) |
| CI gate (CRITICAL, ignore file **without** T02) | **FAIL** (the red, proving the gate sees it) | **PASS** |
| `nginx -t` with our `nginx.conf` | ok | ok |

The proposed digest is the multi-architecture index that `nginx:alpine` pointed to on 2026-12-05,
the same kind of digest pinned today. Nothing else in the repo references the old digest (`git grep`).

## 2. The change

1. `Dockerfile.frontend`: line 18 `FROM nginx:alpine@sha256:<new>`; the header comment records the
   bump date and reason. The `node:20-alpine` builder stage is **not** touched (Node 20 EOL is row
   44's own change: one variable).
2. `.trivyignore.yaml`: remove the `CVE-2026-111497` entry. T01 (python-jose) stays.
3. `docs/security/accepted-findings.md`: remove row T02 from the register table and add a short
   **Closed** list under it (ref, finding, how and when it was closed, PR). Written as a list, not a
   table row, because `test_accepted_findings.py` treats every 7-column row as an active exception
   that must have a future expiry; a closed row dated 2026-12-15 would turn CI red on 12-16.
4. `DevSecOps_Pipeline_refactor.md` §12: row 55 (this change, its evidence).
5. **Carried in this PR (docs only, as on 11-23):** the v13.1 docs still show owner decision F1
   open and PR #15 unmerged. Record "F1 decided (a), 2026-12-05" and "PR #15 merged" in the v13.1
   report's Next list, HANDOFF and task.md.

## 3. Verification (on EXECUTE)

1. Red first, recorded above: the CI gate fails on the old image without T02.
2. Unit: `test_accepted_findings.py` + `test_repo_policy.py` (digest-pin rule) green.
3. Rebuild the **dev** frontend only (the test stack has no frontend):
   `docker compose -f docker-compose-v2.yml up -d --build frontend`. Then: container healthy;
   `nginx -v` = 1.31.10; `http://127.0.0.1:3006/` returns the app (200); a request **through
   nginx's proxy** (`/api/v1/readiness` on :3006) returns 6/6 ready, proving the backend route still
   works.
4. Re-scan the **built** frontend image (not just the base) with the CI command: CRITICAL gate
   passes without T02.
5. Branch + PR (bot); CI's `image` job is the independent check. No Groq used.

## 4. Decisions for the owner

- **G1. Pin to today's `nginx:alpine` (1.31.10, digest above).** Recommended. It's a patch release on
  the same line, and our config passes `nginx -t` on it.
- **G2. The 13 remaining HIGH findings** (busybox, OpenSSL `libssl3`/`libcrypto3`, `libxml2`), all
  fixed in Alpine but not yet in the upstream image. **Recommended (a): leave them to the
  dependency-remediation draft** (rows 35, 44), which is where HIGH-with-fix becomes blocking (D6a).
  Adding `apk upgrade` to the Dockerfile now would fix them but makes every build pull whatever
  Alpine has that day, undoing the reproducibility the digest pin exists for. (b) Add
  `RUN apk upgrade --no-cache` now, accepting unpinned packages. Context, not a reason to wait:
  nginx here serves plain HTTP on loopback and proxies to the backend over the Docker network, so
  the OpenSSL items aren't on a TLS path today.
- **G3. Closed exceptions kept as a "Closed" list under the register** (§2 item 3). Recommended:
  the audit trail stays (what was deferred, when it was fixed) without tripping the expiry test.

## 5. Rollback

`git revert` and rebuild the frontend (~1 min). The old digest is still on Docker Hub and in the
local cache. Reverting puts the CRITICAL back, and T02's entry must come back with it (and its
12-15 expiry), or CI goes red.

## 6. Execution record (2026-12-05; no Groq)

1. **Red first** (§1, before any edit): without T02, the CRITICAL gate fails on the old base and
   passes on the new one.
2. **Files** as §2: `Dockerfile.frontend` (digest + comment), `.trivyignore.yaml` (T02 entry
   removed, T01 kept), `accepted-findings.md` (T02 row → **Closed** list), pipeline draft §12 row
   55; v13.1 docs record F1 (a) and PR #15's merge.
3. **Unit:** `test_accepted_findings.py` + `test_repo_policy.py` **34 passed** (incl. the
   digest-pin rule on the new `FROM`).
4. **Dev frontend rebuilt** (image `sha256:5a20a988…` → `sha256:5f3bde6a…`): healthy within 5 s;
   `nginx -v` 1.31.10; `brotli-libs-1.2.1-r0`, Alpine 3.24.4; `GET /` 200 with the app's root
   element; `/api/v1/readiness` **through nginx's proxy**: ready, 6/6.
5. **Built image re-scanned** with the CI commands and the repo's ignore file: secret gate pass,
   CRITICAL gate pass; 0 CRITICAL, 13 HIGH, the same 13 as the base (§4 G2).
6. **Found on the way, not fixed here:**
   - `docker compose up -d --build frontend` **also rebuilt the backend**, because `up --build`
     builds every service it starts, dependencies included. Not intended. Checked: every layer
     but `COPY backend/` is the same cached layer (dependencies, models, base: the first ten layer
     IDs match); `/app` file hashes against the previous backend image (`191ec8ff…`, compose
     service `backend`, built 2026-11-22 for v13.1) differ only in `requirements-ci.txt` (added by
     PR #12, `1d165a8`; the Dockerfile installs only `requirements.txt`) and `.pytest_cache/`;
     mapping hash still `a45ad960…`; audit chain 6/6. So the running backend's code is the one
     v13.1 measured. *QA correction, same day:* the first comparison was run, by mistake, against
     `54ca7963…`, the 11-22 **db-migrate** image (identified by its compose label). Re-run against
     the backend image: same result, and the two 11-22 images' `/app` contents are identical. Next time: `--no-deps` for a single-service
     rebuild.
   - **`.dockerignore`'s `.pytest_cache/` only matches at the repo root**, so
     `backend/.pytest_cache/` from a local test run (test names and a last-failed list, ~28 kB, no
     secrets) is copied into a locally built backend image. CI checks out and builds before any
     test runs, so CI images are unaffected. Build-context hygiene: a one-line fix
     (`**/.pytest_cache/`) with a failing test first, proposed as its own small change.
