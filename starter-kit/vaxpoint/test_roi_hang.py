"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("VX-111")
    q.enqueue("VX-222")
    q.enqueue("VX-333")
    assert q.roi_hang("VX-333") == True
    assert q.tail.value == "VX-222"
    q.enqueue("VX-444")
    assert q.to_list() == ["VX-111", "VX-222", "VX-444"]


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("VX-111")
    q.enqueue("VX-222")
    assert q.roi_hang("VX-111") == True
    assert q.to_list() == ["VX-222"]
    assert q.dequeue() == "VX-222"