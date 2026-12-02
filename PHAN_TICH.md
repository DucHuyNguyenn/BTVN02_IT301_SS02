# Phân tích và thiết kế — Kiểm tra mã vận đơn trùng

Gọi `n` là số vận đơn trong lô. Chuẩn hóa mã bằng `normalize_code(code)`,
tức bỏ khoảng trắng ở hai đầu rồi chuyển thành chữ hoa.

## 1. Input/Output và các trường hợp biên

| Hàm | Input | Output |
|---|---|---|
| `normalize_code(code)` | `code: str` | Chuỗi đã bỏ khoảng trắng hai đầu và viết hoa |
| `has_duplicate_v1(codes)` | `codes: list[str]` | `True` khi có mã trùng sau chuẩn hóa, nếu không là `False` |
| `has_duplicate_v2(codes)` | `codes: list[str]` | Cùng kết quả với v1 |
| `print_check_message(codes)` | `codes: list[str]` | Một trong ba thông báo quy định |

Các hàm kiểm tra chỉ đọc `codes`, không thay đổi thứ tự hay cách viết ban đầu.

| Trường hợp | Kết quả kiểm tra | Thông báo |
|---|---|---|
| 5 mã thường, không trùng | `False` | `Không có mã trùng, in 5 vận đơn.` |
| Mã trùng khác cách viết: `" spx0002"` và `"SPX0002 "` | `True` | `Phát hiện mã vận đơn trùng, dừng in.` |
| Mã đầu và cuối lô trùng | `True` | `Phát hiện mã vận đơn trùng, dừng in.` |
| Kiểm tra lô không làm đổi list | Kết quả như trước, list giữ nguyên | Máy in vẫn nhận đúng dữ liệu gốc |
| Lô rỗng | `False` | `Chưa có vận đơn để in.` |
| Một vận đơn | `False` | `Không có mã trùng, in 1 vận đơn.` |
| 100.000 mã khác nhau | `False` | `Không có mã trùng, in 100000 vận đơn.`; v2 phải dưới 3 giây |

## 2. Hai giải pháp

### Giải pháp 1 — So từng cặp

Với mỗi mã ở vị trí `i`, so mã đã chuẩn hóa đó với tất cả mã ở các vị trí `j > i`.
Nếu một cặp bằng nhau thì trả `True` ngay; nếu xét hết các cặp thì trả `False`.
Vì xét mọi cặp, giải pháp này phát hiện được cả mã trùng ở hai đầu lô.

Minh họa với `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]`: chuẩn hóa lần lượt
`" spx0002"` và `"SPX0002 "` đều thành `"SPX0002"`, nên cặp đó trả về `True`.

```text
hàm has_duplicate_v1(codes):
    với i từ 0 đến độ dài(codes) - 1:
        a = chuẩn hóa(codes[i])
        với j từ i + 1 đến độ dài(codes) - 1:
            nếu a bằng chuẩn hóa(codes[j]): trả về True
    trả về False
```

### Giải pháp 2 — Sắp xếp bản sao rồi so mã cạnh nhau

Tạo một list mới gồm các mã đã chuẩn hóa rồi sắp xếp list đó bằng `sorted()`.
Sau khi sắp xếp, các mã bằng nhau luôn nằm cạnh nhau, nên chỉ cần quét các cặp cạnh
nhau; dùng `sorted()` thay vì sửa list đầu vào giữ nguyên dữ liệu cho máy in.

Minh họa với cùng lô nhập tay: list chuẩn hóa sau sắp xếp là
`["SPX0001", "SPX0002", "SPX0002", "SPX0003"]`; cặp `"SPX0002"` cạnh nhau
chứng minh có mã trùng.

```text
hàm has_duplicate_v2(codes):
    sorted_codes = sắp xếp(list các mã đã chuẩn hóa)
    với k từ 0 đến độ dài(sorted_codes) - 2:
        nếu sorted_codes[k] bằng sorted_codes[k + 1]: trả về True
    trả về False
```

## 3. Đo thời gian bằng `timeit`

Máy đo: AMD Ryzen 7 H 255 w/ Radeon 780M Graphics, Windows 11 x64.
Python: CPython 3.13.14 64-bit. Tạo mã khác nhau theo thứ tự rồi xáo trộn
với `random.Random(1)`; không có mã trùng nên cả lô phải được xét.
Mỗi ô là trung bình một lần chạy: `timeit.timeit(..., number=3) / 3` cho v1
và `number=20` cho v2.

