# Frontend gửi Backend: phần cần bổ sung

> Huy (Frontend) gửi Duy (Backend), 02/12/2026. Từ nay Frontend gom mọi việc cần Backend vào tệp này. Có việc mới thì gửi lại cả tệp; phần đổi so với lần trước ghi ở mục cuối.
>
> Đối chiếu với `Aspectra-core` commit `29676c8` và báo cáo v4.10.9 (`Aspectra-context` commit `ac16b84`). Hai bên chưa chạy thật với nhau.

## Đọc nhanh

- **Báo cáo gốc là v4.10.9.** Frontend từng làm theo bản PDF in lúc 22:30 ngày 24/11, nên có thêm một số trường, điểm cuối và màn mà v4.10.9 chưa có. Tệp này liệt kê phần Backend cần bổ sung cho các chỗ đó (mục 1, 2) và chỗ báo cáo cần sửa (mục 3).
- **Frontend đã đổi theo tên trường của Backend**, kiểu dữ liệu sinh từ OpenAPI thật: `{error: {code, message, fields}}`, `posted_at`, `aspect_code`, `enough_data`, `qr_content`… Nhờ Backend giữ nguyên các tên đang có; muốn đổi thì báo trước.
- **Phần Backend chưa có thì Frontend tự ẩn khi nối thật**, nên nối sớm cũng không lỗi. Backend làm xong mã BE nào thì báo, Frontend bật phần đó.
- **Đặc tả chạy được** nằm ở repo `Aspectra-ui`. Backend không bắt buộc dùng đúng tên Frontend đề xuất; dùng đúng thì Frontend không phải sửa gì.

| Tệp | Có gì |
|---|---|
| `src/api/wire.ts` | Tên và kiểu các trường đề xuất, chú thích mã BE |
| `src/api/types.ts` | Kiểu dữ liệu của các điểm cuối chưa có |
| `src/mocks/routes/*.ts` | Luật nghiệp vụ, mã lỗi, phân quyền của từng điểm cuối |
| `src/api/api.*.test.ts` | Ca kiểm thử, dùng làm ca nghiệm thu |

**Thứ tự nên làm:**
1. BE-01, BE-03.
2. UC28 kèm BE-29.
3. UC10.
4. UC15.
5. UC16.
6. UC12.
7. UC20, UC22.

Mức:

| Mức | Nghĩa |
|---|---|
| **Chặn** | Chưa có thì chức năng không dùng được hoặc chạy sai |
| **Nên có** | Chạy được nhưng màn hình thiếu dữ liệu |
| **Nhỏ** | Lúc nào làm cũng được |

## Đã chốt ngày 02/12

| # | Chốt | Backend |
|---|---|---|
| Q1 | Báo cáo gốc là v4.10.9 | |
| Q2 | Danh mục 30 máy của Backend | Không phải làm gì. Frontend chuyển sang sau buổi thuyết trình 02/12. Ảnh của 7 máy Nhóm A có sẵn ở Frontend (`/products/<slug>-1.webp`), Backend điền được vào `image_url` |
| Q3 | Giữ trạng thái thanh toán `refunded` và nút "Đánh dấu đã hoàn tiền" ở MH-13 | BE-29 |
| Q6 | Gợi ý gắn "chưa đủ dữ liệu" khi **ít nhất một** khía cạnh đã chọn dưới 8 lượt nhắc | `recommendation.py` đang làm đúng, giữ nguyên |

Q4 (MH-08 không ghi "giả lập") và Q5 (ngưỡng theo dõi theo v4.10.9) chỉ Frontend sửa, đã xong.

Còn mở:
- Q7: theme Sao vàng so với Bảng D.1.
- Q8: phần Giai đoạn 2 Frontend đã dựng. BE-27 chờ Q8.

## 1. Sửa phần Backend đã có

### Chặn

