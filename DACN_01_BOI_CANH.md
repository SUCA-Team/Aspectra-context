# ĐACN HK261 — BỐI CẢNH DỰ ÁN

> File này là context chính cho Claude Project. Đọc file này trước. Khi cần biết **vì sao** một hướng bị loại, đọc `DACN_02_QUYET_DINH.md`; các quyết định và số đo từ 20/10/2026 trở đi ở `claude/DACN_03_QUYET_DINH_THAM_SO.md` (quyết định 13/11/2026 ở mục 20). Toàn văn báo cáo hiện tại ở `claude/DACN_04_BAO_CAO_v4.8.md`. **Bắt đầu codebase: đọc `claude/DACN_07_CODEBASE_DAU_VAO.md`.**
>
> **Cập nhật 14/12/2026:** **`Bao_cao_DACN_GD1_v4.10.17.docx`** (193 trang, 20 chỗ [CẦN BỔ SUNG]). v4.10.14: Phụ lục D còn 3 ảnh (MH-02, MH-03, MH-15); không làm form Liên hệ; bìa và phần không phải nội dung nhóm tự lo. v4.10.15: thí nghiệm 7.3.2, 7.3.4, Phụ lục G. v4.10.16: xử lý 17 điểm rà soát của nhóm (tiêu đề bảng lên trên, công thức (2.1)-(2.6) trong bảng 2 cột, **không ghi giai đoạn trong mọi bảng**, bỏ Thách thức 4, 1.3 chỉ còn trong phạm vi, Bảng 8.2 thêm cột Kết quả dự kiến). v4.10.17: tài liệu tham khảo đủ IEEE, kiểm từng mục trên mạng. Việc còn mở: `claude/DACN_08_VIEC_CON_LAI.md`.
>
> **Cập nhật 09/12/2026:** **`Bao_cao_DACN_GD1_v4.10.13.docx`** (185 trang). Huy gửi `Báo_cáo_đồ_án_chuyên_ngành_-_cập_nhật_09-12.docx` (190 trang) **sửa trên bản v4.10.3 (16/11)** nên mất toàn bộ v4.10.4–v4.10.12; không dùng file đó làm gốc, chỉ chép phần mới của Huy sang v4.10.12: QT-01 bước 5 Mua ngay; UC02 2a Lưu/2b So sánh; UC25 1b **Đặt lại đơn hàng** (dùng `items` của POST /orders); UC27 Thanh toán ngay, tình trạng hoàn tiền; UC28 sắp xếp/số dòng; UC17 ba trạng thái, giữ tối đa 1 tiếng; UC19 mật khẩu ≥ 8 ký tự; **Bảng B.15 UC05** (GĐ2, giao diện đã dựng); 4.1.4; 5.3.8 (27 màn hình, ứng dụng web chạy dữ liệu mẫu, chưa nối Backend; 2 nguyên tắc mới); Bảng 5.57 theo **số của Huy: MH-24 So sánh (GĐ2), MH-25 Đã lưu (GĐ1), MH-26 Liên hệ (GĐ1, chỉ thông tin), MH-27 Điều khoản**; D.1; Bảng 8.1; F.1. **Không lấy:** bìa mới (mất tên đề tài, tên sản phẩm), câu "theo góp ý của giảng viên", form Liên hệ + `POST /contact` (giữ quyết định 02/12), ảnh Phụ lục D (dùng tên máy thật cho Nhóm B, có Oppo, giá iPhone 7 Plus 6.990.000, thông số sai), chữ xanh lá đánh dấu sửa trong Hình 5.9. Repo `Aspectra-ui` main vẫn a023a82 (02/12): Q4, Q5, danh mục chưa sửa. Chờ Duy: Phụ lục D 3 ảnh hay 23 ảnh; form Liên hệ; bìa. DACN_03 mục 34.
>
> **Cập nhật 02/12/2026:** **`Bao_cao_DACN_GD1_v4.10.12.docx`** (182 trang), theo file `GUI_BACKEND-2-11.md` của Huy, Duy chốt: theme **Sao vàng** (Be Vietnam Pro, D.1 viết lại); So sánh, Đã lưu, hàng đợi 3 trạng thái **giữ giao diện, nghiệm thu GĐ2**, không tính vào 19/27; **BE-26 `/contact` không làm GĐ1**. Thêm Mua ngay (`items`), `refunded` + `PATCH /admin/orders/{id}/payment`, `/reviews/{id}/order`, `/admin/audit-logs`, `/admin/models/{id}/restore`, Bảng C.2 mã lỗi, quy ước phân trang/sắp xếp; lược đồ: `products.sku/description/images`, `model_versions.created_at/metrics` + tối đa một ứng viên, `payments.refunded_*` (38/38 vi phạm bị chặn); MH-24..27; TC-64..66 (66 test case); sửa lệch cột C.1. Huy còn nợ Q4 (nhãn "giả lập" ở MH-08, chân trang) và Q5 (PSI 0,2, mốc 400) trên main. Ghi chú BE: `Ghi_chu_Backend_02-12.md`. DACN_03 mục 33.
>
> **Cập nhật 01/12/2026 (khuya), rà repo:** `Aspectra-ui` (Huy) làm theo "bản in 22:30 ngày 24/11" (BS-01..51 trong `docs/report/can-bo-sung-bao-cao.md`), lệch báo cáo v4.10.x: refunded, restore, `/reviews/{id}/order`, `/contact`, 400 nhãn, nhãn giả lập MH-08, theme Sao vàng, 23 máy thật thay Nhóm B hư cấu. `Aspectra-core` (Duy): lược đồ khớp 100% báo cáo, 140/140 test đạt; thiếu UC10, UC28, UC12, UC15, UC16, UC20/22; lỗi `--proxy-headers` làm khách dùng chung giới hạn /analyze; compose chưa có frontend; `gen_erd.py`, `gen_concept.py` cũ. **Quy trình đã chốt:** báo cáo là đặc tả chung do Duy quản; Duy đã push context để Huy cập nhật; Huy sửa repo rồi gửi markdown báo cáo thay đổi → Claude rà, Duy chốt → cập nhật báo cáo → BE đồng bộ phần tranh chấp. BE làm song song các phần không tranh chấp.
>
> **Cập nhật 01/12/2026 (tối):** **`Bao_cao_DACN_GD1_v4.10.11.docx`** (176 trang). v4.10.10: API danh mục, gợi ý (DACN_03 mục 31). v4.10.11: xử lý ghi chú buổi họp cô: 2.2.4 thêm lấy mẫu lại, tăng cường dữ liệu; **TN-8** đối sánh 6 cách xử lý mất cân bằng; Bảng 5.52 thêm precision, recall, accuracy; 7.1 đo **Lighthouse** (chỉ đánh giá, không thành NF); **bỏ phần Agile** (Duy chốt). Chờ Khoa (TN-8, file dự đoán) và Huy (Lighthouse) theo `Yeu_cau_bo_sung_01-12.md`. DACN_03 mục 32.
>
> **Cập nhật 30/11/2026:** **`Bao_cao_DACN_GD1_v4.10.9.docx`** (174 trang): đưa thay đổi từ codebase vào báo cáo: bảng `batch_schedule`, cột `p_global_neg` (25 bảng, 33/33 vi phạm bị chặn), batch là tác vụ nền trong FastAPI, quy tắc đánh giá mới / PUBLISH_PENDING, **IQR tính riêng Nhóm A và Nhóm B**, endpoint lịch chạy, UC19 mật khẩu ban đầu, TC-62, TC-63 (63 test case). Chi tiết `DACN_03` mục 30.
>
> **Cập nhật 29/11/2026 (khuya):** **`Bao_cao_DACN_GD1_v4.10.8.docx`** (170 trang). NF-03 siết còn P95 < 150 ms (ngưỡng cờ latency_p95_ms đổi theo). Kèm tên đầy đủ cho mã (GP, NF, VĐ, DR, TN, TH, QT, UC, MH, C/A/B/S, TC-11/12) ở lần đầu xuất hiện trong mỗi mục; bảng, chú thích và dãy dài hơn 3 mã giữ mã trần. Chi tiết `DACN_03` mục 29.
>
> **Cập nhật 29/11/2026 (tối):** **`Bao_cao_DACN_GD1_v4.10.7.docx`** (169 trang). Rà soát 328 bình luận Nhóm A → giữ 298; đo lại C vẫn chọn 8; cập nhật Bảng 4.9, 4.10, 5.48, 5.49, 7.4, Hình 5.26, 7.1, mục 5.2.6 (loại 2.310, Nhóm B 8.514). Giá Nhóm A đã điền. Gửi Huy `Gui_Huy_doi_ten_san_pham_29-11.md`. Dữ liệu: `nhom_B_danh_muc.zip`, `ra_soat_nhom_A.zip`. Chi tiết `DACN_03` mục 27, 28.
>
> **Cập nhật 25/11/2026 (lần 2):** bản mới nhất là **`Bao_cao_DACN_GD1_v4.10.5.docx`** (168 trang). Duy gửi một bản Google Docs cũ của nhóm (tách từ khoảng v4.6, có sửa riêng). Chỉ lấy phần còn giá trị: bìa có tên/MSSV, Bảng 3.1 chiến lược tìm kiếm, chi tiết QT-02/03/05, điều kiện tái huấn luyện QT-04, hai lược đồ trạng thái. **Duy là người duy nhất sửa file báo cáo; thành viên khác gửi markdown và tệp cần thiết.** Chi tiết `DACN_03` mục 26.
>
> **Cập nhật 25/11/2026:** bản mới nhất là **`Bao_cao_DACN_GD1_v4.10.4.docx`** (163 trang): xử lý góp ý giảng viên về **lược đồ đánh giá mô hình** (ma trận thí nghiệm TN-1..6, bộ thước đo, kiểm thử theo tình huống CheckList TH-01..11, mẫu nhật ký; Bảng 5.51–5.54) và **theo dõi mô hình khi vận hành** (7 chỉ số, ngưỡng khởi điểm, bảng mới `run_metrics`, lớp ModelMonitor; Bảng 5.55). Bảng 5.51–5.57 cũ → **5.56–5.62**. CSDL 24 bảng, 29/29 thao tác vi phạm bị chặn; 61 test case. Không dùng BamiBERT (cô đã chốt đủ phạm vi). Chi tiết `DACN_03` mục 25.
>
> **Cập nhật 16/11/2026:** bản mới nhất là **`Bao_cao_DACN_GD1_v4.10.3.docx`** (157 trang): gộp bản Duy sửa (khảo sát chương 3, Hình 3.1, 3.2, 4.1, 4.2, A.1), **bỏ tác nhân Bộ lập lịch**, Hình 5.12 thêm pha dữ liệu đầu vào. Phụ lục G tạm bỏ (8 chỗ còn trỏ tới). Góp ý giảng viên chưa xử lý: `DACN_03` mục 24.
>
> **Cập nhật 15/11/2026 (chiều):** đưa kết quả AI (GP-1, GP-2, ViSoBERT) vào báo cáo → **`Bao_cao_DACN_GD1_v4.10.2.docx`** (156 trang). NF-01 đo bằng macro F1 cảm xúc 30 cặp → GP-2 66,40%, **chưa đạt 70%**; τ = 0,80. Chi tiết `DACN_03` mục 23.
>
> **Cập nhật 15/11/2026:** chốt quy tắc gán Nhóm B (`DACN_03` mục 22), đã đưa vào báo cáo mục 5.2.6 → **`Bao_cao_DACN_GD1_v4.10.1.docx`** (152 trang). Codebase đã dựng bằng Claude Code trong VS Code (repo khởi tạo từ `aspectra_khoi_tao.zip`, context ở `docs/context/`).
>
> **Cập nhật 14/11/2026 (lần 2):** đã dựng **`Bao_cao_DACN_GD1_v4.10.docx`** (151 trang) từ v4.8.4 + nội dung v4.10, bằng cách vá thẳng .docx bằng python-docx (bộ dựng cũ không còn). Đã: sửa TC-59; CSDL lên 23 bảng, 27/27 thao tác vi phạm bị chặn; vẽ lại mọi hình đã cũ; Bảng 5.9 thêm bước người viết xác nhận khía cạnh (QT-02 nay 10 bước). `DACN_04` là bản chữ của docx này; `DACN_05` sinh lại từ mã nguồn hiện hành.
>
> **Cập nhật 14/11/2026:** đối chiếu v4.10 với v4.8.4: sửa TC-59 (tham chiếu nhầm TC-66 → TC-58); bổ sung các hình còn phải vẽ lại (Hình 5.12, 5.13, 5.14, sơ đồ QT-02); ghi các phần của `schema_spec.py` còn thiếu; đổi quy ước về việc nhắc "Giai đoạn 1/2"; thêm `DACN_03` mục 20.
>
> **Cập nhật 13/11/2026 (lần 2):** báo cáo trong Project lên **v4.10** (vẫn tên file cũ), dựng trên v4.8.4: gộp phần giao diện (Bảng D.1, Hình D.1–D.23); đưa một phần chức năng quản trị lên GĐ1 (**chốt lại 13/11 tối: GĐ1 = 19/27 chức năng**; C5, C7, A3, B3, B4, B5, S3, S4 ở GĐ2); đánh giá sau mua thêm bước người viết xác nhận khía cạnh (phương án A+B); thiết kế giao diện lên **23 màn hình**. Các thay đổi cần chép sang .docx; chỗ ghi *[CẦN CẬP NHẬT HÌNH]* là hình phải vẽ lại.
>
> **Cập nhật 13/11/2026:** báo cáo hiện tại là **v4.8.4** (file `claude/DACN_04_BAO_CAO_v4.8.md` giữ tên cũ nhưng nội dung là v4.8.4); thêm trạng thái phần AI (ViSoBERT), thiết kế CSDL mới, đối sánh frontend; cập nhật việc cần làm.
>
> **Cập nhật 03/11/2026:** chỉnh cho khớp báo cáo v4.8 (chu trình mua bán, VnCoreNLP, C = 8, thuật ngữ "batch"); bỏ mọi chỗ nhắc tới công cụ dùng để thiết kế giao diện — báo cáo và tài liệu chỉ trình bày bản thân giao diện.

