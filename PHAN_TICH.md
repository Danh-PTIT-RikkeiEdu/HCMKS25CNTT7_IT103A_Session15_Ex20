# Phân tích và thiết kế: xếp chuỗi đơn chờ đóng gói

## 1. Input / Output của sort_by_time

- Đầu vào: không nhận tham số (tác động trực tiếp lên các nút của self.head, self.tail, self.size).
- Đầu ra: trả về số nguyên là số phép so sánh thời gian giữa các nút; đồng thời sắp xếp lại các nút theo minutes tăng dần.
- Trong các bẫy:
  - Chuỗi rỗng hoặc 1 nút: trả về 0, giữ nguyên head, tail.
  - Cùng số phút: giữ nguyên thứ tự đến trước (ổn định).
  - Đã xếp n nút: đúng n - 1 phép so sánh.
  - Không tạo nút mới, cập nhật đúng tail và tail.next = None.

## 2. Insertion sort trên danh sách liên kết: giải thuật từng bước và lưu đồ

Trên danh sách liên kết đơn không đi lùi được, thay vì dịch từng phần tử sang phải như trên list, ta chỉ cần tách nút đang xét (curr) ra khỏi chuỗi và dò từ head tới trước nút đứng cuối đoạn đã xếp (sorted_tail) để nối lại con trỏ next vào đúng chỗ.

Giải thuật từng bước:
- B1: Nếu chuỗi rỗng hoặc có 1 nút thì trả về 0.
- B2: Đặt sorted_tail = head, comparisons = 0.
- B3: Khi sorted_tail.next khác None, lấy curr = sorted_tail.next. So sánh curr.minutes với sorted_tail.minutes (cộng 1 vào comparisons).
- B4: Nếu curr.minutes >= sorted_tail.minutes thì giữ nguyên vị trí và dời sorted_tail = curr.
- B5: Ngược lại, tách curr (sorted_tail.next = curr.next), rồi dò từ head (nếu nhỏ hơn head thì chèn lên đầu, không thì tìm prev sao cho prev.next.minutes > curr.minutes) để nối curr vào.
- B6: Lặp lại B3-B5 tới hết chuỗi, gán tail = sorted_tail và trả về comparisons.

Lưu đồ:

    [curr = sorted_tail.next]
             |
    [curr >= sorted_tail?] --Đúng--> [sorted_tail = curr]
             | Sai
    [Tách curr, tìm chỗ từ head tới sorted_tail và nối lại]

## 3. Đạt n − 1 phép so sánh với chuỗi đã xếp

Nếu mỗi lần đều dò lại từ head để chèn curr thì ngay cả khi chuỗi đã xếp sẵn vẫn phải duyệt 1 + 2 + ... + (n - 1) = n(n - 1)/2 phép so sánh. Bằng cách so sánh curr với sorted_tail trước, nếu curr.minutes >= sorted_tail.minutes thì đi tiếp luôn không cần quay về head, nên chuỗi đã xếp n nút chỉ tốn đúng n - 1 phép so sánh.

## 4. Chạy tay ví dụ

Ví dụ: LZ101 (30), LZ102 (10), LZ103 (45), LZ104 (10), LZ105 (20):

| Nút lấy ra | Chuỗi đã xếp sau bước | Số phép so sánh |
|---|---|---|
| Ban đầu | LZ101(30) | 0 |
| LZ102(10) | LZ102(10) -> LZ101(30) | 2 |
| LZ103(45) | LZ102(10) -> LZ101(30) -> LZ103(45) | 1 |
| LZ104(10) | LZ102(10) -> LZ104(10) -> LZ101(30) -> LZ103(45) | 3 |
| LZ105(20) | LZ102(10) -> LZ104(10) -> LZ105(20) -> LZ101(30) -> LZ103(45) | 4 |

Tổng cộng: 10 phép so sánh.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Chuỗi rỗng [] | 0 phép, head=None, tail=None | 0 phép, head=None, tail=None |
| 1 nút [(A, 1)] | 0 phép, head is tail | 0 phép, head is tail |
| Đã xếp 4 nút (1, 2, 3, 4) | 3 phép so sánh | 3 phép so sánh |
| Cùng phút [(A, 30), (B, 10), (C, 45), (D, 10), (E, 20)] | B, D, E, A, C (B trước D) | B, D, E, A, C |
| Thêm (D, 5) sau khi xếp [(A, 30), (B, 50), (C, 10)] | tail là B, thêm D nối cuối rồi xếp lại về đầu | Đúng |
| 3.000 nút đã xếp + (LZ9999, 1500) | Dưới 0,5 giây và dưới 10.000 phép | Xong trong ~0.0002s, 4.501 phép |

## 6. Độ phức tạp

- Thời gian: Tốt nhất O(n) khi chuỗi đã xếp hoặc gần xếp xong; xấu nhất O(n mũ 2) khi chuỗi xếp ngược hoàn toàn.
- Bộ nhớ phụ: O(1) vì chỉ dùng vài biến con trỏ (head, sorted_tail, curr, prev), không tạo list hay nút mới.

## 7. Nghiên cứu mở rộng

Trong thực tế, thuật toán hay dùng để xếp danh sách liên kết là Merge sort (sắp xếp trộn, học ở Session 17) vì chỉ cần cắt đôi bằng hai con trỏ và nối lại các nút trong O(n log n) mà không cần truy cập theo chỉ số (do danh sách liên kết không có O(1) theo chỉ số như list, mỗi lần gọi get(i) tốn O(n)).

Kết quả đo nghien_cuu.py (Python 3.15.2, MSI GF65):
- 3.000 nút gần xếp: Nối nút trực tiếp mất 0.00018 giây; chép ra list dùng sort mất 0.00029 giây.
- 3.000 nút xáo trộn: Nối nút trực tiếp mất 0.10240 giây; chép ra list dùng sort mất 0.00071 giây.
- Bộ nhớ phụ: Nối nút trực tiếp là O(1); chép ra list 3.001 nút tốn thêm 24.064 byte (O(n)) cho mảng con trỏ.

Kết luận gửi nhóm: Khi chuỗi gần xếp xong (chỉ vài đơn mới chen vào) hoặc bị cấm tốn bộ nhớ phụ thì giữ cách nối lại nút trực tiếp vì vừa nhanh hơn vừa tốn O(1) bộ nhớ; khi dữ liệu xáo trộn hoàn toàn và kích thước lớn mà bộ nhớ cho phép thì có thể chép con trỏ ra list để dùng Timsort O(n log n) hoặc dùng Merge sort cho danh sách liên kết.

Nguồn đã đọc:

1. Google AI
