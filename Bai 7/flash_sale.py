"""Hợp nhất đơn flash sale từ hai máy chủ."""

import random
import timeit


def make_servers():
    server_a = [
        ("10:00:01", "SP10001", 2),
        ("10:00:03", "SP10004", 1),
        ("10:00:03", "SP10005", 3),
        ("10:00:07", "SP10008", 1)
    ]

    server_b = [
        ("10:00:02", "SP10002", 1),
        ("10:00:03", "SP10003", 2),
        ("10:00:05", "SP10006", 2),
        ("10:00:06", "SP10007", 1)
    ]

    return server_a, server_b


def merge_v1(server_a, server_b):
    # Nối hai danh sách rồi thực hiện Merge Sort.
    def sort_count(rows):
        if len(rows) <= 1:
            return rows, 0

        mid = len(rows) // 2

        left, c1 = sort_count(rows[:mid])
        right, c2 = sort_count(rows[mid:])

        result = []
        count = c1 + c2
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            count += 1

            if left[i][0] <= right[j][0]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result, count

    return sort_count(list(server_a) + list(server_b))


def merge_v2(server_a, server_b):
    # Trộn hai danh sách đã được sắp xếp.
    result = []
    i = 0
    j = 0
    count = 0

    while i < len(server_a) and j < len(server_b):
        count += 1

        if server_a[i][0] <= server_b[j][0]:
            result.append(server_a[i])
            i += 1
        else:
            result.append(server_b[j])
            j += 1

    result.extend(server_a[i:])
    result.extend(server_b[j:])

    return result, count


def choose(which):
    which = which.strip()

    if which == "1":
        return merge_v1

    if which == "2":
        return merge_v2

    raise ValueError("Giải pháp phải là 1 hoặc 2")


def allocate(merged, stock_text):
    stock_text = stock_text.strip()

    if not stock_text.isdecimal() or not 1 <= int(stock_text) <= 100000:
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")

    stock = int(stock_text)
    result = []

    for _, code, quantity in merged:
        if stock == 0:
            break

        received = min(quantity, stock)

        result.append((code, received))
        stock -= received

    return result


def benchmark(sizes=(2000, 4000, 8000)):
    rng = random.Random(18)
    rows = []

    for n in sizes:
        a = make_fake_server(rng, n // 2, "A")
        b = make_fake_server(rng, n - n // 2, "B")

        start = timeit.default_timer()
        _, c1 = merge_v1(a, b)
        t1 = (timeit.default_timer() - start) * 1000

        start = timeit.default_timer()
        _, c2 = merge_v2(a, b)
        t2 = (timeit.default_timer() - start) * 1000

        rows.append((n, t1, t2, c1, c2))

    return rows


def make_fake_server(rng, count, prefix):
    second = 36000
    out = []

    for k in range(count):
        second += rng.randint(0, 2)

        out.append((
            "%02d:%02d:%02d" % (
                second // 3600,
                second // 60 % 60,
                second % 60
            ),
            prefix + "%06d" % k,
            rng.randint(1, 3)
        ))

    return out