# Hiện thực Backend - cho mục 6.1 (18/12/2026)

Viết theo mục 5 và các quy ước viết của `Viec_Backend_09-12.md`. Số liệu lấy từ mã nguồn nhánh `main`, commit `9988e3f`. Ba ảnh đề xuất (nhóm tự chụp): `be_openapi.png` (trang `/api/v1/docs`), `be_pytest.png` (kết quả `pytest`, 215 test đạt), `be_locust_100.png` (báo cáo Locust mức 100 người dùng, `ket_qua_tai_18-12-2026/sau_sua_bam/u100.html`).

---

## Kiến trúc chung

Backend viết bằng FastAPI trên Python 3.12, chia ba tầng như mục 5.3.4. Tầng router nhận yêu cầu, kiểm dữ liệu vào theo kiểu khai báo (Pydantic) và kiểm quyền. Tầng service chứa quy tắc nghiệp vụ và chuyển trạng thái. Tầng repository là nơi duy nhất viết truy vấn SQLAlchemy. Mọi truy cập cơ sở dữ liệu đều bất đồng bộ (SQLAlchemy 2 với psycopg 3), nên một tiến trình phục vụ được nhiều yêu cầu cùng lúc mà không cần nhiều luồng. Mã Backend gồm khoảng 7.900 dòng; bộ kiểm thử khoảng 4.600 dòng.

Toàn bộ 56 điểm cuối của Bảng 5.56 và Bảng C.1 nằm dưới tiền tố `/api/v1`. Mọi lỗi trả về cùng một cấu trúc `{error: {code, message, fields}}`, với thông điệp tiếng Việt và mã ở Bảng C.2; lỗi kiểm dữ liệu chỉ rõ trường sai trong `fields`. FastAPI sinh tài liệu OpenAPI từ chính mã nguồn (Hình be_openapi). Frontend sinh kiểu TypeScript từ tài liệu này bằng `openapi-typescript`, nên khi Backend đổi tên một trường thì lỗi hiện ra ngay lúc biên dịch Frontend, không phải lúc chạy.

Xác thực dùng JWT ký HS256. Mỗi token gắn với một phiên trong bảng `auth_sessions`, và mỗi yêu cầu đều kiểm phiên còn hạn, chưa bị thu hồi, tài khoản chưa bị khóa. Nhờ vậy đăng xuất (TC-27) và khóa tài khoản (TC-55) có hiệu lực ngay, thay vì chờ token hết hạn như khi chỉ dùng JWT thuần. Mật khẩu băm bằng Argon2id (64 MiB, 3 vòng lặp). Quyền được khai báo ở từng điểm cuối theo vai trò; một kiểm thử gọi toàn bộ 57 điểm cuối với cả 5 vai trò và khi không có token để đối chiếu với cột tác nhân của Bảng 5.56 và C.1 (NF-04, mục 7.4).

Lược đồ cơ sở dữ liệu được quản lý bằng Alembic qua bốn migration viết tay: bản đầu đúng bằng `schema.sql` của mục 5.3.5, ba bản sau thêm bảng theo dõi mô hình, lịch chạy batch, hoàn tiền và thông tin sản phẩm. Một kiểm thử so lược đồ sau khi chạy hết migration với `schema.sql` qua `pg_dump`, nên migration và thiết kế không thể lệch nhau mà không bị phát hiện. Hệ thống chạy trong Docker Compose; Backend tự chạy migration mỗi khi khởi động (NF-05).

Mỗi lần đẩy mã, CI chạy ba việc song song: sinh lại `schema.sql` từ đặc tả lược đồ và so với bản đã lưu, kiểm thử gói AI dùng chung, và kiểm thử Backend trên PostgreSQL 16 thật. **Khó khăn:** việc sinh lại lược đồ ra tệp khác bản trong báo cáo dù nội dung bảng giống nhau → hai bản sắp thứ tự bảng khác nhau (`batch_schedule` đứng cuối và đứng sau `analysis_runs`) → thống nhất thứ tự trong công cụ sinh → từ đó mọi thay đổi lược đồ đều qua đúng một nguồn.

