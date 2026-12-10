
"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ").strip()
        if choice == "1":
            try:
                k_text = input("Nhập số thông báo muốn xem: ")
                notices = latest(feed, k_text)
                if not notices:
                    print("Bảng thông báo đang trống.")
                else:
                    for i, notice in enumerate(notices, 1):
                        print(f"{i}. {notice}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            try:
                content = input("Nhập nội dung thông báo: ")
                push(feed, content)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                i_text = input("Nhập thứ tự thông báo: ")
                notice = notice_at(feed, i_text)
                position = int(i_text.strip())
                print(f"{position}. {notice}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("1. So sánh thêm vào đầu")
            print("2. So sánh đọc theo vị trí")
            sub_choice = input("Nhập lựa chọn: ").strip()
            if sub_choice == "1":
                rows = bench_front(FRONT_SIZES)
                print("n | List (ms) | Danh sách liên kết (ms)")
                for n, list_ms, feed_ms in rows:
                    print(f"{n} | {list_ms:.3f} | {feed_ms:.3f}")
            elif sub_choice == "2":
                rows = bench_index(INDEX_SIZES)
                print("n | List (ms) | Danh sách liên kết (ms)")
                for n, list_ms, feed_ms in rows:
                    print(f"{n} | {list_ms:.3f} | {feed_ms:.3f}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break
        elif choice == "":
            print("Lựa chọn không hợp lệ.")
        elif not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
