import timeit
from collections import Counter
from cskh import duplicate_codes


def duplicate_codes_counter(orders):
    """Tìm các mã đơn xuất hiện từ 2 lần trở lên bằng collections.Counter, xếp tăng dần."""
    counts = Counter(order["code"] for order in orders)
    # Counter giữ thứ tự xuất hiện đầu tiên chứ không tự sắp xếp, nên cần dùng sorted()
    return sorted(code for code, total in counts.items() if total >= 2)


if __name__ == "__main__":
    # Tạo dữ liệu giả lập 200.000 đơn (kịch bản xấu nhất: mã đảo ngược + có vài mã trùng)
    n = 200_000
    orders = [
        {"code": f"DH{i:06d}", "buyer": f"user_{i % 1000}", "status": "Đang giao"}
        for i in range(n - 1, -1, -1)
    ]
    # Chèn thêm một số mã trùng lặp
    orders.append({"code": "DH000010", "buyer": "user_1", "status": "Hoàn thành"})
    orders.append({"code": "DH000010", "buyer": "user_1", "status": "Hoàn thành"})
    orders.append({"code": "DH199990", "buyer": "user_2", "status": "Đã hủy"})

    # Kiểm chứng 2 cách cho cùng kết quả
    assert duplicate_codes(orders) == duplicate_codes_counter(orders)

    # Đo thời gian trung bình qua 5 lần chạy
    t_sort = timeit.timeit(lambda: duplicate_codes(orders), number=5) / 5
    t_counter = timeit.timeit(lambda: duplicate_codes_counter(orders), number=5) / 5

    print(f"Sắp xếp bản sao (O(n log n)): {t_sort:.6f} giây ({t_sort * 1000:.2f} ms)")
    print(f"Counter (O(n)):              {t_counter:.6f} giây ({t_counter * 1000:.2f} ms)")