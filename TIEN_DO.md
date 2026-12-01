# Tiến độ codebase Aspectra

> Cập nhật: **01/12/2026**. Phạm vi: Giai đoạn 1 theo báo cáo v4.10.9 (22 use case, 20 màn hình, 63 test case). Phân vai: **Duy** Backend, **Huy** Frontend, **Khoa** AI.
> Ai làm xong một mục thì sửa dòng tương ứng trong cùng commit. Ký hiệu: ✅ xong · 🟡 một phần · ⬜ chưa làm · ⛔ bị chặn (ghi lý do).

## Tổng quan

| Hạng mục | Xong | Tổng | Ghi chú |
|---|---|---|---|
| Use case GĐ1 (Backend) | 14 + 2 một phần | 22 | Còn UC10, UC12, UC15, UC16, UC22, UC28; UC20 và UC-A1 một phần |
| Endpoint GĐ1 (Bảng 5.56, C.1) | 34 | 51 | Xem bảng endpoint (không tính `/health`) |
| Test case chấp nhận (Bảng 5.58–5.62) | 48 | 63 | Còn TC-41 → TC-54, TC-57 |
| Màn hình GĐ1 (Bảng 5.57) | 0 | 20 | Frontend chưa dựng khung |
| Test tự động | Backend 140, ml 39 | | Chạy trong CI (`.github/workflows/ci.yml`) |

## Use case Giai đoạn 1

| UC | Tên | Backend | Frontend | Test case | Ghi chú |
|---|---|---|---|---|---|
| UC01 | Duyệt, tìm kiếm, lọc sản phẩm | ✅ | ⬜ | TC-01 → 04 ✅ | |
| UC02 | Chi tiết sản phẩm, biểu đồ khía cạnh | ✅ | ⬜ | TC-05 → 08 ✅ | |
| UC03 | Xem đánh giá theo khía cạnh | ✅ | ⬜ | TC-09, 10 ✅ | |
| UC04 | Gợi ý theo khía cạnh ưu tiên | ✅ | ⬜ | TC-11 → 16 ✅ | Vị trí khám phá 1/5 |
| UC06 | Phân tích tức thời | ✅ | ⬜ | TC-17 → 22 ✅ | Đang dùng mô hình giả |
| UC07, UC08 | Đăng ký, đăng nhập, đăng xuất | ✅ | ⬜ | TC-24 → 28 ✅ | |
| UC10 | Viết đánh giá, xác nhận khía cạnh | ⬜ | ⬜ | TC-44 → 49 ⬜ | Việc Backend tiếp theo |
| UC12 | Bảng điều khiển phản hồi | ⬜ | ⬜ | TC-50 ⬜ | |
| UC15 | Danh mục sản phẩm và tồn kho | ⬜ | ⬜ | TC-51 → 53 ⬜ | |
| UC16 | Tra cứu đánh giá | ⬜ | ⬜ | TC-54 ⬜ | |
| UC19 | Tài khoản và phân quyền | ✅ | ⬜ | TC-55, 56 ✅ | Quản trị viên đặt mật khẩu ban đầu |
| UC20 | Theo dõi mô hình | 🟡 | ⬜ | TC-60, 61 ✅ | Có `/monitoring`; thiếu `GET /admin/models`, `/admin/models/{id}` |
| UC21 | Chạy batch, đặt lịch | ✅ | ⬜ | TC-23, 62, 63 ✅ | Tác vụ nền trong tiến trình API |
| UC22 | Duyệt mô hình mới | ⛔ | ⬜ | TC-57 ⬜ | Chưa chốt chỗ lưu kết quả bootstrap |
| UC23 | Duyệt công bố kết quả phân tích lại | ✅ | ⬜ | TC-58, 59 ✅ | Ngưỡng đảo cực 3% |
| UC24 | Giỏ hàng | ✅ | ⬜ | TC-29, 30 ✅ | |
| UC25 | Đặt hàng | ✅ | ⬜ | TC-31 → 34 ✅ | NF-07 test đồng thời thật |
| UC26 | Thanh toán (COD, trực tuyến) | ✅ | ⬜ | TC-35 → 37 ✅ | |
| UC27 | Theo dõi, hủy đơn của tôi | ✅ | ⬜ | TC-38 → 40 ✅ | |
| UC28 | Xử lý đơn hàng (nhân viên) | ⬜ | ⬜ | TC-41 → 43 ⬜ | Cần để có đơn "đã giao" cho UC10 |
| UC-A1 | Phân tích một đánh giá (mô hình) | 🟡 | – | TC-17, 22, 23 ✅ | Mô hình giả; `PhoBertPredictor` chờ Khoa |

## Endpoint

