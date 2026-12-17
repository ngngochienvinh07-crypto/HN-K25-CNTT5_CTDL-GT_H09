"""Mục 4.1: các hàm có sẵn của hệ thống trung tâm VaxPoint. Không sửa file này.

Mỗi khách tiêm là một dict, ví dụ {"ma_tiem": "VX-305", "vac_xin": "Cúm", "tuoi": 25}.
n là số khách tiêm trong danh sách.
"""


def tim_khach_tiem(ds_khach_tiem, ma_tiem):
    """Trả về chỉ số của khách tiêm có mã tiêm chủng ma_tiem, không có thì trả None."""
    for i in range(len(ds_khach_tiem)):
        if ds_khach_tiem[i]["ma_tiem"] == ma_tiem:
            return i
    return None


def loc_trung(ds_khach_tiem):
    """Trả về list mã tiêm chủng, bỏ các mã tiêm chủng bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for khach_tiem in ds_khach_tiem:
        if khach_tiem["ma_tiem"] not in ket_qua:
            ket_qua.append(khach_tiem["ma_tiem"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng khách tiêm ở đầu danh sách chờ vào phòng tiêm cho đến khi hết khách tiêm."""
    da_goi = []
    while len(ds_cho) > 0:
        khach_tiem = ds_cho.pop(0)
        da_goi.append(khach_tiem["ma_tiem"])
    return da_goi
