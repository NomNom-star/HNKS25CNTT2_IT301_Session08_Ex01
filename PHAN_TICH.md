# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / dữ liệu sai |
|---|---|---|---|
| 1. Xem hàng chờ | Không có | In chuỗi liên kết và `Đang chờ: <n> khách` | Hàng rỗng: `None` và `Đang chờ: 0 khách` |
| 2. Lấy số | Không có | Cấp số tiếp theo, thêm vào `tail`; in số vừa cấp và số khách phía trước | Sau khi hàng rỗng vẫn cấp số mới theo `issued`, không dùng lại số cũ |
| 3. Gọi khách tiếp theo | Không có | Lấy `head`, in `Mời khách số <số> đến quầy.` | Hàng rỗng: `Không còn khách trong hàng chờ.`; `remove_first` phát sinh `IndexError` với nội dung đã quy định, CLI bắt lỗi |
| 4. Tra vị trí | Số thứ tự | Chuẩn hóa chữ hoa/khoảng trắng; vị trí đếm từ 1 và số khách phía trước | Sai dạng: `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số`; không có trong hàng: `Lỗi: Không có số <số> trong hàng chờ` |
| 5. Khách bỏ về | Số thứ tự | Xóa node tương ứng, in `Khách số <số> đã rời hàng chờ.` | Sai dạng hoặc không có số: in `Lỗi: ...`; xóa `tail` phải cập nhật `tail` về node trước |
| 6. Thoát | Lựa chọn `6` | In `Bưu cục đóng cửa. Hẹn gặp lại!` và kết thúc | Lựa chọn ngoài 1–6 hoặc không phải số: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Hàm nghiệp vụ trong `hang_cho.py` chỉ xử lý dữ liệu và trả kết quả / phát sinh ngoại lệ; không gọi `input()` hoặc `print()`. Phần nhập và hiển thị được đặt trong `main.py`.

## 2. Luồng chương trình

1. Tạo hàng chờ mẫu bằng `make_line()`. Hàm này cấp lần lượt `VP001` đến `VP004`; `issued = 4`.
2. Hiển thị menu, nhận lựa chọn.
3. Nếu chọn 1: gọi `to_text()` và `count()` để hiển thị hàng chờ.
4. Nếu chọn 2: tăng `issued`, tạo mã mới, thêm node ở cuối bằng `add_last()`.
5. Nếu chọn 3: gọi `call_next()`, tức `remove_first()`. Nếu hàng rỗng, bắt `IndexError` và in thông báo hàng chờ trống.
6. Nếu chọn 4: chuẩn hóa mã bằng `normalize()`, tìm bằng `find()`, đổi vị trí từ chỉ số 0 sang vị trí từ 1.
7. Nếu chọn 5: chuẩn hóa mã, gọi `remove()` để xóa đúng node; nếu không tìm thấy thì báo `ValueError`.
8. Nếu chọn 6: in lời chào và kết thúc. Lựa chọn khác in thông báo không hợp lệ rồi quay lại menu.

## 3. Sơ đồ head, tail sau các thao tác

Ký hiệu `head` trỏ khách được gọi tiếp theo; `tail` trỏ khách mới nhất. Mũi tên biểu diễn liên kết `next`.

### Ban đầu: VP001 đến VP004

```text
head
 |
 v
[VP001] -> [VP002] -> [VP003] -> [VP004] -> None
                                      ^
                                      |
                                     tail
```

### Sau khi gọi khách VP001

`remove_first()` chuyển `head` sang node kế tiếp. `tail` không đổi.

```text
head
 |
 v
[VP002] -> [VP003] -> [VP004] -> None
                         ^
                         |
                        tail
```

### Sau khi lấy số VP005

`add_last()` nối node mới sau `tail`, rồi cập nhật `tail`.

```text
head
 |
 v
[VP002] -> [VP003] -> [VP004] -> [VP005] -> None
                                      ^
                                      |
                                     tail
```

### Khách cuối VP005 bỏ về

`remove("VP005")` tìm node đứng trước là `VP004`, nối node này với `None`, rồi cập nhật `tail = VP004`.

```text
head
 |
 v
[VP002] -> [VP003] -> [VP004] -> None
                         ^
                         |
                        tail
```

### Gọi hết khách

Khi `remove_first()` lấy node cuối, `head` trở thành `None`; vì vậy phải gán `tail = None`.

```text
head = None
tail = None
```

## 4. Trường hợp biên của remove_first và remove

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `remove_first` | Rỗng | `head = None`, `tail = None` | Phát sinh `IndexError("danh sách rỗng, không có phần tử để lấy")`; không đổi trạng thái |
| `remove_first` | Một node | `head = tail = A` | Trả `A`; `head = tail = None` |
| `remove_first` | Nhiều node | `A -> B -> C` | Trả `A`; `head = B`, `tail = C` |
| `remove` | Rỗng | Không có node | Trả `False`; không đổi trạng thái |
| `remove` | Một node, tìm thấy | `head = tail = A` | Trả `True`; `head = tail = None` |
| `remove` | Trúng `head` | `A -> B -> C` | Xóa `A`; `head = B`, `tail = C` |
| `remove` | Trúng giữa | `A -> B -> C` | Xóa `B`; `A.next = C`, `head` và `tail` giữ nguyên |
| `remove` | Trúng `tail` | `A -> B -> C` | Xóa `C`; `B.next = None`, `tail = B` |
| `remove` | Không có | `A -> B -> C`, tìm `X` | Trả `False`; không đổi liên kết, `head`, `tail` |

## 5. Big-O

Gọi `n` là số node trong hàng chờ.

| Phương thức | Big-O | Lý do |
|---|---|---|
| `add_last` | `O(1)` | Có sẵn `tail`, nối node mới trực tiếp vào cuối |
| `remove_first` | `O(1)` | Chỉ cập nhật `head`, và cập nhật `tail` nếu danh sách rỗng |
| `count` | `O(n)` | Duyệt toàn bộ node để đếm |
| `find` | `O(n)` | Trường hợp xấu nhất phải duyệt hết danh sách |
| `remove` | `O(n)` | Cần tìm node và node đứng trước nó |
| `to_text` | `O(n)` | Duyệt toàn bộ node để tạo chuỗi |
| `take_ticket` | `O(1)` | Tăng bộ đếm, tạo mã và gọi `add_last` |
| `position` | `O(n)` | Chuẩn hóa `O(1)`, sau đó tìm node |
| `leave` | `O(n)` | Chuẩn hóa `O(1)`, sau đó tìm và xóa node |
| `call_next` | `O(1)` | Gọi `remove_first` |
