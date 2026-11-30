
# Phân tích và thiết kế: công cụ tra cứu cho chăm sóc khách hàng

## 1. Input / Output

| Hàm                | Đầu vào (kiểu dữ liệu)                        | Trả về khi hợp lệ                                                                                        | Trả về trong các bẫy                                                                                                                                                                                                                                                                                                             |
| ------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `find_order`      | `orders`: `list[dict]`<br />`code`: `str`   | tuple[int, int] gồm:<br />(vị trí tính từ 1, số đơn đã xét)                                       | **Bẫy 3 (không tìm thấy):** `(None, len(orders))`<br />**Danh sách rỗng:** `(None, 0)`<br />**Bẫy 5 (**$n = 200.000$**):** Không làm thay đổi list `orders`.                                                                                                                              |
| `count_status`    | `orders`: `list[dict]`<br />`status`: `str` | `int` là số lượng đơn có trạng thái trùng khớp                                                  | **Bẫy 1 (viết hoa/thường khác nhau, như `"đang giao"` vs `"Đang giao"`):** Vẫn đếm đúng.<br />**Bẫy 3 (không có đơn nào khớp hoặc list rỗng):** Trả về `0`.                                                                                                                                |
| `orders_of`       | `orders`: `list[dict]`<br />`buyer`: `str`  | `list[str]` chứa các mã đơn của khách hàng đó theo đúng thứ tự xuất hiện trong `orders`. | **Bẫy 1 (sai hoa/thường mã khách, như `"An.Nguyen"` vs `"an.nguyen"`):** Vẫn khớp đầy đủ.<br />**Bẫy 3 (khách chưa có đơn):** Trả về danh sách rỗng `[]`.                                                                                                                                    |
| `duplicate_codes` | `orders`: `list[dict]`                          | `list[str]` chứa các mã đơn xuất hiện từ 2 lần trở lên, sắp xếp tăng dần.                   | **Bẫy 3 (không có mã trùng hoặc dưới 2 đơn):** Trả về `[]`.<br />**Bẫy 4 (mã lặp **$\ge 3$** lần):** Chỉ ghi đúng **1 lần** trong danh sách kết quả.<br />**Bẫy 5 (**$n = 200.000$**):** Chạy xong dưới 3 giây và không sửa list `orders`.                |
| `handle`          | `orders`: `list[dict]`<br />`line`: `str`   | `str` thông báo kết quả tương ứng cho 4 lệnh (`TIM`, `DEM`, `KHACH`, `TRUNG`).             | **Bẫy 1 (dư dấu cách, sai hoa/thường):** Tự làm sạch và chuẩn hóa tham số để trả kết quả đúng.<br />Bẫy 2 (cú pháp lỗi)<br />**Bẫy 3 (không có kết quả):** Xuất câu báo rỗng tương ứng (`Không tìm thấy...`, `Khách ... chưa có đơn.`, `Không có mã đơn trùng.`) |

## 2. Cách làm, trường hợp tốt nhất và xấu nhất của từng hàm

* **`find_order(orders, code)`**
  * **Cách làm:** Duyệt tuần tự từng đơn hàng từ đầu đến cuối danh sách `orders` kèm biến đếm số đơn đã xét; dừng vòng lặp ngay lập tức khi gặp đơn có `order["code"] == code` và trả về `(vị trí tính từ 1, số đơn đã xét)`, nếu duyệt hết không thấy thì trả về `(None, len(orders))`.
  * **Trường hợp tốt nhất:** Đơn cần tìm nằm ngay ở vị trí đầu tiên (`index = 0`), chỉ cần xét đúng **1 đơn** (**$O(1)$**).
  * **Trường hợp xấu nhất:** Đơn nằm ở vị trí cuối cùng hoặc không tồn tại trong danh sách, buộc phải duyệt hết toàn bộ **$n$ đơn** (**$O(n)$**).
* **`count_status(orders, status)`**
  * **Cách làm:** Khởi tạo biến đếm bằng `0`, duyệt qua từng phần tử trong `orders` và tăng biến đếm lên `1` mỗi khi `order["status"].lower() == status.lower()`.
  * **Trường hợp tốt nhất & xấu nhất:** Không có sự khác biệt về số bước thực hiện; dù danh sách không có đơn nào khớp hay tất cả đều khớp, thuật toán vẫn luôn phải duyệt qua toàn bộ **$n$ phần tử** để đảm bảo không bỏ sót đơn nào ở phía sau (**$O(n)$**).
* **`orders_of(orders, buyer)`**
  * **Cách làm:** Tạo một danh sách rỗng, duyệt tuần tự từ đầu đến cuối `orders` và thêm `order["code"]` vào danh sách kết quả nếu `order["buyer"].lower() == buyer.lower()` (giữ nguyên thứ tự xuất hiện ban đầu).
  * **Trường hợp tốt nhất & xấu nhất:** Tương tự `count_status`, hàm luôn phải duyệt qua **toàn bộ **$n$** đơn** trong mọi trường hợp (**$O(n)$**); khác biệt duy nhất là ở trường hợp xấu nhất (toàn bộ **$n$** đơn đều thuộc về một khách hàng), danh sách kết quả cần cấp phát bộ nhớ chứa đủ **$n$** mã đơn.
