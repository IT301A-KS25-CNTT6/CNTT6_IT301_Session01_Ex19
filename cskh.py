"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def find_order(orders, code):
    """Trả về (vị trí tính từ 1 của đơn có mã code, số đơn đã xét); không có thì (None, số đơn đã xét) (xem đề, mục 2.1)."""
    for idx, order in enumerate(orders, start= 1):
        if order['code'] == code:
            return (idx, idx)

    return None, len(orders)


def count_status(orders, status):
    """Trả về số đơn có trạng thái status, không phân biệt hoa thường (xem đề, mục 2.1)."""
    count = 0
    target = status.lower()

    for order in orders:
        if order["status"].lower() == target:
            count += 1

    return count

def orders_of(orders, buyer):
    """Trả về list mã đơn của khách buyer, theo thứ tự trong orders (xem đề, mục 2.1)."""
    result = []
    target = buyer.lower()

    for order in orders:
        if order["buyer"].lower() == target:
            result.append(order["code"])

    return result


def duplicate_codes(orders):
    """Trả về list các mã đơn xuất hiện từ hai lần trở lên, xếp tăng dần, mỗi mã một lần (xem đề, mục 2.1)."""
    codes = []
    for order in orders:
        codes.append(order["code"])

    codes.sort()

    duplicates = []

    for i in range(1, len(codes)):
        if codes[i] == codes[i - 1]:
            if not duplicates or duplicates[-1] != codes[i]:
                duplicates.append(codes[i])

    return duplicates

def handle(orders, line):
    """Xử lý một dòng lệnh, trả về thông báo (xem đề, mục 2.2 và 3)."""
    parts = line.strip().split()

    if not parts:
        return "Chưa nhập lệnh."

    cmd = parts[0].upper()

    if cmd not in ("TIM", "DEM", "KHACH", "TRUNG"):
        return f"Lệnh không hợp lệ: {cmd}"

    if cmd == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        pos, checked = find_order(orders, code)

        if pos is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."

        orders[pos - 1]["status"]
        return f"Đơn {code}: {orders[pos - 1]['status']} (vị trí {pos}, đã xét {checked} đơn)."

    if cmd == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"

        status = " ".join(parts[1:]).lower()

        cnt = count_status(orders, status)

        return f'Có {cnt} đơn "{status}".'

    if cmd == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"

        buyer = parts[1].lower()

        found = orders_of(orders, buyer)

        if not found:
            return f"Khách {buyer} chưa có đơn."

        return f"Khách {buyer} có {len(found)} đơn: {', '.join(found)}."

    if cmd == "TRUNG":
        dups = duplicate_codes(orders)
        if not dups:
            return "Không có mã đơn trùng."

        return f"Có {len(dups)} mã đơn trùng: {', '.join(dups)}."

if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))