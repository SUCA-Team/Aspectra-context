# Kết quả kiểm thử tải và đồng thời - cho mục 7.2 (18/12/2026)

Theo mẫu ở mục 4.3 của `Viec_Backend_09-12.md`. Số liệu gốc (CSV, HTML của Locust, JSON của NF-07) ở thư mục `ket_qua_tai_18-12-2026/`:
- `sau_sua_bam/`: **số liệu chính thức** (sau khi sửa lỗi băm mật khẩu, xem Nhận xét).
- `truoc_sua_bam/`: lần đo đầu, giữ lại làm bằng chứng cho lỗi.

## Môi trường
- Máy chạy hệ thống: Intel Core i5-9300H (4 nhân, 8 luồng, 2,40 GHz), RAM 16 GB, Arch Linux. Công cụ tải chạy **cùng máy**, nên một phần CPU dành cho Locust.
- Docker Compose (bản triển khai, `infra/docker-compose.yml` cộng `infra/docker-compose.loadtest.yml`): Backend 1 tiến trình uvicorn, không `--reload`; tác vụ batch chạy trong cùng tiến trình (mục 5.3.1); pool CSDL mặc định của SQLAlchemy (5 kết nối + 10 dự phòng); PostgreSQL 16.16. Không giới hạn CPU, RAM của container.
- CSDL: bản sao của CSDL dev (30 sản phẩm, 8.812 đánh giá, một lượt batch đã công bố), thêm 200 tài khoản người mua; tồn kho nâng cao để kịch bản đặt hàng không hết hàng.
- Mô hình: mô hình giả (không ảnh hưởng, vì `/analyze` không nằm trong kịch bản).
- Công cụ: Locust 2.48.0, chế độ không giao diện. Mỗi mức: tăng tải trong 10 giây (`spawn rate` = số người dùng / 10), sau đó **đo 3 phút**; `--reset-stats` bỏ số liệu trong lúc tăng tải.
- Kịch bản và tỉ trọng như mục 4.1: `GET /products` có lọc hãng, giá, sắp xếp và trang ngẫu nhiên 35%; `GET /products/{id}` cộng `/aspects` 25%; `GET /products/{id}/reviews` 15%; `GET /recommendations` với 1-3 khía cạnh ngẫu nhiên 15%; thêm vào giỏ cộng `POST /orders` COD 10%. Mỗi người dùng ảo đăng nhập bằng tài khoản riêng một lần khi bắt đầu; nghỉ 1-3 giây giữa hai thao tác. `/analyze` không nằm trong kịch bản.

## Kết quả NF-02
| Người dùng đồng thời | Thông lượng (yêu cầu/giây) | P50 (ms) | P95 (ms) | P99 (ms) | Tỉ lệ lỗi (%) |
|---|---|---|---|---|---|
| 10 | 6,5 | 24 | 63 | 72 | 0 |
| 50 | 33,3 | 18 | 56 | 79 | 0 |
| 100 | 66,7 | 17 | **61** | 120 | 0 |
| 200 | 122,4 | 110 | 420 | 1.200 | 0 |

**Ngưỡng NF-02 (P95 < 1.000 ms ở 100 người dùng): đạt**, P95 = 61 ms. Ở mức 200 P95 vẫn dưới 1.000 ms (420 ms); thông lượng dừng ở khoảng 125 yêu cầu/giây (xem nhận xét).

P95 theo endpoint ở mức 100 người dùng:
| Endpoint | Số yêu cầu | P95 (ms) |
|---|---|---|
| `GET /products` | 3.050 | 61 |
| `GET /products/{id}` | 2.274 | 41 |
| `GET /products/{id}/aspects` | 2.273 | 46 |
| `GET /products/{id}/reviews` | 1.341 | 70 |
| `GET /recommendations` | 1.300 | 78 |
| `POST /cart/items` | 912 | 61 |
| `POST /orders` | 910 | 71 |

