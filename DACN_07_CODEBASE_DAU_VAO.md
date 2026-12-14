# ĐACN — Đầu vào cho codebase (14/11/2026)

> Đọc file này khi bắt đầu dựng codebase. Bối cảnh chung ở `DACN_01`; thiết kế chi tiết nằm trong báo cáo (toàn văn **v4.10.17** ở `DACN_04_BAO_CAO.md`; file hiện hành `Bao_cao_DACN_GD1_v4.10.17.docx`). Báo cáo là đặc tả: code phải khớp báo cáo; nếu code cần khác thì sửa báo cáo cùng lúc và ghi quyết định vào `DACN_03`. Từ v4.10.16 các bảng không còn cột giai đoạn: chức năng, use case, màn hình thuộc GĐ2 xem danh sách ở mục 1 dưới đây và mục 8.2 của báo cáo.

## 1. Phạm vi cần code (Giai đoạn 1)

- **19/27 chức năng** (Bảng 4.6 trong DACN_04, cột GĐ). GĐ2, chưa code: C5, C7, A3, B3, B4, B5, S3, S4 (so sánh, lưu tiêu chí ưu tiên, phân loại đối tượng phản hồi, cảnh báo, kết xuất, rà soát/sàng lọc, yêu cầu hỗ trợ...).
- **22 use case GĐ1**: 14 đặc tả ở mục 5.1.3, 8 ở Phụ lục B (UC12, UC15, UC16, UC19–UC23). Danh mục ở Bảng 5.20.
- **20 màn hình GĐ1** trên 23 (Bảng 5.57, cột GĐ; MH-14, MH-19, MH-20 là GĐ2). Ngôn ngữ thiết kế: Bảng D.1 + 9 nguyên tắc ở mục 5.3.8.
- **66 test case** (Bảng 5.58–5.62, mục 5.3.9; TC-62, TC-63 thêm 30/11; TC-64–66 thêm 02/12) — dùng làm danh sách kiểm thử chấp nhận.

## 2. Bản đồ đọc DACN_04

| Cần gì | Ở đâu trong báo cáo |
|---|---|
| Yêu cầu chức năng / phi chức năng / dữ liệu | Bảng 4.6; NF-01..07; DR-01..09 (Chương 4) |
| Quy trình nghiệp vụ | QT-01..06 (mục 5.1.1, Phụ lục A); Bảng 5.9 = QT-02 (10 bước) |
| Kiến trúc, thành phần, công nghệ | 5.2.x (đối sánh công nghệ), 5.3.1 (9 thành phần, Hình 5.7, 5.8) |
| Sitemap | 5.3.2 (Hình 5.9, sáu khu theo vai trò) |
| Luồng xử lý | 5.3.3: SD gợi ý, phân tích tức thời, batch (lượt theo lịch vs chạy lại toàn bộ, `failed`), đặt hàng–thanh toán, xử lý đơn + người viết xác nhận khía cạnh |
| Lớp (router/service/repository) | 5.3.4, Hình 5.16–5.18 |
| CSDL | 5.3.5: Bảng 5.43–5.46, Hình 5.19–5.25 (5.23 trạng thái đơn hàng, 5.24 phiên bản mô hình + lượt chạy batch, 5.25 đánh giá); `schema.sql` ở mục 4 dưới |
| Mô hình AI, công thức điểm | 5.3.6: softmax 4 lớp × 10 khía cạnh + sigmoid OTHERS; hiệu chuẩn T; ngưỡng τ; làm mịn Bayes C = 8; hiển thị khi n ≥ 8; IQR hai tầng |
| API | 5.3.7: Bảng 5.56 (mua sắm, mua bán, đánh giá) + Phụ lục C Bảng C.1 (quản trị GĐ1 và GĐ2). Tiền tố `/api/v1`, JSON, JWT Bearer, cấu trúc lỗi chung, OpenAPI sinh từ FastAPI → sinh kiểu TS cho frontend |
| Giao diện | 5.3.8, Bảng 5.57, Phụ lục D (ảnh D.1–D.23 chưa chèn) |
| Test case | 5.3.9, Bảng 5.58–5.62 |
| Chuẩn bị dữ liệu | 5.2.6 (Nhóm A/B, đường ống, Hình 5.6) |

## 3. Quyết định kỹ thuật đã chốt (không bàn lại nếu không có lý do mới)

