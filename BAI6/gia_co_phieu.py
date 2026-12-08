"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    error_message = "Giá phải là số nguyên từ 1.000 đến 10.000.000"
    cleaned = text.strip() if isinstance(text, str) else str(text).strip()
    if not (cleaned.isascii() and cleaned.isdigit()):
        raise ValueError(error_message)

    price = int(cleaned)
    if price < 1000 or price > 10_000_000:
        raise ValueError(error_message)

    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if not prices or k <= 0:
        return ([], None)

    recent_prices = prices[-k:]
    average_price = sum(recent_prices) // len(recent_prices)
    return (recent_prices, average_price)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    price_iter = iter(prices)
    min_price = next(price_iter, None)
    if min_price is None:
        return None

    min_day = 1
    best_profit = 0
    best_buy = 0
    best_sell = 0

    # Duyệt một lượt từ phiên thứ 2; chỉ cập nhật giá thấp nhất khi nhỏ hơn hẳn để giữ phiên mua sớm nhất,
    # và chỉ cập nhật lãi tốt nhất khi lớn hơn hẳn để giữ phiên bán sớm nhất.
    for day, price in enumerate(price_iter, start=2):
        if price < min_price:
            min_price = price
            min_day = day
        else:
            profit = price - min_price
            if profit > best_profit:
                best_profit = profit
                best_buy = min_day
                best_sell = day

    if best_profit <= 0:
        return None
    return (best_buy, best_sell, best_profit)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for size in sizes:
        prices = make_big_prices(size)
        total_seconds = timeit.timeit(lambda: best_trade(prices), number=number)
        avg_ms = (total_seconds / number) * 1000
        list_bytes = sys.getsizeof(prices)
        results.append((size, avg_ms, list_bytes))
    return results
