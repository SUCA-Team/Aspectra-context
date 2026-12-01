# Tham số làm mịn C: giải thích từng bước

> Tài liệu đi kèm bộ slide "Tham số làm mịn C". Slide chỉ có ý chính; tài liệu này viết đầy đủ để đọc trước khi thuyết trình.
> Nội dung tương ứng trong báo cáo: **mục 5.3.6** (công thức) và **mục 7.3.3** (thí nghiệm đo C).
> Mã nguồn nằm trong thư mục `do_tham_so/` (Phụ lục G): `estimate_C.py` đo C, `ve_hinh_chon_C.py` vẽ biểu đồ, kết quả ở `C_result.json`. Cách chạy ở cuối tài liệu này.
>
> **Cập nhật 30/11/2026 (báo cáo v4.10.7 trở đi):** số liệu đo trên **298 bình luận Nhóm A đã rà soát thủ công** (trước là 328 bình luận của bộ lọc tự động). C vẫn chốt **8**. Bộ slide nếu còn số cũ (8 / 6,5 / 21,3 / 43 trên 80) thì sửa theo tài liệu này.

---

## Tóm tắt trong 5 dòng

1. Điểm một khía cạnh (ví dụ Pin) của một sản phẩm là **tỉ lệ khen**: số lượt khen chia cho số lượt nhắc tới khía cạnh đó.
2. Khi có **ít đánh giá**, tỉ lệ này rất nhiễu: 1 lượt khen trên 1 lượt nhắc đã thành 100%.
3. Cách sửa: trước khi đọc đánh giá thật, coi như sản phẩm đã có sẵn **C đánh giá "ảo"** ở mức trung bình. Ít đánh giá thật thì điểm bị kéo về trung bình; nhiều thì gần tỉ lệ thật.
4. C không tự chọn mà **đo trên dữ liệu bằng hai cách độc lập**. Hai cách cho 7,5 và 7, cùng nằm trong vùng 5,5 đến 11.
5. Nhóm chốt **C = 8**. Giao diện chỉ hiện phần trăm khi khía cạnh có **từ 8 lượt nhắc** trở lên.

---

## Bước 1. Vấn đề: tỉ lệ thô đánh lừa khi ít dữ liệu

Hệ thống tính điểm khía cạnh theo cách tự nhiên nhất:

```
Tỉ lệ khen = số lượt khen ÷ số lượt nhắc
```

Xét hai máy ở khía cạnh Pin:

| Máy | Khen / nhắc | Tỉ lệ thô |
|---|---|---|
| X | 1 / 1 | **100%** |
| Y | 95 / 100 | 95% |

Nếu xếp hạng theo tỉ lệ thô, **X đứng trên Y**. Điều này vô lý: X chỉ có đúng một người nhận xét, còn Y được 95 trên 100 người khen.

Cách tính thô còn gây thêm hai lỗi:

- **Chia cho không.** Máy mới nhập về chưa ai đánh giá thì mẫu số bằng 0 và chương trình báo lỗi.
- **Giao diện để trống.** Người mua có thể hiểu nhầm là máy bị chê.

Hệ thống gợi ý xếp sản phẩm theo điểm, nên lỗi này đẩy những máy ít người đánh giá lên đầu danh sách.

---

## Bước 2. Ý tưởng: cho mỗi sản phẩm sẵn C đánh giá "ảo"

**Ví dụ đời thường.** Một quán ăn mới mở chỉ có một đánh giá 5 sao. Người khôn ngoan sẽ không tin ngay đó là quán ngon nhất phố. Họ sẽ nghĩ: chắc cũng tầm trung bình thôi, để xem thêm. Chỉ khi có nhiều người cùng khen, họ mới tin quán ngon thật.

Công thức làm mịn làm đúng việc đó:

- Trước khi đọc đánh giá thật, coi như sản phẩm **đã có sẵn C đánh giá ảo**.
- Mỗi đánh giá ảo mang đúng **tỉ lệ khen trung bình** của khía cạnh đó trên toàn bộ dữ liệu, gọi là **P_global**.
- Sau đó mới cộng các đánh giá thật vào.

