def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(text, str):
        return None

    # Xóa khoảng trắng hai đầu và kiểm tra đúng 5 ký tự dạng HH:MM (O(1))
    cleaned_text = text.strip()
    if len(cleaned_text) != 5 or cleaned_text[2] != ":":
        return None

    hour_str = cleaned_text[:2]
    minute_str = cleaned_text[3:]
    if not (hour_str.isdigit() and minute_str.isdigit()):
        return None

    hour = int(hour_str)
    minute = int(minute_str)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ)."""
    # Chỉ dùng đúng 24 ô đếm cố định cho 24 giờ -> bộ nhớ phụ O(1)
    hour_counts = [0] * 24
    invalid_count = 0

    # Duyệt danh sách đúng một lần -> độ phức tạp thời gian O(n)
    for time_str in times:
        hour = parse_hour(time_str)
        if hour is None:
            invalid_count += 1
        else:
            hour_counts[hour] += 1

    return hour_counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm."""
    hour_counts, invalid_count = count_by_hour(times)

    best_hour = -1
    max_orders = 0

    # Duyệt cố định 24 ô đếm (O(1)); dùng dấu > để ưu tiên khung giờ sớm hơn khi bằng nhau
    for hour in range(24):
        if hour_counts[hour] > max_orders:
            max_orders = hour_counts[hour]
            best_hour = hour

    if max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    return (
        f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 "
        f"({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))