## Nạp dữ liệu (`CatalogLoader`)

`CatalogLoader` chạy một lần khi cài đặt, qua lệnh `python -m app.cli load-catalog`. Trước khi ghi, lệnh kiểm cột bắt buộc, kiểu dữ liệu, số sao 1..5 và `source_ref` không trùng, rồi in số dòng đã nạp và số dòng bị loại kèm lý do. Kết quả trên bộ dữ liệu của mục 5.2.6: 10 hãng, 30 sản phẩm (8 sản phẩm Nhóm A, 22 sản phẩm Nhóm B), 8.812 đánh giá với `source = visfd` (298 của Nhóm A sau rà soát, 8.514 của Nhóm B), 0 dòng bị loại. 2.310 bình luận nhắc tên máy thật không có trong tệp gán nên không được nạp. Lệnh chạy lại được mà không nạp trùng đánh giá và không ghi đè tồn kho đã thay đổi. Lệnh `seed-reference` nạp mười khía cạnh và bảng `aspect_priors`; tỉ lệ khen và chê nền tính từ tập Train, C = 8.

## C1-C4: Danh mục, trang chi tiết, đánh giá, gợi ý theo khía cạnh

Mọi số liệu khía cạnh mà người mua thấy đều đọc từ **lượt batch đã công bố**, không từ kết quả mới nhất. Nhờ vậy một lượt đang chạy hoặc một lượt chạy lại toàn bộ đang chờ duyệt không làm số liệu trên cửa hàng nhảy giữa chừng. Trang chi tiết trả đủ mười khía cạnh, mỗi khía cạnh có số lượt khen, chê, trung tính, số lượt nhắc và cờ đủ dữ liệu (n ≥ 8). Sản phẩm chưa có đánh giá vẫn trả đủ khung, không chia cho không (TC-05 đến TC-07). Danh sách đánh giá lọc theo khía cạnh và cực, chỉ tính nhãn có độ tin cậy từ τ trở lên như thống kê (TC-09, TC-10).

Điểm gợi ý dùng công thức làm mịn Bayes của mục 5.3.6, đặt ở một chỗ duy nhất (`ScoringService`) để batch, trang sản phẩm và gợi ý cho cùng một con số. Năm bộ số liệu Pin của TC-11 ra đúng 56,2%; 61,1%; 83,9%; 92,1%; 56,4%. Điểm tổng hợp là trung bình điểm làm mịn của các khía cạnh được chọn (TC-13). Câu giải thích được sinh từ chính số liệu của ô, ví dụ "95% đánh giá khen pin trên 100 lượt nhắc" (TC-14); khía cạnh dưới 8 lượt nhắc được nêu tên kèm số lượt nhắc (TC-66).

## A1, A2: Phân tích tức thời và phân tích theo batch

**Phân tích tức thời** (`POST /analyze`) dùng chung gói `aspectra_ml` với phần huấn luyện, gồm chuẩn hóa, thay teencode, tách từ VnCoreNLP và lớp `AcsaPredictor`, nên văn bản lúc phục vụ được xử lý giống hệt lúc huấn luyện. Khi chưa có mô hình thật, Backend dùng mô hình giả cùng giao diện `AcsaPredictor.predict`, để Frontend và Backend làm song song với phần AI. Điểm cuối không lưu gì (TC-21), giới hạn 10 lượt mỗi phút cho mỗi địa chỉ (TC-19) và trả thời gian suy luận trong tiêu đề `Server-Timing`.

**Khó khăn - tiến trình không thoát:** sau khi gọi `/analyze`, cả bộ kiểm thử lẫn uvicorn không thoát khi dừng → máy ảo Java của VnCoreNLP được khởi động từ luồng phụ và giữ tiến trình lại lúc tắt → không hủy máy ảo khi thoát và chạy luồng phụ ở chế độ daemon; thêm kiểm thử chạy một tiến trình con và kiểm tiến trình đó thoát được → không còn treo.

