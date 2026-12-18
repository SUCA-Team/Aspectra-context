# ĐACN HK261 — QUYẾT ĐỊNH VỀ THAM SỐ VÀ KHỞI ĐẦU LẠNH

> Phần tiếp theo của `DACN_02_QUYET_DINH.md` (mục 9).

## 9. Quyết định 20/10/2026 — khởi đầu lạnh, tham số C, Nhóm A

**Bỏ hướng suy điểm khởi đầu từ thông số kỹ thuật (Specification-based Prior Fallback).** Chỉ nêu trong báo cáo như hướng *đã cân nhắc, không hiện thực* (mục 5.3.6) và hướng phát triển (Bảng 8.1).
- Lý do 1: hàm quy đổi thông số → tỉ lệ khen phải khớp từ dữ liệu, nhưng Nhóm A chỉ có 8 dòng máy, ~16 lượt nhắc pin mỗi máy, sai số ±12,6 điểm % mỗi ước lượng → không khớp được (mô phỏng với 8 dòng máy: xác suất phát hiện chỉ ~32% kể cả khi hiệu ứng thật lớn 20 điểm %).
- Lý do 2: catalog đã mô phỏng; thông số + hàm quy đổi đều do nhóm nhập → lập luận vòng tròn, đúng loại mục 4.3.3 cấm.
- **Đừng đề xuất lại** trừ khi có catalog thật với hàng chục dòng máy.

**Nhóm A dựng lại (đo 20/10/2026, chưa rà tay toàn bộ):** 8 dòng máy, 328 bình luận — A70 64, iPhone 7 Plus 63, A51 53, Joy 3 40, A71 39, A50s 30, Note 9S 27, A50 12. Loại **Galaxy J7** (6/6 bình luận kiểm đều nhắc J7 như máy cũ) và **iPhone 11** (11/18 đúng — hay bị nhắc như máy mơ ước). Precision trên mẫu mới 29 bình luận: 27 đúng ≈ 93% (trước lọc: 68%).

**Tham số làm mịn C = 8** (đo trên nhãn người của Nhóm A, gộp 10 khía cạnh có phân cực):
- Kiểm định chéo chia đôi ×400: C = 8, vùng gần bằng nhau 6–11,5. Bayes thực nghiệm (beta–nhị thức): C = 6,5, KTC95% 4–11,5. Bootstrap theo dòng máy: trung vị 9 / 7,5.
- Sai số (RMSE): thô 26,9 → C=8 21,3 → chỉ trung bình **24,7** điểm % ⇒ làm mịn có ích **và** các dòng máy thật sự khác nhau. (Bản ≤ v4.5 ghi 24,6, tính trên các lần chia khác; từ v4.6 dùng 24,7 tính trên đúng các lần chia của kiểm định chéo, khóa `cv_mean_only` trong C_result.json.)
- **Ngưỡng hiển thị: n ≥ C = 8 lượt nhắc.** Chỉ 43/80 ô (dòng máy × khía cạnh) đạt; Màn hình và Lưu trữ **0/8** → giao diện hiện "chưa đủ dữ liệu", VĐ-4 chỉ xếp hạng trên Chung, Hiệu năng, Pin, Tính năng, Camera.
- Chạy lại sau khi rà tay toàn bộ Nhóm A, và ở GĐ2 trên đầu ra mô hình.
- **Mã:** `do_tham_so/estimate_C.py` (khoảng 10 phút, hạt giống 2026; đã chạy lại từ bản sạch 21/10/2026, ra đúng các số trên) và `ve_hinh_chon_C.py` (vẽ biểu đồ). Giải thích chi tiết cho người mới: `Giai_thich_tham_so_C.md`; bộ slide 10 trang "Tham số làm mịn C".

**Số đo khác (tập Train):** P_global Pin 56,24%, Hiệu năng 54,42%, Camera 57,36%, Màn hình 54,16%. Trọng số lớp Lưu trữ cực đoan (trung tính 176,95 vs không đề cập 0,25) → cần chặn trần/căn bậc hai, AI quyết khi huấn luyện. Dùng ký hiệu **K** cho số lớp để không nhầm với C. Độ dài: bảng của nhóm tái lập khớp 100%; max_seq_length = 160 phủ 99,4–99,6% với hệ số BPE 1,25–1,35 (hệ số BPE thật chưa đo). Từ v4.4 đo bằng VnCoreNLP (xem mục 13).

**Biên lợi nhuận MWG:** dùng số **2025 ≈ 4,5%** (156.166 tỷ doanh thu thuần, LNST ~7.076 tỷ). Con số ~2,8% từng nêu là của năm 2024 — không dùng.

Mã nguồn và kết quả: thư mục `do_tham_so/` (Phụ lục G của báo cáo).

---

## 10. Quyết định 21/10/2026 — phát hiện bất thường bằng IQR (theo góp ý buổi họp)

Ghi chú họp với cô (sơ sài): *"Sử dụng thống kê ở QTNV … Đưa ra các đánh giá phân theo khía cạnh cho người dùng (vd. lỗi ở khía cạnh nào) → xử lý hỗ trợ cho user. IQR thống kê. Xác định tính bất thường trong dữ liệu."* Có một dòng "...." bị thiếu — chưa rõ nội dung.

**Cách hiểu đã chọn:** báo cáo dùng chữ "bất thường" (QT-03, HOTL) mà không định nghĩa → định nghĩa bằng IQR; kết quả quay về hỗ trợ người dùng qua QT-05. Ba câu cần hỏi lại cô: bất thường ở tầng nào; "user" là người mua hay khách khiếu nại; dòng bị thiếu.

**Đã đưa vào báo cáo (v4):**
- Quy tắc hai tầng (mục 5.3.6): chỉ xét sản phẩm có ≥ 8 lượt nhắc; IQR trên **điểm chê đã làm mịn**. Ví dụ Hiệu năng: Galaxy A50 (3/4 = 75% thô) là báo động giả nếu dùng tỉ lệ thô; iPhone 7 Plus (0/37) là "tốt bất thường" thật. Toàn Nhóm A: không máy nào "chê bất thường"; iPhone 7 Plus tốt bất thường ở Chung, Hiệu năng, Tính năng, Camera.
- Giới hạn đã ghi: IQR chỉ so sản phẩm với nhau (Galaxy A51 bị chê chung 48% vs mặt bằng 19,5% nhưng không bị gắn cờ vì các Samsung khác cũng cao).
- Bất thường trong dữ liệu (từ v4.4 là mục 5.2.9): 660 bình luận (5,9%) dài vượt rào 74,5 → **giữ lại**; 138 bình luận 5★ chỉ chê, 15 bình luận 1★ chỉ khen → giữ nhãn, một phần là câu hỏi xin hỗ trợ. Nguyên tắc: phát hiện bất thường ≠ loại bỏ.
- QT-05 viết mới: bình luận dạng hỏi + có khía cạnh bị chê → hàng đợi CSKH theo khía cạnh. **Không ghi con số** 987/720 (bộ nhận diện từ khóa chưa kiểm tay).
- Yêu cầu chức năng mới B4 (cờ bất thường), B5 (hàng đợi hỗ trợ theo khía cạnh) — GĐ2.

**Sửa một nhận định cũ:** "1.222 dòng ngày tương đối → không làm tính năng thời gian" là lý do sai. Thực tế 89% có ngày tuyệt đối (12/2016–08/2020); lý do đúng là **không có định danh sản phẩm** nên không có chuỗi thời gian theo máy. Thử IQR theo tháng trên toàn dữ liệu (17 tháng từ 4/2019): không tháng nào bất thường → không đưa vào báo cáo.

**Đính chính:** khi trao đổi từng nói "phần lớn" bình luận 5★-chỉ-chê là câu hỏi; thực tế theo từ khóa chỉ khoảng 30%. Báo cáo ghi "một phần".

Mã: `do_tham_so/anomaly.py` → `anomaly_result.json`.

---

## 11. Quyết định 21/10/2026 — vì sao chọn PhoBERT-base-v2 (từ v4.4 là mục 5.2.4)

Đã kiểm nguồn, ba phát hiện làm đổi cách lập luận:
- **Thin & Nguyen 2023** (VNU J. Sci. CS&CE 39(2):79–89) trên UIT-ViSFD, macro F1 ACSA: PhoBERT **74,44**, XLM-R **74,18** → gần như ngang nhau; **viT5-large 81,10** (cao nhất đã công bố, hướng sinh văn bản); "BERT+Processing" 78,76 = Le et al. → không được viết "PhoBERT tốt hơn XLM-R trên ViSFD".
- **ViSoBERT** (EMNLP 2023, 97M, 1GB bình luận MXH, không cần tách từ) thắng PhoBERT trên cả 5 tác vụ MXH (ViSpamReviews MF1 79,06 vs 76,18) nhưng **chưa có kết quả trên ViSFD** và **chỉ cho nghiên cứu**.
- **PhoBERT-base-v2 dùng giấy phép AGPL-3.0** (bản gốc phobert-base: MIT). Dự phòng: phobert-base.

Bốn lý do chọn: có mốc trên đúng ViSFD (74,44 và 78,76); đầu ra phân loại cho xác suất từng khía cạnh → hiệu chuẩn → ngưỡng HITL + xếp hạng; 135M ≈ nửa XLM-R base với F1 tương đương, viT5-large 866M giải mã tuần tự trái yêu cầu không GPU; v2 thêm 120GB web. Đánh đổi chấp nhận: không phải SOTA (viT5 +2,3 điểm so với 78,76); ViSoBERT để hướng phát triển; bắt buộc tách từ; AGPL.

---

## 12. Quyết định 21/10/2026 — mô hình use case (báo cáo v4.3 mục 5.1.3)

> Từ v4.7 đã mở rộng — xem mục 15 (30 UC, 6 tác nhân chính).

- **Tác nhân:** Khách vãng lai, Người mua, Quản lý ngành hàng, Chuyên viên CSKH, Quản trị hệ thống (chính); Thành viên (trừu tượng, cha của 4 vai có tài khoản); Bộ lập lịch (phụ, kích hoạt chạy phân tích định kỳ).
- **25 mục:** UC01–UC23 hướng tác nhân + UC-A1 (phân tích khía cạnh/cảm xúc một đánh giá) và UC-A3 (phân loại đối tượng của phân tích) nội bộ, chỉ được gọi qua «include». Đăng ký/đăng nhập tách UC07, UC08 nhưng đặc tả gộp một bảng.
- **Đã chốt:** khách vãng lai được dùng UC06 (phân tích thử một đoạn văn) **có giới hạn tần suất**; Quản lý ngành hàng dùng UC16 (truy vết đánh giá); huấn luyện mô hình (QT-04) do script ngoài hệ thống → **không** là use case, chỉ duyệt/công bố là UC22, UC23.
- **FR mới:** C6 Viết đánh giá, C7 Gửi yêu cầu hỗ trợ, B6 Quản lý danh mục; S5 mở rộng → Bảng 4.4 có **21 FR**.
- **Sơ đồ:** 1 tổng quát (8 nhóm chức năng) + 3 phân rã (mua sắm, vận hành, quản trị); UC GĐ2 vẽ nét đứt xám. Mã PlantUML ở `uml/`.
- **Đặc tả GĐ1 (7 bảng):** UC01, UC02, UC03, UC04, UC06, UC07+UC08, UC-A1. Đặc tả GĐ2 để Phụ lục B.
- **Lựa chọn thiết kế cần nhóm xác nhận:** UC04 điểm tổng hợp = trung bình các điểm đã làm mịn ở những khía cạnh người dùng chọn; dành một tỉ lệ vị trí cho sản phẩm chưa đủ dữ liệu; mỗi sản phẩm có câu giải thích kèm số lượt nhắc.

---

## 13. Quyết định 21/10/2026 — công nghệ, chuẩn bị dữ liệu, thiết kế (báo cáo v4.4)

**Nguyên tắc (yêu cầu của Duy):** tiêu chí đối sánh công nghệ phải rút từ yêu cầu dự án (ghi rõ FR/NF phục vụ); **không dùng kinh nghiệm/năng lực nhóm** làm tiêu chí hay lý do. Đã bỏ: dòng "Kinh nghiệm sẵn có", "Độ dốc học tập", Thách thức 5, "vừa sức", "khi có thêm thời gian". **Đừng đưa lại.**

**Cấu trúc 5.2 mới:** 5.2.1 FE, 5.2.2 BE, 5.2.3 CSDL, 5.2.4 ACSA (cũ 5.2.1), 5.2.5 bộ tách từ, 5.2.6 chuẩn bị dữ liệu, 5.2.7 rò rỉ, 5.2.8 độ dài, 5.2.9 bất thường. Mục 2.3 chỉ còn giới thiệu.