| Mã | Chỗ | Hiện tại | Cần |
|---|---|---|---|
| BE-01 | `POST /orders`, `CheckoutIn` (`schemas/orders.py`) | Không nhận `items`. Trường lạ bị bỏ qua, nên nếu Frontend gửi `items` thì đơn thành cả giỏ hàng | Nhận `items: [{product_id, quantity}]` tùy chọn, dùng cho Mua ngay và Đặt lại đơn. Có `items` thì chỉ đặt các dòng đó, không đọc và không xóa giỏ; không có thì như cũ. Nên đặt `extra="forbid"` để trường lạ trả 422. Hai nút này đang ẩn tới khi có BE-01 |
| BE-03 | `ProductCard` (`GET /products`, gợi ý) | Thiếu tồn kho, cờ máy mới, mã hãng | Thêm `stock`, `is_new` (đúng khi chưa khía cạnh nào đủ 8 lượt nhắc), `brand_id`. Thiếu `stock` thì danh sách không hiện được "Tạm hết hàng" |

### Nên có

| Mã | Chỗ | Hiện tại | Cần |
|---|---|---|---|
| BE-04 | `GET /products` | Không có khía cạnh nổi bật, trong khi MH-01 ở Bảng 5.57 yêu cầu | `top_praise`, `top_complaint`: `{aspect_code, ratio, n_total}` hoặc `null`. Chỉ xét khía cạnh đủ 8 lượt nhắc, không tính Đánh giá chung |
| BE-05 | `GET /products/{id}` | Một ảnh, không có mô tả | `images: string[]`, `description`, `is_new`. Cần BE-14 trước |
| BE-06 | `GET /products/{id}/reviews` | Không có nguồn đánh giá; mặc định 20 dòng | `source`: `visfd` hoặc `user`, để gắn nhãn "Đã mua hàng". Mặc định 10 dòng, mới nhất trước |
| BE-07 | `GET /me/orders/{id}` | Dòng đơn không có ảnh. Lịch sử không có người thực hiện, trong khi QT-06, UC28 yêu cầu | Dòng đơn thêm `image_url`, `review_id`. Mỗi dòng lịch sử thêm `actor_name`; với người mua chỉ cần "Cửa hàng" hoặc "Bạn" |
| BE-08 | `GET /me/orders` | `item_count` là tổng số lượng; không có tên sản phẩm | Thêm `first_item_name`, `line_count`, để MH-10 ghi "Vexo V20 và 1 sản phẩm khác" |
| BE-09 | Giới hạn lượt của `/analyze` (`analyze.py`) | Đếm theo `request.client.host`. Sau nginx hoặc proxy, mọi khách vãng lai cùng một địa chỉ, nên **cả hệ thống dùng chung 10 lượt mỗi phút** | Chạy uvicorn với `--forwarded-allow-ips` gồm địa chỉ của nginx, để đọc `X-Forwarded-For`. nginx của Frontend đã gửi header này |
| BE-10 | Câu giải thích gợi ý (`recommendation.py`) | Máy nào đủ dữ liệu cũng ghi "Được xếp cao vì", kể cả hạng cuối. Với Đánh giá chung, câu thành "khen đánh giá chung" | Chỉ các hạng đầu (tối đa ba, không quá nửa danh sách) ghi "Được xếp cao vì"; các hạng sau ghi "Xếp hạng như vậy vì". Đánh giá chung ghi "khen chung" |
| BE-11 | Thứ tự khi bằng điểm (`recommendation.py`) | Theo id | Bằng điểm sau khi làm tròn 0–100 thì máy nhiều lượt nhắc hơn đứng trước. MH-03 đang giải thích quy tắc này cho người mua |
| BE-12 | `GET /admin/users` và các danh sách của nhân viên | Không có `last_login_at`; không nhận tham số sắp xếp, nên bấm tiêu đề cột không có tác dụng | Thêm `last_login_at` (lấy từ `auth_sessions`). Thêm `sort_by`, `order` (bảng dưới) |
| BE-13 | `RunOut` | Lượt theo lịch ghi `triggered_by = set_by`, nên không phân biệt được với lượt bấm tay | Thêm `scheduled: bool`, `model_name` |
| BE-28 | Repo `Aspectra-core` | Chưa có `.gitattributes`. Clone trên Windows thì `backend/docker-entrypoint.sh` thành CRLF, container không chạy được | Thêm `.gitattributes` có dòng `*.sh text eol=lf` |

Tham số sắp xếp của BE-12:
- `order` nhận `asc` hoặc `desc`, mặc định `asc`.
- Sắp xếp trước khi chia trang; giá trị trống luôn ở cuối.
- Cột hoặc chiều sai thì trả 422 `VALIDATION_ERROR`.

