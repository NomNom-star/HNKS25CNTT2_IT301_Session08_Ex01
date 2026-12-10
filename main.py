"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post. Chạy: python main.py"""
from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in thông báo."""
    line = make_line()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            # Kết thúc an toàn nếu đầu vào đã hết.
            print("Bưu cục đóng cửa. Hẹn gặp lại!")
            break

        if choice == "1":
            print(line.to_text())
            print("Đang chờ: " + str(line.count()) + " khách")

        elif choice == "2":
            ticket = take_ticket(line)
            ahead = line.count() - 1
            print("Đã cấp số " + ticket + ". Phía trước có "
                  + str(ahead) + " khách.")

        elif choice == "3":
            try:
                ticket = call_next(line)
                print("Mời khách số " + ticket + " đến quầy.")
            except IndexError:
                print("Không còn khách trong hàng chờ.")

        elif choice == "4":
            ticket_input = input("Nhập số thứ tự: ")
            try:
                ticket = ticket_input.strip().upper()
                ticket_position = position(line, ticket_input)
                print(ticket + " đang ở vị trí " + str(ticket_position)
                      + ", còn " + str(ticket_position - 1)
                      + " khách phía trước.")
            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "5":
            ticket_input = input("Nhập số thứ tự khách bỏ về: ")
            try:
                ticket = leave(line, ticket_input)
                print("Khách số " + ticket + " đã rời hàng chờ.")
            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "6":
            print("Bưu cục đóng cửa. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
