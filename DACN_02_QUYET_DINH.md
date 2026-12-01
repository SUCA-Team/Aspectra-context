# ĐACN HK261 — NHẬT KÝ QUYẾT ĐỊNH & KHẢO SÁT DỮ LIỆU

> Phụ lục cho `DACN_01_BOI_CANH.md`. File này ghi **những hướng đã bị loại và lý do**, kèm số liệu thật. Mục đích: **không lặp lại tranh luận đã kết thúc**. Nếu định đề xuất một hướng, kiểm tra xem nó có nằm trong danh sách bị loại dưới đây không.
>
> Các quyết định từ 20/10/2026 trở đi (tham số C, IQR, PhoBERT, use case, công nghệ, chu trình mua bán, bỏ GP-3, yêu cầu dữ liệu) ở `DACN_03_QUYET_DINH_THAM_SO.md`. **Khi hai file mâu thuẫn, `DACN_03` là bản đúng.**

---

## 1. Tóm tắt quá trình thu hẹp phạm vi

```
v1  Hệ gợi ý + đồ thị tri thức + phân tích cảm xúc (A+B)
     ↓ phát hiện dataset không có product_id/user_id
v2  Hệ gợi ý sản phẩm dựa trên cảm xúc (bỏ đồ thị)
     ↓ phát hiện không gom được sản phẩm từ text
v3  Xếp hạng sản phẩm theo khía cạnh cho người mua
     ↓ kiểm định định lượng: chỉ 13,3% comment nêu tên máy, precision 68%
v4  Phân tích phản hồi theo khía cạnh cho nhà bán hàng
     ↓ cô cho biết không đặt nặng AI, muốn cân bằng FE/BE/AI
v5  ~30% AI + ~70% web app, một mô hình ABSA làm tử tế
     ↓ cô chốt tên đề tài có "hệ thống TMĐT" + "gợi ý sản phẩm"
v6  Sàn TMĐT (danh mục MÔ PHỎNG) + gợi ý xếp hạng theo khía cạnh
     ↓ 02/11/2026: các lược đồ thiếu chức năng mua bán cơ bản
v7  ✅ HIỆN TẠI: v6 + chu trình mua bán (giỏ hàng, đặt hàng, COD + thanh toán
    trực tuyến giả lập, xử lý đơn, đánh giá sau khi nhận hàng) — báo cáo v4.7+
```

**Lưu ý về v6/v7:** tên đề tài đưa lại *danh mục sản phẩm* và *gợi ý* vào phạm vi. Giải quyết bằng **danh mục mô phỏng** (Nhóm A có dữ liệu thật + Nhóm B mô phỏng) + **content-based ranking theo khía cạnh** (không phải CF). Mua bán chỉ ở mức trình diễn, **không có cổng thanh toán thật**. Xem `DACN_01` mục 3.

**Nguyên tắc rút ra:** mỗi lần thu hẹp đều dựa trên **số liệu đo được**, không phải cảm tính.

---

## 2. Kiểm định đã làm: gom comment theo model điện thoại → **BÁC BỎ** (ở quy mô toàn tập)

### Giả thuyết
*"Tên máy thường xuất hiện trong comment → gom được 50–100 model, mỗi model vài chục đến vài trăm comment → đủ dựng danh mục sản phẩm cho web."*

### Phương pháp
Bộ nhận dạng 2 tầng: tầng A yêu cầu có tên hãng (`iphone 11 pro max`), tầng B bắt mã model đứng riêng (`note 8 pro`, `a51`). Gộp alias, chặn chồng lấn, gỡ mơ hồ `note N` bằng tên hãng xuất hiện nơi khác trong cùng comment.

### Kết quả

| Chỉ số | Tầng A | Tầng A+B |
|---|---:|---:|
| Comment nhắc tên hãng | 1.707 (15,3%) | — |
| Comment có ≥1 model | 825 (7,4%) | 1.483 (**13,3%**) |
| Comment có đúng 1 model | 759 | 1.295 |
| Model riêng biệt | 221 | 287 |
| Model có ≥20 comment | 8 | **20** |

Catalog khả dụng nhất (đúng 1 model, không nhắc máy khác): 1.113 comment = 10,0% corpus.

| Ngưỡng | Số model | Comment | % corpus |
|---|---:|---:|---:|
| ≥10 comment | 26 | 651 | 5,9% |
| ≥20 comment | **10** | 420 | **3,8%** |
| ≥50 comment | 3 | 208 | 1,9% |

**Audit tay 25 mẫu ngẫu nhiên: 17 đúng · 5 sai · 3 không xác định → precision ≈ 68%.**

> **Cập nhật 20/10/2026:** siết bộ lọc (chỉ một dòng máy, không dấu hiệu so sánh/máy cũ, loại Galaxy J7 và iPhone 11) cho **Nhóm A: 8 dòng máy, 328 bình luận, precision ≈ 93%** trên mẫu mới 29 bình luận. Đủ cho thí nghiệm tham số C và xếp hạng, **không** đủ để dựng toàn bộ danh mục → phần còn lại vẫn là Nhóm B mô phỏng. Chi tiết `DACN_03` mục 9.

