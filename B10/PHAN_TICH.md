# Phân tích và thiết kế: hàng chờ đơn ở bếp trung tâm

## 1. Input / Output

| Thao tác | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| KitchenQueue(capacity) | capacity: số nguyên dương (kiểu int) | Đối tượng hàng chờ rỗng có đúng capacity ô | 0, -3, 2.5, "3": ValueError("Sức chứa phải là số nguyên dương"); capacity = 1 vẫn hoạt động |
| enqueue(code) | Mã đơn (bất kỳ) | True, đơn vào cuối hàng | Hàng đầy: False, hàng giữ nguyên |
| dequeue() | Không có | Đơn đứng đầu, đã bị xóa khỏi hàng | Hàng rỗng: None |
| peek(), size(), is_full(), to_list() | Không có | Đơn đầu hàng (không xóa); số đơn; True nếu đủ capacity đơn; list từ đầu hàng tới cuối hàng | peek() rỗng: None; to_list() rỗng: [] |

## 2. Thông tin cần lưu thêm; vùng lưu trữ qua từng bước của bẫy 2

Ngoài _data (cố định capacity ô) cần lưu thêm hai số: _head (chỉ số ô của đơn đứng đầu) và _size (số đơn đang chờ). Chỉ số ô cuối suy ra được từ hai số này; lưu _size giúp phân biệt hàng đầy với hàng rỗng (khi đó _head và ô ghi tiếp theo đều trùng nhau).

Bẫy 2 (vòng quanh): capacity = 3, vào A, B, C; lấy ra hai đơn; vào D, E.

| Bước | _data | Đầu hàng | Số đơn |
|---|---|---|---|
| Khởi tạo | [None, None, None] | ô 0 | 0 |
| enqueue A, B, C | [A, B, C] | ô 0 (A) | 3 |
| dequeue → A | [None, B, C] | ô 1 (B) | 2 |
| dequeue → B | [None, None, C] | ô 2 (C) | 1 |
| enqueue D (ô ghi = (2+1) % 3 = 0) | [D, None, C] | ô 2 (C) | 2 |
| enqueue E (ô ghi = (2+2) % 3 = 1) | [D, E, C] | ô 2 (C) | 3 |

to_list() đọc từ ô 2 rồi quay vòng: [C, D, E]; hàng đã đầy. Mảng không bao giờ được thêm bớt ô, chỉ ghi đè ô trống.

## 3. Công thức ô ghi và ô đầu hàng

- Ô ghi khi enqueue: (_head + _size) % capacity.
- Ô đầu hàng: _head; sau dequeue: _head = (_head + 1) % capacity.
- Phép % đưa chỉ số về ô 0 khi vượt ô cuối, nên các ô trống phía trước được dùng lại thay vì dịch phần tử.
- Sau dequeue ô cũ được gán lại None để không giữ tham chiếu thừa tới đơn đã nấu.

## 4. So với list và pop(0)

list.pop(0) lấy phần tử đầu rồi dịch toàn bộ n-1 phần tử còn lại sang trái, nên mỗi lần lấy tốn O(n). Hàng vòng chỉ đổi _head và _size, tốn O(1). Số đo trên máy mình (Python 3.13), thêm n đơn rồi lấy hết:

| n | list + pop(0) (ms) | Hàng vòng (ms) |
|---|---|---|
| 20.000 | 27,2 | 7,2 |
| 40.000 | 114,9 (x4,2) | 10,3 (x1,4) |
| 80.000 | 493,4 (x4,3) | 24,9 (x2,4) |

list + pop(0) gấp khoảng 4 lần khi n gấp đôi (O(n²) cho cả n lần lấy); hàng vòng tăng gần tuyến tính (O(n)). Đổi lại, hàng vòng có sức chứa cố định và enqueue phải báo False khi đầy

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| KitchenQueue(5); vào A, B, C; lấy 2 lần | ["A", "B"], còn 1 đơn, đầu hàng C | Đúng |
| KitchenQueue(2); vào A, B, C | Ba lần trả True, True, False; đầy; to_list() == ["A", "B"] | Đúng |
| Hàng rỗng: dequeue(), peek() | None, None | Đúng |
| KitchenQueue(3): A, B, C, lấy 2, vào D, E | to_list() == ["C", "D", "E"], đầy | Đúng |
| KitchenQueue(1) lặp 5 lần: vào k, vào 99, lấy | True, False, k | Đúng |
| Sức chứa 0, -3, 2.5, "3" | ValueError("Sức chứa phải là số nguyên dương") | Đúng |
| Vào A rồi lấy A | Mọi ô của _data là None | Đúng |
| 200.000 lần vào, giữ tối đa 40 đơn | to_list() == list(range(199960, 200000)) trong dưới 1 giây | Đúng (8/8 test đạt) |

## 6. Độ phức tạp

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| KitchenQueue(capacity) | O(capacity) (tạo mảng) | O(capacity) (vùng lưu trữ) |
| enqueue | O(1) | O(1) |
| dequeue | O(1) | O(1) |
| peek, size, is_full | O(1) | O(1) |
| to_list | O(size) | O(size) (list kết quả) |