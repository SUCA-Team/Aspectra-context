# Việc còn lại của Backend cho báo cáo Giai đoạn 1 (09/12/2026)

Báo cáo hiện hành: **v4.10.14**. Báo cáo là đặc tả: code phải khớp báo cáo. Nếu code cần làm khác, ghi lại ở mục 6 của file này để sửa báo cáo cùng lúc.

Kết quả gửi lại cho Claude **dưới dạng markdown** theo mẫu ở mục 3, 4, 5. Claude chuyển vào báo cáo.

---

## 0. Thứ tự đề xuất

| # | Việc | Vì sao làm trước |
|---|---|---|
| 1 | Đồng bộ lược đồ v4.10.12 (mục 1) | Các test TC-64, TC-65 và hoàn tiền cần lược đồ mới |
| 2 | Hoàn tất các endpoint còn thiếu (mục 2) | Test tích hợp gọi thẳng các endpoint này |
| 3 | Chạy 66 test case, ghi kết quả (mục 3) | Mục 6.2 của báo cáo, và là bằng chứng cho mục 7.4 |
| 4 | Kiểm thử tải và đồng thời (mục 4) | Mục 7.2 của báo cáo (NF-02, NF-07) |
| 5 | Viết phần hiện thực Backend (mục 5) | Mục 6.1; viết sau cùng, khi biết khó khăn thật đã gặp |

---

## 1. Đồng bộ lược đồ (nếu chưa làm)

Chi tiết ở `Ghi_chu_Backend_02-12.md` và `csdl_v4.10.12.zip`. Tóm tắt migration 0004:

- [ ] `ALTER TYPE payment_status ADD VALUE 'refunded'`. Lệnh này không chạy được trong cùng giao dịch với lệnh dùng giá trị mới, nên tách thành bước riêng.
- [ ] `products`:
  - [ ] Điền `sku` cho 30 máy hiện có, rồi đặt `sku` thành NOT NULL UNIQUE.
  - [ ] Thêm `description` và `images jsonb DEFAULT '[]'`, kèm CHECK `jsonb_typeof(images) = 'array'`.
- [ ] `payments`:
  - [ ] Thêm `refunded_at`, `refunded_by` và `refund_note`.
  - [ ] Thêm CHECK `(status = 'refunded') = (refunded_at IS NOT NULL AND refunded_by IS NOT NULL)`.
  - [ ] Đổi chỉ mục duy nhất một phần thành `status IN ('succeeded', 'refund_pending', 'refunded')`.
- [ ] `model_versions`:
  - [ ] Thêm `created_at` và `metrics jsonb DEFAULT '{}'`, kèm CHECK là object.
  - [ ] Thêm `UNIQUE (status) WHERE status = 'candidate'`.
- [ ] Chạy `kiem_tra_rang_buoc.sql` trên CSDL đã migrate. Kỳ vọng **38/38** dòng "OK bị từ chối". Báo cáo đang ghi con số này (mục 5.3.5), nên nếu kết quả khác thì báo lại.
- [ ] Cập nhật `gen_erd.py` và `gen_concept.py` trong repo, vì hai file này đang cũ.

## 2. Endpoint cần có ở Giai đoạn 1

Đối chiếu với Bảng 5.56 và Bảng C.1. Đánh dấu những endpoint đã chạy được:

**Mua sắm**
- [ ] `GET /products`: tìm kiếm, lọc, sắp xếp, phân trang, kèm `top_praise` và `top_complaint`.
- [ ] `GET /brands`, `GET /products/{id}`, `GET /products/{id}/aspects`, `GET /products/{id}/reviews`.
- [ ] `GET /aspects`, `GET /recommendations`.
- [ ] `POST /analyze`: giới hạn 10 lượt mỗi phút, tiêu đề `Server-Timing`.

**Tài khoản**
- [ ] `/auth/register`, `/auth/login`, `/auth/logout`, `/auth/me`.

