"""Mục 4.3 và 4.4: danh sách lịch tiêm trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichTiem:
    def __init__(self):
        self.ds_tiem = []              # mã tiêm chủng theo thứ tự đặt trong lịch tiêm
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_tiem(self, ma_tiem):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã tiêm chủng vào cuối danh sách, ghi ("dat", ma_tiem).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        
        # HOAN_THIEN (Mục 4.4)
        if ma_tiem in self.ds_tiem:
            raise ValueError()
        self.ds_tiem.append(ma_tiem)
        self._lich_su.push(("dat", ma_tiem))
        
    def huy_tiem(self, ma_tiem):
        """Huỷ lần xuất hiện đầu tiên của ma_tiem, ghi ("huy", ma_tiem, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        # HOAN_THIEN
        pass

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã tiêm chủng.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        # HOAN_THIEN
        pass

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_tiem (không gọi dat_tiem, huy_tiem),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã tiêm chủng. _lam_lai rỗng thì trả None."""
        # HOAN_THIEN
        pass
