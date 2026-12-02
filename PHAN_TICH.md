Phân tích và thiết kế — Kiểm tra mã vận đơn trùng

n là số vận đơn trong lô. "Chuẩn hóa" là normalize_code(code) = code.strip().upper().

1. Phân tích Input/Output
Hàm	Input	Output
normalize_code(code) (có sẵn)	code: str	str đã bỏ khoảng trắng hai đầu và viết hoa
has_duplicate_v1(codes)	codes: list[str]	bool: True nếu có ít nhất hai mã trùng sau chuẩn hóa
has_duplicate_v2(codes)	codes: list[str]	bool, luôn cùng kết quả với v1
print_check_message(codes)	codes: list[str]	str: một trong ba thông báo

Mọi hàm không sửa codes.

Trường hợp	Đầu vào	v1 / v2	print_check_message
Thường, không trùng	["SPX0001", …, "SPX0005"]	False	"Không có mã trùng, in 5 vận đơn."
Bẫy 1: khác cách viết	["SPX0001", " spx0002", "SPX0003", "SPX0002 "]	True	"Phát hiện mã vận đơn trùng, dừng in."
Bẫy 2: trùng ở hai đầu	["SPX0009", "SPX0001", "SPX0002", "SPX0009"]	True	"Phát hiện mã vận đơn trùng, dừng in."
Bẫy 3: không sửa list	lô bẫy 2	list vẫn là ['SPX0009', 'SPX0001', 'SPX0002', 'SPX0009']	(như trên)
Bẫy 4: lô rỗng	[]	False	"Chưa có vận đơn để in."
Bẫy 4: 1 vận đơn	["SPX0001"]	False	"Không có mã trùng, in 1 vận đơn."
Bẫy 5: 100.000 mã không trùng		False	"Không có mã trùng, in 100000 vận đơn.", đo được 0,038 giây (< 3 giây)
2. Các giải pháp
Giải pháp 1 — So từng cặp (vòng lặp lồng nhau)

Ý tưởng. Lấy lần lượt từng mã ở vị trí i và so với mọi mã đứng sau nó (j > i), sau khi chuẩn hóa cả hai. Gặp cặp bằng nhau thì trả True ngay; xét hết mọi cặp mà không thấy thì trả False. Vì mỗi cặp đều được so, trùng ở bất kỳ vị trí nào, kể cả hai đầu lô, cũng bị phát hiện.

Minh họa (bẫy 1). "SPX0001" so với 3 mã sau: không trùng. " spx0002" → "SPX0002", so với "SPX0003" (khác) rồi với "SPX0002 " → "SPX0002" (bằng) → True.

hàm has_duplicate_v1(codes):
    n ← độ dài codes
    với i từ 0 đến n-1:
        a ← chuẩn hóa(codes[i])
        với j từ i+1 đến n-1:
            nếu a = chuẩn hóa(codes[j]): trả về True
    trả về False
Giải pháp 2 — Sắp xếp bản sao rồi so các mã cạnh nhau

Ý tưởng. Tạo một list mới chứa các mã đã chuẩn hóa và sắp xếp nó bằng sorted(), nên codes giữ nguyên. Sau khi sắp xếp, các mã bằng nhau luôn đứng liền nhau, nên chỉ cần một vòng so mỗi mã với mã ngay sau nó. So cạnh nhau trên bản đã sắp xếp chứ không phải trên list gốc, vì so trên list gốc sẽ bỏ sót bẫy 2.

Minh họa (bẫy 1). Chuẩn hóa: ["SPX0001", "SPX0002", "SPX0003", "SPX0002"] → sắp xếp: ["SPX0001", "SPX0002", "SPX0002", "SPX0003"]. Cặp (0,1) khác, cặp (1,2) bằng → True.

hàm has_duplicate_v2(codes):
    s ← sorted([chuẩn hóa(c) với c trong codes])     # list mới
    với k từ 0 đến độ dài(s) - 2:
        nếu s[k] = s[k+1]: trả về True
    trả về False
3. Đo thời gian bằng timeit
Máy đo: máy ảo Linux x86_64, Intel Xeon @ 2,30 GHz, 2 nhân. Python: CPython 3.13.18.
Dữ liệu: n mã khác nhau SPX000000… xáo trộn ngẫu nhiên (random.seed(1)), tức trường hợp xấu nhất: không có mã trùng nên phải xét hết lô.
Cách đo: timeit.timeit(..., number=3) / 3 cho v1, number=20 cho v2, rồi lấy thời gian trung bình một lần chạy.
n	v1 (so từng cặp)	Tỉ lệ	v2 (sắp xếp)	Tỉ lệ
1.000	33,5 ms		0,203 ms	
2.000	125,4 ms	× 3,7	0,449 ms	× 2,2
4.000	533,7 ms	× 4,3	0,888 ms	× 2,0
100.000	ước tính ≈ 333 giây (533,7 ms × 25²)		37,2 ms (đo thật)	