**Mua bán**
- [ ] `/cart` và `/cart/items`.
- [ ] `POST /orders`, gồm `Idempotency-Key` và trường **`items`**. Khi có `items` thì không đọc và không xóa giỏ. Trường này dùng cho Mua ngay và Đặt lại đơn hàng.
- [ ] `GET` và `POST /mock-pay/{payment_id}`.
- [ ] `/me/orders`, `/me/orders/{id}`, `/me/orders/{id}/cancel`.
- [ ] `GET /me/orders/{id}` trả thêm khối `refund` khi đơn đã hoàn tiền.

**Đánh giá**
- [ ] `POST /order-items/{id}/review`, `PUT /reviews/{id}/aspect-feedback`, `GET /reviews/{id}/order`.

**Nhân viên bán hàng**
- [ ] `GET /admin/orders`, gồm `sort_by`, `order`, `counts` và số đơn cần hoàn tiền.
- [ ] `GET /admin/orders/{id}`, `PATCH .../status`.
- [ ] **`PATCH .../payment`** (hoàn tiền).

**Ngành hàng và chăm sóc khách hàng**
- [ ] `GET /dashboard/aspects`.
- [ ] Các endpoint sản phẩm và tồn kho của UC15, UC16.
- [ ] `GET /reviews/search`.

**Quản trị hệ thống**
- [ ] Tài khoản người dùng (UC19). Mật khẩu ban đầu tối thiểu 8 ký tự.
- [ ] `GET /admin/audit-logs`.
- [ ] Mô hình:
  - [ ] Duyệt, từ chối và **khôi phục** (`POST /admin/models/{id}/restore`).
  - [ ] `GET /admin/models/{id}/monitoring`.
- [ ] Lượt chạy: `POST /admin/runs`, `GET /admin/runs/{id}`, publish, reject.
- [ ] Lịch chạy: `PUT /admin/runs/schedule`.

**Quy ước chung (Phụ lục C)**
- [ ] Lỗi trả về dạng `{error: {code, message, fields}}`, dùng đúng 28 mã ở Bảng C.2.
- [ ] Phân trang:
  - [ ] `page` bắt đầu từ 1.
  - [ ] `size` mặc định 20; riêng đánh giá mặc định 10. Tối đa 50.
  - [ ] Trả về `items, page, size, total`.
- [ ] Ghi `audit_logs` cho mọi thao tác quản trị:
  - [ ] Các mã đang có: `user.create`, `user.update`, `run.start`, `run.publish`, `run.reject`, `batch.schedule_update`, `batch.schedule_skipped`.
  - [ ] Thêm duyệt, từ chối và khôi phục mô hình.

**Không làm ở Giai đoạn 1**
- `POST /contact`: trang Liên hệ chỉ hiện thông tin.
- `/compare`.
- Hàng đợi sàng lọc ba trạng thái.
- Yêu cầu hỗ trợ.
- Cảnh báo IQR và kết xuất.
- Lưu tiêu chí ưu tiên.

## 3. Kiểm thử chức năng → mục 6.2 của báo cáo

### 3.1. Phạm vi

66 test case ở Bảng 5.58 đến 5.62 (TC-01 đến TC-66). Backend kiểm phần API của tất cả. Những test có phần giao diện (TC-03, 05, 06, 07, 10, 15, 16, 20) thì Backend kiểm phần API, còn Huy kiểm phần hiển thị.

**Kiểm thử đơn vị** (không cần CSDL):

| TC | Thành phần | Nội dung |
|---|---|---|
| TC-11 | `ScoringService.smoothed()` | 5 bộ số liệu Pin, P_global = 56,24%, C = 8. Kết quả lần lượt 56,2; 61,1; 83,9; 92,1; 56,4 (%), sai số ≤ 0,1 điểm |
| TC-13 | Điểm tổng hợp | 0,80 và 0,60 cho ra 0,70 |
| TC-60 | `ModelMonitor` | `author_correction_rate`: 60/300 = 0,20, nền 0,10, ngưỡng 0,15, bật cờ |
| TC-61 | `ModelMonitor.psi` | PSI = 0,194 ± 0,001, không bật cờ (ngưỡng 0,25) |
| TC-39, TC-41 | Máy trạng thái đơn hàng | Các chuyển trạng thái không hợp lệ trả `INVALID_TRANSITION` |