| Nhóm | Endpoint | Trạng thái |
|---|---|---|
| Danh mục (UC01–UC04) | `GET /products`, `/brands`, `/aspects`, `/products/{id}`, `/products/{id}/aspects`, `/products/{id}/reviews`, `/recommendations` | ✅ 7/7 |
| Phân tích tức thời (UC06) | `POST /analyze` | ✅ |
| Xác thực (UC07, UC08) | `POST /auth/register`, `/auth/login`, `/auth/logout`, `GET /auth/me` | ✅ 4/4 |
| Mua bán (UC24–UC27) | `GET /cart`, `POST /cart/items`, `PATCH`, `DELETE /cart/items/{id}`, `POST /orders`, `GET`, `POST /mock-pay/{id}`, `GET /me/orders`, `GET /me/orders/{id}`, `POST /me/orders/{id}/cancel` | ✅ 10/10 |
| Đánh giá (UC10) | `POST /order-items/{id}/review`, `PUT /reviews/{id}/aspect-feedback` | ⬜ 0/2 |
| Xử lý đơn (UC28) | `GET /admin/orders`, `GET /admin/orders/{id}`, `PATCH /admin/orders/{id}/status` | ⬜ 0/3 |
| Bảng điều khiển (UC12) | `GET /dashboard/aspects` | ⬜ 0/1 |
| Danh mục, tồn kho (UC15) | `GET`, `POST /admin/products`, `PUT /admin/products/{id}`, `PATCH /admin/products/{id}/status`, `GET`, `POST /admin/products/{id}/stock-movements` | ⬜ 0/6 |
| Tra cứu đánh giá (UC16) | `GET /reviews/search` | ⬜ 0/1 |
| Tài khoản (UC19) | `GET`, `POST /admin/users`, `PATCH /admin/users/{id}` | ✅ 3/3 |
| Mô hình (UC20) | `GET /admin/models/{id}/monitoring` ✅; `GET /admin/models`, `/admin/models/{id}` ⬜ | 🟡 1/3 |
| Batch (UC21, UC23) | `POST`, `GET /admin/runs`, `GET /admin/runs/{id}`, `/diff`, `GET`, `PUT /admin/runs/schedule`, `POST /admin/runs/{id}/publish`, `/reject` | ✅ 8/8 |
| Duyệt mô hình (UC22) | `POST /admin/models/{id}/approve`, `/reject` | ⛔ 0/2 |
| Vận hành | `GET /health` (ẩn khỏi OpenAPI) | ✅ |

Tài liệu API khi Backend chạy: <http://localhost:8000/api/v1/docs>.

## Test case chấp nhận (Bảng 5.58–5.62)

| Test case | Chức năng | Trạng thái | Tệp test |
|---|---|---|---|
| TC-01 → TC-10 | C1–C3 danh mục, chi tiết, đánh giá | ✅ | `backend/tests/test_catalog_api.py` |
| TC-11 → TC-16 | C4 gợi ý, ScoringService | ✅ | `test_scoring.py`, `test_catalog_api.py` |
| TC-17 → TC-22 | A1, A2 phân tích tức thời | ✅ (mô hình giả; TC-17 chạy lại với PhoBERT) | `test_analyze.py` |
| TC-23 | A1 batch | ✅ | `test_batch.py` |
| TC-24 → TC-28 | S1 xác thực | ✅ | `test_auth.py` |
| TC-29 → TC-40 | C8–C11 mua bán | ✅ | `test_shopping.py` |
| TC-41 → TC-43 | B7 xử lý đơn | ⬜ | |
| TC-44 → TC-49 | C6 viết đánh giá, xác nhận khía cạnh | ⬜ | |
| TC-50 | B1 bảng điều khiển | ⬜ | |
| TC-51 → TC-53 | B6, B8 danh mục, tồn kho | ⬜ | |
| TC-54 | B2 tra cứu đánh giá | ⬜ | |
| TC-55, TC-56 | S2 tài khoản | ✅ | `test_admin_users.py` |
| TC-57 | S5 duyệt mô hình | ⛔ | Chờ UC22 |
| TC-58, TC-59 | S5 duyệt công bố | ✅ | `test_admin_runs.py` |
| TC-60, TC-61 | S2 theo dõi mô hình | ✅ | `test_monitor.py` |
| TC-62, TC-63 | S5 lịch batch | ✅ | `test_admin_runs.py` |

## Màn hình Giai đoạn 1 (Bảng 5.57) — Huy