- **Stack:** React + TypeScript (frontend); FastAPI ba tầng router/service/repository, SQLAlchemy (backend); PostgreSQL 16; VnCoreNLP (RDRSegmenter, cần JRE trong container backend); PyTorch + Transformers, `vinai/phobert-base-v2`; Docker Compose (frontend, backend, db, volume tệp mô hình).
- **Thanh toán:** COD + online **mô phỏng ở phía máy chủ** (không gọi cổng thật) qua `PaymentProvider` (CodProvider, MockOnlineProvider). Trang thanh toán hiển thị số tiền, mã QR, nút **"Xác nhận đã thanh toán" / "Hủy giao dịch"**; giao diện không ghi chữ "giả lập/mô phỏng".
- **Đặt hàng:** một giao dịch, `SELECT ... FOR UPDATE` trên products, trừ tồn + ghi `inventory_movements`; chống gửi lặp bằng `Idempotency-Key` (UNIQUE user_id, idempotency_key); lưu tên và đơn giá vào order_items.
- **Đánh giá:** chỉ khi dòng đơn đã giao, mỗi dòng đơn một đánh giá; phân tích tức thời để hiện cho người viết; người viết xác nhận/sửa khía cạnh **một lần** (`PUT /reviews/{id}/aspect-feedback`, 409 FEEDBACK_EXISTS), lưu ở `review_aspect_feedback`, tách khỏi nhãn mô hình. Số liệu công khai chỉ đổi qua lượt batch.
- **Batch:** lượt theo lịch (chỉ đánh giá mới) công bố ngay; chạy lại toàn bộ sau khi đổi mô hình qua hai điểm duyệt (UC22, UC23) với báo cáo khác biệt; lỗi giữa chừng → `failed`, giao diện vẫn đọc lượt đã công bố.
- **Nhật ký thao tác** chỉ thêm dòng (trigger trong schema). Mọi thao tác quản trị ghi `audit_logs`.
- **Thuật ngữ:** giữ "batch"; viết "Frontend/Backend".

## 4. schema.sql (sinh từ `schema_spec.py` ở DACN_05; 25 bảng, 17 kiểu liệt kê; 38/38 thao tác vi phạm bị chặn trên PostgreSQL 16, 02/12/2026)

Bảng GĐ2 (tạo sẵn nhưng chưa dùng): `support_tickets`, `label_reviews`, `user_preference_aspects`; cột GĐ2: `reviews.moderation_status`, `reviews.feedback_target`. Khi dựng codebase nên chuyển sang migration (vd. Alembic) với bản đầu là đúng schema này; nếu đổi lược đồ thì sửa `schema_spec.py` trước rồi sinh lại.

