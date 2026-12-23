# Phân tích và thiết kế: Hợp nhất đơn Flash Sale Shopee

## 1. Input / Output

| Chức năng | Input | Output | Lỗi |
|---|---|---|---|
| Xem đơn | Chọn 1 | Danh sách A và B | Không |
| Chọn giải pháp | 1 hoặc 2 | Giải pháp đang dùng | Sai giải pháp |
| Hợp nhất | Chọn 3 | Danh sách và số so sánh | Không |
| Phân bổ | Số hàng trong kho | Số lượng mỗi đơn nhận | Số hàng không hợp lệ |
| Đo | Chọn 5 | Thời gian và số so sánh | Không |
| Thoát | Chọn 6 | Kết thúc | Không |

## 2. Luồng chương trình

- Khởi tạo hai máy chủ.
- Chọn giải pháp 2 làm mặc định.
- Hiển thị menu và nhận lựa chọn.
- Thực hiện chức năng tương ứng.
- Kiểm tra dữ liệu và xử lý lỗi.
- Lặp lại đến khi chọn thoát.

## 3. Hai giải pháp

### Giải pháp 1: Nối rồi Merge Sort

- Nối A và B, A đứng trước B.
- Chia danh sách thành hai nửa.
- Sắp xếp đệ quy từng nửa.
- Trộn hai nửa theo thời điểm.
- Nếu bằng nhau thì ưu tiên phần bên trái.

Mã giả:

MergeSort(ds):
    Nếu ds có tối đa 1 phần tử:
        Trả ds
    Chia ds thành hai nửa
    Sắp xếp nửa trái
    Sắp xếp nửa phải
    Trộn hai nửa
    Trả kết quả

### Giải pháp 2: Trộn hai danh sách đã xếp

- Dùng hai con trỏ i và j.
- So sánh thời điểm của hai đơn.
- Chọn đơn có thời điểm nhỏ hơn.
- Nếu bằng nhau thì chọn A.
- Thêm phần còn lại khi một danh sách hết.

Mã giả:

i = 0, j = 0
Trong khi i < len(A) và j < len(B):
    Nếu A[i].time <= B[j].time:
        Thêm A[i]
        i tăng 1
    Ngược lại:
        Thêm B[j]
        j tăng 1
Thêm các phần tử còn lại
Trả kết quả

### Kết quả hợp nhất 8 đơn

SP10001
SP10002
SP10004
SP10005
SP10003
SP10006
SP10007
SP10008

## 4. Số phép so sánh và tính ổn định

Dữ liệu mẫu:
- Giải pháp 1: 15 phép so sánh.
- Giải pháp 2: 7 phép so sánh.

Giải pháp 1 có độ phức tạp O(n log n).
Giải pháp 2 có độ phức tạp O(n).

Giải pháp 1 giữ đúng thứ tự vì nối A trước B và
Merge Sort ổn định khi chọn phần tử bên trái
trong trường hợp hai thời điểm bằng nhau.

## 5. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n log n) | O(n) |
| Bộ nhớ | O(n) | O(n) |
| Dễ đọc | Trung bình | Dễ |
| Bảo trì | Phức tạp hơn | Đơn giản |
| Phù hợp | Dữ liệu chưa xếp | Dữ liệu đã xếp |

Số đo thực tế:
Chạy chức năng 5 để ghi kết quả trên máy.

Phiên bản Python, máy đo:
Điền theo máy đang sử dụng.

## 6. Lựa chọn

Chọn giải pháp 2 vì hai máy chủ đã có dữ liệu
được sắp xếp. Giải pháp này ít phép so sánh hơn
và có thời gian thực hiện O(n).

Giải pháp 1 vẫn cần thiết khi dữ liệu đầu vào
chưa được sắp xếp.