**Khó khăn - giới hạn lượt dùng chung:** khi Backend đứng sau máy chủ web của Frontend, mọi người dùng hiện cùng một địa chỉ, nên cả hệ thống chỉ có chung 10 lượt `/analyze` mỗi phút → Backend chỉ thấy địa chỉ của máy chủ web → đọc địa chỉ thật từ tiêu đề `X-Forwarded-For`, nhưng chỉ tin tiêu đề này khi yêu cầu đến từ mạng nội bộ của Docker Compose, để người ngoài không giả được địa chỉ.

**Phân tích theo batch** chạy như một tác vụ nền trong cùng tiến trình với API, dùng chung mô hình đã nạp (mục 5.3.1). Chỉ tiến trình giữ được khóa advisory của PostgreSQL mới đọc lịch và chạy lượt, nên không bao giờ có hai lượt chạy cùng lúc. Khi khởi động, lượt còn ở trạng thái `running` do tiến trình trước bị dừng đột ngột được chuyển sang `failed`. Mỗi lượt xử lý theo nhóm 16 đánh giá; mô hình chạy ở luồng phụ, và giữa hai nhóm tác vụ nhường lại vòng lặp sự kiện, nên API vẫn phản hồi trong lúc batch chạy. Lượt theo lịch chỉ xử lý đánh giá mới và công bố ngay; lượt chạy lại toàn bộ dừng ở `pending_publish` chờ duyệt (UC23). Lỗi giữa chừng đưa lượt về `failed`, giao diện vẫn đọc lượt đã công bố trước đó. Lịch chạy (bật hoặc tắt, chu kỳ, giờ chạy) do quản trị viên đặt; lượt theo lịch bị bỏ qua và ghi vào nhật ký khi còn một lượt chạy lại toàn bộ đang chờ công bố (TC-62).

Cuối mỗi lượt, `ModelMonitor` tính bảy chỉ số của Bảng 5.55, so với giá trị nền và ngưỡng trong cấu hình, rồi ghi vào `run_metrics` (TC-60, TC-61). Phát hiện bất thường dùng IQR hai tầng **tính riêng cho từng nhóm dữ liệu** A và B: bình luận Nhóm B được gán ngẫu nhiên cho sản phẩm nên điểm chê dồn sát trung bình, và nếu gộp chung thì hàng rào bị thu hẹp, gắn cờ sai cho sản phẩm Nhóm A.

## C8-C11: Giỏ hàng, đặt hàng, thanh toán, hủy đơn

Đặt hàng chạy trong một giao dịch: khóa các dòng sản phẩm bằng `SELECT ... FOR UPDATE` theo thứ tự mã sản phẩm (để hai đơn không khóa chéo nhau), kiểm tồn kho, trừ tồn, ghi `inventory_movements`, lưu tên và đơn giá lúc đặt vào `order_items`, tạo bản ghi thanh toán. Ngoài đặt từ giỏ, `POST /orders` nhận danh sách `items` cho Mua ngay và Đặt lại đơn hàng mà không đọc hay xóa giỏ (TC-64).

**Khó khăn - hai người mua chiếc cuối cùng:** nếu đọc tồn kho rồi mới trừ, hai yêu cầu đến cùng lúc đều thấy còn hàng và cùng thành công → đọc tồn kho không khóa → khóa dòng sản phẩm trước khi đọc → TC-33 đạt khi gửi đồng thời thật trên hai kết nối cơ sở dữ liệu, và trong phép thử 50 người cùng đặt 10 chiếc cuối, cả 5 lần đều đúng 10 đơn thành công, tồn kho về 0 (NF-07, mục 7.2).

