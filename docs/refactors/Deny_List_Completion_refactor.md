# Startup deny-list: add the two missing public passwords (register G03/G04/G08/G13/G14, due 2026-12-31)

**Status: EXECUTED 2026-12-05** (owner's "Execute", H1–H3 as recommended; record in §6; GOVERNANCE.md §A). Parent:
`DevSecOps_Pipeline_refactor.md` §12 row 41. Built shift-left: inventory first, a failing test
before the change, and the register's short expiry as the backstop.

## 0. In plain English

The backend keeps a "never allow" list of passwords that have been visible in this public
repository at some point. It refuses to start with one of them, refuses to let anyone change their
password to one, and at every start checks the three built-in accounts and forces a change if one
of them still uses a listed password.

The list says it holds "every password value that has ever been public". It doesn't. The secret
scanner found two more in the repo's history: the **admin password from the April test files**,
and a placeholder from the old `.env.example`. Both are dead (every account was rotated on
2026-10-25), but nothing stops someone setting one of them again, and the backend would accept it.
The fix adds both to the list. Like a building that changed its locks but never told the front desk
which old keys to refuse: the old keys don't open anything today, but the desk would cut a new one.

**What changes for a user of the app:** nothing, unless an account still uses one of the two
values, in which case the next start forces a password change (§4 H2).

## 1. Evidence (gathered 2026-12-05, before any change)

**Inventory** (script in scratch space; values never printed, only SHA-256 prefixes and
locations): every `assigned-password` finding in `.gitleaksignore` (the 2026-11-30 full-history
scan) was read back from its commit and line and compared with `KNOWN_PUBLIC_PASSWORDS`.

| Value (SHA-256 prefix) | Length | On the deny-list | First seen (+ more) |
| --- | --- | --- | --- |
| `0faed3ea` | 20 | **no** | `7b87616:pytest_results.txt:39` (+4: `pytest_results.txt:56`; the April IAM tests at `f3db1ca`, `test_iam_07.py:17`, `test_iam_08.py:13`, `:39`) |
| `31b936ce` | 20 | **no** | `b252ee4:.env.example:16` |
| `e590517b` | 14 | yes | `43cefc9:backend/tests/test_security_config.py:50` (+17) |
| `36f0ba13` | 18 | yes | `ae37fc7:backend/tests/test_iam_05.py:68` (+2) |
| `dc6b07ff` | 16 | yes | `b252ee4:.env.example:28` (+2) |
| `5ab5aa01` | 15 | yes | `b252ee4:.env.example:31` (+1) |

Six distinct values, **two missing**: row 41 confirmed. **Completeness check (pre-execution
review):** every one of the 32 `assigned-password` fingerprints yielded a value (the 33rd
fingerprint is a JWT), so the Python translation of the Go regex missed none. The list's fifth
entry is the placeholder `config.py` uses for all three account passwords (checked: all three are
on the list; the JWT placeholder is checked separately). **Limit:** this covers what gitleaks' password rule found; a value
public in a form the rule doesn't match would not be in the inventory.

**Where the list is used** (`git grep`): `security_config.password_problem()` (startup check of the
three configured passwords; the password-change endpoint, `main.py:333`) and the startup account
scan (`main.py:96`), which bcrypt-checks each seeded account's **stored** hash against every listed
value.

**Why the test missed it:** `test_every_known_public_password_is_rejected` loops over the list
itself, so it can only confirm what's already listed; it can never notice a value that's missing.

## 2. The change

1. **Red first.** New test in `backend/tests/test_security_config.py`:
   `test_deny_list_covers_every_public_value_in_history`. It holds the inventory as fingerprints,
   not values (§1's six, each with its `commit:path`), and asserts every fingerprint has a listed
   value. Red today with exactly two missing (the assertion names them by commit, not by value).
   Fingerprints use `hashlib.pbkdf2_hmac("sha256", value, b"grc-deny-list-inventory", 1000)`: a
   key-derivation function, so CodeQL's "weak hashing of sensitive data" check shouldn't treat it
   as password storage (CI's `sast` job confirms), and the fixed, public salt is fine because the
   values are public; the fingerprint only identifies. The constant's name avoids "secret", "key"
   and "token", so gitleaks' generic rules have nothing to match.
2. **Data.** Add the two values to `KNOWN_PUBLIC_PASSWORDS` in `backend/core/security_config.py`,
   as plain strings like the existing five (H1), each with a comment naming where it was public.
   Correct the comment: "every password value **found** public in this repo's history (gitleaks
   full-history scan, 2026-11-30; register G01–G16) plus `config.py`'s placeholders".
3. **Green.** The new test passes; the existing test now also checks both values are rejected.
4. **Register** (`docs/security/accepted-findings.md`, a security decision, H3): G03, G04, G08,
   G13, G14 get the standard reason ("…on the startup deny-list, so the backend refuses it") and
   expiry **2027-11-30**, like G01–G16's other rows. G13 keeps its note about the expired April JWTs.
5. Pipeline draft §12 row 56; row 41 annotated as done.

## 3. Verification (on EXECUTE; no Groq)

1. Unit: `test_security_config.py` (new test red → green), `test_accepted_findings.py`,
   `test_repo_policy.py`.
2. Rebuild **only** the dev backend: `docker compose -f docker-compose-v2.yml up -d --build
   --no-deps backend` (`--no-deps`: the lesson from row 55). The start itself is a check: the
   backend refuses to start if a configured password is on the list.
3. After the start: readiness 6/6; the backend log and `security_events` show whether the account
   scan matched anything (expected: no new event). Values are never printed: the check reads event
   types and account names only.
4. Test stack: stopped since the v13.1 run. Its backend image is rebuilt (`build` only, not
   started) so its next start carries the same list.
5. Branch + PR (bot); CI's `secrets` job confirms the two re-published values don't trip the
   password rule (bare strings in a set, like the existing five, aren't an assignment).

## 4. Decisions for the owner

- **H1. Keep the list as plain strings.** **Recommended.** It's the only form that keeps the startup
  account scan working, because bcrypt has to compare a real value with the stored hash. The cost:
  the April admin password reappears in the current tree, not just in history. It's already public
  in history and dead since 10-25, and being on this list is exactly what makes it unusable. The
  alternative, storing only hashes of the values, would keep the tree cleaner but **silently
  disable the account scan**, so it isn't offered as an option.
- **H2. Let the next start check the stored passwords.** **Recommended.** Row 41 left "checked
  against the live password hashes" as your call; with the values added, the existing startup scan
  does it for the three seeded accounts on the next start, and only acts on a match (forces a
  password change and writes a `PUBLIC_PASSWORD_DETECTED` security event, `main.py:96–100`). Accounts created
  any other way aren't scanned (a known limit of the 10-25 design).
- **H3. Close the short-expiry register rows** (§2 item 4). **Recommended:** the short expiry
  existed only to force this fix.

## 5. Rollback

`git revert` of the whole change, then rebuild the backend (`--no-deps`). The revert restores the
register rows too (short expiry, "not yet on the deny-list"), which matters: otherwise the register
would claim a protection that no longer exists. The two values become acceptable again; nothing
else changes at runtime.

## 6. Execution record (2026-12-05)

Owner's instruction: "review your work and if everything is accurate according to best practice,
then Go-ahead and Execute" (H1–H3 as recommended). Branch `security/deny-list-completion`.

**Pre-execution review** (before any change): the inventory's completeness was re-checked (§1:
all 32 password fingerprints yielded a value; the 33rd fingerprint is a JWT), and the list's use
was re-read in `main.py` to confirm H1 (a hashed list would have silently turned the account scan
off).

| Step | Result |
| --- | --- |
| Red | New test failed, naming both missing values by commit and path only (no values): 44 passed + 1 failed across the 3 files of §3.1 |
| Data | Both values added by script straight from git history (never printed or typed), each with a comment naming where it was public; the list's comment corrected. List size 5 → 7 |
| Green | The 3 files: **81 passed** (rerun after the register edits: 81 passed) |
| Secret scan (local, gitleaks 8.30.1, checksum-verified) | A planted control value was caught (the scanner works). The two changed code files: 1 finding, the pre-existing `43cefc9` line already in the register (G16), now at line 85. The change adds no password *assignment*, which is what CI's history scan looks at; CI's `secrets` job is the confirmation |
| Dev backend | `up -d --build --no-deps backend`: new image `344970bc1256`, healthy in 35 s, log "Application startup complete", readiness 6/6. The start itself passed the config check. Frontend and db-migrate untouched |
| Account scan (H2) | `security_events` unchanged (236 rows, max id 236), `PUBLIC_PASSWORD_DETECTED` events: 0; `must_change_password` false for admin, analyst and viewer: **no seeded account uses either value**. The image's list has 7 entries, both fingerprints present |
| Test stack | Backend image `grc-test-backend-test` rebuilt (`2e4c914c6879`, list size 7), not started |
| Register (H3) | G03, G04, G08, G13, G14: standard reason, expiry 2026-12-31 → **2027-11-30**; G13 keeps its April JWT note. `test_accepted_findings.py` green |
| Pipeline draft | §12 row 56 added; row 41 marked done |

**Limits.** No positive control for the account scan: proving it fires would mean setting a seeded
account to a listed value, which is the thing the fix forbids. So "no event" shows no account
matched; it doesn't show the scan works. Checked while writing this record: no test references the
`PUBLIC_PASSWORD_DETECTED` event, and `Security_Hardening_refactor.md` designs the scan but records
no run where it fired. **Follow-up, not done here:** a unit test for the scan with a throwaway
account and hash (raised to the owner 2026-12-05). **Done 2026-12-06** (`Account_Scan_Test_refactor.md`): unit
tests plus one real firing on the test stack. The inventory covers what gitleaks'
password rule matched (§1). Accounts created outside the seeding aren't scanned (§4 H2).
