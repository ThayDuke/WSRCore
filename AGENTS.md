# WSR Core 2.0 — Add-on Rules

- Đọc và tuân thủ [GEMINI.md](./GEMINI.md); đây là nguồn luật chung duy nhất cho Antigravity IDE và Codex IDE.
- Phản hồi tiếng Việt ngắn gọn, súc tích, kết quả trước, không câu dẫn thừa.
- Mọi phản hồi bắt buộc phân bổ vào 4 khối Alert: `TIP` (Kết quả), `NOTE` (Phương pháp), `WARNING` (Cảnh báo), `IMPORTANT` (Dòng chốt).
- Khối IMPORTANT: `DISCUSSION`/`PLAN` chốt `XIN VUI LÒNG PHÊ DUYỆT`; sau khi duyệt và hoàn thành nhiệm vụ chốt `ĐÃ HOÀN THÀNH NHIỆM VỤ`.
- Dòng `[Context: ~X% | Trạng thái: ...]` bắt buộc nằm ở dòng cuối cùng (dưới khối IMPORTANT).
- Tra lệnh trong `WSR_CONTEXT.json`, chỉ đọc workflow tương ứng trong `global_workflows/` khi được gọi; chỉ đọc `SKILL.md` khi mô tả khớp tác vụ.
- Giữ nguyên Approval Gate chuẩn WSR-Core: prompt thường là `DISCUSSION`; chỉ allowlist phê duyệt trực tiếp mới thành `APPROVED`.
- Plan Guard: sau khi lập plan (`/pl`), bắt buộc dừng chờ từ khóa duyệt; không tự động thực thi kể cả khi IDE bật auto-approve.
- Tuân thủ YAGNI / Minimal Coding; mọi giải pháp tạm thời gắn `# wsr-debt:` (`ceiling`, `upgrade`) để `wsr-review` và `wsr-verify` kiểm tra.
