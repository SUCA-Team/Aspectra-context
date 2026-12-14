# Ghi chú cho Backend kèm file `GUI_BACKEND-2-11.md` của Huy (02/12/2026)

Báo cáo đã cập nhật lên **v4.10.12**. Mọi mục dưới đây đã có trong báo cáo (Bảng 5.56, Bảng C.1, Bảng C.2, Bảng 5.45, các use case). Backend làm theo file của Huy, trừ những chỗ ghi ở mục 1.

## 1. Mục bị loại hoặc sửa so với file của Huy

| Mã | Quyết định | Ghi chú cho Backend |
|---|---|---|
| BE-26 `POST /contact` | **Không làm ở Giai đoạn 1** | Trang Liên hệ chỉ hiện đường dây nóng, Zalo, email (MH-24). Không thêm bảng lưu tin nhắn liên hệ |
| BE-27 hàng đợi 3 trạng thái | **Giai đoạn 2** | Không làm bây giờ. Frontend ẩn hàng đợi sàng lọc ở bản Giai đoạn 1 |
| So sánh, Đã lưu | Chỉ có giao diện | Không cần `GET /compare` hay điểm cuối nào cho Đã lưu (lưu trên trình duyệt) |
| BE-14 | Có sửa | `sku` là **NOT NULL UNIQUE**. Migration cần điền `sku` cho 30 máy hiện có trước khi đặt NOT NULL. Giữ `image_url` làm ảnh đại diện, thêm `images` (mảng JSON, CHECK là mảng) cho trang chi tiết |
| BE-15 | Có thêm | Ngoài `created_at`, `metrics jsonb DEFAULT '{}'` (CHECK là object), thêm **chỉ mục duy nhất một phần `UNIQUE (status) WHERE status = 'candidate'`**: mỗi lúc tối đa một ứng viên. Đây là chốt chặn cho 409 của BE-24 |
| BE-29 | Có thêm | CHECK `(status = 'refunded') = (refunded_at IS NOT NULL AND refunded_by IS NOT NULL)` |
| Nhật ký thao tác | Bổ sung tên thao tác | Ngoài các mã đang có (`user.create`, `user.update`, `run.start`, `run.publish`, `run.reject`, `batch.schedule_update`, `batch.schedule_skipped`), cần ghi thêm duyệt hoặc từ chối mô hình và khôi phục mô hình (UC19) |

## 2. Lược đồ

File `schema_spec.py`, `schema.sql`, `kiem_tra_rang_buoc.sql` mới kèm theo. Kiểm tra trên PostgreSQL 16: **38/38** thao tác vi phạm bị chặn (thêm 5: trùng `sku`, `images` không phải mảng, hai ứng viên, hoàn tiền thiếu người thực hiện, thanh toán thành công mới cho đơn đã hoàn tiền).

Migration 0004 nên gồm:
- `ALTER TYPE payment_status ADD VALUE 'refunded'` (chạy ngoài giao dịch, hoặc tách bước).
- `products`: `sku`, `description`, `images` + CHECK.
- `payments`: `refunded_at`, `refunded_by`, `refund_note` + CHECK; đổi chỉ mục một phần sang `status IN ('succeeded', 'refund_pending', 'refunded')`.
- `model_versions`: `created_at`, `metrics` + CHECK; chỉ mục ứng viên.

Nhớ cập nhật `gen_erd.py`, `gen_concept.py` trong repo, hai file này đang cũ.

## 3. Quy ước chung đã ghi vào báo cáo

- Lỗi: `{error: {code, message, fields}}`; danh mục mã ở Bảng C.2, khớp mã Backend đang trả.
- Phân trang: `page` từ 1, `size` mặc định 20 (đánh giá 10), tối đa 50; trả `items, page, size, total`.
- Danh sách của nhân viên: `sort_by`, `order` (`asc` mặc định); sắp trước khi chia trang; giá trị trống ở cuối; sai thì 422 `VALIDATION_ERROR`.
- `redirect_url = /thanh-toan/{payment_id}` (giữ như hiện tại).

## 4. Test case mới

- **TC-64 (C9):** Mua ngay bằng `POST /orders` có `items`; đơn chỉ gồm sản phẩm đó, giỏ không đổi.
- **TC-65 (B7):** `PATCH /admin/orders/{id}/payment` đánh dấu đã hoàn tiền. Lần đầu 200; lần hai 409 `INVALID_TRANSITION`.
- **TC-66 (C4):** chọn Pin và Lưu trữ khi Lưu trữ chỉ có 3 lượt nhắc; sản phẩm bị gắn cờ chưa đủ dữ liệu, câu giải thích nêu Lưu trữ.

## 5. Thứ tự làm

Giữ thứ tự Huy đề xuất: BE-01, BE-03 → UC28 kèm BE-29 → UC10 → UC15 (sau BE-14) → UC16 → UC12 → UC20, UC22 (sau BE-15).