**Tính thử với C = 8, khía cạnh Pin.** P_global của Pin là 56,24%, nên 8 đánh giá ảo tương đương 8 × 0,5624 ≈ **4,5 lượt khen ảo**.

```
Máy X:  8 ảo + 1 thật (khen)
        điểm = (4,5 + 1) ÷ (8 + 1) = 5,5 ÷ 9 = 61,1%

Máy Y:  8 ảo + 100 thật (95 khen)
        điểm = (4,5 + 95) ÷ (8 + 100) = 99,5 ÷ 108 = 92,1%
```

Kết quả: **Y (92,1%) đứng trên X (61,1%)**, đúng với trực giác.

- Máy X chỉ có 1 lượt thật nên bị 8 lượt ảo kéo về gần trung bình.
- Máy Y có 100 lượt thật nên 8 lượt ảo gần như không ảnh hưởng.

---

## Bước 3. Viết thành công thức

```
            C × P_global + số khen
Điểm  =  ───────────────────────────
              C + số lượt nhắc
```

| Thành phần | Ý nghĩa |
|---|---|
| **C** | Số đánh giá ảo. Đây là tham số cần chọn. |
| **P_global** | Tỉ lệ khen trung bình của khía cạnh, **chỉ tính trên tập huấn luyện** để không rò rỉ dữ liệu. Ví dụ Pin là 56,24%, Hiệu năng 54,42%, Camera 57,36%. |
| **số khen, số lượt nhắc** | Đếm từ đánh giá thật của sản phẩm đó. |

Cách làm này có nhiều tên: **ước lượng M** (M-estimate), **làm mịn Bayes** (Bayesian smoothing), hay trung bình Bayes.

**Ba tính chất quan trọng** (Pin, C = 8):

| Khen / nhắc | Tỉ lệ thô | Điểm làm mịn | Nhận xét |
|---|---|---|---|
| 0 / 0 | lỗi chia cho 0 | 56,2% | Chưa có đánh giá thì điểm đúng bằng trung bình, không bao giờ lỗi |
| 1 / 1 | 100% | 61,1% | Ít đánh giá thì bị kéo mạnh về trung bình |
| 19 / 20 | 95% | 83,9% | Kéo vừa phải |
| 95 / 100 | 95% | 92,1% | Kéo ít |
| 950 / 1000 | 95% | 94,7% | Gần như bằng tỉ lệ thật |

Nói gọn: **C càng nhỏ so với số lượt nhắc thật thì phần ảo càng ít ảnh hưởng.**

---

## Bước 4. Câu hỏi then chốt: C bao nhiêu thì vừa?

Cùng một dữ liệu nhưng điểm thay đổi rất nhiều theo C. Các cột C = 2 và C = 50 dưới đây là **ví dụ minh họa** tính theo công thức, không phải kết quả đo.

| Pin: khen / nhắc | C = 0 (thô) | C = 2 | **C = 8** | C = 50 |
|---|---|---|---|---|
| 1 / 1 | 100% | 70,8% | **61,1%** | 57,1% |
| 19 / 20 | 95% | 91,5% | **83,9%** | 67,3% |
| 95 / 100 | 95% | 94,2% | **92,1%** | 82,1% |

Hai thái cực đều tệ:

- **C quá nhỏ: tin dữ liệu quá mức.** Với C = 2, một lượt khen vẫn được 70,8%. Nhiễu của mẫu nhỏ lọt thẳng vào xếp hạng. C = 0 chính là tỉ lệ thô.
- **C quá lớn: tin trung bình quá mức.** Với C = 50, máy được 95/100 người khen bị kéo xuống 82,1%. Mọi máy trông gần giống nhau, xếp hạng mất ý nghĩa.

**Giá trị C phù hợp phụ thuộc vào dữ liệu,** cụ thể là hai thứ:

1. Các sản phẩm **thật sự khác nhau** bao nhiêu. Khác nhau nhiều thì nên tin dữ liệu riêng của từng máy hơn, tức C nhỏ.
2. Dữ liệu **nhiễu** bao nhiêu. Mỗi máy có ít đánh giá thì nhiễu nhiều, nên cần kéo về trung bình nhiều hơn.

