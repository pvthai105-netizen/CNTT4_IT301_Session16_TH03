"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    text = str(text).strip()

    try:
        if len(text) != 5 or text[2] != ":":
            raise ValueError

        hour = int(text[0:2])
        minute = int(text[3:5])

        if not (8 <= hour <= 23 and 0 <= minute <= 59):
            raise ValueError

    except ValueError:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = str(code).strip().lower()
    for show in shows:
        if show[0].lower() == code:
            return show

    raise ValueError(f"Không có suất {code.upper()}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""

    code = str(code).strip().upper()
    film = str(film).strip()
    if not code:
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    for show in shows:
        if show[0].lower() == code.lower():
            raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    if not film:
        raise ValueError("Tên phim không được để trống")
    time_text = check_time(time_text)
    try:
        seats = int(seats_text)
        if seats < 0 or seats > 200:
            raise ValueError
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code, film, time_text, seats])
    return code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = shows.copy()
    n = len(result)
    count = 0
    for i in range(n-1):
        swagger = False
        count += 1
        for j in range(n-1-i):
            if mode == "gio":
                check_time(result[j][2])
                check_time(result[j+1][2])
                if result[j][2] > result[j + 1][2]:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swagger = True

                elif result[j][2] == result[j + 1][2]:
                    if result[j][0] > result[j + 1][0]:
                        result[j], result[j + 1] = result[j + 1], result[j]
                        swagger = True
            elif mode == "ghe":
                if result[j][3] < result[j + 1][3]:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swagger = True
                elif result[j][3] == result[j + 1][3]:
                    if result[j][0] > result[j + 1][0]:
                        result[j], result[j + 1] = result[j + 1], result[j]
                        swagger = True
        if not swagger:
            break
    return result, count


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""

    show = find_show(shows, code)

    try:
        qty = int(qty_text)
        if qty < 1 or qty > 10:
            raise ValueError
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")

    if show[3] < qty:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty

    return show[3]