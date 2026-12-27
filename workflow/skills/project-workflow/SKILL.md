---
name: project-workflow
description: Use for project setup, implementation planning, scope changes, experiment records, progress reviews and handoffs. Supports Vietnamese requests such as lập kế hoạch, cập nhật tiến độ, ghi kết quả and sửa plan.
---

# Quy trình dự án v1.0

## Bắt đầu
Đọc AGENTS.md, README, docs/project/PLAN.md và các mục liên quan trong RESULTS.md, CHANGES.md. Kiểm tra mã, thay đổi chưa lưu và môi trường trước khi tin nhật ký. Với câu hỏi chỉ cần giải thích, trả lời trực tiếp, không sửa file. Dùng ngôn ngữ của người dùng.

Nếu dự án mới, dùng tài liệu tương đương hiện có, nếu thiếu thì tạo trong docs/project theo mẫu bên dưới. Phân biệt yêu cầu đã xác nhận và đề xuất. Không sao chép mục tiêu, kết quả hay dữ liệu dự án khác.

## Cấu trúc
Giữ quy ước sẵn có. Dự án nhỏ giữ entry point ở gốc. Khi tách module, nhóm theo trách nhiệm trong src/, kiểm thử trong tests/, mẫu nhỏ có quyền sử dụng trong examples/, đầu ra tái tạo được trong output/. README ghi lệnh cài, chạy, kiểm thử. Không tạo thư mục rỗng, di chuyển hàng loạt hoặc đưa secrets, dữ liệu nhạy cảm, model, môi trường ảo vào Git.

## Lập và thay đổi kế hoạch
PLAN.md là trạng thái hiện tại. Ghi mục tiêu, ngoài phạm vi, ưu tiên và bảng ID | việc | phụ thuộc | tiêu chí đạt | trạng thái | bằng chứng. Kết thúc bằng bước tiếp theo có thể thực hiện ngay. ID T001 tăng dần, không tái sử dụng. Dùng TODO, DOING, BLOCKED, DONE, CANCELLED. Ưu tiên một việc DOING. BLOCKED ghi cách gỡ. DONE cần bằng chứng cho mọi tiêu chí.

Khi thêm việc, cấp ID mới. Khi sửa, giữ ID và rà lại phụ thuộc, thứ tự, kiểm thử bị ảnh hưởng. Khi bỏ, giữ dòng CANCELLED. Mở lại việc DONE nếu bằng chứng hết hiệu lực. Phân biệt đề xuất với lệnh thực hiện. Chỉ hỏi nếu thiếu quyết định ảnh hưởng đáng kể đến phạm vi hoặc hành động khó đảo ngược.
CHANGES.md ghi nối tiếp C001 | ngày | ID | trước → sau | lý do | ảnh hưởng. Ghi khi thay đổi phạm vi, tiêu chí, ưu tiên hoặc quyết định kỹ thuật quan trọng. Không ghi chuyển trạng thái thường ngày. Khôi phục kế hoạch bằng mục mới, không xoá lịch sử.

## Thực hiện và đo
Chọn việc sẵn sàng theo yêu cầu mới nhất. Sửa tối thiểu, giữ thay đổi của người dùng. Chạy kiểm thử liên quan và kiểm tra đầu ra thực. RESULTS.md ghi nối tiếp R001 | ngày | ID | phiên bản/môi trường | lệnh và đầu vào | kỳ vọng | quan sát | PASS/FAIL/BLOCKED | bằng chứng. Ghi rõ dữ liệu cũ hay chạy mới. So sánh cùng bộ mẫu và cùng thước đo, ghi tử số/mẫu số. Không suy ra chất lượng toàn hệ thống từ một kiểm thử thành phần. Không tạo kết quả giả khi thiếu phụ thuộc.

## Bàn giao
Cập nhật PLAN sau thay đổi thực tế, liên kết ID kết quả và quyết định. Không lặp nhật ký nếu không có bằng chứng mới. Kiểm tra ID, đường dẫn và tính nhất quán. Tóm tắt việc đã làm, kiểm thử, giới hạn và bước tiếp theo. Không tự mở rộng sang mốc tiếp theo ngoài yêu cầu.