Bản Mô tả đề tài trước đây ghi "C thường chọn từ 5 đến 10" và ngưỡng hiển thị "ví dụ dưới 5 lượt", nhưng **không có căn cứ**. Bản hiện tại **đo C trên dữ liệu**.

---

## Bước 5. Đo C bằng dữ liệu nào?

**Tiêu chí chọn C:** C tốt là C giúp điểm tính từ một phần dữ liệu **đoán đúng nhất phần dữ liệu chưa nhìn thấy**. Đây chính là điều xảy ra ngoài đời: hệ thống tính điểm từ đánh giá hiện có, rồi người mua mới tới và để lại đánh giá mới.

Muốn đo như vậy cần dữ liệu thật gắn với từng dòng máy, nên chỉ dùng được **Nhóm A**:

| | |
|---|---|
| Số dòng máy | 8: A70 63, iPhone 7 Plus 59, A51 51, A71 36, Joy 3 34, A50s 29, Note 9S 24, A50 2 bình luận |
| Số bình luận | 298 (bộ lọc tự động giữ 328, rà soát thủ công loại thêm 30) |
| Số cặp dòng máy × khía cạnh | 8 × 10 = 80 |
| Nhãn khen hay chê | Do con người gán, có sẵn trong UIT-ViSFD |
| Nhãn dòng máy | Đã rà soát thủ công toàn bộ; 30 bình luận bị loại chủ yếu là so sánh hoặc khuyên mua máy khác |

Galaxy A50 bị ảnh hưởng nặng nhất: 10 trên 12 bình luận chỉ nhắc A50 để so sánh với máy đang đánh giá, nên chỉ còn 2 bình luận. A50 vẫn giữ trong danh mục như một sản phẩm thật có ít dữ liệu.

**Ba lựa chọn cần giải thích:**

- **Vì sao dùng nhãn người mà không dùng đầu ra mô hình?** Vì mô hình chưa được huấn luyện. Ở Giai đoạn 2 nhóm sẽ đo lại trên đầu ra của mô hình.
- **Vì sao không dùng Nhóm B?** Vì sản phẩm ở Nhóm B là mô phỏng, không có quan hệ thật giữa bình luận và dòng máy.
- **Vì sao gộp 10 khía cạnh để ra một C chung?** Vì mỗi khía cạnh riêng có quá ít dữ liệu để đo một C riêng đáng tin.

**Có vi phạm nguyên tắc phong tỏa tập kiểm thử không?** Không. C chỉ ảnh hưởng tới điểm xếp hạng trên giao diện, không ảnh hưởng tới macro F1 của mô hình phân loại. Còn P_global vẫn chỉ tính trên tập huấn luyện.

---

## Bước 6. Cách đo thứ nhất: kiểm định chéo chia đôi

**Ví dụ:** như làm đề thi thử. Ôn bằng một nửa đề, rồi kiểm tra xem mình làm nửa còn lại đúng tới đâu.

**Quy trình:**

1. Với mỗi dòng máy, **chia ngẫu nhiên** các bình luận thành hai nửa A và B, mỗi bình luận có 50% khả năng rơi vào mỗi nửa.
2. Trên **nửa A**: với từng giá trị C (từ 0 đến 60, bước 0,5; từ 60 đến 300, bước 5), tính điểm làm mịn của mỗi khía cạnh.
3. Trên **nửa B**: tính tỉ lệ khen thô và coi đó là **"đáp án"**.
4. Đo **độ lệch** giữa điểm của nửa A và đáp án của nửa B, trên tất cả các cặp dòng máy × khía cạnh. Cặp nào nửa B không có lượt nhắc nào thì bỏ qua. Cặp nào nửa B có nhiều lượt nhắc hơn thì được tính trọng số lớn hơn, vì đáp án của cặp đó đáng tin hơn.
5. **Lặp lại 400 lần** với các cách chia khác nhau rồi lấy trung bình, để kết quả không phụ thuộc vào một lần chia may hay rủi.

C nào cho độ lệch trung bình nhỏ nhất thì C đó dự đoán tốt nhất.

