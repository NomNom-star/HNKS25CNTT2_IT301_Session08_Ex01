"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post.

Hàng chờ là danh sách liên kết đơn có head (khách được gọi tiếp theo) và tail (khách vừa lấy số).
Mỗi node giữ một số thứ tự dạng "VP001". Không dùng list Python để lưu hàng chờ.
"""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Có sẵn. Chuỗi dạng "VP001 -> VP002 -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        """Thêm value vào cuối danh sách."""
        new_node = Node(value)

        # Danh sách rỗng: node mới đồng thời là head và tail.
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove_first(self):
        """Lấy giá trị ở head; nếu rỗng thì báo IndexError."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)

        value = self.head.value
        self.head = self.head.next

        # Nếu vừa lấy node cuối cùng, danh sách trở thành rỗng.
        if self.head is None:
            self.tail = None

        return value

    def count(self):
        """Đếm số node bằng cách duyệt danh sách."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        """Tìm vị trí từ 0 của node đầu tiên có value."""
        index = 0
        current = self.head

        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1

        return None

    def remove(self, value):
        """Xóa node đầu tiên có value; trả True nếu xóa được."""
        if self.head is None:
            return False

        # Xóa node đầu danh sách.
        if self.head.value == value:
            self.remove_first()
            return True

        previous = self.head
        current = self.head.next

        while current is not None:
            if current.value == value:
                previous.next = current.next

                # Xóa tail thì tail phải lùi về node đứng trước.
                if current is self.tail:
                    self.tail = previous

                return True

            previous = current
            current = current.next

        return False


def take_ticket(line):
    """Cấp số mới, không dùng lại số đã cấp trước đó."""
    line.issued += 1
    ticket = "VP" + str(line.issued).zfill(3)
    line.add_last(ticket)
    return ticket


def make_line():
    """Có sẵn. Hàng chờ mẫu: đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    """Chuẩn hóa số thứ tự và kiểm tra định dạng VP cùng 3 chữ số."""
    ticket = str(text).strip().upper()

    if (len(ticket) != 5 or ticket[:2] != "VP"
            or not ticket[2:].isdigit()):
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")

    return ticket


def call_next(line):
    """Gọi khách đầu hàng; hàng trống sẽ phát sinh IndexError."""
    return line.remove_first()


def position(line, text):
    """Trả vị trí từ 1 của khách trong hàng chờ."""
    ticket = normalize(text)
    index = line.find(ticket)

    if index is None:
        raise ValueError("Không có số " + ticket + " trong hàng chờ")

    return index + 1


def leave(line, text):
    """Xóa khách khỏi hàng chờ và trả về số đã chuẩn hóa."""
    ticket = normalize(text)

    if not line.remove(ticket):
        raise ValueError("Không có số " + ticket + " trong hàng chờ")

    return ticket
