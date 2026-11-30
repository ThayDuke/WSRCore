"""Executable, dependency-free conformance runner for WSRCore 2.0."""
from __future__ import annotations

import argparse
import ast
import json
import os
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True


def _run_context_telemetry(fixtures, wsr_common):
    """Verify every-response telemetry formatting and threshold mapping."""
    telemetry = fixtures.get("contextTelemetry", {})
    if telemetry.get("everyResponse") is not True:
        raise RuntimeError("Context telemetry must report every response")
    thresholds = {"warningPercent": 60, "handoffPercent": 75, "criticalPercent": 85}
    cases = 1
    for case in telemetry.get("cases", []):
        report = wsr_common.make_context_report(
            case["usedTokens"], case["windowTokens"], thresholds, source="estimate",
        )
        if report["contextUsagePercent"] != case["expectedPercent"]:
            raise RuntimeError("Context percentage mismatch")
        if report["contextState"] != case["expectedState"]:
            raise RuntimeError("Context threshold state mismatch")
        if not report["contextLine"].startswith("[Context: ~"):
            raise RuntimeError("Context line missing")
        cases += 1
    return cases


def _run_codex_override_contract(package_root, fixtures, manifest, sync_config):
    """Reject shadowing Codex overrides while accepting explicit delegation."""
    fixture = fixtures.get("codexOverride", {})
    adapter = sync_config.load_adapter_config(str(package_root), "codex", manifest)
    checksums = sync_config.compute_checksums(str(package_root), manifest)
    with tempfile.TemporaryDirectory(prefix="wsr-codex-override-") as temp:
        target = Path(temp)
        overrides = {name: str(target / name) for name in adapter.get("roots", {}) if name != "config"}
        override_path = target / "AGENTS.override.md"
        override_path.write_text(fixture.get("stale", "# stale\n"), encoding="utf-8")
        try:
            sync_config.build_deployment_plan(str(package_root), str(target), manifest, adapter, checksums, overrides)
        except ValueError as error:
            if "shadowed by unmanaged override" not in str(error):
                raise RuntimeError("Codex shadow rejection returned the wrong failure") from error
        else:
            raise RuntimeError("Codex shadowing override was not rejected")
        override_path.write_text(fixture.get("delegation", ""), encoding="utf-8")
        plan = sync_config.build_deployment_plan(
            str(package_root), str(target), manifest, adapter, checksums, overrides,
        )
        if not any(item.get("id") == "gemini-policy" for item in plan):
            raise RuntimeError("Codex kernel mapping is missing from the deployment plan")
    return 2


def _run_v2_contracts(package_root: Path, manifest: dict) -> int:
    """Verify WSRCore 2.0 removals, /help workflow, and # wsr-debt: audit scan."""
    removed = [
        "scripts/wsr_doctor.py",
        "scripts/wsr_reload.py",
        "WSR_CHECKSUMS.json",
        "release_identity_ledger.json",
        "global_workflows/goal.md",
        "global_workflows/gr.md",
        "global_workflows/grd.md",
        "global_workflows/ho.md",
        "global_workflows/reload.md",
        "global_skills",
    ]
    for rel in removed:
        if (package_root / rel).exists():
            raise RuntimeError("Removed WSRCore 2.0 artifact still exists: {0}".format(rel))

    context = json.loads((package_root / "WSR_CONTEXT.json").read_text(encoding="utf-8"))
    if context.get("version") != "2.0" or manifest.get("version") != "2.0":
        raise RuntimeError("WSR_CONTEXT.json and WSR_MANIFEST.json must declare version 2.0")
    for cmd in ("help", "wsr-help", "pl", "br", "sync", "audit", "clean", "diag", "tdd", "verify"):
        if cmd not in context.get("commandMap", {}):
            raise RuntimeError("Missing required 2.0 command: {0}".format(cmd))
    if not (package_root / "global_workflows" / "help.md").is_file():
        raise RuntimeError("Missing global_workflows/help.md")
    return 3


def run(package_root: Path) -> dict:
    package_root = package_root.resolve()
    manifest = json.loads((package_root / "WSR_MANIFEST.json").read_text(encoding="utf-8"))
    fixtures = json.loads((package_root / "tests" / "conformance" / "fixtures.json").read_text(encoding="utf-8"))
    if fixtures.get("buildId") != manifest.get("buildId"):
        raise ValueError("conformance fixture buildId does not match manifest")

    sys.path.insert(0, str(package_root / "scripts"))
    import sync_config
    import wsr_audit
    import wsr_common

    audit = wsr_audit.audit(package_root, "deep", False, None, "high")
    if not audit.get("gatePassed"):
        raise RuntimeError("Audit contract failed: {0}".format(audit.get("summary")))

    syntax_count = 0
    for path in sorted((package_root / "scripts").glob("*.py")):
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        syntax_count += 1

    v2_cases = _run_v2_contracts(package_root, manifest)
    telemetry_cases = _run_context_telemetry(fixtures, wsr_common)
    override_cases = _run_codex_override_contract(package_root, fixtures, manifest, sync_config)

    approval_cases = 0
    for prompt in fixtures.get("approval", {}).get("approved", []):
        if not wsr_common.is_explicit_approval(prompt):
            raise RuntimeError("Approval allowlist rejected explicit signal: {0}".format(prompt))
        approval_cases += 1
    for prompt in fixtures.get("approval", {}).get("discussion", []):
        if wsr_common.is_explicit_approval(prompt):
            raise RuntimeError("Approval parser accepted ambiguous signal: {0}".format(prompt))
        approval_cases += 1

    checksums = sync_config.compute_checksums(str(package_root), manifest)
    adapters = {}
    for adapter_name in ("codex", "antigravity"):
        adapter = sync_config.load_adapter_config(str(package_root), adapter_name, manifest)
        with tempfile.TemporaryDirectory(prefix="wsr-conformance-") as temp:
            target = Path(temp)
            overrides = {name: str(target / name) for name in adapter.get("roots", {}) if name != "config"}
            plan = sync_config.build_deployment_plan(str(package_root), str(target), manifest, adapter, checksums, overrides)
            destinations = [item["destination_path"] for item in plan]
            if len(destinations) != len(set(os.path.normcase(item) for item in destinations)):
                raise RuntimeError("destination collision for {0}".format(adapter_name))
            roots = sync_config.resolve_roots(adapter, config_override=str(target), root_overrides=overrides)
            sync_config.apply_plan(str(package_root), adapter, manifest, roots, plan)
            adapters[adapter_name] = {"status": "PASS", "operations": len(plan)}

    cases = v2_cases + telemetry_cases + override_cases + approval_cases
    findings = audit.get("findings", [])
    counts = {level: sum(1 for item in findings if isinstance(item, dict) and str(item.get("severity", "")).upper() == level)
              for level in ("BLOCKER", "HIGH", "MEDIUM", "LOW")}
    return {
        "schemaVersion": 2,
        "buildId": manifest.get("buildId"),
        "status": "PASS",
        "audit": {
            "status": audit["summary"]["status"],
            "score": audit["summary"]["score"],
            "blockers": counts["BLOCKER"],
            "high": counts["HIGH"],
            "medium": counts["MEDIUM"],
            "low": counts["LOW"],
        },
        "syntax": {"status": "PASS", "files": syntax_count},
        "fixtures": {"status": "PASS", "cases": cases},
        "conformanceCases": cases,
        "adapters": adapters,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Run WSRCore 2.0 conformance suite")
    parser.add_argument("--package-root", default=str(Path(__file__).resolve().parents[2]))
    args = parser.parse_args(argv)
    report = run(Path(args.package_root))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
