# Kết quả AI đã xác minh
## Mục 6.1 và Bảng 5.50
Dev dùng để chọn cấu hình. GP-1 chọn LinearSVC, C=1, bật teencode. GP-2 dùng vinai/phobert-base-v2, VnCoreNLP, từ điển phục dựng 27 mục, LR 5e-5, trọng số nghịch đảo chặn trần 10, AdamW, weight decay 0,01, batch 16, đầu vào 160 token. Chạy đủ 12 epoch và giữ checkpoint có macro F1 cảm xúc 30 cặp Dev cao nhất. Seed 42/100/2026 lần lượt chọn epoch 8/11/10. Trung bình điểm tốt nhất từ 64,24% (8 epoch) lên 65,67% (12 epoch). Chi tiết trong dev_runs.csv, Bang_6_1.csv và dev_curve_12ep.csv.
## Bảng 7.1 — Test trên 2.224 bình luận

| Model | Seed | F1 khía cạnh 10 | F1 khía cạnh 11 | F1 30 cặp | F1 có điều kiện |
|---|---:|---:|---:|---:|---:|
| GP-2 | 42 | 86.70 | 83.23 | 67.54 | 82.19 |
| GP-2 | 100 | 88.21 | 85.27 | 69.57 | 82.33 |
| GP-2 | 2026 | 87.93 | 84.77 | 67.58 | 81.96 |
| GP-1 | 42 | 73.72 | 70.64 | 46.06 | 67.03 |
| ViSoBERT | 42 | 88.10 | 84.97 | 66.63 | 81.43 |
| ViSoBERT | 100 | 88.36 | 84.80 | 67.00 | 81.43 |
| ViSoBERT | 2026 | 86.58 | 83.24 | 64.94 | 81.05 |

## Bảng 7.3 — tập con từ điển 27 mục
Trung bình ba seed. Cùng danh sách bình luận ở mỗi model.

| model | seed | subset | n | f1_aspect | f1_sent30 |
|---|---|---|---|---|---|
| GP-2 | 42 | co | 1082 | 85.93 | 66.19 |
| GP-2 | 42 | khong | 1142 | 87.23 | 66.79 |
| GP-2 | 100 | co | 1082 | 87.97 | 67.88 |
| GP-2 | 100 | khong | 1142 | 88.14 | 69.3 |
| GP-2 | 2026 | co | 1082 | 87.89 | 67.05 |
| GP-2 | 2026 | khong | 1142 | 87.64 | 66.92 |
| ViSoBERT | 42 | co | 1082 | 86.84 | 65.03 |
| ViSoBERT | 42 | khong | 1142 | 89.36 | 67.29 |
| ViSoBERT | 100 | co | 1082 | 87.63 | 64.66 |
| ViSoBERT | 100 | khong | 1142 | 88.9 | 67.17 |
| ViSoBERT | 2026 | co | 1082 | 85.85 | 64.61 |
| ViSoBERT | 2026 | khong | 1142 | 87.01 | 64.46 |

## Kiểm định ghép cặp theo bình luận
Chênh lệch tính theo điểm phần trăm, seed 42, 1.000 mẫu có hoàn lại. Các khoảng là khoảng phân vị 95%. Xem thêm bootstrap_ci.csv cho từng khía cạnh GP-2 trừ GP-1.

| comparison | metric | aspect | delta_mean | ci_low | ci_high | n_resamples |
|---|---|---|---|---|---|---|
| GP-2 minus GP-1 | f1_aspect10 | all | 12.95 | 10.62 | 15.09 | 1000 |
| GP-2 minus GP-1 | f1_sent30 | all | 21.38 | 19.08 | 23.67 | 1000 |
| GP-2 minus ViSoBERT | f1_aspect10 | all | -1.37 | -3.04 | 0.19 | 1000 |
| GP-2 minus ViSoBERT | f1_sent30 | all | 0.91 | -0.95 | 2.99 | 1000 |

## Các bảng còn lại
Bảng 7.2 dùng per_aspect_f1.csv (F1 phát hiện khía cạnh). Nhiệt độ học trên Dev, ECE trong test_results.csv đo trên Test. Bảng 6.2 dùng tau_sweep_dev.csv. Với seed 42, ngưỡng đề xuất 0,95 đạt precision giữ lại 91,24% trên Dev và đưa 57,84% nhãn dự đoán Test vào rà soát.
## TN-7 — Đường cong học (mục 5.3.6 và QT-04)