**Khó khăn - bấm gửi hai lần:** mạng chậm khiến người mua gửi lại, tạo hai đơn → yêu cầu không có định danh → mỗi lần đặt mang một `Idempotency-Key`, có ràng buộc duy nhất theo người mua trong cơ sở dữ liệu; yêu cầu lặp trả lại đơn đã tạo → TC-34 đạt cả khi gửi tuần tự lẫn khi 5 yêu cầu cùng khóa đến đồng thời.

Thanh toán đi qua giao diện `PaymentProvider` với hai lớp `CodProvider` và `MockOnlineProvider`; hệ thống không gọi cổng thanh toán thật. Đơn trực tuyến chờ ở `pending_payment` với trang thanh toán có số tiền và mã QR; xác nhận hoặc hủy giao dịch chuyển đơn sang chờ xác nhận hoặc đã hủy kèm hoàn tồn kho (TC-35, TC-36). Bản ghi thanh toán bị khóa khi xử lý và có chỉ mục duy nhất một phần, nên năm lần xác nhận đồng thời chỉ một lần thành công (TC-37, NF-07). Người mua hủy được đơn khi còn chờ xác nhận; tồn kho được hoàn và lịch sử trạng thái thêm một dòng (TC-38).

## C6: Đánh giá sau mua và xác nhận khía cạnh

Người mua chỉ viết được đánh giá cho dòng đơn của chính mình khi đơn đã giao, mỗi dòng một lần (TC-44 đến TC-46). Hệ thống gọi mô hình **trước** khi lưu, nên nếu mô hình lỗi thì không có đánh giá nào được lưu dở mà người mua không viết lại được. Kết quả phân tích hiện ngay cho người viết, nhưng số liệu công khai chỉ đổi ở lượt batch kế tiếp (TC-47). Người viết xác nhận hoặc sửa khía cạnh một lần (TC-48, TC-49); phần này lưu riêng trong `review_aspect_feedback` cùng nhãn và độ tin cậy của mô hình lúc đó, không sửa nhãn của mô hình, và là nguồn của chỉ số `author_correction_rate`.

## B1, B2, B6, B7, B8: Khu nhân viên

**Bảng điều khiển phản hồi** (UC12) đếm lại số liệu từ nhãn của lượt đã công bố theo khoảng thời gian và hãng, rồi làm mịn bằng cùng công thức; với khoảng "toàn bộ", kết quả trùng bảng tổng hợp của lượt (TC-50). **Khó khăn:** bình luận UIT-ViSFD được đăng từ 12/2016 đến 08/2020, nên lọc "7, 30, 90 ngày trước hôm nay" luôn rỗng → các khoảng được tính lùi từ ngày đăng mới nhất trong dữ liệu (không quá hôm nay), và phản hồi trả kèm mốc này để giao diện ghi "tính đến ngày ...". Khi đã có đánh giá người mua viết trong hệ thống, mốc này là hôm nay.

**Tra cứu đánh giá** (UC16) trả mọi nhãn của lượt đã công bố, kể cả nhãn dưới τ có đánh dấu chờ xác nhận; ba bộ lọc khía cạnh, cực và độ tin cậy phải đúng trên **cùng một nhãn** (TC-54). Phần đơn liên quan trả mã đơn, trạng thái, ngày giao, thanh toán và sản phẩm, không có thông tin người nhận.

**Sản phẩm và tồn kho** (UC15): điều chỉnh tồn kho (nhập hàng, kiểm kê, hư hỏng) khóa dòng sản phẩm giống lúc đặt hàng, nên một lần ghi hư hỏng đúng lúc có người đặt chiếc cuối không làm tồn kho âm; mỗi lần điều chỉnh có một dòng lịch sử kèm người thực hiện (TC-51 đến TC-53).

**Xử lý đơn** (UC28) chỉ cho đi bước hợp lệ kế tiếp của Hình 5.23 (TC-41). Đơn COD chuyển sang đã giao thì thanh toán thành công và mở quyền viết đánh giá (TC-42). Đơn đã thanh toán trực tuyến bị hủy thì thanh toán sang `refund_pending`; nhân viên đánh dấu đã hoàn tiền một lần, kèm người thực hiện, thời điểm và ghi chú (TC-65).

