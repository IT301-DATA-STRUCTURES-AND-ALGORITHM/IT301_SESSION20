"""Bộ lọc sắp xếp sản phẩm Tiki."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def make_products():
    return [
        ["TK01", "Tai nghe Sony", 890, 4.8, 1200],
        ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
        ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500],
        ["TK04", "Chuột Logitech", 590, 4.7, 2100],
        ["TK05", "Bàn phím Akko", 1290, 4.8, 900],
        ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]
    ]


def parse_criteria(text):
    criteria = []
    fields = set()

    for part in text.split(","):
        tc = " ".join(part.lower().split())

        if not tc:
            continue

        if tc not in ALLOWED:
            raise ValueError("Tiêu chí không hợp lệ: " + tc)

        if tc in criteria:
            raise ValueError("Tiêu chí bị lặp: " + tc)

        field = tc.rsplit(" ", 1)[0]

        if field in fields:
            raise ValueError("Tiêu chí mâu thuẫn: " + tc)

        criteria.append(tc)
        fields.add(field)

    if not criteria:
        raise ValueError("Cần ít nhất một tiêu chí")

    return criteria


def sort_products(products, criteria):
    result = list(products)

    for tc in reversed(criteria):
        field, direction = tc.rsplit(" ", 1)
        index = FIELDS[field]

        result = sorted(
            result,
            key=lambda p: p[index],
            reverse=direction == "giảm"
        )

    return result


def add_product(products, name, price_text, rating_text, sold_text):
    name = name.strip()
    price_text = price_text.strip()
    rating_text = rating_text.strip()
    sold_text = sold_text.strip()

    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    if not price_text.isdecimal() or not 1 <= int(price_text) <= 100000:
        raise ValueError(
            "Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)"
        )

    parts = rating_text.split(".")

    if (
        len(parts) != 2
        or len(parts[0]) != 1
        or len(parts[1]) != 1
        or not parts[0].isdecimal()
        or not parts[1].isdecimal()
        or not 1.0 <= float(rating_text) <= 5.0
    ):
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    if not sold_text.isdecimal():
        raise ValueError("Số đã bán phải là số nguyên không âm")

    code = "TK%02d" % (len(products) + 1)

    products.append([
        code,
        name,
        int(price_text),
        float(rating_text),
        int(sold_text)
    ])

    return code