| Điểm cuối | `sort_by` nhận |
|---|---|
| `GET /admin/users` | `full_name`, `role`, `is_locked`, `last_login_at` |
| `GET /admin/orders` | `code`, `created_at`, `customer_name`, `total`, `status`, `payment` |
| `GET /admin/products` | `name`, `price`, `stock`, `avg_star`, `status` |
| `GET /reviews/search` | `created_at`, `star`, `product`, `confidence` (độ tin cậy thấp nhất trong các nhãn), `source` |
| `GET /admin/audit-logs` | `created_at`, `actor`, `action`, `target` |

### Nhỏ

- **BE-02:** `redirect_url` đang là `/thanh-toan/{payment_id}`. Frontend đã mở được đường dẫn này, không bắt buộc đổi. Báo cáo chỉ cần ghi đúng giá trị Backend giữ.
- Giá trị trong `fields` đang là tiếng Anh (`"requested 2, available 0"`, `"Field required"`), mà giao diện hiện chúng dưới ô nhập. Nên đổi sang tiếng Việt, hoặc trả số (`available: 0`).
- `EMAIL_EXISTS` nên kèm `fields.email`, để báo lỗi ngay tại ô.
- `q` của `GET /products` chưa thoát `%` và `_` (`repositories/catalog.py`): tìm "%" ra mọi sản phẩm.
- Dòng giỏ hàng nên có `brand` (tên hãng).
- `docker-compose.yml` chưa có service frontend (NF-05). `Aspectra-ui` đã có `Dockerfile` và nginx, biến `API_UPSTREAM=http://backend:8000`.
- `README.md` của `Aspectra-core` còn trỏ `docs/context/`, nay là repo `Aspectra-context`.

## 2. Điểm cuối chưa làm

### Đổi lược đồ trước

| Mã | Mức | Vấn đề | Cần |
|---|---|---|---|
| BE-14 | Chặn | UC15 và Bảng C.1 có mã sản phẩm (409 `SKU_EXISTS`), mô tả, nhiều ảnh, nhưng bảng `products` không có cột cho các thông tin này | Migration: `sku varchar UNIQUE`, `description text`, `images jsonb DEFAULT '[]'` |
| BE-15 | Chặn | UC20 hiện F1 từng khía cạnh, ECE, số ngày từ lần huấn luyện trước. `model_versions` chỉ có `f1_aspect`, `f1_sentiment`, không có thời điểm tạo | Thêm `created_at`, `metrics jsonb` (`per_aspect_f1`, `ece`, `bootstrap`). Đây cũng là chỗ lưu kết quả bootstrap cho UC22 |

### Theo use case

Cột "v4.10.9": **có** là báo cáo đã có điểm cuối, Frontend cần thêm dữ liệu; **mới** là báo cáo chưa có.

