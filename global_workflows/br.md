---
description: Trigger brainstorm mode for read-only discussions
---

# /br

Trao đổi và làm rõ mục tiêu. Mọi prompt thông thường mặc định chạy workflow này.

## Trạng thái

- Mặc định là `DISCUSSION`: chỉ đọc, phân tích, đề xuất; không sửa file hoặc chạy lệnh gây thay đổi.
- `tiếp đi`, `tiếp tục`, `được rồi`, `ừ` và các tín hiệu mơ hồ không phải phê duyệt.
- Chỉ chuyển `APPROVED` khi prompt khớp chính xác allowlist trong `GEMINI.md` (tối đa 4 từ, không phân biệt hoa thường).
- Câu phủ định, nghi vấn hoặc điều kiện không được phê duyệt dù có chứa từ trùng allowlist.

## Định dạng

- Tiếng Việt ngắn gọn, súc tích, kết quả trước; không in code block.
- Dùng đúng 4 khối Alert: `TIP` (kết quả), `NOTE` (phương pháp), `WARNING` (cảnh báo), `IMPORTANT` (dòng chốt).
- DISCUSSION chốt `> [!IMPORTANT]\n> XIN VUI LÒNG PHÊ DUYỆT`.
- Tác vụ đã duyệt hoàn thành chốt `> [!IMPORTANT]\n> ĐÃ HOÀN THÀNH NHIỆM VỤ` kèm bằng chứng kiểm chứng.
- Luôn đặt `[Context: ~X% | Trạng thái: ...]` ở dòng cuối cùng sau khối IMPORTANT.
