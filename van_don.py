"""Kiểm tra mã vận đơn trùng trước khi in nhãn.

Không dùng set/dict, không sửa list codes (máy in dùng list này theo thứ tự).
"""

import sys


def normalize_code(code):
    """Chuẩn hóa một mã: bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def has_duplicate_v1(codes):
    """Giải pháp 1 — So từng cặp (hai vòng lặp lồng nhau).

    Ý tưởng: với mỗi mã ở vị trí i, so với mọi mã ở vị trí j > i
    (sau khi chuẩn hóa). Gặp cặp bằng nhau thì trả True ngay.
    Mỗi cặp chỉ so một lần nên trùng ở bất kỳ đâu (kể cả hai đầu lô) đều thấy.

    Thời gian: O(n²) — xấu nhất n(n-1)/2 lần so sánh.
    Bộ nhớ phụ: O(1) — chỉ vài biến, chuẩn hóa từng mã khi cần.
    """
    n = len(codes)
    for i in range(n):
        code_i = normalize_code(codes[i])      # chuẩn hóa một lần cho vòng ngoài
        for j in range(i + 1, n):              # lồng nhau → O(n²)
            if code_i == normalize_code(codes[j]):
                return True
    return False


def has_duplicate_v2(codes):
    """Giải pháp 2 — Sắp xếp bản sao rồi so các mã đứng cạnh nhau.

    Ý tưởng: tạo list mã đã chuẩn hóa rồi sắp xếp bằng sorted() (list mới,
    codes giữ nguyên). Sau khi sắp xếp, các mã bằng nhau luôn đứng liền nhau,
    nên chỉ cần so mỗi mã với mã ngay sau nó. Không so cạnh nhau trên list
    GỐC (sẽ bỏ sót trùng ở hai đầu lô).

    Thời gian: O(n log n) — chuẩn hóa O(n) + sorted O(n log n) + quét O(n).
    Bộ nhớ phụ: O(n) — một list n mã đã chuẩn hóa và sắp xếp.
    """
    # sorted() trả về list MỚI; codes không bị đổi thứ tự hay cách viết.
    sorted_codes = sorted(normalize_code(code) for code in codes)
    for k in range(len(sorted_codes) - 1):     # một vòng quét → O(n)
        if sorted_codes[k] == sorted_codes[k + 1]:
            return True
    return False


def print_check_message(codes):
    """Thông báo trước khi in, dùng giải pháp 2 (O(n log n)).

    Chọn v2 vì lô 100.000 vận đơn phải trả lời trong 3 giây:
    v1 cần khoảng 5·10⁹ phép so sánh, v2 chỉ khoảng 1,7·10⁶.
    """
    if not codes:
        return "Chưa có vận đơn để in."
    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."
    return f"Không có mã trùng, in {len(codes)} vận đơn."


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    batch = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    print("Lô 5 vận đơn:", has_duplicate_v1(batch), has_duplicate_v2(batch),
          "|", print_check_message(batch))

    manual = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    print("Lô nhập tay:", has_duplicate_v1(manual), has_duplicate_v2(manual),
          "|", print_check_message(manual))

    ends = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    print("Trùng ở hai đầu:", has_duplicate_v1(ends), has_duplicate_v2(ends))
    print("Lô sau khi kiểm tra:", ends)

    print("Lô 1 vận đơn:", print_check_message(["SPX0001"]))
    print("Lô rỗng:", print_check_message([]))
