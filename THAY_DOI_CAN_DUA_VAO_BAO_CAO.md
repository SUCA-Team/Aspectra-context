# Thay đổi từ codebase cần đưa vào báo cáo

> Cập nhật 30/11/2026. Codebase đã làm theo các mục dưới; báo cáo (bản v4.10.8) chưa có. Duy là người sửa file báo cáo; quyết định chép vào DACN_03. Số bảng, hình theo bản v4.10.8.

## 1. Lược đồ CSDL: 25 bảng, 17 kiểu liệt kê, 33/33 thao tác vi phạm bị chặn

Nguồn: `docs/db/schema_spec.py` → `schema.sql`; migration `backend/alembic/versions/0003_batch_schedule.py`; kiểm tra: `docs/db/kiem_tra_rang_buoc.sql` (kết quả ở `kiem_tra_ket_qua.txt`).

### 1.1. Bảng mới `batch_schedule` (lịch chạy batch, UC21)

| Cột | Kiểu | Ràng buộc | Ý nghĩa |
|---|---|---|---|
| id | smallint | PK, DEFAULT 1, CHECK (id = 1) | Bảng chỉ có một dòng |
| enabled | boolean | NOT NULL, DEFAULT false | Bật/tắt lịch |
| interval_days | smallint | NOT NULL, DEFAULT 1, CHECK (interval_days > 0) | Chu kỳ theo ngày (1 = hằng ngày, 7 = hằng tuần) |
| run_time | time | NOT NULL, DEFAULT '02:00' | Giờ chạy, giờ Việt Nam |
| next_run_at | timestamptz | CHECK (NOT enabled OR next_run_at IS NOT NULL) | Lần chạy kế tiếp, hệ thống tự tính |
| set_by | bigint | FK → users(id) | Quản trị viên đặt lịch; lượt theo lịch ghi `triggered_by = set_by` |
| updated_at | timestamptz | NOT NULL, DEFAULT now() | |

Thao tác vi phạm mới trong `kiem_tra_rang_buoc.sql`: thêm dòng lịch thứ hai; `interval_days = 0`; bật lịch khi chưa có `next_run_at`.

### 1.2. Cột mới `aspect_priors.p_global_neg`

| Cột | Kiểu | Ràng buộc | Ý nghĩa |
|---|---|---|---|
| p_global_neg | real | NOT NULL, CHECK (p_global_neg BETWEEN 0 AND 1), CHECK (p_global + p_global_neg <= 1) | Tỉ lệ chê toàn cục của khía cạnh trên tập huấn luyện |

Lý do: IQR tính trên **điểm chê đã làm mịn** (mục 5.3.6, Bảng 5.48). Phần giả định của điểm chê dùng tỉ lệ chê toàn cục, không phải 1 − P_global (vì còn trung tính): A50 có 0 lượt nhắc Hiệu năng nhận đúng 36,1% = tỉ lệ chê Hiệu năng trên Train. Bảng aspect_priors trước đây chỉ có tỉ lệ khen. Cột đặt cuối bảng vì `ALTER TABLE ... ADD COLUMN` luôn thêm vào cuối.

Thao tác vi phạm mới: tỉ lệ khen + tỉ lệ chê > 1.

### 1.3. Chỗ cần sửa trong báo cáo

- Bảng 5.44 (danh sách bảng): thêm `batch_schedule`; dòng `aspect_priors` thêm `p_global_neg`.
- Bảng 5.45/5.46 (ràng buộc): thêm các CHECK ở 1.1, 1.2; tổng **33/33** thao tác vi phạm bị chặn (trước: 29).
- DR-07 (tham số tính điểm): thêm tỉ lệ chê toàn cục. DR-09 (dữ liệu vận hành khu quản trị): thêm lịch chạy batch.
- Hình ERD 5.19–5.22: thêm bảng, cột. Số liệu chung: 25 bảng, 17 kiểu liệt kê.
- Mục 5.3.6, công thức 5.2: nêu thêm dạng điểm chê `(N_neg + C · P_global_neg) / (N_total + C)`, dùng cho IQR và ma trận điểm chê ở MH-15.

## 2. Endpoint mới hoặc đổi (Phụ lục C, Bảng C.1; Bảng 5.56)

