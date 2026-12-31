"""Chương trình menu dòng lệnh tìm kỳ dòng tiền thấp nhất Techcombank. Chạy: python main.py"""

from dong_tien import (
    make_flows,
    check_days,
    choose,
    scan_many,
    benchmark
)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - KỲ DÒNG TIỀN THẤP NHẤT =====")
    print("1. Xem dòng tiền từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm kỳ thấp nhất")
    print("4. Tìm cho nhiều độ dài kỳ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_period(k, start, total):
    """In thông tin một kỳ."""
    print(
        "Kỳ %d ngày: ngày %d đến %d, dòng tiền ròng %+d triệu"
        % (k, start, start + k - 1, total)
    )


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2."""
    flows = make_flows()
    current_func = choose("2")

    print("Đang dùng giải pháp 2")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print("Dòng tiền ròng từng ngày (triệu đồng):")

                for day, value in enumerate(flows, start=1):
                    print("Ngày %d: %+d triệu" % (day, value))

                print("Có %d ngày" % len(flows))

            elif choice == "2":
                print()
                print("===== CHỌN GIẢI PHÁP =====")
                print("1. Giải pháp 1 - Cộng lại từng kỳ")
                print("2. Giải pháp 2 - Cửa sổ trượt")

                value = input("Chọn giải pháp (1 hoặc 2): ")
                current_func = choose(value)

                if value.strip() == "1":
                    print("Đang dùng giải pháp 1")
                else:
                    print("Đang dùng giải pháp 2")

            elif choice == "3":
                value = input("Nhập số ngày của kỳ: ")
                k = check_days(value, len(flows))

                result = current_func(flows, k)

                if result is not None:
                    start, total = result
                    show_period(k, start, total)

            elif choice == "4":
                value = input(
                    "Nhập các độ dài kỳ, cách nhau bằng dấu ;: "
                )

                results = scan_many(current_func, flows, value)

                for k, start, total in results:
                    show_period(k, start, total)

            elif choice == "5":
                rows = benchmark((2000, 4000, 8000))

                print()
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

                for n, time1, time2 in rows:
                    print(
                        "n=%d | %.2f | %.2f"
                        % (n, time1, time2)
                    )

            elif choice == "6":
                print("Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 6."
                )

        except ValueError as error:
            print("Lỗi: %s" % error)


if __name__ == "__main__":
    main()