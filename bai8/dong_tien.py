"""Tìm kỳ k ngày liên tiếp có dòng tiền ròng thấp nhất trong tài khoản Techcombank: hai giải pháp cùng kết quả."""

import random
import timeit


def make_flows():
    """Tạo dữ liệu dòng tiền ròng của 15 ngày."""
    return [
        12, -5, -8, 20, -3,
        -15, -9, -17, 30, -2,
        -6, -11, -4, 25, -20
    ]


def check_days(text, days):
    """Kiểm tra số ngày của kỳ hợp lệ và trả về kiểu int."""
    t = text.strip()

    if not t.isdigit() or not 1 <= int(t) <= days:
        raise ValueError(
            "Số ngày phải là số nguyên từ 1 đến %d" % days
        )

    return int(t)


def worst_period_v1(flows, k):
    """Giải pháp 1: với mỗi ngày bắt đầu, cộng lại k ngày."""
    n = len(flows)

    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > n:
        return None

    best_start = 1
    best_total = sum(flows[:k])

    for start in range(1, n - k + 1):
        total = 0

        for i in range(start, start + k):
            total += flows[i]

        if total < best_total:
            best_total = total
            best_start = start + 1

    return best_start, best_total


def worst_period_v2(flows, k):
    """Giải pháp 2: sử dụng thuật toán cửa sổ trượt."""
    n = len(flows)

    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > n:
        return None

    current_total = sum(flows[:k])
    best_total = current_total
    best_start = 1

    for right in range(k, n):
        current_total += flows[right] - flows[right - k]

        if current_total < best_total:
            best_total = current_total
            best_start = right - k + 2

    return best_start, best_total


def choose(which):
    """Trả về hàm tìm kỳ theo lựa chọn 1 hoặc 2."""
    value = str(which).strip()

    if value == "1":
        return worst_period_v1

    if value == "2":
        return worst_period_v2

    raise ValueError("Giải pháp phải là 1 hoặc 2")


def scan_many(find, flows, text):
    """Tìm kỳ có dòng tiền thấp nhất với nhiều độ dài kỳ."""
    parts = text.split(";")
    results = []
    count = 0
    n = len(flows)

    for part in parts:
        value = part.strip()

        if not value:
            continue

        count += 1

        try:
            k = check_days(value, n)
        except ValueError:
            raise ValueError(
                f"Số thứ {count}: Số ngày phải là số nguyên từ 1 đến {n}"
            )

        result = find(flows, k)

        if result is not None:
            start, total = result
            results.append((k, start, total))

    if count == 0:
        raise ValueError("Chưa nhập số ngày nào")

    return results


def benchmark(sizes=(2000, 4000, 8000)):
    """Đo thời gian thực hiện của hai giải pháp."""
    rows = []

    for size in sizes:
        rng = random.Random(22)
        flows = [
            rng.randint(-50, 50)
            for _ in range(size)
        ]

        k = size // 4

        time1 = timeit.timeit(
            lambda: worst_period_v1(flows, k),
            number=1
        ) * 1000

        time2 = timeit.timeit(
            lambda: worst_period_v2(flows, k),
            number=1
        ) * 1000

        rows.append((size, time1, time2))

    return rows