GP-2 dùng PhoBERT-base-v2, seed 42. Ba tập con Train lồng nhau. Mỗi dòng lấy checkpoint có macro F1 cảm xúc 30 cặp cao nhất trên Dev trong tối đa 12 epoch. Mốc 100% dùng lại TN-3.

| Tỉ lệ Train | Số bình luận | Epoch tốt nhất | F1 khía cạnh 10 nhãn (%) | Macro F1 cảm xúc 30 cặp (%) |
|---|---:|---:|---:|---:|
| 25% | 1.946 | 12 | 80,02 | 54,26 |
| 50% | 3.893 | 12 | 87,63 | 63,03 |
| 75% | 5.840 | 12 | 87,60 | 65,26 |
| 100% | 7.786 | 8 | 86,14 | 65,24 |

![Đường cong học trên Dev, seed 42](learning_curve.png)

Từ 75% lên 100% Train, nhóm bổ sung 1.946 bình luận. Ngoại suy tuyến tính theo đoạn cuối cho 780 bình luận tiếp theo: 780 × (65,235961 − 65,263303) / 1.946 ≈ −0,01 điểm phần trăm. Ở seed 42, điểm gần như đi ngang quanh mức toàn bộ Train. Đề xuất giữ mốc 780 đánh giá có phần người viết sửa để kích hoạt đánh giá lại. Tác động trên phản hồi thực tế cần đo riêng vì phân phối có thể khác UIT-ViSFD. Số liệu chi tiết nằm trong `learning_curve.csv`.


## A1–A3 · Chọn cấu hình trên Dev
Thử lần lượt LR ở trọng số inverse, rồi chiến lược trọng số ở LR thắng, cuối cùng bật/tắt teencode. Macro F1 30 cặp seed 42 lần lượt là 60,75 / 62,40 / 63,89% cho LR 2e-5 / 3e-5 / 5e-5; inverse / capped / sqrt đạt 63,89 / 65,24 / 63,13%. Bật 27 mục đạt 65,24%, tắt đạt 64,56%. Thiếu từ điển gốc 43 mục. GP-1 LinearSVC đạt 44,98%, LR tốt nhất C=10 đạt 44,42%. Chi tiết trong dev_runs.csv. Không dùng dừng sớm.

## NF-01 · Bảng 7.1 và Phụ lục D
Ngưỡng theo Word: macro F1 khía cạnh ≥80% và macro F1 cảm xúc ≥70%. PhoBERT trung bình ba seed đạt 87,62% và 68,23%. Seed 42 triển khai đạt 86,70% và 67,54%. Đạt điều kiện khía cạnh, còn thiếu 1,77 điểm phần trăm cảm xúc theo trung bình và 2,46 điểm theo seed triển khai. F1 có điều kiện là chỉ số phụ.
## A4–A5 · Hiệu chuẩn và môi trường
T seed 42 = 0,954403; trung bình GP-2 ba seed = 1,068466. OTHERS dùng sigmoid với ngưỡng 0,5. Mức τ = 0,95 được đề xuất dựa trên mục tiêu thực nghiệm precision giữ lại ≥90% trên Dev. PyTorch 2.14.1+cu130, Tesla T4, Transformers 4.48.3, VnCoreNLP 1.2. GP-1 dùng Python 3.12.14, scikit-learn 1.8.0. Thời gian fit TF-IDF và 11 đầu GP-1 thắng là 1,85 giây, chưa kể tách từ. Python Colab chính xác và RAM của từng lượt train chưa được lưu. Thời gian GP-2 tính bằng tổng thời gian train + Dev từng epoch, chưa kể khởi tạo hay ghi checkpoint:

| seed | seconds |
|---|---|
| 42 | 1015.34 |
| 100 | 1020.22 |
| 2026 | 1016.15 |
## B1/B3 · So sánh mô hình
Macro F1 30 cặp của ViSoBERT tái huấn luyện là 66,19 ± 1,09%; PhoBERT là 68,23 ± 1,16%. Trên tập con có teencode hai mô hình lần lượt đạt 64,76% và 67,04%. Bootstrap seed 42 cho chênh lệch PhoBERT trừ ViSoBERT có CI 95% chứa 0. Kết quả của ba checkpoint ViSoBERT mới được ghi riêng với phép đo cũ trong Word.
## B2 · Kiểm thử tình huống (một phần)
Đếm độ dài PhoBERT sau tiền xử lý, gồm token đặc biệt, trước cắt. Toàn bộ Test có 3 bình luận dài hơn 160 token và 27 bình luận có nhãn thật STORAGE. Đã dùng toàn bộ; TH-10 không đạt 20 mẫu và có độ bất định cao. F1 trong bảng dùng cùng tập nhãn cố định như TN-4. Các câu và kết quả có tại checklist_cases.csv và TN6_subset_results.csv. 2.653 lỗi GP-2 có trong bảng chờ phân nhóm; TH-01–09 chờ Bảng 5.53 và hai người gán nhãn câu tự viết/sửa. Chưa báo tỉ lệ đồng thuận hoặc tỉ lệ đúng của các tình huống này.

