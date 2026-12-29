# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem suất chiếu** (menu phụ) | `choice` (`str`: `"1"`)<br>`mode` (`str`: `"1"` → `"gio"`, `"2"` → `"ghe"`) | `<mã> \| <giờ> \| <phim> \| <số ghế trống / Hết vé>`<br>`(xếp xong sau <count> lượt)` | `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`<br>`Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` |
| **2. Thêm suất chiếu** | `code`, `film`, `time_text`, `seats_text` (`str`) | `Đã thêm suất <MÃ>` | `Lỗi: Mã suất trống hoặc đã có: <CODE>`<br>`Lỗi: Tên phim không được để trống`<br>`Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`<br>`Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| **3. Đặt vé** | `code`, `qty_text` (`str`) | `Đặt vé thành công. Còn <số> ghế` | `Lỗi: Không có suất <CODE>`<br>`Lỗi: Số vé phải từ 1 đến 10`<br>`Lỗi: Suất <MÃ> chỉ còn <số> ghế` |
| **4. Thoát** | `choice` (`str`: `"4"`) | `Tạm biệt!` | — |
| **Sai menu chính** | `choice` khác `1..4` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()`.
2. Lặp `while True` in menu chính, đọc `choice`:
   - **`1`**: Vào vòng lặp menu phụ (`1. Theo giờ`, `2. Theo ghế`). Nhập sai → báo lỗi và quay về menu chính. Nhập đúng → gọi `sort_shows(shows, mode)` (không sửa lịch gốc), in từng suất (`seats == 0` in `Hết vé`) và số lượt xếp.
   - **`2`**: Nhập `code`, `film`, `time_text`, `seats` → gọi `add_show(...)`, bắt `ValueError` in `Lỗi: ...`.
   - **`3`**: Nhập `code`, `qty` → gọi `book(...)`, bắt `ValueError` in `Lỗi: ...`.
   - **`4`**: In `Tạm biệt!` và thoát vòng lặp.
   - **Khác**: Báo lỗi nhập từ `1` đến `4`.

## 3. Hàm so sánh cho hai cách xếp

So sánh hai suất kề nhau `a = result[j]` và `b = result[j + 1]` (mỗi suất gồm `[mã, tên_phim, giờ, ghế]`):

| `mode` | Khóa chính | Khóa phụ (khi bằng nhau) | Điều kiện đổi chỗ `a`, `b` |
|---|---|---|---|
| `"gio"` | `giờ` tăng dần | `mã` tăng dần | `a[2] > b[2]` hoặc (`a[2] == b[2]` và `a[0] > b[0]`) |
| `"ghe"` | `ghế` giảm dần | `mã` tăng dần | `a[3] < b[3]` hoặc (`a[3] == b[3]` và `a[0] > b[0]`) |

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật
```text
result = shows.copy(); n = len(result); count = 0
Lặp i từ 0 đến n - 2:
    swagger = False; count += 1
    Lặp j từ 0 đến n - 2 - i:
        Nếu result[j], result[j+1] sai thứ tự theo mode:
            Đổi chỗ result[j], result[j+1]; swagger = True
    Nếu not swagger: break   // đã xếp xong, dừng sớm
Trả về (result, count)
```
Độ phức tạp: tốt nhất $O(n)$ (1 lượt), trung bình/xấu nhất $O(n^2)$; bộ nhớ phụ $O(n)$.

### Lưu đồ
```text
Bắt đầu -> Tạo bản sao result, count = 0, i = 0
  -> [i < n - 1?] --(Không)--> Trả về (result, count)
        | (Có)
  -> swagger = False, count += 1, j = 0
  -> [j < n - 1 - i?] --(Không)--> [swagger == False?] --(Có)--> Trả về (result, count)
        | (Có)                              | (Không) -> i += 1 (quay lại i < n - 1)
  -> [Sai thứ tự?] --(Có)--> Đổi chỗ, swagger = True -> j += 1
        | (Không) ------------------------------------> j += 1 (quay lại j < n - 1 - i)
```

### Chạy tay (`mode = "gio"`, `make_shows()`)
Ban đầu: `[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`

- **Lượt 1 (`i=0`, `count=1`):** Đổi `(S1,S2)`, `(S1,S3)`, `(S1,S4)` → `[S2, S3, S4, S1, S5]`, `swagger = True`.
- **Lượt 2 (`i=1`, `count=2`):** Đổi `(S3,S4)` → `[S2, S4, S3, S1, S5]`, `swagger = True`.
- **Lượt 3 (`i=2`, `count=3`):** Không đổi cặp nào → `[S2, S4, S3, S1, S5]`, `swagger = False` → **dừng sớm**.

Kết quả: `[S2, S4, S3, S1, S5]` sau **3 lượt**.