**Vì sao phải chia đôi?** Nếu tính điểm và kiểm tra trên **cùng một** dữ liệu thì C = 0 luôn thắng, vì tỉ lệ thô khớp hoàn hảo với chính nó. Chia đôi buộc điểm phải **dự đoán dữ liệu nó chưa thấy**. Đó mới là việc hệ thống phải làm ngoài đời.

**Độ lệch đo bằng gì?** Bằng **căn bậc hai của sai số bình phương trung bình**, đơn vị là điểm phần trăm. Ví dụ dự đoán 60% mà đáp án là 70% thì lệch 10 điểm phần trăm.

---

## Bước 7. Đọc kết quả của cách thứ nhất

![Sai số dự đoán theo C](Hinh_chon_tham_so_C.png)

Đọc biểu đồ từ trái sang phải:

| Vị trí trên đường cong | C | Sai số | Ý nghĩa |
|---|---|---|---|
| Đầu trái | 0 | **26,8** điểm % | Tỉ lệ thô, nhiễu nhất |
| Đáy | **7,5** | **21,1** điểm % | Thấp nhất |
| Giá trị chọn | **8** | **21,1** điểm % | Bằng đáy khi làm tròn một chữ số thập phân |
| Vùng tô xanh | 5,5 đến 11 | chênh dưới 1% so với đáy | Chọn bất kỳ giá trị nào trong vùng này đều hợp lý |
| Đường nét đứt | (C rất lớn) | **24,6** điểm % | Cho mọi máy cùng điểm trung bình |

Đường cong có hình chữ **"U lệch"**:

- Tăng C từ 0 lên một chút, sai số **giảm rất nhanh**, vì nhiễu của mẫu nhỏ được dập bớt.
- Tới khoảng C = 7,5 thì chạm đáy; đáy rất bằng, từ 5,5 đến 11 gần như không đổi.
- Sau đó sai số **tăng chậm**, vì C lớn quá làm mọi máy giống nhau, xóa mất khác biệt thật.
- C càng lớn, đường cong càng tiến về mức 24,6 của cách "chỉ dùng trung bình".

**Đáy thấp hơn cả hai phía, nên rút ra được hai kết luận:**

1. **Làm mịn có ích:** 21,1 thấp hơn 26,8 của tỉ lệ thô.
2. **Các dòng máy khác nhau thật và đo được:** 21,1 thấp hơn 24,6. Nếu các máy thực chất giống nhau thì cho mọi máy cùng điểm trung bình đã là tốt nhất, và đường cong sẽ không có đáy ở giữa.

**Lưu ý khi diễn giải:** con số 21,1 còn chứa nhiễu của chính nửa B dùng làm đáp án, vì nửa B cũng ít dữ liệu. Vì vậy giá trị tuyệt đối của sai số không có nhiều ý nghĩa, chỉ nên dùng để **so sánh giữa các giá trị C**.

---

## Bước 8. Cách đo thứ hai: Bayes thực nghiệm, và kiểm tra độ ổn định

### Vì sao cần cách thứ hai?

Một phép đo duy nhất có thể trùng hợp. Cách thứ hai **không chia dữ liệu** mà nhìn toàn bộ một lần, nên là một kiểm chứng **độc lập** với cách thứ nhất.

### Ý tưởng, giải thích bằng ví dụ đồng xu

- Lấy một đồng xu cân đối, tung 10 lần. Số lần ngửa sẽ không luôn đúng 5. Lúc 4, lúc 6, có khi 3, **chỉ do may rủi**.
- Tương tự, **nếu 8 máy có pin tốt như nhau**, tỉ lệ khen pin đo được giữa các máy vẫn lệch nhau một chút do may rủi, nhất là khi mỗi máy chỉ có khoảng 14 lượt nhắc.
- Nếu tỉ lệ khen giữa các máy **lệch nhiều hơn mức may rủi đó**, phần lệch thừa ra chính là **khác biệt thật** giữa các máy.
- Đo phần lệch thừa này rồi quy ra C:
  - các máy khác nhau càng nhiều thì C càng nhỏ, tức nên tin dữ liệu riêng của từng máy;
  - các máy càng giống nhau thì C càng lớn, tức nên tin trung bình.

### Cách làm cụ thể, cho người muốn biết thêm

