# Startup account scan: prove it works (test + one positive control)

**Status: EXECUTED 2026-12-06** (owner's "Execute J1 and J2 as recommended"; record in §6; review gap closed by K (a), §8; GOVERNANCE.md §A). Parent:
`Deny_List_Completion_refactor.md` §6 (limit found while writing its record); owner's "yes" to a
test, 2026-12-05. Shift-left: failing tests before the change, a mutation check to show the tests
can fail, and one real positive control.

## 0. In plain English

At every start the backend checks the three built-in accounts (admin, analyst, viewer): if one
still uses a password from the "never allow" list, it forces a change at next login and writes a
`PUBLIC_PASSWORD_DETECTED` security event. Yesterday's fix relied on this check, and its record
said "no event, so no account matched". That's only true if the check works, and **nothing has
ever shown it does**: no test covers it, and it has never fired on the dev database (0 such events
in `security_events`; no test, doc or log in the repo records a firing).

A smoke detector that has never beeped isn't proof the house is safe; you press its test button.
This change adds the test button (unit tests that run in CI on every PR) and presses the real
detector once (on the test stack, never dev).

**What changes for a user of the app:** nothing. The check does exactly what it does today.

## 1. Evidence (2026-12-05, before any change)

- The scan is inline in `main.py`'s `lifespan` (lines 90–102): select each seeded account, bcrypt-
  check its stored hash against every `KNOWN_PUBLIC_PASSWORDS` value, on a match set
  `must_change_password` and add a `SecurityEvent`. It needs a live database, which is why nothing
  tests it.
- CI's `unit` job installs only `requirements-ci.txt` (pydantic, pytest, requests, …): **no
  bcrypt, no SQLAlchemy**, so the scan can't be imported there as it stands.
- `verify_password` (`core/auth.py:26`) returns **False on any exception**. A broken hash format or
  encoding would make the scan silently match nothing: the realistic way it could be dead today.
  Only a real bcrypt run can rule that out.
- `security_events` on dev: 0 `PUBLIC_PASSWORD_DETECTED`. `git grep`: the event name appears only
  where it's written (`main.py:99`) and in docs.
- Small doc drift found on the way: `Security_Hardening_refactor.md` §S5 says the scan logs a
  `CRITICAL` event via `set_must_change_password`; the code logs at `error` and sets the attribute
  directly. Same effect; the draft text is corrected in the execution PR (one line, no code).

## 2. The change

1. **Red first.** New tests in `backend/tests/test_security_config.py` (pure, no stack, run in CI):
   - each of the 7 listed values, set as a throwaway account's password, **is flagged**: the flag is
     set and exactly one event is recorded, naming the account, never the password;
   - an account with a good password is **not** flagged and records nothing;
   - only the matching account is flagged when several are scanned;
   - wiring: `main.py`'s `lifespan` calls the new function with `verify_password` (read as text, as
     `test_repo_policy.py` does, because importing `main` needs the full stack).

   They use a stand-in `verify` (a fake "hash" that records its value), so CI needs no new
   package. Red today: the function doesn't exist.
2. **Extract, behaviour unchanged.** In `backend/core/security_config.py`:

   ```python
   def flag_public_password_accounts(accounts, verify, record_event) -> list[str]:
       """Accounts whose stored hash verifies against a listed value: set must_change_password,
       record one event each (username only, never the value). Returns the flagged usernames."""
       flagged = []
       for account in accounts:
           if any(verify(pw, account.hashed_password) for pw in KNOWN_PUBLIC_PASSWORDS):
               account.must_change_password = True
               record_event(account.username)
               flagged.append(account.username)
       return flagged
   ```

   `main.py` keeps the database part (select the three accounts, commit) and passes
   `verify_password` and a `record_event` that adds the same `SecurityEvent` and log line as today.
3. **Green**, then a **mutation check**: temporarily break the function (e.g. never call
   `record_event`), confirm the tests go red, restore. This shows the tests can catch a dead scan.
4. Pipeline draft §12 row 57.

## 3. Verification (on EXECUTE; no Groq)

1. Unit: `test_security_config.py`, `test_accepted_findings.py`, `test_repo_policy.py`, plus the
   CI unit command (`-m "not integration and not image"`).
