# Kết quả kiểm thử chức năng - cho mục 6.2 (18/12/2026)

Theo mẫu ở mục 3.2 của `Viec_Backend_09-12.md`. Đối chiếu Bảng 5.58 đến 5.62 của báo cáo v4.10.17 (66 test case).

## Môi trường kiểm thử
- Máy: Intel Core i5-9300H (4 nhân, 8 luồng, 2,40 GHz), RAM 16 GB, Arch Linux (nhân 7.3.5).
- Python 3.12.16; PostgreSQL 16.16.
- Docker Compose: chỉ CSDL chạy trong container (`postgres:16`); pytest chạy trên máy, gọi ứng dụng FastAPI qua `httpx.AsyncClient` (không qua mạng).
- Mỗi lượt kiểm thử dùng một CSDL tạm được tạo bằng `alembic upgrade head` (đúng lược đồ triển khai), xóa sau khi xong. Mỗi test chạy trong một giao dịch và được hoàn tác. Riêng các test đồng thời (TC-33, TC-34 gửi lặp đồng thời) dùng một CSDL tạm khác với kết nối thật, để `SELECT ... FOR UPDATE` và ràng buộc duy nhất có tác dụng thật.
- Mô hình: **mô hình giả** (`StubPredictor` của gói `aspectra_ml`, cùng giao diện `AcsaPredictor.predict`) cho `/analyze`; các test batch dùng mô hình giả đọc nhãn ghi sẵn trong văn bản để có số liệu biết trước.
- Lệnh chạy:
  - Backend: `cd backend && pytest -q -p no:warnings` (cần service `db` đang chạy).
  - Gói AI dùng chung: `cd ml && pytest -q -p no:warnings`.
- Thời gian chạy toàn bộ: Backend **211 test, 54,9 giây** (sau khi sửa lỗi băm mật khẩu ở dưới: 212 test, 56,6 giây, toàn bộ đạt); `ml/` **39 test, 2,0 giây**. Toàn bộ đạt.
- Mã nguồn: nhánh `main`, commit gốc `a66b3b1` cộng các thay đổi chưa commit ngày 18/12. **Ghi mã commit cuối vào đây sau khi commit** (Phụ lục G cũng cần mã này).
- Log gốc: `ket_qua_pytest_backend_18-12-2026.txt`, `ket_qua_pytest_ml_18-12-2026.txt` (cùng thư mục).

## Tổng hợp
| Nhóm | Bảng | Số TC | Đạt | Không đạt | Chưa chạy |
|---|---|---|---|---|---|
| Mua sắm | 5.58 | 10 | 10 | 0 | 0 |
| Gợi ý | 5.59 | 7 | 7 | 0 | 0 |
| Phân tích và tài khoản | 5.60 | 12 | 12 | 0 | 0 |
| Mua bán và đánh giá sau mua | 5.61 | 21 | 21 | 0 | 0 |
| Quản trị | 5.62 | 16 | 16 | 0 | 0 |
| **Tổng** | | **66** | **66** | **0** | **0** |

- 3 TC kiểm thử đơn vị (TC-11, TC-13, TC-61 phần công thức PSI); 63 TC kiểm thử tích hợp. TC-61 có cả hai mức.
- Mỗi TC có ít nhất một test mang đúng mã trong tên (ví dụ `test_tc33_two_buyers_one_last_unit`). Một số test kiểm hai TC liền nhau (TC-05/06, TC-12/14, TC-35/37, TC-48/49, TC-58/59).
- Ngoài 66 TC, bộ test Backend có thêm 145 test cho trường hợp biên, phân quyền và kiểm tra dữ liệu đầu vào.
- **TC-17 phụ thuộc mô hình thật** (Bảng 5.60): hiện đạt với mô hình giả. Cần chạy lại với phiên bản PhoBERT đầu tiên khi có tệp mô hình, rồi ghi tên phiên bản vào đây.
- TC có phần giao diện (TC-03, 05, 06, 07, 10, 15, 16, 20): Backend kiểm phần API; phần hiển thị do Frontend kiểm.