---

## 1. Thông tin hành chính

| | |
|---|---|
| **Môn học** | Đồ án chuyên ngành (ĐACN), HK261 |
| **Trường** | ĐH Bách Khoa – ĐHQG TP.HCM (HCMUT) |
| **Khoa** | Khoa học & Kỹ thuật Máy tính (CSE), ngành Khoa học Máy tính |
| **GVHD** | PGS.TS Võ Thị Ngọc Châu — Bộ môn Hệ thống Thông tin |
| **Nhóm** | 3 sinh viên |
| **Thời lượng** | GĐ1: 15 tuần · GĐ2: 15 tuần (môn học song song, ~6–8 giờ hiệu quả/người/tuần) |
| **Lĩnh vực đã chốt với cô** | Thương mại điện tử |

### Phân vai (cô yêu cầu rõ cơ cấu này)
- **Frontend — Đỗ Minh Huy** (MSSV 2352374)
- **Backend — Trần Văn Duy** (MSSV 2352197)
- **AI — Tô Nguyên Khoa** (MSSV 2352586)
- GVHD ghi trên bìa: **PGS.TS Võ Thị Ngọc Châu**

Cô nêu trong mail: *"có một số em/nhóm vẫn chưa đủ thành viên 3 bạn cho FE, BE, và AI"* → cô kỳ vọng **cân bằng FE/BE/AI, không lệch về AI**.