**Kiểm thử tích hợp** (FastAPI TestClient hoặc httpx, PostgreSQL 16 thật, bộ dữ liệu mẫu có số liệu biết trước): các TC còn lại.

- Các TC về batch và mô hình (TC-23, 47, 57–63) dùng **mô hình giả (stub)** có cùng giao diện `AcsaPredictor.predict`.
- **TC-17** phụ thuộc mô hình thật. Đây là kiểm thử chấp nhận, nên ghi riêng là đã chạy với phiên bản mô hình nào.
- **TC-33** (hai người cùng đặt chiếc cuối cùng) phải gửi **đồng thời thật**, ví dụ bằng `asyncio.gather` với hai client hoặc hai luồng. Gửi tuần tự thì không kiểm được `FOR UPDATE`.

Nên đặt tên test theo mã, ví dụ `test_tc33_concurrent_last_item`, để đối chiếu với báo cáo.

### 3.2. Mẫu gửi lại

```markdown
## Môi trường kiểm thử
- Máy: <CPU, RAM>, <hệ điều hành>; Python <x.y>; PostgreSQL 16.<x>; chạy trong Docker Compose: có/không
- Lệnh chạy: `pytest -q ...`
- Thời gian chạy toàn bộ: <x> giây

## Tổng hợp
| Nhóm | Bảng | Số TC | Đạt | Không đạt | Chưa chạy |
|---|---|---|---|---|---|
| Mua sắm | 5.58 | 10 | | | |
| Gợi ý | 5.59 | 7 | | | |
| Phân tích và tài khoản | 5.60 | 12 | | | |
| Mua bán và đánh giá sau mua | 5.61 | 21 | | | |
| Quản trị | 5.62 | 16 | | | |

## Chi tiết từng TC
| TC | Loại (đơn vị/tích hợp) | Kết quả | Ghi chú (nếu không đạt: hiện tượng, nguyên nhân, đã sửa chưa) |
|---|---|---|---|
| TC-01 | tích hợp | Đạt | |
| ... | | | |

## Lỗi phát hiện nhờ kiểm thử (nếu có)
- <mô tả ngắn: TC nào phát hiện, lỗi gì, sửa thế nào>
```

Mục "Lỗi phát hiện nhờ kiểm thử" rất có giá trị cho báo cáo, vì nó cho thấy test thật sự có tác dụng. Hãy ghi lại mọi lỗi tìm được, kể cả lỗi nhỏ.

Số TC theo nhóm đếm từ báo cáo, tổng 66. Nhóm gợi ý gồm cả TC-66; nhóm mua bán gồm cả TC-64, TC-65.

## 4. Kiểm thử tải và đồng thời → mục 7.2 của báo cáo

### 4.1. NF-02: hiệu năng API

**Ngưỡng:** P95 thời gian phản hồi **dưới 1.000 ms ở mức 100 người dùng đồng thời**.

- **Công cụ gợi ý:** Locust, viết bằng Python nên hợp stack. Trên Arch: `sudo pacman -S python-pipx && pipx install locust`. Dùng k6 cũng được.
- **Kịch bản người mua** (tỉ trọng gợi ý, chỉnh được nhưng ghi lại tỉ trọng đã dùng):

  | Endpoint | Tỉ trọng |
  |---|---|
  | `GET /products` với lọc và trang ngẫu nhiên | 35% |
  | `GET /products/{id}` và `/aspects` | 25% |
  | `GET /products/{id}/reviews` | 15% |
  | `GET /recommendations` với 1–3 khía cạnh ngẫu nhiên | 15% |
  | Giỏ hàng, rồi `POST /orders` (COD) | 10% |

  Phần đặt hàng cần đủ tồn kho và tài khoản riêng cho từng người dùng ảo.