| MH | Màn hình | API đã sẵn | Trạng thái |
|---|---|---|---|
| MH-01 | Trang chủ và danh mục | ✅ | ⬜ |
| MH-02 | Chi tiết sản phẩm | ✅ | ⬜ |
| MH-03 | Gợi ý theo khía cạnh | ✅ | ⬜ |
| MH-04 | Phân tích tức thời | ✅ | ⬜ |
| MH-05 | Đăng ký, đăng nhập | ✅ | ⬜ |
| MH-06 | Giỏ hàng | ✅ | ⬜ |
| MH-07 | Đặt hàng | ✅ | ⬜ |
| MH-08 | Thanh toán trực tuyến | ✅ | ⬜ |
| MH-09 | Kết quả đặt hàng | ✅ | ⬜ |
| MH-10 | Đơn hàng của tôi | ✅ | ⬜ |
| MH-11 | Viết đánh giá | ⬜ | ⬜ |
| MH-12 | Bán hàng: danh sách đơn | ⬜ | ⬜ |
| MH-13 | Bán hàng: chi tiết đơn | ⬜ | ⬜ |
| MH-15 | Ngành hàng: tổng quan phản hồi | ⬜ | ⬜ |
| MH-16 | Ngành hàng: sản phẩm và tồn kho | ⬜ | ⬜ |
| MH-17 | Ngành hàng: hồ sơ sản phẩm | ⬜ | ⬜ |
| MH-18 | CSKH: tra cứu đánh giá | ⬜ | ⬜ |
| MH-21 | Hệ thống: tài khoản và phân quyền | ✅ | ⬜ |
| MH-22 | Hệ thống: mô hình phân tích | 🟡 | ⬜ |
| MH-23 | Hệ thống: phân tích lại và phê duyệt | 🟡 (thiếu UC22) | ⬜ |

## Yêu cầu phi chức năng

| NF | Nội dung | Trạng thái |
|---|---|---|
| NF-01 | Độ chính xác mô hình | Khoa: macro F1 cảm xúc 66,40%, chưa đạt 70% |
| NF-02 | P95 API < 1.000 ms ở 100 người dùng đồng thời | ⬜ chưa kiểm thử tải |
| NF-03 | P95 suy luận < 150 ms | 🟡 5,9 ms với mô hình giả trong lúc batch chạy (`backend/scripts/measure_nf03.py`); đo lại với PhoBERT |
| NF-04 | Bảo mật: token, băm mật khẩu, phân quyền | ✅ argon2id, JWT gắn phiên, 401/403 có test |
| NF-05 | Khởi động bằng một lệnh | 🟡 `docker compose up` có db + backend; thiếu frontend |
| NF-06 | Giao diện nhiều kích thước màn hình | ⬜ (Frontend) |
| NF-07 | Toàn vẹn đơn hàng | ✅ TC-33, TC-34 (cả gửi lặp đồng thời), TC-37 |

## Hạ tầng và dữ liệu

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Docker Compose (db, backend) | ✅ | Frontend chưa có service |
| Migration Alembic 0001 → 0003 | ✅ | 25 bảng, 33/33 thao tác vi phạm bị chặn |
| Nạp dữ liệu (`seed-reference`, `load-catalog`) | ✅ | 10 hãng, 30 sản phẩm, 8.812 đánh giá |
| CI GitHub Actions (schema, ml, backend) | ✅ | Chưa chạy trên GitHub (chờ push đầu tiên) |
| Gói `ml/`: tiền xử lý, mô hình giả | ✅ | |
| `PhoBertPredictor` (bước 5b) | ⛔ | Chờ thư mục mô hình của Khoa |
| Khung Frontend (bước 8) | ⬜ | Huy |
| Ảnh sản phẩm | ⬜ | 30 sản phẩm chưa có `image_url` |

## Đang chờ thông tin

| Việc | Ai | Chặn gì |
|---|---|---|
| Thứ tự 10 khía cạnh trong vectơ nhãn | Khoa | `PhoBertPredictor` |
| Thư mục mô hình theo `ml/MODEL_FORMAT.md` | Khoa | `PhoBertPredictor`, đo NF-03 thật |
| Cách tiền xử lý lúc huấn luyện (đối chiếu `Preprocessor.process`) | Khoa | Độ chính xác khi phục vụ |
| F1 khía cạnh, F1 cảm xúc của hạt giống 42 | Khoa | Dòng `model_versions` của PhoBERT |
| `monitoring_baseline.json` (phân phối dự đoán trên Test) | Khoa | Cờ `prediction_psi` |
| Chỗ lưu kết quả bootstrap ghép cặp | Duy | UC22, TC-57 |
| Mức phí giao hàng (đang tạm 30.000 đ) | Duy | |
| Chép `gen_sql.py` của repo lên Project | Duy | CI job schema |
| Ảnh hoặc ảnh thay thế cho sản phẩm | Huy | Giao diện danh mục |

Các chỗ codebase làm khác hoặc chi tiết hơn báo cáo: `docs/context/THAY_DOI_CAN_DUA_VAO_BAO_CAO.md`.
