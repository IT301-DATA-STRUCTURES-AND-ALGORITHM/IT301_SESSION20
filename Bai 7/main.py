"""Chương trình menu hợp nhất đơn Shopee."""

from flash_sale import make_servers, choose, allocate, benchmark


def show_menu():
    print()
    print("===== SHOPEE - FLASH SALE 10:00 =====")
    print("1. Xem đơn của hai máy chủ")
    print("2. Chọn giải pháp hợp nhất")
    print("3. Xem danh sách đơn hợp nhất")
    print("4. Phân bổ hàng")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_orders(rows):
    for k, (time, code, quantity) in enumerate(rows, 1):
        print("%d. %s | %s | %d sp" % (k, time, code, quantity))


def main():
    a, b = make_servers()
    solution = "2"
    merge = choose(solution)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print("Máy chủ A:")
                show_orders(a)

                print("Máy chủ B:")
                show_orders(b)

            elif choice == "2":
                print("1. Nối rồi Merge sort")
                print("2. Trộn hai danh sách đã xếp")

                new_solution = input(
                    "Chọn giải pháp (1-2): "
                ).strip()

                merge = choose(new_solution)
                solution = new_solution

                print("Đang dùng giải pháp " + solution)

            elif choice == "3":
                rows, count = merge(a, b)

                show_orders(rows)

                print(
                    "Giải pháp %s: %d đơn, %d phép so sánh"
                    % (solution, len(rows), count)
                )

            elif choice == "4":
                rows, _ = merge(a, b)

                stock = input("Nhập số hàng trong kho: ")
                result = allocate(rows, stock)

                for code, quantity in result:
                    print("%s nhận %d sp" % (code, quantity))

                print("Giao cho %d đơn" % len(result))

            elif choice == "5":
                print(
                    "n | giải pháp 1 (ms) | giải pháp 2 (ms)"
                    " | so sánh 1 | so sánh 2"
                )

                for n, t1, t2, c1, c2 in benchmark():
                    print(
                        "%d | %.1f | %.1f | %d | %d"
                        % (n, t1, t2, c1, c2)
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
            print("Lỗi:", error)


if __name__ == "__main__":
    main()