### Nguyên nhân gốc (lập luận cấu trúc, không phải lỗi kỹ thuật)
Comment được viết **trên trang sản phẩm**, người mua đã biết mình nói về máy nào nên gọi *"máy này"*, *"con này"*, *"em nó"*. Tên máy chỉ bật ra khi họ **so sánh với máy khác** — tức đúng lúc tên đó **không phải** sản phẩm đang review.

Ví dụ lỗi thật:
- *"Hối hận khi mua ssA70… thua ss J7 prim cũ"* → gán `j7`, máy thật là A70
- *"Con này kém xa Nokia 6.1 Plus"* → gán `nokia 6.1plus`, máy thật không xác định được
- *"vì từng sài ip6 cũ"* → gán `iphone 6`, đó là máy cũ của người viết

→ **Bổ sung thêm tên máy vào từ điển không sửa được vấn đề này.**

### Đã loại trừ khả năng khác
Kiểm định hoán vị (914 comment train có đúng 1 model, 300 lần xáo): cặp liền kề cùng model quan sát = **22**, kỳ vọng ngẫu nhiên = **17,9** → dữ liệu đã bị xáo hoàn toàn, **không có dấu vết thứ tự crawl**.

### Kết luận
Không có chiều sản phẩm đầy đủ trong dữ liệu. Đề tài làm ở **mức khía cạnh**; chiều sản phẩm là mô phỏng, chỉ Nhóm A dùng cho kết luận định lượng.

---

## 3. Các dataset đã cân nhắc và loại

| Dataset | Kết luận | Lý do |
|---|---|---|
| **UIT-ViSFD** | ✅ **ĐANG DÙNG** | 11.122 comment, nhãn người, 10 khía cạnh × 3 cực + OTHERS, split sẵn, sạch, đúng ngành điện tử |
| Shopee Vietnamese Product Reviews Sentiment (Kaggle, 9.599 dòng) | ❌ Loại | `label` gần như là **hàm của `rating`** (`rating ≤ 3 → negative`, chỉ 2,2% phá luật) → không phải nhãn ngữ nghĩa. Không có product_id/user_id. Chỉ 24,6% dòng suy ra được ngành. Nghiêng mỹ phẩm. |
| Vietnamese Comment Sentiment (HuggingFace, minhtoan) | ❌ Loại | Comment **mạng xã hội**, không phải review sản phẩm. Chỉ sentiment toàn văn, **không có khía cạnh**. |
| ViEcomRec (2.244 sản phẩm, 369k review, sữa rửa mặt) | ❌ Loại | (a) **~1,2 review/người** → CF không chạy được, (b) mỹ phẩm ≠ điện thoại → bộ khía cạnh khác, phải gán nhãn lại, (c) kéo theo 3 rủi ro chồng nhau |
| Amazon Reviews (tiếng Anh) | ❌ Loại | Mất tính "tiếng Việt" |
| Tự crawl Shopee/Tiki | ❌ Loại | Chống crawl chặt, vướng điều khoản sàn, tốn thời gian — không đáng khi đã có ViSFD |

### Liên hệ tác giả ViSFD xin bản crawl gốc có URL sản phẩm
❌ **Không khả thi** (không liên hệ được).

---

## 4. Các hướng kỹ thuật đã loại

| Hướng | Lý do loại |
|---|---|
| **Đồ thị tri thức + gợi ý theo đường đi** | Cần node Product/User/Brand — dữ liệu không có. RL-based path reasoning quá sức đồ án. |
| **Collaborative filtering / Matrix factorization** | Cần ma trận user–item. Không có user_id. |
| **Gợi ý cá nhân hóa theo lịch sử** | Không có lịch sử người dùng. |
| **LLM-as-annotator** | Không cần — ViSFD đã có nhãn người. |
| **Học bán giám sát / self-training** | Cùng lý do trên. |
| **Sinh review giả bằng LLM** | Làm hỏng tính hợp lệ của câu hỏi nghiên cứu; văn phong quá sạch so với review thật. |
| **Luật kết hợp (Apriori) làm baseline** | Không còn chỗ đứng; baseline hiện là GP-1 (TF-IDF). |
| **Suy điểm khởi đầu từ thông số kỹ thuật** | Không khớp được hàm quy đổi với 8 dòng máy; dễ lập luận vòng tròn. `DACN_03` mục 9. |
| **GP-3 XLM-R làm giải pháp thứ ba** | Chuyển sang hướng phát triển (v4.7) để tập trung chu trình mua bán; vẫn đủ ≥ 2 giải pháp. `DACN_03` mục 15. |
| **Cổng thanh toán thật** | Chỉ demo: COD + trang thanh toán giả lập, thiết kế qua `PaymentProvider` để thêm cổng thật sau. `DACN_03` mục 15. |

