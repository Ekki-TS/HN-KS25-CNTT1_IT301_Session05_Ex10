"""Hàng chờ đơn GrabFood tại bếp trung tâm, cố định số chỗ."""


class KitchenQueue:
    """Hàng chờ đơn có tối đa capacity đơn; đơn vào trước được nấu trước."""

    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._data = [None] * capacity        # vùng lưu trữ cố định, không thêm bớt ô
        self._head = 0                        # chỉ số ô của đơn đứng đầu hàng
        self._size = 0                        # số đơn đang chờ

    def size(self):
        """Số đơn đang chờ."""
        return self._size

    def is_full(self):
        """True nếu đã đủ capacity đơn."""
        return self._size == len(self._data)

    def enqueue(self, code):
        """Thêm đơn vào cuối hàng; trả True, hoặc False nếu hàng đã đầy."""
        if self.is_full():
            return False
        # ô ghi = (đầu hàng + số đơn) chia lấy dư theo sức chứa: hết mảng thì quay về ô 0
        self._data[(self._head + self._size) % len(self._data)] = code
        self._size += 1
        return True

    def dequeue(self):
        """Lấy và xóa đơn đứng đầu; hàng rỗng trả None. O(1), không dịch phần tử."""
        if self._size == 0:
            return None
        code = self._data[self._head]
        self._data[self._head] = None         # bỏ tham chiếu để không giữ đối tượng thừa
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        return code

    def peek(self):
        """Đơn đứng đầu mà không xóa; rỗng trả None."""
        if self._size == 0:
            return None
        return self._data[self._head]

    def to_list(self):
        """List các đơn từ đầu hàng tới cuối hàng."""
        capacity = len(self._data)
        return [self._data[(self._head + i) % capacity] for i in range(self._size)]


if __name__ == "__main__":
    q = KitchenQueue(3)
    print("Thêm 4 đơn:", [q.enqueue(c) for c in ("GF1", "GF2", "GF3", "GF4")])
    print("Nấu:", q.dequeue(), "| đầu hàng:", q.peek(), "| hàng:", q.to_list())
    print("Thêm GF5:", q.enqueue("GF5"), "| hàng:", q.to_list(), "| đầy:", q.is_full())
    print("Nấu hết:", [q.dequeue() for _ in range(4)], "| còn:", q.size())
    big = KitchenQueue(50)
    served = 0
    for k in range(200000):
        big.enqueue(f"GF{k}")
        if big.size() > 40:
            big.dequeue()
            served += 1
    print("200.000 đơn, đã nấu:", served, "| đang chờ:", big.size(), "| đầu hàng:", big.peek())