"""Lịch giao đơn thuốc trong ngày của Long Châu."""


def make_sources():
    store_a = [
        ("08:00", "LC1001"),
        ("09:30", "LC1003"),
        ("11:15", "LC1006")
    ]

    store_b = [
        ("07:45", "LC1002"),
        ("09:30", "LC1004"),
        ("10:00", "LC1005"),
        ("13:20", "LC1007")
    ]

    return store_a, store_b


def check_time(text):
    t = text.strip()

    if not (len(t) == 5 and t[2] == ":"
            and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "22:00":
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")

    return t


def check_code(code):
    code = code.strip().upper()

    if len(code) != 6 or code[:2] != "LC" or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng LC và 4 chữ số")

    return code


def add_order(store, other, code, time_text):
    code = check_code(code)

    for time, order_code in store:
        if order_code == code:
            raise ValueError(f"Mã đơn đã có: {code}")

    for time, order_code in other:
        if order_code == code:
            raise ValueError(f"Mã đơn đã có: {code}")

    time_text = check_time(time_text)

    if len(store) > 0 and time_text < store[-1][0]:
        raise ValueError(
            f"Giờ giao không được sớm hơn đơn cuối của kho ({store[-1][0]})"
        )

    store.append((time_text, code))

    return code


def merge_orders(store_a, store_b):
    result = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(store_a) and j < len(store_b):
        comparisons += 1

        if store_a[i][0] <= store_b[j][0]:
            result.append(store_a[i])
            i += 1
        else:
            result.append(store_b[j])
            j += 1

    while i < len(store_a):
        result.append(store_a[i])
        i += 1

    while j < len(store_b):
        result.append(store_b[j])
        j += 1

    return result, comparisons


def earliest(store_a, store_b, k_text):
    total = len(store_a) + len(store_b)

    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(f"Số đơn phải từ 1 đến {total}")

    if k < 1 or k > total:
        raise ValueError(f"Số đơn phải từ 1 đến {total}")

    result, comparisons = merge_orders(store_a, store_b)

    return result[:k]