- **Mức tải:** 10, 50, 100 và 200 người dùng đồng thời. Mức 200 để thấy giới hạn. Mỗi mức chạy ít nhất 2–3 phút sau khi đã tăng tải xong.
- **`POST /analyze`** có giới hạn 10 lượt mỗi phút nên **không đưa vào kịch bản chung**. Độ trễ suy luận đã có NF-03 đo riêng. Nếu muốn đo tải `/analyze` thì tắt giới hạn trong cấu hình test và ghi rõ là đã tắt.
- **Môi trường:** đo trên bản Docker Compose triển khai, đúng như NF-05. Ghi cấu hình máy, số worker của uvicorn hoặc gunicorn, và kích thước pool kết nối CSDL.

### 4.2. NF-07: toàn vẹn đơn hàng khi đồng thời

Ngoài TC-33, 34 và 37 ở mục 3, làm thêm một phép thử ở quy mô lớn hơn:

- Một sản phẩm còn N = 10 chiếc. 50 người mua, mỗi người có 1 chiếc trong giỏ, cùng gửi `POST /orders` một lúc.
- Kỳ vọng:
  - Đúng 10 yêu cầu trả 201, 40 yêu cầu trả 409 `OUT_OF_STOCK`.
  - Tồn kho bằng 0.
  - Tổng `inventory_movements` của sản phẩm khớp với số đơn.
- Lặp lại 5 lần.
- Gửi lặp cùng `Idempotency-Key` từ 5 luồng cùng lúc. Kỳ vọng chỉ có 1 đơn được tạo.
- Gọi đồng thời 5 lần `POST /mock-pay/{id}` với `success=true`. Kỳ vọng chỉ có 1 bản ghi thanh toán `succeeded`.

### 4.3. Mẫu gửi lại

```markdown
## Môi trường
- Máy chạy hệ thống: <CPU, RAM, OS>; máy chạy công cụ tải: <cùng máy/khác máy>
- Docker Compose; uvicorn workers = <x>; pool CSDL = <x>; công cụ: Locust <phiên bản>
- Kịch bản và tỉ trọng: <như mục 4.1 hoặc ghi lại>

## Kết quả NF-02
| Người dùng đồng thời | Thông lượng (yêu cầu/giây) | P50 (ms) | P95 (ms) | P99 (ms) | Tỉ lệ lỗi (%) |
|---|---|---|---|---|---|
| 10 | | | | | |
| 50 | | | | | |
| 100 | | | | | |
| 200 | | | | | |

P95 theo endpoint ở mức 100 người dùng:
| Endpoint | P95 (ms) |
|---|---|

## Kết quả NF-07
| Phép thử | Số lần lặp | Kết quả |
|---|---|---|
| 50 người đặt 10 chiếc cuối | 5 | |
| Gửi lặp Idempotency-Key, 5 luồng | 5 | |
| 5 lần mock-pay đồng thời | 5 | |

## Nhận xét
- Endpoint chậm nhất và lý do (truy vấn nào, đã thêm chỉ mục/cache gì chưa)
```

Gửi kèm file kết quả gốc (Locust có xuất CSV, HTML) để Claude kiểm lại số.

### 4.4. Bằng chứng cho các NF khác (mục 7.4)

- **NF-03:** P95 thời gian suy luận của `/analyze` trên CPU, tính cả bước tách từ, ngưỡng 150 ms. Nếu đã đo thì gửi số kèm cấu hình máy. Nếu chưa, đo khoảng 200 lần với văn bản lấy ngẫu nhiên từ tập kiểm thử.
- **NF-04:** liệt kê các TC kiểm phân quyền đã đạt, gồm TC-28, 30, 40, 43, 56, và cho biết thuật toán băm mật khẩu đã dùng.
- **NF-05:** clone repo về một máy sạch, chạy một lệnh (ví dụ `docker compose up`). Ghi lệnh, thời gian khởi động và các bước thủ công còn phải làm (nếu có).