### Hồ sơ năng lực nhóm (chỉ là thông tin nền)
> ⚠️ **Không dùng năng lực hay kinh nghiệm của nhóm làm tiêu chí hoặc lý do trong báo cáo** (yêu cầu của Duy, xem `DACN_03` mục 13). Tiêu chí chọn công nghệ phải rút từ yêu cầu của dự án.

- **Mạnh:** full-stack web (React, TypeScript, FastAPI, PostgreSQL, Docker, Git, Linux/Arch), Python, C++
- **Yếu:** chưa có nền Machine Learning / NLP — tự học trong GĐ1
- **Kinh nghiệm liên quan:** tự hiện thực thuật toán FSRS từ spec (SUCA Nihongo); thực tập 2 tháng tại Mobius (Niigata, Nhật) làm webapp + app LINE; đồ án liên ngành làm app mobile với SV Cơ khí

---

## 2. Đề tài (trạng thái hiện tại)

**Tên đề tài (ĐÃ CHỐT với cô):**

> **Xây dựng hệ thống thương mại điện tử cho thiết bị điện tử với tính năng gợi ý sản phẩm theo khía cạnh**

**Tên sản phẩm:** **Aspectra** — ĐÃ CHỐT (03/11/2026); ghi trên trang bìa dưới tên đề tài. Các phương án cũ ReviewLens, AspectIQ, Insighty, VietSense đã bỏ.

**Người dùng:** **Người mua** là người dùng chính (tìm hiểu sản phẩm theo khía cạnh, nhận gợi ý, mua hàng, đánh giá sau khi nhận hàng, gửi yêu cầu hỗ trợ). Phía doanh nghiệp có Nhân viên bán hàng, Quản lý ngành hàng, Chuyên viên CSKH, Quản trị hệ thống — cả bốn vai trò có màn hình ở GĐ1; CSKH ở GĐ1 chỉ có tra cứu đánh giá (B2), hàng đợi sàng lọc và xử lý hỗ trợ ở GĐ2. Tổng **6 tác nhân chính** + Thành viên (trừu tượng) + Bộ lập lịch.

> ⚠️ Tên đề tài đưa lại 2 thứ vào phạm vi: (a) danh mục sản phẩm, (b) tính năng gợi ý. Cả hai từng bị loại vì dữ liệu không hỗ trợ. Xem mục 3 để biết cách giải quyết.

### Bối cảnh & vấn đề — "điểm mù của số sao"
Mỗi sản phẩm nhận hàng nghìn đánh giá, nhưng sàn chỉ hiển thị số sao trung bình. Hai máy cùng 4.0 sao có thể mang hai vấn đề trái ngược: máy A khen màn hình/cấu hình nhưng pin tụt nhanh; máy B pin bền nhưng camera tối và đóng gói tệ. Nhìn số sao không biết máy nào hợp với tiêu chí của mình.

*(Phần pitch mạnh nhất — dùng làm mở đầu mọi bài trình bày.)*

### Mục tiêu
Website bán lẻ thiết bị điện tử **có đủ chu trình mua bán** (chọn hàng → đặt hàng → thanh toán → nhận hàng → đánh giá), trong đó cảm xúc khách hàng theo **10 khía cạnh** được trích xuất tự động từ đánh giá và đưa vào trải nghiệm mua hàng dưới dạng **gợi ý có giải thích**: Hiệu năng, Pin, Camera, Màn hình, Giá cả, Thiết kế, Tính năng, Dịch vụ & Phụ kiện, Lưu trữ, Đánh giá chung.

### Ý nghĩa thực tiễn
- Người mua biết sản phẩm được khen/chê ở đúng tiêu chí mình quan tâm, không phải đọc hàng trăm đánh giá
- Doanh nghiệp biết khách hài lòng/chưa hài lòng ở điểm nào (bảng điều khiển ở GĐ1; cờ bất thường IQR ở GĐ2)
- Hướng tới dữ liệu tiếng Việt

