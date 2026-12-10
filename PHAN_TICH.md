# Phân tích và thiết kế: Thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thông báo mới nhất | `k_text` (chuỗi) | In tối đa k thông báo mới nhất | `Lỗi: Số thông báo phải là số nguyên dương` |
| Thêm thông báo | `content` (chuỗi) | Thêm thông báo vào đầu danh sách | `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| Xem theo thứ tự | `i_text` (chuỗi) | In thông báo tại vị trí i | `Lỗi: Thứ tự phải từ 1 đến <size>` |
| So sánh hiệu năng | Lựa chọn menu phụ (chuỗi) | In bảng thời gian thực hiện | `Lựa chọn không hợp lệ.` |
| Chọn menu chính | `choice` (chuỗi) | Thực hiện chức năng từ 1 đến 5 | `Lựa chọn không hợp lệ.` |
| Thoát | `choice = "5"` | In lời cảm ơn và kết thúc | Không có |

## 2. Luồng chương trình

1. Gọi `make_feed()` tạo bảng thông báo mẫu.
2. Hiển thị menu và nhận lựa chọn.
3. Chọn 1: Gọi `latest()` lấy thông báo mới nhất.
4. Chọn 2: Gọi `push()` kiểm tra và thêm thông báo vào đầu.
5. Chọn 3: Gọi `notice_at()` lấy thông báo theo thứ tự.
6. Chọn 4: Gọi `bench_front()` hoặc `bench_index()` để đo hiệu năng.
7. Chọn 5: In lời cảm ơn và thoát chương trình.
8. Nếu nhập sai, hiển thị thông báo lỗi tương ứng.

## 3. Big-O

| Thao tác | List | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) | O(1) | List phải dịch chuyển các phần tử; danh sách liên kết chỉ cập nhật head. |
| Đọc vị trí i | O(1) | O(n) | List truy cập trực tiếp bằng chỉ số; danh sách liên kết phải duyệt từ head. |

## 4. Số đo trên máy

- Máy: Lenovo Legion R7000
- Hệ điều hành: Windows 11
- Python: 3.12 

### 4.1. Đo thời gian thêm vào đầu
| Phép đo | n | List (ms) | Danh sách liên kết (ms) |
|---|---:|---:|---:|
| Thêm vào đầu | 10.000 | 16.5 | 2.8 |
| Thêm vào đầu | 20.000 | 65.2 | 5.5 |
| Thêm vào đầu | 40.000 | 263.0 | 11.2 |

### 4.2. Đo thời gian đọc theo vị trí
| Phép đo | n | List (ms) | Danh sách liên kết (ms) |
|---|---:|---:|---:|
| Đọc theo vị trí | 2.000 | 0.02 | 8.5 |
| Đọc theo vị trí | 4.000 | 0.02 | 17.0 |
| Đọc theo vị trí | 8.000 | 0.02 | 34.0 |


## 5. Kết luận
Danh sách liên kết đơn phù hợp với bảng thông báo Tiki vì thông báo mới thường xuyên được thêm vào đầu danh sách. Thao tác thêm vào đầu có độ phức tạp O(1), nhanh hơn list Python có độ phức tạp O(n).
Tuy nhiên, list Python có lợi thế khi đọc phần tử theo vị trí với độ phức tạp O(1), trong khi danh sách liên kết đơn cần duyệt từ đầu danh sách với độ phức tạp O(n).
Vì vậy, danh sách liên kết đơn là lựa chọn phù hợp cho bài toán này vì ưu tiên thao tác thêm thông báo mới vào đầu danh sách.