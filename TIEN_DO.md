# Tiến độ codebase Aspectra

> Cập nhật: **18/12/2026**. Phạm vi: Giai đoạn 1 theo báo cáo v4.10.12 (22 use case, 20 màn hình, 66 test case). Phân vai: **Duy** Backend, **Huy** Frontend, **Khoa** AI.
> Ai làm xong một mục thì sửa dòng tương ứng trong cùng commit. Ký hiệu: ✅ xong · 🟡 một phần · ⬜ chưa làm · ⛔ bị chặn (ghi lý do).

## Tổng quan

| Hạng mục | Xong | Tổng | Ghi chú |
|---|---|---|---|
| Use case GĐ1 (Backend) | 21 + 1 một phần | 22 | UC-A1 một phần |
| Endpoint GĐ1 (Bảng 5.56, C.1) | 56 | 56 | Xem bảng endpoint (không tính `/health`) |
| Test case chấp nhận (Bảng 5.58–5.62) | 66 | 66 | Đủ; kết quả cho mục 6.2 ở `phoi_hop/Ket_qua_kiem_thu_6.2.md` (TC-17 mới chạy với mô hình giả) |
| Màn hình GĐ1 (Bảng 5.57) | 20 | 20 | Nối API thật 18/12 (`Aspectra-ui` main `2240c71`): 20/20 màn hình mở bằng trình duyệt trên backend thật không lỗi; `npm run test:live` 8 luồng đạt |
| Test tự động | Backend 215, ml 39 | | Chạy trong CI (`.github/workflows/ci.yml`) |

## Use case Giai đoạn 1

| UC | Tên | Backend | Frontend | Test case | Ghi chú |
|---|---|---|---|---|---|
| UC01 | Duyệt, tìm kiếm, lọc sản phẩm | ✅ | ⬜ | TC-01 → 04 ✅ | |
| UC02 | Chi tiết sản phẩm, biểu đồ khía cạnh | ✅ | ⬜ | TC-05 → 08 ✅ | |
| UC03 | Xem đánh giá theo khía cạnh | ✅ | ⬜ | TC-09, 10 ✅ | |
| UC04 | Gợi ý theo khía cạnh ưu tiên | ✅ | ⬜ | TC-11 → 16, 66 ✅ | Vị trí khám phá 1/5 |
| UC06 | Phân tích tức thời | ✅ | ⬜ | TC-17 → 22 ✅ | Đang dùng mô hình giả |
| UC07, UC08 | Đăng ký, đăng nhập, đăng xuất | ✅ | ⬜ | TC-24 → 28 ✅ | |
| UC10 | Viết đánh giá, xác nhận khía cạnh | ✅ | ⬜ | TC-44 → 49 ✅ | Đánh giá vào thống kê ở lượt batch kế tiếp |
| UC12 | Bảng điều khiển phản hồi | ✅ | ⬜ | TC-50 ✅ | Lọc thời gian tính lại từ nhãn của lượt đã công bố; IQR theo nhóm như batch |
| UC15 | Danh mục sản phẩm và tồn kho | ✅ | ⬜ | TC-51 → 53 ✅ | Điều chỉnh tồn kho khóa dòng sản phẩm như khi đặt hàng |
| UC16 | Tra cứu đánh giá | ✅ | ⬜ | TC-54 ✅ | Nhãn lấy từ lượt đã công bố, kể cả nhãn dưới τ; đơn liên quan không có thông tin nhận hàng |
| UC19 | Tài khoản và phân quyền | ✅ | ⬜ | TC-55, 56 ✅ | Quản trị viên đặt mật khẩu ban đầu |
| UC20 | Theo dõi mô hình | ✅ | ⬜ | TC-60, 61 ✅ | Danh sách phiên bản, số đánh giá người viết sửa so với 780, số ngày từ lần huấn luyện; khôi phục phiên bản |
| UC21 | Chạy batch, đặt lịch | ✅ | ⬜ | TC-23, 62, 63 ✅ | Tác vụ nền trong tiến trình API |
| UC22 | Duyệt mô hình mới | ✅ | ⬜ | TC-57 ✅ | Bootstrap đọc từ `model_versions.metrics`; UC23 từ chối hoặc lượt `failed` → mô hình cũ hoạt động lại |
| UC23 | Duyệt công bố kết quả phân tích lại | ✅ | ⬜ | TC-58, 59 ✅ | Ngưỡng đảo cực 3% |
| UC24 | Giỏ hàng | ✅ | ⬜ | TC-29, 30 ✅ | |
| UC25 | Đặt hàng | ✅ | ⬜ | TC-31 → 34, 64 ✅ | NF-07 test đồng thời thật; Mua ngay qua `items` |
| UC26 | Thanh toán (COD, trực tuyến) | ✅ | ⬜ | TC-35 → 37 ✅ | |
| UC27 | Theo dõi, hủy đơn của tôi | ✅ | ⬜ | TC-38 → 40 ✅ | |
| UC28 | Xử lý đơn hàng (nhân viên) | ✅ | ⬜ | TC-41 → 43, 65 ✅ | Kèm đánh dấu hoàn tiền; hai nhân viên cùng cập nhật có test đồng thời thật |
| UC-A1 | Phân tích một đánh giá (mô hình) | 🟡 | – | TC-17, 22, 23 ✅ | Mô hình giả; `PhoBertPredictor` chờ Khoa |