**Công nghệ đã chốt:**
- FE **React + TypeScript**: Vue và Angular cũng đạt mọi tiêu chí chức năng; yếu tố phân định là mức sử dụng (Stack Overflow 2025, chuyên nghiệp: React 46,9%, Angular 19,8%, Vue 18,4%). **SEO ngoài phạm vi** (đã thêm vào 1.3 và Bảng 8.1 → Next.js khi triển khai thật).
- BE **FastAPI** so với DRF, Flask, Express: Express loại vì mô hình PyTorch; FastAPI duy nhất có cả ASGI lẫn tự sinh OpenAPI. Đánh đổi: thêm SQLAlchemy + Alembic. Endpoint /analyze khai báo `def` để chạy trong threadpool.
- CSDL **PostgreSQL** so với MySQL, MongoDB: dùng trực tiếp FILTER, view vật chất hóa, JSONB+GIN; MongoDB loại vì không có khóa ngoại.
- Tách từ **VnCoreNLP (RDRSegmenter)**: tác giả PhoBERT khuyến nghị (README). Đo trên Train: PyVi chỉ 42,7% bình luận tách giống hệt, tạo lại 92,4% từ ghép; underthesea 17,2% / 93,8%. GPL-3.0+, cần Java trong container. ~~GP-3 (XLM-R) không tách từ.~~ (GP-3 đã bỏ ở v4.7, xem mục 15.)

**Sửa lỗi:** báo cáo cũ ghi "chín khía cạnh × 4 lớp" — sai. UIT-ViSFD có **10 khía cạnh** có phân cực + OTHERS (C đã đo trên 10; 43/80 ô = 8 máy × 10).

**Chuẩn bị dữ liệu (đo):** nhãn sạch (0 xung đột, 0 sai cú pháp); 170 bình luận chỉ có OTHERS (115/18/37). Train: 398 bình luận kiểu dấu "khỏe" vs 203 "khoẻ"; từ điển VnCoreNLP chỉ có kiểu "khoẻ, hoạ, tuỳ, xoá" → chuẩn hóa về kiểu này. Dấu câu dính chữ ("pin.còn"): 1.367 bình luận (17,6%). **Từ điển teencode 43 mục, lập chỉ từ Train** (loại token mơ hồ h, s, m, t, p, g, tr; giữ đơn vị dính số 500k, 4tr): phủ 50,5% Train, 8.257 lượt thay; Dev 51,0%, Test 52,0%. Tác dụng lên F1 **chưa đo** → AI so có/không trên Dev. VnCoreNLP: hệ số độ dài 0,988, P99 = 107 → max_seq_length = 160 giữ nguyên (99,46–99,62%). Bình luận Train dài nhất 846 ký tự → giới hạn UC06 = 1.000 ký tự.

**Thiết kế (5.3):** sơ đồ thành phần 2 mức (3 container Docker Compose; model ở volume); sitemap 5 khu theo vai trò; 4 sơ đồ tuần tự (UC04, UC06, phân tích theo batch, UC17); 2 sơ đồ lớp; ERD + lược đồ luận lý 2 phần. Điểm cốt lõi CSDL: kết quả gắn với **analysis_runs** (giữ nhiều phiên bản, báo cáo khác biệt, quay lại); **aspect_priors** lưu P_global, C. API GĐ1 12 điểm cuối /api/v1; GĐ2 ở Phụ lục C. 28 test case. Giới hạn số lượt UC06 mặc định đề xuất 10/phút — **tạm**, hiệu chỉnh sau kiểm thử tải. Giao diện: 13 màn hình MH-01 → MH-13 (xem `DACN_01` mục 3). (Từ v4.7: 6 khu, 6 sơ đồ tuần tự, 3 sơ đồ lớp, CSDL 3 phần, 26 điểm cuối, 47 test case — xem mục 15.)

**Còn mở:** quy tắc gán bình luận vào sản phẩm Nhóm B (TODO trong 5.2.6); rà tay 328 bình luận Nhóm A; đo hệ số BPE thật; ablation teencode trên Dev.

Mã: `do_tham_so/teencode.py`, `seg_vncore.py`, `seg_compare.py`. Sơ đồ: `so_do_thiet_ke/`.

---

## 14. Quy ước thuật ngữ (báo cáo v4.5)

- **Giữ nguyên thuật ngữ tiếng Anh "batch"** (Duy chọn, 21/10/2026). Không dùng "theo mẻ" hay "theo lô". Viết: "phân tích theo batch", "lượt chạy batch", "lệnh chạy batch". Lần đầu xuất hiện (mục 4.2.4) có giải thích: "batch processing: gom nhiều đánh giá lại và phân tích trong một lượt chạy".
- Các nhóm bình luận nhỏ trong một lượt chạy batch gọi là "nhóm bình luận", không gọi là "lô", để tránh nhầm.

---

## 15. Quyết định 02/11/2026 — bổ sung chu trình mua bán, bỏ GP-3 (báo cáo v4.7)

**Vấn đề:** đến v4.6, hệ thống không có mua bán (1.3 để thanh toán, kho vận ngoài phạm vi; 4.1.2 ghi "không hiện thực thanh toán"), nên mọi sơ đồ trình cho cô đều thiếu chức năng cơ bản nhất của website bán lẻ. Duy duyệt toàn bộ đề xuất ("được").

**Phạm vi đã chốt:**
- **Thanh toán:** COD + **trực tuyến giả lập** (trang có nút Thành công / Thất bại). **Không** kết nối cổng thật, không thu/lưu thông tin thẻ. Thiết kế qua giao diện `PaymentProvider` (CodProvider, MockOnlineProvider) để thêm cổng thật sau chỉ cần một lớp mới.
- **Vai trò mới: Nhân viên bán hàng** (kế thừa Thành viên) → 5 vai có tài khoản, 6 tác nhân chính. Tài khoản không tự đăng ký.
- **FR mới:** C8 giỏ hàng, C9 đặt hàng (trừ tồn kho), C10 thanh toán, C11 đơn hàng của tôi (+ hủy khi chưa xác nhận), B7 xử lý đơn (GĐ1); B8 tồn kho thủ công (GĐ2). **C6 Viết đánh giá lên GĐ1**, chỉ cho sản phẩm trong đơn **đã giao**, mỗi dòng đơn một lần. Tổng **27 FR, 13 ở GĐ1** (C1–C4, C6, C8–C11, A1, A2, B7, S1). **NF-07** toàn vẹn đơn hàng: không bán vượt tồn, tối đa một lần thanh toán thành công, gửi lặp không tạo đơn thứ hai (Idempotency-Key).
- **Trạng thái đơn:** chờ thanh toán (chỉ online) → chờ xác nhận → đã xác nhận → đang giao → đã giao; đã hủy luôn hoàn tồn. Khách tự hủy khi chờ thanh toán/chờ xác nhận; sau đó chỉ nhân viên. Trừ tồn **lúc tạo đơn**, trong một giao dịch với `SELECT … FOR UPDATE`. Trạng thái đơn và trạng thái thanh toán là **hai cột riêng**. Đơn đã thanh toán online bị hủy chỉ đánh dấu `refund_pending`.
- **Đánh giá mới:** lưu với `source = user`, `order_item_id UNIQUE`. Kết quả UC-A1 trả ngay cho người viết xem; **thống kê sản phẩm chỉ cập nhật ở lượt batch kế tiếp** (mọi con số công khai đi qua lượt phân tích đã công bố). Cổng kiểm duyệt/đối tượng phản hồi (A3, B3) vẫn GĐ2.
- **Use case:** UC24 giỏ hàng, UC25 đặt hàng «include» UC26 thanh toán, UC27 theo dõi/hủy đơn, UC28 xử lý đơn; UC10 lên GĐ1. **30 UC, 14 ở GĐ1**, 12 bảng đặc tả. Sơ đồ mới `UC04_mua_hang`; UC00 có 10 nhóm.
- **Quy trình:** QT-01 **vẽ lại** tới bước tạo đơn (bản của Huy dừng ở "ra quyết định mua" — cần báo Huy); **QT-06 Xử lý đơn hàng** mới, ghi trung thực là không có chuẩn công bố làm căn cứ. RACI thêm hàng NVBH (A, R ở QT-06; C ở QT-05).
- **Thiết kế:** TK04c (carts, cart_items, orders, order_items, payments, order_status_history), TK08 lược đồ trạng thái, TK05c lớp mua bán, SD05 đặt hàng & thanh toán, SD06 xử lý đơn → đánh giá; TK01/TK02/TK03/TK04a/TK06 cập nhật. API GĐ1 **26 điểm cuối**; **47 test case** (TC-29–TC-47 mua bán, có kiểm thử đặt hàng đồng thời).
- **Ngoài phạm vi (Bảng 8.1):** cổng thanh toán thật, hoàn tiền tự động, hóa đơn điện tử, kết nối vận chuyển, nhiều kho, mã giảm giá, tự hủy đơn chờ thanh toán quá hạn.

**Bỏ GP-3 (XLM-R):** chuyển sang hướng phát triển để GĐ1 tập trung vào chu trình mua bán; còn GP-1, GP-2 — vẫn đủ yêu cầu ≥ 2 giải pháp. XLM-R vẫn ở bảng đối sánh mô hình nền (số đã công bố 74,18). Vì không còn GP-3, câu "GP-3 không tách từ" ở mục 13 không còn áp dụng.

Sơ đồ: `so_do_use_case/`, `so_do_quy_trinh/` (QT01, QT06), `so_do_thiet_ke/`. Mã chỉnh báo cáo: `edits8.py` (v4.6 → v4.7, 113 trang).

---

## 16. Theo mail của cô 02/11/2026 — báo cáo v4.8

Mail: cập nhật báo cáo đến thiết kế chi tiết (thiết kế AI/ML, sitemap, UI/UX, test case); chuẩn bị code base; **yêu cầu dữ liệu đặt ngay sau yêu cầu phi chức năng** khi làm thiết kế CSDL.

- **4.3.3 Yêu cầu dữ liệu** (đã đúng vị trí, sau 4.3.2): thêm phần "Dữ liệu vận hành của hệ thống" với **DR-01 đến DR-09** (tài khoản, sản phẩm và tồn kho, đánh giá, giỏ và đơn, thanh toán, kết quả phân tích, tham số tính điểm, văn bản phân tích tức thời không lưu, dữ liệu GĐ2), mỗi DR ghi nguồn, ràng buộc, quy mô, quyền truy cập và bảng ở 5.3.5. Phần UIT-ViSFD giữ nguyên dưới tiêu đề con thứ hai.
- **5.3.6 thêm thiết kế huấn luyện** (Bảng "Cấu hình huấn luyện khởi đầu"): GP-1 TF-IDF 1–2 gram + hồi quy logistic (thử LinearSVC); GP-2 PhoBERT + tầng tuyến tính 768 → 10×4+1, AdamW lr {2e-5, 3e-5, 5e-5}, warmup 10%, batch 32, tối đa 5 epoch, dừng sớm sau 2 epoch, 3 hạt giống; thử bỏ bớt teencode và 3 dạng trọng số lớp. Hiệu chuẩn T bằng NLL trên Dev, đo ECE. Đóng gói phiên bản mô hình trong volume. Đây là **giá trị khởi đầu**, bạn AI chốt trên Dev. Tham khảo mới [54] Devlin et al. (BERT).
- **5.3.8 UI/UX:** 8 nguyên tắc (con số kèm cỡ mẫu, "chưa đủ dữ liệu" khác điểm thấp, truy vết, không chỉ dùng màu, ghi rõ giả lập, chỉ hiện thao tác hợp lệ, lỗi theo mã API, NF-06) + **13 màn hình MH-01–MH-13** + luồng trình diễn. Ảnh giao diện chèn ở Phụ lục D; không nhắc công cụ thiết kế.
- **Sơ đồ QT-02, QT-04, QT-05** đã vẽ (Phụ lục A), đủ 6 quy trình. Còn TODO sơ đồ liên kết giữa các quy trình.
- **Code base: Duy bảo khoan, chưa làm.**

---

## 17. Đối sánh giao diện 5.2.1 có thêm tiêu chí khách quan (báo cáo v4.8.2, 03/11/2026)

