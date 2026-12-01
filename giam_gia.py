"""Chức năng "Giảm giá hàng loạt" cho gian hàng.

Giá là số nguyên (đồng). Mọi phép tính dùng số nguyên để tránh sai số float.
"""

MIN_PERCENT = 1
MAX_PERCENT = 90
FLOOR_PRICE = 1000      # giá sàn 1.000đ
ROUND_UNIT = 1000       # làm tròn xuống đến nghìn đồng


def _check_percent(percent):
    """Báo ValueError nếu percent nằm ngoài [1, 90]. O(1)."""
    if not MIN_PERCENT <= percent <= MAX_PERCENT:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")


def discounted_price(price, percent):
    """Giá sau giảm của một sản phẩm. O(1) thời gian, O(1) bộ nhớ."""
    _check_percent(percent)
    # Chỉ dùng phép tính số nguyên:
    # price * (100 - percent) // 100 là giá sau giảm (đã bỏ phần lẻ dưới 1đ),
    # chia nguyên cho 1000 rồi nhân lại 1000 là làm tròn XUỐNG đến nghìn đồng.
    # Gộp hai phép chia nguyên: // 100 // 1000 == // 100_000.
    new_price = price * (100 - percent) // (100 * ROUND_UNIT) * ROUND_UNIT
    # Không để giá thấp hơn giá sàn (ví dụ làm tròn ra 0đ).
    return max(new_price, FLOOR_PRICE)


def apply_discount_in_place(prices, percent):
    """Ghi giá sau giảm vào chính list prices, trả về None.

    O(n) thời gian, O(1) bộ nhớ phụ: không tạo list mới.
    """
    # Kiểm tra trước khi sửa phần tử nào, để percent sai thì list còn nguyên
    # (kể cả list rỗng cũng báo lỗi nhất quán).
    _check_percent(percent)
    for i in range(len(prices)):        # duyệt chỉ số, không sao chép list
        prices[i] = discounted_price(prices[i], percent)
    return None                         # giống list.sort(): sửa tại chỗ


def discounted_copy(prices, percent):
    """Trả về list MỚI chứa giá sau giảm, cùng thứ tự; prices giữ nguyên.

    O(n) thời gian, O(n) bộ nhớ phụ: list kết quả có n phần tử.
    """
    _check_percent(percent)
    # List comprehension tạo list mới; KHÔNG viết result = prices
    # (đó chỉ là thêm một tên trỏ vào cùng list gốc).
    return [discounted_price(price, percent) for price in prices]


def total_after_discount(prices, percent):
    """Tổng giá sau giảm của mọi sản phẩm.

    O(n) thời gian, O(1) bộ nhớ phụ: chỉ một biến cộng dồn, không tạo list.
    """
    _check_percent(percent)
    total = 0
    for price in prices:
        total += discounted_price(price, percent)
    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)

    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

    result = apply_discount_in_place(prices, 15)
    print("Áp dụng tại chỗ trả về:", result)
    print("Giá sau khi áp dụng:", prices)

    empty = []
    apply_discount_in_place(empty, 15)
    print("Gian hàng trống:", discounted_copy(empty, 15),
          total_after_discount(empty, 15))

    try:
        discounted_price(259000, 95)
    except ValueError as error:
        print("Giảm 95%:", error)