## Endpoint

| Nhóm | Endpoint | Trạng thái |
|---|---|---|
| Danh mục (UC01–UC04) | `GET /products`, `/brands`, `/aspects`, `/products/{id}`, `/products/{id}/aspects`, `/products/{id}/reviews`, `/recommendations` | ✅ 7/7 |
| Phân tích tức thời (UC06) | `POST /analyze` | ✅ |
| Xác thực (UC07, UC08) | `POST /auth/register`, `/auth/login`, `/auth/logout`, `GET /auth/me` | ✅ 4/4 |
| Mua bán (UC24–UC27) | `GET /cart`, `POST /cart/items`, `PATCH`, `DELETE /cart/items/{id}`, `POST /orders`, `GET`, `POST /mock-pay/{id}`, `GET /me/orders`, `GET /me/orders/{id}`, `POST /me/orders/{id}/cancel` | ✅ 10/10 |
| Đánh giá (UC10) | `POST /order-items/{id}/review`, `PUT /reviews/{id}/aspect-feedback` | ✅ 2/2 |
| Xử lý đơn (UC28) | `GET /admin/orders`, `GET /admin/orders/{id}`, `PATCH /admin/orders/{id}/status`, `PATCH /admin/orders/{id}/payment` | ✅ 4/4 |
| Bảng điều khiển (UC12) | `GET /dashboard/aspects` | ✅ 1/1 |
| Danh mục, tồn kho (UC15) | `GET`, `POST /admin/products`, `GET`, `PUT /admin/products/{id}`, `PATCH /admin/products/{id}/status`, `GET`, `POST /admin/products/{id}/stock-movements` | ✅ 7/7 |
| Tra cứu đánh giá (UC16) | `GET /reviews/search`, `GET /reviews/{id}/order` | ✅ 2/2 |
| Tài khoản (UC19) | `GET`, `POST /admin/users`, `PATCH /admin/users/{id}`, `GET /admin/audit-logs` | ✅ 4/4 |
| Mô hình (UC20) | `GET /admin/models`, `/admin/models/{id}`, `/admin/models/{id}/monitoring` | ✅ 3/3 |
| Batch (UC21, UC23) | `POST`, `GET /admin/runs`, `GET /admin/runs/{id}`, `/diff`, `GET`, `PUT /admin/runs/schedule`, `POST /admin/runs/{id}/publish`, `/reject` | ✅ 8/8 |
| Duyệt, khôi phục mô hình (UC20, UC22) | `POST /admin/models/{id}/approve`, `/reject`, `/restore` | ✅ 3/3 |
| Vận hành | `GET /health` (ẩn khỏi OpenAPI) | ✅ |

Tài liệu API khi Backend chạy: <http://localhost:8000/api/v1/docs>.

## Yêu cầu của Frontend (`docs/phoi_hop/GUI_BACKEND-2-11.md`)

| Mã | Trạng thái |
|---|---|
| BE-01, BE-03 → BE-11, BE-13 → BE-15, BE-28 | ✅ |
| Mục "Nhỏ": `fields` tiếng Việt, `fields.email`, thoát `%` và `_` khi tìm, `brand` trong giỏ, README | ✅ |
| Mục "Nhỏ": service frontend trong `docker-compose.yml` | ⬜ chờ chốt cách lấy mã nguồn |
| BE-16, BE-29 (xử lý đơn, hoàn tiền) | ✅ |
| BE-12 (sắp xếp danh sách, `last_login_at`) | 🟡 xong `/admin/orders` |
| BE-17 (viết đánh giá) | ✅ |
| BE-18 (sản phẩm, tồn kho) | ✅ |
| BE-19, BE-20 (tra cứu đánh giá, đơn liên quan) | ✅ |
| BE-21, BE-22 (bảng điều khiển, nhật ký thao tác) | ✅ |
| BE-12 (sắp xếp `/admin/users`, `last_login_at`) | ✅ (đủ 5 danh sách nhân viên) |
| BE-23 → BE-25 (mô hình, duyệt, khôi phục) | ✅ |
| BE-26, BE-27 | Không làm ở Giai đoạn 1 |

