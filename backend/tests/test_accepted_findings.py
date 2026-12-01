"""Every scanner exception is a risk acceptance: an owner, a reason and an expiry date.

The same discipline as the TPRM module's risk_acceptances. Trivy enforces `expired_at` itself;
gitleaks has no expiry field, so this test is what makes its baseline expire and keeps it honest:
- every .gitleaksignore entry is a bare fingerprint (commit:path:rule:line; it can't hold a secret
  or anyone's email, unlike gitleaks' JSON baseline, which needs the commit author's email to
  match) and is covered by a row in docs/security/accepted-findings.md;
- every .trivyignore.yaml entry has an owner, a reason and a future expiry, and a row;
- every row has an owner, a reason and a future ISO expiry date.
See docs/refactors/DevSecOps_Pipeline_refactor.md §4 and §12. Pure unit tests: no stack.
"""
import re
from datetime import date
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
REGISTER = REPO / "docs" / "security" / "accepted-findings.md"
GITLEAKS_IGNORE = REPO / ".gitleaksignore"
FINGERPRINT = re.compile(r"^[0-9a-f]{40}:[^:\s]+:[a-z0-9-]+:\d+$")
TRIVY_IGNORE = REPO / ".trivyignore.yaml"

COLUMNS = ["Ref", "Tool", "Finding", "Scope", "Owner", "Reason", "Expires"]


def register_rows(md: str) -> list[dict]:
    rows = []
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != len(COLUMNS) or cells[0] in ("Ref", "") or set(cells[0]) <= {"-", " "}:
            continue
        rows.append(dict(zip(COLUMNS, cells)))
    return rows


def _expiry(value: str, today: date):
    try:
        d = date.fromisoformat(str(value).strip("` "))
    except ValueError:
        return "expiry is not an ISO date"
    return None if d > today else f"expired on {d}"


def register_problems(rows: list[dict], today: date) -> list[str]:
    problems = [] if rows else ["register has no rows"]
    for r in rows:
        for col in ("Owner", "Reason", "Finding", "Scope"):
            if not r[col].strip("`— -"):
                problems.append(f"{r['Ref']}: empty {col}")
        why = _expiry(r["Expires"], today)
        if why:
            problems.append(f"{r['Ref']}: {why}")
    return problems


def ignore_entries(text: str) -> list[str]:
    return [l.strip() for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]


def gitleaks_problems(entries: list[str], rows: list[dict]) -> list[str]:
    scopes = {(r["Finding"].strip("`"), r["Scope"].strip("`")) for r in rows if r["Tool"] == "gitleaks"}
    problems = [] if entries else ["no entries"]
    for e in entries:
        if not FINGERPRINT.match(e):
            problems.append(f"'{e[:60]}': not a bare commit:path:rule:line fingerprint")
            continue
        commit, path = e.split(":")[0], e.split(":")[1]
        if (commit[:7], path) not in scopes:
            problems.append(f"{path}@{commit[:7]}: no row in the register")
    return problems


def trivy_problems(ignore: dict, rows: list[dict], today: date) -> list[str]:
    ids = {r["Finding"].strip("`") for r in rows if r["Tool"] == "trivy"}
    problems = []
    for e in (ignore or {}).get("vulnerabilities", []):
        vid = e.get("id", "?")
        if "owner:" not in str(e.get("statement", "")).lower():
            problems.append(f"{vid}: statement has no 'owner:'")
        why = _expiry(e.get("expired_at", ""), today)
        if why:
            problems.append(f"{vid}: {why}")
        if vid not in ids:
            problems.append(f"{vid}: no row in the register")
    return problems


# ---- the real files -------------------------------------------------------------------

def _rows():
    return register_rows(REGISTER.read_text(encoding="utf-8"))


def test_register_rows_are_complete_and_unexpired():
    assert register_problems(_rows(), date.today()) == []


def test_gitleaks_ignores_are_fingerprints_and_registered():
    assert gitleaks_problems(ignore_entries(GITLEAKS_IGNORE.read_text(encoding="utf-8")), _rows()) == []


def test_trivy_acceptances_are_owned_dated_and_registered():
    ignore = yaml.safe_load(TRIVY_IGNORE.read_text(encoding="utf-8"))
    assert ignore.get("vulnerabilities"), "no entries"
    assert trivy_problems(ignore, _rows(), date.today()) == []


# ---- the checkers must be able to fail ------------------------------------------------

TODAY = date(2026, 11, 30)
ROW = {"Ref": "G1", "Tool": "gitleaks", "Finding": "abc1234", "Scope": "a.py",
       "Owner": "Efosa", "Reason": "rotated", "Expires": "2027-11-30"}


@pytest.mark.parametrize("change, expect", [
    ({"Expires": "2026-11-01"}, "expired"),
    ({"Expires": "next year"}, "ISO"),
    ({"Owner": ""}, "empty Owner"),
    ({"Reason": "—"}, "empty Reason"),
])
def test_bad_register_rows_are_caught(change, expect):
    assert any(expect in p for p in register_problems([{**ROW, **change}], TODAY))


def test_good_register_row_passes():
    assert register_problems([ROW], TODAY) == []


def test_bad_or_unregistered_ignores_are_caught():
    ok = "abc1234" + "f" * 33 + ":a.py:assigned-password:12"
    assert gitleaks_problems(ignore_entries("# comment\n" + ok + "\n"), [ROW]) == []
    assert any("fingerprint" in p for p in gitleaks_problems(["a.py:assigned-password:12"], [ROW]))
    assert any("fingerprint" in p for p in gitleaks_problems([ok + " pw=hunter2hunter2"], [ROW]))
    assert any("no row" in p for p in gitleaks_problems([ok.replace("a.py", "b.py")], [ROW]))
    assert gitleaks_problems([], [ROW]) == ["no entries"]


def test_bad_trivy_entries_are_caught():
    row = {**ROW, "Tool": "trivy", "Finding": "CVE-1"}
    good = {"id": "CVE-1", "statement": "owner: Efosa; reason", "expired_at": "2027-01-15"}
    assert trivy_problems({"vulnerabilities": [good]}, [row], TODAY) == []
    for change, expect in [({"statement": "no owner"}, "owner"), ({"expired_at": "2026-11-01"}, "expired"),
                           ({"id": "CVE-2"}, "no row")]:
        assert any(expect in p for p in trivy_problems({"vulnerabilities": [{**good, **change}]}, [row], TODAY))
