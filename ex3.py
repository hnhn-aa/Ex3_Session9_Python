order_list = ["GE001", "GE002", "GE003"]

choice = ""
while choice != "4":
    choice = input('''
        ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
        1. Hiển thị danh sách đơn hàng
        2. Thêm đơn hàng mới
        3. Xóa đơn hàng theo mã
        4. Thoát chương trình
    ''')
    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
                continue
            print("Danh sách đơn hàng hiện tại: ")
            for index, value in enumerate(order_list):
                print(f"{index + 1}. {value}")
        case "2":
            input_new_product_id = input("Nhập mã đơn hàng mới: ")
            new_product_id = input_new_product_id.strip().upper()
            order_list.append(new_product_id)
        case "3":
            input_product_need_delete = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if input_product_need_delete in order_list:
                order_list.remove(input_product_need_delete)
                print(f"Đã xóa đơn hàng {input_product_need_delete} thành công")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa")
        case "4":
            print("Thoát chương trình.")
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại")
