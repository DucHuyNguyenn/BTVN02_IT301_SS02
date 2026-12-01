# Phân tích và thiết kế — Giảm giá hàng loạt

n là số sản phẩm trong gian hàng.

## 1. Phân tích Input/Output

| Hàm | Input | Output (trường hợp thường) |
|---|---|---|
| `discounted_price(price, percent)` | `price: int` (đồng), `percent: int` | `int`: giá sau giảm, làm tròn xuống đến nghìn, tối thiểu 1.000 |
| `apply_discount_in_place(prices, percent)` | `prices: list[int]`, `percent: int` | `None`; `prices` bị sửa tại chỗ |
| `discounted_copy(prices, percent)` | `prices: list[int]`, `percent: int` | `list[int]` mới, cùng thứ tự; `prices` giữ nguyên |
| `total_after_discount(prices, percent)` | `prices: list[int]`, `percent: int` | `int`: tổng giá sau giảm |

Theo từng bẫy:

| Bẫy | Đầu vào | Kết quả |
|---|---|---|
| 1. Phần trăm sai | `percent` = 0, 91, 95, -5 | Cả bốn hàm báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; hàm áp dụng không sửa phần tử nào |
| 2. Làm tròn | `discounted_price(99000, 15)` | 84.150 → `84000` (làm tròn xuống, không làm tròn gần nhất) |
| 3. Giá sàn | `discounted_price(1500, 15)`; `discounted_price(500, 90)` | `1000` (1.275 → 1.000); `1000` (50 → 0 → nâng lên 1.000) |
| 4. Xem trước làm hỏng gốc | `discounted_copy(prices, 15)` | List mới; `prices` vẫn là `[259000, 99000, 1490000, 1500]` |
| 5. Dùng kết quả hàm áp dụng | `apply_discount_in_place(prices, 15)` | Trả `None`, không gán lại vào `prices` |
| 5. Gian hàng trống | `[]` | Áp dụng: `None`, list vẫn `[]`; xem trước: `[]`; tổng: `0` |

## 2. Công thức làm tròn chỉ dùng số nguyên

```
new_price = price * (100 - percent) // 100_000 * 1000
new_price = max(new_price, 1000)
```

`// 100` bỏ phần lẻ dưới 1 đồng, `// 1000 * 1000` làm tròn xuống đến nghìn; hai phép chia nguyên gộp lại thành `// 100_000`. Vì giá và phần trăm đều dương nên `//` luôn làm tròn xuống, không dùng float nên không có sai số.

Kiểm tra với giảm 15% (nhân với 85):

| Giá | price × 85 | // 100.000 | × 1000 | max với 1000 |
|---|---|---|---|---|
| 259.000 | 22.015.000 | 220 | 220.000 | **220.000** |
| 99.000 | 8.415.000 | 84 | 84.000 | **84.000** |
| 1.500 | 127.500 | 1 | 1.000 | **1.000** |

## 3. Hình bộ nhớ sau khi gọi hàm

Trước khi gọi: `prices ──► L1 [259000, 99000, 1490000, 1500]`

**`apply_discount_in_place(prices, 15)` → 1 list**

```
prices ──► L1 [220000, 84000, 1266000, 1000]     (cùng list, đã bị ghi đè)
result ──► None
```

**`preview = discounted_copy(prices, 15)` → 2 list**

```
prices  ──► L1 [259000, 99000, 1490000, 1500]    (giữ nguyên)
preview ──► L2 [220000, 84000, 1266000, 1000]    (list mới)
```

Bẫy 4, cách sai `result = prices`: chỉ có 1 list, hai tên cùng trỏ vào L1, sửa `result` là sửa luôn giá gốc.

```
prices ──┐
result ──┴──► L1
```

**`total = total_after_discount(prices, 15)` → 1 list**

```
prices ──► L1 [259000, 99000, 1490000, 1500]    (giữ nguyên)
total  ──► 1571000                              (một số nguyên)
```

## 4. Chi phí kiểm tra `percent`

- Trong `discounted_copy`, phép kiểm tra chạy **1 lần ở đầu hàm + 1 lần trong mỗi lời gọi `discounted_price`**, tức **200.001 lần** với 200.000 sản phẩm.
- **Không đổi Big-O**: mỗi lần kiểm tra là O(1), nên tổng chi phí là O(n) + O(n) = O(n); chỉ thay đổi hằng số.
- **Hàm áp dụng không để lại list bị giảm giá một nửa.** `percent` giống nhau cho mọi sản phẩm, nên nếu sai thì lỗi xảy ra ngay ở lần kiểm tra đầu tiên, trước khi ghi phần tử nào. Ngoài ra, hàm còn kiểm tra `percent` trước vòng lặp, nên dù sau này `discounted_price` có thêm điều kiện khác, list cũng không bị sửa dở dang vì phần trăm sai. Lệnh kiểm tra ở đầu hàm cũng giúp gian hàng trống báo lỗi nhất quán với các trường hợp khác.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| `discounted_price` | O(1) | O(1) | vài phép tính số nguyên |
| `apply_discount_in_place` | O(n) | O(1) | một vòng qua chỉ số, ghi đè tại chỗ |
| `discounted_copy` | O(n) | **O(n)** | list kết quả có n phần tử |
| `total_after_discount` | O(n) | O(1) | chỉ một biến `total` |

- Với 200.000 sản phẩm, chỉ **`discounted_copy`** tạo thêm 200.000 phần tử.
- **Màn hình "Áp dụng" không dùng `prices = discounted_copy(prices, p)`** vì:
  1. Cách này tạo thêm một list 200.000 phần tử, đúng điều yêu cầu cấm. Trong lúc tạo, cả list cũ và list mới cùng tồn tại, nên bộ nhớ tăng gấp đôi.
  2. Gán đè chỉ đổi biến cục bộ `prices` trỏ sang list mới. List của gian hàng, mà các nơi khác vẫn đang tham chiếu, **không hề thay đổi**, nên giá thực tế không được áp dụng.