* **`duplicate_codes(orders)`**
  * **Cách làm:** Trích xuất toàn bộ trường `"code"` sang một danh sách bản sao mới (để không làm biến đổi `orders`), sắp xếp tăng dần danh sách bản sao này, sau đó duyệt qua từng phần tử từ chỉ số `1` đến `n - 1` để nhặt ra các mã trùng lặp liền kề và lọc bỏ trường hợp một mã xuất hiện từ 3 lần trở lên.
  * **Trường hợp tốt nhất & xấu nhất:** Thuật toán Timsort của Python chạy nhanh hơn trên dữ liệu đã có trật tự sẵn (gần **$O(n)$**), nhưng xét tổng thể trong mọi kịch bản ngẫu nhiên hay đảo ngược thì thuật toán luôn cần duyệt sao chép và sắp xếp toàn bộ **$n$** mã đơn (**$O(n \log n)$**).

## 3. duplicate_codes: so sánh hai cách, mã giả

* **Cách 1: So sánh từng cặp phần tử (**$O(n^2)$**)**
  * *Cách hoạt động:* Dùng hai vòng lặp lồng nhau; với mỗi đơn tại chỉ số `i`, duyệt qua các đơn từ `i + 1` đến `n - 1` để kiểm tra xem mã có trùng nhau không.
* **Cách 2: Sao chép mã, sắp xếp bản sao và duyệt một vòng (**$O(n \log n)$**)**
  * *Cách hoạt động:* Trích xuất trường `"code"` của toàn bộ đơn sang một danh sách mới, sắp xếp tăng dần danh sách bản sao này (giữ nguyên list `orders` gốc), sau đó duyệt một vòng qua danh sách đã sắp xếp để gom các mã bằng phần tử liền kề.
* Mã Giả:

Hàm duplicate_codes(orders):
    Nếu độ_dài(orders) < 2:
        Trả về danh sách rỗng []

    Tạo danh sách codes chứa giá trị trường "code" của từng phần tử trong orders
    Sắp xếp tăng dần danh sách codes
    Tạo danh sách rỗng ket_qua

    Với i chạy từ 1 đến độ_dài(codes) - 1:
        Nếu codes[i] == codes[i - 1]:
            # Điều kiện bảo đảm mỗi mã trùng (kể cả lặp >= 3 lần) chỉ ghi đúng 1 lần:
            Nếu ket_qua rỗng HOẶC phần_tử_cuối(ket_qua) != codes[i]:
                Thêm codes[i] vào cuối ket_qua

    Trả về ket_qua

## 4. Độ phức tạp

| Hàm            | Thời gian                                                                            | Bộ nhớ phụ      |
| --------------- | ------------------------------------------------------------------------------------- | ------------------ |
| find_order      | **$O(n)$** *(tốt nhất **$O(1)$**, xấu nhất **$O(n)$**)* | **$O(1)$** |
| count_status    | **$O(n)$**                                                                    | **$O(1)$** |
| orders_of       | **$O(n)$**                                                                    | **$O(n)$** |
| duplicate_codes | **$O(n \log n)$**                                                             | **$O(n)$** |

## Nghiên cứu mở rộng

dict và Counter:

| Cách làm         | Thời gian với 200.000 đơn  |
| ------------------ | ------------------------------ |
| Sắp xếp bản sao | `0,075050 giây` (75,05 ms)  |
| Counter            | `0,106799 giây` (106,80 ms) |

Phiên bản Python và máy đo: Python 3.15 — Laptop Dell Inspiron 3543 (CPU Intel Core i5-5200U, RAM 8 GB, Windows 10 LTSC)

Thứ tự kết quả khi dùng Counter: 

* **Có giữ được thứ tự tăng dần không?** **Không.** `collections.Counter` (kế thừa từ `dict` của Python) lưu trữ các khóa theo **thứ tự xuất hiện đầu tiên** của mã đơn trong danh sách `orders` chứ không tự sắp xếp theo bảng chữ cái (ví dụ nếu `DH1005` xuất hiện trùng trước `DH1002` thì `Counter` trả về `['DH1005', 'DH1002']`).
* **Phải làm thêm gì?** Sau khi lọc ra các mã có số lần xuất hiện **$\ge 2$**, bắt buộc phải gọi thêm hàm **`sorted(...)`** bọc bên ngoài danh sách kết quả (tốn thêm **$O(k \log k)$** với **$k$** là số mã trùng) để sắp xếp tăng dần đúng theo yêu cầu của hàm `duplicate_codes`.

Nguồn đã đọc:

1. Tài liệu Python chính thức về `collections.Counter`: [docs.python.org/3/library/collections.html#collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)
2. Python Wiki — `TimeComplexity`: [wiki.python.org/moin/TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
