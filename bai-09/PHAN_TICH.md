# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text`: `str` | `int` (từ `0` đến `23`) | Thừa khoảng trắng hai đầu vẫn trả về giờ đúng; sai định dạng hoặc ngoài khoảng `00:00`–`23:59` trả về `None`. |
| `count_by_hour(times)` | `times`: `list[str]` | `(counts, errors)`: list 24 số nguyên và số dòng lỗi | Dòng thừa khoảng trắng đếm vào đúng giờ; dòng lỗi tăng `errors` lên 1. List rỗng hoặc toàn lỗi trả về `([0]*24, len(times))`. |
| `peak_hour_message(times)` | `times`: `list[str]` | `str`: chuỗi thông báo giờ cao điểm, số đơn và số dòng lỗi | Bằng nhau chọn giờ sớm hơn; giờ 1 chữ số thêm số 0 ở đầu; không có đơn hợp lệ thì báo chưa có đơn và số dòng lỗi. |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 1 |
| 20 | 3 |

## 3. Các bước kiểm tra trong parse_hour
1. Xóa khoảng trắng hai đầu bằng `strip()`.
2. Kiểm tra độ dài bằng `5` và ký tự thứ 3 (`s[2]`) là dấu `:`.
3. Kiểm tra 2 ký tự giờ và 2 ký tự phút đều là chữ số bằng `isdigit()`.
4. Chuyển sang `int` và kiểm tra giờ thuộc `0..23`, phút thuộc `0..59`.
## 4. Mã giả của peak_hour_message
Hàm peak_hour_message(times):
    counts, errors = count_by_hour(times)
    best_hour = -1
    max_orders = 0

    Cho h chạy từ 0 đến 23:
        Nếu counts[h] > max_orders:   # dùng > để ưu tiên giờ sớm hơn khi bằng nhau
            max_orders = counts[h]
            best_hour = h

    Nếu max_orders == 0:
        Trả về "Chưa có đơn hàng hợp lệ. Bỏ qua {errors} dòng lỗi."

    Trả về "Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({max_orders} đơn). Bỏ qua {errors} dòng lỗi."
## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` |O(1) |O(1) |
| `count_by_hour` |O(n) |O(1) |
| `peak_hour_message` |O(n) |O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp: 
Thời gian: Duyệt 1 lần mất O(n), nhanh hơn sắp xếp (O(n log n)).
## 6. Thêm khung giờ vắng nhất
Cần thêm: Thêm 2 biến min_orders và quietest_hour ngay trong vòng lặp duyệt 24 giờ, bỏ qua các giờ có counts[h] == 0.