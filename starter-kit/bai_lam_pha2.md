# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Ngọc Hiển Vinh
- **Lớp:** CNTT5
- **Link repository:** https://github.com/ngngochienvinh07-crypto/HN-K25-CNTT5_CTDL-GT_H09
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://claude.ai/share/6b2f9838-4a75-43f9-b6e1-e4f32695a06a

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = <bound method LinkedQueue.size of <hang_doi.LinkedQueue object at 0x7f063f737230>>; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = <bound method LinkedQueue.size of <hang_doi.LinkedQueue object at 0x7f063f67d090>>; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = <bound method LinkedQueue.size of <hang_doi.LinkedQueue object at 0x7f063f67d090>>; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = <bound method LinkedQueue.size of <hang_doi.LinkedQueue object at 0x7f063f67d090>>; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = <bound method LinkedQueue.size of <hang_doi.LinkedQueue object at 0x7f063f7ade00>>; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Đúng | |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng | |
| TH4. Mã tiêm chủng không có trong hàng | Đúng | |

Ghi chú: Đúng/Sai ở trên xét riêng `roi_hang`. Dòng `size() = <bound method ...>` xuất hiện ở cả 4 trường hợp là do hàm `size()` của Pha 1 (Mục 4.2) đang viết `return self.size`, không phải lỗi của `roi_hang`.

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Xấu nhất value nằm ở cuối hàng hoặc không có trong hàng nên phải duyệt qua cả n node. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Đã biết node đó và node đứng trước nên chỉ đổi vài con trỏ (`head` hoặc `next`, `tail`) và giảm `_size`, không phụ thuộc n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, `roi_hang` vẫn là O(n). Danh sách liên kết đôi có sẵn con trỏ `prev` giúp gỡ node trong O(1), nhưng bước gỡ vốn đã là O(1), còn bước tìm node theo value vẫn phải duyệt tuần tự O(n).