| n | v1: so từng cặp | v2: sắp xếp | Tăng v1 khi n gấp đôi | Tăng v2 khi n gấp đôi |
|---:|---:|---:|---:|---:|
| 1.000 | 79,429 ms | 0,393 ms | — | — |
| 2.000 | 362,120 ms | 0,854 ms | 4,56 lần | 2,17 lần |
| 4.000 | 1.274,363 ms | 1,908 ms | 3,52 lần | 2,23 lần |

Với 100.000 mã, v2 đo thực tế trung bình **84,389 ms**, thấp hơn giới hạn 3 giây.
Ngoại suy v1 từ phép đo 4.000 mã theo bình phương kích thước là khoảng 796 giây;
đây chỉ là ước tính, không chạy v1 với 100.000 mã vì sẽ tốn thời gian.
Số đo có thể thay đổi theo máy; tỉ lệ tăng phù hợp với độ phức tạp dự kiến.

## 4. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1: so từng cặp | Giải pháp 2: sắp xếp bản sao |
|---|---|---|
| Thời gian (Big-O) | `O(n²)`; trường hợp không trùng cần `n(n-1)/2` phép so sánh | `O(n log n)` để sắp xếp, cộng `O(n)` để quét |
| Bộ nhớ phụ (Big-O) | `O(1)` biến phụ (không tính chuỗi chuẩn hóa tạm thời) | `O(n)` cho list mã đã chuẩn hóa |
| Kết quả đo | 1.274,363 ms tại n = 4.000; v1 không phù hợp lô 100.000 | 1,908 ms tại n = 4.000; 84,389 ms tại n = 100.000 |
| Dễ đọc, bảo trì | Cách làm trực tiếp; cần cẩn thận chỉ số của hai vòng lặp | `sorted()` và một vòng quét; cần hiểu vì sao mã trùng sẽ đứng cạnh nhau |
| Phù hợp yêu cầu | Tiết kiệm bộ nhớ nhưng không đáp ứng thời gian cho lô lớn | Đáp ứng 3 giây và không sửa list gốc; phù hợp để kiểm tra trước khi in |

## 5. Chọn giải pháp cho `print_check_message`

`print_check_message` dùng v2: yêu cầu 100.000 mã trong 3 giây là ràng buộc chính.
Đo được 84,389 ms trên máy thử, trong khi v1 có độ phức tạp bậc hai và ngoại suy
khoảng 796 giây. Bộ nhớ phụ `O(n)` là đánh đổi phù hợp để đạt tốc độ; `sorted()`
tạo list mới nên không làm thay đổi list gốc. V1 vẫn được giữ làm cách cài đặt
độc lập để đối chiếu kết quả.

## 6. Chạy tay trên lô trùng ở hai đầu

Lô: `["SPX0009", "SPX0001", "SPX0002", "SPX0009"]`.

### Giải pháp 1

| Bước | i | j | So sánh sau chuẩn hóa | Kết quả |
|---:|---:|---:|---|---|
| 1 | 0 | 1 | `SPX0009 == SPX0001` | Khác |
| 2 | 0 | 2 | `SPX0009 == SPX0002` | Khác |
| 3 | 0 | 3 | `SPX0009 == SPX0009` | Bằng; trả `True` |

Tổng cộng **3 lần so sánh hai mã**. Hàm dừng ngay khi thấy cặp trùng.

### Giải pháp 2

Chuẩn hóa tạo list mới, không đổi list gốc; sau sắp xếp, list là
`["SPX0001", "SPX0002", "SPX0009", "SPX0009"]`.

| Bước quét | So sánh | Kết quả |
|---:|---|---|
| 1 | `SPX0001 == SPX0002` | Khác |
| 2 | `SPX0002 == SPX0009` | Khác |
| 3 | `SPX0009 == SPX0009` | Bằng; trả `True` |

Vòng quét thực hiện **3 lần so sánh hai mã**. Ngoài ra, CPython 3.13.14 thực hiện
8 phép so sánh khi sắp xếp thứ tự mã này (đếm bằng đối tượng so sánh có cùng thứ tự);
tổng cộng **11 phép so sánh** ở lần chạy này. Số phép so sánh trong `sorted()`
phụ thuộc thuật toán và phiên bản Python.
