# Lab 02 – Mã hóa với Python

Nguồn: giáo trình HUTECH, mục 2.5 và 2.6; mã nguồn lab-02 trong HUTECH_TH.BMTT.NC-main.zip.

## Chạy trong VS Code
Mở terminal tại lab_02, chạy:
```
python -m pip install -r requirements.txt
python api.py
```
API: http://127.0.0.1:5000/api/<cipher>/encrypt hoặc /decrypt (POST JSON). Cipher: caesar, vigenere, railfence, playfair, transposition. Ví dụ Caesar encrypt: {"plain_text":"HELLO","key":3}; decrypt: {"cipher_text":"KHOOR","key":3}. Playfair creatematrix: POST /api/playfair/creatematrix với {"key":"MONARCHY"}.

Giao diện web: mở terminal khác tại lab_02, chạy `python app.py`, truy cập http://127.0.0.1:5050.

Dùng khóa chữ cái A-Z không rỗng cho Vigenere/Playfair, khóa nguyên >=2 cho Rail Fence, khóa nguyên dương cho Transposition. Playfair dùng văn bản A-Z không dấu, không khoảng trắng, và có quy tắc bỏ X của mã tham khảo nên không bảo đảm khôi phục mọi chuỗi.

Thay đổi so với ZIP tham khảo: chuẩn hóa tên thư mục và requirements.txt; sửa import jsonify, escape HTML đầu ra, bind localhost, sửa giải mã Transposition và loại trùng khóa Playfair. Giữ nguyên các thuật toán còn lại. Đã kiểm tra cú pháp và kiểm thử mẫu 5 thuật toán; chưa chạy Flask do môi trường thiếu thư viện.