2. **Positive control, real bcrypt + real database (J1), on the test stack only:**
   1. rebuild and start the test stack (`docker-compose.test.yml`, stopped since v13.1; database `grc_audit_test`);
   2. save the test **viewer**'s stored hash to a scratch file (never printed);
   3. as `grc_app` (the backend's own role: it can update `users`, so no owner or break-glass
      login is needed), set the viewer's hash to a bcrypt hash of one listed value (computed by script,
      the value never printed);
   4. restart `backend-test`: expect exactly one new `PUBLIC_PASSWORD_DETECTED` event for the viewer
      and `must_change_password = true`; the other two accounts unflagged;
   5. restore the saved hash and set `must_change_password = false`; restart; expect no new event;
   6. stop the test stack.

   The event written in step 4 stays (the table is append-only by design); it's the evidence, on a
   test database.
3. Dev backend: rebuild `--no-deps`, readiness 6/6, no new event (same as 12-05).
4. Branch + bot PR; CI green.

## 4. Decisions for the owner

- **J1. Press the real detector once on the test stack** (§3.2). **Recommended.** The unit tests
  prove the logic; only a real run proves bcrypt, the stored hash format and the database write
  work together, which is exactly the silent-failure path in §1. Test stack only: dev's accounts and
  audit trail are never touched. Cost: one permanent test event in the test database, and ~15 min.
  Alternative: unit tests only, accepting that the real path stays unproven.