## Test case chấp nhận (Bảng 5.58–5.62)

| Test case | Chức năng | Trạng thái | Tệp test |
|---|---|---|---|
| TC-01 → TC-10 | C1–C3 danh mục, chi tiết, đánh giá | ✅ | `backend/tests/test_catalog_api.py` |
| TC-11 → TC-16 | C4 gợi ý, ScoringService | ✅ | `test_scoring.py`, `test_catalog_api.py` |
| TC-17 → TC-22 | A1, A2 phân tích tức thời | ✅ (mô hình giả; TC-17 chạy lại với PhoBERT) | `test_analyze.py` |
| TC-23 | A1 batch | ✅ | `test_batch.py` |
| TC-24 → TC-28 | S1 xác thực | ✅ | `test_auth.py` |
| TC-29 → TC-40 | C8–C11 mua bán | ✅ | `test_shopping.py` |
| TC-41 → TC-43 | B7 xử lý đơn | ✅ | `test_admin_orders.py` |
| TC-44 → TC-49 | C6 viết đánh giá, xác nhận khía cạnh | ✅ | `test_reviews.py` |
| TC-50 | B1 bảng điều khiển | ✅ | `test_dashboard.py` |
| TC-51 → TC-53 | B6, B8 danh mục, tồn kho | ✅ | `test_admin_products.py` |
| TC-54 | B2 tra cứu đánh giá | ✅ | `test_review_search.py` |
| TC-55, TC-56 | S2 tài khoản | ✅ | `test_admin_users.py` |
| TC-57 | S5 duyệt mô hình | ✅ | `test_admin_models.py` |
| TC-58, TC-59 | S5 duyệt công bố | ✅ | `test_admin_runs.py` |
| TC-60, TC-61 | S2 theo dõi mô hình | ✅ | `test_monitor.py` |
| TC-62, TC-63 | S5 lịch batch | ✅ | `test_admin_runs.py` |
| TC-64 | C9 Mua ngay | ✅ | `test_shopping.py` |
| TC-65 | B7 đánh dấu đã hoàn tiền | ✅ | `test_admin_orders.py` |
| TC-66 | C4 nêu khía cạnh chưa đủ dữ liệu | ✅ | `test_catalog_api.py` |

## Màn hình Giai đoạn 1 (Bảng 5.57) — Huy

✅ ở cột Trạng thái: đã nối API thật và mở được bằng trình duyệt trên backend thật (18/12/2026, Chromium không giao diện, không lỗi JavaScript, không yêu cầu API nào lỗi).

| MH | Màn hình | API đã sẵn | Trạng thái |
|---|---|---|---|
| MH-01 | Trang chủ và danh mục | ✅ | ✅ |
| MH-02 | Chi tiết sản phẩm | ✅ | ✅ |
| MH-03 | Gợi ý theo khía cạnh | ✅ | ✅ |
| MH-04 | Phân tích tức thời | ✅ | ✅ |
| MH-05 | Đăng ký, đăng nhập | ✅ | ✅ |
| MH-06 | Giỏ hàng | ✅ | ✅ |
| MH-07 | Đặt hàng | ✅ | ✅ |
| MH-08 | Thanh toán trực tuyến | ✅ | ✅ |
| MH-09 | Kết quả đặt hàng | ✅ | ✅ |
| MH-10 | Đơn hàng của tôi | ✅ | ✅ |
| MH-11 | Viết đánh giá | ✅ | ✅ |
| MH-12 | Bán hàng: danh sách đơn | ✅ | ✅ |
| MH-13 | Bán hàng: chi tiết đơn | ✅ | ✅ |
| MH-15 | Ngành hàng: tổng quan phản hồi | ✅ | ✅ |
| MH-16 | Ngành hàng: sản phẩm và tồn kho | ✅ | ✅ |
| MH-17 | Ngành hàng: hồ sơ sản phẩm | ✅ (tóm tắt phản hồi: `/products/{id}/aspects` hoặc `/dashboard/aspects`) | ✅ |
| MH-18 | CSKH: tra cứu đánh giá | ✅ | ✅ |
| MH-21 | Hệ thống: tài khoản và phân quyền | ✅ | ✅ |
| MH-22 | Hệ thống: mô hình phân tích | ✅ | ✅ |
| MH-23 | Hệ thống: phân tích lại và phê duyệt | ✅ | ✅ |