| Endpoint | UC | Quyền | Tham số | Phản hồi | Mã lỗi |
|---|---|---|---|---|---|
| GET /admin/runs/schedule | UC21 | Quản trị hệ thống | - | 200: enabled, interval_days, run_time, next_run_at, set_by, updated_at | 401, 403 |
| PUT /admin/runs/schedule | UC21 | Quản trị hệ thống | enabled, interval_days (1..365), run_time | 200: như trên; ghi audit_logs | 401, 403, 422 |
| GET /admin/runs/{id} | UC21 | Quản trị hệ thống | - | 200: lượt chạy; khi đang chạy kèm tiến độ processed/total (MH-23) | 404 |
| POST /admin/runs (đổi) | UC21 | Quản trị hệ thống | scope (new, all) | 202 | 409 RUN_IN_PROGRESS; **409 PUBLISH_PENDING** (scope new khi đang có lượt chờ công bố); **409 NO_ACTIVE_MODEL** |
| GET /admin/runs/{id}/diff (làm rõ) | UC21, UC23 | Quản trị hệ thống | - | 200: số sản phẩm đổi hạng, biên độ lớn nhất/trung bình, đổi sản phẩm đứng đầu từng khía cạnh, sản phẩm vào/ra trạng thái chưa đủ dữ liệu, số bình luận so sánh, số và tỉ lệ đảo cực, ngưỡng, tối đa 20 mẫu đảo cực | 404 |
| POST /admin/runs/{id}/publish, /reject (đổi) | UC23 | Quản trị hệ thống | sample_checked, note | 200 | 409 SAMPLE_CHECK_REQUIRED; **409 INVALID_TRANSITION** (lượt không ở chờ công bố) |
| POST /admin/users (đổi) | UC19 | Quản trị hệ thống | full_name, email, role, **password** | 201 | 409 EMAIL_EXISTS; **422 ROLE_NOT_ALLOWED** (role = buyer) |
| POST /analyze (làm rõ) | UC06 | Công khai, giới hạn lượt | text | 200: aspects (aspect_code, name_vi, polarity, confidence, below_tau), is_others, truncated; tiêu đề `Server-Timing: inference;dur=…` | 422 TEXT_INVALID; 429 TOO_MANY_REQUESTS + Retry-After |

- Ngưỡng đảo cực bắt buộc kiểm tay: cấu hình `DIFF_FLIP_THRESHOLD`, mặc định **3%** (giá trị minh họa của UC23).
- Một bình luận tính là "đảo cực" khi có ít nhất một khía cạnh có mặt ở cả hai lượt mà cực khác nhau.
- UC19 bước 2: đổi "hệ thống gửi lời mời đặt mật khẩu" thành "quản trị viên đặt mật khẩu ban đầu và trao cho nhân viên" (hệ thống không có dịch vụ email, quyết định 30/11/2026).

## 3. Quy tắc của lượt chạy batch (mục 5.3.3, UC21, UC22)

**3a. Đánh giá mới và thống kê của lượt theo lịch.**
- *Đánh giá mới* = đánh giá chưa có kết quả trong lượt đã công bố hoặc đã thay thế của **mô hình đang hoạt động**.
- *Kết quả hiệu lực* của một đánh giá = kết quả của lượt gần nhất có chứa nó, trong số lượt hiện tại và các lượt đã công bố hoặc đã thay thế của cùng mô hình. Lượt chạy lại toàn bộ chỉ dùng kết quả của chính nó.
- Thống kê (`product_aspect_summary`) của **mọi** lượt tính trên kết quả hiệu lực của **toàn bộ** đánh giá hiển thị. Lượt theo lịch dù chỉ phân tích vài đánh giá mới vẫn công bố số liệu đầy đủ.
- Hệ quả: lượt đầu tiên sau khi nạp dữ liệu là một lượt `new` gồm toàn bộ đánh giá và được công bố ngay, không cần duyệt UC23.
- Chỉ đánh giá `moderation_status = visible` được phân tích và đưa vào thống kê. Ở GĐ2, đánh giá held/rejected không tính.
- Đánh giá gửi trong lúc có lượt chạy lại toàn bộ đang chờ công bố sẽ được lượt theo lịch đầu tiên **sau khi** lượt đó được công bố xử lý (có test).

**3b. Lượt chờ công bố chặn lượt mới.**
- Khi còn lượt `pending_publish`: lượt theo lịch bị **bỏ qua** (ghi `audit_logs` hành động `batch.schedule_skipped`, lịch nhảy sang lần kế tiếp). Bấm chạy ngay với scope `new` trả **409 PUBLISH_PENDING**. Lý do: mô hình mới đã active sau UC22, nếu chạy lượt mới sẽ công bố số liệu của mô hình mới trước khi UC23 được duyệt.
- Đang có lượt `running`: mọi yêu cầu tạo lượt, **kể cả UC22 tạo lượt chạy lại toàn bộ**, trả **409 RUN_IN_PROGRESS**. Lượt theo lịch đến hạn trong lúc đó thì chờ, không mất.

## 4. Chỗ chạy batch (mục 5.3.1, Hình 5.8)

- Batch chạy trong **tác vụ nền của tiến trình FastAPI**, trong container Backend; giữ 3 container. Lý do: nạp mô hình một lần (PhoBERT khoảng 0,5–1 GB RAM).
- uvicorn chạy **1 worker**. Chỉ tiến trình giữ được advisory lock của PostgreSQL mới chạy lịch và thực thi lượt; tiến trình khác đứng yên. Tạo lượt dùng thêm `pg_advisory_xact_lock` để không bao giờ có hai lượt `running`.
- Mỗi 30 giây, tác vụ nền: tạo lượt theo lịch khi đến hạn; thực thi lượt `running` chưa được thực thi (lượt do `POST /admin/runs` hoặc UC22 tạo).
- Khi khởi động: lượt `running` còn sót do tiến trình chết giữa chừng bị đánh dấu `failed` (UC21 luồng 2a), nên không chặn lượt sau.
- Giảm tranh CPU với `/analyze` (NF-03): suy luận theo nhóm nhỏ (mặc định 16 bình luận) trong luồng riêng, nghỉ ngắn giữa các nhóm để nhả CPU. Không dùng `torch.set_num_threads`, vì hàm này có hiệu lực cho cả tiến trình.
- **Đo NF-03 trong lúc batch chạy:** script `backend/scripts/measure_nf03.py`. Lần đo ngày 30/11/2026 với **mô hình giả**: 8.812 đánh giá xong trong 54 giây; trong lúc đó 7.440 lần gọi `/analyze` có thời gian suy luận phía máy chủ P95 = 5,9 ms (lúc rảnh 6,2 ms). Phải đo lại với PhoBERT khi có mô hình của Khoa; số đo này không thay cho số 82,23/121,50 ms của mục 7.3.1.