```sql
-- Lược đồ CSDL Aspectra, sinh từ schema_spec.py. PostgreSQL 16.
BEGIN;
CREATE TYPE user_role AS ENUM ('buyer', 'sales_staff', 'category_manager', 'cs_agent', 'admin');
CREATE TYPE product_status AS ENUM ('active', 'discontinued');
CREATE TYPE review_source AS ENUM ('visfd', 'user');
CREATE TYPE order_status AS ENUM ('pending_payment', 'pending_confirmation', 'confirmed', 'shipping', 'delivered', 'cancelled');
CREATE TYPE payment_method AS ENUM ('cod', 'mock_online');
CREATE TYPE payment_status AS ENUM ('pending', 'succeeded', 'failed', 'refund_pending', 'refunded');
CREATE TYPE polarity AS ENUM ('positive', 'negative', 'neutral');
CREATE TYPE model_status AS ENUM ('candidate', 'active', 'retired');
CREATE TYPE run_status AS ENUM ('running', 'pending_publish', 'published', 'superseded', 'rejected', 'failed');
CREATE TYPE anomaly_flag AS ENUM ('none', 'high_negative', 'low_negative');
CREATE TYPE ticket_status AS ENUM ('open', 'in_progress', 'answered', 'closed');
CREATE TYPE label_review_status AS ENUM ('pending', 'confirmed', 'corrected');
CREATE TYPE label_review_source AS ENUM ('below_tau', 'author_correction');
CREATE TYPE moderation_status AS ENUM ('visible', 'held', 'rejected');
CREATE TYPE feedback_target AS ENUM ('product', 'seller', 'shipping', 'platform', 'irrelevant');
CREATE TYPE stock_reason AS ENUM ('order', 'order_cancel', 'restock', 'stocktake', 'damage');
CREATE TYPE monitor_metric AS ENUM ('author_correction_rate', 'label_review_correction_rate', 'below_tau_rate', 'prediction_psi', 'oov_rate', 'mean_length', 'latency_p95_ms');
CREATE TABLE users (
  id bigint GENERATED ALWAYS AS IDENTITY,
  email varchar(255) NOT NULL UNIQUE,
  password_hash varchar(255) NOT NULL,
  full_name varchar(120) NOT NULL,
  role user_role NOT NULL,
  is_active boolean DEFAULT true NOT NULL,
  preference_consent_at timestamptz,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  CHECK (email = lower(email))
);
CREATE TABLE brands (
  id int GENERATED ALWAYS AS IDENTITY,
  name varchar(60) NOT NULL UNIQUE,
  PRIMARY KEY (id)
);
CREATE TABLE aspects (
  code varchar(12),
  name_vi varchar(40) NOT NULL UNIQUE,
  sort_order smallint NOT NULL UNIQUE,
  PRIMARY KEY (code)
);
CREATE TABLE products (
  id bigint GENERATED ALWAYS AS IDENTITY,
  brand_id int NOT NULL REFERENCES brands (id),
  sku varchar(40) NOT NULL UNIQUE,
  name varchar(160) NOT NULL,
  price numeric(12,0) NOT NULL,
  description text,
  image_url text,
  images jsonb DEFAULT '[]' NOT NULL,
  specs jsonb DEFAULT '{}' NOT NULL,
  data_group char(1) NOT NULL,
  stock int DEFAULT 0 NOT NULL,
  status product_status DEFAULT 'active' NOT NULL,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  CHECK (price > 0),
  CHECK (stock >= 0),
  CHECK (data_group IN ('A', 'B')),
  CHECK (jsonb_typeof(images) = 'array')
);
CREATE INDEX products_ix0 ON products (brand_id, price);
CREATE INDEX products_ix1 ON products USING gin (specs);
CREATE TABLE auth_sessions (
  id uuid,
  user_id bigint NOT NULL REFERENCES users (id) ON DELETE CASCADE,
  created_at timestamptz DEFAULT now() NOT NULL,
  expires_at timestamptz NOT NULL,
  revoked_at timestamptz,
  PRIMARY KEY (id),
  CHECK (expires_at > created_at)
);
CREATE INDEX auth_sessions_ix0 ON auth_sessions (user_id);
CREATE TABLE user_preference_aspects (
  user_id bigint REFERENCES users (id) ON DELETE CASCADE,
  aspect_code varchar(12) REFERENCES aspects (code) ON DELETE CASCADE,
  weight smallint DEFAULT 1 NOT NULL,
  PRIMARY KEY (user_id, aspect_code),
  CHECK (weight BETWEEN 1 AND 3)
);
CREATE TABLE audit_logs (
  id bigint GENERATED ALWAYS AS IDENTITY,
  actor_id bigint REFERENCES users (id),
  action varchar(40) NOT NULL,
  target_type varchar(40) NOT NULL,
  target_id bigint NOT NULL,
  detail jsonb,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id)
);
CREATE INDEX audit_logs_ix0 ON audit_logs (target_type, target_id);
CREATE INDEX audit_logs_ix1 ON audit_logs (actor_id, created_at);
CREATE FUNCTION audit_logs_append_only() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'audit_logs chỉ cho phép thêm dòng (%)', TG_OP USING ERRCODE = 'insufficient_privilege';
END $$;
CREATE TRIGGER audit_logs_no_update_delete BEFORE UPDATE OR DELETE ON audit_logs
  FOR EACH ROW EXECUTE FUNCTION audit_logs_append_only();
CREATE TRIGGER audit_logs_no_truncate BEFORE TRUNCATE ON audit_logs
  FOR EACH STATEMENT EXECUTE FUNCTION audit_logs_append_only();
CREATE TABLE cart_items (
  user_id bigint REFERENCES users (id) ON DELETE CASCADE,
  product_id bigint REFERENCES products (id) ON DELETE CASCADE,
  quantity int NOT NULL,
  added_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (user_id, product_id),
  CHECK (quantity > 0)
);
CREATE TABLE orders (
  id bigint GENERATED ALWAYS AS IDENTITY,
  code varchar(20) NOT NULL UNIQUE,
  user_id bigint NOT NULL REFERENCES users (id),
  idempotency_key uuid NOT NULL,
  status order_status NOT NULL,
  payment_method payment_method NOT NULL,
  subtotal numeric(12,0) NOT NULL,
  shipping_fee numeric(12,0) NOT NULL,
  total numeric(12,0) NOT NULL,
  recipient_name varchar(120) NOT NULL,
  phone varchar(20) NOT NULL,
  address text NOT NULL,
  note text,
  cancel_reason text,
  created_at timestamptz DEFAULT now() NOT NULL,
  updated_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  UNIQUE (user_id, idempotency_key),
  UNIQUE (id, user_id),
  CHECK (subtotal >= 0 AND shipping_fee >= 0),
  CHECK (total = subtotal + shipping_fee),
  CHECK (status <> 'cancelled' OR cancel_reason IS NOT NULL),
  CHECK (status <> 'pending_payment' OR payment_method = 'mock_online')
);
CREATE INDEX orders_ix0 ON orders (status, created_at);
CREATE INDEX orders_ix1 ON orders (user_id, created_at);
CREATE TABLE inventory_movements (
  id bigint GENERATED ALWAYS AS IDENTITY,
  product_id bigint NOT NULL REFERENCES products (id),
  quantity int NOT NULL,
  reason stock_reason NOT NULL,
  order_id bigint REFERENCES orders (id),
  actor_id bigint REFERENCES users (id),
  note text,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  CHECK (quantity <> 0),
  CHECK ((reason IN ('order', 'order_cancel')) = (order_id IS NOT NULL)),
  CHECK (reason <> 'order' OR quantity < 0),
  CHECK (reason NOT IN ('order_cancel', 'restock') OR quantity > 0),
  CHECK (reason IN ('order', 'order_cancel') OR actor_id IS NOT NULL)
);
CREATE INDEX inventory_movements_ix0 ON inventory_movements (product_id, created_at);
CREATE TABLE order_items (
  id bigint GENERATED ALWAYS AS IDENTITY,
  order_id bigint NOT NULL REFERENCES orders (id),
  product_id bigint NOT NULL REFERENCES products (id),
  product_name varchar(160) NOT NULL,
  unit_price numeric(12,0) NOT NULL,
  quantity int NOT NULL,
  PRIMARY KEY (id),
  UNIQUE (order_id, product_id),
  UNIQUE (id, product_id),
  CHECK (unit_price > 0),
  CHECK (quantity > 0)
);
CREATE TABLE reviews (
  id bigint GENERATED ALWAYS AS IDENTITY,
  product_id bigint NOT NULL REFERENCES products (id),
  order_item_id bigint UNIQUE,
  source review_source NOT NULL,
  source_ref varchar(40) UNIQUE,
  content text NOT NULL,
  star smallint NOT NULL,
  posted_at date,
  moderation_status moderation_status DEFAULT 'visible' NOT NULL,
  feedback_target feedback_target,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  CHECK (star BETWEEN 1 AND 5),
  CHECK (length(btrim(content)) > 0),
  CHECK ((source = 'visfd' AND source_ref IS NOT NULL AND order_item_id IS NULL) OR (source = 'user' AND order_item_id IS NOT NULL AND source_ref IS NULL)),
  FOREIGN KEY (order_item_id, product_id) REFERENCES order_items (id, product_id)
);
CREATE INDEX reviews_ix0 ON reviews (product_id);
CREATE TABLE support_tickets (
  id bigint GENERATED ALWAYS AS IDENTITY,
  code varchar(20) NOT NULL UNIQUE,
  user_id bigint REFERENCES users (id),
  order_id bigint,
  product_id bigint REFERENCES products (id),
  source_review_id bigint REFERENCES reviews (id),
  aspect_code varchar(12) REFERENCES aspects (code),
  topic varchar(40) NOT NULL,
  content text NOT NULL,
  contact_email varchar(255),
  status ticket_status DEFAULT 'open' NOT NULL,
  is_repeated boolean DEFAULT false NOT NULL,
  reply text,
  assignee_id bigint REFERENCES users (id),
  created_at timestamptz DEFAULT now() NOT NULL,
  answered_at timestamptz,
  PRIMARY KEY (id),
  CHECK (length(content) BETWEEN 1 AND 2000),
  CHECK (user_id IS NOT NULL OR source_review_id IS NOT NULL),
  CHECK (order_id IS NULL OR user_id IS NOT NULL),
  CHECK (user_id IS NULL OR contact_email IS NOT NULL),
  CHECK (status NOT IN ('answered', 'closed') OR (reply IS NOT NULL AND answered_at IS NOT NULL)),
  FOREIGN KEY (order_id, user_id) REFERENCES orders (id, user_id)
);
CREATE INDEX support_tickets_ix0 ON support_tickets (status, created_at);
CREATE TABLE payments (
  id bigint GENERATED ALWAYS AS IDENTITY,
  order_id bigint NOT NULL REFERENCES orders (id),
  amount numeric(12,0) NOT NULL,
  status payment_status DEFAULT 'pending' NOT NULL,
  mock_ref varchar(40) UNIQUE,
  created_at timestamptz DEFAULT now() NOT NULL,
  completed_at timestamptz,
  refunded_at timestamptz,
  refunded_by bigint REFERENCES users (id),
  refund_note text,
  PRIMARY KEY (id),
  CHECK (amount > 0),
  CHECK (status = 'pending' OR completed_at IS NOT NULL),
  CHECK ((status = 'refunded') = (refunded_at IS NOT NULL AND refunded_by IS NOT NULL))
);
CREATE UNIQUE INDEX payments_uq0 ON payments (order_id) WHERE status IN ('succeeded', 'refund_pending', 'refunded');
CREATE TABLE order_status_history (
  id bigint GENERATED ALWAYS AS IDENTITY,
  order_id bigint NOT NULL REFERENCES orders (id),
  from_status order_status,
  to_status order_status NOT NULL,
  actor_id bigint REFERENCES users (id),
  note text,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  CHECK (from_status IS DISTINCT FROM to_status)
);
CREATE INDEX order_status_history_ix0 ON order_status_history (order_id, created_at);
CREATE TABLE model_versions (
  id int GENERATED ALWAYS AS IDENTITY,
  name varchar(60) NOT NULL UNIQUE,
  encoder varchar(60) NOT NULL,
  artifact_path text NOT NULL,
  temperature real NOT NULL,
  tau real NOT NULL,
  others_threshold real NOT NULL,
  f1_aspect real,
  f1_sentiment real,
  metrics jsonb DEFAULT '{}' NOT NULL,
  status model_status DEFAULT 'candidate' NOT NULL,
  created_at timestamptz DEFAULT now() NOT NULL,
  approved_by bigint REFERENCES users (id),
  approved_at timestamptz,
  PRIMARY KEY (id),
  CHECK (temperature > 0),
  CHECK (tau BETWEEN 0 AND 1),
  CHECK (others_threshold BETWEEN 0 AND 1),
  CHECK (status = 'candidate' OR approved_at IS NOT NULL),
  CHECK (jsonb_typeof(metrics) = 'object')
);
CREATE UNIQUE INDEX model_versions_uq0 ON model_versions (status) WHERE status = 'active';
CREATE UNIQUE INDEX model_versions_uq1 ON model_versions (status) WHERE status = 'candidate';
CREATE TABLE analysis_runs (
  id bigint GENERATED ALWAYS AS IDENTITY,
  model_version_id int NOT NULL REFERENCES model_versions (id),
  full_rerun boolean DEFAULT false NOT NULL,
  triggered_by bigint REFERENCES users (id),
  started_at timestamptz DEFAULT now() NOT NULL,
  finished_at timestamptz,
  status run_status DEFAULT 'running' NOT NULL,
  published_by bigint REFERENCES users (id),
  published_at timestamptz,
  PRIMARY KEY (id),
  CHECK (status NOT IN ('published', 'superseded') OR published_at IS NOT NULL),
  CHECK (status IN ('running', 'failed') OR finished_at IS NOT NULL),
  CHECK (full_rerun OR status NOT IN ('pending_publish', 'rejected'))
);
CREATE UNIQUE INDEX analysis_runs_uq0 ON analysis_runs (status) WHERE status = 'published';
CREATE TABLE batch_schedule (
  id smallint DEFAULT 1,
  enabled boolean DEFAULT false NOT NULL,
  interval_days smallint DEFAULT 1 NOT NULL,
  run_time time DEFAULT '02:00' NOT NULL,
  next_run_at timestamptz,
  set_by bigint REFERENCES users (id),
  updated_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (id),
  CHECK (id = 1),
  CHECK (interval_days > 0),
  CHECK (NOT enabled OR next_run_at IS NOT NULL)
);
CREATE TABLE aspect_priors (
  aspect_code varchar(12) REFERENCES aspects (code),
  p_global real NOT NULL,
  c_value real NOT NULL,
  updated_at timestamptz DEFAULT now() NOT NULL,
  p_global_neg real NOT NULL,
  PRIMARY KEY (aspect_code),
  CHECK (p_global BETWEEN 0 AND 1),
  CHECK (c_value > 0),
  CHECK (p_global_neg BETWEEN 0 AND 1),
  CHECK (p_global + p_global_neg <= 1)
);
CREATE TABLE analysis_results (
  id bigint GENERATED ALWAYS AS IDENTITY,
  run_id bigint NOT NULL REFERENCES analysis_runs (id),
  review_id bigint NOT NULL REFERENCES reviews (id),
  is_others boolean NOT NULL,
  truncated boolean NOT NULL,
  PRIMARY KEY (id),
  UNIQUE (run_id, review_id)
);
CREATE INDEX analysis_results_ix0 ON analysis_results (review_id);
CREATE TABLE aspect_sentiments (
  result_id bigint REFERENCES analysis_results (id),
  aspect_code varchar(12) REFERENCES aspects (code),
  polarity polarity NOT NULL,
  confidence real NOT NULL,
  below_tau boolean NOT NULL,
  PRIMARY KEY (result_id, aspect_code),
  CHECK (confidence BETWEEN 0 AND 1)
);
CREATE INDEX aspect_sentiments_ix0 ON aspect_sentiments (aspect_code, polarity);
CREATE TABLE product_aspect_summary (
  run_id bigint REFERENCES analysis_runs (id),
  product_id bigint REFERENCES products (id),
  aspect_code varchar(12) REFERENCES aspects (code),
  n_pos int NOT NULL,
  n_neg int NOT NULL,
  n_neu int NOT NULL,
  n_total int NOT NULL,
  smoothed_score real NOT NULL,
  anomaly anomaly_flag DEFAULT 'none' NOT NULL,
  PRIMARY KEY (run_id, product_id, aspect_code),
  CHECK (n_pos >= 0 AND n_neg >= 0 AND n_neu >= 0),
  CHECK (n_total = n_pos + n_neg + n_neu),
  CHECK (smoothed_score BETWEEN 0 AND 1)
);
CREATE INDEX product_aspect_summary_ix0 ON product_aspect_summary (run_id, aspect_code, smoothed_score DESC);
CREATE TABLE label_reviews (
  result_id bigint REFERENCES analysis_results (id),
  aspect_code varchar(12) REFERENCES aspects (code),
  source label_review_source NOT NULL,
  status label_review_status DEFAULT 'pending' NOT NULL,
  corrected_polarity polarity,
  reviewer_id bigint REFERENCES users (id),
  reviewed_at timestamptz,
  PRIMARY KEY (result_id, aspect_code),
  CHECK (status <> 'corrected' OR corrected_polarity IS NOT NULL),
  CHECK ((status = 'pending') = (reviewed_at IS NULL))
);
CREATE TABLE review_aspect_feedback (
  review_id bigint REFERENCES reviews (id),
  aspect_code varchar(12) REFERENCES aspects (code),
  polarity polarity,
  model_polarity polarity,
  model_confidence real,
  created_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (review_id, aspect_code),
  CHECK (polarity IS NOT NULL OR model_polarity IS NOT NULL),
  CHECK ((model_polarity IS NULL) = (model_confidence IS NULL)),
  CHECK (model_confidence BETWEEN 0 AND 1)
);
CREATE TABLE run_metrics (
  run_id bigint REFERENCES analysis_runs (id),
  metric_code monitor_metric,
  value real NOT NULL,
  baseline real,
  threshold real,
  sample_size int NOT NULL,
  flagged boolean DEFAULT false NOT NULL,
  computed_at timestamptz DEFAULT now() NOT NULL,
  PRIMARY KEY (run_id, metric_code),
  CHECK (sample_size >= 0),
  CHECK (value >= 0),
  CHECK (metric_code NOT IN ('author_correction_rate', 'label_review_correction_rate', 'below_tau_rate', 'oov_rate') OR value BETWEEN 0 AND 1),
  CHECK (NOT flagged OR threshold IS NOT NULL)
);
COMMIT;
```

