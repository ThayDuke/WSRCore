---
description: Display quick reference for WSRCore 2.0 (/help and /wsr-help)
---

# /help (Alias: `/wsr-help`)

Hiển thị hướng dẫn sử dụng nhanh **WSRCore 2.0 Add-on** ngay trên cửa sổ chat (chỉ đọc, không sửa file).

## Nội dung hiển thị (trong Alert)

- **Lệnh chính:**
  - `/br`: Thảo luận read-only (mặc định).
  - `/pl`: Lập kế hoạch tại `DOCS/Planning/` (Plan Guard: luôn dừng chờ duyệt).
  - `/diag`: Chẩn đoán nguyên nhân gốc trước khi sửa.
  - `/tdd`: Quy trình red-green-refactor có phê duyệt.
  - `/verify`: Kiểm chứng bằng chứng thực tế trước khi chốt xong.
  - `/audit`: Chạy `wsr_audit.py` kiểm tra cấu trúc và `# wsr-debt:`.
  - `/clean`: Dọn file tạm an toàn theo whitelist.
  - `/sync`: Đồng bộ cấu hình sang Antigravity và Codex IDE.
  - `/commit`: Commit và push thay đổi.
  - `/help` (hoặc `/wsr-help`): Xem hướng dẫn nhanh này.
- **Từ khóa duyệt (`APPROVED`):** `ok`, `làm đi`, `duyệt`, `ok duyệt`, `ok làm đi`, `được rồi làm đi`, `duyệt phương án`, `làm đi bạn`.
- **Quy tắc cốt lõi:** 4 khối Alert (`TIP`, `NOTE`, `WARNING`, `IMPORTANT`), dòng `[Context: ~X% | Trạng thái: ...]` ở cuối, YAGNI + `# wsr-debt:` (`ceiling`, `upgrade`).