## S1, S2, S5: Tài khoản, nhật ký thao tác, mô hình

Quản trị viên tạo tài khoản nhân viên với mật khẩu ban đầu, đổi vai trò, khóa hoặc mở khóa; khóa tài khoản thu hồi mọi phiên đang mở (TC-55). Mọi thao tác quản trị ghi `audit_logs`; bảng này chỉ thêm dòng nhờ trigger trong cơ sở dữ liệu chặn sửa, xóa và truncate. Trang mô hình (UC20) hiển thị các phiên bản, chỉ số kiểm thử do script huấn luyện ghi vào `model_versions.metrics`, chuỗi chỉ số theo dõi qua các lượt, số đánh giá có phần người viết sửa so với mốc 780 và số ngày từ lần huấn luyện trước.

Duyệt mô hình mới (UC22) đặt ứng viên làm mô hình đang hoạt động, chuyển mô hình cũ sang ngừng dùng và tạo một lượt chạy lại toàn bộ; số liệu công khai vẫn là của lượt cũ cho tới điểm duyệt thứ hai (TC-57). Điểm duyệt thứ hai (UC23) hiển thị báo cáo khác biệt và bắt kiểm mẫu khi tỉ lệ đảo cực vượt 3% (TC-58, TC-59). Nếu lượt chạy lại bị từ chối hoặc kết thúc `failed`, mô hình của lượt đang công bố được dùng lại và mô hình mới chuyển sang ngừng dùng, để phân tích mới luôn dùng cùng mô hình với số liệu công khai. Phiên bản đã ngừng dùng có thể khôi phục thành ứng viên và đi lại đủ hai điểm duyệt.

## Khó khăn phát hiện khi kiểm thử tải

Kiểm thử tải (mục 7.2) cho thấy ở mức 200 người dùng, đăng nhập mất tới 9 giây và các điểm cuối khác có P99 1,2-2 giây → kiểm mật khẩu Argon2id (cố ý chậm, khoảng 50-100 ms CPU mỗi lần) chạy trực tiếp trong hàm bất đồng bộ nên chặn vòng lặp sự kiện, mọi yêu cầu khác phải chờ → chuyển băm và kiểm mật khẩu sang luồng phụ (thư viện nhả khóa GIL khi băm nên các luồng chạy song song thật), thêm kiểm thử bảo đảm việc băm không chạy trên luồng của vòng lặp → ở mức 100 người dùng P95 giảm từ 87 ms xuống 61 ms. Lỗi này không lộ ra trong kiểm thử chức năng, vì mỗi kiểm thử chỉ có một yêu cầu tại một thời điểm. Ở mức 200, giới hạn còn lại là một tiến trình Backend dùng hết một nhân CPU (khoảng 125 yêu cầu mỗi giây); NF-02 chỉ yêu cầu mức 100 nên nhóm giữ một tiến trình như thiết kế.

## Kiểm thử của phần Backend

Bộ kiểm thử Backend gồm 215 kiểm thử, chạy trong khoảng 55 giây (Hình be_pytest); gói AI dùng chung có thêm 39 kiểm thử. Kiểm thử tích hợp chạy trên PostgreSQL 16 thật: mỗi lượt chạy tạo một cơ sở dữ liệu tạm bằng chính các migration triển khai, mỗi kiểm thử chạy trong một giao dịch rồi hoàn tác. Riêng các kiểm thử đồng thời dùng kết nối thật để khóa dòng và ràng buộc duy nhất có tác dụng như khi vận hành. Mỗi test case của Bảng 5.58-5.62 có ít nhất một kiểm thử mang đúng mã trong tên, ví dụ `test_tc33_two_buyers_one_last_unit`; kết quả ở mục 6.2.
