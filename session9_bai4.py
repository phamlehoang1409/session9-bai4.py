# Input
# Người dùng sẽ nhập:
# Lựa chọn menu chính và menu con
# Mã đơn hàng
# Trạng thái đơn hàng
# Vị trí đơn hàng cần sửa hoặc xóa.
# Dữ liệu nhập vào chủ yếu ở dạng chuỗi
# Output
# Chương trình sẽ hiển thị:
# Danh sách đơn hàng hiện tại
# Thông báo thêm, sửa, xóa thành công
# Thống kê số lượng đơn hàng theo trạng thái
# Thông báo lỗi nếu dữ liệu không hợp lệ
# Thông báo thoát chương trình

order_list = []

while True:
    print("\nHỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    main_choice = input("Nhập lựa chọn: ").strip()

    if main_choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")

            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")

    elif main_choice == "2":
        while True:
            print("\n CẬP NHẬT DANH SÁCH ĐƠN HÀNG")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn: ").strip()

            if sub_choice == "1":
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                new_order = order_code + " - " + order_status

                order_list.append(new_order)

                print("Thêm đơn hàng thành công")

            elif sub_choice == "2":
                position = input("Nhập vị trí cần sửa: ").strip()

                if not position.isdigit():
                    print("Vị trí không hợp lệ")
                    continue

                position = int(position)

                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    order_status = input("Nhập trạng thái mới: ").strip().upper()

                    updated_order = order_code + " - " + order_status

                    order_list[position - 1] = updated_order

                    print("Cập nhật đơn hàng thành công")

            elif sub_choice == "3":
                position = input("Nhập vị trí cần xóa: ").strip()

                if not position.isdigit():
                    print("Vị trí không hợp lệ")
                    continue

                position = int(position)

                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí nà")
                else:
                    removed_order = order_list.pop(position - 1)

                    print("Đã xóa đơn hàng:", removed_order)

            elif sub_choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ")

    elif main_choice == "3":
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        for order in order_list:
            parts = order.split(" - ")

            if len(parts) == 2:
                status = parts[1]

                if status == "PENDING":
                    pending_count += 1

                elif status == "DELIVERING":
                    delivering_count += 1

                elif status == "COMPLETED":
                    completed_count += 1

                elif status == "CANCELLED":
                    cancelled_count += 1
        print("PENDING:", pending_count)
        print("DELIVERING:", delivering_count)
        print("COMPLETED:", completed_count)
        print("CANCELLED:", cancelled_count)
        print("Tổng số đơn hàng:", len(order_list))

    elif main_choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")