"""Startup fail-closed checks (core.security_config). Pure unit tests: no stack, no Groq."""
import hashlib
from types import SimpleNamespace

import pytest

from core.security_config import (
    KNOWN_PUBLIC_PASSWORDS, JWT_PLACEHOLDER, assert_secure_config, config_problems, password_problem,
)

GOOD_PW = "a-long-enough-password"
GOOD_JWT = "x" * 64


def cfg(**overrides):
    base = dict(AUTH_ENABLED=True, JWT_SECRET_KEY=GOOD_JWT,
                ADMIN_PASSWORD=GOOD_PW, ANALYST_PASSWORD=GOOD_PW, VIEWER_PASSWORD=GOOD_PW)
    base.update(overrides)
    return SimpleNamespace(**base)


def test_good_config_passes():
    assert config_problems(cfg()) == []
    assert_secure_config(cfg())  # does not raise


# Every distinct password value the full-history gitleaks scan found (2026-11-30; register
# G01-G16 in docs/security/accepted-findings.md), as fingerprints, never the values: first place
# each appeared, and how many findings carry it. The test above only loops over the deny-list, so
# it can't notice a value that is missing from it; this one can (2026-12-05, two were missing).
# A fingerprint is PBKDF2-SHA256 with a fixed public salt: the values are public, so it only
# identifies. Inventory method: docs/refactors/Deny_List_Completion_refactor.md section 1.
HISTORY_INVENTORY = {
    "c5237281a5840507b6b9ecb59ceaebcc457200e316d0010e3cf6009ba1d179b2": "43cefc9:backend/tests/test_security_config.py:50 (18 findings)",
    "0bf7dd6bfb045a880237a07d55f53e47e65408015d4983914511eff270ee28bd": "7b87616:pytest_results.txt:39 (5; April admin password, f3db1ca IAM tests)",
    "2c856c9a5bdc609f47d9f3717a735a5e422fed2e2c2a4a144c6ebbe68e2ab6a6": "ae37fc7:backend/tests/test_iam_05.py:68 (3)",
    "2436f928e772630ae4af92cd605354774b1dbf447d192a9db6769db88f46ed75": "b252ee4:.env.example:16 (1)",
    "f97fe5210964492962767f5694b42be9ab8c3d77b327fa2ce8b17e1a1f761f0e": "b252ee4:.env.example:28 (3)",
    "98ec52194c7d29ccb712b57aec51d8598ae8b329f33d63dfebc2808ffa301cd9": "b252ee4:.env.example:31 (2)",
}