## 5. Quy ước khi tính chỉ số theo dõi (Bảng 5.55)

- Cột `threshold` luôn là **ngưỡng trên**. Chỉ số hai phía (below_tau_rate, mean_length) bật cờ khi ra ngoài [2 × nền − threshold, threshold]. Ví dụ below_tau_rate: nền 0,2273, threshold 0,2773, tức khoảng 17,73–27,73%.
- `flagged` xét **từng lượt**. Điều kiện "chỉ số có nhãn bật cờ 2 lượt liên tiếp" của QT-04 được đọc từ chuỗi lượt khi hiển thị ở UC20/MH-22, không lưu riêng. TC-60 vẫn đúng.
- Nền của author_correction_rate = trung bình 4 lượt theo lịch đầu tiên của cùng mô hình có đủ mẫu; chưa đủ 4 lượt thì để trống nền và ngưỡng.
- Cỡ mẫu tối thiểu: 200 khía cạnh với các tỉ lệ, 500 đánh giá với PSI (theo báo cáo). Báo cáo chưa nêu cho mean_length và latency_p95_ms; codebase tạm dùng **200 đánh giá** và **100 lần gọi /analyze**.
- latency_p95_ms tính trên các lần gọi /analyze từ lúc lượt trước bắt đầu (lượt đầu tiên: từ khi tiến trình khởi động). Số liệu giữ trong bộ nhớ, khởi động lại thì mất và lượt kế tiếp ghi "chưa đủ mẫu".
- oov_rate dùng từ vựng Train sau đúng chuỗi tiền xử lý của mô hình (chuẩn hóa, teencode, VnCoreNLP, chữ thường). Nền đo trên Test: **1,74%**, ngưỡng = 1,5 × nền. mean_length (âm tiết sau chuẩn hóa): nền Train **36,7**. Từ vựng có **9.145 từ**. Tệp nền `backend/app/batch/monitor_baseline.json` sinh bằng `python -m app.cli build-monitor-baseline`.
- prediction_psi để nền trống cho tới khi có `monitoring_baseline.json` của Khoa (cấu hình `MONITORING_BASELINE_FILE`). Định dạng cần: `{"prediction_distribution": {"BATTERY": [không đề cập, khen, chê, trung tính], ...}}` cho 10 khía cạnh, là phân phối dự đoán của mô hình trên tập kiểm thử.
- label_review_correction_rate: GĐ2, chưa tính.

## 6. IQR (mục 5.3.6)

- Tứ phân vị tính bằng nội suy tuyến tính giữa các giá trị đã sắp xếp. Cách này cho đúng Bảng 5.48: Q1 35,5%, Q3 47,4%, hàng rào 17,8% / 65,2%; có test.
- **Tứ phân vị và hàng rào tính riêng theo từng khía cạnh và từng `data_group` (Nhóm A, Nhóm B), không gộp** (quyết định 30/11/2026). Trong mỗi nhóm, chỉ xét sản phẩm đủ điều kiện (n ≥ 8); cần ít nhất 2 sản phẩm đủ điều kiện mới tính hàng rào.
- Lý do: bình luận Nhóm B được gán ngẫu nhiên (mục 5.2.6), nên điểm của các sản phẩm Nhóm B dồn sát trung bình chung và làm hẹp IQR. Nếu gộp chung, với nhãn gốc của dữ liệu đã nạp, hàng rào hẹp lại và **4 máy Nhóm A bị cờ chê bất thường ở Đánh giá chung** (Galaxy A50s, Galaxy A51, Galaxy A70, Redmi Note 9S), trái với Bảng 5.48 và đoạn "toàn Nhóm A không dòng máy nào bị gắn cờ chê bất thường".
- Kiểm chứng (test `backend/tests/test_iqr_real_data.py`, nhãn gốc UIT-ViSFD trên 30 sản phẩm và 8.812 đánh giá đã nạp): tách theo nhóm thì Nhóm A ở Hiệu năng chỉ gắn cờ **A08 iPhone 7 Plus, tốt bất thường**; ở Đánh giá chung không gắn cờ máy nào; toàn Nhóm A không có cờ chê bất thường.
- Chỗ cần sửa trong báo cáo: mục 5.3.6, đoạn "Phát hiện khía cạnh bất thường": nói rõ hàng rào tính riêng cho từng nhóm dữ liệu và nêu lý do trên. Mục 5.2.6 (hệ quả của việc gán ngẫu nhiên Nhóm B) có thể thêm hệ quả này.

## 7. API danh mục và gợi ý (UC01–UC04, Bảng 5.56) — bổ sung 01/12/2026

