# Gửi Huy: phản hồi bản báo cáo cập nhật 09/12

Cảm ơn Huy. Phần lớn nội dung đã được đưa vào **báo cáo v4.10.13**. Có mấy điểm cần lưu ý cho lần sau.

## 1. File báo cáo dựng trên bản cũ

File Huy sửa là **v4.10.3 (16/11)**, không phải bản hiện hành v4.10.12. Vì vậy file này thiếu mọi thay đổi từ v4.10.4 trở đi: lược đồ đánh giá mô hình, theo dõi mô hình, rà soát Nhóm A, NF-03 150 ms, lịch chạy batch, Bảng C.2 mã lỗi, các lược đồ trạng thái...

Nên Duy không dùng file đó làm gốc. Phần mới của Huy đã được chép sang v4.10.12. Lần sau:
- lấy bản báo cáo mới nhất từ repo `Aspectra-context`;
- gửi **markdown** liệt kê phần cần sửa (như file `GUI_BACKEND-2-11.md`), không sửa thẳng file .docx.

## 2. Đã đưa vào báo cáo

- QT-01 bước 5: Mua ngay.
- UC02: Lưu, So sánh.
- UC25: Đặt lại đơn hàng (luồng 1b). Backend dùng lại `items` của `POST /orders`, giống Mua ngay.
- UC27: Thanh toán ngay, tình trạng hoàn tiền.
- UC28: sắp xếp, số dòng mỗi trang.
- UC17: ba trạng thái của hàng đợi.
- UC19: mật khẩu ban đầu tối thiểu 8 ký tự, khớp Backend.
- Bảng B.15: đặc tả UC05.
- Các mục 4.1.4, 5.3.2, 5.3.8, Bảng 5.57, D.1, 8.1, F.1.

**Số màn hình theo Huy:** MH-24 So sánh, MH-25 Đã lưu, MH-26 Liên hệ, MH-27 Điều khoản sử dụng.

## 3. Chưa đưa vào và việc cần sửa trên giao diện

1. **Ảnh Phụ lục D chưa dùng được.** Dữ liệu mẫu còn sai so với danh mục đã chốt ngày 29/11 (`Gui_Huy_doi_ten_san_pham_29-11.md`):
   - Nhóm B đang dùng tên máy thật: Galaxy M31, Mi 9T, Oppo A5 2020, Reno3, iPhone 11, XR, 8 Plus, Note 10 Lite... Phải đổi sang 22 máy hư cấu.
   - Thanh hãng còn Oppo.
   - iPhone 7 Plus đang ghi giá 6.990.000 ₫, đúng là 22.290.000 ₫. Thông số cũng sai: đang ghi 6,5" AMOLED, 6 GB, 4.000 mAh.
   - Galaxy A71 đang ghi 8.490.000 ₫, đúng là 10.490.000 ₫.

   Sửa xong rồi chụp lại.
2. **Form Liên hệ (`POST /contact`):** ngày 02/12 nhóm đã chốt không làm ở Giai đoạn 1. Trang Liên hệ chỉ hiện đường dây nóng, Zalo, email; nên ẩn biểu mẫu.
3. **Phần sửa trong báo cáo:** bỏ câu "Theo góp ý của giảng viên..." (báo cáo không nhắc góp ý của giảng viên). Bỏ chữ xanh lá đánh dấu phần sửa trong Hình 5.9.
4. **Vẫn chưa thấy trên repo** (main a023a82, ngày 02/12):
   - Q4: còn chữ "(giả lập)" ở MH-08 và ở chân trang.
   - Q5: còn PSI 0,2 và `RETRAIN_LABEL_TARGET = 400`; báo cáo là 0,25 và 780.

   Nếu đã sửa ở máy thì nhớ push lên.
5. **Phụ lục D chỉ giữ 3 ảnh** (MH-02, MH-03, MH-15) thay vì 23 ảnh: Duy sẽ quyết.