def _fingerprint(value: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", value.encode(), b"grc-deny-list-inventory", 1000).hex()


def test_deny_list_covers_every_public_value_in_history():
    listed = {_fingerprint(pw) for pw in KNOWN_PUBLIC_PASSWORDS}
    missing = sorted(where for fp, where in HISTORY_INVENTORY.items() if fp not in listed)
    assert missing == [], f"public in history but not on the deny-list: {missing}"


@pytest.mark.parametrize("pw", sorted(KNOWN_PUBLIC_PASSWORDS))
def test_every_known_public_password_is_rejected(pw):
    assert password_problem(pw) == "is a publicly known value"


# ── Startup account scan (Account_Scan_Test_refactor.md) ────────────────────────────────
# Until 2026-12-06 nothing tested the scan, and it had never fired, so "no event" could not tell
# "no account matched" from "the scan is dead". These use a stand-in verify (CI's unit job has no
# bcrypt); the real bcrypt + database path was checked once on the test stack (draft §6).
def _account(username, password):
    return SimpleNamespace(username=username, hashed_password=f"fake-hash:{password}",
                           must_change_password=False)


def _fake_verify(plain, hashed):
    return hashed == f"fake-hash:{plain}"


def _scan(accounts, expected=None):
    from core.security_config import flag_public_password_accounts
    events = []
    if expected is None:
        expected = [a.username for a in accounts]
    flagged = flag_public_password_accounts(accounts, _fake_verify, events.append, expected)
    return flagged, events


@pytest.mark.parametrize("pw", sorted(KNOWN_PUBLIC_PASSWORDS))
def test_account_scan_flags_every_listed_password(pw):
    account = _account("viewer", pw)
    flagged, events = _scan([account])
    assert flagged == ["viewer"]
    assert account.must_change_password is True
    assert events == ["viewer"]                      # one event, the username only
    assert all(pw not in str(e) for e in events)     # never the password


def test_account_scan_leaves_a_good_password_alone():
    account = _account("admin", GOOD_PW)
    assert _scan([account]) == ([], [])
    assert account.must_change_password is False


def test_account_scan_flags_only_the_matching_account():
    listed = sorted(KNOWN_PUBLIC_PASSWORDS)[0]
    accounts = [_account("admin", GOOD_PW), _account("analyst", listed), _account("viewer", GOOD_PW)]
    flagged, events = _scan(accounts)
    assert flagged == events == ["analyst"]
    assert [a.must_change_password for a in accounts] == [False, True, False]


# Fail closed (owner decision K (a), 2026-12-06): a scan handed an empty or short account list
# would check nothing and stay silent, and no unit test can see the database lookup that builds
# the list. So the scan refuses to run unless it got exactly the seeded accounts.
@pytest.mark.parametrize("present", [[], ["admin", "analyst"], ["admin", "admin", "analyst"]])
def test_account_scan_refuses_an_incomplete_account_list(present):
    accounts = [_account(u, GOOD_PW) for u in present]
    with pytest.raises(RuntimeError, match="account scan") as exc:
        _scan(accounts, expected=["admin", "analyst", "viewer"])
    assert "viewer" in str(exc.value)                 # names what's missing
    assert "fake-hash" not in str(exc.value)          # never a stored hash
    assert all(a.must_change_password is False for a in accounts)  # nothing scanned


def test_account_scan_refuses_an_unexpected_account():
    accounts = [_account(u, GOOD_PW) for u in ("admin", "analyst", "intruder")]
    with pytest.raises(RuntimeError, match="intruder"):
        _scan(accounts, expected=["admin", "analyst", "viewer"])


def _lifespan_source():
    # main.py can't be imported without the full stack, so read it as text (as test_repo_policy does).
    from pathlib import Path
    main = (Path(__file__).resolve().parents[1] / "main.py").read_text(encoding="utf-8")
    return main.split("async def lifespan", 1)[1].split("\nasync def ", 1)[0].split("\ndef ", 1)[0]


def test_startup_runs_the_account_scan_with_the_real_verify():
    lifespan = _lifespan_source()
    assert "flag_public_password_accounts(" in lifespan
    call = lifespan.split("flag_public_password_accounts(", 1)[1].split(")", 1)[0]
    assert "verify_password" in call
    # The expected names are the same tuple the lookup loop iterates over.
    assert "seeded_usernames" in call
    assert "for uname in seeded_usernames:" in lifespan


@pytest.mark.parametrize("pw, reason", [
    ("short", "shorter"),
    ("é" * 37, "72-byte"),          # 37 chars but 74 bytes: bcrypt would silently truncate
])
def test_weak_passwords_are_rejected(pw, reason):
    assert reason in password_problem(pw)


def test_jwt_placeholder_and_short_secret_are_rejected():
    assert any("JWT_SECRET_KEY" in p for p in config_problems(cfg(JWT_SECRET_KEY=JWT_PLACEHOLDER)))
    assert any("JWT_SECRET_KEY" in p for p in config_problems(cfg(JWT_SECRET_KEY="x" * 31)))


def test_auth_disabled_is_rejected():
    assert "AUTH_ENABLED is off" in config_problems(cfg(AUTH_ENABLED=False))


def test_default_bind_host_is_loopback():
    # `python main.py` binds settings.HOST. A 0.0.0.0 default exposed a directly-run backend to
    # the whole network. Docker is unaffected: its CMD passes --host itself and publishes
    # 127.0.0.1 only.
    from core.config import Settings
    assert Settings.model_fields["HOST"].default == "127.0.0.1"


def test_error_names_the_setting_but_never_the_value():
    with pytest.raises(RuntimeError) as exc:
        assert_secure_config(cfg(ADMIN_PASSWORD="grc-admin-2026", VIEWER_PASSWORD="tiny"))
    msg = str(exc.value)
    assert "ADMIN_PASSWORD" in msg and "VIEWER_PASSWORD" in msg
    assert "grc-admin-2026" not in msg and "tiny" not in msg


# ── Database posture guard (Secrets_DB_Privilege_refactor.md §5.4) ──────────────────────
from core.security_config import PROTECTED_TABLES, assert_db_posture_facts, db_posture_problems  # noqa: E402


def facts(**overrides):
    base = {
        "flags": {"rolsuper": False, "rolcreaterole": False, "rolcreatedb": False, "rolbypassrls": False},
        "owned_objects": 0,
        "tables": {t: {"update": True, "delete": True, "truncate": True, "chain": True}
                   for t in PROTECTED_TABLES},
    }
    base.update(overrides)
    return base


def test_least_privilege_posture_passes():
    assert db_posture_problems(facts()) == []
    assert_db_posture_facts(facts())  # does not raise


@pytest.mark.parametrize("flag", ["rolsuper", "rolcreaterole", "rolcreatedb", "rolbypassrls"])
def test_privileged_role_is_refused(flag):
    f = facts()
    f["flags"][flag] = True
    with pytest.raises(RuntimeError, match=flag):
        assert_db_posture_facts(f)


def test_role_that_owns_objects_is_refused():
    with pytest.raises(RuntimeError, match="owns"):
        assert_db_posture_facts(facts(owned_objects=3))


@pytest.mark.parametrize("table", PROTECTED_TABLES)
@pytest.mark.parametrize("check", ["update", "delete", "truncate", "chain"])
def test_missing_or_disabled_trigger_is_refused(table, check):
    f = facts()
    f["tables"][table][check] = False
    with pytest.raises(RuntimeError, match=table):
        assert_db_posture_facts(f)


def test_missing_table_is_refused():
    f = facts()
    del f["tables"]["security_events"]
    with pytest.raises(RuntimeError, match="security_events"):
        assert_db_posture_facts(f)


def test_six_protected_tables():
    # risk_events added 2026-11-08 (Risk_Register_refactor.md T1). Changing this set is a
    # reviewed decision, which is why it's pinned here.
    assert set(PROTECTED_TABLES) == {"audit_logs", "evidence_chain", "security_events",
                                     "risk_acceptances", "stage_evidence_links", "risk_events"}
