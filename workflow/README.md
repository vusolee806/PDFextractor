# Sử dụng quy trình Codex

Trong PDFextractor, AGENTS.md trỏ trực tiếp đến bản gốc trong workflow/skills. Không cần cài thêm. Xem docs/project/PLAN.md trước, tra R trong RESULTS.md và C trong CHANGES.md.

## Ví dụ yêu cầu
- Chỉ đọc kế hoạch, cho tôi biết việc nào đang bị chặn và bằng chứng.
- Thêm kiểm thử chữ Hy Lạp trước T005, giữ nguyên các ID cũ. Chỉ cập nhật kế hoạch.
- Thực hiện T002, chạy thử, ghi cả lỗi và cập nhật trạng thái. Dừng ở T002.
- So sánh kết quả mới với R002 trên cùng ảnh, kiểm tra cả chữ hoa và chữ thường.
- Đảo ngược thay đổi kế hoạch C002 nếu tồn tại, giữ lại lịch sử.

## Dùng chung trên cùng máy

Từ thư mục PDFextractor, thay đường dẫn bằng thư mục dự án có thật. Lệnh đầu xem trước, lệnh sau ghi bản sao.

    python workflow/sync.py "D:\Projects\Other"
    python workflow/sync.py "D:\Projects\Other" --apply

Mở lại dự án đích trong Codex và yêu cầu “Dùng $project-workflow để đọc dự án, lập kế hoạch ban đầu và tạo nhật ký riêng. Chưa sửa code.” Để áp dụng mặc định, thêm dòng sau vào AGENTS.md ở gốc dự án đích, giữ các chỉ dẫn riêng.

> Khi lập kế hoạch, sửa mã hay đánh giá kết quả, đọc và áp dụng .agents/skills/project-workflow/SKILL.md.

Sửa quy trình chung ở workflow/skills/project-workflow trong PDFextractor, tăng phiên bản rồi chạy lại hai lệnh cho từng đích. Đồng bộ một chiều, thủ công. Nếu có xung đột, so sánh và hợp nhất trước. Đặt ngoại lệ riêng trong AGENTS.md của dự án đích. Script chỉ sao chép SKILL.md và agents/openai.yaml, lưu dấu kiểm tra trong .workflow-sync.json. Không gửi dữ liệu lên mạng.
