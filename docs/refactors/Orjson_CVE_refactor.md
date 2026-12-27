# orjson: a CRITICAL vulnerability with no fix (CVE-2026-120506)

**Status: O1 (a) APPROVED by the owner 2026-12-26 and applied the same day (register T03, expires
2027-01-15).** Removal of `orjson` is still to do, with the PyJWT change. §1 to §5 are as approved.

## 0. In plain English

`orjson` is a fast JSON library that came along with LangChain. Researchers published serious flaws
in it, the maintainer hasn't fixed them, and our scanner started reporting one as CRITICAL after our
last green build. **Every pull request now fails CI, even a documents-only one (PR #26).**

Our app loads the library but never uses it: like a faulty power tool that came in the box and stays
unplugged. So the risk today is low, but the right end state is to not have it in the box.

## 1. The finding

| | |
| --- | --- |
| Where | `orjson` 3.13.0, `backend/requirements.txt` and the backend image; CI jobs `deps` and `image` on PR #26 |
| CVE-2026-120506 | CRITICAL. Writing nested arrays with `orjson.dumps()` can write past the end of memory: a crash, possibly code execution. Affects 3.10.6 to 3.13.0 (GitHub advisory GHSA-x24x-6cph-g679, 2026-12-08) |
| Same library, below our CRITICAL gate | CVE-2026-111186 and CVE-2026-111182 (HIGH), CVE-2026-111189 (medium) |
| Fix | **None.** 3.13.0 is the latest release. The researchers (Trail of Bits) say not to downgrade: older versions may be affected too |
| Exploited in the wild | Not reported by the advisory, CERT/CC or Trail of Bits |

CERT/CC's note (VU#691395) and the GitHub advisory attach this CVE number to different `dumps()` flaws.
It doesn't change anything here: both need an attacker's data to reach `orjson.dumps()`.

## 2. Can it reach us?

| Check (running dev image, one-off process) | Result |
| --- | --- |
| Who needs it | `langsmith` (needed by `langchain-core`) and `langgraph-sdk` (via `langchain`) |
| Loaded by the backend | yes, by `langsmith` |
| Calls while a prompt runs through our chat chain (fake model, no Groq) | **0** `dumps`, **0** `loads`. Control: one direct LangSmith call moved the counter to 1 |
| What would make it run | LangSmith tracing. No tracing variable is set in the container, the compose file or the Dockerfiles |
| Any API route answering with `ORJSONResponse` | none |
| Does the app load and run that chain with `orjson` blocked? | **yes**; LangSmith falls back to Python's own `json` |
| Does the backend use `langchain` or `langgraph` themselves? | no import in our code, and neither is loaded. `langchain` is listed in `requirements.in` but unused |

Not checked: a real Groq call with `orjson` blocked (weekend only), and the full test suite without it.

## 3. Decision O1

- **(a) Accept until 2027-01-15, then remove it. Recommended.** Register row T03 plus a
  `.trivyignore.yaml` entry, both expiring on the same day as T01 (`python-jose`). The PyJWT change
  already rebuilds the Python package list, so the removal goes in with it: drop the unused `langchain`
  (which removes `langgraph-sdk`), then leave `orjson` out of the list. The benchmark's before and
  after runs keep the same packages.
- **(b) Remove it now, before v15.** Cleaner, but it rebuilds the package list and needs a full test
  pass first, so v15 moves to a later weekend.
- **(c) Swap in `meteorjson`**, Trail of Bits' patched copy. Not recommended: it replaces a library we
  don't use with another one, supported only until 2027-05-31.

**Condition on (a):** LangSmith tracing stays off while T03 is open. Turning it on ends the acceptance.

## 4. What (a) changes

`.trivyignore.yaml`:

```yaml
  - id: CVE-2026-120506
    statement: "owner: Efosa; orjson 3.13.0 heap overflow in dumps(), no fixed version; never called while LangSmith tracing is off (register T03)"
    expired_at: 2027-01-15
```

`docs/security/accepted-findings.md`, one row:

```text
| T03 | trivy | `CVE-2026-120506` | `orjson` 3.13.0 (backend lock and image) | Efosa | CRITICAL heap overflow in `orjson.dumps()`; **no fixed version exists**. Loaded by `langsmith` but never called in our chat chain (0 calls measured, 2026-12-26) while LangSmith tracing is off, which is a condition of this acceptance. To be removed with the PyJWT change (`Orjson_CVE_refactor.md`) | 2027-01-15 |
```

No app code, no package and no image content changes. `tests/test_accepted_findings.py` already checks
the owner, date and matching row, so the CI unit count doesn't change.

## 5. Steps

1. Apply §4 on PR #26's branch, so the owner merges once; CI must go fully green.
2. Owner merges PR #26.
3. Removal designed and tested in the PyJWT draft, before 2027-01-15. On that date Trivy stops
   honouring both exceptions and CI goes red by itself.

**Rollback:** revert the commit; CI goes back to failing on the finding.