Duy thấy React/Vue/Angular "nhìn quá giống nhau". Thêm hai tiêu chí phân định được, giữ nguyên lựa chọn **React + TypeScript** nhưng ghi rõ đánh đổi:
- **Kích thước JS tải lần đầu (nhóm đo, gzip -9)**, cùng app mẫu 2 trang + router chính thức: **Vue 33 KB, Angular 64 KB, React 79 KB**; chỉ lõi: 25 / 35 / 66 KB. **Vue thắng tiêu chí này**; React nặng hơn Vue ~46 KB. Mã: `do_tham_so/fe_bundle/` (`do_kich_thuoc.sh`, cần Node ≥ 22.22.3 vì Angular CLI 22).
- **Chu kỳ phiên bản:** Angular một bản lớn/12 tháng, hỗ trợ ~24 tháng [55 angular.dev]; React 16→19 trong 7 năm, bản cũ vẫn vá bảo mật [57 endoflife.date]; Vue 2→3 phá tương thích, Vue 2 EOL 31/12/2023 [56 Vue blog].
- Lý do chọn React: hệ thống cho doanh nghiệp vận hành lâu dài → ưu tiên bảo trì (quy mô sử dụng 46,9%, chu kỳ dài hơn Angular) hơn kích thước tải. Đánh đổi: không có NFR về thời gian tải; nếu sau này đặt ngưỡng tải trên di động thì **Vue là phương án đầu tiên nên xem xét**. Đo lại kích thước gói thật ở mục 7.1.
- Không lấy được số lượt tải npm (api.npmjs.org bị chặn trong môi trường làm việc).

---

## 18. Kết quả AI đầu tiên — ViSoBERT của bạn AI (03/11/2026), CHƯA đưa vào báo cáo

Bạn AI tự đổi sang `uitnlp/visobert`, đặt bài toán 41 sigmoid (10 khía cạnh × {None, Pos, Neg, Neu} + OTHERS), BCE, dừng sớm (chọn epoch 15), dò 41 ngưỡng trên Dev. Báo: macro F1 41 nhãn Test 62,74% (T = 0,5: 55,92%), micro 86,96%; 90,62 mẫu/giây trên GPU T4.

