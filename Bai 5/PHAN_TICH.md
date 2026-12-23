# Phân tích và thiết kế: Bộ lọc sắp xếp Tiki

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Xem sản phẩm | Chọn 1 | Danh sách gốc | Không |
| Sắp xếp | Chuỗi tiêu chí | Danh sách đã sắp xếp | Sai, lặp, mâu thuẫn, rỗng |
| Đăng bán | Tên, giá, đánh giá, đã bán | Mã sản phẩm mới | Dữ liệu không hợp lệ |
| Thoát | Chọn 4 | Kết thúc | Không |

## 2. Luồng chương trình

- Khởi tạo danh sách sản phẩm.
- Hiển thị menu.
- Nhận lựa chọn.
- Kiểm tra dữ liệu nhập.
- Thực hiện chức năng tương ứng.
- Nếu có lỗi thì hiển thị thông báo.
- Quay lại menu cho đến khi chọn thoát.

## 3. Xếp nhiều lượt và tính ổn định

Hàm sorted() có tính ổn định, nghĩa là các phần tử có
khóa bằng nhau sẽ giữ nguyên thứ tự tương đối.

Do đó phải sắp xếp từ tiêu chí phụ nhất đến tiêu chí
chính để đảm bảo đúng thứ tự ưu tiên.

Ví dụ: giá tăng, đánh giá giảm.

Danh sách ban đầu:
TK01, TK02, TK03, TK04, TK05, TK06.

Lượt 1: Đánh giá giảm.
TK01, TK02, TK05, TK04, TK03, TK06.

Lượt 2: Giá tăng.
TK03, TK06, TK02, TK04, TK01, TK05.

TK03 và TK06 bằng giá và đánh giá nên giữ thứ tự đăng bán.

## 4. So với khóa tuple và Big-O

Có thể dùng một khóa tuple khi xác định được các trường
và chiều sắp xếp của từng tiêu chí.

Tuy nhiên, sắp xếp nhiều lượt giúp xử lý linh hoạt
các tổ hợp tiêu chí tăng, giảm do khách hàng nhập.

Với n sản phẩm và c tiêu chí:

- Thời gian xấu nhất: O(c * n log n).
- Bộ nhớ phụ: O(n).
- Danh sách gốc không bị thay đổi.

## 5. Lưu đồ đọc chuỗi tiêu chí

Bắt đầu
  |
Tách chuỗi bằng dấu phẩy
  |
Chuẩn hóa chữ thường và khoảng trắng
  |
Bỏ qua phần rỗng
  |
Tiêu chí hợp lệ?
  |-- Không: Báo tiêu chí không hợp lệ
  |
Đã xuất hiện?
  |-- Có: Báo tiêu chí bị lặp
  |
Mâu thuẫn trường?
  |-- Có: Báo tiêu chí mâu thuẫn
  |
Thêm vào danh sách tiêu chí
  |
Còn tiêu chí? Có: Tiếp tục
  |
Danh sách rỗng?
  |-- Có: Báo cần ít nhất một tiêu chí
  |
Trả danh sách tiêu chí
  |
Kết thúc