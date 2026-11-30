---
description: Trigger planning workflow with Plan Guard
---

# /pl

Tạo hoặc cập nhật kế hoạch tại `DOCS/Planning/planning_<task>.md`.

## Plan Guard & Trạng thái

- Lần gọi đầu là `PLAN_DRAFT`: ghi mục tiêu, phạm vi, rủi ro, bước thực hiện, gate và tiêu chí hoàn tất.
- **Plan Guard:** Sau khi lập xong plan, Agent bắt buộc dừng chờ từ khóa duyệt bằng text; không tự động thực thi kể cả khi IDE bật auto-approve.
- Nếu dùng `implementation_plan.md`, bắt buộc ép `RequestFeedback: false`.
- Prompt tiếp theo chưa được duyệt là `PLAN_CONTINUATION`: cập nhật đúng file plan hiện tại, giữ lịch sử quyết định và tăng YAML `version` từ `vN` lên `vN+1` (không tạo file trùng tên).
- Chỉ tín hiệu allowlist chính xác trong `GEMINI.md` (tối đa 4 từ, không phân biệt hoa thường) mới chuyển `APPROVED`.
- Câu phủ định, nghi vấn, điều kiện hoặc phê duyệt mơ hồ không được thực thi.

## Định dạng

- Dùng tiếng Việt ngắn gọn, súc tích; không in code block; dùng đúng 4 khối Alert của `GEMINI.md`.
- Trước khi lập plan, ước lượng context hiện tại; nếu dự kiến từ 60%, cảnh báo sớm và gợi ý chia nhỏ.
- PLAN chốt `> [!IMPORTANT]\n> XIN VUI LÒNG PHÊ DUYỆT`.
- Luôn đặt `[Context: ~X% | Trạng thái: ...]` ở dòng cuối cùng sau khối IMPORTANT.
