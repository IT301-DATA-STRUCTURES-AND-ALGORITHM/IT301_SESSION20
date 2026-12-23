"""Chương trình menu bộ lọc sắp xếp Tiki."""

from bo_loc import ALLOWED, make_products, parse_criteria
from bo_loc import sort_products, add_product


def show_menu():
    print()
    print("===== TIKI - SẮP XẾP KẾT QUẢ TÌM KIẾM =====")
    print("1. Xem sản phẩm (thứ tự đăng bán)")
    print("2. Sắp xếp theo tiêu chí")
    print("3. Đăng bán sản phẩm")
    print("4. Thoát")


def show_rows(rows):
    for k, (code, name, price, rating, sold) in enumerate(rows, 1):
        print(
            "%d. %s | %s | %dk | %.1f sao | %d đã bán"
            % (k, code, name, price, rating, sold)
        )


def main():
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                show_rows(products)

            elif choice == "2":
                print("Tiêu chí: " + ", ".join(ALLOWED))

                text = input(
                    "Nhập tiêu chí, cách nhau bằng dấu phẩy: "
                )

                criteria = parse_criteria(text)

                print("Sắp xếp theo: " + " > ".join(criteria))

                result = sort_products(products, criteria)
                show_rows(result)

            elif choice == "3":
                name = input("Tên sản phẩm: ")
                price = input("Giá (nghìn đồng): ")
                rating = input("Đánh giá: ")
                sold = input("Số đã bán: ")

                code = add_product(
                    products, name, price, rating, sold
                )

                print("Đã đăng bán " + code)

            elif choice == "4":
                print("Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 4."
                )

        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()