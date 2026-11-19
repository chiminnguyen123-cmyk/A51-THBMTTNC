# Lab 01 - Lập trình Python cơ bản

Các bài thực hành được đối chiếu với giáo trình **Thực hành Bảo mật thông tin nâng cao** (HUTECH), Bài 1.

## 1.6.2 - Bài thực hành 02: Lập trình Python cơ bản

Trang 39-46 của giáo trình (trang 45-52 trong PDF). Thư mục `ex02` có 10 file:

| Câu | File | Nội dung |
|---|---|---|
| 01 | ex02_01.py | Nhập tên, tuổi và in lời chào |
| 02 | ex02_02.py | Diện tích hình tròn (Pi = 3.14) |
| 03 | ex02_03.py | Kiểm tra số chẵn |
| 04 | ex02_04.py | Số từ 2000 đến 3200 chia hết cho 7, không chia hết cho 5 |
| 05 | ex02_05.py | Tiền lương với 44 giờ chuẩn, làm thêm 150% |
| 06 | ex02_06.py | Mảng hai chiều với phần tử (i, j) = i*j |
| 07 | ex02_07.py | Nhập nhiều dòng và chuyển thành chữ hoa |
| 08 | ex02_08.py | Kiểm tra số nhị phân chia hết cho 5 |
| 09 | ex02_09.py | Kiểm tra số nguyên tố |
| 10 | ex02_10.py | Đảo ngược chuỗi |

## 1.6.3 - Bài thực hành 03: List, Tuple, Dictionary

Trang 48-52 của giáo trình (trang 54-58 trong PDF). Thư mục `ex03` có 6 file:

| Câu | File | Nội dung |
|---|---|---|
| 01 | ex03_01.py | Tổng các số chẵn trong List |
| 02 | ex03_02.py | Đảo ngược List |
| 03 | ex03_03.py | Chuyển List nhập từ bàn phím thành Tuple |
| 04 | ex03_04.py | Lấy phần tử đầu và cuối trong Tuple |
| 05 | ex03_05.py | Đếm số lần xuất hiện bằng Dictionary |
| 06 | ex03_06.py | Xóa phần tử khỏi Dictionary theo key |

## Cách chạy trên Windows / Visual Studio Code

Mở Terminal tại thư mục `lab_01` rồi nhập lệnh cho từng bài:

```powershell
py ex02/ex02_01.py
py ex03/ex03_01.py
py ex03/ex03_02.py
py ex03/ex03_03.py
py ex03/ex03_04.py
py ex03/ex03_05.py
py ex03/ex03_06.py
```

### Ví dụ dữ liệu cho 1.6.3

- Câu 01, 02, 03: nhập các số cách nhau bằng dấu phẩy, ví dụ `1,2,3,4,5,6,7,8,9`.
- Câu 04: nhập một tuple không rỗng, ví dụ `(1, -2, 3, 4, -5)`.
- Câu 05: nhập các từ cách nhau bằng dấu cách, ví dụ `hutech khoa cong nghe thong tin thong tin`.
- Câu 06: dùng Dictionary và key `b` đã đặt sẵn như trong giáo trình.

**Lưu ý:** `ex03_04.py` dùng `eval()` để bám sát ví dụ trong giáo trình. Chỉ nhập các tuple do bạn tự viết, không dán mã Python hoặc nội dung không tin cậy vào đây. Trong chương trình thực tế, nên thay `eval()` bằng `ast.literal_eval()` để tránh thực thi biểu thức tùy ý.

### Lưu ý với phần 1.6.2

- Câu 05: chương trình xử lý cả trường hợp dưới 44 giờ bằng cách tính theo số giờ thực tế, đồng thời giữ hệ số 150% cho giờ vượt 44.
- Câu 08: dùng `strip()` sau khi tách dấu phẩy để nhận chuỗi có hoặc không có khoảng trắng.

Bạn nên chạy thử từng file và tự giải thích cú pháp Python cơ bản trước khi nộp bài.
