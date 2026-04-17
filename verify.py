"""DGF verifier — walks governance_framework/fixtures/ and runs the diff
engine against each fixture, comparing against expected.json.

Exit code:
    0 = all fixtures pass
    1 = one or more fixtures fail
    2 = framework scaffolding error

This is the v0.1 release gate. No control ships in v0.1 without a
passing fixture, so `make dgf-verify` must be green before tagging.

Usage:
    python governance_framework/verify.py
    python governance_framework/verify.py --control DGF-BC-001
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import yaml  # type: ignore

ROOT = Path(__file__).resolve().parent
FIXTURES = ROOT / "fixtures"
CONTROLS = ROOT / "controls"


def _load_yaml(path: Path) -> Dict[str, Any]:
    return yaml.safe_load(path.read_text())


def _match_change(actual: Dict[str, Any], expected: Dict[str, Any]) -> bool:
    if expected.get("type") != actual.get("type"):
        return False
    if "severity" in expected and expected["severity"] != actual.get("severity"):
        return False
    if "path_contains" in expected:
        if expected["path_contains"] not in (actual.get("path") or ""):
            return False
    if "path" in expected and expected["path"] != actual.get("path"):
        return False
    return True


def _run_engine(old: Dict[str, Any], new: Dict[str, Any]) -> List[Dict[str, Any]]:
    from core.diff_engine_v2 import OpenAPIDiffEngine  # local import to keep CLI light

    engine = OpenAPIDiffEngine()
    changes = engine.compare(old, new)
    return [
        {
            "type": c.type.value,
            "path": c.path,
            "severity": c.severity,
            "message": c.message,
            "is_breaking": c.is_breaking,
        }
        for c in changes
    ]


def verify_fixture(fixture_dir: Path) -> Dict[str, Any]:
    control_id = fixture_dir.name
    result: Dict[str, Any] = {"control_id": control_id, "ok": False, "errors": []}

    old_path = fixture_dir / "old.yaml"
    new_path = fixture_dir / "new.yaml"
    expected_path = fixture_dir / "expected.json"

    for required in (old_path, new_path, expected_path):
        if not required.exists():
            result["errors"].append(f"missing {required.name}")
            return result

    try:
        old = _load_yaml(old_path)
        new = _load_yaml(new_path)
        expected = json.loads(expected_path.read_text())
    except Exception as exc:
        result["errors"].append(f"parse failed: {exc}")
        return result

    try:
        actual_changes = _run_engine(old, new)
    except Exception as exc:
        result["errors"].append(f"engine raised: {exc}")
        return result

    # Breaking flag
    any_breaking = any(c.get("is_breaking") for c in actual_changes)
    if expected.get("expect_breaking") and not any_breaking:
        result["errors"].append("expected at least one breaking change, none detected")

    # Expected change list
    for exp in expected.get("expected_changes", []):
        matched = any(_match_change(a, exp) for a in actual_changes)
        if not matched:
            result["errors"].append(f"no actual change matched expected: {exp}")

    result["actual_changes"] = actual_changes
    result["ok"] = not result["errors"]
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify DGF fixtures against the diff engine")
    parser.add_argument("--control", default="", help="Single control id (e.g. DGF-BC-001)")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    if not FIXTURES.exists():
        print(f"ERROR: fixtures dir not found at {FIXTURES}", file=sys.stderr)
        return 2

    fixture_dirs = sorted(
        d for d in FIXTURES.iterdir()
        if d.is_dir() and (not args.control or d.name == args.control)
    )
    if not fixture_dirs:
        print(f"no fixtures matched {args.control!r}", file=sys.stderr)
        return 2

    total = 0
    failed = 0
    for fd in fixture_dirs:
        total += 1
        r = verify_fixture(fd)
        status = "PASS" if r["ok"] else "FAIL"
        print(f"[{status}] {r['control_id']}")
        if not r["ok"]:
            failed += 1
            for err in r["errors"]:
                print(f"    - {err}")
            if args.verbose:
                print(f"    actual: {json.dumps(r.get('actual_changes', []), indent=2)}")

    print(f"\n{total - failed}/{total} passed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