Codebase đã làm đủ 6 endpoint của Bảng 5.56 cho UC01–UC04 (`GET /products`, `/brands`, `/products/{id}`, `/products/{id}/aspects`, `/products/{id}/reviews`, `/recommendations`); test bám TC-01 → TC-16. Các điểm báo cáo chưa nêu, codebase đang làm như sau:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| **Endpoint mới `GET /aspects`** (công khai) | Trả 10 khía cạnh: code, name_vi, sort_order. Màn hình gợi ý cần danh sách này trước khi người dùng chọn (UC04 bước 2) | Thêm một dòng vào Bảng 5.56 |
| Tỉ lệ vị trí dành cho sản phẩm chưa đủ dữ liệu (UC04 bước 5) | Mỗi vị trí thứ 5 (5, 10, 15…) dành cho sản phẩm có ít nhất một khía cạnh đã chọn dưới 8 lượt nhắc, xếp theo điểm tổng hợp; hết loại nào thì lấp bằng loại còn lại. Cấu hình `RECOMMEND_EXPLORE_EVERY` = 5 (20%) | Mục 5.3.6 "Cân bằng khám phá và khai thác": nêu tỉ lệ 1/5 |
| Tỉ lệ trong câu giải thích (UC04 bước 6, TC-14) | Tỉ lệ **thô** n_pos / n_total và số lượt nhắc, khớp bảng thống kê. Điểm đã làm mịn chỉ dùng để xếp hạng. Khía cạnh dưới 8 lượt nhắc: "chưa đủ dữ liệu thống kê về … (n lượt nhắc)" | UC04 bước 6: ghi rõ tỉ lệ thô |
| Sản phẩm ngừng kinh doanh | `GET /products` và `/recommendations` chỉ trả sản phẩm `status = active`; trang chi tiết vẫn mở được (đơn cũ còn trỏ tới) | UC01: thêm quy tắc nghiệp vụ |
| Nhãn hiển thị ở UC03 | Lấy từ lượt đã công bố (kết quả hiệu lực), chỉ nhãn có độ tin cậy ≥ τ, giống thống kê | UC03: ghi rõ |
| Lọc đánh giá chỉ theo cực mà không chọn khía cạnh | 422; mã khía cạnh lạ cũng trả 422 | Bảng 5.56 dòng `/products/{id}/reviews` đã có 422 |
| Trước lượt công bố đầu tiên | `/products/{id}/aspects` trả 10 khía cạnh với n = 0, điểm = P_global, `run_id = null` | Không cần sửa |
| Tham số khía cạnh của gợi ý | `aspects=BATTERY,CAMERA` (phân tách bằng dấu phẩy) hoặc lặp tham số | Không cần sửa |

## 8. Giỏ hàng, đặt hàng, thanh toán, đơn của tôi (UC24–UC27) — bổ sung 01/12/2026

Codebase đã làm 10 endpoint của Bảng 5.56 cho UC24–UC27; test bám **TC-29 → TC-40**. TC-33 (hai người mua cùng giành chiếc máy cuối) và trường hợp gửi lặp cùng khóa **đồng thời** được test trên CSDL thật với hai kết nối chạy song song. Các điểm báo cáo chưa nêu:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| Gửi lặp `Idempotency-Key` **đồng thời** (không chỉ tuần tự) | Đặt hàng của **cùng một người mua** được xếp hàng bằng `pg_advisory_xact_lock`, rồi kiểm tra lại khóa trùng. Nếu không làm vậy, yêu cầu thứ hai chờ ở khóa dòng sản phẩm, sau đó báo hết hàng thay vì trả lại đơn vừa tạo (lỗi do test phát hiện). Người mua khác nhau vẫn đặt hàng song song | Mục 5.3.3 "Đặt hàng và thanh toán": thêm một câu về khóa theo người mua |
| Phản hồi khi gửi lặp | 201 với **đúng** nội dung của lần đầu (cùng id, mã đơn, tổng tiền) | UC25 3c: không cần sửa |
| Khóa dòng sản phẩm | `SELECT … FOR UPDATE` theo thứ tự id tăng dần, để hai đơn có nhiều sản phẩm không khóa chéo nhau (deadlock) | Mục 5.3.3: có thể thêm |
| Mã đơn | `DH` + ngày (yyMMdd, giờ VN) + 6 ký tự hex ngẫu nhiên, ví dụ `DH261201A3F09C` (14 ký tự) | Không cần sửa |
| Mã lỗi mới | `PRODUCT_UNAVAILABLE` (409, thêm vào giỏ sản phẩm ngừng bán); `PAYMENT_ALREADY_PROCESSED` (409, `POST /mock-pay` lần hai, TC-37); `CHECKOUT_RETRY` (503, hiếm, khi trùng mã đơn 3 lần) | Bảng 5.56: cột mã lỗi của `/cart/items` và `/mock-pay` |
| `redirect_url` của đơn trực tuyến | `/thanh-toan/{payment_id}` (route Frontend, cấu hình `MOCK_PAY_PAGE_PREFIX`); phản hồi kèm `payment_id` | Không cần sửa |
| Trang thanh toán (`GET /mock-pay/{id}`) | Trả số tiền, mã đơn, trạng thái, `qr_content` (chuỗi để Frontend vẽ mã QR). Thanh toán COD hoặc của người khác: 404 | Không cần sửa |
| Hủy đơn của người mua (UC27) | Hoàn tồn kho (`order_cancel`); thanh toán đang chờ → `failed`; đã thanh toán trực tuyến → `refund_pending` (UC27 bước 6) | Không cần sửa |
| Kiểm tra dữ liệu nhận hàng | Số điện thoại `0` hoặc `+84` rồi 9–10 chữ số (bỏ khoảng trắng, dấu chấm, gạch); địa chỉ 5–500 ký tự; số lượng mỗi dòng 1–99 | UC25 3a: có thể nêu |
| Quyền | Giỏ hàng, đặt hàng, thanh toán, đơn của tôi: chỉ vai trò người mua; nhân viên gọi nhận 403 | Không cần sửa |
| Phí giao hàng | Hằng số cấu hình `SHIPPING_FEE` = 30.000 đ (giá trị tạm; mục 11 của danh sách chờ quyết định) | Duy chốt con số |