### Đặc trưng loại hình sản phẩm (cô hỏi riêng ý này)
Điện thoại/điện tử là ngành hàng lý tưởng cho phân tích theo khía cạnh:
- Nhiều khía cạnh **tách bạch và độc lập** (pin, camera, màn hình, hiệu năng) — khen cái này chê cái kia trong cùng một review là chuyện thường
- Mặt hàng cân nhắc kỹ → review dài, chi tiết
- Ngược lại: thời trang chỉ xoay quanh size/màu/chất liệu; thực phẩm chỉ vị và giá → số sao gần như đủ

→ **Điện tử là nơi số sao thất bại rõ nhất**, đúng chỗ hệ thống có ý nghĩa.

---

## 3. Kiến trúc & phạm vi hệ thống

### Tỉ trọng chủ ý: ~30% AI / ~70% hệ thống web
Khớp kỳ vọng cân bằng FE/BE/AI của cô.

### Thành phần AI (làm đúng một việc, làm tử tế)
- **Bài toán:** Aspect Category Sentiment Analysis (ACSA)
- **Hai giải pháp (GĐ1):** GP-1 TF-IDF + hồi quy logistic (mốc so sánh); **GP-2 `vinai/phobert-base-v2`** (giải pháp chính). GP-3 (XLM-R) **đã bỏ** ở v4.7, chuyển sang hướng phát triển.
- **Lý do chọn PhoBERT-base-v2:** có mốc đối chiếu trên đúng UIT-ViSFD (74,44% và 78,76%); đầu ra phân loại cho xác suất từng khía cạnh để hiệu chuẩn và xếp hạng; ~nửa số tham số của XLM-R với F1 tương đương; bản v2 thêm 120GB web. Giấy phép AGPL-3.0 (dự phòng phobert-base, MIT). Chi tiết `DACN_03` mục 11.
- **Kiến trúc đầu ra:** một tầng tuyến tính giải quyết **đồng thời 10 bài toán 4 lớp** (0 không đề cập, 1 tích cực, 2 tiêu cực, 3 trung tính) **+ 1 bài toán nhị phân** cho nhãn Đánh giá khác (OTHERS)
- **Tiền xử lý:** NFC → chuẩn hóa kiểu đặt dấu về "khoẻ" → tách dấu câu dính chữ → teencode theo **từ điển 43 mục lập chỉ từ Train** → tách từ **VnCoreNLP (RDRSegmenter)** — đã chốt, có số đo so với PyVi, underthesea
- **max_seq_length = 160**; hiệu chuẩn nhiệt độ T; ngưỡng rà soát τ chọn trên Dev
- **Tốc độ suy luận:** **chưa đo**. Ngưỡng yêu cầu NF-03 (từ v4.10.8): **P95 dưới 150 ms** cho một đoạn văn bản trên CPU, tính cả tách từ; GP-2 đo được P95 121,5 ms (chưa gồm HTTP)
- Cấu hình huấn luyện khởi đầu ở báo cáo mục 5.3.6 (Bảng "Cấu hình huấn luyện khởi đầu"); bạn AI chốt trên Dev
- **Trạng thái thực tế (03/11/2026):** bạn AI mới chạy **ViSoBERT** với 41 sigmoid, chưa chạy GP-1/GP-2. Tính lại theo thước đo chuẩn: F1 khía cạnh 81,47%, **F1 cảm xúc 52,78%**, 46,4% bình luận có khía cạnh mâu thuẫn → **chưa đưa vào báo cáo**. Đã gửi góp ý (`Gop_y_phan_AI_ViSoBERT.md`): đổi sang softmax 4 lớp × 10 + sigmoid OTHERS, viết hàm đánh giá chuẩn, chạy GP-1 trước. ViSoBERT chỉ là giải pháp thử thêm (giấy phép nghiên cứu). Chi tiết `DACN_03` mục 18.

### Nguyên tắc kiến trúc: AI chạy offline theo batch
Phân tích toàn bộ đánh giá **theo batch** (thuật ngữ giữ nguyên tiếng Anh, không dùng "mẻ"/"lô"), lưu kết quả vào PostgreSQL gắn với từng **lượt chạy** (analysis_runs). Web chỉ truy vấn DB → không cần GPU trên server. Ngoại lệ: phân tích tức thời, và bước hiển thị kết quả cho người vừa viết đánh giá (đánh giá mới chỉ vào thống kê ở lượt batch kế tiếp). Lượt theo lịch (chỉ đánh giá mới, mô hình đang hoạt động) công bố ngay; lượt chạy lại toàn bộ sau khi đổi mô hình phải qua **hai điểm duyệt** của quản trị hệ thống (QT-04).

### Công thức điểm khía cạnh (đã chốt)
Làm mịn Bayes: Score = (C·P_global + n_pos) / (C + n_total), **C = 8** (đo trên 298 bình luận Nhóm A đã rà soát: kiểm định chéo 7,5, vùng phẳng 5,5–11; Bayes thực nghiệm 7). Chỉ hiện tỉ lệ khi **n ≥ 8 lượt nhắc**, dưới ngưỡng hiện "chưa đủ dữ liệu". Cờ bất thường: IQR hai tầng trên điểm chê đã làm mịn. Chi tiết `DACN_03` mục 9–10.

### Công nghệ đã chốt
React + TypeScript (frontend), FastAPI (backend), PostgreSQL 16, VnCoreNLP, Docker Compose. Đối sánh frontend có số đo kích thước gói: **Vue 33 KB, Angular 64 KB, React 79 KB** (gzip) — React chọn vì bảo trì (quy mô sử dụng, chu kỳ phiên bản), đánh đổi ghi rõ; Vue là phương án thay thế gần nhất. `DACN_03` mục 17.

