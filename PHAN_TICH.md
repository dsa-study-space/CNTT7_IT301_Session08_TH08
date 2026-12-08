# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hai quầy | Chọn `1` (str) | `Quầy 1: <danh sách>` và `Quầy 2: <danh sách>` (dạng `101 -> 104 -> None`) | Quầy rỗng in `Quầy 1: None` hoặc `Quầy 2: None` |
| 2. Khách vào quầy | Chọn `2`, nhập quầy (`"1"` hoặc `"2"`, str) | `Khách số <số> vào quầy <k>.` | Nhập sai quầy (`"3"`, `"0"`, `"a"`, `""`): `Lỗi: Quầy phải là 1 hoặc 2`. Quầy rỗng vẫn nhận khách bình thường |
| 3. Đóng quầy 2, chuyển khách sang quầy 1 | Chọn `3`, nhập giải pháp (`"1"` hoặc `"2"`, str) | `Đã chuyển <k> khách sang quầy 1.` (quầy 2 thành `None`) | Quầy 2 rỗng: `Đã chuyển 0 khách sang quầy 1.`. Nhập sai giải pháp: `Lựa chọn không hợp lệ.` |
| 4. Phục vụ khách | Chọn `4`, nhập quầy (`"1"` hoặc `"2"`, str) | `Quầy <k> phục vụ khách số <số>.` | Nhập sai quầy: `Lỗi: Quầy phải là 1 hoặc 2`. Quầy trống: `Lỗi: Quầy <k> không có khách` |
| 5. Đo so sánh hai giải pháp | Chọn `5` (str) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` với `n = 500, 1000, 2000` | Không có |
| 6. Thoát | Chọn `6` (str) | `Co.opmart cảm ơn quý khách!` rồi kết thúc | Không có |
| Menu chính nhập sai | Chuỗi khác `"1"`..`"6"` | Không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo store = make_store() (quầy 1 và quầy 2 có sẵn khách mẫu, next_number = 111)
2. Lặp vô hạn:
   a. In menu chính (1-6)
   b. Đọc choice từ người dùng
   c. Nếu choice == "1": in to_text() của quầy 1 và quầy 2
   d. Nếu choice == "2": đọc số quầy -> gọi join(store, lane_text) -> in số vừa cấp (bắt ValueError in "Lỗi: ...")
   e. Nếu choice == "3": đọc lựa chọn giải pháp ("1" hoặc "2") -> gọi merge_v1 hoặc merge_v2 -> in số khách đã chuyển; sai thì báo "Lựa chọn không hợp lệ."
   f. Nếu choice == "4": đọc số quầy -> gọi serve(store, lane_text) -> in số khách được phục vụ (bắt ValueError in "Lỗi: ...")
   g. Nếu choice == "5": gọi benchmark((500, 1000, 2000)) -> in bảng kết quả
   h. Nếu choice == "6": in "Co.opmart cảm ơn quý khách!" -> thoát vòng lặp
   i. Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
```

## 3. Hai giải pháp

Gọi `n` là số khách ở quầy 1 (`a`), `m` là số khách ở quầy 2 (`b`).

### Giải pháp 1 (`merge_v1` — Chèn tuần tự từng node)

- **Ý tưởng:** Lấy lần lượt từng node đầu tiên của quầy 2 (`b.head`), tách ra khỏi `b`, rồi duyệt từ đầu quầy 1 (`a.head`) để tìm đúng vị trí tăng dần và chèn vào. Sau khi chuyển hết, đặt `b.tail = None`.
- **Sơ đồ con trỏ trên dữ liệu mẫu** (`a: 101 -> 104 -> 105 -> 109`, `b: 103 -> 106 -> 107 -> 108 -> 110`):
  - Tách `103` khỏi `b` (`b.head` thành `106`), duyệt `a` thấy `101 < 103 < 104` -> chèn `103` giữa `101` và `104`: `101 -> 103 -> 104 -> 105 -> 109`.
  - Tách `106` khỏi `b`, duyệt `a` từ `101` qua `103, 104, 105` -> chèn giữa `105` và `109`.
  - Tiếp tục với `107, 108` và cuối cùng `110` lớn hơn `109` -> nối sau `109` và cập nhật `a.tail = 110`.
