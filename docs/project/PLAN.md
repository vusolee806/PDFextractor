# PDFextractor · Kế hoạch v0.1

Mục tiêu dài hạn là chuyển PDF sang Word với công thức chỉnh sửa được và đúng ký hiệu. Mốc hiện tại chỉ xử lý ảnh một công thức. PDF nhiều trang, giao diện và fine-tuning để sau.

| ID | Công việc theo ưu tiên | Phụ thuộc | Tiêu chí đạt | Trạng thái | Bằng chứng |
|---|---|---|---|---|---|
| T001 | Xuất LaTeX thành OMML | — | Đúng cấu trúc phân số, căn, mũ, tích phân và từ chối lệnh lạ | DONE | R001 |
| T002 | Tái lập OCR trên Windows | — | Cài từ requirements.txt trong môi trường sạch, chạy sample.png, lưu phiên bản và cả hai đầu ra | BLOCKED | R003 |
| T003 | Kiểm tra độ đúng ký hiệu | T002 để chạy thật | Test phát hiện x khác X và kết quả OCR mẫu giữ đúng x cùng phân số | TODO | R002 |
| T004 | Kiểm tra chỉnh sửa trong Word | T001, T002 | Mở bản sao sample.docx, sửa mẫu số, lưu và mở lại thành công | TODO | — |
| T005 | Đề xuất bộ đánh giá mở rộng | T003 | Báo số đúng/tổng theo nhóm ký hiệu, phân số, chỉ số, tích phân trên bộ mẫu cố định | TODO | — |
| T006 | Chuẩn bị bản đầu cho GitHub | — | Chọn tệp nguồn và mẫu, loại đầu ra và cache, chạy kiểm thử | DONE | C002, R004 |

Bước tiếp theo đề xuất cho T002 là chạy setup_demo.cmd khi có mạng trong bản sao sạch, giữ nguyên output cũ để đối chiếu. Có thể viết trước test phân biệt x và X cho T003.