Công thức làm mịn ở bước 3 không phải tự nghĩ ra. Nó là **kết quả toán học** của một giả định: tỉ lệ khen thật của các dòng máy rải quanh P_global theo **phân phối Beta**, và C là **"độ tập trung"** của phân phối đó.

Từ giả định này, mỗi cặp dòng máy × khía cạnh có số lượt khen tuân theo **mô hình Beta – nhị thức**. Nhóm chọn C sao cho toàn bộ dữ liệu quan sát được có **khả năng xảy ra cao nhất** (cực đại hóa hàm hợp lý). Khoảng tin cậy 95% tính theo phương pháp hợp lý hồ sơ (profile likelihood).

### Kiểm tra độ ổn định bằng lấy mẫu lại

Chỉ có 8 dòng máy là khá ít. Để xem C có thay đổi nhiều nếu tập dòng máy hơi khác đi, nhóm **lấy mẫu lại có hoàn lại theo dòng máy 300 lần** (bootstrap). Mỗi lần bốc ngẫu nhiên 8 dòng máy từ 8 dòng máy gốc, có thể trùng, rồi chạy lại cả hai cách đo.

### Kết quả

| Cách đo | C tốt nhất | Khoảng |
|---|---|---|
| Kiểm định chéo chia đôi | **7,5** | 5,5 – 11 (sai số chênh dưới 1% so với đáy) |
| Bayes thực nghiệm | **7** | 4 – 12,5 (khoảng tin cậy 95%) |
| Lấy mẫu lại, cách 1 | trung vị **8,25** | 4,5 – 23 (90% số lần) |
| Lấy mẫu lại, cách 2 | trung vị **7** | 3,5 – 22 (90% số lần) |

**Kết luận:** hai cách độc lập cùng chỉ về **vùng 5,5 đến 11**. Khi lấy mẫu lại, trung vị vẫn quanh 7 đến 8,25, nhưng khoảng dao động rộng. Đó là giới hạn thật của việc chỉ có 8 dòng máy, và báo cáo ghi rõ điều này.

### Kết quả có phụ thuộc vào việc rà soát không?

Nhóm chạy cùng mã trên ba biến thể của Nhóm A:

| Biến thể | Kiểm định chéo | Bayes thực nghiệm |
|---|---|---|
| 328 bình luận, chưa rà soát | 8 (vùng 6 – 11,5) | 6,5 |
| **298 bình luận, đã rà soát (dùng trong báo cáo)** | **7,5 (vùng 5,5 – 11)** | **7** |
| 296 bình luận, bỏ hẳn Galaxy A50 | 7,5 | 7 |

Cả ba đều đặt C = 8 trong vùng sai số gần như bằng nhau, nên lựa chọn C = 8 **không phụ thuộc** vào cách xử lý các bình luận gán sai dòng máy.

---

## Bước 9. Kết luận: C = 8 và ngưỡng hiển thị từ 8 lượt nhắc

### Chốt C = 8

- Nằm trong vùng sai số gần như bằng nhau (5,5 đến 11); sai số tại C = 8 bằng đáy khi làm tròn (21,1 điểm %).
- Nằm sát kết quả hai cách (7,5 và 7) và hai trung vị lấy mẫu lại (8,25 và 7).
- Là **số nguyên**, nên dùng thẳng được làm ngưỡng số lượt nhắc (không có "7,5 lượt nhắc").
- Không phải đổi lại so với lần đo trước, nên công thức, ngưỡng hiển thị và giao diện giữ nguyên.

### Ngưỡng hiển thị cũng là 8, vì sao?

Công thức luôn trả về một con số, nhưng không phải con số nào cũng đáng tin. Khi số lượt nhắc thật **từ C = 8 trở lên**, phần dữ liệu thật đã **nặng ít nhất bằng** phần giả định. Dưới mức đó, điểm chủ yếu là "đoán theo trung bình", nên giao diện ghi **"chưa đủ dữ liệu thống kê"** kèm số lượt nhắc thực tế, không hiển thị phần trăm.

Lưu ý: điểm làm mịn **vẫn được dùng để xếp hạng** cho mọi sản phẩm. Ngưỡng chỉ quyết định có **hiển thị con số phần trăm** cho người dùng hay không.