## 9. Sửa API theo yêu cầu của Frontend — bổ sung 02/12/2026

Phần lớn đã có trong báo cáo v4.10.12 (TC-64, TC-66 có test). Các điểm báo cáo chưa nêu, codebase đang làm như sau:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| Mã `sku` của 30 máy | Dùng mã danh mục có sẵn: `A01`–`A08`, `B01`–`B22` (Duy đồng ý 02/12). `load-catalog` nhận ra sản phẩm theo `sku`, không theo tên, nên đổi tên máy rồi nạp lại không sinh máy trùng | Mục 5.2.6: có thể nêu |
| Mua ngay (`items` của `POST /orders`) | 1–50 dòng, mỗi sản phẩm một dòng. Danh sách rỗng, sản phẩm lặp, mã không tồn tại hoặc trường lạ trong thân yêu cầu: 422. Không đủ hàng: 409 `OUT_OF_STOCK` | Bảng 5.56: có thể nêu |
| Khía cạnh nổi bật trên thẻ | `top_praise`: tỉ lệ khen thô cao nhất; `top_complaint`: tỉ lệ chê thô cao nhất. Bằng nhau thì lấy khía cạnh nhiều lượt nhắc hơn. Chưa có lượt công bố thì `is_new = true`, hai trường kia là `null` | Bảng 5.56 dòng `/products` |
| Câu giải thích gợi ý | Khía cạnh dưới 8 lượt nhắc: "Chưa đủ dữ liệu ở lưu trữ (3 lượt nhắc)." (thay câu ở mục 7). "Được xếp cao vì" chỉ ghi cho sản phẩm đủ dữ liệu ở tối đa 3 vị trí đầu và không quá nửa danh sách trả về | UC04 bước 6 |
| Làm tròn phần trăm | Nửa làm tròn lên (12,5% → 13%), giống `Math.round` của Frontend, để câu giải thích khớp bảng thống kê | Không cần sửa |
| Phân biệt lượt theo lịch (`scheduled` của `/admin/runs`) | Không thêm cột. Lượt theo lịch ghi `audit_logs`: `run.start`, người thực hiện trống, `detail.scheduled = true`; `scheduled` đọc từ dòng này. Lượt theo lịch tạo trước 02/12 không có dòng đó nên hiện `false` | UC19 hoặc DR-09: lượt theo lịch cũng ghi nhật ký, người thực hiện là hệ thống |
| Người thực hiện trong lịch sử đơn của người mua | "Bạn" hoặc "Cửa hàng", không lộ tên nhân viên; việc hệ thống tự làm cũng ghi "Cửa hàng" | UC27: có thể nêu |
| Địa chỉ khách để giới hạn `/analyze` | Backend chỉ tin `X-Forwarded-For` khi yêu cầu đến từ mạng nội bộ của Docker Compose (`DOCKER_SUBNET`, mặc định `172.30.61.0/24`), nên khách không giả địa chỉ được | Mục 5.3.1: có thể thêm một câu |

## 10. Xử lý đơn và hoàn tiền (UC28) — bổ sung 02/12/2026

Codebase đã làm 4 endpoint `/admin/orders` của Bảng 5.56; test bám TC-41 → TC-43, TC-65 và luồng 4b (hai nhân viên cùng cập nhật, kết nối thật). Các điểm báo cáo chưa nêu:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| Thời gian chờ (`sort = waiting_longest`) | Tính từ lúc đặt đơn (`created_at`), không từ lần đổi trạng thái gần nhất. Là cách sắp mặc định | UC28 bước 1: có thể nêu |
| `sort` và `sort_by` cùng có mặt | `sort_by` được ưu tiên. Cột trạng thái xếp theo tiến trình đơn, không theo chữ cái | Bảng 5.56: có thể nêu |
| `counts` | Tính trên toàn cửa hàng, không đổi theo bộ lọc `status`, `q` | Bảng 5.56: có thể nêu |
| `customer_name` | Tên người nhận trên đơn, không phải tên tài khoản | Không cần sửa |
| Ghi chú khi hoàn tiền | Không bắt buộc. Báo cáo chỉ ghi bắt buộc với lý do hủy | UC28 3b: nói rõ |
| Đơn chờ thanh toán | Không có trong danh sách; nhân viên mở bằng id thì xem được nhưng không đổi được trạng thái (409) | UC28 quy tắc nghiệp vụ: có thể nêu |
| Thanh toán COD khi nhân viên hủy đơn | `pending` → `failed`, giống khi người mua hủy | Không cần sửa |
| Nhật ký | Đổi trạng thái ghi `order_status_history`, hoàn tiền ghi `payments.refunded_by`; không ghi thêm `audit_logs` (danh sách thao tác ở UC19 không có xử lý đơn) | Không cần sửa |