## Yêu cầu phi chức năng

| NF | Nội dung | Trạng thái |
|---|---|---|
| NF-01 | Độ chính xác mô hình | Khoa: macro F1 cảm xúc 66,40%, chưa đạt 70% |
| NF-02 | P95 API < 1.000 ms ở 100 người dùng đồng thời | ✅ P95 = 61 ms ở 100 người dùng (Locust, 18/12, sau khi sửa băm mật khẩu chặn vòng lặp); mức 200: P95 420 ms, giới hạn một tiến trình (~125 yêu cầu/giây). `phoi_hop/Ket_qua_kiem_thu_tai_7.2.md` |
| NF-03 | P95 suy luận < 150 ms | 🟡 5,9 ms với mô hình giả trong lúc batch chạy (`backend/scripts/measure_nf03.py`); đo lại với PhoBERT |
| NF-04 | Bảo mật: token, băm mật khẩu, phân quyền | ✅ argon2id, JWT gắn phiên; `test_nf04_roles.py` kiểm 57 endpoint × 5 vai trò. `phoi_hop/Bang_chung_NF-04_NF-05_7.4.md` |
| NF-05 | Khởi động bằng một lệnh | ✅ Ba container (db, backend, frontend). Clone mới cả hai repo, build không cache 110 s, `up` 27 s; 23 trang mở bằng trình duyệt không lỗi. `phoi_hop/Bang_chung_NF-04_NF-05_7.4.md` |
| NF-06 | Giao diện nhiều kích thước màn hình | ⬜ (Frontend) |
| NF-07 | Toàn vẹn đơn hàng | ✅ TC-33, TC-34 (cả gửi lặp đồng thời), TC-37; quy mô lớn qua HTTP: 50 người/10 chiếc, Idempotency-Key 5 luồng, mock-pay 5 lần, mỗi phép 5/5 đạt |

## Hạ tầng và dữ liệu

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Docker Compose (db, backend) | ✅ | Frontend chưa có service |
| Migration Alembic 0001 → 0004 | ✅ | 25 bảng, 38/38 thao tác vi phạm bị chặn |
| Nạp dữ liệu (`seed-reference`, `load-catalog`) | ✅ | 10 hãng, 30 sản phẩm, 8.812 đánh giá |
| CI GitHub Actions (schema, ml, backend) | ✅ | Chưa chạy trên GitHub (chờ push đầu tiên) |
| Gói `ml/`: tiền xử lý, mô hình giả | ✅ | |
| `PhoBertPredictor` (bước 5b) | ⛔ | Chờ thư mục mô hình của Khoa |
| Khung Frontend | ✅ | Repo `Aspectra-ui`; đã có Dockerfile và nginx |
| Ảnh sản phẩm | ⬜ | `image_url` còn trống; Frontend có sẵn ảnh 7 máy Nhóm A |

## Đang chờ thông tin

| Việc | Ai | Chặn gì |
|---|---|---|
| Thứ tự 10 khía cạnh trong vectơ nhãn | Khoa | `PhoBertPredictor` |
| Thư mục mô hình theo `ml/MODEL_FORMAT.md` | Khoa | `PhoBertPredictor`, đo NF-03 thật |
| Cách tiền xử lý lúc huấn luyện (đối chiếu `Preprocessor.process`) | Khoa | Độ chính xác khi phục vụ |
| F1 khía cạnh, F1 cảm xúc của hạt giống 42 | Khoa | Dòng `model_versions` của PhoBERT |
| `monitoring_baseline.json` (phân phối dự đoán trên Test) | Khoa | Cờ `prediction_psi` |
| Cách Docker Compose lấy mã nguồn Frontend (thư mục cạnh repo hay image có sẵn) | Duy, Huy | NF-05 |
| Mức phí giao hàng (đang tạm 30.000 đ) | Duy | |
| Chép `gen_sql.py` của repo lên Project | Duy | CI job schema |
| Ảnh hoặc ảnh thay thế cho sản phẩm | Huy | Giao diện danh mục |

Các chỗ codebase làm khác hoặc chi tiết hơn báo cáo: `docs/context/THAY_DOI_CAN_DUA_VAO_BAO_CAO.md`.
