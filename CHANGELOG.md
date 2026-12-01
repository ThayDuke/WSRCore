# WSR Core Changelog

## [2.0] - 2026-11-30
- Released `WSR-CORE-2.0` (`schemaVersion: 2`) for Antigravity IDE and Codex IDE.
- Streamlined kernel (`GEMINI.md`), `AGENTS.md`, `WSR_CONTEXT.json`, and `WSR_MANIFEST.json`.
- Standardized 10 core workflows (`/audit`, `/br`, `/clean`, `/commit`, `/diag`, `/help`, `/pl`, `/sync`, `/tdd`, `/verify`) and 6 core skills (`wsr-audit`, `wsr-debt`, `wsr-diagnose`, `wsr-review`, `wsr-tdd`, `wsr-verify`).
- Removed legacy workflows (`/goal`, `/gr`, `/grd`, `/ho`, `/reload`), legacy skills, `wsr_doctor.py`, and `wsr_reload.py`.
- Updated `scripts/sync_config.py`, `scripts/pack_wsr.py`, `scripts/wsr_audit.py`, and `tests/conformance/run_conformance.py` for WSR Core 2.0.