## 5. Chưa chốt — quyết định trong chat codebase

- Cấu trúc repo (monorepo `frontend/`, `backend/`, `ml/`, `infra/`?), quy ước nhánh, review, CI.
- Thư viện frontend: router, quản lý trạng thái máy chủ, UI kit / CSS; cách sinh kiểu từ OpenAPI.
- Migration (Alembic) và dữ liệu mẫu: nạp UIT-ViSFD + danh mục Nhóm A; quy tắc gán Nhóm B **đã chốt** (DACN_03 mục 22, báo cáo 5.2.6); còn thiếu danh sách sản phẩm Nhóm B và từ khóa hãng.
- Băm mật khẩu (bcrypt/argon2), thời hạn JWT, giới hạn lượt `/analyze` (NF).
- Phần AI **đã có số** (DACN_03 mục 23): phiên bản đầu tiên là PhoBERT-base-v2 hạt giống 42, T = 0,5936, τ = 0,80, others_threshold = 0,39 → giá trị cho dòng `model_versions` đầu tiên. Trước đây: bạn AI đang sửa theo góp ý (softmax, hàm đánh giá chuẩn), sau đó chạy GP-1 rồi GP-2. Codebase cần **mô hình giả (stub) cùng giao diện `AcsaPredictor.predict`** để FE/BE làm song song.
- Phân công: nhóm có Duy, Huy và các bạn phụ trách FE/BE/AI; cân bằng FE/BE/AI.