Khi n tăng gấp đôi, v1 chậm khoảng 4 lần, khớp O(n²); v2 chậm hơn 2 lần một chút, khớp O(n log n). Với mã đã sắp sẵn theo thứ tự, v2 còn nhanh hơn nữa (0,093 / 0,194 / 0,395 ms), vì sorted (Timsort) chạy gần O(n) trên dữ liệu có thứ tự. Số ms phụ thuộc máy; điều cần so là tỉ lệ tăng.

4. So sánh theo 5 tiêu chí
Tiêu chí	Giải pháp 1: so từng cặp	Giải pháp 2: sắp xếp bản sao
Thời gian (Big-O)	O(n²), xấu nhất n(n−1)/2 ≈ 5·10⁹ phép so sánh với n = 100.000	O(n log n), khoảng n·log₂n ≈ 1,7·10⁶ phép so sánh khi sắp xếp, cộng n lần quét
Bộ nhớ phụ (Big-O)	O(1)	O(n): một list n mã đã chuẩn hóa
Kết quả đo	533,7 ms với n = 4.000; ≈ 5,5 phút với n = 100.000	0,888 ms với n = 4.000; 37 ms với n = 100.000
Dễ đọc, dễ bảo trì	Rất trực tiếp, nhưng vòng lồng nhau dễ sai chỉ số (j phải bắt đầu từ i + 1)	Ngắn, dùng hàm có sẵn; cần hiểu vì sao "sau khi sắp xếp thì mã trùng đứng cạnh nhau" và nhớ dùng sorted() thay vì sort()
Phù hợp bối cảnh (100.000 mã, ≤ 3 giây, không sửa list)	Không đạt yêu cầu 3 giây; chỉ hợp với lô rất nhỏ hoặc khi bộ nhớ cực hạn chế	Đạt: nhanh hơn ~80 lần so với giới hạn 3 giây, giữ nguyên codes; 100.000 mã chỉ tốn khoảng 1 MB cho bản sao
5. Lựa chọn: giải pháp 2 cho print_check_message
Thời gian là ràng buộc cứng. Lô 100.000 vận đơn phải xong trong 3 giây. v1 cần khoảng 5 tỉ phép so sánh, ước tính hơn 5 phút trên máy đo, nên không đạt. v2 đo thật được 0,038 giây.
Tốn thêm bộ nhớ O(n) là chấp nhận được. Bản sao 100.000 chuỗi ngắn chỉ vài MB, rất nhỏ so với máy chủ kho, và đổi lại là thời gian nhanh hơn hàng nghìn lần.
Đáp ứng yêu cầu không sửa list. sorted() tạo list mới, nên codes giữ nguyên thứ tự và cách viết để máy in dùng tiếp (bẫy 3).
Dễ đọc tương đương v1: mã ngắn, ý tưởng rõ.

v1 vẫn được giữ làm bản đối chứng khi kiểm thử: hai hàm phải luôn cho cùng kết quả. Mình đã thử 2.000 lô ngẫu nhiên và cả hai luôn trùng kết quả.

6. Chạy tay trên lô bẫy 2

Lô: ["SPX0009", "SPX0001", "SPX0002", "SPX0009"] (n = 4).

Giải pháp 1
Bước	i	j	So sánh	Kết quả
1	0 (SPX0009)	1 (SPX0001)	SPX0009 = SPX0001?	khác
2	0	2 (SPX0002)	SPX0009 = SPX0002?	khác
3	0	3 (SPX0009)	SPX0009 = SPX0009?	bằng → trả True

Tổng: 3 lần so sánh hai mã. Hàm dừng ngay ở vòng i = 0, không cần xét i = 1, 2. Ở trường hợp xấu nhất với n = 4 sẽ là 4·3/2 = 6 lần so sánh.

Giải pháp 2
Chuẩn hóa (tạo list mới): ["SPX0009", "SPX0001", "SPX0002", "SPX0009"] (không đổi, vì các mã đã viết hoa và không có khoảng trắng).
Sắp xếp: ["SPX0001", "SPX0002", "SPX0009", "SPX0009"]. Hai mã SPX0009 vốn ở hai đầu lô giờ đứng cạnh nhau.
Quét các cặp đứng cạnh nhau:
Bước	k	So sánh	Kết quả
1	0	SPX0001 = SPX0002?	khác
2	1	SPX0002 = SPX0009?	khác
3	2	SPX0009 = SPX0009?	bằng → trả True

Tổng: 3 lần so sánh ở bước quét. Riêng bước sorted() còn tự so sánh để sắp xếp: đếm thực tế trên CPython 3.13 là 8 lần với 4 mã này. Như vậy với n rất nhỏ, v2 không ít phép so sánh hơn v1; lợi thế của nó chỉ rõ khi n lớn.

Cuối cùng, codes vẫn là ['SPX0009', 'SPX0001', 'SPX0002', 'SPX0009'], vì cả hai giải pháp chỉ đọc list.