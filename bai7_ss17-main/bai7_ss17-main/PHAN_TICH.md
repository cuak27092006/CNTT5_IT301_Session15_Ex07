**1. Chạy mã cũ khi thêm 89 vào [49, 79, 99, 99, 149]**

149 và hai số 99 được dịch sang phải. Vòng lặp dừng tại 79, chèn 89 vào vị trí 2 nhưng hàm trả về j = 1, bị lệch 1 vị trí.

**2. Thêm 29 vào [49, 79, 89, 99, 99, 99, 149]**

Vòng lặp chỉ chạy khi j > 0 nên bỏ qua ô 0. Vì vậy 29 được chèn sau 49 thay vì đứng đầu bảng.

**3. Thêm 99 vào bảng đã có hai món 99**

Điều kiện `board[j] >= price` khiến món 99 mới đứng trước hai món cùng giá. Cần đổi thành `board[j] > price` để món mới đứng sau các món cũ.

**4. Lỗi vị trí trả về và bảng trống**

- `return j` sai vì phần tử được chèn vào ô j + 1. Cần trả về `j + 1`.
- Bảng trống trả về -1 do j = -1, dù giá mới đã được chèn vào ô 0.

**5. Tổng số lỗi và dữ liệu kiểm thử nhỏ nhất**

Có 3 lỗi:
- Điều kiện `j > 0`: bảng [2], thêm 1.
- Điều kiện `board[j] >= price`: bảng [5], thêm 5.
- `return j`: bảng [], thêm 59.

**6. Số phép so sánh khi chèn vào bảng n món**

- Ít nhất: 1 lần nếu n ≥ 1; bảng rỗng là 0.
- Nhiều nhất: n lần nếu phải dịch toàn bộ phần tử.

**7. Lợi ích so với chạy lại Insertion Sort**

Chèn trực tiếp chỉ tốn 1 đến n phép so sánh, trong khi chạy lại Insertion Sort tốn n đến 2n - 1 phép. Cách chèn trực tiếp tiết kiệm ít nhất n - 1 phép so sánh.

**8. Năm bộ dữ liệu kiểm thử**

- Bảng [] thêm 59 → [59], vị trí 0.
- [49, 79, 99] thêm 29 → [29, 49, 79, 99], vị trí 0.
- [49, 79, 99] thêm 199 → [49, 79, 99, 199], vị trí 3.
- [49, 79, 99, 99, 149] thêm 99 → [49, 79, 99, 99, 99, 149], vị trí 4.
- [49, 79, 99, 99, 149] thêm 89 → [49, 79, 89, 99, 99, 149], vị trí 2.