## 5b. Cập nhật 16/11/2026

- **Không có tác nhân Bộ lập lịch.** Lịch chạy batch là cấu hình do quản trị viên đặt trong UC21 (màn hình quản trị lượt chạy); tiến trình nền đọc lịch đó rồi tạo lượt `scope = new`, `triggered_by` = quản trị viên đã đặt lịch hoặc null.
- **Pha dữ liệu đầu vào:** `CatalogLoader` chạy một lần đầu: kiểm tra cột bắt buộc, kiểu dữ liệu, số sao 1..5, `source_ref` không trùng; upsert brands/products; insert reviews (`source = visfd`); trả báo cáo số dòng nạp và số dòng bị loại kèm lý do.
- **Góp ý giảng viên về giao diện:** trông như trang TMĐT quen thuộc (cellphones, TGDĐ); có phân trang; trang chi tiết đơn hàng; chỗ xử lý đánh giá; đủ thông tin khi đặt hàng; admin và nhân viên có trang riêng đủ chức năng.


## 5c. Cập nhật 25/11/2026 (báo cáo v4.10.4) — việc cần làm trong codebase

Số bảng trong chương 5 **đổi**: API mua sắm 5.51 → **5.56**, màn hình 5.52 → **5.57**, test case 5.53–5.57 → **5.58–5.62**. Bảng mới: 5.51–5.54 (lược đồ đánh giá), **5.55 (chỉ số theo dõi mô hình)**.

