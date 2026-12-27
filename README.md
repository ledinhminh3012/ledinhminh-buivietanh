# chương trình chọn đồ uống

## Thành viên nhóm
- Lê Đình Minh (`ledinhminh3012`)
- Bùi Việt Anh (`vietanhbui577`)

## 1. Mô tả bài toán
- **Mục tiêu:** Xây dựng chương trình cho phép người dùng lựa chọn một trong ba loại đồ uống: Nước cam, Nước ép dưa hấu, hoặc Trà bí đao.
- **Input (Đầu vào):** Lựa chọn của người dùng nhập từ bàn phím (số `1`, `2`, hoặc `3` tương ứng với đồ uống muốn chọn).
- **Output (Đầu ra):** Thông báo xác nhận tên đồ uống đã chọn (hoặc thông báo lỗi nếu người dùng nhập sai lựa chọn).

## 2. Sơ đồ gọi hàm
- `main()`
  - Gọi `show_menu()`: Hiển thị danh sách 3 loại đồ uống ra màn hình.
  - Gọi `get_user_choice()`: Nhận lựa chọn từ bàn phím của người dùng.
  - Gọi `process_choice(choice)`: Kiểm tra và trả về thông báo đồ uống tương ứng.