## 11. Viết đánh giá và xác nhận khía cạnh (UC10) — bổ sung 18/12/2026

Codebase đã làm 2 endpoint của Bảng 5.56 cho UC10; test bám TC-44 → TC-49, kèm trường hợp bấm gửi hai lần cùng lúc (kết nối thật: một yêu cầu thành công, yêu cầu kia nhận 409). Các điểm báo cáo chưa nêu:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| Thứ tự ở UC10 bước 4–5 | Gọi mô hình **trước**, rồi mới lưu đánh giá. Nếu mô hình lỗi thì không có gì được lưu và người mua gửi lại được; lưu trước thì người mua bị chặn bởi `ALREADY_REVIEWED` mà không thấy kết quả phân tích | Hình 5.14: có thể đổi thứ tự hai bước, hoặc ghi chú |
| Dòng đơn không tồn tại | 404 `NOT_FOUND` (Bảng 5.56 chưa ghi 404 cho `POST /order-items/{id}/review`). Dòng đơn của người khác: 403 như luồng 3a | Bảng 5.56: thêm 404 |
| `review.labels` trong phản hồi | Rỗng: nhãn công khai chỉ có sau lượt batch được công bố. Kết quả phân tích cho người viết nằm ở `analysis` | Không cần sửa |
| Nhãn mô hình khi xác nhận | Không lưu kết quả phân tích tức thời (lược đồ không có chỗ). Khi người viết gửi xác nhận, Backend chạy lại mô hình trên nội dung đánh giá để lấy `model_polarity`, `model_confidence`; cùng mô hình và cùng văn bản cho cùng kết quả. Nhãn dưới τ cũng tính là nhãn của mô hình (người viết thấy chúng, ghi "chưa chắc chắn") | Mục 5.3.3 "Xử lý đơn và viết đánh giá": có thể thêm một câu |
| Nội dung `items` khi xác nhận | Chỉ lưu các khía cạnh được gửi; Frontend gửi mọi khía cạnh mô hình nhận ra (giữ, sửa hoặc bỏ) và các khía cạnh người viết thêm. Bỏ (`polarity = null`) một khía cạnh mô hình không nhận ra, mã khía cạnh lạ, khía cạnh lặp, danh sách rỗng: 422 | Bảng 5.56: có thể nêu |
| Ngày đăng | `posted_at` là ngày viết theo giờ Việt Nam | Không cần sửa |

## 12. Sản phẩm và tồn kho (UC15) — bổ sung 18/12/2026

Codebase đã làm 7 endpoint `/admin/products` của Bảng C.1; test bám TC-51 → TC-53, kèm trường hợp ghi hư hỏng đúng lúc có người đặt chiếc cuối (kết nối thật: tồn kho không âm, lịch sử khớp tồn kho). Các điểm báo cáo chưa nêu:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| **Nhóm dữ liệu của sản phẩm mới** | `data_group = 'B'` (cột bắt buộc, chỉ nhận A hoặc B). Sản phẩm mới không có bình luận UIT-ViSFD nên xếp vào nhóm danh mục mô phỏng; hàng rào IQR tính trong nhóm B | Mục 5.2.6 hoặc 5.3.5: nêu quy tắc. **Cần Duy duyệt** |
| Tồn kho ban đầu | Sản phẩm mới có tồn kho 0; muốn bán phải ghi một lần nhập hàng, nên mọi chiếc đều có dòng lịch sử | UC15: có thể nêu |
| Mã sản phẩm | Bỏ khoảng trắng hai đầu và chuyển chữ hoa (`b23` → `B23`) trước khi kiểm trùng | Không cần sửa |
| Ảnh | `images` là danh sách ảnh; ảnh đầu tiên thành ảnh đại diện `image_url`. Danh sách rỗng thì không có ảnh đại diện | Mục 5.3.5 (đã nêu hai cột): có thể nêu quy tắc ảnh đầu |
| `PUT` thiếu `description`, `specs`, `images` | Giữ giá trị cũ; gửi `""` hoặc `[]` để xóa | Không cần sửa |
| Thông số | Bảng phẳng: khóa là chữ, giá trị là chữ, số hoặc đúng/sai; tối đa 50 dòng | Không cần sửa |
| Danh sách | Gồm cả sản phẩm ngừng kinh doanh; `q` tìm theo tên hoặc mã; sắp hết là tồn 1–5; mặc định theo thứ tự thêm vào | Không cần sửa |
| Điều chỉnh tồn kho | Khóa dòng sản phẩm như lúc đặt hàng. Nhập hàng và hư hỏng phải lớn hơn 0; kiểm kê trùng số hiện có trả 422 vì không có gì thay đổi (CHECK `quantity <> 0`). Báo `NEGATIVE_STOCK` kèm tồn hiện tại | UC15 4a: có thể nêu |
| Lịch sử tồn kho | Trả toàn bộ, mới nhất trước, không chia trang; dòng do đặt hoặc hủy đơn có người thực hiện trống và mã đơn | Không cần sửa |
| Nhật ký thao tác | Thêm, sửa, ngừng bán sản phẩm không ghi `audit_logs` (danh sách thao tác ở UC19 không có); điều chỉnh tồn kho đã có người thực hiện trong `inventory_movements` | Nếu muốn ghi: thêm vào UC19, DR-09 |

