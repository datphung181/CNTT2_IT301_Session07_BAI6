# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu | Chuỗi lựa chọn (`str`: `"1"`–`"5"`) | Chạy chức năng tương ứng (hoặc thoát với `"5"`). | Nhập ngoài `"1"`–`"5"` (ví dụ `"x"`, `""`, `"6"`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Thêm giá phiên mới | Chuỗi giá đóng cửa (`str`, chuyển sang `int` trong `[1.000, 10.000.000]`) | `Đã thêm phiên <n>.` (với `<n>` là tổng số phiên sau khi thêm) | Ngoài khoảng `[1.000, 10.000.000]` (ví dụ `500`, `10000001`, `-5000`) hoặc không phải số nguyên (`"1.5"`, `"abc"`, `""`): `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| 2. Xem k phiên gần nhất | Chuỗi số phiên `k` (`str`, chuyển sang số nguyên dương `int > 0`) | Dòng 1: danh sách giá định dạng `xxx.xxxđ` cách nhau bởi `, `<br>Dòng 2: `Trung bình <số phiên thực tế> phiên: <giá trung bình>đ` (làm tròn xuống `//`) | `k <= 0` hoặc không phải số nguyên dương (`"0"`, `"-3"`, `"abc"`, `""`): `Lỗi: Số phiên phải là số nguyên dương`<br>`k > len(prices)`: lấy toàn bộ danh sách và tính trung bình theo `len(prices)`<br>Danh sách rỗng: `Chưa có dữ liệu phiên nào.` |
| 3. Thời điểm mua bán tốt nhất trong quá khứ | Không cần nhập thêm (dùng danh sách `prices` hiện có) | `Mua phiên <a>, bán phiên <b>: lãi <tiền>đ mỗi cổ phiếu.` (cùng lãi ưu tiên bán sớm nhất, rồi mua sớm nhất) | Danh sách rỗng, có 1 phiên, hoặc giá giảm/không đổi (không có lãi `> 0`): `Không có cách mua bán nào có lãi.` |
| 4. Đo hiệu năng | Không cần nhập thêm (dùng bộ kích thước `50.000`, `100.000`, `200.000`) | Bảng gồm `n \| best_trade (ms) \| getsizeof list giá (byte)`, các dòng sau kèm hệ số tăng thời gian `(x...)` | Dùng `make_big_prices(n)` độc lập, không ảnh hưởng dữ liệu phiên hiện tại; thuật toán $O(n)$ tránh treo máy khi dữ liệu lớn |
| 5. Thoát | Chọn `"5"` | `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` rồi kết thúc vòng lặp | Thoát an toàn, kể cả khi gặp `EOFError` |

## 2. Luồng chương trình

1. Khởi tạo danh sách giá mẫu `prices = make_prices()` (10 phiên đầu của FPT).
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 5 chức năng.
   - Đọc lựa chọn người dùng (loại bỏ khoảng trắng hai đầu). Nếu gặp `EOFError` thì thoát vòng lặp.
   - Rẽ nhánh theo lựa chọn:
     - `"1"`: Nhập chuỗi giá -> gọi `add_price(prices, text)` -> nếu thành công in `Đã thêm phiên <n>.`; nếu phát sinh `ValueError` in `Lỗi: <thông báo>`.
     - `"2"`: Nhập chuỗi `k` -> kiểm tra số nguyên dương -> nếu sai in `Lỗi: Số phiên phải là số nguyên dương`; nếu đúng gọi `recent_average(prices, k)` -> in các giá gần nhất và dòng `Trung bình <m> phiên: <giá>đ`.
     - `"3"`: Gọi `best_trade(prices)` -> nếu trả về `None` in `Không có cách mua bán nào có lãi.`; ngược lại in `Mua phiên <a>, bán phiên <b>: lãi <tiền>đ mỗi cổ phiếu.`.
     - `"4"`: Gọi `benchmark((50000, 100000, 200000))` -> in tiêu đề và từng dòng số đo thời gian (ms), tỉ lệ tăng so với mốc trước, và `sys.getsizeof` (byte).
     - `"5"`: In thông điệp lưu ý & tạm biệt, sau đó `break` kết thúc chương trình.
     - Khác: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | $\frac{n(n-1)}{2}$ cặp $(b, s)$ để tính lãi và so sánh với lãi lớn nhất | Thời gian $O(n^2)$, bộ nhớ phụ $O(1)$ | Khoảng $1{,}25 \times 10^{11}$ phép thử; trong Python mất hàng nghìn giây (nhiều giờ), quá giới hạn 1 giây |
| Một lượt | Duyệt $n - 1$ phần tử từ phiên 2; mỗi bước tối đa 2 phép so sánh (`price < min_price`, `profit > best_profit`), tức $\le 2(n - 1)$ | Thời gian $O(n)$, bộ nhớ phụ $O(1)$ | Dựa trên 200.000 phiên mất ~43,26 ms, 500.000 phiên mất khoảng $43{,}26 \times 2{,}5 \approx 108\text{ ms}$ (~0,11 giây), đạt yêu cầu dưới 1 giây |

Chạy tay trên 10 phiên mẫu (`[97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500đ | Phiên 1 (97.500đ) | Chưa có (`None`) |
| 2 | 98.200đ | Phiên 1 (97.500đ) | 700đ (mua 1, bán 2) |
| 3 | 96.800đ | Phiên 3 (96.800đ) | 700đ (mua 1, bán 2) |
| 4 | 95.400đ | Phiên 4 (95.400đ) | 700đ (mua 1, bán 2) |
| 5 | 99.100đ | Phiên 4 (95.400đ) | 3.700đ (mua 4, bán 5) |
| 6 | 101.300đ | Phiên 4 (95.400đ) | 5.900đ (mua 4, bán 6) |
| 7 | 100.200đ | Phiên 4 (95.400đ) | 5.900đ (mua 4, bán 6) |
| 8 | 102.800đ | Phiên 4 (95.400đ) | 7.400đ (mua 4, bán 8) |
| 9 | 101.900đ | Phiên 4 (95.400đ) | 7.400đ (mua 4, bán 8) |
| 10 | 103.500đ | Phiên 4 (95.400đ) | 8.100đ (mua 4, bán 10) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14.5 (64-bit), Windows 11, CPU Intel64.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 10.68 | 444.376 |
| 100.000 | 20.78 (x1.9) | 800.984 |
| 200.000 | 43.26 (x2.1) | 1.624.056 |

Nhận xét khi `n` gấp đôi:
- **Thời gian chạy `best_trade`**: từ 50.000 lên 100.000 tăng ~1,95 lần (hiển thị `x1.9`), từ 100.000 lên 200.000 tăng ~2,08 lần (hiển thị `x2.1`), khớp với độ phức tạp tuyến tính $O(n)$.
- **Kích thước `getsizeof(prices)`**: từ 444.376 lên 800.984 byte (tăng ~1,80 lần) và lên 1.624.056 byte (tăng ~2,03 lần); mức tăng xấp xỉ 2 lần (có chênh nhẹ do chiến lược cấp phát dư bộ nhớ *overallocation* của `list` khi tạo bằng list comprehension/append).
- **`getsizeof` của list giá có tính bộ nhớ của các số bên trong không?**: **Không**. Trong CPython, `sys.getsizeof(list)` chỉ tính phần header của đối tượng `list` (56 byte trên bản 64-bit) và mảng con trỏ 8 byte/phần tử trỏ tới từng phần tử (khoảng $200.000 \times 8 = 1.600.000$ byte), chứ không đệ quy cộng kích thước các đối tượng `int` nằm bên trong (~28 byte cho mỗi số nguyên).