1. **Migration:** thêm enum `monitor_metric` và bảng `run_metrics` (xem schema ở mục 4). Chạy lại `kiem_tra_rang_buoc.sql`, kỳ vọng **29** dòng "OK  bị từ chối".
2. **`ModelMonitor`** (đường ống ngoại tuyến, Hình 5.17): `compute(run)` gọi ở cuối lượt batch, sau `SummaryRepository.replace` và trước bước công bố (Hình 5.12 bước 22–23); `psi(expected, actual)` = Σ (a − e)·ln(a/e), ô 0 → 0,0001, lấy max qua 10 khía cạnh; `flag()` theo Bảng 5.55. Ngưỡng và cỡ mẫu tối thiểu (200 khía cạnh / 500 đánh giá) để trong cấu hình Backend; ghi `threshold` vào từng dòng; dưới cỡ mẫu tối thiểu thì `threshold = NULL`, `flagged = false`.
3. **`RunMetricRepository`**, `ModelAdminService.monitoring(model_id)`, endpoint **`GET /admin/models/{id}/monitoring`** (tham số `metric_code`, `from`, `to`; trả chuỗi theo lượt: run_id, thời điểm, value, baseline, threshold, sample_size, flagged) — Phụ lục C.
4. **MH-22:** biểu đồ chỉ số theo lượt, đường nền + ngưỡng, tô cảnh báo khi `flagged`, nhãn "chưa đủ mẫu"; gợi ý bắt đầu chu kỳ QT-04 khi chỉ số có nhãn bật cờ 2 lượt liên tiếp; tiến độ số đánh giá có phần người viết sửa so với mốc 780 (UC20 bước 2, 2a, 2b).
5. **Test:** TC-60 (author_correction_rate 60/300 = 0,20, nền 0,10 → threshold 0,15, flagged), TC-61 (PSI Pin (0,60; 0,25; 0,10; 0,05) → (0,40; 0,30; 0,20; 0,10) = 0,194, không cờ).
6. `label_review_correction_rate` là chỉ số GĐ2 (cần `label_reviews`), GĐ1 chưa tính.