| situation | scope | n_cases | model | f1_aspect10 | f1_aspect11 | f1_sent30 | f1_cond |
|---|---|---|---|---|---|---|---|
| TH-10 | full | 3 | GP-1 | 64.33 | 63.03 | 16.67 | 48.89 |
| TH-10 | full | 3 | GP-2 | 78.0 | 76.97 | 30.0 | 66.67 |
| TH-11 | full | 27 | GP-1 | 78.57 | 71.42 | 42.9 | 80.72 |
| TH-11 | full | 27 | GP-2 | 81.36 | 73.96 | 55.63 | 83.07 |
## B5 · Bảng 5.55
Dữ liệu máy đọc nằm trong monitoring_baseline.json. Tỉ lệ OOV theo lượt từ Test sau VnCoreNLP là 2,59%. Số âm tiết ước lượng bằng cụm chữ/số tách bởi khoảng trắng hoặc dấu câu sau chuẩn hóa: trung bình 36,78, SD mẫu 20,52 trên Train. Tỉ lệ dưới τ trên Test là 57,84%, với mẫu số là số nhãn có đề cập được dự đoán. PSI dùng log tự nhiên và lấy max theo 10 khía cạnh; ca TC-61 làm tròn thành 0,194.
## B6 · MH-22, MH-23
Gói model_release có preprocessing, tokenizer, cấu hình encoder, mã AcsaPredictor và bộ tách từ. Cần thêm đúng file phobert_5e-05_capped_10.0_tc1_seed42_12ep_best.pt rồi chạy verify_release.py để xác minh end-to-end và đo latency CPU GP-2. Số tại model_versions lấy từ seed 42. Latency GP-1 ghi riêng trong latency_cpu.csv (Java khởi động theo từng bình luận); không so thời gian trực tiếp giữa hai máy khác nhau.
## C1/C2 · Nếu được giao
Gộp ba phân tập, xét toàn bộ 18,186,291 cặp bình luận khác nhau có cùng mức sao. Có 5,662,650 cặp khác cực ở ít nhất một khía cạnh cùng xuất hiện, tương ứng 31.14%. Cặp không cùng nhắc khía cạnh nào vẫn thuộc mẫu số. Mỗi hồ sơ chỉ gồm các cặp khía cạnh#cực. Histogram ghi số bình luận cho từng số lượng khía cạnh.

C1 có bảng và hình. C2 cần groupA_auto.csv hoặc ánh xạ tương đương giữa dòng máy và chỉ số bình luận, cùng quy tắc gộp tiêu chí.

## Tái tính
Chạy python eval_f1.py predictions/GP2_test_42.npz; python bootstrap.py predictions/GP2_test_42.npz predictions/ViSoBERT_test_42.npz; python psi.py. Các lịch sử theo epoch trong nhat_ky/. Không ghi lại commit lịch sử nếu không xác minh được. GP-1 bổ sung xác suất hậu hiệu chuẩn từ margin LinearSVC trên Dev; đã kiểm tra nhãn argmax khớp nhãn lưu cho toàn bộ Dev và Test.

## Đối chiếu báo cáo v4.10.9
Bảng 5.53 đã tìm thấy. Bộ câu dự thảo TH-01–09 và hai phiếu độc lập nằm trong TN6_phieu/. Chờ nhãn người thật. Bảng Test chính dùng điều kiện gold>0 theo mục 2.1.2, giữ lớp dự đoán vắng khi tính FN. Cột F1 phụ trong log lịch sử, Dev và bảng tập con TN6 chưa đồng bộ; không trích các cột đó như số đã hiệu chỉnh. F1 chính và lựa chọn checkpoint giữ nguyên. τ=0,80 trong báo cáo là lựa chọn cũ, τ=0,95 trong gói là đề xuất mới cần nhóm chốt trước triển khai.
