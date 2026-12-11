# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1          |Không                |Mỗi thuốc một dòng, rồi Đang lưu <size>/<capacity> ô, đã chép <copies> lần | |
|2          |string               |Nhập mã, tên, số hộp; mã đã có thì cộng số hộp (Đã cộng thêm <mã>: còn <n> hộp.), mã mới thì thêm vào cuối (Đã thêm mới ...) |Lỗi: Mã thuốc phải có dạng LC và 3 chữ số Lỗi: Số hộp phải là số nguyên dương Lỗi: Tên thuốc không được để trống |
| 3         |string               |Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã) hoặc Không có thuốc này (so sánh <k> mã) |Vẫn in số lần so sánh <k> của lượt tra cứu hiện tại; quầy không đổi |
| 4         |string               |Đã bán <mã>: còn <n> hộp. |Lỗi: Không có thuốc <MÃ><br>Lỗi: Số hộp phải là số nguyên dương<br>Lỗi: Không đủ hàng: còn <n> hộp|
| 5         |không                |Thoát vòng lặp menu | |

## 2. Luồng chương trình
- vào vòng lặp hiện menu
- chọn chức năng mong muốn
    + 1: chạy show_shelf
    + 2: chạy  receive
    + 3: chạy find   
    + 4: chạy sell
    + 5: thoát khỏi vòng lặp
    + trường hợp khác: in lỗi, hiện lựa chọn nhập lại
## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc:
- Khi thêm n phần tử từ mảng rỗng với capacity khởi tạo là 1 và nhân đôi mỗi khi đầy, các lần cấp phát lại xảy ra ở các kích thước lũy thừa của 2 (từ 1 đến 2^floor(log2(n - 1)) với n >= 2).
- Tổng số lần chép tối đa xấp xỉ tổng các lũy thừa 2^k (với k chạy từ 0 đến floor(log2(n - 1))), luôn nhỏ hơn 2n, tức là khoảng O(n) (cụ thể, sau đúng 9 lần thêm ở bẫy 2, tổng số lần chép là 1 + 2 + 4 + 8 = 15).
- Chi phí chép nặng chỉ xuất hiện thưa thớt theo cấp số nhân (mỗi lần gấp đôi sức chứa thì có thêm một nửa số ô trống để thêm tiếp mà không cần chép). Chia đều tổng chi phí chép cho n lần thêm, mỗi thao tác append chỉ tốn trung bình O(1) thời gian khấu hao (amortized O(1))
## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
| append (không đổi vùng) | O(1) | Gán trực tiếp vào chỉ số self._data[self._size] và tăng self._size. |
| append (có đổi vùng) | O(n) (trường hợp xấu nhất cho 1 lần gọi); O(1) khấu hao | Tạo mảng mới kích thước gấp đôi và chép toàn bộ n phần tử hiện có sang vùng mới. |
| find | O(n) | Tìm kiếm tuyến tính từ đầu đến self._size - 1, xấu nhất so sánh đủ n thuốc. |
| items | O(n) | Duyệt qua n phần tử đang dùng (0 đến self._size - 1) để tạo danh sách kết quả mới. |