- **J2. No new CI dependency.** **Recommended.** Adding bcrypt to `requirements-ci.txt` would let a
  unit test use real hashes, but it would test `bcrypt.checkpw`, not the app's `verify_password`
  (which can't be imported in CI without SQLAlchemy). J1 covers the real path better.

## 5. Rollback

`git revert`, rebuild the backend (`--no-deps`). The scan returns to its inline form; behaviour is
the same either way. The test-stack event stays (append-only), labelled by this draft.

## 6. Execution record (2026-12-06)

Owner: "merged #18, Execute J1 and J2 as recommended". Branch `security/account-scan-test` from
`main` at `e54bb3b` (PR #18's merge).

| Step | Result |
| --- | --- |
| Red | 10 new tests (7 listed values, good password, only-the-match, wiring): **10 failed**, all `ImportError` on the missing function except the wiring test (assertion); 47 others passed |
| Extract | `flag_public_password_accounts` in `security_config.py`; `main.py`'s lifespan selects the three accounts, passes `verify_password` and a `record_event` writing the same `SecurityEvent` and log line as before. `KNOWN_PUBLIC_PASSWORDS` no longer imported by `main.py` (only the function uses it) |
| Green | The 3 files of §3.1: **91 passed**. CI unit command locally: **229 passed, 1 skipped, 5 deselected** |
| Mutation check | Each break turned the tests red, then the files were restored byte for byte (`cmp`) and went green: no event recorded → 8 failed; flag not set → 8 failed; dead scan (verify never matches, the silent path in §1) → 8 failed; lifespan passes a stand-in verify → 1 failed (wiring); lifespan never calls the scan → 1 failed (wiring) |
| **J1, positive control (test stack)** | Stack rebuilt and started on this branch's code (`flag_public_password_accounts` present in the container). Baseline: 0 `PUBLIC_PASSWORD_DETECTED`, all three accounts unflagged. Viewer's stored hash saved to scratch (61 bytes, never printed); set, as `grc_app`, to the app's own `get_password_hash` of one listed value (chosen inside the container, never printed). Restart: **event id 2840, `PUBLIC_PASSWORD_DETECTED`, user `viewer`, ip `startup`**; viewer `must_change_password = t`, admin and analyst `f`; the log line written once. No listed value appears in the event or the log (checked by script, yes/no only). Restored the saved hash and the flag; restart: no new event, all `f`; **the viewer logs in with its real password** (200, `must_change_password` false); readiness `ready`, 6/6. Test stack stopped. Event 2840 stays (append-only), evidence for this record |
| J2 | No new CI dependency; `requirements-ci.txt` unchanged |
| Dev backend | `up -d --build --no-deps backend`: image `423bfd465cea`, healthy, "Application startup complete", readiness 6/6, `security_events` unchanged (236, max id 236, 0 `PUBLIC_PASSWORD_DETECTED`), no account flagged. Frontend untouched |
| Docs | `Security_Hardening_refactor.md` §S5 annotated (logs at `error`, sets the flag directly; same effect); `Deny_List_Completion_refactor.md` §6 follow-up marked done; pipeline draft §12 row 57 |

**What this proves, and what it doesn't.** The scan fires on a real bcrypt hash in a real database
and writes the event without the value. The unit tests fail if the logic breaks, or if `lifespan`
stops calling the scan or passes it another verify. **They don't catch `lifespan` handing the scan
an empty or short account list** (found in the owner-requested review, 2026-12-06: with the
`seeded_accounts.append(account)` line removed, all 57 tests in the file stay green, and the scan
would silently check nothing). J1 showed the real list is passed today; closed the same day by
K (a), §8.
It still covers only the three seeded accounts (§4 of the parent draft), and the real-bcrypt path is
proven once, not on every PR (J2).

## 7. Review before merge (owner's request, 2026-12-06)

Re-read the diff and re-ran the checks behind each claim. Confirmed: the extraction is behaviour-
identical (same per-account order, same event, same log line, same commit); the code running on
dev matches the commit byte for byte (`main.py`, `security_config.py`, line endings aside); the
diff adds no listed value and no career reference.

**Found: one gap, same failure class as §1.** A sixth deliberate break, removing
`seeded_accounts.append(account)` from `lifespan`, leaves every test green: the scan would run on an
empty list and stay silent. The wiring test reads `main.py` as text and can't see what list is
passed. Options for the owner:

- **K (a). Fail closed (recommended).** `flag_public_password_accounts` also takes the three seeded
  usernames and raises if the accounts it's given don't match them; startup then refuses to boot
  with a message naming the missing account (never a value). After seeding, all three always
  exist, so this can only fire if the lookup is broken. Unit-testable; turns a silent dead scan
  into a loud one. A small behaviour change: a boot that would have run a blind scan now stops.
- **K (b). Text test only.** Assert the `append` line is in `lifespan`. Catches this exact edit,
  not a broken query; brittle.
- **K (c). Leave it**, recorded here as a known limit (J1 proved today's list).

**Owner's decision: "Execute K(a) as recommended"** (2026-12-06).

## 8. Execution record, K (a): the scan fails closed (2026-12-06)

`flag_public_password_accounts` now also takes the seeded usernames and, before checking anything,
raises unless it was handed each of them exactly once. The message names accounts only (missing,
unexpected, duplicated), never a hash or a value. `lifespan` builds one `seeded_usernames` tuple and
uses it for both the lookup loop and the call, so they can't drift apart.

| Step | Result |
| --- | --- |
| Red | 4 new tests (empty list, one missing, a duplicate standing in for a missing one, an unexpected account; nothing gets scanned in any of them) plus the strengthened wiring test: **14 failed** (the existing scan tests too, since the signature changed), 47 passed |
| Green | The 3 files: **95 passed**. CI unit command locally: **233 passed, 1 skipped, 5 deselected** |
| Mutation check | Guard removed → 4 failed; guard only checks "not empty" → 3 failed; `lifespan` passes names other than the lookup's tuple → 1 failed; lookup loop stops iterating that tuple → 1 failed. Files restored byte for byte, green |
| **Runtime proof (test stack)** | Rebuilt on this code. **Normal boot passes the guard:** healthy, "Application startup complete", no refusal, no new event, all accounts unflagged. **§7's break, live:** the `append` line removed in the running container (`docker cp` of a mutated `main.py`), restart → `RuntimeError: Startup account scan refused: … (missing: ['admin', 'analyst', 'viewer'] …)`, "Application startup failed. Exiting.", restart loop, never healthy. Recreated from the unmodified image: code matches the repo (`main.py` hash equal), healthy, readiness 6/6, no new event. Test stack stopped |
| Dev backend | `up -d --build --no-deps backend`: image `bd83ebc2d561`, deployed `main.py` and `security_config.py` match the repo, healthy, "Application startup complete", no refusal, 0 `PUBLIC_PASSWORD_DETECTED`, no account flagged, readiness 6/6 |

**What changed for a running system:** only if the account lookup is broken. Then the backend
refuses to start, like the other startup guards in `security_config.py` (config and database
posture), instead of running a scan that checks nothing.

