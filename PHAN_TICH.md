# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Chọn `"1"` (`str`), danh sách `orders` (`list`) | Từng dòng `<stt>. <mã> \| <người nhận> \| <quận> \| <tiền>` và `Tổng: <n> đơn, thu hộ <tổng tiền>` | Danh sách rỗng: `Danh sách đơn đang trống.` |
| 2 | `code` (`str`), `name` (`str`), `district` (`str`), `cod_text` (`str` -> `int >= 0`) | Chuẩn hóa mã in hoa bỏ khoảng trắng, thêm cuối danh sách, in `Đã thêm đơn <MÃ>. Hiện có <n> đơn.` | Bẫy 1 (`ValueError`, danh sách giữ nguyên): `Lỗi: Mã đơn không được để trống`, `Lỗi: Mã đơn <MÃ> đã tồn tại` (cả khi nhập chữ thường như `gh1001`), `Lỗi: Người nhận không được để trống`, `Lỗi: Quận không được để trống`, `Lỗi: Tiền thu hộ phải là số nguyên không âm` (`-5000`, `12.5`, `abc`, rỗng) |
| 3 | `code` (`str`) | Chuẩn hóa `strip().upper()`, tìm tuần tự, in `Tìm thấy: <mã> \| <người nhận> \| <quận> \| <tiền> (đã so sánh <k> mã).` (Bẫy 2: `"  gh1003 "` vẫn tìm thấy `GH1003`) | Không tìm thấy: `Không tìm thấy đơn <MÃ> (đã so sánh <n> mã).` |
| 4 | `district` (`str`) | Bỏ khoảng trắng hai đầu, so sánh không phân biệt hoa thường, in `Quận <tên> có <k> đơn.` (quận chưa có đơn in `<k> = 0`) | Tên quận trống / chỉ toàn khoảng trắng: `Lỗi: Quận không được để trống` |
| Menu | `choice` (`str`, `"1"`–`"5"`) | `1`–`4` thực hiện chức năng tương ứng rồi lặp lại menu; `5` in `Đã lưu ca làm việc. Tạm biệt!` và thoát | Bẫy 3 (`abc`, `7`, `2.5`, Enter `""`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại, không dừng |

## 2. Luồng chương trình

```text
1. Khởi tạo orders = make_orders() (tạo bản sao 5 đơn mẫu từ SAMPLE_ORDERS)
2. Lặp vô hạn:
   a. In menu chính (show_menu)
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip()
   c. Nếu choice == "5":
        In "Đã lưu ca làm việc. Tạm biệt!" và thoát vòng lặp
   d. Nếu choice thuộc {"1", "2", "3", "4"}:
        Gọi hàm giao diện tương ứng:
          - "1": show_orders(orders)
          - "2": add_menu(orders) -> nhập 4 trường, gọi add_order; bắt ValueError in "Lỗi: <thông báo>"
          - "3": find_menu(orders) -> nhập mã, gọi find_order, in kết quả + số lần so sánh
          - "4": district_menu(orders) -> nhập quận; nếu rỗng in "Lỗi: Quận không được để trống", ngược lại gọi count_by_district
      Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | `1` (`GH1001`) | `1` (tốt nhất khi $n \ge 1$) |
| Mã ở cuối | `5` (`GH1005`) | `n` (xấu nhất khi tìm thấy, $n \ge 1$) |
| Mã không có | `5` (`GH9999`) | `n` (xấu nhất chung, duyệt hết $n$ đơn) |

- Với $n$ đơn ($n \ge 1$): **tốt nhất** cần `1` bước so sánh (mã nằm ngay đầu danh sách); **xấu nhất** cần `n` bước so sánh (mã nằm ở cuối hoặc không tồn tại; nếu $n = 0$ thì cần `0` bước).

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng thu hộ (`total_cod`, `show_orders`) | $O(n)$ | Phải duyệt qua toàn bộ $n$ đơn để in từng dòng và cộng dồn tiền thu hộ. |
| 2. Thêm đơn mới (`add_order`, `add_menu`) | $O(n)$ | Dù thao tác `append` vào cuối list là $O(1)$, trước đó phải gọi `find_order` duyệt tối đa $n$ đơn để kiểm tra trùng mã. |
| 3. Tra cứu đơn theo mã (`find_order`, `find_menu`) | $O(n)$ | Tìm kiếm tuần tự từ đầu danh sách; tốt nhất $O(1)$, xấu nhất (cuối danh sách hoặc không có) là $O(n)$. |
| 4. Đếm đơn theo quận (`count_by_district`, `district_menu`) | $O(n)$ | Phải kiểm tra trường quận của tất cả $n$ đơn để không bỏ sót đơn nào thuộc quận cần đếm. |
