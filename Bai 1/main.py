"""Chương trình menu dòng lệnh lịch giao đơn Long Châu."""

from don_giao import make_sources, add_order, merge_orders, earliest


def show_menu():
    print()
    print("===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====")
    print("1. Xem đơn của hai kho")
    print("2. Thêm đơn vào một kho")
    print("3. Xem lịch giao chung")
    print("4. Xem k đơn sớm nhất")
    print("5. Thoát")


def show_rows(rows):
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    store_a, store_b = make_sources()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                print("Kho A (Quận 1):")
                show_rows(store_a)

                print("Kho B (Thủ Đức):")
                show_rows(store_b)

            elif choice == "2":
                warehouse = input("Kho (A/B): ").strip().upper()
                code = input("Mã đơn: ")
                time_text = input("Giờ giao (HH:MM): ")

                if warehouse == "A":
                    result = add_order(
                        store_a, store_b, code, time_text
                    )
                elif warehouse == "B":
                    result = add_order(
                        store_b, store_a, code, time_text
                    )
                else:
                    raise ValueError("Kho phải là A hoặc B")

                print(f"Đã thêm {result} vào kho {warehouse}")

            elif choice == "3":
                rows, comparisons = merge_orders(store_a, store_b)

                show_rows(rows)

                print(f"Tổng {len(rows)} đơn, {comparisons} phép so sánh")

            elif choice == "4":
                k_text = input("Nhập số đơn k: ")

                rows = earliest(store_a, store_b, k_text)

                show_rows(rows)

            elif choice == "5":
                total = len(store_a) + len(store_b)

                print(f"Đang có {total} đơn. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()