## 5d. Cập nhật 25/11/2026 (báo cáo v4.10.5)

- **Phân vai:** Huy Frontend, Duy Backend, Khoa AI. Chỉ Duy sửa file báo cáo.
- **Lược đồ trạng thái mới** (Hình 5.24, 5.25) khớp đúng `model_status` và `run_status` đã có trong schema; không đổi lược đồ CSDL. Chuyển trạng thái nên kiểm ở tầng service: model candidate → active/retired (UC22), active → retired khi phiên bản khác được duyệt, retired → candidate khi khôi phục (UC20); run running → published (lượt theo lịch) / pending_publish (chạy lại toàn bộ) / failed; pending_publish → published/rejected (UC23); published → superseded.
- **QT-04 / UC22:** màn duyệt mô hình hiển thị kết quả **bootstrap ghép cặp** (KTC 95% của chênh lệch macro F1 cảm xúc trên phần 20% dữ liệu phản hồi mới và trên tập mốc, từng khía cạnh trên tập mốc). Phần tính bootstrap thuộc script huấn luyện (Khoa), Backend chỉ lưu và hiển thị — cần chốt chỗ lưu (vd. cột JSON trong `model_versions`) khi làm UC22. UC20 hiển thị thêm số ngày kể từ lần huấn luyện trước.
- **QT-05 (GĐ2):** khi làm, `support_tickets` cần thêm bộ phận phụ trách và hạn trả lời.

## 5e. Dữ liệu mẫu Nhóm A/B (29/11/2026, cập nhật sau rà soát Nhóm A)

- Gói `nhom_B_danh_muc.zip` (đặt vào `data/seed/` hoặc `docs/research/nhom_b/`): `products_groupA.csv` (A01–A08, giá ra mắt VN + `specs` JSON), `groupA_final.csv` (298 bình luận Nhóm A sau rà soát), `nhom_A_ra_soat.csv` (328 + keep/ly_do_loai), `tools/thong_ke.py`, `products_groupB.csv` (B01–B22, hãng hư cấu, `specs` JSON, `review_weight`, tồn kho), `review_assignment.csv` (source_ref → product_key), `real_names.py`, `assign_groupB.py`, `excluded_real_names.csv`.
- `CatalogLoader`: upsert `brands` (10 hãng: 4 thật của Nhóm A + 6 hư cấu) và `products` (30 dòng, `data_group` A/B); insert `reviews` với `source = visfd`, `source_ref` theo tệp gán. 2.310 bình luận nhắc tên thật bị loại không nạp (gồm cả 30 bình luận Nhóm A bị loại khi rà soát); Nhóm A 298, Nhóm B 8.514. Cột `tier`/`review_weight` không có trong bảng `products` — chỉ dùng lúc sinh dữ liệu.
- Giao diện: dùng tên trong `products_groupB.csv`, không dùng tên máy thật cho Nhóm B (đã gửi Huy danh sách đổi: Oppo A9 2020 → Vexo V20, Galaxy A31 → Tano Pro 8, bỏ hãng Oppo, đồng bộ giá Nhóm A).
- Seed C = 8 cho `aspect_priors` (đo lại trên 298 bình luận vẫn giữ 8, DACN_03 mục 28).

## 5f. NF-03 (29/11/2026, v4.10.8)

- NF-03: P95 suy luận < **150 ms**/đoạn trên CPU, tính cả tách từ. Cấu hình ngưỡng cờ `latency_p95_ms` = 150 (không còn 500). Nên có test đo P95 của /analyze trên máy triển khai.

## 5g. Đã đưa vào báo cáo v4.10.9 (30/11/2026) từ `THAY_DOI_CAN_DUA_VAO_BAO_CAO.md`

