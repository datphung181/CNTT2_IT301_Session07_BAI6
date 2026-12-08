"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def handle_add_price(prices):
    """Xử lý chức năng 1: nhập và thêm giá phiên mới."""
    text = input("Giá đóng cửa (đồng): ")
    try:
        total_sessions = add_price(prices, text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm phiên {total_sessions}.")


def handle_recent_average(prices):
    """Xử lý chức năng 2: xem k phiên gần nhất và giá trung bình."""
    k_text = input("Số phiên: ").strip()
    if not (k_text.isascii() and k_text.isdigit()):
        print("Lỗi: Số phiên phải là số nguyên dương")
        return

    k = int(k_text)
    if k <= 0:
        print("Lỗi: Số phiên phải là số nguyên dương")
        return

    recent_prices, average_price = recent_average(prices, k)
    if average_price is None:
        print("Chưa có dữ liệu phiên nào.")
        return

    formatted_prices = ", ".join(money(price) for price in recent_prices)
    print(formatted_prices)
    print(f"Trung bình {len(recent_prices)} phiên: {money(average_price)}")


def handle_best_trade(prices):
    """Xử lý chức năng 3: tìm thời điểm mua bán tốt nhất trong quá khứ."""
    result = best_trade(prices)
    if result is None:
        print("Không có cách mua bán nào có lãi.")
        return

    buy_day, sell_day, profit = result
    print(f"Mua phiên {buy_day}, bán phiên {sell_day}: lãi {money(profit)} mỗi cổ phiếu.")


def handle_benchmark():
    """Xử lý chức năng 4: đo hiệu năng thời gian và bộ nhớ list giá."""
    rows = benchmark(SIZES)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for size, elapsed_ms, list_bytes in rows:
        if prev_ms is None:
            print(f"{size} | {elapsed_ms:.2f} | {list_bytes}")
        else:
            ratio = elapsed_ms / prev_ms if prev_ms > 0 else 0.0
            print(f"{size} | {elapsed_ms:.2f} (x{ratio:.1f}) | {list_bytes}")
        prev_ms = elapsed_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            handle_add_price(prices)
        elif choice == "2":
            handle_recent_average(prices)
        elif choice == "3":
            handle_best_trade(prices)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