### Phân biệt: gợi ý nào ĐƯỢC làm, gợi ý nào KHÔNG

| Kiểu gợi ý | Cần gì | Trạng thái |
|---|---|---|
| **Xếp hạng theo khía cạnh** (content-based) | Điểm cảm xúc khía cạnh đã làm mịn của từng sản phẩm | ✅ **ĐANG LÀM** — lõi của đề tài |
| Collaborative filtering | Ma trận user–item | ❌ Không có user_id |
| Cá nhân hóa theo lịch sử | Lịch sử hành vi | ❌ Không có |
| Gợi ý theo đường đi trên đồ thị tri thức | Node Product/User/Brand + quan hệ | ❌ Quá sức + thiếu dữ liệu |

### Nếu ai đó đề xuất quay lại các hướng bị loại
Kiểm tra trước: **có product_id và user_id thật không?** Nếu không → không khả thi. *(Danh mục mô phỏng và đơn hàng demo tạo product_id giả và vài user giả, KHÔNG tạo ra lịch sử hành vi thật — CF vẫn bất khả thi.)*

---

## 5. Ghi chú kỹ thuật cần nhớ

**Về benchmark:** đừng đặt mục tiêu "vượt 63,06%" (baseline 2021). Mục tiêu là **tái lập ~78,76%**; thấp hơn thì báo cáo trung thực kèm giải thích khoảng cách.

**Về class-weighted loss cho STORAGE:** xử lý mất cân bằng **lúc huấn luyện**, **không** sửa được chuyện tập test chỉ ~26 mẫu → F1 lớp này rất nhiễu. Báo cáo riêng và nêu rõ giới hạn.

**Về nhóm lỗi dự đoán được:** mỉa mai là nhóm lỗi lớn nhất (*"pin trâu ghê, sáng đầy chiều hết"*). Phân tích lỗi theo nhóm: mỉa mai, phủ định, khen–chê lẫn lộn. **Thành thật về lỗi ghi điểm cao hơn demo hoàn hảo đáng ngờ.**

**Về date_time:** ~~1.222 dòng ghi tương đối → không thiết kế tính năng phụ thuộc timeline.~~ **Đã sửa (21/10/2026):** 89% bình luận có ngày cụ thể (12/2016–08/2020). Không làm theo dõi theo thời gian vì **không có định danh sản phẩm**, không phải vì ngày tương đối. Xem `DACN_03` mục 10.

---

## 6. Câu hỏi nghiên cứu

Báo cáo hiện có bốn vấn đề nghiên cứu VĐ-1 → VĐ-4 (mục 4.2.2). VĐ-1 gốc:

> *"Số sao đánh giá che giấu bao nhiêu thông tin so với phân tích cảm xúc theo khía cạnh? Với cùng một mức sao, hồ sơ cảm xúc theo các khía cạnh khác biệt đến mức nào?"*

**Cách đo:** lấy toàn bộ comment cùng mức sao, phân tích phân bố khía cạnh khen/chê bên trong. Nếu cùng nhóm 4 sao mà hồ sơ khía cạnh khác hẳn nhau → số sao là tín hiệu mất mát.

**Lưu ý:** cô không đặt nặng phần nghiên cứu → giữ **nhẹ**.

---

## 7. "Quy tắc tam giác" — cách trình bày mọi quyết định

Cô yêu cầu mọi lựa chọn phải **chứng minh được vì sao chọn**. Mẫu:

```
Chọn X
├── Vì (1): [bằng chứng nguồn 1]
├── Vì (2): [bằng chứng nguồn 2 — ĐỘC LẬP với nguồn 1]
└── Đã loại Y, Z vì: [số liệu cụ thể]
```

**Ví dụ:**

*Chọn UIT-ViSFD:* (1) đúng ngành điện tử, nhãn người, split sẵn không rò rỉ; (2) có benchmark công bố để đối chiếu. Đã loại bộ Shopee vì `label` là hàm của `rating` (2,2% phá luật), loại ViEcomRec vì ~1,2 review/người và sai ngành.

*Bác bỏ gom sản phẩm từ text:* ba loại bằng chứng độc lập — độ phủ (13,3%), audit tay (precision 68%), kiểm định hoán vị (22 vs 17,9).

*Chọn C = 8:* kiểm định chéo (8) và Bayes thực nghiệm (6,5) — hai phương pháp độc lập — cùng bootstrap.

**Nguyên tắc:** một tín hiệu không đủ để kết luận. Lý do lấy từ yêu cầu dự án và số đo, **không** từ kinh nghiệm/năng lực nhóm.

---

## 8. Tài liệu quy trình nhóm nên duy trì

Template riêng: **nhật ký thí nghiệm** (commit hash, tham số, kết quả), **data card** (nguồn, tiền xử lý, hạn chế), **biên bản họp với cô** (tách "đã chốt" vs "còn để mở").

**Thư viện tham khảo:** Zotero dùng chung, mỗi bài kèm 2–3 câu tóm tắt. Trích dẫn IEEE.