So với lần đo trước khi sửa (thư mục `truoc_sua_bam/`):
| Người dùng | P95 trước → sau (ms) | P99 trước → sau (ms) |
|---|---|---|
| 10 | 62 → 63 | 72 → 72 |
| 50 | 57 → 56 | 83 → 79 |
| 100 | 87 → 61 | 170 → 120 |
| 200 | 420 → 420 | 1.500 → 1.200 |

## Kết quả NF-07
Gọi API thật qua HTTP trên bản triển khai (`backend/loadtest/nf07.py`), mỗi phép thử lặp 5 lần. Chạy hai lần (trước và sau khi sửa), cả hai lần đều như dưới.

| Phép thử | Số lần lặp | Kết quả |
|---|---|---|
| 50 người đặt 10 chiếc cuối | 5 | **5/5 đạt**: mỗi lần đúng 10 yêu cầu 201 và 40 yêu cầu 409 `OUT_OF_STOCK`; tồn kho 0; đúng 10 dòng `inventory_movements` lý do `order`, tổng -10 |
| Gửi lặp Idempotency-Key, 5 luồng | 5 | **5/5 đạt**: cả 5 yêu cầu trả 201 cùng một đơn; tồn kho giảm đúng 1 |
| 5 lần mock-pay đồng thời | 5 | **5/5 đạt**: 1 yêu cầu 200, 4 yêu cầu 409 `PAYMENT_ALREADY_PROCESSED`; thanh toán `succeeded`, đơn sang chờ xác nhận |

## Nhận xét
- Đến 100 người dùng, mọi endpoint có P95 dưới 80 ms. Chậm nhất là `/recommendations` và `/products/{id}/reviews` (đọc kết quả của lượt đã công bố, tính điểm làm mịn), rồi `POST /orders` (một giao dịch có khóa dòng sản phẩm, trừ tồn, ghi dòng đơn, lịch sử tồn kho và thanh toán).
- **Lỗi phát hiện: băm mật khẩu chặn cả Backend.** Hiện tượng (lần đo đầu): ở mức 200, lượt đăng nhập mất tới 9 giây, các endpoint khác có P99 1,2-2 giây; ở mức 100 P95 là 87 ms. Nguyên nhân: kiểm mật khẩu argon2id (cố ý chậm, khoảng 50-100 ms CPU mỗi lần) được gọi trực tiếp trong hàm bất đồng bộ, nên trong lúc băm, vòng lặp sự kiện không phục vụ được yêu cầu nào khác. Cách sửa: băm và kiểm mật khẩu ở luồng phụ (thư viện argon2 nhả GIL khi băm, nên các luồng chạy song song thật); thêm test kiểm việc băm không chạy trên luồng của vòng lặp. Kết quả: ở mức 100 P95 giảm 87 → 61 ms, P99 170 → 120 ms; khi 200 người đăng nhập dồn trong 10 giây, Backend dùng tới 4,6 nhân CPU thay vì một.
- **Giới hạn ở mức 200: một tiến trình Backend.** Khi tải ổn định ở 200 người dùng, tiến trình Backend dùng khoảng 95-110% CPU (đúng một nhân) và thông lượng dừng ở khoảng 125 yêu cầu/giây; PostgreSQL chỉ dùng 40-60% một nhân. Độ trễ cao dồn vào khoảng 20 giây đầu, lúc 200 lượt đăng nhập (argon2, mỗi lần khoảng 64 MB bộ nhớ) chồng lên tải duyệt sản phẩm. Muốn vượt mức này cần chạy nhiều tiến trình Backend (tác vụ batch vẫn chỉ một nơi chạy nhờ khóa advisory), nhưng NF-02 chỉ yêu cầu mức 100 nên Giai đoạn 1 giữ một tiến trình như mục 5.3.1.
- Pool CSDL mặc định (tối đa 15 kết nối) chưa phải điểm nghẽn.
- Giới hạn của phép đo: công cụ tải và hệ thống chung một máy; trên máy còn vài container khác không liên quan, gần như không dùng CPU trong lúc đo.