- Lược đồ: `batch_schedule` (một dòng, CHECK id = 1, interval_days > 0, bật lịch phải có next_run_at), `aspect_priors.p_global_neg` (đặt cuối bảng, CHECK tổng ≤ 1). `schema_spec.py` trong Project (DACN_05) và trong codebase phải giữ giống nhau; schema.sql ở mục 4 đã sinh lại.
- Báo cáo: DR-07, DR-09; 5.2.6 (IQR riêng từng nhóm); 5.3.1 + Hình 5.8 (tác vụ nền, 1 worker, khóa advisory, phục hồi khi khởi động, nhóm 16); 5.3.3 + Hình 5.12 (đánh giá mới, kết quả hiệu lực, RUN_IN_PROGRESS, PUBLISH_PENDING); 5.3.5 (23 thực thể, 25 bảng, Bảng 5.45, 5.46, 33/33, hai ý thiết kế mới, Hình 5.19–5.22); 5.3.6 (điểm chê với P_global_neg, nội suy tuyến tính, IQR riêng nhóm); Bảng 5.55 (cỡ mẫu mean_length 200, latency 100; nền oov 1,74%, từ vựng 9.145, độ dài 36,7; quy ước threshold hai phía); Bảng 5.56 (Server-Timing); Phụ lục C (schedule, GET /admin/runs/{id}, mã lỗi mới, password khi tạo tài khoản); UC19 (mật khẩu ban đầu), UC21 (1a, 1b, 2a), UC23 (ngưỡng đảo cực 3%, định nghĩa đảo cực); MH-21, MH-23; **TC-62** (bỏ qua lượt theo lịch khi còn pending_publish + 409 PUBLISH_PENDING), **TC-63** (interval_days = 0 → 422, không ghi audit_logs).
- Codebase cần thêm test cho TC-62, TC-63 nếu chưa có.

## 5h. Đã đưa vào báo cáo v4.10.10 (01/12/2026)

- Mục 7 của `THAY_DOI_CAN_DUA_VAO_BAO_CAO.md` (API danh mục và gợi ý): xem DACN_03 mục 31.

## 6. Cách làm việc với Duy

Liệt kê kế hoạch và chờ xác nhận trước khi làm; giải thích dễ hiểu cho người mới; trả lời khách quan; máy dùng **Arch Linux** (lệnh cài đặt theo pacman/AUR khi cần).


## 5i. Cập nhật 02/12/2026 (v4.10.12)
Migration 0004: `payment_status` thêm `refunded`; `products.sku` NOT NULL UNIQUE (điền cho 30 máy trước), `description`, `images jsonb` CHECK mảng; `payments.refunded_at/refunded_by/refund_note` + CHECK + chỉ mục một phần gồm `refunded`; `model_versions.created_at`, `metrics jsonb` CHECK object, `UNIQUE (status) WHERE status='candidate'`. Endpoint mới: `PATCH /admin/orders/{id}/payment`, `GET /reviews/{id}/order`, `GET /admin/audit-logs`, `POST /admin/models/{id}/restore`; `POST /orders` nhận `items`. Không làm `/contact`, hàng đợi 3 trạng thái, `/compare`. Chi tiết `Ghi_chu_Backend_02-12.md`, DACN_03 mục 33.

## 5j. Cập nhật 09/12/2026 (v4.10.13)
Không đổi lược đồ CSDL và API, trừ: `POST /orders` với `items` dùng cho cả Mua ngay và **Đặt lại đơn hàng** (MH-09, UC25 1b). UC05 có đặc tả (Bảng B.15, GĐ2), `/compare` vẫn GĐ2. MH-24 So sánh, MH-25 Đã lưu, MH-26 Liên hệ (chỉ thông tin, không form), MH-27 Điều khoản. DACN_03 mục 34.

## 5k. Cập nhật 09/12/2026 chiều (v4.10.14) và việc Backend còn lại
- Duy chốt: **Phụ lục D chỉ 3 ảnh** (D.1 MH-02, D.2 MH-03, D.3 MH-15), bỏ 20 khung còn lại; **không làm form Liên hệ** (giữ quyết định 02/12); bìa và các phần không phải nội dung nhóm tự lo, Claude không sửa.
- Việc Backend còn lại cho báo cáo tổng hợp ở `Viec_Backend_09-12.md`: đồng bộ lược đồ v4.10.12 (38/38); hoàn tất endpoint GĐ1; chạy 66 TC (đơn vị + tích hợp, TC-33 gửi đồng thời thật) → mục 6.2; kiểm thử tải NF-02 (P95 < 1.000 ms ở 100 người dùng; mức 10/50/100/200; `/analyze` tách riêng) và NF-07 (50 người đặt 10 chiếc cuối) → mục 7.2; bằng chứng NF-03/04/05 → mục 7.4; viết hiện thực Backend → mục 6.1. Kết quả gửi lại dạng markdown theo mẫu trong file.

## 5l. Cập nhật 14/12/2026 (v4.10.15 - v4.10.17)
- Không đổi lược đồ CSDL, API, use case hay test case.
- Mã thí nghiệm 7.3.2, 7.3.4: commit `docs/research/thi_nghiem/` (từ `thi_nghiem_7.3.2_7.3.4.zip`) vào Aspectra-core; README Nhóm A đổi "Hình 7.1" thành "Hình 7.2". Phụ lục G (Bảng G.1) cần mã commit của bản nộp.
- Bảng 4.6, 5.20, 5.57 không còn cột GĐ; danh sách GĐ2 vẫn như mục 1.
- Việc còn mở của cả nhóm: `DACN_08_VIEC_CON_LAI.md`.