## 13. Tra cứu đánh giá (UC16) — bổ sung 18/12/2026

Codebase đã làm `GET /reviews/search` và `GET /reviews/{id}/order` (Bảng C.1) cho CSKH và quản lý ngành hàng; test bám TC-54. Các điểm báo cáo chưa nêu:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| Nguồn nhãn | Nhãn lấy từ lượt batch **đã công bố** (cùng nguồn với số liệu công khai), gồm cả nhãn dưới τ kèm `below_tau = true` ("chờ xác nhận"). Đánh giá chưa vào lượt nào thì danh sách nhãn rỗng; chưa có lượt công bố thì lọc theo nhãn trả rỗng | UC16 bước 3: có thể nêu "nhãn của lượt đã công bố" |
| Lọc theo nhãn | `aspect`, `polarity`, `below_tau` phải đúng **trên cùng một nhãn** (đúng TC-54). `below_tau=false` là nhãn từ τ trở lên | Không cần sửa |
| Từ khóa | `q` tìm trong nội dung, không phân biệt hoa thường; `%`, `_` là ký tự thường | Không cần sửa |
| Sắp xếp | Không có `sort_by`: mới nhất trước theo ngày đăng. `created_at` sắp theo ngày đăng (`posted_at`); `confidence` theo độ tin cậy thấp nhất của các nhãn; đánh giá không có nhãn luôn ở cuối | Bảng C.1: có thể đổi tên cột sắp xếp thành ngày đăng |
| Đánh giá ngừng hiển thị | Chưa lọc `moderation_status` (GĐ1 mọi đánh giá đều `visible`) | Không cần sửa |
| Đơn liên quan | Trả mã đơn, trạng thái, ngày giao (thời điểm chuyển sang `delivered` trong `order_status_history`), **phương thức** và trạng thái thanh toán (lần thanh toán mới nhất), sản phẩm với tên, đơn giá lúc đặt và số lượng. Không có tên, số điện thoại, địa chỉ người nhận | Bảng C.1: thêm "phương thức thanh toán" nếu Duy đồng ý |
| 404 | Đánh giá không tồn tại và đánh giá UIT-ViSFD (không gắn đơn) cùng trả `NOT_FOUND` | Không cần sửa |
| Nhật ký thao tác | Tra cứu chỉ đọc, không ghi `audit_logs` | Không cần sửa |

## 14. Bảng điều khiển phản hồi (UC12) và nhật ký thao tác — bổ sung 18/12/2026

Codebase đã làm `GET /dashboard/aspects` (test bám TC-50, số tính tay) và `GET /admin/audit-logs`. Các điểm báo cáo chưa nêu:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| **Cách tính theo thời gian** | `product_aspect_summary` chỉ có số liệu toàn thời gian, nên bảng điều khiển đếm lại từ nhãn (từ τ trở lên) của **lượt đã công bố**, lọc theo ngày đăng, rồi làm mịn bằng cùng công thức. Với `period = all` số liệu trùng `product_aspect_summary` (test kiểm) | Mục 5.3.4 hoặc UC12 bước 3: có thể nêu "tính lại từ kết quả của lượt đã công bố" |
| Khoảng thời gian | `7d` = 7 ngày tính đến `as_of`, gồm cả ngày đó (giờ Việt Nam). Đánh giá không có ngày đăng (973 bình luận UIT-ViSFD) chỉ tính trong `all` | Không cần sửa |
| **Mốc tính khoảng thời gian** (Duy chốt 18/12, phương án B) | Ngày đăng của bình luận UIT-ViSFD từ 12/2016 đến 08/2020, nên "7 ngày trước hôm nay" luôn rỗng. Các khoảng 7, 30, 90 ngày được tính **lùi từ ngày đăng mới nhất** trong các đánh giá được tính (không quá hôm nay), gồm cả ngày đó; phản hồi trả mốc này ở `as_of` để giao diện ghi "tính đến dd/mm/yyyy". Khi người mua đã viết đánh giá thì mốc là hôm nay. Không sửa dữ liệu gốc | **UC12 bước 3**: "7, 30, 90 ngày gần nhất tính đến ngày đăng mới nhất"; Bảng C.1 thêm `as_of`. Ghi vào DACN_03 |
| Sản phẩm hiển thị | Sản phẩm đang bán và có ít nhất một đánh giá trong khoảng thời gian; không hiện sản phẩm ngừng kinh doanh | Không cần sửa |
| Đánh giá được tính | `visible` và đối tượng phản hồi là sản phẩm hoặc chưa phân loại (GĐ1 để trống, Bảng 5.8) | Không cần sửa |
| `anomaly` | Tính lại bằng IQR hai tầng **riêng từng nhóm dữ liệu** trên cùng khoảng thời gian, trên mọi sản phẩm đang hiện **trước** khi lọc hãng (lọc hãng không làm đổi cờ). Giao diện GĐ1 chưa hiện cờ (UC13 thuộc GĐ2) | Không cần sửa |
| Thẻ chỉ số | `review_count` = số đánh giá được tính; `negative_rate` = lượt chê / mọi lượt nhắc (từ τ trở lên) | UC12 bước 2: có thể nêu định nghĩa |
| Trung vị | Trên các ô đủ dữ liệu (≥ 8 lượt nhắc) của khía cạnh; không có ô nào thì `null` | Không cần sửa |
| Chưa có lượt công bố | 200 với `run_id = null`, danh sách rỗng (tiền điều kiện chưa đạt nhưng không coi là lỗi) | Không cần sửa |
| Nhật ký thao tác | Mặc định mới nhất trước. `actor` là họ tên, thao tác do lịch tự chạy ghi "Hệ thống". `target` là tên hiển thị: tên tài khoản, "Lượt #12", "Lịch chạy batch", tên sản phẩm, mã đơn, tên mô hình. Sắp `target` theo tên hiển thị này. Các mã `action` đang có: `user.create`, `user.update`, `run.start`, `run.publish`, `run.reject`, `batch.schedule_update`, `batch.schedule_skipped` | Bảng C.1: có thể liệt kê mã action |

