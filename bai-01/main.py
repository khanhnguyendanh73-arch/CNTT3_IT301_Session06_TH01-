"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    drug_list = shelf.items()
    for i, drug in enumerate(drug_list, start=1):
        print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            quantity_input = input("Số hộp: ")
            try:
                action, drug = receive(shelf, code, name, quantity_input)
                if action == "thêm":
                    print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")
                else:
                    print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            code = input("Mã thuốc: ")
            before_checks = shelf.checks
            found_index = shelf.find(code)
            check_in = shelf.checks - before_checks
            if found_index is not None:
                drug = shelf.get(found_index)
                print(f"Vị trí {found_index}: {drug[1]}, còn {drug[2]} hộp (so sánh {check_in} mã).")
            else:
                print(f"Không có thuốc này (so sánh {check_in} mã).")
        elif choice == "4":
            code = input("Mã thuốc: ")
            quantity_input = input("Số hộp: ")
            try:
                drug = sell(shelf, code, quantity_input)
                print(f"Đã bán {drug[0]}: còn {drug[2]} hộp.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            break


if __name__ == "__main__":
    main()