**Tính lại từ `Test_predictions.csv`** (khớp số của bạn): F1 nhận diện khía cạnh (macro 10 khía cạnh) **81,47%**; F1 cảm xúc (macro 30 cặp khía cạnh#cực) **52,78%** — thấp hơn cả SA2SL 63,06% (cách tính cần đối chiếu lại [4]). Lưu trữ 0,14. **46,4% bình luận có ít nhất một khía cạnh mâu thuẫn** (2 cực cùng bật 4,6% số cặp, None + cực 2,2%, không bật gì 1,3%) → không dùng được cho giao diện.

**Lỗi trong tài liệu của bạn:** Dev ghi 1.298 mẫu (thật 1.112); "GENERAL#None > 60%" (thật ~38%); "PERFORMANCE#Negative 2–4%" (thật ~19%); tốc độ đo trên GPU, NF-03 cần CPU; 10/41 ngưỡng chạm biên 0,10; max_length 512; chưa có trọng số lớp, GP-1, nhật ký siêu tham số.

**Hướng đã gợi ý:** đổi sang softmax 4 lớp × 10 + sigmoid OTHERS, CE có trọng số lớp; hàm đánh giá chuẩn [4]/[5]; chạy GP-1, rồi PhoBERT (GP-2) và ViSoBERT cùng đầu ra; ViSoBERT là **giải pháp thử nghiệm thêm**, chưa thay PhoBERT (giấy phép chỉ nghiên cứu, chưa có mốc trên ViSFD). Test chỉ chạy một lần cho cấu hình cuối. File góp ý: `Gop_y_phan_AI_ViSoBERT.md`.

---

## 19. Thiết kế lại cơ sở dữ liệu (báo cáo v4.8.4, 04/11/2026)

Duy thấy thiết kế CSDL chưa tốt và ký hiệu không phải ERD hiện đại. Đã làm lại toàn bộ mục 5.3.5:
- **Ký hiệu chân quạ (crow's foot / IE)**, vẽ bằng Graphviz: ERD khái niệm 19 thực thể (trang ngang) + 3 lược đồ luận lý dạng bảng có PK/FK/UK, kiểu dữ liệu, cột null in nghiêng; đường nối tới đúng cột khóa ngoại. Bỏ các sơ đồ PlantUML TK03, TK04a/b/c.
- **Nguồn duy nhất `so_do_csdl/schema_spec.py`** → `schema.sql` (PostgreSQL 16, 21 bảng, 12 kiểu liệt kê) + sơ đồ. Đã tạo thật trên PostgreSQL 16; **15/15 thao tác vi phạm bị từ chối** (`kiem_tra_rang_buoc.sql`, Bảng 5.46).
- **Thay đổi thiết kế:** `aspects` thành bảng tra cứu (bỏ enum aspect_code); gộp giỏ hàng thành `cart_items(user_id, product_id)` (bỏ `carts`); trạng thái thanh toán **chỉ ở `payments.status`** (pending, succeeded, failed, refund_pending), bỏ `orders.payment_status` và `payments.method`; `reviews` bỏ `user_id`, thêm **khóa ngoại phức hợp (order_item_id, product_id)** + CHECK nguồn; `user_preferences` (mảng) → `user_preference_aspects` + `users.preference_consent_at`; `aspect_sentiments`, `label_reviews` dùng khóa chính phức hợp; chỉ mục duy nhất một phần: một thanh toán thành công/đơn, một mô hình active, một lượt published (thêm `run_status = superseded`).
- Phi chuẩn hóa có chủ đích: bản chụp tên/đơn giá ở `order_items`, tổng tiền ở `orders` (CHECK total = subtotal + shipping_fee), `product_aspect_summary` theo lượt chạy.
- 5.2.3: tiêu chí "view vật chất hóa" đổi thành "ràng buộc duy nhất có điều kiện (chỉ mục một phần)" vì thiết kế không dùng view vật chất hóa; [51] cập nhật.
- Sửa kèm: DR-02/03/04/05/09, TC-35, TC-42, lược đồ lớp TK05c (`CartRepository.clear(user_id)`), slide CSDL.

---

## 20. Quyết định 13/11/2026 — mở rộng Giai đoạn 1, đánh giá A+B, 23 màn hình (báo cáo v4.10)

Ghi lại từ cuộc trò chuyện làm v4.10; chi tiết vận hành ở `DACN_01` mục 3.

- **GĐ1 = 19/27 chức năng** (thêm B1 bảng điều khiển không cảnh báo, B2 tra cứu đánh giá, B6 danh mục, B8 tồn kho thủ công, S2 tài khoản + theo dõi mô hình, S5 chạy lại batch có hai điểm duyệt). GĐ2: C5, C7, A3, B3, B4, B5, S3, S4. Use case GĐ1: 21 hướng tác nhân + UC-A1 (14 đặc tả ở 5.1.3, 8 ở Phụ lục B); 59 test case. Phương án cắt nếu trễ: lịch sử tồn kho chi tiết (B8) trước, rồi chỉ số vận hành ở MH-22.
- **Lượt batch:** lượt theo lịch (chỉ đánh giá mới, mô hình đang hoạt động) công bố ngay; lượt chạy lại toàn bộ sau khi đổi mô hình qua hai điểm duyệt (QT-04). Thêm `run_status = failed`.
- **Đánh giá theo khía cạnh, phương án A+B:** không cho người mua chấm thẳng 10 khía cạnh (mô hình mất vai trò; nhãn tự khai khác bản chất nhãn UIT-ViSFD; mất câu chữ để truy vết). A: chip gợi ý khía cạnh khi viết. B: sau khi gửi, người viết xác nhận/sửa/bỏ/thêm khía cạnh, không bắt buộc, làm một lần; lưu `review_aspect_feedback` tách khỏi nhãn mô hình, không đổi số liệu công khai ngay; GĐ2 mới đưa vào hàng đợi CSKH trước khi dùng tái huấn luyện. Điểm cuối `PUT /reviews/{id}/aspect-feedback`; TC-48, TC-49.
- **Giao diện như app thật:** không nhãn "mô phỏng/giả lập" trên màn hình; tính chất mô phỏng công bố ở báo cáo, data card, khi trình diễn và trang Điều khoản sử dụng. Trang thanh toán giả lập trình bày như trang quét mã QR, hai nút Xác nhận đã thanh toán / Hủy giao dịch (= nhánh thành công / thất bại). 23 màn hình (20 GĐ1, 3 GĐ2), Bảng D.1, Hình D.1–D.23. Số liệu trên giao diện là minh họa; chỉ số mô hình ở MH-22/23 là giả, phải thay trước khi chụp ảnh nộp.
- **CSDL bổ sung (báo cáo đã ghi, `schema_spec.py` chưa làm):** `review_aspect_feedback`, `inventory_movements`; enum `stock_reason`, `label_review_source`, `moderation_status`, `feedback_target`, `ticket_status` thêm `answered`; `audit_logs` chỉ cho thêm dòng và thuộc GĐ1. Cách hiện thực "chỉ thêm dòng" chưa chốt (trigger hay thu hồi quyền).

**Đối chiếu 14/11/2026:** con số khớp giữa bảng và lời văn (19 chức năng, 22 UC GĐ1, 59 TC). Sửa TC-59 tham chiếu nhầm TC-66 → TC-58. Hình đã cũ nhưng chưa đánh dấu: 5.12, 5.13, 5.14, QT-02 (Phụ lục A). Quy ước "đoạn mới không nhắc GĐ1" thay bằng: được ghi giai đoạn để phân định phạm vi, không dùng làm lý do biện minh (`DACN_01` mục 9).

## 21. Thiết kế CSDL theo v4.10 (14/11/2026)

| Quyết định | Lý do | Phương án bị loại |
|---|---|---|
| `audit_logs` chỉ thêm dòng bằng **trigger** chặn UPDATE, DELETE, TRUNCATE | Nằm ngay trong `schema.sql` nên được kiểm chứng cùng các ràng buộc khác; không phụ thuộc cấu hình tài khoản khi triển khai | Thu hồi quyền UPDATE/DELETE của tài khoản ứng dụng (đúng nhưng nằm ngoài lược đồ, dễ quên khi dựng lại môi trường) |
| `review_aspect_feedback` khóa chính (review_id, aspect_code); `polarity` null = bỏ khía cạnh; `model_polarity` null = khía cạnh người viết thêm; CHECK không được cả hai cùng null | Phần người viết sửa tách khỏi nhãn mô hình; giữ ảnh chụp đầu ra mô hình lúc hiển thị để so | Ghi đè vào `aspect_sentiments` (mất nhãn gốc, trộn hai nguồn) |
| `label_reviews` khóa ngoại tới `analysis_results` và `aspects`, cột `source` (below_tau, author_correction) | Khía cạnh người viết thêm không có dòng trong `aspect_sentiments` nên khóa ngoại cũ tới đó sẽ chặn sai | Khóa ngoại phức hợp tới `aspect_sentiments` (bản v4.8.4) |
| `inventory_movements`: số lượng có dấu + `stock_reason`; CHECK đặt/hủy đơn phải gắn đơn, điều chỉnh tay phải có người thực hiện | Đối chiếu được `products.stock` với lịch sử; khớp UC15 | Chỉ lưu số tồn hiện tại |
| `analysis_runs.full_rerun`; CHECK lượt theo lịch không vào `pending_publish`/`rejected`; lượt đã kết thúc phải có `finished_at`; thêm `failed` | Khớp quyết định 13/11: lượt theo lịch công bố ngay, chạy lại toàn bộ qua hai điểm duyệt | Thêm kiểu liệt kê `run_scope` (phải thêm vào Bảng 5.44, không cần thiết) |
| `support_tickets` (GĐ2): khóa ngoại phức hợp (order_id, user_id) → `orders(id, user_id)`; `source_review_id` cho yêu cầu hệ thống tự mở; CHECK đã phản hồi mới được đóng | Đơn nêu trong yêu cầu phải thuộc người gửi; khớp UC11, UC18 (5a) | Kiểm tra ở tầng dịch vụ |

Kiểm chứng: 27/27 thao tác vi phạm bị từ chối trên PostgreSQL 16 (15 cũ + 12 mới).


---

## 22. Quyết định 15/11/2026 — quy tắc gán bình luận vào sản phẩm Nhóm B (đóng TODO mục 5.2.6)

**Chọn phương án B3: theo hãng rồi ngẫu nhiên, số lượng không đều, gán riêng từng bình luận bằng hàm băm.**

1. **Tập cần gán:** mọi bình luận UIT-ViSFD (Train + Dev + Test, giữ đúng cách chia gốc) không thuộc Nhóm A.
2. **Nhận diện hãng:** chỉ đọc văn bản gốc (chữ thường, NFC), so với một danh sách từ khóa cố định theo hãng, lưu trong mã seed. Khớp **đúng một** hãng và hãng đó có sản phẩm Nhóm B → ứng viên là các sản phẩm Nhóm B cùng hãng. Không khớp hãng nào, khớp từ hai hãng trở lên, hoặc hãng không có sản phẩm Nhóm B → ứng viên là toàn bộ sản phẩm Nhóm B.
3. **Chọn sản phẩm:** u = sha256("261:" + source_ref) quy về [0, 1); chọn trong các ứng viên theo trọng số `review_weight` của từng sản phẩm (chuẩn hóa trong tập ứng viên). Gán riêng từng bình luận nên khi một bình luận chuyển giữa Nhóm A và Nhóm B (sau khi rà tay 328 bình luận), các bình luận khác không đổi chỗ.
4. **Số lượng không đều:** `review_weight` ghi trong tệp danh mục Nhóm B, chia vài bậc (phổ biến / trung bình / ít), để có sản phẩm dưới ngưỡng n ≥ 8 ở một số khía cạnh → giao diện thể hiện được trạng thái "chưa đủ dữ liệu".
5. **Hạt giống:** 261. Không dùng nhãn cảm xúc, số sao hay đầu ra mô hình (tránh lập luận vòng tròn, mục 4.3.3).

**Vì sao không phụ thuộc phần ML đang làm:** quy tắc chỉ đọc văn bản gốc; đổi mô hình, T, τ, teencode không đổi phân bổ. Ràng buộc với ML: giữ đúng cách chia Train/Dev/Test gốc vì `source_ref` = tên tập + chỉ số dòng gốc.

**Hệ quả cần ghi trong báo cáo:** các sản phẩm Nhóm B rút từ cùng một phân bố, nên điểm khía cạnh của chúng sát trung bình chung; gợi ý giữa các sản phẩm Nhóm B không mang ý nghĩa so sánh, đúng DR-02 (chỉ phục vụ trình diễn). Ngoài ra batch chạy cả trên bình luận Train mà mô hình đã học, nên số liệu trên giao diện không dùng làm bằng chứng chất lượng mô hình.

**Phương án bị loại:** B1 ngẫu nhiên đều (bình luận nhắc hãng này hiện trên máy hãng khác); xáo cả tập rồi chia (đổi Nhóm A làm xáo lại toàn bộ Nhóm B); gán theo số sao (tương quan với cảm xúc).

**Còn mở:** danh sách sản phẩm Nhóm B (số lượng, hãng, `review_weight`) và danh sách từ khóa hãng.

**Đã đưa vào báo cáo v4.10.1 (15/11/2026):** mục 5.2.6 thay đoạn [CẦN BỔ SUNG] bằng ba đoạn: quy tắc, lý do từng lựa chọn, hai hệ quả khi đọc số liệu. Giữ một [CẦN BỔ SUNG] nhỏ cho danh sách sản phẩm Nhóm B và từ khóa hãng.

---

## 23. Kết quả PhoBERT-base-v2 và ViSoBERT của bạn ML (15/11/2026), CHƯA đưa vào báo cáo

Bạn ML gửi bản đề xuất bổ sung 5.2.4, 7.3.1 (Bảng 7.1), Bảng 5.38, Bảng 8.1. Cả hai mô hình đã dùng softmax 4 lớp × 10 + sigmoid OTHERS, max_len 160, phân chia chuẩn. Số báo cáo (Test): **PhoBERT-base-v2 88,89 / 80,53** (F1 khía cạnh / cảm xúc, một số, không ±); **ViSoBERT 84,09 ± 0,53 / 74,76 ± 0,68**. PhoBERT cao hơn Le và cs. [5] (86,03 / 78,76) → cần kiểm chứng.

**Chưa đưa vào báo cáo vì:** PhoBERT không có ± qua hạt giống (nghi chọn hạt giống trên Test); chưa có file dự đoán + script F1 để tính lại theo cách [4]/[5]; thiếu GP-1; NF-03 (CPU < 500 ms) khẳng định nhưng chưa đo; nhận định "ViSoBERT vượt trội về teencode" không có số đo (cần F1 trên tập con có/không teencode, hoặc ablation teencode trên Dev); thiếu F1 từng khía cạnh, T, ECE, τ; giọng văn chưa trung tính. Góp ý gửi lại: `Gop_y_ket_qua_PhoBERT_ViSoBERT.md`.

Lựa chọn PhoBERT-base-v2 làm GP-2 không đổi (khớp mục 11).

**Lần 2 (15/11/2026, chiều):** bạn ML gửi bản mới — PhoBERT 88,89 ± 0,50 / 80,53 ± 0,65 (3 hạt giống 42, 100, 2026); GP-1 (TF-IDF 1–2 gram + hồi quy logistic, C = 10 chọn trên Dev) 80,59 / 71,88; thời gian CPU batch 1: GP-1 5,08 ms, GP-2 82,23 ms (P95 121,5) → đạt NF-03; F1 từng khía cạnh (Lưu trữ GP-2 75,00 trên 27 mẫu); T = 0,5936, ECE Test 11,56% → 0,29%; ngưỡng OTHERS 0,39; tập con teencode: GP-2 không giảm (89,41 vs 89,09).
**Vấn đề còn lại:** con số cảm xúc 80,53 là macro 30 cặp "có điều kiện trên khía cạnh xuất hiện" (định nghĩa chưa rõ); macro 30 cặp thường là **66,40 ± 0,66** — dưới NF-01 (70%). Bài báo [4] chỉ ghi "macro average"; tính ngược từ Bảng 5 của [4] thì F1 khía cạnh 84,48 có vẻ gồm OTHERS (11 dòng) → GP-2 tính tương tự ≈ 86,4. Chưa được viết "vượt Le và cs.". Ngoài ra: ngưỡng theo từng khía cạnh lệch thiết kế argmax; khảo sát τ theo bình luận thay vì theo nhãn; cấu hình 8 epoch khác bảng 5.3.6, đỉnh Dev ở epoch cuối. Góp ý: `Gop_y_ket_qua_PhoBERT_ViSoBERT_lan2.md`. **Chờ Duy chốt thước đo chính cho NF-01** trước khi đưa vào báo cáo.

**Lần 3 và quyết định (15/11/2026):** bạn ML định nghĩa rõ 4 thước đo, giữ argmax cho 10 khía cạnh (đúng thiết kế), đổi tên ngưỡng OTHERS thành `others_threshold` = 0,39, khảo sát τ lại theo **từng nhãn** (3.454 nhãn trên Dev), ghi máy đo (Xeon 2,00 GHz, 2 luồng; cả GP-1 và GP-2 đều tính VnCoreNLP), F1 11 nhãn GP-2 = 86,41 (hạt giống 42).
- **Duy chốt NF-01 đo bằng macro F1 cảm xúc trên 30 cặp** → GP-2 **66,40 ± 0,66, chưa đạt 70%**; ghi thẳng trong 7.3.1 và Bảng 8.1. F1 có điều kiện (80,53) là thước đo phụ. Không kết luận chênh lệch với [4], [5] về F1 cảm xúc vì cách tính của họ không rõ.
- **Duy chốt τ = 0,80** (Dev: nhãn giữ lại đúng 89,66%, gắn cờ 22,73%). Lý do không chọn 0,85: nhãn dưới τ bị loại khỏi thống kê, τ cao làm nhiều khía cạnh rơi dưới n ≥ 8.
- Phiên bản triển khai đầu tiên: hạt giống 42, T = 0,5936, ECE Test 11,56% → 0,29% (gộp 22.240 đầu ra, 15 ngăn).
- **Đã đưa vào báo cáo v4.10.2:** 2.1.2 (định nghĩa thước đo), NF-01, Bảng 5.38, 5.2.4 (đoạn kiểm chứng), 5.3.6 (trỏ tới 6.1), 6.1 (cấu hình đã chốt, Bảng 6.1 hội tụ, hiệu chuẩn, Bảng 6.2 khảo sát τ), 7.3.1 (Bảng 7.1 mới, Bảng 7.2 F1 từng khía cạnh, Bảng 7.3 tập con teencode), Bảng C cũ 7.2 → **7.4**, Bảng 8.1 thêm 2 dòng.
- **Còn thiếu (CẦN BỔ SUNG ở 6.1):** tốc độ học đã chọn, kết quả ablation (teencode, 3 dạng trọng số lớp), thời gian và phần cứng huấn luyện. Nên làm tiếp: tăng epoch (Dev còn tăng ở epoch 8), đo ViSoBERT trên hai tập con teencode.


---

## 24. Bản v4.10.3 (16/11/2026): gộp bản sửa của nhóm, bỏ tác nhân Bộ lập lịch

Duy sửa v4.10.2 ở một nơi khác (khảo sát, hình mới, bỏ Bộ lập lịch). File sửa bị mất trang bìa, Tóm tắt, chân trang và trường số trang, nên các thay đổi được **chép lại lên v4.10.2** thay vì dùng file đó làm gốc.
- **Bỏ tác nhân Bộ lập lịch** (theo góp ý giảng viên khi xem sơ đồ ngữ cảnh): lượt chạy theo lịch là thao tác quản trị viên đặt trong UC21. Đã sửa Bảng 4.4, S5, bảng tác nhân, danh mục UC, mục 5.3.3, đặc tả UC21 (Phụ lục B), quyền `POST /admin/runs` (Phụ lục C), Hình 5.1, 5.5, 5.12, 4.2.
- **Hình 5.12** có thêm pha 1 "Dữ liệu đầu vào" (CatalogLoader kiểm tra cột, kiểu, số sao, source_ref không trùng; nạp brands, products, reviews; báo số dòng nạp và bị loại) — chỉ ở lần chạy đầu. Logic công bố giữ như v4.10.
- **Chương 3:** khảo sát thêm social listening tại Việt Nam (YouNet Media/SocialHeat, Buzzmetrics, Reputa, Kompa) và Shopee, Lazada có ảnh chụp (Hình 3.1, 3.2); Bảng 3.2 thêm cột; tài liệu [58]–[65]. Nhận định: Shopee đã chia tóm tắt theo khía cạnh nhưng không có tỉ lệ hay số lượt.
- **Hình 4.1** (dòng hàng, dòng tiền), **Hình 4.2** (sơ đồ ngữ cảnh rút gọn), **Hình A.1** (bản đồ quy trình); Phụ lục A đánh số lại A.1–A.7.
- **Phụ lục G tạm bỏ** theo ý Duy; 8 chỗ trong thân bài vẫn trỏ tới Phụ lục G — sẽ ghi lại khi Duy gửi đủ nội dung.

**Góp ý giảng viên (ghi trong bản v4.8 Duy gửi), chưa xử lý trong báo cáo:**
- Lược đồ đánh giá mô hình: cùng mô hình thử nhiều cách tiếp cận, nhiều mô hình so với nhau, checklist các trường hợp (dễ, khó), ghi kết quả chạy, thêm thước đo ngoài macro F1; xem thử "BamiBert".
- Theo dõi suy giảm mô hình khi vận hành: đo thế nào, giảm bao nhiêu thì tinh chỉnh lại, bao nhiêu đánh giá mới thì tinh chỉnh; giữ một phần dữ liệu ban đầu làm mốc.
- Giao diện: giống trang TMĐT quen thuộc (cellphones, TGDĐ), có phân trang, chi tiết đơn hàng, xử lý đánh giá, đủ thông tin khi đặt hàng, trang riêng đủ chức năng cho admin và nhân viên.


---

## 25. Bản v4.10.4 (25/11/2026): lược đồ đánh giá và theo dõi mô hình khi vận hành

Xử lý hai góp ý giảng viên ghi ở mục 24 (lược đồ đánh giá; theo dõi suy giảm). Duy quyết: (1) thêm bảng `run_metrics`; (2) **không** dùng BamiBERT — buổi báo cáo gần nhất cô đã nói đủ phạm vi; (3) thêm 2 test case.

**Lược đồ đánh giá (mục 5.3.6, thay đoạn "Đánh giá." cũ):**
- **Bảng 5.51 ma trận thí nghiệm:** TN-1 GP-1 (hệ số điều chuẩn 0,1/1/10; có/không teencode); TN-2 GP-2 (lr 2e-5/3e-5/5e-5; 3 dạng trọng số lớp; có/không teencode) trên Dev; TN-3 8 vs 12 epoch (Dev còn tăng ở epoch 8); TN-4 3 hạt giống 42/100/2026 trên Test, mỗi hạt giống 1 lần; TN-5 ViSoBERT đối chứng (+ 2 tập con teencode); TN-6 bộ tình huống, chỉ chẩn đoán. PhoBERT-large, XLM-R, viT5 không chạy, chỉ là mốc tham khảo Bảng 7.1.
- **Bảng 5.52 thước đo** 4 nhóm: độ chính xác (F1 khía cạnh 10/11 nhãn, F1 cảm xúc 30 cặp = chính, F1 có điều kiện, F1 từng khía cạnh + ma trận nhầm lẫn); độ tin cậy (ECE 15 ngăn, độ chính xác giữ lại / tỉ lệ dưới τ); vận hành (CPU trung vị, P95, batch); độ ổn định (độ lệch chuẩn hạt giống, chênh lệch tập con teencode, tỉ lệ đúng bộ tình huống).
- **Bảng 5.53 kiểm thử theo tình huống** theo CheckList [66] (MFT/INV/DIR): TH-01 phủ định, 02 mỉa mai, 03 khen chê lẫn lộn, 04 so sánh máy khác, 05 câu hỏi xin hỗ trợ, 06 teencode ngoài từ điển (INV), 07 đổi tên máy (INV), 08 thêm câu không liên quan (INV), 09 tăng mức độ (DIR), 10 bình luận > 160 token (tập con), 11 khía cạnh hiếm Lưu trữ (tập con). 20–50 câu/tình huống, 2 người gán nhãn độc lập, chỉ giữ câu trùng; chỉ chẩn đoán.
- **Bảng 5.54 mẫu nhật ký** 10 trường (mã lượt, mục đích, commit + từ điển + phân chia, cấu hình, Dev theo epoch, Test, hiệu chuẩn, môi trường, tệp kết quả, kết luận).
- **7.3.5** thay placeholder bằng **Bảng 7.5** (tình huống × số câu × tỉ lệ đúng GP-1/GP-2 × ví dụ sai), ô trống + [CẦN BỔ SUNG] cho bạn ML.

**Theo dõi mô hình khi vận hành (mục 5.3.6, sau "Đóng gói và phục vụ"; Bảng 5.55).** ModelMonitor tính cuối mỗi lượt batch → `run_metrics`; MH-22 vẽ theo thời gian. Chỉ số và ngưỡng **khởi điểm**:

| metric_code | Nền | Cờ |
|---|---|---|
| author_correction_rate (khía cạnh người viết đổi/bỏ/thêm ÷ khía cạnh mô hình gán cho đánh giá người dùng trong lượt) | TB 4 lượt theo lịch đầu | ≥ nền + 5 điểm %, 2 lượt liên tiếp |
| label_review_correction_rate (GĐ2) | như trên | như trên |
| below_tau_rate | 22,73% (Dev, τ = 0,80) | ngoài 17,73–27,73% |
| prediction_psi (max qua 10 khía cạnh, phân phối 4 lớp; ô 0 → 0,0001) | dự đoán trên Test UIT-ViSFD | > 0,25; 0,10–0,25 chỉ ghi nhận [67] |
| oov_rate (từ ngoài từ vựng Train) | Test UIT-ViSFD | × 1,5 |
| mean_length (âm tiết) | Train | lệch > 30% |
| latency_p95_ms (/analyze) | 121,5 ms | > 500 ms (NF-03) |

- Cỡ mẫu tối thiểu để xét cờ: 200 khía cạnh (tỉ lệ), 500 đánh giá (PSI); dưới mức → "chưa đủ mẫu". Ngưỡng nằm trong cấu hình Backend, lưu kèm mỗi dòng. Sau 4 lượt đầu đặt lại theo dao động thật.
- **Điều kiện bắt đầu chu kỳ QT-04:** cờ chỉ số **có nhãn** bật 2 lượt liên tiếp, hoặc ≈ **780 đánh giá có phần người viết sửa** (10% của 7.786 Train). Cờ chỉ số không nhãn → quản trị viên đọc mẫu rồi quyết.
- **Tập mốc:** Test UIT-ViSFD giữ nguyên qua mọi chu kỳ; dữ liệu phản hồi mới chia 80/20; ứng viên phải cao hơn trên 20% mới **và** không thấp hơn > 1 điểm F1 cảm xúc trên tập mốc (chống quên). Tập mốc chỉ dùng ở điểm duyệt, không chọn cấu hình.
- **Giới hạn:** phần sửa của người viết không ngẫu nhiên (người thấy sai dễ sửa hơn) → chỉ theo dõi xu hướng, giả định tỉ lệ gửi phần sửa ổn định.
- Lý do bỏ "F1 trên phản hồi người viết" khỏi kế hoạch: `review_aspect_feedback` chỉ lưu khía cạnh bị sửa, nên không phân biệt được "xác nhận đúng" với "không gửi" → F1 trên tập này lệch hẳn về phía lỗi.

**CSDL:** bảng `run_metrics` (PK run_id + metric_code; value, baseline, threshold, sample_size, flagged, computed_at; CHECK value ≥ 0, các tỉ lệ ∈ [0,1], flagged ⇒ threshold NOT NULL), enum `monitor_metric` (7 giá trị). **24 bảng, 17 kiểu liệt kê, 22 thực thể; 29/29 thao tác vi phạm bị chặn** trên PostgreSQL 16 (thêm: tỉ lệ > 1; bật cờ không lưu ngưỡng). DR-06 thêm run_metrics. Bảng 5.44, 5.45, 5.46 thêm dòng. Hình 5.19, 5.22 vẽ lại.

**Sửa khác:** đoạn ngưỡng τ (mục tiêu 92–95% và 10–20% không đạt cùng lúc theo Bảng 6.2 → τ = 0,80); Bảng 5.13 (giám sát mô hình), Bảng 5.14 bước 1, 2, 5; Hình A.4 (QT-04) vẽ lại; Hình 5.12 pha 4 thêm ModelMonitor → run_metrics; Hình 5.17 thêm ModelMonitor, RunMetricRepository, `monitoring()`; UC20 bước 2, 2a, 2b mới; MH-22; Phụ lục C thêm `GET /admin/models/{id}/monitoring`; **TC-60** (cờ author_correction_rate 0,20 > 0,15), **TC-61** (PSI Pin = 0,194, không cờ); 5.4 "61 test case"; tài liệu **[66] CheckList (Ribeiro và cs., ACL 2020), [67] Yurdakul & Naranjo 2020 (PSI), [68] Lu và cs. 2019 (concept drift)**.

**Còn mở:** Bảng 5.50 vẫn ghi "tối đa 5 epoch" (cấu hình khởi đầu) trong khi thực tế chạy 8 epoch và TN-3 thử 12 — sửa khi bạn ML gửi phần 6.1. Bảng 8.1 còn dòng "Chưa thử nghiệm ViSoBERT" mâu thuẫn với 7.3.1 — chờ file markdown của bạn ML.


---

## 26. Bản v4.10.5 (25/11/2026): gộp bản Google Docs cũ của nhóm

Duy gửi `Báo cáo đồ án chuyên ngành.docx` (xuất 24/11 từ Google Docs). Kiểm tra cho thấy **không phải** bản ngay trước v4.10.4 mà là nhánh tách từ khoảng **v4.6** (còn GP-3, Bộ lập lịch, mua hàng ở GĐ2, 26 yêu cầu chức năng/7 ở GĐ1, tài liệu dừng ở [53]; thiếu Chương 6, Phụ lục A–F; còn "Todo", "Theo góp ý của giảng viên"), có phần sửa riêng của thành viên nghiệp vụ. Duy xác nhận: **chỉ Duy sửa file**, thành viên khác gửi markdown.

**Đã lấy sang (Duy duyệt):**
- **Bìa:** GVHD "PGS.TS Võ Thị Ngọc Châu"; Đỗ Minh Huy 2352374 Frontend, Trần Văn Duy 2352197 Backend, Tô Nguyên Khoa 2352586 AI. Giữ bố cục bìa tiếng Việt hiện có.
- **Bảng 3.1 Chiến lược tìm kiếm** (có đến v4.8.2, mất từ v4.8.4): đặt ở **đầu Chương 3, không đánh số mục**, để giữ 3.1/3.2/3.3 đúng mẫu báo cáo của khoa. Bảng 3.1–3.3 cũ → 3.2–3.4. Thêm nguồn social listening, ảnh chụp Shopee/Lazada; "15 công trình khoa học, 10 nguồn hệ thống; số tài liệu đã xem: [CẦN BỔ SUNG]".
- **QT-02:** tập đối tượng phản hồi nhiều nhãn; **Bảng 5.8 mới "Cách xử lý theo từng đối tượng"** (thay "Ba hành động A/B/C"); bước 6a/6b song song, 6b mở yêu cầu dịch vụ sang QT-05 (đường vào 1c); nhãn Dịch vụ & Phụ kiện của bình luận có đối tượng dịch vụ vào thống kê dịch vụ, không vào điểm sản phẩm (GĐ2). **Không** đưa con số "81%" của bản cũ (ước lượng từ khóa chưa kiểm tay). UC-A3 bước 4 sửa theo. Hình A.5 vẽ lại, giữ bước người viết xác nhận khía cạnh.
- **QT-03:** bước 1a (định kỳ) / 1b (tín hiệu khiếu nại lặp lại từ QT-05); bước 6 tách theo đối tượng (GĐ2); 8a gửi nhà phân phối, **8b chuyển nhân viên bán hàng (QT-06)** (bản cũ ghi bộ phận kho vận — không khớp phạm vi hiện tại).
- **QT-05 đổi tên "Xử lý khiếu nại và phản hồi dịch vụ"**: ba đường vào (1a khách, 1b câu hỏi từ QT-02, 1c dịch vụ tiêu cực từ QT-02), nhánh dịch vụ 4' (xác minh với bộ phận phụ trách, hạn trả lời, ISO 10002 điều 7.5, 7.6), luồng báo cáo định kỳ 8–10 (điều 8), đoạn định tuyến theo đối tượng. Ghi rõ GĐ2 và **lỗ hổng lược đồ: `support_tickets` cần thêm bộ phận phụ trách và hạn trả lời khi hiện thực**. UC18 thêm luồng 3a. Bảng 5.2 thêm ký hiệu «gửi»/«nhận», thanh song song; Bảng 5.3 thêm vai trò. Hình A.7 vẽ lại.
- **QT-04, gộp với v4.10.4:** bốn tình huống kích hoạt — quản trị viên yêu cầu, **quá 90 ngày**, ≈780 đánh giá có phần sửa, cờ chỉ số theo dõi (có nhãn: 2 lượt liên tiếp; không nhãn: quản trị viên xác nhận sau khi đọc mẫu) — **và** điều kiện đủ dữ liệu ≈780. **Điểm duyệt 1:** (a) tốt hơn có ý nghĩa trên 20% dữ liệu mới (cận dưới KTC 95% bootstrap ghép cặp theo bình luận, 1.000 lần, > 0), (b) cận dưới trên tập mốc ≥ −1 điểm, (c) không khía cạnh nào giảm có ý nghĩa trên tập mốc. Chọn bootstrap thay McNemar (bản cũ) vì McNemar so tỉ lệ đúng từng mẫu, còn thước đo là macro F1 trên 10 khía cạnh; trích [69] Dror và cs., ACL 2018. Điểm duyệt 2: quản lý ngành hàng cho ý kiến. **TN-7 đường cong học** (25/50/75/100% Train) để đo lại mốc 780. Sửa Bảng 5.13, 5.14 (bước 2, 6, 10, 11), 5.15, UC22, UC20, Hình A.4.
- **Hai lược đồ trạng thái mới:** Hình 5.24 phiên bản mô hình (candidate → active/retired, retired → candidate khi khôi phục) + lượt chạy batch (running → published/pending_publish/failed; pending_publish → published/rejected; published → superseded); Hình 5.25 đánh giá do người mua viết (visible: chờ lượt batch → đã có trong thống kê; held/rejected GĐ2). Hình 5.24 cũ → 5.26. Nguồn `TK09_trang_thai_luot_chay.puml`, `TK10_trang_thai_danh_gia.puml`.

**Không lấy:** sơ đồ quy trình đặt trong Chương 5 (giữ Phụ lục A, theo Duy); triển khai **4 container** (tách batch) — chưa hỏi, vì đổi NF-05 và Hình 5.8; PSI 0,2 (giữ 0,25 theo [67]); mốc 400 nhãn ≈5% (giữ 780 ≈10%, cả hai đều là giá trị khởi điểm chờ TN-7); "Giao diện người dùng" thay "Frontend" ở tiêu đề (trái quy ước).

**Lưu ý mẫu báo cáo của khoa** (`Final report template_Vietnamese_20260830.docx`): mẫu có mục **5.3.10 "Các chính sách đối với xử lý của hệ thống và các bên thứ 3"** — báo cáo hiện chưa có mục này.


---

## 27. Danh mục Nhóm B hư cấu (29/11/2026, báo cáo v4.10.6) — thay phần "theo hãng" của mục 22

**Quyết định (Duy, cô đã đồng ý dùng máy giả):** Nhóm B dùng **sản phẩm và hãng hư cấu**; Nhóm A giữ 8 máy thật.
- **Lý do:** bình luận Nhóm B ghép ngẫu nhiên → dùng tên thật thì trang của máy thật hiện tỉ lệ khen/chê bịa; không cần tra giá/thông số; không vướng ảnh, nhãn hiệu. Nhóm A giữ tên thật vì bình luận thật sự nói về các máy đó (VĐ-3, VĐ-4 dựa vào điều này).
- **Bỏ bình luận nhắc tên thật** khỏi phần gán (vẫn dùng huấn luyện mô hình): mẫu `real_names.py` gồm tên hãng, viết tắt (ss, sam, ip, ios, xr, xs, mi+số), mã dòng máy (chữ+số liền: a51, y19…; note/reno/joy/live/active/star+số; số+plus/pro/pro max), biên từ Unicode. Lần đầu dùng `[a-z]` làm biên → khớp nhầm "được 2", "đầy 100"; đã sửa. Kiểm mẫu các khớp chỉ do viết tắt/mã máy: đều là tên thật (kể cả chip A10).
- **Số đo** (10.794 bình luận ngoài Nhóm A): chỉ 1.599 nhắc đúng một hãng, 8.993 không nhắc hãng → bước "gán theo hãng" của mục 22 chỉ chạm 15%; nay bỏ. **Loại 2.250 (20,8%)**, gán **8.544**. Bình luận bị loại có từ so sánh 42,1% so với 14,6% ở phần được gán (bộ từ khóa "so với, hơn, thua, bằng, máy cũ…") → ghi là hệ quả thứ ba ở 5.2.6.
- **Danh mục** (`products_groupB.csv`): Novaa (Pulse 5, Pulse 5 Pro, Edge 10, Lite 2), Kestra (K8, K8 Plus, Neo 3, Max 20), Lumira (One, One Max, Mini), Vexo (V20, V20 SE, Y5, X1), Orbis (Play 4, Play 4 Pro, Go), Tano (T3, T3 Plus, C1, Pro 8); giá 2,29–19,99 triệu, chip thật (Snapdragon, Helio, Unisoc), Android 10. Bậc: phổ biến ×6 (trọng số 25, tồn 50), trung bình ×8 (12, tồn 30), ít ×8 (1, tồn 10).
- **Phân bố:** phổ biến 795–890 bình luận/máy, trung bình 373–437, ít 27–41. Ô dưới n ≥ 8 (nhãn gốc): phổ biến + trung bình 10/140 (chỉ Lưu trữ); ít 32/80 (Màn hình, Thiết kế, Lưu trữ, Dịch vụ & Phụ kiện).
- **Khóa:** A01–A08 (thứ tự tên máy), B01–B22; `source_ref` = `train:12`; hạt giống 261; `review_assignment.csv` xác định (SHA-256 6c2cc5d7…41c6b4e2).
- **Báo cáo:** 5.2.6 (quy tắc, lý do, kết quả gán, ba hệ quả), Bảng 4.9 dòng Nhóm B, DR-02 ("22 sản phẩm Nhóm B"), đoạn "Tránh so sánh gây bất lợi cho thương hiệu có thật".
- **Còn mở (đã xử lý ở mục 28):** giá Nhóm A; đổi tên máy thật trên giao diện.

---

## 28. Rà soát Nhóm A, đo lại C, giá Nhóm A (29/11/2026, báo cáo v4.10.7)

**Rà soát 328 bình luận Nhóm A** (AI rà nháp, kèm lý do; **nhóm cần kiểm lại 30 bình luận bị loại** vì báo cáo ghi "nhóm rà soát thủ công" và Phụ lục F ghi "nhóm kiểm lại"): giữ **298 (90,9%)**, loại 30, chủ yếu so sánh/khuyên mua máy khác. Theo máy (giữ/tổng): A50 2/12, A50s 29/30, A51 51/53, A70 63/64, A71 36/39, Joy 3 34/40, Note 9S 24/27, iPhone 7 Plus 59/63. File: `groupA_reviewed.csv` (keep, ly_do_loai), `groupA_final.csv`.
- **Quyết định:** giữ 8 dòng máy (A50 còn 2 bình luận, là sản phẩm thật ít dữ liệu); bỏ A50 cho cùng kết luận.
- **C (298 bl):** CV 7,5 (vùng phẳng 5,5–11), EB 7 (KTC 4–12,5); bootstrap CV trung vị 8,25 (4,5–23), EB 7 (3,5–22). Sai số C=8: 21,1 điểm %; thô 26,8; chỉ trung bình 24,6. **Giữ C = 8** (trong vùng phẳng, số nguyên dùng làm ngưỡng). Đối chiếu: 328 bl → 8 / 6,5; bỏ A50 (296 bl) → 7,5 / 7. Chạy lại 328 bl tái lập đúng số cũ.
- **Hệ quả:** ô ≥ 8 lượt nhắc 40/80 (50%): Chung, Hiệu năng, Pin, Tính năng 7/8; Camera, DV&PK 4; Giá 3; Thiết kế 1; Màn hình, Lưu trữ 0. 7.3.4 bỏ Camera khỏi tiêu chí (còn Chung, Hiệu năng, Pin, Tính năng).
- **Bất thường (Bảng 5.48, Hiệu năng):** Q1 35,5%, Q3 47,4%, rào 17,8%/65,2%; iPhone 7 Plus 0/34 chê → điểm 6,9% tốt bất thường; A50 0 lượt nhắc. Toàn Nhóm A: iPhone 7 Plus tốt bất thường ở **2** khía cạnh (Hiệu năng, Tính năng), không còn Chung, Camera. Ví dụ báo động giả A50 (3/4 chê) giữ lại, ghi là trước rà soát và cả 4 bình luận đều so sánh.
- **Bảng 5.49 / Hình 5.26:** Pin ≈14 (1–27) ±13,2; Hiệu năng ≈19 (0–34) ±11,5; Màn hình ≈4 (0–7) ±26,6; hình vẽ lại với N = 14.
- **real_names.py mở rộng:** viết liền ip7/ip7plus/ssa50, "note 9s"; loại IP65–IP68 (chuẩn kháng nước). 30 bình luận A bị loại đều rơi vào excluded. **Gán lại:** ngoài A 10.824; loại **2.310 (21,3%)**; Nhóm B **8.514** (phổ biến 790–887, trung bình 372–436, ít 27–41; ô dưới ngưỡng không đổi 10/140, 32/80). Từ khóa so sánh cố định "so với|hơn|thua|không bằng|lên đời|từng dùng|máy cũ": bị loại 38,7% vs được gán 13,8% (số cũ 42,1/14,6 không tái lập được do không lưu bộ từ khóa → thay). SHA-256 review_assignment.csv: 323cfcc2…11f84950. Mã A lấy theo tên trong products_groupA.csv (không theo thứ tự).
- **Giá Nhóm A** (giá ra mắt VN): A50 6.990.000; A50s 7.790.000; A51 7.990.000; A70 9.290.000; A71 10.490.000; Joy 3 2.690.000; Note 9S 5.490.000; iPhone 7 Plus 22.290.000. Kèm specs JSON.
- **Gửi Huy:** đổi Oppo A9 2020 → Vexo V20; Galaxy A31 → Tano Pro 8; bỏ hãng Oppo; đồng bộ giá Nhóm A và tổng tiền; 30 sản phẩm; máy rẻ nhất Tano C1 2.290.000.
- **Còn mở:** Phụ lục G được nhắc nhiều nơi nhưng chưa có trong báo cáo.


---

## 29. NF-03 và quy ước kèm tên mã (29/11/2026, báo cáo v4.10.8)

**NF-03 (Duy chọn):** "Phân vị thứ 95 của thời gian suy luận dưới **150ms** cho một đoạn văn bản, chạy trên CPU, tính cả bước tách từ" (trước: dưới 500 ms). Số đo GP-2: trung vị 82,23 ms, P95 121,50 ms (Xeon 2,00 GHz, 2 luồng, batch 1, chưa gồm HTTP). Đổi theo: 5.2.2 (lý do loại Express), Bảng 5.55 ngưỡng cờ latency_p95_ms > 150 ms, 7.3.1 "Mức đáp ứng yêu cầu" (thêm câu: dư ~28 ms, phải đo lại đầu cuối trên máy chủ triển khai). **Rủi ro:** đo qua /analyze trên máy chủ yếu hơn có thể vượt 150 ms; khi đó cờ latency bật và NF-03 không đạt.

**Kèm tên mã:** ở mỗi mục (reset theo Heading 1–3), lần đầu một mã xuất hiện trong lời văn thì chèn " (tên ngắn)", trong ngoặc thì " - tên ngắn". Không chèn: bảng, chú thích, đoạn giữ chỗ [..], dãy > 3 mã hoặc khoảng "UC19–UC23", chỗ ngay sau đã có tên/dấu ":", "(", hoặc 40 ký tự trước đã nêu tên. Kết quả: 83 chỗ chèn, 55 mã trong dãy dài giữ nguyên. Mã: `gloss/plan.py`, `stage_nf03_gloss.py`. Tên ngắn:

```python
# Tên ngắn kèm theo mã, rút từ các bảng định nghĩa trong báo cáo
G = {
 'GP-1': 'TF-IDF và hồi quy logistic', 'GP-2': 'PhoBERT-base-v2',
 'NF-01': 'độ chính xác của mô hình', 'NF-02': 'hiệu năng giao diện lập trình', 'NF-03': 'độ trễ phân tích tức thời',
 'NF-04': 'bảo mật', 'NF-05': 'khả năng triển khai', 'NF-06': 'khả năng sử dụng trên nhiều kích thước màn hình', 'NF-07': 'toàn vẹn đơn hàng',
 'VĐ-1': 'thông tin số sao che giấu', 'VĐ-2': 'so sánh các giải pháp', 'VĐ-3': 'tham số làm mịn', 'VĐ-4': 'xếp hạng theo khía cạnh so với số sao',
 'DR-01': 'tài khoản người dùng', 'DR-02': 'danh mục sản phẩm, tồn kho và khía cạnh', 'DR-03': 'đánh giá sản phẩm', 'DR-04': 'giỏ hàng và đơn hàng',
 'DR-05': 'thanh toán', 'DR-06': 'kết quả phân tích', 'DR-07': 'tham số tính điểm', 'DR-08': 'văn bản phân tích tức thời', 'DR-09': 'dữ liệu vận hành khu quản trị',
 'TN-1': 'dò cấu hình GP-1', 'TN-2': 'dò cấu hình GP-2', 'TN-3': 'so 8 và 12 epoch', 'TN-4': 'ba hạt giống trên tập kiểm thử',
 'TN-5': 'ViSoBERT đối chứng', 'TN-6': 'bộ kiểm thử theo tình huống', 'TN-7': 'đường cong học',
 'TH-01': 'phủ định', 'TH-02': 'mỉa mai', 'TH-03': 'khen chê lẫn lộn', 'TH-04': 'so sánh với máy khác', 'TH-05': 'câu hỏi xin hỗ trợ',
 'TH-06': 'teencode ngoài từ điển', 'TH-07': 'đổi tên máy, tên hãng', 'TH-08': 'thêm câu không nói về máy', 'TH-09': 'tăng mức độ',
 'TH-10': 'bình luận dài hơn 160 token', 'TH-11': 'khía cạnh hiếm',
 'QT-01': 'mua hàng trực tuyến', 'QT-02': 'đánh giá sau mua và xử lý phản hồi', 'QT-03': 'quản lý danh mục hàng hóa',
 'QT-04': 'kiểm soát chất lượng phân tích và cập nhật mô hình', 'QT-05': 'xử lý khiếu nại và phản hồi dịch vụ', 'QT-06': 'xử lý đơn hàng',
 'C1': 'duyệt, tìm kiếm và lọc sản phẩm', 'C2': 'biểu đồ khía cạnh trên trang chi tiết', 'C3': 'xem đánh giá theo khía cạnh',
 'C4': 'gợi ý theo khía cạnh ưu tiên', 'C5': 'so sánh sản phẩm theo khía cạnh', 'C6': 'viết đánh giá', 'C7': 'gửi yêu cầu hỗ trợ',
 'C8': 'giỏ hàng', 'C9': 'đặt hàng', 'C10': 'thanh toán', 'C11': 'theo dõi đơn hàng của tôi',
 'A1': 'phân tích một đánh giá', 'A2': 'phân tích tức thời', 'A3': 'phân loại đối tượng phản hồi',
 'B1': 'bảng điều khiển phản hồi', 'B2': 'tra cứu đánh giá', 'B3': 'hàng đợi sàng lọc', 'B4': 'cờ khía cạnh bất thường',
 'B5': 'hàng đợi yêu cầu hỗ trợ', 'B6': 'quản lý danh mục sản phẩm', 'B7': 'xử lý đơn hàng', 'B8': 'tồn kho thủ công',
 'S1': 'đăng nhập, đăng ký, phân quyền', 'S2': 'tài khoản và theo dõi mô hình', 'S3': 'kết xuất báo cáo', 'S4': 'lưu tiêu chí ưu tiên có xin đồng ý',
 'S5': 'chạy lại phân tích theo batch',
 'UC01': 'duyệt, tìm kiếm và lọc sản phẩm', 'UC02': 'xem chi tiết sản phẩm', 'UC03': 'xem đánh giá theo khía cạnh', 'UC04': 'nhận gợi ý theo khía cạnh',
 'UC05': 'so sánh sản phẩm', 'UC06': 'phân tích tức thời', 'UC07': 'đăng ký', 'UC08': 'đăng nhập, đăng xuất', 'UC09': 'lưu tiêu chí ưu tiên',
 'UC10': 'viết đánh giá', 'UC11': 'gửi yêu cầu hỗ trợ', 'UC12': 'bảng điều khiển phản hồi', 'UC13': 'xem cảnh báo bất thường',
 'UC14': 'kết xuất báo cáo', 'UC15': 'quản lý danh mục và tồn kho', 'UC16': 'tra cứu đánh giá', 'UC17': 'sàng lọc bình luận',
 'UC18': 'xử lý yêu cầu hỗ trợ', 'UC19': 'quản lý tài khoản', 'UC20': 'theo dõi mô hình', 'UC21': 'chạy phân tích theo batch',
 'UC22': 'duyệt mô hình mới', 'UC23': 'duyệt công bố kết quả phân tích lại', 'UC24': 'quản lý giỏ hàng', 'UC25': 'đặt hàng',
 'UC26': 'thanh toán', 'UC27': 'theo dõi và hủy đơn', 'UC28': 'xử lý đơn hàng',
 'UC-A1': 'phân tích một đánh giá', 'UC-A3': 'phân loại đối tượng phản hồi',
 'MH-01': 'trang chủ', 'MH-02': 'chi tiết sản phẩm', 'MH-03': 'gợi ý theo khía cạnh', 'MH-04': 'phân tích tức thời', 'MH-05': 'đăng ký, đăng nhập',
 'MH-06': 'giỏ hàng', 'MH-07': 'đặt hàng', 'MH-08': 'thanh toán trực tuyến', 'MH-09': 'kết quả đặt hàng', 'MH-10': 'đơn hàng của tôi',
 'MH-11': 'viết đánh giá', 'MH-12': 'danh sách đơn', 'MH-13': 'chi tiết đơn', 'MH-14': 'gửi yêu cầu hỗ trợ', 'MH-15': 'tổng quan phản hồi',
 'MH-16': 'sản phẩm và tồn kho', 'MH-17': 'hồ sơ sản phẩm', 'MH-18': 'tra cứu đánh giá', 'MH-19': 'hàng đợi sàng lọc', 'MH-20': 'xử lý yêu cầu hỗ trợ',
 'MH-21': 'tài khoản và phân quyền', 'MH-22': 'mô hình phân tích', 'MH-23': 'phân tích lại và phê duyệt',
 'TC-11': 'điểm làm mịn của năm bộ số liệu Pin', 'TC-12': 'sản phẩm nhiều lượt khen xếp trên sản phẩm một lượt khen',
}
```

---

## 30. Đưa thay đổi của codebase vào báo cáo (30/11/2026, báo cáo v4.10.9)

Nguồn: `docs/context/THAY_DOI_CAN_DUA_VAO_BAO_CAO.md` do Claude Code ở codebase viết sau khi Duy chốt Q1 (a), Q2 (A), Q3a–c.

- **Lịch chạy batch:** bảng một dòng `batch_schedule` (id smallint PK DEFAULT 1 CHECK id = 1; enabled; interval_days > 0; run_time time DEFAULT '02:00', giờ VN; next_run_at bắt buộc khi bật; set_by → users; updated_at). Chu kỳ theo ngày thay cron vì MH-23 chỉ cần hai ô chọn. Loại (b) bảng cấu hình khóa-giá trị (không kiểm được kiểu), (c) biến môi trường (trái UC21). Phí giao hàng vẫn là hằng số cấu hình.
- **`aspect_priors.p_global_neg`** (cột cuối bảng, CHECK tổng với p_global ≤ 1): điểm chê đã làm mịn = (N_neg + C·P_global_neg)/(N_total + C), không dùng 1 − P_global vì còn trung tính. Hiệu năng: P_global_neg = 36,1% (khớp A50 ở Bảng 5.48).
- **Chỗ chạy batch (Q2 A):** tác vụ nền trong tiến trình FastAPI, 1 worker uvicorn, khóa advisory PostgreSQL (chỉ tiến trình giữ khóa chạy lịch; `pg_advisory_xact_lock` khi tạo lượt), mỗi 30 giây xét lịch; khởi động thì lượt running còn sót → failed; suy luận nhóm 16 bình luận, nhả CPU giữa nhóm (không dùng `torch.set_num_threads` vì áp cho cả tiến trình). Đo với mô hình giả: 8.812 đánh giá trong 54 giây, P95 /analyze 5,9 ms (không thay số 82,23/121,50 ms của PhoBERT; đo lại khi có mô hình thật).
- **Quy tắc lượt (3a, 3b):** đánh giá mới = đánh giá hiển thị chưa có kết quả trong lượt published/superseded của mô hình đang hoạt động; kết quả hiệu lực = lượt gần nhất chứa nó (lượt hiện tại + published/superseded cùng mô hình); thống kê mọi lượt tính trên kết quả hiệu lực của toàn bộ đánh giá hiển thị; lượt đầu sau seed là lượt new, công bố ngay. Đang running → 409 RUN_IN_PROGRESS (kể cả UC22), lượt theo lịch chờ. Còn pending_publish → lượt theo lịch bỏ qua (`batch.schedule_skipped` trong audit_logs), chạy ngay scope new → 409 PUBLISH_PENDING.
- **IQR riêng từng `data_group`** (Duy duyệt): gộp A + B làm hẹp IQR vì điểm Nhóm B dồn sát trung bình → với nhãn gốc, GENERAL gắn cờ chê 4 máy Nhóm A (A50s, A51, A70, Note 9S), BATTERY cờ chê A51, A71; xét riêng Nhóm A: chỉ A08 tốt bất thường ở Hiệu năng (khớp Bảng 5.48). Tứ phân vị nội suy tuyến tính; cần ≥ 2 sản phẩm đủ điều kiện.
- **Theo dõi (Bảng 5.55):** threshold luôn là ngưỡng trên; chỉ số hai phía bật cờ ngoài [2·nền − threshold, threshold]; cờ xét từng lượt, "2 lượt liên tiếp" đọc từ chuỗi ở MH-22; nền author_correction_rate = TB 4 lượt theo lịch đầu đủ mẫu; cỡ mẫu tối thiểu thêm mean_length 200 đánh giá, latency 100 lần gọi; nền oov 1,74% (từ vựng Train 9.145 từ), mean_length 36,7 âm tiết; PSI chờ `monitoring_baseline.json` của Khoa.
- **API:** GET/PUT /admin/runs/schedule, GET /admin/runs/{id} (tiến độ), mã lỗi PUBLISH_PENDING, NO_ACTIVE_MODEL, INVALID_TRANSITION (publish/reject), POST /admin/users có password + 422 ROLE_NOT_ALLOWED; /analyze trả Server-Timing; ngưỡng đảo cực `DIFF_FLIP_THRESHOLD` 3%; "đảo cực" = ít nhất một khía cạnh có ở cả hai lượt mà cực khác.
- **UC19:** quản trị viên đặt mật khẩu ban đầu (không có dịch vụ email). Không thêm cờ bắt đổi mật khẩu lần đầu ở GĐ1.
- **Test:** TC-62, TC-63 → 63 test case.
- **Báo cáo v4.10.9 (174 trang):** sửa DR-07, DR-09, 5.2.6, 5.3.1 + Hình 5.8 (TK02), 5.3.3 + Hình 5.12 (SD03; cũng sửa ghi chú ModelMonitor cũ còn "F1 trên phản hồi người viết"), 5.3.5 (23 thực thể, 25 bảng, Bảng 5.45, 5.46, 33/33, hai ý thiết kế, Hình 5.19–5.22), 5.3.6, Bảng 5.55, 5.56, Phụ lục C, UC19, UC21, UC23, MH-21, MH-23, Bảng 5.62, kết luận Chương 5. Kiểm 33/33 trên PostgreSQL 16 bằng `schema_spec.py` trong Project (DACN_05).

---

## 31. API danh mục và gợi ý (01/12/2026, báo cáo v4.10.10)

Từ mục 7 của `THAY_DOI_CAN_DUA_VAO_BAO_CAO.md` (codebase làm xong 6 endpoint UC01–UC04, test TC-01 → TC-16).
- **Khám phá:** mỗi vị trí thứ 5 (5, 10, 15…) dành cho sản phẩm có ít nhất một khía cạnh đã chọn dưới 8 lượt nhắc, xếp theo điểm tổng hợp; hết loại nào lấp bằng loại kia. `RECOMMEND_EXPLORE_EVERY` = 5 (20%). Báo cáo ghi rõ là giá trị khởi điểm, chưa có số đo làm căn cứ.
- **Câu giải thích:** tỉ lệ **thô** n_pos/n_total + số lượt nhắc (khớp biểu đồ UC02, TC-14); điểm làm mịn chỉ dùng xếp hạng.
- **Sản phẩm ngừng kinh doanh:** không có trong `GET /products`, `/recommendations`; trang chi tiết vẫn mở.
- **UC03:** nhãn từ lượt đã công bố, chỉ nhãn ≥ τ. Lọc theo cực mà không có khía cạnh, hoặc mã khía cạnh lạ: 422.
- `GET /aspects` đã có sẵn trong Bảng 5.56 (chỉ thêm "thứ tự hiển thị").
- Báo cáo sửa: UC01 bước 2, UC03 bước 2, UC04 bước 5, 6, 5.3.6 "Cân bằng khám phá và khai thác", Bảng 5.56, Hình 5.10 (SD01).

---

## 32. Ghi chú buổi báo cáo với cô (01/12/2026, báo cáo v4.10.11)

Cô góp ý 5 ý: (1) data augmentation, (2) đối sánh giải pháp cho mất cân bằng (vd weighted loss), (3) thêm accuracy, precision, recall bên cạnh F1, (4) trình bày cách phát triển kiểu Agile, (5) Lighthouse.
- **Duy chốt:** bỏ Agile (không viết điều nhóm không làm thật). Lighthouse **chỉ là phép đánh giá ở 7.1, không thành NF-08** (giữ nguyên lập luận 5.2.1 "không có NFR thời gian tải").
- **2.2.4:** thêm lấy mẫu lại và tăng cường dữ liệu ([72] EDA Wei & Zou 2019, [73] dịch ngược Sennrich 2016); rủi ro lệch nhãn khi xóa/thay từ khía cạnh; chỉ áp dụng Train.
- **TN-8** (Bảng 5.51): GP-2, 6 cách (không xử lý; trọng số nguyên bản/chặn trần/căn bậc hai; focal; lấy mẫu lại hoặc tăng cường) trên Dev, hạt giống 42. TN-2 bỏ "ba dạng trọng số lớp" (chuyển sang TN-8). Bảng 5.50 ghi "các cách khác so sánh ở TN-8"; 6.1 [CẦN BỔ SUNG] thêm kết quả TN-8.
- **Bảng 5.52:** thêm precision và recall (macro 10 khía cạnh / 30 cặp) và accuracy theo khía cạnh + tỉ lệ bình luận đúng hoàn toàn; ghi rõ accuracy chỉ tham khảo (98,8% bình luận không nhắc Lưu trữ). 7.3.1 có [CẦN BỔ SUNG] cho số liệu, Duy (Claude) tự tính từ file dự đoán.
- **7.1:** đoạn "Đo bằng Lighthouse" ([70] trọng số Performance: FCP 10, SI 10, LCP 25, TBT 30, CLS 25; ≥ 90 là tốt; [71] Core Web Vitals LCP ≤ 2,5 s, CLS ≤ 0,1); trang MH-01, 02, 03, 04, 06; điện thoại + máy tính; 3 lần lấy trung vị; bỏ SEO.
- Tài liệu tham khảo [70]–[73]. Báo cáo 176 trang.
- File yêu cầu: `Yeu_cau_bo_sung_01-12.md` (Khoa: K1 TN-8, K2 file dự đoán; Huy: H1 Lighthouse + kích thước gói).


## 33. Đồng bộ Frontend → báo cáo (02/12/2026, báo cáo v4.10.12)

Nguồn: `GUI_BACKEND-2-11.md` (Huy, đối chiếu v4.10.9). Claude rà với repo `Aspectra-ui` a023a82 và `Aspectra-core` 29676c8; Duy chốt.

- **Q7 theme Sao vàng:** chấp nhận. 5.3.8 "Ngôn ngữ thiết kế" và Bảng D.1 viết lại theo `src/styles/index.css` (xanh lam #2B569B, vàng sao #FFDB78 chỉ làm nền, chữ #1B3565, giá #D92D20, khu quản trị #264B88 vạch vàng, Be Vietnam Pro 14 px / tiêu đề 20–26 px, bo 8/12 px, nút 40 px, chạm 44 px, khung 1.200 px, lưới 5 cột).
- **Q8:** So sánh (MH-27), Sản phẩm đã lưu (MH-26, localStorage) có giao diện, nghiệm thu GĐ2, không tính vào chức năng GĐ1; hàng đợi 3 trạng thái (BE-27) GĐ2, ẩn ở bản GĐ1. Thêm MH-24 Liên hệ, MH-25 Điều khoản (GĐ1). Sitemap Hình 5.9 thêm Liên hệ, Đã lưu (nét đứt).
- **BE-26 `/contact`:** không làm GĐ1 (không có yêu cầu chức năng; tránh lưu dữ liệu cá nhân mới).
- **Lược đồ:** `products.sku varchar(40) NOT NULL UNIQUE`, `description`, `images jsonb` (CHECK mảng), giữ `image_url` làm ảnh đại diện; `model_versions.metrics jsonb` (CHECK object), `created_at`, `UNIQUE (status) WHERE status='candidate'`; `payment_status` + `refunded`, `payments.refunded_at/refunded_by/refund_note`, CHECK đồng nhất, chỉ mục một phần gồm `refunded`. Kiểm tra PG16: 38/38 (thêm 5). Bảng 5.45, 5.46, 5.44 cập nhật.
- **API:** Bảng 5.56 cập nhật trường (ProductCard, chi tiết, reviews size 10 + source, cart brand, `POST /orders items`, me/orders, admin/orders sort/counts) + `PATCH /admin/orders/{id}/payment`; đoạn "Phân trang và sắp xếp". C.1: sửa lệch cột UC19/UC21/UC23 (lỗi của bản v4.10.9), thêm `/admin/audit-logs`, `/reviews/{id}/order` (không trả thông tin nhận hàng), `/admin/models/{id}/restore`; dashboard `period`, n_pos/n_neg/n_neu, summary, trung vị. **Bảng C.2** 28 mã lỗi.
- **Use case:** UC25 luồng 1a Mua ngay, phí giao 30.000 đ hằng số; UC28 bước 1 sắp/đếm, luồng 3b đánh dấu đã hoàn tiền; QT-06 (Bảng 5.17, Hình A.3) thêm nhánh hoàn tiền; UC03 trích 1 khen 1 chê; UC04 + 5.3.6: hòa điểm → nhiều lượt nhắc trước, "Được xếp cao vì" chỉ ≤3 đầu và ≤ nửa danh sách, còn lại "Xếp hạng như vậy vì"; UC12 lọc 7/30/90/all, bỏ hàng rào IQR khỏi GĐ1; UC16 mở đơn chỉ đọc; UC19 bước 5 xem nhật ký + danh sách thao tác (DR-09 trỏ UC19); UC20 tối đa một ứng viên, luồng 3a.
- **Khác:** 1.3 ngoài phạm vi đổi/quên mật khẩu (Bảng 8.2 tuần 3–4); 4.1.4 dữ liệu trên trình duyệt, thông tin liên hệ mô phỏng, nguồn ảnh Nhóm A; Bảng 8.1 sửa dòng hoàn tiền, thêm nhiều ngành hàng, đồng bộ Đã lưu, mâu thuẫn `feedback_target` một giá trị; 5.3.8 nguyên tắc màu tỉ lệ khen (≥70% xanh, chê > khen cam), truy vết khía cạnh, "Lối tắt cố định"; TC-64, TC-65 (Bảng 5.61), TC-66 (Bảng 5.59).
- Huy ghi Q4, Q5 "đã xong" nhưng main a023a82 vẫn còn "Thanh toán trực tuyến (giả lập)", chân trang giả lập, PSI 0,2, `RETRAIN_LABEL_TARGET = 400`.


## 34. Bản sửa báo cáo của Huy ngày 09/12 (báo cáo v4.10.13)

- File Huy gửi (`Báo_cáo_đồ_án_chuyên_ngành_-_cập_nhật_09-12.docx`, 190 trang, Word, sửa bởi Huy) dựng trên **v4.10.3**: khớp 1.562 khối văn bản với v4.10.3, chỉ 1.373 với v4.10.12. Thiếu toàn bộ phần từ v4.10.4: lược đồ đánh giá TN-1..8, theo dõi mô hình, Bảng 3.1 chiến lược tìm kiếm, QT-02/03/05 bản mới, Hình 5.24–5.25 trạng thái, rà soát Nhóm A (298), C, NF-03 150 ms, batch_schedule, Lighthouse, Bảng C.2... Huy cũng sửa thẳng file báo cáo (trái quy trình chỉ Duy sửa). Bảng F.1 của Huy ghi "phần sửa được tô xanh lá".
- **Đã chép sang v4.10.13:** xem DACN_01 ghi chú 09/12. MH-24..27 đổi theo số của Huy (So sánh, Đã lưu, Liên hệ, Điều khoản); Đã lưu tính GĐ1 (chỉ là tiện ích giao diện, không thuộc 27 chức năng, không cần Backend) - đảo lại phần "Đã lưu nghiệm thu GĐ2" của 02/12; sitemap vẽ Đã lưu nét liền.
- **Không lấy:** bìa (BK logo, "GIỚI THIỆU ĐỒ ÁN CHUYÊN NGÀNH", mất tên đề tài, tên sản phẩm, ngày); "Theo góp ý của giảng viên..." (trái quy ước); form Liên hệ/POST /contact + đoạn dữ liệu cá nhân ở 4.1.4 (quyết định 02/12 BE-26 không làm GĐ1); 3 ảnh Phụ lục D (D.1 MH-02, D.2 MH-03, D.3 MH-15) vì dữ liệu mẫu dùng tên máy thật cho Nhóm B (M31, Mi 9T, Oppo A5 2020, Reno3, iPhone 11/XR/8 Plus...), hãng Oppo, iPhone 7 Plus giá 6.990.000 (đúng 22.290.000) và thông số 6,5" AMOLED/6 GB/4000 mAh, A71 8.490.000 (đúng 10.490.000).
- Đề xuất của Huy rút Phụ lục D còn 3 ảnh: chờ Duy. Báo cáo giữ 23 khung, [CẦN BỔ SUNG] chụp sau khi dữ liệu mẫu dùng đúng danh mục 5.2.6.
- Repo kiểm 09/12: main a023a82 (02/12), nhánh theme-sao-vang e5642dd (01/12): còn "(giả lập)" ở MH-08 và chân trang, PSI 0,2, RETRAIN_LABEL_TARGET = 400, catalog tên thật, form /contact; mật khẩu tối thiểu 8 ký tự khớp Backend.


## 35. Từ v4.10.14 đến v4.10.17 (09/12 - 14/12/2026)

- **Duy chốt 09/12:** Phụ lục D chỉ 3 ảnh (D.1 MH-02, D.2 MH-03, D.3 MH-15); không làm form Liên hệ; bìa và các phần không phải nội dung nhóm tự lo, Claude không sửa.
- **v4.10.15 - hai thí nghiệm và Phụ lục G.** 7.3.2 (VĐ-1, nhãn gốc UIT-ViSFD): 24,5% bình luận vừa khen vừa chê, 46,5% ở bình luận 4 sao; 32,5% bình luận 4-5 sao có chê, 16,5% bình luận 1-2 sao có khen; hệ số bất định U: Đánh giá chung 0,51, Pin 0,22 (Bảng 7.4, 7.5, Hình 7.1). 7.3.4 (VĐ-4, 7 máy Nhóm A đủ dữ liệu): Kendall τ giữa xếp hạng theo khía cạnh và theo số sao từ 0,14 (Tính năng) đến 0,62 (Bảng 7.7). Đánh số lại Bảng 7.4 → 7.6, 7.5 → 7.8, Hình 7.1 → 7.2. Phụ lục G: Bảng G.1 (hai repo, mã commit), G.2 (16 dòng nội dung → tệp). Mã: `thi_nghiem_7.3.2_7.3.4.zip` → `docs/research/thi_nghiem/` của Aspectra-core; chạy lại ra đúng số.
- **v4.10.16 - 17 điểm rà soát của nhóm.** 1.1.2, 1.5 gạch đầu dòng; 1.1.4 dựa vào [4] và 7.3.2; 1.3 bỏ "Ngoài phạm vi" (chuyển sang Bảng 8.1); 1.4.2 viết theo kết quả; 2.1.2 thêm công thức (2.1)-(2.4) (P, R, F1; F1 khía cạnh; macro F1 cảm xúc 30 cặp; F1 có điều kiện), softmax và nhiệt độ thành (2.5), (2.6), mọi công thức trong bảng 2 cột không viền; tiêu đề 111 bảng lên trên bảng, tiêu đề hình ở dưới; 4.2.2 chỉ còn câu hỏi; bỏ Thách thức 4, 4.4 sửa theo; **không ghi giai đoạn trong mọi bảng** (bỏ cột GĐ ở Bảng 4.6, 5.20, 5.57 và nhãn "(Giai đoạn 2)" trong ô, tiêu đề bảng; văn bản ngoài bảng vẫn dùng Giai đoạn 1/2 để phân định phạm vi); Chương 8: 8.1 đoạn "Phạm vi yêu cầu" (27 chức năng, 19 đã hiện thực), 8.2 đoạn tám chức năng chuyển sang GĐ2, Bảng 8.2 thêm cột "Kết quả dự kiến"; Phụ lục A, D thêm câu dẫn trước hình. Chờ: phân tích lỗi theo nhóm (Khoa), nguồn Hình 3.1/3.2 (Huy).
- **v4.10.17 - tài liệu tham khảo.** Kiểm từng mục trên mạng 14/12/2026; thêm tác giả, nơi đăng, tập, số, trang, DOI; nguồn web ghi ngày truy cập; bỏ dấu (*). Sửa [21] (tác giả đúng: K. Q. Tran, Q. P.-M. Huynh, O. T.-H. Le, K. V. Nguyen, N. L.-T. Nguyen); [1], [2], [38] sang bản đã đăng (TKDE 2023; IJCNLP-AACL 2023, tên "A review of datasets for aspect-based sentiment analysis"; Int. J. Asian Language Processing 2024); [20] thay bằng bài BigSeller Blog 19/03/2025 về Shopee; [35] là báo cáo Category Management Report (1995). Chưa xác nhận đủ: [37] (không ghi tập/số), [6] (giữ "et al.").
- Việc còn mở: `claude/DACN_08_VIEC_CON_LAI.md`.

## 36. Mốc tính khoảng thời gian của bảng điều khiển (18/12/2026)

- **Bối cảnh:** UC12 lọc "7, 30, 90 ngày gần nhất theo ngày đăng". Bình luận UIT-ViSFD có ngày đăng 12/2016 – 08/2020, nên tính lùi từ hôm nay thì ba khoảng ngắn luôn rỗng trên dữ liệu mẫu.
- **Phương án đã xét:** (A) giữ tính từ hôm nay — đúng câu chữ nhưng bộ lọc vô dụng khi trình diễn; (B) tính lùi từ ngày đăng mới nhất trong dữ liệu; (C) dời ngày đăng UIT-ViSFD khi nạp — sai lệch ngày gốc hiển thị cho người mua.
- **Chốt: B.** Mốc = ngày đăng mới nhất của các đánh giá được tính, không quá hôm nay; API trả `as_of`, giao diện ghi "tính đến dd/mm/yyyy". Khi đã có đánh giá người mua viết, mốc là hôm nay, đúng nghĩa ban đầu.
- **Báo cáo cần sửa:** UC12 bước 3 ("… tính đến ngày đăng mới nhất"), Bảng C.1 `GET /dashboard/aspects` thêm `as_of`.