## 15. Sắp xếp danh sách tài khoản (BE-12) — bổ sung 18/12/2026

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| `last_login_at` | Thời điểm tạo phiên đăng nhập mới nhất trong `auth_sessions` (mỗi lần đăng nhập tạo một phiên); chưa đăng nhập lần nào thì `null` | Bảng C.1 `GET /admin/users`: thêm trường |
| Sắp xếp | `sort_by` = `full_name`, `role`, `is_locked`, `last_login_at`; `role` theo thứ tự khai báo của kiểu `user_role` (người mua, bán hàng, ngành hàng, CSKH, quản trị). Không có `sort_by`: thứ tự tạo tài khoản | Bảng C.1: thêm tham số |

## 16. Mô hình: xem, duyệt, khôi phục (UC20, UC22) — bổ sung 18/12/2026

Codebase đã làm `GET /admin/models`, `GET /admin/models/{id}`, `POST /admin/models/{id}/approve`, `/reject`, `/restore`; test bám TC-57. Các điểm báo cáo chưa nêu hoặc phải sửa:

| Điểm | Codebase | Chỗ cần sửa trong báo cáo |
|---|---|---|
| **Quay lại mô hình cũ** (Duy đồng ý 02/12) | Khi lượt chạy lại toàn bộ của mô hình mới bị từ chối ở UC23 hoặc kết thúc `failed` (kể cả tiến trình chết giữa chừng), mô hình của lượt đang công bố hoạt động lại và mô hình mới thành `retired`; ghi `audit_logs` `model.rollback`. Chạy lại toàn bộ bằng chính mô hình đang dùng thì không đổi mô hình | **UC23 4a** (và luồng `failed` ở 5.3.3, Hình 5.24): thêm "mô hình trước hoạt động lại, mô hình mới ngừng dùng" |
| Duyệt khi đang có lượt khác | Đang có lượt chạy: 409 `RUN_IN_PROGRESS`; đang có lượt chờ công bố: 409 `PUBLISH_PENDING`. Không thay đổi gì | UC22: có thể thêm luồng thay thế |
| `approved_at`, `approved_by` khi từ chối | CHECK của `model_versions` bắt buộc `approved_at` với mọi trạng thái khác `candidate`, nên khi từ chối ứng viên hai cột này ghi **người và thời điểm quyết định**. Lịch sử đầy đủ ở `audit_logs` (`model.approve`, `model.reject`, `model.restore`, `model.rollback`, kèm ghi chú) | Bảng 5.45 (mô tả cột): "thời điểm quyết định gần nhất" |
| Khôi phục | Chỉ phiên bản `retired`, khi chưa có ứng viên; giữ nguyên `approved_at` cũ (CHECK cho phép), sau đó đi qua đúng hai điểm duyệt | Không cần sửa |
| Bootstrap, ECE, F1 từng khía cạnh | Đọc từ `model_versions.metrics` do script huấn luyện ghi; Backend trả nguyên đối tượng, không tính lại | Mục 5.3.6: nêu tên khóa khi Khoa chốt |
| Số đánh giá người viết sửa | Số đánh giá có ít nhất một khía cạnh người viết chọn khác mô hình (kể cả bỏ khía cạnh), tính từ `created_at` của mô hình đang hoạt động; so với mốc 780 (cấu hình `retrain_review_target`). Số ngày từ lần huấn luyện tính từ `created_at` của mô hình đang hoạt động; mốc 90 ngày ở cấu hình `retrain_after_days` | UC20 bước 2: có thể nêu cách đếm |
| Mô hình suy luận | Sau khi duyệt, phân tích mới (lượt batch, `/analyze`) dùng mô hình đang hoạt động. **Hiện Backend chỉ có mô hình giả nạp một lần**; khi có `PhoBertPredictor` cần nạp theo `artifact_path` của mô hình đang hoạt động | Không cần sửa |