### Hệ quả trên Nhóm A

Với ngưỡng 8 lượt nhắc, **40 trên 80 cặp** (50%) đủ điều kiện hiển thị:

| Khía cạnh | Số dòng máy đạt (trên 8) |
|---|---|
| Đánh giá chung, Hiệu năng, Pin, Tính năng | 7 |
| Camera, Dịch vụ & Phụ kiện | 4 |
| Giá cả | 3 |
| Thiết kế | 1 |
| Màn hình, Lưu trữ | **0** |

Galaxy A50 chỉ còn 2 bình luận nên không đạt ở khía cạnh nào. Màn hình và Lưu trữ sẽ hiện "chưa đủ dữ liệu" trên mọi sản phẩm Nhóm A. **Đây là kết quả trung thực của quy mô dữ liệu, không phải lỗi hệ thống.** Thí nghiệm xếp hạng (VĐ-4) vì vậy chỉ làm trên bốn khía cạnh đủ dữ liệu ở đa số dòng máy: Đánh giá chung, Hiệu năng, Pin, Tính năng.

### Giới hạn và việc cần làm tiếp

| Giới hạn | Ảnh hưởng | Việc tiếp |
|---|---|---|
| Đo trên nhãn người, chưa có mô hình | Thực tế hệ thống dùng nhãn do mô hình đoán, có thêm lỗi phân loại | Giai đoạn 2: đo lại trên đầu ra mô hình |
| Chỉ 8 dòng máy, A50 gần như không có dữ liệu | Khoảng dao động khi lấy mẫu lại còn rộng | Ghi rõ trong báo cáo; mở rộng nếu có dữ liệu |
| Rà soát Nhóm A do công cụ AI làm nháp | 30 bình luận bị loại cần người trong nhóm kiểm lại | Kiểm 30 dòng `keep = 0` trong `nhom_A_ra_soat.csv` |

---

## Câu hỏi cô có thể hỏi, và gợi ý trả lời

**"Sao không lấy luôn giá trị trong sách, ví dụ C = 5 hay 10?"**
Vì C phù hợp phụ thuộc vào dữ liệu cụ thể: các sản phẩm khác nhau bao nhiêu và nhiễu bao nhiêu. Kết quả đo được thực ra rơi đúng vào khoảng 5 đến 10 thường dùng, nhưng giờ nhóm có căn cứ cho con số 8 và biết rằng từ 5,5 đến 11 đều chấp nhận được.

**"Đáy là 7,5, sao lại chọn 8?"**
Vì đường sai số gần như phẳng từ 5,5 đến 11: sai số tại 8 và tại 7,5 bằng nhau khi làm tròn (21,1 điểm %). Chọn 8 vì là số nguyên nên dùng làm ngưỡng số lượt nhắc được, và vì Bayes thực nghiệm (7) cùng hai trung vị lấy mẫu lại (7 và 8,25) đều quanh giá trị này.

**"Sao biết làm mịn thật sự tốt hơn?"**
Vì sai số dự đoán của C = 8 (21,1) thấp hơn cả tỉ lệ thô (26,8) lẫn cách chỉ dùng trung bình (24,6), trên dữ liệu mà điểm chưa nhìn thấy.

**"Dùng nhãn của cả tập kiểm thử để đo C có phải rò rỉ dữ liệu không?"**
Không. C chỉ ảnh hưởng điểm xếp hạng trên giao diện, không đụng tới macro F1 của mô hình phân loại; còn P_global chỉ tính trên tập huấn luyện. Báo cáo có ghi điều này ở phần giới hạn của mục 7.3.3.

**"Bình luận gán sai dòng máy thì sao?"**
Nhóm đã rà soát thủ công toàn bộ Nhóm A và loại 30 bình luận. Chạy lại trên cả bản trước rà soát, bản sau rà soát và bản bỏ hẳn A50 đều cho C = 8 nằm trong vùng sai số thấp nhất.

**"8 dòng máy có ít quá không?"**
Có, và nhóm thừa nhận. Vì vậy mới dùng hai cách đo độc lập cộng lấy mẫu lại để thấy mức dao động. Kết luận chắc chắn là vùng 5,5 đến 11, còn con số 8 là giá trị hợp lý trong vùng đó.

