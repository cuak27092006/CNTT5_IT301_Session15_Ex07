1. Chạy tay mã cũ khi thêm 89 vào [49, 79, 99, 99, 149]

- Ban đầu: thêm tạm 89 vào cuối, j = 4.
- j = 4: so 149 >= 89 đúng, dịch ô 4 sang ô 5, j giảm còn 3.
- j = 3: so 99 >= 89 đúng, dịch ô 3 sang ô 4, j giảm còn 2.
- j = 2: so 99 >= 89 đúng, dịch ô 2 sang ô 3, j giảm còn 1.
- j = 1: so 79 >= 89 sai, dừng vòng dịch.
- Đặt 89 vào ô j + 1 là ô 2. Giá trị trả về là j bằng 1.

2. Chạy tay khi thêm 29 vào [49, 79, 89, 99, 99, 99, 149]

- Vòng dịch lần lượt dịch các ô 6, 5, 4, 3, 2, 1 sang phải rồi j giảm về 0.
- Vì điều kiện là j > 0 nên khi j = 0 vòng dịch dừng ngay, không xét ô 0 là số 49.
- Do đó 49 không bị dịch sang phải, 29 bị đặt vào ô 1 ngay sau 49 và không lên được ô 0.

3. Thêm 99 khi bảng [49, 79, 89, 99, 99, 149] đã có hai món 99

- Mã cũ dịch cả ô 4 và ô 3 sang phải rồi dừng ở j = 2, đặt 99 mới vào ô 3 đứng trước hai món 99 cũ và trả về 2.
- Theo đặc tả, món 99 mới phải đứng sau hai món 99 cũ ở ô 5 và trả về 5.
- Dòng gây khác biệt là điều kiện board[j] >= price trong vòng while; phải đổi thành board[j] > price.

4. Dòng làm vị trí trả về sai và vì sao bảng trống trả về -1

- Dòng return j bị sai; giá mới được đặt vào ô j + 1 nên phải return j + 1.
- Với bảng trống [], sau khi append, len là 1 nên j = 1 - 2 = -1. Vòng while không chạy, giá 59 được đặt vào ô 0 nhưng hàm lại return j là -1.

5. Tổng số lỗi và dữ liệu nhỏ nhất làm lộ từng lỗi

Có 3 lỗi tất cả:
- Lỗi 1: điều kiện j > 0 bỏ qua ô 0. Dữ liệu nhỏ nhất là bảng [2], thêm 1.
- Lỗi 2: điều kiện board[j] >= price dịch cả món cùng giá. Dữ liệu nhỏ nhất là bảng [5], thêm 5.
- Lỗi 3: return j lệch 1 ô. Dữ liệu nhỏ nhất là bảng trống [], thêm 59 sẽ trả về -1.

6. Số phép so sánh ít nhất và nhiều nhất khi chèn vào bảng n món sau khi sửa

- Ít nhất: 1 phép so sánh khi n >= 1, xảy ra khi món mới lớn hơn hoặc bằng món cuối bảng; bảng rỗng n = 0 thì tốn 0 phép so sánh.
- Nhiều nhất: n phép so sánh, xảy ra khi món mới nhỏ hơn mọi món trong bảng nên phải dịch hết n món sang phải.

7. Lợi ích so với thêm vào cuối rồi gọi lại Insertion sort cho cả bảng

- Gọi lại Insertion sort cho cả bảng n + 1 món phải kiểm tra lại n - 1 phần tử đã xếp sẵn rồi mới chèn món mới, nên tốn ít nhất n và nhiều nhất 2n - 1 phép so sánh.
- Chèn một lượt bỏ qua phần kiểm tra lại đó, nên ít nhất chỉ tốn 1 phép so sánh và nhiều nhất n phép so sánh, tiết kiệm n - 1 phép so sánh mỗi lần chèn.

8. Năm bộ dữ liệu thử và kết quả thật

1. Bảng trống [] thêm 59: mong đợi [59] vị trí 0; kết quả thật [59] vị trí 0.
2. Giá rẻ nhất [49, 79, 99] thêm 29: mong đợi [29, 49, 79, 99] vị trí 0; kết quả thật [29, 49, 79, 99] vị trí 0.
3. Giá đắt nhất [49, 79, 99] thêm 199: mong đợi [49, 79, 99, 199] vị trí 3; kết quả thật [49, 79, 99, 199] vị trí 3.
4. Giá trùng [49, 79, 99, 99, 149] thêm 99: mong đợi [49, 79, 99, 99, 99, 149] vị trí 4; kết quả thật [49, 79, 99, 99, 99, 149] vị trí 4.
5. Giá ở giữa [49, 79, 99, 99, 149] thêm 89: mong đợi [49, 79, 89, 99, 99, 149] vị trí 2; kết quả thật [49, 79, 89, 99, 99, 149] vị trí 2.
