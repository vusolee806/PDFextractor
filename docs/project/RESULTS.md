# Kết quả

## R001 · 2026-12-27 · T001 · PASS
Windows, Python trên PATH, chạy mới python -m unittest -v. test_main.py có 1 test đạt, bao gồm bốn dạng OMML và một lệnh không hỗ trợ. Chưa xác minh bằng Microsoft Word.

## R002 · 2026-12-27 · T003 · FAIL
Đối chiếu tệp có sẵn bằng Get-Content output/sample.tex,reference.tex. Mong đợi x=\frac{a+b}{2}, thực tế X={\frac{a+b}{2}}. Sai hoa/thường ở 1/1 mẫu đã xem. Chưa biết phiên bản model tạo tệp. Không suy rộng thành độ chính xác OCR.

## R003 · 2026-12-27 · T002 · BLOCKED
Windows, python -m pip show rapid-latex-ocr không tìm thấy gói trong Python hiện tại. Không có .venv ở gốc. Chưa chạy lại OCR. Các tệp output có sẵn không chứng minh có thể tái lập môi trường.

## R004 · 2026-12-27 · T006 · PASS
Trước khi đẩy lên GitHub, git status --ignored -s cho thấy 16 tệp được chọn, output/ và __pycache__/ bị bỏ qua. Windows, Conda PDFextractor, python -s -m unittest -v đạt 1/1. Đối chiếu tệp có sẵn vẫn thấy sai hoa/thường như R002.
