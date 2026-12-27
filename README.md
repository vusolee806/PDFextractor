# PDFextractor v0.1

Mỗi ảnh PNG hoặc JPG chỉ chứa một công thức in rõ, nền trắng, đủ lề, không kèm số thứ tự. Chưa hỗ trợ cả trang PDF.

Mở PowerShell tại thư mục dự án. Dùng môi trường base của Conda 64-bit. Chạy lần đầu khi có mạng

    .\setup_demo.cmd

Script tạo hoặc dùng lại môi trường Conda PDFextractor (Python 3.11), dùng Pandoc trong PATH hoặc cài pypandoc_binary, cài RapidLaTeXOCR và chạy sample.png. Nếu pip báo getaddrinfo failed, kiểm tra kết nối tới pypi.org rồi chạy lại. Nếu thiếu DLL ONNX, kiểm tra Microsoft Visual C++ Redistributable x64.

So sánh output/sample.tex với reference.tex (x bằng tổng a và b chia 2). Mở output/sample.docx trong Word và thử sửa mẫu số. Kiểm tra OMML chỉ xác nhận cấu trúc, không xác nhận OCR đúng.

## Ảnh riêng và sửa lỗi

    & "$(python -m conda info --base)\envs\PDFextractor\python.exe" -s main.py "D:\anh cong thuc\bai1.png"

Kết quả nằm trong output. Lần chạy lại cùng tên có thể ghi đè kết quả. Nếu cần sửa, sao chép output/bai1.tex thành corrected.tex, sửa LaTeX không kèm dấu đô la rồi chạy

    & "$(python -m conda info --base)\envs\PDFextractor\python.exe" -s main.py corrected.tex -o output/fixed.docx

Nếu Pandoc báo lỗi, xem lại cú pháp trong file .tex. File Word cũ có thể vẫn còn nếu lần chạy mới thất bại.

## Kiểm thử riêng bước xuất Word với Pandoc

    & "$(python -m conda info --base)\envs\PDFextractor\python.exe" -s main.py reference.tex
    & "$(python -m conda info --base)\envs\PDFextractor\python.exe" -s -m unittest -v

Mô hình và hướng dẫn gốc https://github.com/RapidAI/RapidLaTeXOCR