| Mã | Mức | Điểm cuối | v4.10.9 | Cần |
|---|---|---|---|---|
| BE-16 | Chặn | UC28: `GET /admin/orders`, `GET /admin/orders/{id}`, `PATCH /admin/orders/{id}/status` | Có | Danh sách thêm `customer_name`, `refund_pending`, tham số `sort` (`waiting_longest`, `newest`), `counts` theo trạng thái kèm số đơn cần hoàn tiền. MH-12 ở Bảng 5.57 đã yêu cầu, Bảng 5.56 chưa có. Danh sách không gồm đơn chờ thanh toán. Chi tiết đơn như `GET /me/orders/{id}`, kèm người thực hiện |
| BE-29 | Nên có | UC28: `PATCH /admin/orders/{id}/payment` | Mới (Q3) | Thân yêu cầu `{status: "refunded", note}`. Chỉ nhận khi thanh toán đang `refund_pending`, sai thì 409 `INVALID_TRANSITION`. Kiểu `payment_status` thêm `refunded`. Bảng `payments` thêm `refunded_at`, `refunded_by`, `refund_note`; chỉ mục duy nhất một phần tính cả `refunded`. Chi tiết đơn (người mua và nhân viên) trả `refund: {actor_name, note, refunded_at}` |
| BE-17 | Chặn | UC10: `POST /order-items/{id}/review`, `PUT /reviews/{id}/aspect-feedback` | Có | `POST` trả `{review, analysis}`: `review` như một dòng danh sách đánh giá, `analysis` như kết quả `/analyze`. **Đặt `posted_at` là ngày viết**: danh sách xếp theo `posted_at` và đẩy giá trị trống xuống cuối. `PUT` trả từng khía cạnh kèm cực, độ tin cậy của mô hình và cờ khác mô hình |
| BE-18 | Chặn | UC15: `/admin/products`, `/admin/products/{id}/stock-movements` | Có | Danh sách lọc theo `q`, `brand_id`, `stock_state` (`low`: tồn 1–5, `out`: 0), `status`, có phân trang. Thêm `GET /admin/products/{id}`. Khi kiểm kê, `quantity` là số đếm thực tế, máy chủ tự tính chênh lệch. Lịch sử tồn kho trả lý do, số có dấu, ghi chú, người thực hiện, mã đơn, thời điểm |
| BE-19 | Nên có | UC16: `GET /reviews/search` | Có | Mỗi đánh giá có sản phẩm, nguồn, `has_order`, **mọi nhãn kể cả dưới τ** kèm độ tin cậy; có phân trang |
| BE-20 | Nên có | UC16: `GET /reviews/{id}/order` | Mới | UC16 bước 4 cho mở đơn liên quan, nhưng CSKH và quản lý ngành hàng không có quyền ở `/admin/orders`. Trả mã đơn, trạng thái, ngày giao, thanh toán, sản phẩm; không trả thông tin nhận hàng. 404 khi đánh giá không gắn đơn |
| BE-21 | Chặn | UC12: `GET /dashboard/aspects` | Có | Tham số `period`: `7d`, `30d`, `90d`, `all`, lọc theo ngày đăng. Mỗi ô thêm `n_pos`, `n_neg`, `n_neu`. Thêm `summary` (số đánh giá, số sản phẩm, tỉ lệ chê chung) và trung vị điểm chê từng khía cạnh, UC12 bước 4 cần |
| BE-22 | Nên có | UC19: `GET /admin/audit-logs` | Mới | Nhật ký thao tác ở MH-21: tên người thực hiện, `action`, loại và tên đối tượng, `detail`, thời điểm. Mới nhất trước, có phân trang |
| BE-23 | Chặn | UC20: `GET /admin/models`, `GET /admin/models/{id}` | Có | Mỗi phiên bản: chỉ số, T, τ, các ngưỡng khác, trạng thái, thời điểm. Thêm C từng khía cạnh, số đánh giá có phần người viết sửa và mốc 780 |
| BE-24 | Nên có | UC20: `POST /admin/models/{id}/restore` | Mới | UC20 bước 3 cho khôi phục phiên bản cũ. Đưa phiên bản đã ngừng dùng về ứng viên, rồi đi qua hai điểm duyệt. 409 `INVALID_TRANSITION` khi phiên bản không ở trạng thái ngừng dùng, hoặc đã có một ứng viên |
| BE-25 | Chặn | UC22: `POST /admin/models/{id}/approve`, `POST /admin/models/{id}/reject` | Có | Trả các phiên bản sau khi đổi và lượt chạy vừa tạo |
| BE-26 | Nên có | `POST /contact` | Mới | Trang Liên hệ gửi `full_name`, `email`, `topic`, `order_code`, `content` (10–2.000 ký tự). Trả 202; 429 khi gửi quá nhiều. Chưa có máy chủ thư thì lưu vào bảng trước |
| BE-27 | GĐ2, chờ Q8 | UC17: `/review-queue`; tham số `target` của `GET /products/{id}/reviews` | Có một phần | Hàng đợi thêm trạng thái "đang xử lý", nhận và trả lại mục, giữ tối đa 1 tiếng, để hai chuyên viên không làm trùng. `target` lọc mục "Phản hồi về dịch vụ" ở MH-02. Đặc tả: `src/mocks/routes/moderation.ts`, `src/api/api.moderation.test.ts` |

## 3. Sửa báo cáo v4.10.9

Mọi trường và điểm cuối ở mục 1, 2 cần ghi vào Bảng 5.56 và Bảng C.1. Điểm cuối mới: BE-20, BE-22, BE-24, BE-26, BE-29. Ngoài ra:

| Chỗ | Sửa |
|---|---|
| Đoạn dưới Bảng 5.56 | Cấu trúc lỗi `{error: {code, message, fields}}`. Phân trang: `page` từ 1, `size` mặc định 20 (đánh giá 10), tối đa 50; phản hồi gồm `items`, `page`, `size`, `total`. Giá trị `redirect_url`. Danh sách của nhân viên nhận `sort_by`, `order` |
| Bảng C.2 (mới) | Danh mục mã lỗi, ở Phụ lục A dưới đây |
| Bảng 5.44, 5.45, QT-06, UC28, Bảng 8.1 | Trạng thái thanh toán `refunded`, "nhân viên đã đánh dấu hoàn tiền xong" (Q3). UC28 thêm luồng 3b: "Đơn đã hủy có thanh toán cần hoàn tiền: nhân viên hoàn tiền cho khách ngoài hệ thống rồi đánh dấu đã hoàn tiền kèm ghi chú; hệ thống ghi người thực hiện và thời điểm". MH-13 thêm nút "Đánh dấu đã hoàn tiền". Bảng 8.1 sửa dòng "chỉ được đánh dấu cần hoàn tiền" |
| UC04 bước 5, 6; mục 5.3.6 | Gắn "chưa đủ dữ liệu" khi ít nhất một khía cạnh đã chọn dưới 8 lượt nhắc (Q6), câu ví dụ: "Chưa đủ dữ liệu ở camera (5 lượt nhắc)". Câu giải thích theo BE-10, thứ tự bằng điểm theo BE-11. Ghi kèm tỉ lệ vị trí khám phá 1/5 mà Backend đã đề xuất |
| UC25 | Luồng 1a: "Người mua bấm Mua ngay: mở trang đặt hàng với đúng sản phẩm đó, giỏ giữ nguyên". Tiền điều kiện: "giỏ có sản phẩm còn hàng, hoặc mua ngay một sản phẩm còn hàng". Phí giao 30.000 đ là hằng số cấu hình, giao diện hiện trước khi đặt |
| UC03 | Thêm bước "hệ thống trích một đánh giá khen và một đánh giá chê mới nhất của khía cạnh". Bấm số lượt khen, trung tính hoặc chê thì danh sách lọc đúng cực đó |
| UC12 bước 4 | Bỏ "hàng rào IQR" khỏi Giai đoạn 1, cho khớp MH-15 ở Bảng 5.57 |
| UC16 bước 4 | Mở đơn liên quan qua `GET /reviews/{id}/order` |
| UC19, DR-09 | Liệt kê thao tác ghi nhật ký: tạo tài khoản, đổi vai trò, khóa, mở khóa, chạy lượt, duyệt hoặc từ chối mô hình và công bố, khôi phục mô hình, đổi lịch chạy |
| UC20 | Mỗi lúc có tối đa một ứng viên; khôi phục phiên bản qua `POST /admin/models/{id}/restore` |
| UC05, Phụ lục B | So sánh (Giai đoạn 2): ghi "giao diện đã dựng", hoặc đặc tả: tối đa ba máy, so mười khía cạnh, khía cạnh dưới 8 lượt không đem ra so. Giao diện dùng `GET /products/{id}` và `GET /products/{id}/aspects`, không cần `GET /compare` |
| UC17, Bảng B.7 | Hàng đợi ba trạng thái: cần xử lý, đang xử lý, đã xử lý; nhận và trả lại mục; giữ tối đa 1 tiếng. Chờ Q8 |
| Bảng 5.6, 5.7, 5.8 và `feedback_target` | Mâu thuẫn: một bình luận nhận nhiều đối tượng và hiện ở cả hai mục, nhưng cột chỉ lưu một giá trị và UC-A3 luồng 2b chỉ chọn một |
| 5.3.2, Hình 5.9 | Thêm trang Điều khoản sử dụng, Liên hệ, Đã lưu, So sánh. Mục 4.1.4 và 5.3.8 đã nhắc trang Điều khoản nhưng sitemap chưa có |
| Bảng 5.57 | MH-01: banner theo nhu cầu, bảng xếp hạng, kệ theo túi tiền, thẻ có tỉ lệ khen và ngăn xem nhanh khía cạnh; thêm UC04 vào cột use case. MH-02: Mua ngay, thanh mua dính đáy, xem ảnh lớn, phần đọc kỹ khía cạnh đang chọn, mục "Phản hồi về dịch vụ" (Bảng 5.8 đã có). MH-03: chia trang kết quả. MH-09, MH-10: nút "Thanh toán ngay" cho đơn chờ thanh toán. MH-12, MH-16, MH-18, MH-21: sắp xếp theo cột, chọn số dòng mỗi trang. Thêm dòng cho trang Liên hệ, Đã lưu, So sánh |
| 5.3.8 | Nguyên tắc "Mọi con số truy vết được": bấm khía cạnh thì hiện phần đọc kỹ và lọc sẵn danh sách; bấm số lượt hoặc "Xem mọi đánh giá" mới cuộn xuống danh sách. Màu tỉ lệ khen: từ 70% xanh; chê nhiều hơn khen thì cam. Nút Liên hệ và Lên đầu ở góc phải dưới; ô tìm kiếm có gợi ý; bộ lọc dính dưới thanh đầu trang; thanh điều hướng dưới trên điện thoại, ẩn ở MH-07, MH-08 |
| 5.3.8 "Ngôn ngữ thiết kế", Bảng D.1 | Theme Sao vàng: xanh lam dịu cho thanh đầu trang, nút, chân trang; vàng sao cho banner, nhãn khen, mục đang chọn, nút mua, chỉ làm nền. Be Vietnam Pro, chữ 14 px, tiêu đề 20–26 px, bo góc 8 px, nút cao 40 px, khung 1.200 px, lưới 5 cột, giá đỏ `#D92D20`. **Chờ Q7** |
| Phụ lục D | Ảnh chụp từ ứng dụng thay cho nguyên mẫu, sau khi giao diện chốt |
| 4.1.4 | Dữ liệu lưu trên trình duyệt (sản phẩm đã lưu tối đa 50, máy đang so sánh tối đa 3, năm từ khóa vừa tìm) do người dùng tự tạo, chỉ nằm trên máy họ, không gửi về máy chủ, không dùng để xếp hạng. Dữ liệu gửi ở trang Liên hệ chỉ dùng để trả lời; nêu thời hạn lưu và ai xem được. Hotline, Zalo, email cửa hàng và bốn cam kết bán hàng là thông tin mô phỏng, công bố ở trang Điều khoản. Ảnh 7 máy Nhóm A lấy từ trang của hãng và CellphoneS, chỉ dùng minh họa |
| 1.3, Bảng 8.2 | Đổi mật khẩu, quên mật khẩu nằm ngoài phạm vi Giai đoạn 1 |
| 8.2 | Hướng phát triển: nhiều ngành hàng (bảng `categories`, `products.category_id`; mười khía cạnh chỉ áp dụng cho điện thoại); đồng bộ sản phẩm đã lưu theo tài khoản |
| Bảng C.1, dòng UC19, UC21, UC23 | Lệch cột: tham số nằm ở cột Quyền, phản hồi nằm ở cột Tham số |
| Bảng 5.58–5.62 | Thêm TC-64 → TC-66, ở Phụ lục B dưới đây |