## 5. Viết phần hiện thực Backend → mục 6.1 của báo cáo

Mỗi nhóm chức năng nên viết 1–3 đoạn. Cách viết chi tiết nằm ở mục **Quy ước viết** bên dưới.

**Nhóm chức năng gợi ý** (theo mã ở Bảng 4.6):

1. **Kiến trúc chung:**
   - Ba tầng router/service/repository; cách sinh OpenAPI và kiểu TypeScript cho Frontend.
   - Xác thực JWT và phiên đăng nhập (`auth_sessions`); cấu trúc lỗi chung.
   - Migration bằng Alembic; Docker Compose.
2. **Nạp dữ liệu (`CatalogLoader`):** số dòng đã nạp và đã loại, cách gán Nhóm A và Nhóm B.
3. **C1–C4:** danh mục, trang chi tiết, đánh giá, gợi ý theo khía cạnh. Phần gợi ý gồm làm mịn Bayes, ngưỡng n ≥ 8 và câu giải thích.
4. **A1, A2:** phân tích tức thời (giới hạn lượt, `Server-Timing`) và lượt batch:
   - Tác vụ nền 1 worker, khóa advisory, phục hồi khi khởi động.
   - Lượt theo lịch so với chạy lại toàn bộ.
   - `ModelMonitor`.
5. **C8–C11:** giỏ hàng, đặt hàng (`FOR UPDATE`, `Idempotency-Key`, Mua ngay), thanh toán qua `PaymentProvider`, hủy đơn và hoàn tồn.
6. **C6:** đánh giá sau mua và phần người viết xác nhận khía cạnh.
7. **B1, B2, B6, B7, B8:** bảng điều khiển, tra cứu đánh giá, sản phẩm và tồn kho, xử lý đơn và hoàn tiền.
8. **S1, S2, S5:** tài khoản và phân quyền, nhật ký thao tác, theo dõi mô hình, duyệt mô hình, duyệt công bố, lịch chạy.

**Quy ước viết** (để Claude đưa vào báo cáo không phải sửa nhiều):
- Văn trung tính, ngôi "nhóm"; viết "Frontend/Backend", giữ từ "batch".
- Dùng dấu "-", không dùng "—". Số thập phân dùng dấu phẩy (0,25), hàng nghìn dùng dấu chấm (1.000).
- Không nhắc giảng viên hay yêu cầu môn học, không ghi lịch sử phiên bản.
- Mỗi "khó khăn" nên có đủ: hiện tượng → nguyên nhân → cách giải quyết → kết quả, có số liệu nếu có. Ví dụ: "hai yêu cầu đặt cùng chiếc cuối đều thành công → đọc tồn kho không khóa → `SELECT ... FOR UPDATE` → TC-33 đạt".
- Dẫn tới tên bảng, mục, TC trong báo cáo khi có thể, ví dụ "(Bảng 5.56)", "(TC-33)".
- Ảnh chụp cho phần Backend:
  - Trang tài liệu OpenAPI (Swagger) của hệ thống.
  - Kết quả chạy pytest.
  - Báo cáo Locust.
  - Không cần ảnh giao diện.

  Đặt tên ảnh theo nội dung, ví dụ `be_openapi.png`, `be_pytest.png`, `be_locust_100.png`.

## 6. Chỗ code khác báo cáo

Ghi vào bảng này mọi chỗ code làm khác báo cáo: tên trường, mã lỗi, endpoint, hành vi. Claude sẽ sửa báo cáo hoặc báo lại nếu cần quyết.

| Chỗ trong báo cáo | Báo cáo ghi | Code làm | Lý do |
|---|---|---|---|
| | | | |

---

**Gửi lại cho Claude:** kết quả ở mục 3.2, 4.3, 4.4, phần viết ở mục 5, bảng ở mục 6, kèm file CSV hoặc HTML của Locust và ảnh chụp.
