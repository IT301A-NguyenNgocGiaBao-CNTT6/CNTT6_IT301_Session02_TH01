"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng; danh sách rỗng in "Danh sách đơn đang trống."."""
    if not orders:
        print("Danh sách đơn đang trống.")
        return
    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")
    order_count, total_amount = total_cod(orders)
    print(f"Tổng: {order_count} đơn, thu hộ {money(total_amount)}")


def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    try:
        new_order = add_order(orders, code, name, district, cod_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
    else:
        print(f"Đã thêm đơn {new_order[0]}. Hiện có {len(orders)} đơn.")


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    code = input("Nhập mã đơn: ")
    order, comparisons = find_order(orders, code)
    if order is not None:
        print(f"Tìm thấy: {format_order(order)} (đã so sánh {comparisons} mã).")
    else:
        print(f"Không tìm thấy đơn {code.strip().upper()} (đã so sánh {comparisons} mã).")


def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    district = input("Nhập tên quận: ")
    clean_district = district.strip()
    if not clean_district:
        print("Lỗi: Quận không được để trống")
        return
    matched_count = count_by_district(orders, clean_district)
    print(f"Quận {clean_district} có {matched_count} đơn.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()
    actions = {
        "1": show_orders,
        "2": add_menu,
        "3": find_menu,
        "4": district_menu,
    }
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        action = actions.get(choice)
        if action is None:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        action(orders)


if __name__ == "__main__":
    main()