## Phụ lục A. Bảng C.2: danh mục mã lỗi

Mã đúng như Backend đang trả. Cột cuối là cách giao diện xử lý, theo nguyên tắc "thông báo lỗi theo mã lỗi của API" ở mục 5.3.8.

| HTTP | Mã | Khi nào | Giao diện |
|---|---|---|---|
| 422 | `VALIDATION_ERROR` | Dữ liệu không hợp lệ, kèm chi tiết từng trường | Báo dưới từng ô, giữ dữ liệu đã nhập |
| 422 | `TEXT_INVALID` | Văn bản phân tích tức thời rỗng hoặc quá 1.000 ký tự | Báo độ dài cho phép tại ô nhập |
| 422 | `SELF_CHANGE` | Quản trị viên tự khóa hoặc tự đổi vai trò | Ẩn thao tác trên dòng của chính mình |
| 422 | `ROLE_NOT_ALLOWED` | Tạo tài khoản vai trò người mua | Ô vai trò không có lựa chọn người mua |
| 401 | `UNAUTHORIZED` | Chưa đăng nhập, token hết hạn hoặc bị hủy | Về trang đăng nhập, xong quay lại trang đang mở |
| 401 | `INVALID_CREDENTIALS` | Sai email hoặc mật khẩu | Một thông điệp chung |
| 401 | `ACCOUNT_LOCKED` | Tài khoản bị khóa | Báo liên hệ quản trị |
| 403 | `FORBIDDEN` | Sai vai trò | Về trang chính của vai trò |
| 404 | `NOT_FOUND` | Không tìm thấy, gồm cả đơn của người khác | Trang không tìm thấy |
| 409 | `PRODUCT_UNAVAILABLE` | Thêm vào giỏ sản phẩm ngừng kinh doanh | Khóa nút Thêm vào giỏ |
| 409 | `EMAIL_EXISTS` | Email đã có | Báo tại ô email |
| 409 | `OUT_OF_STOCK` | Thêm giỏ vượt tồn kho; đặt hàng khi thiếu hàng | Báo số còn lại; khi đặt hàng thì về giỏ, đánh dấu dòng thiếu |
| 409 | `CART_EMPTY` | Đặt hàng khi giỏ trống | Về giỏ hàng |
| 409 | `PAYMENT_ALREADY_PROCESSED` | Gửi lại kết quả thanh toán | Sang trang kết quả đặt hàng |
| 409 | `INVALID_TRANSITION` | Bước chuyển không hợp lệ của đơn, thanh toán, lượt chạy, phiên bản mô hình | Báo thao tác không còn hợp lệ, tải lại |
| 409 | `ORDER_NOT_DELIVERED` | Viết đánh giá khi đơn chưa giao | Nút Viết đánh giá không hiện |
| 409 | `ALREADY_REVIEWED` | Đánh giá lần hai cho cùng dòng đơn | Mở đánh giá đã có |
| 409 | `FEEDBACK_EXISTS` | Gửi xác nhận khía cạnh lần hai | Báo đã lưu |
| 409 | `SKU_EXISTS` | Mã sản phẩm trùng | Báo tại ô mã sản phẩm |
| 409 | `NEGATIVE_STOCK` | Điều chỉnh làm tồn kho âm | Báo tồn hiện tại, giữ biểu mẫu |
| 409 | `RUN_IN_PROGRESS` | Tạo lượt khi đang có lượt chạy | Hiện tiến độ lượt đang chạy |
| 409 | `PUBLISH_PENDING` | Chạy lượt mới khi còn lượt chờ công bố | Báo phải duyệt hoặc từ chối lượt đó trước |
| 409 | `NO_ACTIVE_MODEL` | Chưa có mô hình đang hoạt động | Báo, khóa nút chạy |
| 409 | `SAMPLE_CHECK_REQUIRED` | Duyệt công bố khi chưa xác nhận đã kiểm mẫu | Khóa nút duyệt tới khi xác nhận |
| 429 | `TOO_MANY_REQUESTS` | Vượt giới hạn lượt, kèm `Retry-After` | Đếm ngược số giây |
| 500 | `INTERNAL_ERROR` | Lỗi không lường trước | Báo thử lại sau |
| 503 | `CHECKOUT_RETRY` | Không tạo được đơn sau ba lần thử | Báo thử lại; khóa chống trùng giữ nguyên |

