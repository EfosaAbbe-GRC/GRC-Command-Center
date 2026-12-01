"""The CI workflow is itself a control, so its own weak spots are tested like any other code.

Guards (docs/refactors/DevSecOps_Pipeline_refactor.md, §4 and §12):
- every action pinned to a full commit SHA (a tag can be moved: the March 2026 trivy-action
  compromise rewrote nearly all of its tags);
- read-only default token, no `pull_request_target`, no persisted checkout credentials;
- fixed runner image and a timeout on every job;
- downloaded scanners checked against a sha256 written into the workflow;
- the CI requirement set is byte-for-byte the same pins and hashes as the main lock.
Each checker is also run against a deliberately bad example, so a checker that can't fail
can't pass silently.
Pure unit tests: no stack, no network.
"""
import re
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
WORKFLOW = REPO / ".github" / "workflows" / "security.yml"
LOCK = REPO / "backend" / "requirements.txt"
CI_LOCK = REPO / "backend" / "requirements-ci.txt"

SHA_PIN = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")


def _load(text):
    wf = yaml.safe_load(text)
    # PyYAML reads the bare key `on` as boolean True
    if True in wf and "on" not in wf:
        wf["on"] = wf.pop(True)
    return wf


def _steps(wf):
    for name, job in wf.get("jobs", {}).items():
        for step in job.get("steps", []):
            yield name, step


def workflow_problems(text: str) -> list[str]:
    wf = _load(text)
    problems = []
    if wf.get("permissions") != {"contents": "read"}:
        problems.append("top-level permissions must be exactly {contents: read}")
    triggers = wf.get("on") or {}
    if "pull_request_target" in (triggers if isinstance(triggers, (dict, list)) else [triggers]):
        problems.append("pull_request_target is not allowed")
    for name, job in wf.get("jobs", {}).items():
        if "timeout-minutes" not in job:
            problems.append(f"{name}: no timeout-minutes")
        runs_on = str(job.get("runs-on", ""))
        if runs_on.endswith("-latest"):
            problems.append(f"{name}: runs-on {runs_on} floats; pin the runner image")
    for name, step in _steps(wf):
        uses = step.get("uses")
        if uses and not SHA_PIN.match(uses):
            problems.append(f"{name}: '{uses}' is not pinned to a full commit SHA")
        if uses and uses.startswith("actions/checkout@"):
            if (step.get("with") or {}).get("persist-credentials") is not False:
                problems.append(f"{name}: checkout without persist-credentials: false")
    for key in ("GITLEAKS_SHA256", "TRIVY_SHA256"):
        if not re.fullmatch(r"[0-9a-f]{64}", str((wf.get("env") or {}).get(key, ""))):
            problems.append(f"env {key} is not a sha256")
    if "sha256sum -c" not in text:
        problems.append("downloaded binaries are never checksum-verified")
    return problems


def _blocks(text: str) -> dict[str, str]:
    """name -> 'name==version' plus its sorted --hash lines (comments dropped)."""
    out = {}
    for block in re.split(r"\n(?=[A-Za-z0-9])", text):
        m = re.match(r"([A-Za-z0-9_.\-]+)==(\S+)", block)
        if m:
            hashes = sorted(re.findall(r"--hash=sha256:[0-9a-f]{64}", block))
            out[m.group(1).lower()] = f"{m.group(1).lower()}=={m.group(2)} " + " ".join(hashes)
    return out


def ci_lock_problems(ci_text: str, lock_text: str) -> list[str]:
    ci, lock = _blocks(ci_text), _blocks(lock_text)
    problems = [f"{n}: not in requirements.txt" for n in ci if n not in lock]
    problems += [f"{n}: pin or hashes differ from requirements.txt" for n in ci
                 if n in lock and ci[n] != lock[n]]
    problems += [f"{n}: has no --hash" for n, b in ci.items() if "--hash" not in b]
    if not ci:
        problems.append("requirements-ci.txt has no pinned packages")
    return problems


# ---- the real files -------------------------------------------------------------------

def test_workflow_exists():
    assert WORKFLOW.is_file(), f"missing {WORKFLOW.relative_to(REPO)}"


def test_workflow_policy():
    assert workflow_problems(WORKFLOW.read_text(encoding="utf-8")) == []


def test_ci_requirements_match_the_main_lock():
    assert ci_lock_problems(CI_LOCK.read_text(encoding="utf-8"),
                            LOCK.read_text(encoding="utf-8")) == []


# ---- the checkers must be able to fail ------------------------------------------------

GOOD = """
on: {pull_request: {}}
permissions: {contents: read}
env: {GITLEAKS_SHA256: "%s", TRIVY_SHA256: "%s"}
jobs:
  a:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@%s
        with: {persist-credentials: false}
      - run: echo "x  f" | sha256sum -c -
""" % ("a" * 64, "b" * 64, "c" * 40)


def test_good_example_passes():
    assert workflow_problems(GOOD) == []


@pytest.mark.parametrize("bad, expect", [
    (GOOD.replace("@" + "c" * 40, "@v7"), "not pinned"),
    (GOOD.replace("{contents: read}", "write-all"), "top-level permissions"),
    (GOOD.replace("{pull_request: {}}", "{pull_request_target: {}}"), "pull_request_target"),
    (GOOD.replace("persist-credentials: false", "persist-credentials: true"), "persist-credentials"),
    (GOOD.replace("ubuntu-24.04", "ubuntu-latest"), "floats"),
    (GOOD.replace("    timeout-minutes: 5\n", ""), "timeout-minutes"),
    (GOOD.replace('"' + "a" * 64 + '"', '"latest"'), "GITLEAKS_SHA256"),
    (GOOD.replace("sha256sum -c -", "true"), "checksum-verified"),
])
def test_bad_workflows_are_caught(bad, expect):
    assert any(expect in p for p in workflow_problems(bad))


H1, H2 = "--hash=sha256:" + "1" * 64, "--hash=sha256:" + "2" * 64


@pytest.mark.parametrize("ci, expect", [
    (f"pytest==9.9.9 \\\n    {H1}\n", "differ"),
    (f"pytest==8.3.5 \\\n    {H2}\n", "differ"),
    (f"left-pad==1.0 \\\n    {H1}\n", "not in requirements.txt"),
    ("", "no pinned packages"),
])
def test_bad_ci_locks_are_caught(ci, expect):
    lock = f"pytest==8.3.5 \\\n    {H1}\n    # via -r requirements.in\n"
    assert any(expect in p for p in ci_lock_problems(ci, lock))
