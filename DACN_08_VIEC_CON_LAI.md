# ĐACN - Việc còn mở (cập nhật 14/12/2026, báo cáo v4.10.17)

Bản báo cáo hiện hành: `Bao_cao_DACN_GD1_v4.10.17.docx` (193 trang, 20 chỗ [CẦN BỔ SUNG]). Toàn văn ở `DACN_04_BAO_CAO.md` (xuất từ v4.10.17; công thức (2.1)-(2.6) ghi dạng chữ, hình bị lược).

## Đã làm ở v4.10.15 - v4.10.17
- v4.10.15: thí nghiệm 7.3.2 (số sao che giấu thông tin; Bảng 7.4, 7.5, Hình 7.1) và 7.3.4 (xếp hạng theo khía cạnh; Bảng 7.7), Phụ lục G (Bảng G.1, G.2). Đánh số lại: Bảng 7.4 cũ → 7.6, 7.5 cũ → 7.8, Hình 7.1 cũ → 7.2. Mã thí nghiệm: `docs/research/thi_nghiem/` của Aspectra-core.
- v4.10.16 theo ghi chú rà soát của nhóm (17 điểm):
  - 1.1.2, 1.5 chuyển sang gạch đầu dòng; 1.1.4 viết lại theo số liệu của bài báo bộ dữ liệu [4] (khoảng 36 token, khoảng ba nhãn mỗi bình luận; phân tích cảm xúc thông thường chưa đủ) và của 7.3.2 (24,5% bình luận vừa khen vừa chê). Bỏ câu so sánh với thời trang, thực phẩm vì không có nguồn.
  - 1.3 bỏ phần "Ngoài phạm vi"; hai chỗ dẫn "ngoài phạm vi (mục 1.3)" đổi sang Bảng 8.1.
  - 1.4.2 viết lại theo kết quả và so với cái đã có (7.3.1 - 7.3.4).
  - 2.1.2 thêm công thức (2.1) - (2.4): P, R, F1; F1 khía cạnh; macro F1 cảm xúc 30 cặp; F1 có điều kiện. Softmax và nhiệt độ thành (2.5), (2.6). Mọi công thức (9) đặt trong bảng 2 cột không viền.
  - Tiêu đề của cả 111 bảng chuyển lên trên bảng; tiêu đề hình giữ ở dưới.
  - 4.2.2 bỏ câu nối với thí nghiệm và cột "Phụ thuộc danh mục mô phỏng"; bỏ Thách thức 4 (4.2.3), 4.4 sửa theo.
  - **Quyết định của Duy (14/12): không ghi giai đoạn trong mọi bảng.** Bỏ cột GĐ ở Bảng 4.6, 5.20, 5.57; bỏ nhãn "(Giai đoạn 2)", "(GĐ2)" trong ô bảng và tiêu đề bảng; chỗ cần thì ghi "chức năng chưa hiện thực" hoặc "Chưa đặc tả". Văn bản ngoài bảng vẫn dùng Giai đoạn 1/2 để phân định phạm vi.
  - Chương 8: 8.1 thêm đoạn "Phạm vi yêu cầu" (27 chức năng, 7 phi chức năng, 9 dữ liệu; 19 chức năng đã hiện thực); 8.2 thêm đoạn tám chức năng chuyển sang Giai đoạn 2; Bảng 8.2 thêm cột "Kết quả dự kiến".
  - Phụ lục A, D: thêm câu dẫn trước mỗi hình.
- v4.10.17: **Tài liệu tham khảo** (điểm 16) - kiểm từng mục trên mạng ngày 14/12/2026; bỏ mọi dấu (*) và câu "Các mục đánh dấu sao...".
  - Bổ sung tác giả đầy đủ, tên hội nghị/tạp chí, nơi tổ chức, tập, số, trang, DOI cho các bài khoa học; nguồn web có "(truy cập 14/12/2026)" (giữ 03/11 cho [57], 01/12 cho [70], [71]).
  - [1] đổi sang bản đăng IEEE TKDE 35(11), 2023; [2] sang bản đăng IJCNLP-AACL 2023 (tên bài đổi thành "A review of datasets for aspect-based sentiment analysis"); [38] sang bản đăng Int. J. Asian Language Processing, 2024.
  - [21] sửa tên tác giả (K. Q. Tran, Q. P.-M. Huynh, O. T.-H. Le, K. V. Nguyen, N. L.-T. Nguyen; bản cũ ghi sai và thiếu Kiet Van Nguyen).
  - [20] thay mục chung chung bằng bài BigSeller Blog 19/03/2025 về tính năng AI của Shopee (Lazada đã có [58], [59]).
  - [35] ghi lại thành báo cáo Category Management Report (1995) của The Partnering Group và ECR.
  - Chưa xác nhận đủ: [37] (không ghi tập/số), [6] (giữ "et al.").

## Việc còn mở
| Việc | Người | Ghi chú |
|---|---|---|
| **Phân tích lỗi theo nhóm** (mỉa mai, phủ định, khen chê lẫn lộn): kết quả cho 7.3.5 và gạch đầu dòng cuối ở 1.4.2 | Khoa → Claude | **Chờ kết quả**: cần tệp dự đoán của GP-1, GP-2 trên tập kiểm thử. `Test_predictions.csv` có sẵn là bản cũ, không dùng |
| Precision, recall, accuracy theo khía cạnh, TN-8, Bảng 7.8 (kiểm thử theo tình huống) | Khoa | Cùng tệp dự đoán ở trên |
| Nguồn Hình 3.1 (Shopee), 3.2 (Lazada): đường dẫn và ngày chụp | Huy | `Gui_Huy_14-12.md` |
| 3 ảnh Phụ lục D (MH-02, MH-03, MH-15) sau khi sửa dữ liệu mẫu; Lighthouse, kích thước gói JS | Huy | `Gui_Huy_09-12.md` |
| Đồng bộ lược đồ v4.10.12 (38/38), migration 0004; commit mã thí nghiệm; README nhom_a đổi Hình 7.1 → 7.2 | Duy | Aspectra-core vẫn ở commit 29676c8 (01/12) |
| Chương 6 hiện thực, 66 test case, kiểm thử tải NF-02, NF-07 | Duy | `Viec_Backend_09-12.md` |
| Mã huấn luyện, tệp dự đoán cho Bảng G.2; mã commit bản nộp (Bảng G.1) | Khoa, Duy | |
| Tóm tắt tiếng Việt và tiếng Anh, kết luận Chương 6, 7, 8.1, bảng đối chiếu 7.4 | Claude | Viết sau cùng |
| Số tài liệu đã xem ở mục 3.1 - 3.2 | Nhóm | |
| Duyệt lại 30 bình luận Nhóm A đã bị loại | Một thành viên | |
| Nếu thêm tài liệu mới: kiểm trên mạng trước, ghi ngày truy cập | Người thêm | Giữ cách ghi của v4.10.17 |