## Chi tiết từng TC
| TC | Loại | Kết quả | Test | Ghi chú |
|---|---|---|---|---|
| TC-01 | tích hợp | Đạt | `test_catalog_api.py::test_tc01_search_by_name` | |
| TC-02 | tích hợp | Đạt | `test_tc02_brand_price_sort` | |
| TC-03 | tích hợp | Đạt | `test_tc03_no_match_is_empty_200` | Phần API; thông báo trên giao diện do Frontend kiểm |
| TC-04 | tích hợp | Đạt | `test_tc04_pagination` | 60 sản phẩm: 50 + 10, `total = 60`; `size = 51` → 422 |
| TC-05 | tích hợp | Đạt | `test_tc05_tc06_aspects_from_published_run` | Đủ 10 khía cạnh, đọc từ lượt đã công bố |
| TC-06 | tích hợp | Đạt | `test_tc05_tc06_aspects_from_published_run` | Màn hình 4 lượt nhắc → `enough_data = false` |
| TC-07 | tích hợp | Đạt | `test_tc07_new_product_without_reviews` | |
| TC-08 | tích hợp | Đạt | `test_tc08_unknown_product_404` | Kiểm cả `/products/999999` và `/products/999999/aspects` |
| TC-09 | tích hợp | Đạt | `test_tc09_reviews_by_aspect_and_polarity` | |
| TC-10 | tích hợp | Đạt | `test_tc10_no_matching_review` | Phần API; giữ bộ lọc trên giao diện do Frontend kiểm |
| TC-11 | đơn vị | Đạt | `test_scoring.py::test_tc11_smoothed_battery` (5 bộ) | 56,2; 61,1; 83,9; 92,1; 56,4 (%), sai lệch ≤ 0,1 điểm |
| TC-12 | tích hợp | Đạt | `test_tc12_tc14_ranking_and_explanation` | |
| TC-13 | đơn vị | Đạt | `test_tc13_composite_is_mean` | 0,80 và 0,60 → 0,70 |
| TC-14 | tích hợp | Đạt | `test_tc12_tc14_ranking_and_explanation` | Câu giải thích "95% đánh giá khen pin trên 100 lượt nhắc" |
| TC-15 | tích hợp | Đạt | `test_tc15_aspects_required_and_valid` (2 trường hợp) | Thiếu `aspects` và mã khía cạnh sai đều 422 |
| TC-16 | tích hợp | Đạt | `test_tc16_empty_price_range` | |
| TC-66 | tích hợp | Đạt | `test_tc66_thin_aspect_is_named` | |
| TC-17 | tích hợp | Đạt (mô hình giả) | `test_analyze.py::test_tc17_aspects_and_confidence`; `ml`: `test_tc17_tc20_examples` | Chờ chạy lại với mô hình thật; có kiểm tiêu đề `Server-Timing` |
| TC-18 | tích hợp | Đạt | `test_tc18_text_invalid` (3 trường hợp) | Chuỗi rỗng, toàn khoảng trắng, 1.001 ký tự; mô hình không được gọi |
| TC-19 | tích hợp | Đạt | `test_tc19_eleventh_request_429` | Có `Retry-After` |
| TC-20 | tích hợp | Đạt | `test_tc20_no_supported_aspect` | Phần API |
| TC-21 | tích hợp | Đạt | `test_tc21_nothing_stored` | |
| TC-22 | tích hợp | Đạt | `test_tc22_truncated_flag` | |
| TC-23 | tích hợp | Đạt | `test_batch.py::test_tc23_200_reviews_below_tau_not_counted` | 200 dòng `analysis_results`; 50 nhãn dưới τ không vào thống kê |
| TC-24 | tích hợp | Đạt | `test_auth.py::test_tc24_register_creates_buyer_with_hashed_password` | |
| TC-25 | tích hợp | Đạt | `test_tc25_duplicate_email` | |
| TC-26 | tích hợp | Đạt | `test_tc26_wrong_password_and_wrong_email_same_message` | Hai phản hồi giống hệt nhau |
| TC-27 | tích hợp | Đạt | `test_tc27_token_unusable_after_logout` | |
| TC-28 | tích hợp | Đạt | `test_tc28_missing_or_invalid_token` (2 trường hợp) | Thiếu token và token sai |
| TC-29 | tích hợp | Đạt | `test_shopping.py::test_tc29_cart_cannot_exceed_stock` | |
| TC-30 | tích hợp | Đạt | `test_tc30_cart_needs_login` | |
| TC-31 | tích hợp | Đạt | `test_tc31_cod_checkout` | Kiểm cả dòng `inventory_movements` và đơn giá không đổi khi giá sản phẩm đổi sau đó |
| TC-32 | tích hợp | Đạt | `test_tc32_empty_cart` | |
| TC-33 | tích hợp, đồng thời thật | Đạt | `test_tc33_two_buyers_one_last_unit` | Hai yêu cầu gửi cùng lúc (`asyncio.gather`, hai kết nối CSDL thật): một 201, một 409; tồn kho 0 |
| TC-34 | tích hợp | Đạt | `test_tc34_same_key_returns_same_order`, `test_tc34_concurrent_resend_same_key` | Kiểm cả gửi tuần tự và gửi đồng thời |
| TC-35 | tích hợp | Đạt | `test_tc35_tc37_online_payment_succeeds_once` | |
| TC-36 | tích hợp | Đạt | `test_tc36_online_payment_cancelled_restores_stock` | |
| TC-37 | tích hợp | Đạt | `test_tc35_tc37_online_payment_succeeds_once` | 409 `PAYMENT_ALREADY_PROCESSED`, vẫn một bản ghi `succeeded` |
| TC-38 | tích hợp | Đạt | `test_tc38_cancel_pending_confirmation` | |
| TC-39 | tích hợp | Đạt | `test_tc39_confirmed_order_cannot_be_cancelled` | Mẫu đề xuất kiểm đơn vị; Backend kiểm qua API, bao gồm luôn máy trạng thái |
| TC-40 | tích hợp | Đạt | `test_tc40_other_buyers_order_is_404` | |
| TC-41 | tích hợp | Đạt | `test_admin_orders.py::test_tc41_cannot_skip_steps` | Như TC-39 |
| TC-42 | tích hợp | Đạt | `test_tc42_cod_delivered_collects_cash_and_opens_reviews` | |
| TC-43 | tích hợp | Đạt | `test_tc43_only_sales_staff` | |
| TC-44 | tích hợp | Đạt | `test_reviews.py::test_tc44_review_saved_with_analysis` | |
| TC-45 | tích hợp | Đạt | `test_tc45_not_delivered` (4 trạng thái) | Chờ xác nhận, đã xác nhận, đang giao, đã hủy |
| TC-46 | tích hợp | Đạt | `test_tc46_second_review_rejected` | |
| TC-47 | tích hợp | Đạt | `test_tc47_new_review_in_next_batch` | |
| TC-64 | tích hợp | Đạt | `test_shopping.py::test_tc64_buy_now_leaves_cart` | |
| TC-65 | tích hợp | Đạt | `test_admin_orders.py::test_tc65_mark_refunded_once` | |
| TC-48 | tích hợp | Đạt | `test_reviews.py::test_tc48_tc49_feedback_once_and_apart_from_model` | `aspect_sentiments` không đổi |
| TC-49 | tích hợp | Đạt | `test_tc48_tc49_feedback_once_and_apart_from_model` | |
| TC-50 | tích hợp | Đạt | `test_dashboard.py::test_tc50_smoothed_negative_matches_hand_computation` | Ô Pin 6 chê / 10 lượt: (6 + 8 · 0,30) / 18 = 0,4667; với khoảng "toàn bộ", số liệu trùng `product_aspect_summary` |
| TC-51 | tích hợp | Đạt | `test_admin_products.py::test_tc51_discontinue` | |
| TC-52 | tích hợp | Đạt | `test_tc52_damage_cannot_go_negative` | |
| TC-53 | tích hợp | Đạt | `test_tc53_restock_with_actor` | |
| TC-54 | tích hợp | Đạt | `test_review_search.py::test_tc54_same_label_below_tau` | Có trường hợp bẫy: Pin khen + Camera chê dưới τ không được khớp |
| TC-55 | tích hợp | Đạt | `test_admin_users.py::test_tc55_lock_revokes_sessions_and_blocks_login` | |
| TC-56 | tích hợp | Đạt | `test_tc56_cs_agent_forbidden` | |
| TC-57 | tích hợp | Đạt | `test_admin_models.py::test_tc57_approve_keeps_public_figures_until_publish` | Số liệu công khai giữ nguyên cả khi lượt chạy lại đã xong, tới lúc duyệt công bố |
| TC-58 | tích hợp | Đạt | `test_admin_runs.py::test_tc58_tc59_sample_check_required_then_publish` | Tỉ lệ đảo cực 10% > 3% |
| TC-59 | tích hợp | Đạt | `test_tc58_tc59_sample_check_required_then_publish` | `/products/{id}/aspects` chuyển sang lượt mới (Pin 100/0 → 90/10) |
| TC-60 | tích hợp | Đạt | `test_monitor.py::test_tc60_author_correction_flag_and_monitoring_api` | value 0,20, threshold 0,15, flagged |
| TC-61 | đơn vị + tích hợp | Đạt | `test_tc61_psi_value`, `test_tc61_psi_through_batch` | PSI = 0,194 ± 0,001, không bật cờ |
| TC-62 | tích hợp | Đạt | `test_admin_runs.py::test_tc62_scheduled_run_skipped_while_pending_publish` | |
| TC-63 | tích hợp | Đạt | `test_tc63_invalid_interval_keeps_schedule_and_writes_no_audit` | |

