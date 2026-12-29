"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        match choice:
            case "1":
                while True:
                    print("\n----- XẾP LỊCH SUẤT CHIẾU -----")
                    print("1. Theo giờ chiếu")
                    print("2. Theo ghế trống")

                    mode = input("Chọn cách xếp: ").strip()

                    match mode:
                        case "1":
                            mode = "gio"
                        case "2":
                            mode = "ghe"
                        case _:
                            print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                            break

                    rows, count = sort_shows(shows, mode)

                    for show in rows:
                        code, film, time_text, seats = show

                        if seats == 0:
                            seat_text = "Hết vé"
                        else:
                            seat_text = f"{seats} ghế trống"

                        print(f"{code} | {time_text} | {film} | {seat_text}")

                    print(f"(xếp xong sau {count} lượt)")

            case "2":
                try:
                    code = input("Nhập mã suất: ")
                    film = input("Nhập tên phim: ")
                    time_text = input("Nhập giờ chiếu (HH:MM): ")
                    seats = input("Nhập số ghế: ")

                    new_code = add_show(shows, code, film, time_text, seats)
                    print(f"Đã thêm suất {new_code}")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                try:
                    code = input("Nhập mã suất cần đặt: ")
                    qty = input("Nhập số vé: ")

                    remaining = book(shows, code, qty)
                    print(f"Đặt vé thành công. Còn {remaining} ghế")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()