### Cơ sở dữ liệu (thiết kế lại 04/11/2026, báo cáo mục 5.3.5)
Ký hiệu **chân quạ (crow's foot)**; 25 bảng (23 thực thể ở mức khái niệm; `run_metrics` thêm 25/11, `batch_schedule` thêm 30/11), dạng chuẩn ba; nguồn duy nhất `so_do_csdl/schema_spec.py` sinh `schema.sql` + sơ đồ (mã ở `DACN_05`). Đã tạo thật trên PostgreSQL 16, **33/33 thao tác vi phạm bị chặn** (30/11/2026). Điểm chính: `aspects` là bảng tra cứu; giỏ hàng là `cart_items(user_id, product_id)`; trạng thái thanh toán chỉ ở `payments`; `reviews` có khóa ngoại phức hợp (order_item_id, product_id); chỉ mục duy nhất một phần cho một thanh toán thành công/đơn, một mô hình active, một lượt published. **Backend dùng thẳng `schema.sql` làm migration đầu tiên.** `DACN_03` mục 19.

> ✅ **Đã khớp v4.10 (14/11/2026):** thêm `review_aspect_feedback`, `inventory_movements`; 4 kiểu liệt kê mới, `failed`, `answered`; cột GĐ2 `reviews.moderation_status`, `feedback_target` (cờ `G`, vẽ xám); `support_tickets` có khóa ngoại phức hợp (order_id, user_id) → `orders(id, user_id)`; `analysis_runs.full_rerun` (lượt theo lịch không qua chờ duyệt); `label_reviews` khóa ngoại tới `analysis_results` + `aspects` (không tới `aspect_sentiments`, vì người viết có thể thêm khía cạnh); **`audit_logs` chỉ thêm dòng bằng trigger** chặn UPDATE/DELETE/TRUNCATE (đã chọn trigger, ghi trong báo cáo). Lý do ở `DACN_03` mục 21.

### Danh mục sản phẩm: dữ liệu MÔ PHỎNG (quyết định bắt buộc)
UIT-ViSFD **không có chiều sản phẩm** (đã kiểm định, `DACN_02` mục 2). Cách làm:
- **Nhóm A — có dữ liệu thật:** 8 dòng máy nhận dạng được từ nội dung, 298 bình luận sau rà soát thủ công toàn bộ (bộ lọc tự động ra 328; A50 chỉ còn 2). Dùng cho thí nghiệm định lượng (C, xếp hạng).
- **Nhóm B — mô phỏng bổ sung:** **22 sản phẩm hư cấu của 6 hãng hư cấu** (Novaa, Kestra, Lumira, Vexo, Orbis, Tano), chỉ để trình diễn giao diện. Bình luận nhắc tên hãng/máy thật bị loại (2.250); 8.544 bình luận còn lại gán bằng băm SHA-256 theo `review_weight` 3 bậc (`DACN_03` mục 27).
- Ghi rõ **trong báo cáo, data card, khi trình diễn và ở trang Điều khoản sử dụng** của bản triển khai: danh mục là mô phỏng, thanh toán là giả lập. **Không** đặt ghi chú này trên các màn hình nghiệp vụ (quyết định 13/11/2026: giao diện phải trông như app thật; báo cáo mục 4.1.4, 5.3.8 đã sửa theo).

### Tính năng gợi ý theo khía cạnh (lõi của đề tài)
```
Người dùng chọn khía cạnh ưu tiên (VD: Pin, Camera), có thể giới hạn khoảng giá
  → điểm tổng hợp = trung bình các điểm đã làm mịn ở những khía cạnh được chọn
  → xếp hạng (dành một tỉ lệ vị trí cho sản phẩm chưa đủ dữ liệu)
  → giải thích: "được xếp cao vì 87% đánh giá khen pin trên 54 lượt nhắc"
```
**Content-based ranking, KHÔNG phải collaborative filtering.** Không cần user_id hay lịch sử người dùng.

### Chức năng — GĐ1 hiện thực 19 trên 27 yêu cầu chức năng (chốt 13/11/2026)
- **Tìm hiểu & gợi ý:** C1 duyệt/tìm/lọc · C2 chi tiết + biểu đồ 10 khía cạnh · C3 đánh giá theo khía cạnh · C4 gợi ý theo khía cạnh
- **Mua bán:** C8 giỏ hàng · C9 đặt hàng (trừ tồn kho trong một giao dịch) · C10 thanh toán **COD hoặc trực tuyến giả lập** · C11 đơn hàng của tôi (hủy khi chưa xác nhận) · B7 nhân viên xử lý đơn · C6 viết đánh giá **chỉ khi đơn đã giao**, kèm bước **xác nhận/sửa khía cạnh**
- **AI:** A1 phân tích một đánh giá · A2 phân tích tức thời
- **Quản lý ngành hàng:** B1 bảng điều khiển (ma trận điểm chê, chưa có cảnh báo) · B6 danh mục sản phẩm · B8 tồn kho thủ công
- **CSKH, Quản lý ngành hàng:** B2 tra cứu đánh giá
- **Quản trị hệ thống:** S2 tài khoản + theo dõi mô hình · S5 chạy lại batch, báo cáo khác biệt, hai điểm duyệt
- **Hệ thống:** S1 đăng ký, đăng nhập, phân quyền 5 vai trò
- **GĐ2:** C5 so sánh sản phẩm · S4 lưu tiêu chí có xin đồng ý · C7 gửi yêu cầu hỗ trợ · B5 xử lý yêu cầu hỗ trợ · A3 phân loại đối tượng phản hồi · B3 hàng đợi sàng lọc · B4 cờ IQR · S3 kết xuất báo cáo

Cộng: xác thực, phân quyền, responsive (NF-06), Docker Compose 3 container (NF-05), test tự động (**63 test case**, Bảng 5.62 nhóm quản trị), toàn vẹn đơn hàng (NF-07). Phụ lục B đặc tả 8 use case quản trị GĐ1 + 6 use case GĐ2 (ghi rõ ở tên bảng); Phụ lục C có điểm cuối cả hai giai đoạn, đánh dấu (GĐ2).

> ⚠️ GĐ1 tăng từ 13 lên 19 chức năng (thêm B1, B2, B6, B8, S2, S5). Nếu trễ, cắt trước: lịch sử tồn kho chi tiết (B8) → chỉ số vận hành ở MH-22.

> ✅ Đã kiểm khớp (14/11/2026): 19 chức năng "Có" ở Bảng 4.6; 22 use case GĐ1 (21 hướng tác nhân + UC-A1 = 14 ở mục 5.1.3 + 8 ở Phụ lục B); 59 test case TC-01 → TC-59, khớp lời văn. (25/11: thêm TC-60, TC-61 → 61.)

### Đánh giá theo khía cạnh của người mua — phương án A+B (chốt 13/11/2026)
- **Không** cho người mua chấm thẳng theo 10 khía cạnh thay cho văn bản, vì: (1) mô hình mất vai trò ở UC10; (2) nhãn tự khai khác bản chất nhãn suy ra từ văn bản UIT-ViSFD, trộn vào công thức làm mịn khó diễn giải; (3) mất câu chữ để truy vết.
- **A:** khi viết, hàng chip khía cạnh gợi ý nên nhắc tới gì (bấm để chèn "Pin: ").
- **B:** sau khi gửi, hiện các khía cạnh mô hình nhận ra; người viết chọn lại Khen/Trung tính/Chê, bỏ, hoặc thêm khía cạnh bỏ sót; không bắt buộc; lưu `review_aspect_feedback` tách khỏi nhãn mô hình; khía cạnh bị sửa khác mô hình được đánh dấu; ở GĐ1 chỉ lưu lại, sang GĐ2 mới vào hàng đợi CSKH (B3) xác nhận trước khi dùng làm dữ liệu tái huấn luyện. Số liệu công khai không đổi ngay.
- Báo cáo: C6, UC10 (bước 5b, 5c), 4.2.4, 5.3.3, 5.3.8 (đoạn "Vì sao người mua không chấm điểm thẳng…"), TC-48, TC-49.

### Thiết kế giao diện (23 màn hình, cập nhật 13/11/2026)
- **23 màn hình MH-01 → MH-23** theo Bảng 5.57 (trước v4.10.4 là 5.52; có cột GĐ): **20 màn GĐ1** gồm MH-01→13, MH-15 (bản không cảnh báo, kết xuất), MH-16, 17, 18, 21, 22, 23; **GĐ2:** MH-14 gửi hỗ trợ, MH-19 sàng lọc, MH-20 xử lý hỗ trợ, và artboard MH-15 đầy đủ (có cảnh báo IQR, kết xuất). Trên canvas, các màn GĐ2 gom ở hàng cuối "Giai đoạn 2".
- **Bản thiết kế:** https://claude.ai/artifact/9QAF5sLvvnZ1UPYfh2Xna3 (riêng tư, cần chia sẻ nếu gửi nhóm).
- **Trạng thái cần thiết kế riêng** không còn là dải ghi chú dưới màn hình; mỗi trạng thái là **biến thể của chính màn hình**, chuyển trong mục Tweaks ("Trạng thái màn hình") của từng artboard → ảnh nào chụp ra cũng là màn hình hoàn chỉnh.
- **Như app thật:** không ghi chú "mô phỏng/giả lập" trên giao diện. MH-08 trình bày như trang quét mã QR; nút **Xác nhận đã thanh toán / Hủy giao dịch** = hai nhánh thành công/thất bại của trang giả lập (báo cáo UC26, mục 5.3.1 đã sửa theo). Thanh toán thất bại → hủy đơn, hoàn tồn kho (đúng QT-01 bước 9).
- **Khu quản trị chung** cho 4 vai trò: sidebar tối #0F1E3D, chỉ hiện mục của vai trò đang đăng nhập, có số mục chờ xử lý.
- **Trong báo cáo và slide chỉ trình bày bản thân giao diện**; **không nhắc tới công cụ dùng để thiết kế**.
- **Ngôn ngữ thiết kế:** lấy từ dự án trước (SUCA Decor), tông xanh dương–trắng. #1D4ED8, chữ #0B2A6F, nền #F5F8FF; Raleway; khen #0F766E, chê #F97316 (chữ #9A3412), trung tính #CBD5E1; "chưa đủ dữ liệu" = viền nét đứt + nền sọc; cờ chê bất thường ▲, tốt bất thường ★. Tiêu đề trang tác vụ 36–40px, trang chủ 48–64px. Bảng D.1 trong báo cáo.
- **Số liệu trên giao diện là minh họa.** Cờ tốt bất thường iPhone 7 Plus theo Bảng 5.48; cảnh báo chê bất thường minh họa trên một sản phẩm Nhóm B (Oppo A9 2020 → **Vexo V20**; đã soạn tin cho Huy) vì Nhóm A không có máy nào bị cờ này. Chỉ số mô hình ở MH-22/23 (F1 0,86…) là **giả** → thay bằng số thật trước khi chụp ảnh nộp.
- **Còn thiếu:** ảnh sản phẩm thật (đang là khung giữ chỗ); khung điện thoại 390px; xuất ảnh chèn Hình D.1–D.23.

### Ngoài phạm vi (đã chốt, KHÔNG làm)
- ❌ Cá nhân hóa theo lịch sử / collaborative filtering *(không có user_id)*
- ❌ Đồ thị tri thức
- ❌ Tự thu thập dữ liệu mới
- ❌ **Cổng thanh toán thật**, hoàn tiền tự động, hóa đơn điện tử; kết nối đơn vị vận chuyển; nhiều kho; mã giảm giá; nhiều người bán; app mobile; SEO
- ❌ Theo dõi biến động theo thời gian của từng sản phẩm — lý do: **không có định danh sản phẩm** nên không dựng được chuỗi thời gian theo máy (89% bình luận có ngày cụ thể; lý do cũ "1.222 dòng ngày tương đối" là sai, xem `DACN_03` mục 10)

> ✅ **Trong phạm vi từ v4.7:** giỏ hàng, đặt hàng, tồn kho, COD + thanh toán trực tuyến **giả lập** (trang quét mã với nút Xác nhận đã thanh toán/Hủy giao dịch), xử lý đơn theo trạng thái, đánh giá sau khi nhận hàng. Chi tiết `DACN_03` mục 15.

---

## 4. Dữ liệu: UIT-ViSFD

**Nguồn:** Vietnamese Smartphone Feedback Dataset — Luc Phan Luong et al., 2021, ĐH CNTT (UIT) – ĐHQG-HCM. Công bố tại KSEM 2021 (Springer). Miễn phí cho nghiên cứu, **bắt buộc trích dẫn**.

| | Train | Dev | Test | Tổng |
|---|---:|---:|---:|---:|
| Comment | 7.786 | 1.112 | 2.224 | **11.122** |

**Trường:** `index`, `comment`, `n_star` (1–5), `date_time`, `label` (định dạng `{ASPECT#Polarity};`)

**Chất lượng:** không trùng lặp, **không rò rỉ giữa các split**, trung bình 3,27 nhãn khía cạnh/comment, không comment nào thiếu nhãn, 0 xung đột nhãn.

### Phân bố khía cạnh

| Aspect | Comment | % | Neg | Neu | Pos |
|---|---:|---:|---:|---:|---:|
| GENERAL | 6.936 | 62,4% | 1.370 | 407 | 5.159 |
| PERFORMANCE | 5.894 | 53,0% | 2.160 | 552 | 3.182 |
| BATTERY | 5.122 | 46,1% | 1.746 | 492 | 2.884 |
| FEATURES | 3.734 | 33,6% | 2.351 | 283 | 1.100 |
| CAMERA | 3.030 | 27,2% | 886 | 395 | 1.749 |
| PRICE | 2.882 | 25,9% | 431 | **1.608** | 843 |
| SER&ACC | 2.878 | 25,9% | 732 | 147 | 1.999 |
| OTHERS | 2.458 | 22,1% | — | — | — |
| DESIGN | 1.963 | 17,7% | 438 | 117 | 1.408 |
| SCREEN | 1.339 | 12,0% | 542 | 85 | 712 |
| STORAGE | **132** | **1,2%** | 29 | 15 | 88 |

### Ba đặc tính phải xử lý
1. **STORAGE cực hiếm** (132 comment → test ~26 mẫu). Xử lý: class-weighted loss khi huấn luyện **và báo cáo riêng**. *(Weighted loss xử lý mất cân bằng lúc train, KHÔNG sửa được chuyện test quá nhỏ.)* Trọng số lớp trung tính của Lưu trữ cực đoan (176,95) → thử chặn trần / căn bậc hai trên Dev.
2. **PRICE lệch về Neutral** (1.608/2.882) — quy ước gán nhãn, không phải tín hiệu thị trường.
3. **OTHERS không có phân cực** → bài toán nhị phân riêng.

### Tương quan n_star ↔ nhãn
1 sao → TB 2,25 nhãn Negative / 0,16 Positive; 5 sao → 0,25 / 2,82. Khớp nhưng **không trùng khớp** — phần lệch là cơ sở cho "điểm mù của số sao" (VĐ-1).

---

## 5. Kết quả đã công bố trên cùng dataset (mốc tham chiếu)

| Nguồn | Aspect F1 | Sentiment F1 |
|---|---:|---:|
| SA2SL 2021 (Bi-LSTM + fastText) | 84,48% | 63,06% |
| PhoBERT gốc (Thin & Nguyen 2023) | — | 74,44% |
| XLM-R (Thin & Nguyen 2023) | — | 74,18% |
| PhoBERT + tiền xử lý (Le et al.) | 86,03% | 78,76% |
| viT5-large, sinh văn bản (Thin & Nguyen 2023) | — | 81,10% |

Mục tiêu thực tế: **tái lập ~78,76%**; báo cáo trung thực nếu thấp hơn. Không viết "PhoBERT tốt hơn XLM-R trên ViSFD" (74,44 vs 74,18). Đóng góp của nhóm nằm ở **hệ thống**, không ở mô hình.

---

## 6. Yêu cầu của cô (theo thứ tự thời gian)

1. Chọn lĩnh vực → **TMĐT**, cô duyệt
2. *"Phát triển hệ thống TMĐT sao cho có các tính năng đổi mới cần dùng AI, có ý nghĩa thực tiễn và ý nghĩa khoa học"*
3. *"Tên đề tài nên được đặt với tên hệ thống sản phẩm sau này của nhóm luôn"* → **Aspectra**. Còn để mở: có cần đưa "Aspectra" vào chính tên đề tài không — hỏi lại cô.
4. Đặc trưng loại hình sản phẩm → đã trả lời (mục 2)
5. **Buổi khởi động 5/9** ✅
6. **Sau 5/9:** "quy tắc tam giác" (dưới)
7. **Họp tuần** với cô
8. **Giữa kỳ:** *"Expected work là phần design, chuẩn bị data và technologies"*; tiêu chí đối sánh công nghệ phải theo yêu cầu dự án
9. **Mail 02/11/2026:** cập nhật báo cáo đến thiết kế chi tiết (thiết kế AI/ML, sitemap, UI/UX, test case); chuẩn bị code base để cả nhóm cùng build; **yêu cầu dữ liệu đặt ngay sau yêu cầu phi chức năng** khi làm thiết kế CSDL → đã làm ở v4.8 (DR-01 → DR-09). **Code base: chưa làm (Duy bảo khoan).**

### ⭐ "Quy tắc tam giác" — yêu cầu xuyên suốt của cô
**Mọi lựa chọn phải chứng minh được vì sao chọn.** Diễn giải (cần xác nhận lại với cô): triangulation — một kết luận cần nhiều nguồn bằng chứng độc lập.

Ví dụ đã làm: bác bỏ gom sản phẩm bằng 3 loại bằng chứng (độ phủ 13,3%, audit tay precision 68%, kiểm định hoán vị); C = 8 bằng 2 phương pháp độc lập (kiểm định chéo 7,5, Bayes thực nghiệm 7, trên Nhóm A đã rà soát) + bootstrap.

**Mẫu trình bày:** *"chọn X, vì (1)..., (2)..., và đã loại Y vì..."* — lý do phải từ yêu cầu dự án và số đo, không từ kinh nghiệm nhóm.

### Đọc vị GVHD
- Chuyên môn: **khai phá dữ liệu**, CSDL nâng cao, hệ thống thông tin (giáo trình Data Mining theo Han & Kamber; phát hiện bất thường chuỗi thời gian, gom cụm dữ liệu không đầy đủ, self-training).
- **Không phải dân deep learning** → bán bằng **phương pháp luận chặt**: tiền xử lý kỹ, có đối chứng, đánh giá đúng chuẩn.
- **Tiền xử lý dữ liệu** sẽ bị soi kỹ nhất.
- Không đặt nặng AI; muốn cân bằng FE/BE/AI. Khi báo cáo, các lược đồ phải thể hiện đủ **chức năng mua bán cơ bản**.

---

## 7. Việc cần làm

| Ưu tiên | Việc |
|---|---|
| ✅ | Tên sản phẩm **Aspectra**. Còn: logo khớp tên mới |
| ✅ | Thiết kế giao diện **23 màn hình**, gộp phần giao diện vào báo cáo (v4.10: Bảng D.1, Hình D.1–D.23, mục 5.3.8). Còn: xuất ảnh chèn Hình D.1–D.23; ảnh sản phẩm; khung điện thoại 390px |
| ✅ | Phân định GĐ1/GĐ2 cho khu quản trị trong báo cáo (Bảng 4.6, 5.20, 5.57, 5.62, Phụ lục B, C, Bảng 8.2) |
| ✅ | Công thức xếp hạng, C = 8, IQR; chu trình mua bán; yêu cầu dữ liệu; thiết kế huấn luyện (báo cáo v4.8) |
| ✅ | Đối sánh frontend có số đo; thiết kế lại CSDL kiểu chân quạ + schema.sql đã kiểm chứng; giọng văn trung tính (v4.8.2 → v4.8.4) |
| ✅ | Sửa TC-59 (14/11/2026): "Như TC-66" → "Như TC-58" trong `DACN_04` — nhớ sửa cả trong .docx |
| ✅ | Dựng .docx v4.10 (14/11). Bộ dựng cũ (gen.js, .mu) **không còn**; script vá docx mới (patch.py, post.py, stage3/4) chỉ có trong phiên làm việc. Lần sửa sau làm thẳng trên .docx mới nhất (nếu Duy sửa tay thì lấy file của Duy) |
| ✅ | Vẽ lại các hình đã cũ (14/11): 5.1–5.5, 5.7, 5.9 (sitemap nay vẽ dọc bằng Graphviz), 5.12–5.14, 5.16–5.18 (thêm lớp khu quản trị), 5.19–5.22, A.4. Mã nguồn ở `DACN_05` |
| ✅ | Cập nhật `schema_spec.py`, chốt `audit_logs` chỉ thêm dòng bằng trigger (14/11) |
| ✅ | Gộp bản Google Docs cũ của nhóm (v4.10.5, 25/11) — từ nay chỉ Duy sửa báo cáo |
| 🟠 | Chưa lấy từ bản cũ: triển khai 4 container (tách container batch) — hỏi Duy nếu cần |
| ✅ | Góp ý cô về lược đồ đánh giá + theo dõi suy giảm mô hình (v4.10.4, 25/11). Bạn ML (Khoa) cần điền Bảng 7.5 (kiểm thử tình huống), chạy TN-3 (12 epoch) và TN-7 (đường cong học) |
| 🔴 | Codebase: thêm bảng `run_metrics` + enum `monitor_metric` vào migration; lớp ModelMonitor; `GET /admin/models/{id}/monitoring`; MH-22 vẽ biểu đồ chỉ số |
| 🔴 | Chèn ảnh màn hình vào Hình D.1–D.23 (khung chờ có sẵn trong docx) |
| 🔴 | Phần AI: bạn AI sửa theo góp ý (softmax, hàm đánh giá chuẩn), chạy **GP-1** rồi GP-2; chưa có số nào đưa được vào Chương 7. Khi có số → thay chỉ số giả ở MH-22, MH-23 |
| ✅ | Danh mục và quy tắc gán **Nhóm B** (29/11, v4.10.6) |
| ✅ | Giá/thông số Nhóm A; rà soát Nhóm A (AI rà nháp) và đo lại C (29/11, v4.10.7) |
| 🟠 | Một thành viên kiểm lại 30 bình luận Nhóm A bị loại (`nhom_A_ra_soat.csv`, keep = 0) - báo cáo ghi "nhóm rà soát/kiểm lại" |
| 🟠 | Phụ lục G (mã nguồn, dữ liệu đo) được nhắc ở nhiều mục nhưng chưa có trong báo cáo |
| 🟠 | Đã soạn tin cho Huy (`Gui_Huy_doi_ten_san_pham_29-11.md`): đổi Oppo A9 2020, Galaxy A31, bỏ hãng Oppo, đồng bộ giá; chờ Huy gửi ảnh màn hình |
| 🔴 | Code base chung — bắt đầu ở chat mới, đầu vào ở `DACN_07` |
| 🟠 | Bộ slide chính đã cũ: còn ghi 13/27 chức năng, 30 UC/14 GĐ1, 47 test case, 13 màn hình → cập nhật theo v4.10 khi cần trình bày |
| 🟠 | Báo cả nhóm: GĐ1 là 19/27 chức năng (thêm B1, B2, B6, B8, S2, S5) |
| 🟠 | Báo Huy: QT-01 đã vẽ lại tới bước đặt hàng; QT-02/04/05/06 đã có sơ đồ |
| 🟠 | Xác nhận với cô cách hiểu "quy tắc tam giác"; có đưa "Aspectra" vào tên đề tài không |
| 🟡 | Đo hệ số BPE thật của PhoBERT; ablation teencode trên Dev |
| 🟡 | Mỗi buổi họp tuần: ghi biên bản, tách "đã chốt" vs "còn mở" |

---

## 8. Nguyên tắc làm việc của nhóm

1. **Học đúng lúc cần**, không học trước cho đủ.
2. **Walking skeleton trước** — dựng cả đường ống chạy được bằng dữ liệu giả/mô hình giả, rồi thay từng mảnh.
3. **Luôn có baseline** để so.
4. **Chạy được và đơn giản > tinh vi nhưng dở dang.**
5. **Không dùng tập test để dò tham số.** Dò trên Dev, test chỉ chạm lần cuối.
6. **Ưu tiên rủi ro thấp.** Đừng mở rộng phạm vi trừ khi phần lõi đã xong.

## 9. Sở thích của người dùng khi trao đổi

- Thích câu trả lời **khách quan, không tô hồng**; muốn biết rủi ro thật
- Dùng **Arch Linux**
- Thích phương án an toàn; giải thích dễ hiểu cho người mới; **liệt kê và xác nhận trước khi làm**
- Không "làm màu" học thuật — *"đồ án sinh viên thôi mà, vừa sức, vừa scope, rủi ro bằng không mà đúng yêu cầu là được"*
- Thuật ngữ: giữ **"batch"**; tiêu chí đối sánh không dùng kinh nghiệm nhóm; không nhắc công cụ thiết kế giao diện
- **Giao diện phải như app thật** (13/11/2026): người ngoài nhìn không biết là đồ án; không ghi chú trình diễn, không nhãn "giả lập" trên màn hình
- **Chỉ Duy sửa file báo cáo** (25/11/2026); các thành viên gửi markdown và tệp cần thiết để gộp vào.
- **Kèm tên mã (29/11/2026):** lần đầu nhắc một mã trong mỗi mục (Heading 3) thì viết kèm tên ngắn, vd. "GP-2 (PhoBERT-base-v2)", "NF-03 (độ trễ phân tích tức thời)"; trong ngoặc thì dùng " - tên". Bảng tên ngắn: `glossary.py` (DACN_03 mục 29). Đoạn viết mới phải theo quy ước này.
- **Quy ước viết báo cáo (từ v4.8.3, 04/11/2026; sửa 14/11/2026):** giọng trung tính; **không nhắc giảng viên đã góp ý gì**, không viết "theo yêu cầu của môn học/đề bài", **không kể lịch sử phiên bản** ("so với bản trước", "bổ sung ở bản này"); dùng dấu **"-"** thay "—"; dùng **Frontend / Backend** (không dùng "hậu kỳ"). Duy có thể sửa tay file .docx — lần sửa sau phải bắt đầu từ file Duy gửi.
- **Về "Giai đoạn 1/2" trong báo cáo (sửa 14/11/2026):** được ghi khi cần **phân định phạm vi** (chức năng, use case, màn hình, bảng, test case thuộc giai đoạn nào). **Không** dùng giai đoạn làm lý do biện minh cho một quyết định thiết kế (vd. tránh "để Giai đoạn 1 tập trung vào…"; lý do phải từ yêu cầu và số đo). Quy ước cũ "đoạn mới không nhắc GĐ1" đã bỏ vì báo cáo từ v4.10 phải phân định hai giai đoạn.