## Phụ lục B. Test case đề xuất

| Mã | Chức năng | Kiểm |
|---|---|---|
| TC-64 | C9 | Giỏ có sản phẩm khác; Mua ngay một máy (`POST /orders` có `items`): đơn chỉ gồm máy đó, giỏ không đổi |
| TC-65 | B7 | Đơn đã thanh toán trực tuyến bị hủy, thanh toán `refund_pending`. Đánh dấu đã hoàn tiền thì 200, thanh toán thành `refunded`, có người thực hiện và thời điểm; gọi lại thì 409 `INVALID_TRANSITION` |
| TC-66 | C4 | Chọn Pin và Lưu trữ; máy đủ dữ liệu ở Pin nhưng Lưu trữ chỉ 3 lượt nhắc: gắn cờ "chưa đủ dữ liệu", câu giải thích nêu Lưu trữ |

## Các lần gửi

| Ngày | Đổi so với lần trước |
|---|---|
| 02/12/2026 | Bản đầu theo cách gửi một tệp. Gộp phần việc Backend và phần sửa báo cáo từ lần đối chiếu ngày 01/12, thêm các điểm đã chốt Q1 → Q6. BE-02 hạ xuống mức Nhỏ, vì Frontend đã mở được `/thanh-toan/{payment_id}` |
