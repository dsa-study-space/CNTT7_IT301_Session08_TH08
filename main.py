"""Chương trình menu dòng lệnh quầy thu ngân Co.opmart. Chạy: python main.py"""
from quay_thu_ngan import make_store, join, serve, merge_v1, merge_v2, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print(f"Quầy 1: {store.lanes[0].to_text()}")
            print(f"Quầy 2: {store.lanes[1].to_text()}")
        elif choice == "2":
            lane_text = input("Quầy: ").strip()
            try:
                number = join(store, lane_text)
                print(f"Khách số {number} vào quầy {lane_text}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            method = input("Chọn giải pháp (1 hoặc 2): ").strip()
            if method == "1":
                moved = merge_v1(store.lanes[0], store.lanes[1])
                print(f"Đã chuyển {moved} khách sang quầy 1.")
            elif method == "2":
                moved = merge_v2(store.lanes[0], store.lanes[1])
                print(f"Đã chuyển {moved} khách sang quầy 1.")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "4":
            lane_text = input("Quầy: ").strip()
            try:
                number = serve(store, lane_text)
                print(f"Quầy {lane_text} phục vụ khách số {number}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark(SIZES):
                print(f"{n} | {ms1:.2f} | {ms2:.2f}")
        elif choice == "6":
            print("Co.opmart cảm ơn quý khách!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
