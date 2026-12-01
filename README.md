# WSR Core 2.0 (`WSR-CORE-2.0`)

WSR Core 2.0 là add-on chuẩn hóa vận hành AI Agent cho **Antigravity IDE** và **Codex IDE**, tập trung vào kernel tinh gọn, Approval Gate an toàn, Plan Guard và bộ công cụ kiểm định chất lượng JIT.

Mọi phản hồi kết thúc bằng `[Context: ~X% | Trạng thái: ...]`; WSR ưu tiên usage native, fallback estimator vẫn hiển thị tỷ lệ.

## Hai adapter ưu tiên

| IDE | Router native | Workflow | Skill |
|---|---|---|---|
| Codex | `~/.codex/AGENTS.md` | index trong router, JIT từ package | `~/.agents/skills` |
| Antigravity | `~/.gemini/GEMINI.md` | `~/.gemini/config/global_workflows` | `~/.gemini/antigravity/skills` |

Codex và Antigravity dùng chung kernel ([GEMINI.md](./GEMINI.md)), nhưng binding theo discovery native riêng. Gemini là compatibility adapter của cùng `gemini-family`; Claude và Cursor bị tắt.

Codex sync triển khai cả `AGENTS.md` và `GEMINI.md`. Một `AGENTS.override.md` không tham chiếu router sẽ chặn sync an toàn.

## Quy trình & Kỹ năng cốt lõi

- **Workflows (`/`)**: `/br` (thảo luận read-only), `/pl` (lập kế hoạch với Plan Guard), `/diag` (chẩn đoán nguyên nhân gốc), `/tdd` (red-green-refactor có duyệt), `/verify` (cổng kiểm chứng), `/audit` (chạy WSR audit), `/clean` (dọn file tạm theo whitelist), `/sync` (đồng bộ IDE sau khi duyệt), `/commit` (commit & push `origin/main`), `/help` (`/wsr-help`).
- **Skills (`skills/`)**: `wsr-audit`, `wsr-debt`, `wsr-diagnose`, `wsr-review`, `wsr-tdd`, `wsr-verify`.
- **Context thresholds**: cảnh báo `60%`, handoff `75%`, tới hạn `85%` (`checkpoint_then_stop`).

## Kiểm định và đồng bộ

`scripts/wsr_audit.py` thực hiện audit read-only 6 nhóm: integrity, structure, minimality, dependency, resource và IDE. Quick audit đọc thay đổi; deep audit đọc toàn tree.
JSON report dùng schema `schemas/wsr-audit-report-v1.schema.json`.

```text
python scripts/wsr_audit.py --mode quick
python scripts/wsr_audit.py --mode deep --json
python tests/audit/run_fixtures.py
python tests/conformance/run_conformance.py
```

```text
python scripts/sync_config.py --adapter codex --target-root <sandbox> --root-override skills=<sandbox-skills>
python scripts/sync_config.py --adapter antigravity --target-root <sandbox>
```

Apply yêu cầu `--apply` và approval token đúng build (`WSR-CORE-2.0`). Không có force-sync.
`/commit` là ngoại lệ có chủ đích: commit mọi thay đổi và push `origin/main`.