## Lỗi phát hiện nhờ kiểm thử
- **Tiến trình không thoát sau khi chạy test (`/analyze`, TC-17 đến TC-22).** Hiện tượng: pytest chạy xong mọi test nhưng không thoát. Nguyên nhân: máy ảo Java của VnCoreNLP được khởi động từ luồng phụ ở lần gọi `/analyze` đầu tiên, và lúc tắt tiến trình chờ máy ảo này dừng. Lỗi này cũng làm uvicorn treo khi dừng ở môi trường thật. Cách sửa: không hủy máy ảo Java khi thoát, gắn luồng phụ dạng daemon; thêm test kiểm tiến trình thoát được.
- **Thứ tự bảng trong lược đồ sinh ra khác bản trong báo cáo (job kiểm lược đồ của CI).** Hiện tượng: `schema.sql` sinh lại khác bản đã commit. Nguyên nhân: `gen_sql.py` xếp `batch_schedule` cuối cùng, bản trên Project xếp sau `analysis_runs`. Cách sửa: đồng bộ thứ tự trong `gen_sql.py`; job CI từ đó so khớp mỗi lần đẩy code.
- **Đánh giá có ngày đăng ở tương lai lọt vào bộ lọc thời gian của bảng điều khiển (test bổ sung cho UC12, TC-50).** Hiện tượng: lọc "7 ngày" vẫn tính một đánh giá có ngày đăng sau mốc. Nguyên nhân: điều kiện chỉ có cận dưới. Cách sửa: chặn hai đầu khoảng thời gian; test đạt.
- **Thiếu kiểm một ý của TC-59 (phát hiện khi lập bảng này).** Test cũ kiểm trạng thái lượt đã công bố và đã thay thế, nhưng chưa kiểm `GET /products/{id}/aspects` trả số liệu của lượt mới. Đã bổ sung: trước khi công bố Pin là 100 khen / 0 chê (lượt cũ), sau khi công bố là 90 / 10 (lượt mới). Code đúng sẵn, test đạt.
- **Băm mật khẩu chặn cả Backend (kiểm thử tải NF-02, mục 7.2).** Hiện tượng: ở mức 200 người dùng, đăng nhập mất tới 9 giây và các endpoint khác có P99 1,2-2 giây. Nguyên nhân: kiểm mật khẩu argon2id (khoảng 50-100 ms CPU) được gọi trực tiếp trong hàm bất đồng bộ, chặn vòng lặp sự kiện. Cách sửa: băm và kiểm mật khẩu ở luồng phụ; thêm test `test_password_hashing_runs_off_the_event_loop`. Kết quả: ở mức 100 người dùng P95 giảm 87 → 61 ms. Lỗi này test chức năng không bắt được, vì mỗi test chỉ có một yêu cầu tại một thời điểm.