- **Mã giả:**
  ```text
  moved = 0
  while b.head != None:
      node = b.head; b.head = b.head.next; node.next = None; moved += 1
      if a.head == None or node.value < a.head.value:
          node.next = a.head; a.head = node
          if a.tail == None: a.tail = node
      else:
          prev = a.head
          while prev.next != None and prev.next.value <= node.value:
              prev = prev.next
          node.next = prev.next; prev.next = node
          if node.next == None: a.tail = node
  b.tail = None
  return moved
  ```
- **Số node phải đi qua:** Mỗi node của `b` (có `m` node) có thể phải duyệt qua tối đa `n + m` node của `a`. Tổng số bước duyệt trong trường hợp xấu nhất là `O(m * (n + m))` (khi `n ≈ m` là `O(n²)`).

### Giải pháp 2 (`merge_v2` — Hai con trỏ gộp hai danh sách đã sắp xếp)

- **Ý tưởng:** Vì cả `a` và `b` đều đã tăng dần, dùng hai con trỏ `pa` (trên `a`) và `pb` (trên `b`) đi song song một lượt. Ở mỗi bước, chọn node có `value` nhỏ hơn nối vào `tail` của chuỗi kết quả, không tạo node mới. Khi một danh sách hết, nối thẳng phần còn lại của danh sách kia vào `tail` và cập nhật `a.head`, `a.tail`, `b.head = b.tail = None`.
- **Sơ đồ con trỏ trên dữ liệu mẫu** (`a: 101 -> 104 -> ...`, `b: 103 -> 106 -> ...`):
  - So sánh `pa=101` và `pb=103` -> chọn `101` làm `head`, `tail = 101`, `pa = 104`.
  - So sánh `pa=104` và `pb=103` -> `tail.next = 103`, `tail = 103`, `pb = 106`.
  - Lặp đến khi `pa` hết (`None`), nối thẳng phần còn lại của `b` (`110`) vào `tail` và cập nhật `a.tail = 110`.
- **Mã giả:**
  ```text
  if b.head == None: return 0
  if a.head == None:
      a.head, a.tail = b.head, b.tail
      b.head = b.tail = None
      đếm và trả về số node
  pa = a.head; pb = b.head; moved = 0
  chọn head (pa hoặc pb nhỏ hơn); nếu chọn pb thì moved += 1
  tail = head
  while pa != None and pb != None:
      nếu pa.value <= pb.value: tail.next = pa; tail = pa; pa = pa.next
      ngược lại: tail.next = pb; tail = pb; pb = pb.next; moved += 1
  nếu pa != None: tail.next = pa
  ngược lại:
      tail.next = pb
      duyệt hết pb để đếm moved và cập nhật a.tail = tail
  a.head = head; b.head = b.tail = None
  return moved
  ```
- **Số node phải đi qua:** Mỗi node của `a` và `b` chỉ được xét đúng 1 lần, tổng số node đi qua là `n + m`, độ phức tạp `O(n + m)`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | `O(m(n + m))` (với `n = m` là `O(n²)`), chậm nhanh chóng khi `n` lớn | `O(n + m)`, tuyến tính, rất nhanh |
| Bộ nhớ phụ | `O(1)` (chỉ dùng vài biến con trỏ) | `O(1)` (chỉ dùng vài biến con trỏ) |
| Độ dễ đọc | Dễ hiểu trực giác (lấy từng người chèn vào hàng) | Trung bình (cần theo dõi 2 con trỏ `pa`, `pb` và `head`/`tail`) |
| Dễ bảo trì | Dễ sửa logic chèn từng phần tử | Cần cẩn thận các nhánh biên (rỗng, nối đuôi) |
| Phù hợp ngày đông khách | Không phù hợp (hàng nghìn khách bị chậm rõ rệt) | Rất phù hợp (100.000 khách mỗi quầy chạy dưới 1 giây) |

Phiên bản Python, máy đo: Python 3.11.9 (64-bit, Windows).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500 | 41.55 | 0.18 |
| 1.000 | 197.25 | 0.33 |
| 2.000 | 812.20 | 2.14 |

**Lựa chọn và lý do:** Chọn **Giải pháp 2 (`merge_v2`)** vì cùng dùng `O(1)` bộ nhớ phụ và không tạo node mới, nhưng đạt độ phức tạp `O(n + m)` thay vì `O(n²)`, nhanh hơn hàng trăm lần khi `n = 2.000` và đáp ứng tốt yêu cầu tải lớn (100.000 khách mỗi quầy trong 1 giây).
