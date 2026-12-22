# Phân tích và thiết kế: thứ tự lấy hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `priority_rank` | str | 0, 1, 2 | Chuẩn hóa hoa thường và khoảng trắng, sai trả -1 |
| `time_to_minutes` | str | Số phút từ 0 giờ | Sai dạng hoặc ngoài phạm vi trả -1 |
| `dispatch_order` | list tuple | list chuỗi đã xếp | Đơn sai đưa xuống cuối, rỗng trả ["Không có đơn"], không sửa nguồn |

## 2. Dữ liệu dùng để so sánh hai đơn

Mỗi đơn hợp lệ tạo khóa tuple (hạng ưu tiên, số phút, mã đơn)

Mã giả: key = (priority_rank(label), time_to_minutes(text), code), so sánh key1 > key2 theo thứ tự từng trường

## 3. Chọn thuật toán

| Thuật toán | Số phép so sánh ước lượng (Bẫy 5) | Nhận xét |
|---|---|---|
| Selection | 12 512 503 | Luôn duyệt phần chưa xếp |
| Bubble (có cờ) | 12 512 503 | Đơn nhỏ ở cuối chỉ tiến một vị trí mỗi lượt nên không dừng sớm |
| Insertion | 20 001 | Chỉ dịch 5000 đơn cho mỗi đơn Hỏa tốc |

Chọn Insertion sort vì 5000 đơn đầu đã xếp, chỉ có 3 đơn mới cần chèn

## 4. Giải thuật từng bước và lưu đồ

- B1: Kiểm tra danh sách rỗng
- B2: Duyệt từng đơn, kiểm tra mức ưu tiên rồi kiểm tra giờ
- B3: Đơn sai lưu vào danh sách lỗi, đơn đúng tạo khóa và dòng kết quả
- B4: Dùng Insertion sort chèn từng đơn vào vị trí đúng
- B5: Trả danh sách đã xếp nối với danh sách lỗi

```
Bắt đầu → Rỗng? → Có → Trả Không có đơn
              ↓ Không
          Duyệt từng đơn
              ↓
          Hợp lệ? → Không → Lưu lỗi
              ↓ Có              ↓
          Lưu khóa và dòng → Còn đơn? → Có → Duyệt tiếp
                                  ↓ Không
                             Insertion sort
                                  ↓
                           Nối lỗi → Kết thúc
```

## 5. Chạy tay kịch bản

Danh sách ban đầu: 1001, 1002, 1003, 1004, 1006, 0999 (rút gọn tiền tố LZ)

- i = 1: 1002, 1001, 1003, 1004, 1006, 0999
- i = 2: 1003, 1002, 1001, 1004, 1006, 0999
- i = 3: 1003, 1004, 1002, 1001, 1006, 0999
- i = 4: 1003, 1006, 1004, 1002, 1001, 0999
- i = 5: 0999, 1003, 1006, 1004, 1002, 1001

Cuối cùng nối lỗi LZ1005 rồi LZ1007

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| [] | Không có đơn | Không có đơn |
| A, NHANH có khoảng trắng, 08:05 | A, Nhanh, 08:05 | A, Nhanh, 08:05 |
| A Siêu tốc 25:10; B Nhanh 8:05 | A lỗi mức, B lỗi giờ | A lỗi mức, B lỗi giờ |
| B và A cùng Hỏa tốc 08:40 | A, B | A, B |
| A Tiêu chuẩn 08:00; B Nhanh 09:00 | B, A, nguồn không đổi | B, A, nguồn không đổi |
| 5000 đơn Tiêu chuẩn 08:00 và 3 đơn Hỏa tốc H0 H1 H2 09:00 | H0 H1 H2 đứng đầu, 5003 dòng, dưới 1 giây | H0 H1 H2 đứng đầu, 5003 dòng, khoảng 0,016 giây |

## 7. Độ phức tạp

- Tốt nhất O(n) khi các đơn hợp lệ đã đúng thứ tự
- Xấu nhất O(n²) khi phải dịch nhiều đơn
- Bộ nhớ phụ O(n) để lưu khóa, dòng kết quả và lỗi, không sửa danh sách nguồn
- Giả sử độ dài mã và nhãn được giới hạn
- Thời gian thử đo trong môi trường kiểm thử, chưa đo trên máy cá nhân