**"Bayes thực nghiệm khác gì kiểm định chéo?"**
Kiểm định chéo chia dữ liệu và đo khả năng dự đoán thực tế. Bayes thực nghiệm dùng toàn bộ dữ liệu với một giả định về phân phối (Beta). Hai cách dựa trên nguyên lý khác nhau mà cho kết quả gần nhau, nên kết quả đáng tin hơn.

**"Sản phẩm mới hoàn toàn chưa có đánh giá thì sao?"**
Điểm bằng đúng P_global, tức trung bình của khía cạnh, và giao diện hiện "chưa đủ dữ liệu". Hệ thống dành một tỉ lệ vị trí trong danh sách gợi ý cho sản phẩm chưa đủ dữ liệu, để chúng có cơ hội nhận đánh giá đầu tiên.

---

## Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| Tỉ lệ thô | Số khen chia số lượt nhắc, chưa làm mịn |
| P_global | Tỉ lệ khen trung bình của một khía cạnh trên tập huấn luyện |
| C | Số đánh giá ảo, quyết định mức kéo về trung bình |
| Làm mịn Bayes, ước lượng M | Tên gọi của công thức (C × P_global + khen) ÷ (C + nhắc) |
| Kiểm định chéo chia đôi | Tính trên một nửa dữ liệu, kiểm tra trên nửa kia |
| Bayes thực nghiệm | Ước lượng C từ chính dữ liệu, dựa trên mô hình Beta – nhị thức |
| Lấy mẫu lại (bootstrap) | Bốc lại dữ liệu nhiều lần để xem kết quả dao động bao nhiêu |
| Điểm % (điểm phần trăm) | Đơn vị chênh lệch giữa hai tỉ lệ; 60% so với 70% là lệch 10 điểm % |
| Ngưỡng hiển thị | Số lượt nhắc tối thiểu để giao diện hiện phần trăm; ở đây là 8 |

---

## Mã nguồn và cách chạy lại

Thư mục `do_tham_so/` (bản sau rà soát nằm trong gói `ra_soat_nhom_A.zip`):

| Tệp | Vai trò |
|---|---|
| `load.py` | Đọc Train/Dev/Test.csv của UIT-ViSFD và tách chuỗi nhãn thành từng khía cạnh |
| `groupA.py` | Bộ lọc tự động tên dòng máy, sinh `groupA_auto.csv` (328 bình luận) |
| `groupA_reviewed.csv` | Cả 328 bình luận, cột `keep` (1 giữ, 0 loại) và `ly_do_loai` |
| `groupA_final.csv` | 298 bình luận giữ lại, là đầu vào của `estimate_C.py` |
| `estimate_C.py` | Toàn bộ phép đo C: hàm `cv_curve()` là bước 6, hàm `loglik()` là bước 8, vòng `for b in range(300)` là phần lấy mẫu lại |
| `C_result.json` | Kết quả: `C_cv`, `cv_flat_within_1pct`, `C_eb`, `eb_profile_CI95`, `boot_*`, `cv_mean_only` và cả đường cong `cv` |
| `ve_hinh_chon_C.py` | Vẽ `Hinh_chon_tham_so_C.png` từ `C_result.json`, đánh dấu C = 8 là giá trị chọn |

```bash
pip install pandas numpy scipy matplotlib
export VISFD_DIR=/đường/dẫn/tới/thư/mục/chứa/Train.csv   # hoặc đặt Train/Dev/Test.csv vào do_tham_so/data/
python estimate_C.py        # khoảng 10 phút
python ve_hinh_chon_C.py    # in ra: tho (C=0): 26.8 | C=8: 21.1 | chi trung binh: 24.6
```

Hạt giống ngẫu nhiên cố định là 2026, nên chạy lại sẽ ra đúng các số trong báo cáo. Sai số trong `C_result.json` là sai số bình phương theo tỉ lệ (0 đến 1); lấy căn bậc hai rồi nhân 100 để ra điểm phần trăm. Ví dụ `cv_loss_at["0"] = 0.07209` cho 26,8 điểm %.
