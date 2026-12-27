# Accepted security findings (scanner exceptions)

Every exception a scanner is told to ignore is a **risk acceptance**: it has an owner, a reason
and an expiry date, the same discipline as the TPRM module's `risk_acceptances`. When a date
passes, CI fails until the entry is fixed or re-reviewed (Trivy checks `expired_at` itself;
`backend/tests/test_accepted_findings.py` checks this register and `.gitleaksignore`).

Scanner files: `.gitleaksignore` (gitleaks, by fingerprint), `.trivyignore.yaml` (Trivy).
Design and findings: `docs/refactors/DevSecOps_Pipeline_refactor.md` (§4, §12).

**Changing this file, `.gitleaksignore` or `.trivyignore.yaml` is a security decision:** the owner
approves it (enforced by `CODEOWNERS` once Phase 2 is on).

## Register

For gitleaks rows, *Finding* is the commit and *Scope* the file. For Trivy rows, *Finding* is the
vulnerability ID and *Scope* where it was found.

| Ref | Tool | Finding | Scope | Owner | Reason | Expires |
| --- | --- | --- | --- | --- | --- | --- |
| G01 | gitleaks | `f3db1ca` | `backend/tests/smoke_test.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 203; assigned-password) | 2027-11-30 |
| G02 | gitleaks | `f3db1ca` | `backend/tests/test_iam_05.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 12, 52, 53, 60; assigned-password) | 2027-11-30 |
| G03 | gitleaks | `f3db1ca` | `backend/tests/test_iam_07.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`; the April admin password, added 2026-12-05, draft §12 row 56), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 17, 38; assigned-password) | 2027-11-30 |
| G04 | gitleaks | `f3db1ca` | `backend/tests/test_iam_08.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`; the April admin password, added 2026-12-05, draft §12 row 56), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 13, 39; assigned-password) | 2027-11-30 |
| G05 | gitleaks | `f3db1ca` | `backend/tests/test_iam_09.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 11, 37; assigned-password) | 2027-11-30 |
| G06 | gitleaks | `f3db1ca` | `backend/tests/test_iam_10.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 11, 17; assigned-password) | 2027-11-30 |
| G07 | gitleaks | `74b1f18` | `backend/tests/smoke_test.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 24, 194; assigned-password) | 2027-11-30 |
| G08 | gitleaks | `b252ee4` | `.env.example` | Efosa | Placeholder and default passwords from before the 2026-10-25 rotation; every account was rotated that day and each value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`; line 16's added 2026-12-05, draft §12 row 56), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 16, 25, 28, 31; assigned-password) | 2027-11-30 |
| G09 | gitleaks | `83ce300` | `HANDOFF.md` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 98; assigned-password) | 2027-11-30 |
| G10 | gitleaks | `ae37fc7` | `backend/tests/test_iam_05.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 68, 69; assigned-password) | 2027-11-30 |
| G11 | gitleaks | `ae37fc7` | `backend/tests/test_iam_07.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 17; assigned-password) | 2027-11-30 |
| G12 | gitleaks | `ae37fc7` | `backend/tests/test_iam_08.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 13, 40; assigned-password) | 2027-11-30 |
| G13 | gitleaks | `7b87616` | `backend/pytest_output.txt` | Efosa | Passwords from before the 2026-10-25 rotation; every account was rotated that day and each value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`; completed 2026-12-05, draft §12 row 56), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it. Also: test-run JWTs from April, signed with the JWT key rotated 2026-10-25, long expired (lines 77, 77, 29, 60; assigned-password, jwt) | 2027-11-30 |
| G14 | gitleaks | `7b87616` | `pytest_results.txt` | Efosa | Passwords from before the 2026-10-25 rotation; every account was rotated that day and each value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`; lines 39 and 56 are the April admin password, added 2026-12-05, draft §12 row 56), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 39, 56, 72; assigned-password) | 2027-11-30 |
| G15 | gitleaks | `8758286` | `backend/tests/smoke_test.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 398; assigned-password) | 2027-11-30 |
| G16 | gitleaks | `43cefc9` | `backend/tests/test_security_config.py` | Efosa | Password from before the 2026-10-25 rotation; every account was rotated that day and this value is on the startup deny-list (`KNOWN_PUBLIC_PASSWORDS`), so the backend refuses it. Public in history; rewriting history wouldn't un-publish it (lines 50; assigned-password) | 2027-11-30 |
| T01 | trivy | `CVE-2026-85394` | `python-jose` 3.5.0 (backend lock and image) | Efosa | CRITICAL algorithm confusion in the JWT library; **no fixed version exists** (last release 2025-05-28). `auth.py` uses one HMAC secret and a fixed `algorithms` list, so likely not exploitable here; to be verified, and the library replaced with PyJWT, in its own draft (§12 row 36) | 2027-01-15 |
| T03 | trivy | `CVE-2026-120506` | `orjson` 3.13.0 (backend lock and image) | Efosa | CRITICAL heap overflow in `orjson.dumps()`; **no fixed version exists**. Loaded by `langsmith` but never called in our chat chain (0 calls measured, 2026-12-26) while LangSmith tracing is off, which is a condition of this acceptance. To be removed with the PyJWT change (`Orjson_CVE_refactor.md`) | 2027-01-15 |

## Closed

Exceptions that no longer apply, kept for the audit trail. Listed here, not in the table above,
because every table row is an active exception and must carry a future expiry.

- **T02** · trivy · `CVE-2026-111497` · `brotli-libs` in the frontend image (`nginx:alpine` pinned
  2026-10-26) · owner Efosa · was a deferral (fix available) due 2026-12-15 · **closed
  2026-12-05**: `nginx:alpine` digest bumped to the 2026-12-05 build (nginx 1.31.10, Alpine 3.24.4,
  `brotli-libs` fixed), entry removed from `.trivyignore.yaml`. Evidence:
  `docs/refactors/Frontend_Base_Digest_refactor.md`.
