ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH

**TRƯỜNG ĐẠI HỌC BÁCH KHOA**

KHOA KHOA HỌC VÀ KỸ THUẬT MÁY TÍNH

**BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH**

Học kỳ 261 - Giai đoạn 1

**ĐỀ TÀI**

**XÂY DỰNG HỆ THỐNG THƯƠNG MẠI ĐIỆN TỬ**

**CHO THIẾT BỊ ĐIỆN TỬ VỚI TÍNH NĂNG**

**GỢI Ý SẢN PHẨM THEO KHÍA CẠNH**

**Tên sản phẩm: ASPECTRA**

> **GVHD: PGS.TS Võ Thị Ngọc Châu**
>
> **Nhóm sinh viên:**
>
> Đỗ Minh Huy - MSSV: 2352374 - Frontend
>
> Trần Văn Duy - MSSV: 2352197 - Backend
>
> Tô Nguyên Khoa - MSSV: 2352586 - AI

Thành phố Hồ Chí Minh, \[tháng/năm\]

TÓM TẮT BÁO CÁO

*\[CẦN BỔ SUNG\] Viết sau cùng, khoảng 250–350 từ: bối cảnh, vấn đề, cách tiếp cận, kết quả chính đạt được ở Giai đoạn 1, và hướng tiếp theo.*

ABSTRACT

*\[CẦN BỔ SUNG\] Bản tiếng Anh của phần tóm tắt.*

MỤC LỤC

DANH MỤC TỪ VIẾT TẮT

| **Từ viết tắt** | **Nghĩa đầy đủ**                                                                           |
|-----------------|--------------------------------------------------------------------------------------------|
| ABSA            | Aspect-Based Sentiment Analysis - Phân tích cảm xúc theo khía cạnh                         |
| ACSA            | Aspect Category Sentiment Analysis - Phân tích cảm xúc theo danh mục khía cạnh             |
| API             | Application Programming Interface - Giao diện lập trình ứng dụng                           |
| ASGI            | Asynchronous Server Gateway Interface - Chuẩn giao tiếp máy chủ web bất đồng bộ của Python |
| BPE             | Byte Pair Encoding - Mã hóa cặp ký tự, cách PhoBERT tách từ thành các đơn vị con           |
| BPMN            | Business Process Model and Notation                                                        |
| ERD             | Entity Relationship Diagram - Lược đồ thực thể – mối liên kết                              |
| HITL            | Human-in-the-loop - Con người trong vòng lặp quyết định                                    |
| HOTL            | Human-on-the-loop - Con người giám sát vòng lặp                                            |
| IQR             | Interquartile Range - Khoảng tứ phân vị                                                    |
| JWT             | JSON Web Token - Chuẩn token xác thực                                                      |
| NLP             | Natural Language Processing - Xử lý ngôn ngữ tự nhiên                                      |
| ORM             | Object-Relational Mapping - Ánh xạ đối tượng sang cơ sở dữ liệu quan hệ                    |
| RBAC            | Role-Based Access Control - Phân quyền theo vai trò                                        |
| SEO             | Search Engine Optimization - Tối ưu hóa cho công cụ tìm kiếm                               |
| TASA            | Targeted Aspect Sentiment Analysis - Phân tích cảm xúc theo khía cạnh có đích              |
| TMĐT            | Thương mại điện tử                                                                         |
| WSGI            | Web Server Gateway Interface - Chuẩn giao tiếp máy chủ web đồng bộ của Python              |

Ghi chú về việc sử dụng công cụ hỗ trợ: nhóm có sử dụng công cụ trí tuệ nhân tạo trong quá trình soạn thảo và rà soát tài liệu. Các phần có sự hỗ trợ này được ghi nhận cụ thể tại Phụ lục.

DANH MỤC HÌNH

Hình 3.1. Mục “Tóm tắt đánh giá sản phẩm” do AI tạo trên ứng dụng Shopee, trang iPhone 16 128GB của Apple Flagship Store

Hình 3.2. Phần đánh giá trên trang web Lazada, trang iPhone 16 của Apple Flagship Store

Hình 4.1. Dòng hàng và dòng tiền của mô hình nhà bán lẻ

Hình 4.2. Sơ đồ ngữ cảnh của hệ thống

Hình 5.1. Sơ đồ use case tổng quát

Hình 5.2. Sơ đồ use case phân rã nhóm tìm hiểu sản phẩm và tài khoản

Hình 5.3. Sơ đồ use case phân rã nhóm mua hàng, xử lý đơn và đánh giá sau mua

Hình 5.4. Sơ đồ use case phân rã nhóm vận hành

Hình 5.5. Sơ đồ use case phân rã nhóm quản trị

Hình 5.6. Đường ống chuẩn bị dữ liệu

Hình 5.7. Sơ đồ thành phần mức tổng quát

Hình 5.8. Sơ đồ thành phần gắn công nghệ

Hình 5.9. Sơ đồ cấu trúc trang theo vai trò

Hình 5.10. Lược đồ tuần tự UC04 - Nhận gợi ý theo khía cạnh ưu tiên

Hình 5.11. Lược đồ tuần tự UC06 - Phân tích tức thời một đoạn văn bản

Hình 5.12. Lược đồ tuần tự - Phân tích theo batch và tổng hợp thống kê

Hình 5.13. Lược đồ tuần tự UC25, UC26 - Đặt hàng và thanh toán

Hình 5.14. Lược đồ tuần tự UC28, UC10 - Xử lý đơn đến khi đã giao và viết đánh giá

Hình 5.15. Lược đồ tuần tự UC17 - Rà soát nhãn có độ tin cậy thấp (Giai đoạn 2)

Hình 5.16. Lược đồ lớp - luồng xử lý yêu cầu trực tuyến

Hình 5.17. Lược đồ lớp - thành phần suy luận và đường ống ngoại tuyến

Hình 5.18. Lược đồ lớp - luồng mua hàng, thanh toán và xử lý đơn

Hình 5.19. Lược đồ thực thể - mối liên kết mức khái niệm

Hình 5.20. Lược đồ cơ sở dữ liệu luận lý - tài khoản, danh mục và đánh giá

Hình 5.21. Lược đồ cơ sở dữ liệu luận lý - giỏ hàng, đơn hàng và thanh toán

Hình 5.22. Lược đồ cơ sở dữ liệu luận lý - phân tích và thống kê

Hình 5.23. Lược đồ trạng thái của đơn hàng

Hình 5.24. Lược đồ trạng thái của phiên bản mô hình và lượt chạy batch

Hình 5.25. Lược đồ trạng thái của đánh giá do người mua viết

Hình 5.26. Mô phỏng khớp quan hệ giữa dung lượng pin và tỉ lệ khen pin với quy mô dữ liệu của Nhóm A

Hình 7.1. Tỉ lệ chê trên số lượt nhắc theo mức sao và khía cạnh (UIT-ViSFD, nhãn gốc)

Hình 7.2. Sai số dự đoán theo tham số C, kiểm định chéo chia đôi trên Nhóm A

Hình A.1. Bản đồ quy trình nghiệp vụ

Hình A.2. Sơ đồ hoạt động UML của QT-01 - Mua hàng trực tuyến

Hình A.3. Sơ đồ hoạt động UML của QT-06 - Xử lý đơn hàng

Hình A.4. Sơ đồ hoạt động UML của QT-04 - Kiểm soát chất lượng phân tích và cập nhật mô hình

Hình A.5. Sơ đồ hoạt động UML của QT-02 - Đánh giá sau mua và xử lý phản hồi

Hình A.6. Sơ đồ BPMN của QT-03 - Quản lý danh mục hàng hóa, kèm nhánh QT-03b

Hình A.7. Sơ đồ hoạt động UML của QT-05 - Xử lý khiếu nại và phản hồi dịch vụ

Hình D.1. MH-02 - Chi tiết sản phẩm

Hình D.2. MH-03 - Gợi ý theo khía cạnh

Hình D.3. MH-15 - Ngành hàng: tổng quan phản hồi

DANH MỤC BẢNG

Bảng 2.1. Các biến thể của bài toán ABSA và phạm vi của đề tài

Bảng 3.1. Chiến lược tìm kiếm tài liệu

Bảng 3.2. Các hệ thống và sản phẩm thực tế liên quan

Bảng 3.3. Đối sánh hệ thống của đề tài với các hệ thống liên quan

Bảng 3.4. Đối sánh với các công trình khoa học liên quan

Bảng 4.1. Tiêu chí đối sánh mô hình kinh doanh

Bảng 4.2. Đối sánh ba mô hình kinh doanh

Bảng 4.3. Ánh xạ tính năng sang giá trị kinh doanh

Bảng 4.4. Các nhóm người dùng trọng tâm

Bảng 4.5. Các vấn đề nghiên cứu của đề tài

Bảng 4.6. Danh mục yêu cầu chức năng

Bảng 4.7. Danh mục yêu cầu phi chức năng

Bảng 4.8. Yêu cầu dữ liệu vận hành của hệ thống

Bảng 4.9. Hai nhóm sản phẩm trong danh mục

Bảng 4.10. Tám dòng máy của Nhóm A sau khi lọc và rà soát thủ công

Bảng 5.1. Khung tham chiếu của từng quy trình nghiệp vụ

Bảng 5.2. Các phần tử ký pháp sử dụng trong báo cáo

Bảng 5.3. Danh mục quy trình nghiệp vụ

Bảng 5.4. Hiện trạng và trạng thái sau khi áp dụng hệ thống cho QT-01

Bảng 5.5. Luồng chính của QT-01 sau khi áp dụng hệ thống

Bảng 5.6. Ba nhóm tag hệ thống gắn tự động và cách xử lý tương ứng

Bảng 5.7. Năm nhãn đối tượng của phản hồi

Bảng 5.8. Cách xử lý theo từng đối tượng của phản hồi

Bảng 5.9. Luồng chính của QT-02 sau khi áp dụng hệ thống

Bảng 5.10. Hiện trạng và trạng thái sau khi áp dụng hệ thống cho QT-03

Bảng 5.11. Luồng chính của QT-03 sau khi áp dụng hệ thống

Bảng 5.12. Luồng của nhánh QT-03b - đưa sản phẩm mới vào danh mục

Bảng 5.13. Đối chiếu QT-04 với thực hành MLOps

Bảng 5.14. Luồng chính của QT-04

Bảng 5.15. Hai điểm duyệt trong QT-04

Bảng 5.16. Luồng chính của QT-05 sau khi áp dụng hệ thống

Bảng 5.17. Luồng chính của QT-06

Bảng 5.18. Ma trận RACI giữa vai trò và quy trình nghiệp vụ

Bảng 5.19. Các tác nhân của hệ thống

Bảng 5.20. Danh mục use case

Bảng 5.21. Đặc tả use case UC01 - Duyệt, tìm kiếm và lọc sản phẩm

Bảng 5.22. Đặc tả use case UC02 - Xem chi tiết sản phẩm và biểu đồ khía cạnh

Bảng 5.23. Đặc tả use case UC03 - Xem đánh giá theo khía cạnh

Bảng 5.24. Đặc tả use case UC04 - Nhận gợi ý theo khía cạnh ưu tiên

Bảng 5.25. Đặc tả use case UC06 - Phân tích tức thời một đoạn văn bản

Bảng 5.26. Đặc tả use case UC07, UC08 - Đăng ký, đăng nhập, đăng xuất

Bảng 5.27. Đặc tả use case UC24 - Quản lý giỏ hàng

Bảng 5.28. Đặc tả use case UC25, UC26 - Đặt hàng và thanh toán

Bảng 5.29. Đặc tả use case UC27 - Theo dõi và hủy đơn hàng của tôi

Bảng 5.30. Đặc tả use case UC28 - Xử lý đơn hàng

Bảng 5.31. Đặc tả use case UC10 - Viết đánh giá cho sản phẩm đã nhận

Bảng 5.32. Đặc tả use case UC-A1 - Phân tích khía cạnh và cảm xúc một đánh giá

Bảng 5.33. Đối sánh công nghệ frontend

Bảng 5.34. Đối sánh công nghệ backend

Bảng 5.35. Đối sánh hệ quản trị cơ sở dữ liệu

Bảng 5.36. Hai giải pháp được hiện thực và đối sánh

Bảng 5.37. Tiêu chí đối sánh mô hình nền

Bảng 5.38. Đối sánh các mô hình nền ứng viên

Bảng 5.39. Đối sánh bộ tách từ tiếng Việt

Bảng 5.40. Một số mục trong từ điển teencode

Bảng 5.41. Trọng số lớp đo trên tập huấn luyện (K = 4)

Bảng 5.42. Phân bố độ dài bình luận theo phân tập (P75–P99: phân vị)

Bảng 5.43. Ký hiệu dùng trong lược đồ cơ sở dữ liệu

Bảng 5.44. Các kiểu liệt kê trong cơ sở dữ liệu

Bảng 5.45. Ràng buộc và chỉ mục chính

Bảng 5.46. Các thao tác vi phạm dùng để kiểm chứng lược đồ

Bảng 5.47. Tác dụng của công thức làm mịn trên khía cạnh Pin

Bảng 5.48. Phát hiện bất thường trên khía cạnh Hiệu năng của Nhóm A

Bảng 5.49. Độ chính xác của ước lượng tỉ lệ khen trên Nhóm A

Bảng 5.50. Cấu hình huấn luyện khởi đầu của hai giải pháp

Bảng 5.51. Ma trận thí nghiệm

Bảng 5.52. Các thước đo dùng để đánh giá mô hình

Bảng 5.53. Bộ kiểm thử theo tình huống

Bảng 5.54. Mẫu nhật ký cho một lượt chạy thí nghiệm

Bảng 5.55. Các chỉ số theo dõi mô hình khi vận hành

Bảng 5.56. Đặc tả các điểm cuối của khu mua sắm, mua bán và đánh giá

Bảng 5.57. Danh sách màn hình

Bảng 5.58. Test case nhóm mua sắm: duyệt sản phẩm và xem đánh giá

Bảng 5.59. Test case nhóm gợi ý theo khía cạnh

Bảng 5.60. Test case nhóm phân tích và tài khoản

Bảng 5.61. Test case nhóm mua bán và đánh giá sau mua

Bảng 5.62. Test case nhóm quản trị

Bảng 6.1. Macro F1 cảm xúc 30 cặp (%) của GP-2 trên tập kiểm định qua tám epoch

Bảng 6.2. Độ chính xác và tỉ lệ gắn cờ theo ngưỡng τ trên tập kiểm định (3.454 nhãn khía cạnh dự đoán)

Bảng 7.1. Đối sánh kết quả hai giải pháp, mô hình đối chứng và các mốc đã công bố

Bảng 7.2. F1 nhận diện từng khía cạnh trên tập kiểm thử

Bảng 7.3. Kết quả của GP-2 trên hai tập con có và không có teencode

Bảng 7.4. Hồ sơ cảm xúc theo khía cạnh của bình luận ở từng mức sao (UIT-ViSFD, nhãn gốc)

Bảng 7.5. Mức số sao giải thích được cực cảm xúc của từng khía cạnh (tính trên các lượt nhắc)

Bảng 7.6. Kết quả xác định tham số làm mịn C

Bảng 7.7. Thứ hạng của tám dòng máy Nhóm A theo số sao và theo một số bộ tiêu chí khía cạnh (\* chưa đủ dữ liệu)

Bảng 7.8. Kết quả trên bộ kiểm thử theo tình huống

Bảng 8.1. Hạn chế và hướng phát triển

Bảng 8.2. Kế hoạch thực hiện Giai đoạn 2

Bảng B.1. Đặc tả use case UC11 - Gửi yêu cầu hỗ trợ

Bảng B.2. Đặc tả use case UC12 - Xem bảng điều khiển phản hồi theo khía cạnh

Bảng B.3. Đặc tả use case UC13 - Xem cảnh báo khía cạnh bất thường

Bảng B.4. Đặc tả use case UC14 - Kết xuất báo cáo

Bảng B.5. Đặc tả use case UC15 - Quản lý danh mục sản phẩm và tồn kho

Bảng B.6. Đặc tả use case UC16 - Tra cứu đánh giá theo khía cạnh và cực cảm xúc

Bảng B.7. Đặc tả use case UC17 - Sàng lọc bình luận đã gắn tag

Bảng B.8. Đặc tả use case UC18 - Xử lý yêu cầu hỗ trợ

Bảng B.9. Đặc tả use case UC19 - Quản lý tài khoản và phân quyền

Bảng B.10. Đặc tả use case UC20 - Theo dõi thông số mô hình

Bảng B.11. Đặc tả use case UC21 - Chạy phân tích theo batch

Bảng B.12. Đặc tả use case UC22 - Duyệt đưa mô hình mới vào vận hành

Bảng B.13. Đặc tả use case UC23 - Duyệt công bố kết quả phân tích lại

Bảng B.14. Đặc tả use case UC-A3 - Phân loại đối tượng của phản hồi

Bảng B.15. Đặc tả use case UC05 - So sánh sản phẩm theo khía cạnh

Bảng C.1. Các điểm cuối của khu quản trị và của các use case chưa hiện thực

Bảng C.2. Danh mục mã lỗi của giao diện lập trình

Bảng D.1. Thông số ngôn ngữ thiết kế

Bảng E.1. Thư viện và giấy phép

Bảng F.1. Ghi nhận việc sử dụng công cụ hỗ trợ

Bảng G.1. Kho mã nguồn của hệ thống

Bảng G.2. Vị trí mã nguồn và tệp kết quả theo nội dung báo cáo

CHƯƠNG 1 - GIỚI THIỆU

1.1. Động cơ của đề tài

1.1.1. Dữ liệu đánh giá bùng nổ nhưng chưa được khai thác

Mỗi dòng sản phẩm trên các nền tảng thương mại điện tử nhận hàng nghìn đánh giá từ khách hàng. Người mua mô tả rất chi tiết về thời lượng pin, độ mượt, chất lượng camera, nhưng cả người mua lẫn doanh nghiệp bán hàng đều không thể đọc thủ công từng câu.

1.1.2. Điểm mù của số sao đánh giá

Các hệ thống thương mại điện tử hiện nay chủ yếu hiển thị số sao trung bình trên thang 1 đến 5. Đây là chỉ số quá thô:

- Cùng một mức sao chứa những nhận xét trái ngược nhau. Trong tập dữ liệu UIT-ViSFD, 46,5% bình luận 4 sao vừa khen vừa chê; một bình luận 4 sao khen pin và chê camera, bình luận 4 sao khác lại khen camera và chê pin (mục 7.3.2).

- Người mua không biết sản phẩm nào phù hợp với điều mình ưu tiên: người cần pin bền và người cần camera tốt đều nhận được cùng một con số.

- Doanh nghiệp bán hàng không xác định được vấn đề nằm ở sản phẩm hay ở khâu vận hành, nên không biết nên ưu tiên cải thiện điều gì.

1.1.3. Đặc thù ngôn ngữ tiếng Việt

Đánh giá thương mại điện tử tiếng Việt sử dụng nhiều từ lóng công nghệ, viết tắt và teencode, ví dụ “pin trâu”, “cam mờ”, “lag”. Người viết thường đan xen cả khen lẫn chê trong một câu ngắn. Ngoài ra, tài nguyên xử lý ngôn ngữ cho tiếng Việt còn hạn chế so với tiếng Anh, khiến các bài toán phân tích ngữ nghĩa trên miền dữ liệu này khó hơn.

1.1.4. Đặc trưng của ngành hàng thiết bị điện tử

Đề tài chọn điện thoại, một mặt hàng tiêu biểu của ngành hàng thiết bị điện tử, vì đây là nơi đã có dữ liệu chuẩn cho tiếng Việt và phân tích theo khía cạnh thể hiện rõ giá trị:

- Sản phẩm có nhiều khía cạnh tách bạch như pin, camera, màn hình, hiệu năng, thiết kế. Bộ dữ liệu UIT-ViSFD gồm 11.122 bình luận về điện thoại trên một trang thương mại điện tử Việt Nam; mỗi bình luận dài trung bình khoảng 36 token và mang khoảng ba nhãn khía cạnh \[4\].

- Người viết thường khen khía cạnh này và chê khía cạnh kia trong cùng một bình luận: trên toàn bộ tập dữ liệu, 24,5% bình luận vừa có khía cạnh được khen vừa có khía cạnh bị chê (mục 7.3.2).

- Nhóm tác giả của bộ dữ liệu nhận định phân tích cảm xúc thông thường, gán một nhãn cho cả bình luận, chưa đủ cho doanh nghiệp và người mua, nên xây dựng bộ dữ liệu theo khía cạnh \[4\].

Vì vậy, điện thoại là mặt hàng phù hợp để kiểm chứng việc bổ sung thông tin theo khía cạnh cho số sao trung bình.

1.2. Mục tiêu

Xây dựng một ứng dụng web bán lẻ trực tuyến cho ngành hàng thiết bị điện tử, có đủ chu trình mua bán từ chọn hàng, đặt hàng, thanh toán tới nhận hàng và đánh giá, trong đó cảm xúc khách hàng ở mức khía cạnh được trích xuất tự động từ đánh giá và đưa trực tiếp vào trải nghiệm mua hàng dưới dạng gợi ý có giải thích.

***Hướng tới người mua***

- Tóm tắt đánh giá theo khía cạnh trên trang chi tiết sản phẩm: tỉ lệ khen và chê ở từng khía cạnh, kèm khả năng xem các đánh giá thực tế tương ứng.

- Gợi ý sản phẩm theo khía cạnh, là tính năng lõi: người mua chọn những khía cạnh mình ưu tiên, hệ thống xếp hạng sản phẩm theo điểm cảm xúc tổng hợp ở đúng các khía cạnh đó và sinh câu giải thích cho từng gợi ý.

- So sánh sản phẩm theo từng khía cạnh.

- Mua hàng trọn vẹn: giỏ hàng, đặt hàng, thanh toán khi nhận hàng hoặc thanh toán trực tuyến ở chế độ giả lập, theo dõi và hủy đơn. Chỉ người đã nhận hàng mới viết được đánh giá cho sản phẩm đó.

***Hướng tới vận hành doanh nghiệp***

- Bảng điều khiển phân tích phản hồi theo khía cạnh.

- Xử lý đơn hàng: xác nhận đơn, cập nhật trạng thái giao hàng, hủy đơn không hợp lệ và hoàn tồn kho.

- Tra cứu đánh giá theo khía cạnh và cực cảm xúc để xử lý khiếu nại.

- Phân tích tức thời một đoạn văn bản bất kỳ.

**Mười khía cạnh phân tích:** Hiệu năng, Pin, Camera, Màn hình, Giá cả, Thiết kế, Tính năng, Dịch vụ và Phụ kiện, Lưu trữ, Đánh giá chung.

1.3. Phạm vi

- Mô hình phân tích cảm xúc theo khía cạnh cho tiếng Việt, với ít nhất hai giải pháp khác nhau được hiện thực và đối sánh.

- Ứng dụng web với các chức năng nêu ở mục 1.2, có xác thực người dùng và phân quyền theo vai trò.

- Chu trình mua bán cơ bản: giỏ hàng, đặt hàng có kiểm tra và trừ tồn kho, thanh toán khi nhận hàng (COD) và thanh toán trực tuyến giả lập, xử lý đơn theo trạng thái, đánh giá sau khi nhận hàng.

- Danh mục sản phẩm mô phỏng có kiểm soát, với quy tắc phân bổ đánh giá được công bố rõ ràng.

- Quy trình xử lý dữ liệu và đóng gói triển khai bằng container; kiểm thử tự động cho các thành phần chính.

1.4. Ý nghĩa

1.4.1. Ý nghĩa thực tiễn

- Người mua nắm được ưu và nhược điểm của sản phẩm theo từng tiêu chí mình quan tâm mà không phải đọc hàng trăm đánh giá, rút ngắn thời gian ra quyết định. Các nghiên cứu về hành vi người tiêu dùng trực tuyến cho thấy đánh giá là yếu tố then chốt trong quyết định mua, đặc biệt với các mặt hàng giá trị cao cần cân nhắc kỹ \[18\].

- Doanh nghiệp bán lẻ biết chính xác khách hàng chưa hài lòng ở điểm nào để ưu tiên cải thiện, từ đó ra quyết định nhập hàng chính xác hơn.

- Hướng tới dữ liệu tiếng Việt, phù hợp với bối cảnh thương mại điện tử trong nước.

1.4.2. Ý nghĩa khoa học

- Định lượng lượng thông tin bị che giấu bởi số sao trên 11.122 bình luận của UIT-ViSFD: 46,5% bình luận 4 sao vừa khen vừa chê, và số sao chỉ giải thích được khoảng 22% độ bất định về cực cảm xúc của khía cạnh Pin (mục 7.3.2).

- Đối sánh hai giải pháp cho bài toán ACSA tiếng Việt trên cùng tập dữ liệu chuẩn. GP-2 (PhoBERT-base-v2) cao hơn GP-1 (TF-IDF và hồi quy logistic) 8,30 điểm F1 nhận diện khía cạnh và 12,00 điểm macro F1 cảm xúc. Tính trên mười một nhãn như công trình công bố bộ dữ liệu, F1 nhận diện khía cạnh của GP-2 đạt 86,41%, cao hơn mức 84,48% của công trình đó \[4\]. Với F1 cảm xúc, các công trình đã công bố không nêu cách tính nên chưa so sánh trực tiếp được (mục 7.3.1).

- Xác định tham số làm mịn của công thức tính điểm khía cạnh bằng kiểm định chéo thay vì quy tắc kinh nghiệm. Với C = 8, sai số ước lượng tỉ lệ khen là 21,1 điểm phần trăm, thấp hơn khi dùng tỉ lệ thô (26,8 điểm) và khi chỉ dùng trung bình toàn hệ thống (24,6 điểm) (mục 7.3.3).

- Cho thấy xếp hạng theo khía cạnh khác xếp hạng theo số sao trung bình mà các trang thương mại điện tử đang dùng: trên tám dòng máy có dữ liệu thật, hệ số Kendall τ giữa hai thứ tự chỉ từ 0,14 đến 0,62 tùy tiêu chí người mua chọn (mục 7.3.4).

- Phân tích lỗi theo nhóm: mỉa mai, phủ định, và khen chê lẫn lộn trong một câu (mục 7.3.5). \[CẦN BỔ SUNG\] Kết quả theo từng nhóm lỗi của GP-1 và GP-2, tính từ tệp dự đoán trên tập kiểm thử.

1.5. Cấu trúc báo cáo

Báo cáo gồm tám chương:

- Chương 1 giới thiệu động cơ, mục tiêu, phạm vi và ý nghĩa của đề tài.

- Chương 2 trình bày các kiến thức và công nghệ nền tảng được sử dụng.

- Chương 3 khảo sát các công trình liên quan, xác định khoảng trống nghiên cứu và định vị sản phẩm.

- Chương 4 mô tả hệ thống đề xuất gồm ngữ cảnh nghiệp vụ, các vấn đề nghiên cứu và các yêu cầu.

- Chương 5 trình bày phân tích và thiết kế hệ thống.

- Chương 6 trình bày quá trình hiện thực và kiểm thử.

- Chương 7 đánh giá hệ thống theo ba mảng giao diện, backend và trí tuệ nhân tạo.

- Chương 8 tổng kết kết quả đạt được và nêu hướng phát triển.

CHƯƠNG 2 - KIẾN THỨC VÀ CÔNG NGHỆ NỀN TẢNG

2.1. Phân tích cảm xúc theo khía cạnh

Phân tích cảm xúc theo khía cạnh (Aspect-Based Sentiment Analysis - ABSA) là nhánh chi tiết của phân tích cảm xúc, nhằm xác định thái độ của người viết đối với từng khía cạnh cụ thể của đối tượng được nhắc tới, thay vì gán một nhãn cảm xúc duy nhất cho toàn bộ văn bản \[1\].

Sự khác biệt thể hiện rõ qua ví dụ sau. Với câu đánh giá “Pin dùng được cả ngày nhưng camera chụp tối rất tệ”, phân tích cảm xúc thông thường sẽ gán một nhãn trung tính vì khen và chê trung hòa lẫn nhau, làm mất hoàn toàn thông tin. Phân tích theo khía cạnh cho ra hai cặp giá trị: khía cạnh Pin mang cảm xúc tích cực, khía cạnh Camera mang cảm xúc tiêu cực.

2.1.1. Các biến thể của bài toán

Theo phân loại trong các khảo sát chuẩn \[1\], \[2\], ABSA có nhiều biến thể khác nhau về đầu vào và đầu ra:

***Bảng 2.1.** Các biến thể của bài toán ABSA và phạm vi của đề tài*

| **Biến thể**                              | **Đầu vào và đầu ra**                                                                             | **Đề tài**                  |
|-------------------------------------------|---------------------------------------------------------------------------------------------------|-----------------------------|
| ACSA - Aspect Category Sentiment Analysis | Câu đánh giá → cặp (danh mục khía cạnh, cực cảm xúc), với danh mục khía cạnh cho trước và cố định | Đây là bài toán đề tài giải |
| ATSA - Aspect Term Sentiment Analysis     | Câu đánh giá kèm cụm từ khía cạnh → cực cảm xúc của cụm từ đó                                     | Không thực hiện             |
| TASA - Targeted Aspect Sentiment Analysis | Câu đánh giá → bộ ba (đối tượng, khía cạnh, cực cảm xúc)                                          | Không thực hiện             |
| Span detection                            | Câu đánh giá → vùng văn bản kèm khía cạnh và cảm xúc                                              | Không thực hiện             |
| Quadruple extraction                      | Câu đánh giá → bộ bốn gồm khía cạnh, cụm từ, cảm xúc và lý do                                     | Không thực hiện             |

**Lý do chọn ACSA:** tập dữ liệu UIT-ViSFD được gán nhãn theo mười danh mục khía cạnh cố định, phù hợp trực tiếp với bài toán ACSA. Ngoài ra đầu ra của ACSA là nhãn rời rạc theo danh mục cho trước, nên có thể tổng hợp thành thống kê định lượng và dùng làm đầu vào cho chức năng xếp hạng - điều mà các biến thể trích xuất cụm từ hoặc vùng văn bản không đáp ứng trực tiếp.

2.1.2. Thước đo đánh giá

Đề tài sử dụng macro F1 làm thước đo chính cho cả hai tác vụ nhận diện khía cạnh và phân loại cảm xúc, theo đúng thông lệ của các công trình trên cùng tập dữ liệu \[4\], \[5\].

F1 là trung bình điều hòa của độ chuẩn xác (precision, P) và độ bao phủ (recall, R). Với một lớp, gọi TP là số mẫu thuộc lớp được dự đoán đúng, FP là số mẫu không thuộc lớp nhưng bị dự đoán vào lớp, FN là số mẫu thuộc lớp bị bỏ sót:

`P = TP/(TP+FP),  R = TP/(TP+FN),  F1 = 2PR/(P+R)`    (2.1)

Macro F1 tính F1 riêng cho từng lớp rồi lấy trung bình cộng, nghĩa là mỗi lớp có trọng số bằng nhau bất kể số lượng mẫu. Đây là lý do macro F1 phù hợp với bài toán của đề tài: khía cạnh Lưu trữ chỉ chiếm 1,2% số bình luận nhưng vẫn đóng góp một phần mười vào điểm số tổng thể, nên mô hình không thể đạt điểm cao bằng cách bỏ qua các khía cạnh hiếm.

Ngược lại, micro F1 gộp toàn bộ dự đoán vào một rổ chung nên bị chi phối bởi các lớp chiếm đa số, không phản ánh được chất lượng ở các khía cạnh hiếm.

**Cách tính cụ thể.** Các công trình \[4\], \[5\] chỉ ghi thước đo là macro F1 mà không công bố mã tính, nên đề tài định nghĩa rõ ba thước đo sau.

**F1 nhận diện khía cạnh.** Trung bình cộng F1 nhị phân (có đề cập hay không) của mười khía cạnh, với A là tập mười khía cạnh và F1(a) là F1 nhị phân của khía cạnh a:

`F1_kc = (1/10) · Σ_{a∈A} F1(a)`    (2.2)

Để đặt cạnh bài báo gốc \[4\], đề tài báo thêm trung bình trên mười một nhãn gồm cả nhãn Đánh giá khác, vì con số 84,48% của \[4\] khớp với trung bình mười một dòng trong bảng chi tiết của bài.

**Macro F1 cảm xúc, thước đo chính.** Trung bình cộng F1 nhị phân của 30 cặp khía cạnh#cực (mười khía cạnh nhân ba cực), tính trên toàn bộ bình luận; C là tập ba cực tích cực, tiêu cực, trung tính, và F1(a, c) là F1 nhị phân của cặp khía cạnh a với cực c:

`F1_cx = (1/30) · Σ_{a∈A} Σ_{c∈C} F1(a,c)`    (2.3)

Một cặp chỉ được tính đúng khi mô hình vừa nhận ra khía cạnh vừa xác định đúng cực, giống cách hệ thống dùng kết quả để hiển thị và thống kê. Thước đo này phạt nặng các cặp hiếm như Lưu trữ#trung tính. Yêu cầu NF-01 (độ chính xác của mô hình) và việc chọn cấu hình trên tập kiểm định dùng thước đo này.

**F1 cảm xúc có điều kiện, thước đo phụ.** Gọi S là tập các cặp bình luận và khía cạnh mà khía cạnh có trong nhãn gốc; trong công thức (2.4), F1 của từng cực c được tính trên tập S rồi lấy trung bình ba cực:

`F1_dk = (1/3) · Σ_{c∈C} F1_S(c)`    (2.4)

Thước đo này tách khả năng phân loại cực khỏi khả năng nhận diện khía cạnh. Vì \[4\], \[5\] không nêu cách tính F1 cảm xúc, các so sánh với số đã công bố ở Bảng 7.1 chỉ mang tính tham khảo.

2.2. Mô hình ngôn ngữ tiền huấn luyện cho tiếng Việt

2.2.1. Kiến trúc Transformer và cơ chế tự chú ý

Các mô hình ngôn ngữ hiện đại dựa trên kiến trúc Transformer, trong đó cơ chế tự chú ý cho phép mô hình xác định mức độ liên quan giữa các từ trong câu bất kể khoảng cách giữa chúng. Nhờ đó mô hình nắm được ngữ cảnh hai chiều, phù hợp với bài toán cần hiểu quan hệ giữa từ chỉ khía cạnh và từ biểu thị thái độ ở vị trí xa nhau trong câu.

Mô hình tiền huấn luyện là mô hình đã được huấn luyện trước trên khối lượng văn bản lớn để học biểu diễn ngôn ngữ tổng quát, sau đó được tinh chỉnh cho một tác vụ cụ thể với lượng dữ liệu nhỏ hơn nhiều. Cách tiếp cận này cho phép đề tài tận dụng tri thức ngôn ngữ đã có thay vì huấn luyện từ đầu.

2.2.2. PhoBERT

PhoBERT là mô hình ngôn ngữ tiền huấn luyện đơn ngữ quy mô lớn cho tiếng Việt, dựa trên kiến trúc RoBERTa \[7\]. Mô hình được huấn luyện trên văn bản tiếng Việt đã qua bước tách từ, nên khi sử dụng bắt buộc phải tiền xử lý dữ liệu đầu vào theo cùng cách.

Đề tài sử dụng phiên bản base-v2. Ngoài 20GB dữ liệu báo chí và Wikipedia của bản gốc, phiên bản này được huấn luyện thêm trên 120GB dữ liệu web từ ngữ liệu OSCAR-2301 \[17\], chứa nhiều văn phong giao tiếp đời thường, mạng xã hội và tiếng lóng - phù hợp với phong cách viết đánh giá mua sắm đã mô tả ở mục 1.1.3. Kích thước 135 triệu tham số cân bằng giữa độ chính xác và tốc độ suy luận.

2.2.3. Tách từ tiếng Việt

Khác với tiếng Anh, tiếng Việt không dùng khoảng trắng làm ranh giới từ: “học sinh” là một từ ghép gồm hai âm tiết cách nhau bởi khoảng trắng. Nếu không tách từ đúng, mô hình sẽ hiểu thành hai từ riêng biệt và mất ngữ nghĩa.

Đây là bước bắt buộc, không phải tùy chọn, vì PhoBERT được huấn luyện trên văn bản đã tách từ \[7\]. Đề tài dùng VnCoreNLP \[8\], đúng bộ tách từ mà nhóm tác giả PhoBERT đã dùng; lý do chọn và đối sánh với PyVi, underthesea ở mục 5.2.5.

2.2.4. Xử lý mất cân bằng lớp

Khi một lớp chiếm tỉ lệ rất nhỏ trong dữ liệu huấn luyện, mô hình có xu hướng bỏ qua lớp đó để tối ưu tổng thể. Các kỹ thuật thường dùng chia làm hai nhóm: thay đổi hàm mất mát, hoặc thay đổi dữ liệu huấn luyện.

- **Hàm mất mát có trọng số theo lớp (class-weighted loss):** nhân hệ số phạt lớn hơn cho các lớp hiếm, buộc mô hình chú ý tới chúng.

- **Focal loss \[9\]:** giảm trọng số của các mẫu mà mô hình đã dự đoán đúng với độ tin cậy cao, dồn sự tập trung vào các mẫu khó.

- **Lấy mẫu lại (resampling):** lặp lại các mẫu thuộc lớp hiếm (oversampling) hoặc bớt mẫu thuộc lớp phổ biến (undersampling) trong tập huấn luyện. Với bài toán nhiều khía cạnh, một bình luận mang nhiều nhãn cùng lúc, nên lặp lại bình luận chứa lớp hiếm cũng làm tăng các nhãn đi kèm.

- **Tăng cường dữ liệu (data augmentation):** sinh thêm câu mới từ câu có sẵn, bằng các phép biến đổi đơn giản như thay từ đồng nghĩa, chèn, hoán đổi, xóa từ \[72\], hoặc bằng dịch sang ngôn ngữ khác rồi dịch ngược lại \[73\]. Rủi ro chính là nhãn bị lệch: xóa hay thay đúng từ chỉ khía cạnh, chẳng hạn "pin" hoặc "bộ nhớ", làm nhãn khía cạnh của câu mới sai, nên một mẫu câu sinh ra cần được kiểm tay.

Cần lưu ý rằng các kỹ thuật này chỉ áp dụng cho tập huấn luyện và chỉ tác động trong quá trình huấn luyện; tập kiểm định và tập kiểm thử giữ nguyên dữ liệu gốc. Chúng không khắc phục được vấn đề tập kiểm thử quá nhỏ, vốn làm cho kết quả đánh giá của lớp hiếm có độ nhiễu cao.

2.2.5. Độ tin cậy của dự đoán và hiệu chuẩn xác suất

Với mỗi khía cạnh, tầng phân loại cuối của mô hình xuất ra bốn điểm thô, gọi là logit, ký hiệu z₀ đến z₃, tương ứng bốn lớp: không đề cập, tích cực, tiêu cực và trung tính. Hàm softmax biến bốn điểm này thành bốn xác suất có tổng bằng một:

`p_k = exp(z_k) / Σ_{j=0..3} exp(z_j)`    (2.5)

Xác suất lớn nhất trong bốn giá trị thường được dùng làm độ tin cậy của dự đoán. Tuy nhiên các mạng nơ-ron sâu hiện đại thường **tự tin thái quá**: Guo và cộng sự \[22\] chỉ ra rằng xác suất đầu ra của chúng cao hơn tần suất dự đoán đúng trên thực tế. Nói cách khác, một dự đoán báo độ tin cậy 95% có thể chỉ đúng khoảng 80% số lần. Nguyên nhân là hàm mũ trong softmax khuếch đại nhanh khoảng cách giữa các logit, đẩy cả những dự đoán còn phân vân lên mức xác suất rất cao.

**Hiệu chuẩn bằng nhiệt độ (temperature scaling).** Kỹ thuật đơn giản nhất được đề xuất trong \[22\] là chia mọi logit cho cùng một số dương T trước khi đưa vào softmax:

`p_k = exp(z_k/T) / Σ_{j=0..3} exp(z_j/T)`    (2.6)

Khi T lớn hơn 1, phân bố xác suất được làm dẹt lại, kéo các dự đoán quá tự tin về mức thực tế. Tham số T được học trên tập kiểm định: giữ nguyên toàn bộ trọng số của mô hình, chỉ tìm giá trị T làm cực tiểu hàm mất mát cross-entropy, bằng thuật toán tối ưu L-BFGS.

Tính chất quan trọng của kỹ thuật này: chia tất cả logit cho cùng một số dương không làm thay đổi logit nào là lớn nhất. Vì vậy **nhãn dự đoán, và do đó macro F1, được giữ nguyên hoàn toàn**; chỉ con số độ tin cậy đi kèm thay đổi. Đề tài dùng độ tin cậy đã hiệu chuẩn để quyết định đánh giá nào cần đưa vào hàng đợi rà soát thủ công, theo quy trình chọn ngưỡng ở mục 5.3.6.

2.3. Công nghệ phát triển hệ thống

Mục này giới thiệu ngắn các công nghệ dùng để xây dựng hệ thống. Lập luận lựa chọn, kèm đối sánh với các phương án thay thế theo tiêu chí rút ra từ yêu cầu của đề tài, được trình bày ở mục 5.2.

2.3.1. Frontend

React là thư viện JavaScript mã nguồn mở để xây dựng giao diện theo các thành phần (component) tái sử dụng được; mỗi thành phần tự hiển thị lại khi dữ liệu nó phụ thuộc thay đổi. Đề tài dùng React cùng TypeScript, ngôn ngữ bổ sung kiểu tĩnh cho JavaScript, để phát hiện lỗi sai kiểu dữ liệu ngay khi biên dịch.

2.3.2. Backend

FastAPI là framework web Python chạy theo chuẩn ASGI, cho phép xử lý nhiều yêu cầu đồng thời. Kiểu dữ liệu của tham số và phản hồi được khai báo bằng thư viện Pydantic; từ khai báo đó, FastAPI tự kiểm tra dữ liệu đầu vào và tự sinh tài liệu giao diện lập trình theo chuẩn OpenAPI \[48\].

2.3.3. Cơ sở dữ liệu

PostgreSQL là hệ quản trị cơ sở dữ liệu quan hệ mã nguồn mở. Ngoài các ràng buộc toàn vẹn thông thường, PostgreSQL hỗ trợ kiểu dữ liệu JSONB để lưu dữ liệu bán cấu trúc có chỉ mục, mệnh đề FILTER cho phép đếm có điều kiện trong một truy vấn tổng hợp, và chỉ mục duy nhất một phần để áp ràng buộc duy nhất chỉ trên các dòng thỏa một điều kiện \[51\].

2.3.4. Đóng gói triển khai

Đề tài sử dụng Docker và Docker Compose để đóng gói toàn bộ hệ thống. Lý do: môi trường chạy mô hình học máy có nhiều thư viện phụ thuộc với ràng buộc phiên bản, đóng gói bằng container bảo đảm hệ thống chạy được trên máy khác mà không phải cài đặt lại thủ công, đồng thời phục vụ yêu cầu về khả năng triển khai nêu ở mục 4.3.2.

2.4. Kết chương

Chương này đã trình bày các kiến thức nền tảng mà đề tài sử dụng: bài toán ABSA cùng các biến thể và lý do chọn biến thể ACSA; mô hình ngôn ngữ tiền huấn luyện PhoBERT cùng yêu cầu tách từ bắt buộc; các kỹ thuật xử lý mất cân bằng lớp; cơ sở về độ tin cậy của dự đoán và kỹ thuật hiệu chuẩn bằng nhiệt độ; và các công nghệ dùng để xây dựng hệ thống. Lập luận lựa chọn công nghệ được trình bày ở mục 5.2.

Các kiến thức này đủ để triển khai phần mô hình, phần hệ thống và cơ chế rà soát thủ công của đề tài.

CHƯƠNG 3 - CÔNG TRÌNH LIÊN QUAN

Tài liệu cho chương này được tìm theo chiến lược ở Bảng 3.1. Mục 3.1 trình bày các công trình khoa học, mục 3.2 trình bày các hệ thống và phần mềm tương tự, mục 3.3 đối sánh để xác định khoảng trống nghiên cứu và định vị sản phẩm.

***Bảng 3.1.** Chiến lược tìm kiếm tài liệu*

| **Mục**                   | **Nội dung**                                                                                                                                                                                              |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Nguồn học thuật           | IEEE Xplore, Springer Link, ACM Digital Library, arXiv, ACL Anthology, ScienceDirect, Google Scholar                                                                                                      |
| Nguồn về hệ thống thực tế | Thông cáo và tài liệu chính thức của các nền tảng thương mại điện tử và các công cụ lắng nghe mạng xã hội; báo công nghệ trong và ngoài nước; ảnh chụp trực tiếp trên ứng dụng Shopee và trang web Lazada |
| Từ khóa tiếng Anh         | aspect-based sentiment analysis, ABSA Vietnamese, UIT-ViSFD, explainable recommendation, review-based recommender system, review summarization e-commerce, social listening                               |
| Từ khóa tiếng Việt        | phân tích cảm xúc theo khía cạnh, tóm tắt đánh giá sản phẩm, gợi ý sản phẩm theo đánh giá, lắng nghe mạng xã hội                                                                                          |
| Khoảng thời gian          | 2014 đến nay, lấy mốc SemEval 2014 là khởi đầu của dòng công trình ABSA hiện đại                                                                                                                          |
| Tài liệu được chọn        | 15 công trình khoa học (mục 3.1) và 10 nguồn về hệ thống thực tế (mục 3.2); số tài liệu đã xem: \[CẦN BỔ SUNG\]                                                                                           |

3.1. Công trình khoa học

3.1.1. Công trình nền tảng về ABSA

Các khảo sát chuẩn gồm công trình của Zhang và cộng sự \[1\] về các tác vụ, phương pháp và thách thức của ABSA; khảo sát của Chebolu và cộng sự \[2\] về các tập dữ liệu ABSA; và chuỗi bài toán chuẩn SemEval \[3\], vốn định nghĩa cách đánh giá được dùng rộng rãi cho tới nay.

3.1.2. Công trình về ABSA cho tiếng Việt

**SA2SL và tập dữ liệu UIT-ViSFD \[4\].** Công trình trình bày quá trình xây dựng hệ thống lắng nghe mạng xã hội dựa trên ABSA cho tiếng Việt, từ việc tạo tập dữ liệu đến xây dựng ứng dụng. Nhóm tác giả tạo UIT-ViSFD gồm 11.122 bình luận được con người gán nhãn, và đề xuất phương pháp dựa trên Bi-LSTM kết hợp fastText, đạt F1 84,48% cho tác vụ khía cạnh và 63,06% cho tác vụ cảm xúc. Hệ thống đầu ra hướng tới doanh nghiệp theo dõi dư luận.

**Le và cộng sự \[5\].** Công trình đề xuất cách tiếp cận cải tiến trên cùng tập dữ liệu bằng PhoBERT với phương pháp tiền xử lý phù hợp, so sánh với XLM-R, DistilBERT, RoBERTa và BERT. Kết quả đạt macro F1 86,03% cho tác vụ khía cạnh và 78,76% cho tác vụ cảm xúc. Đây là mốc tham chiếu chính mà đề tài hướng tới tái lập.

**UIT-ViSD4SA \[6\].** Tập dữ liệu gồm 35.396 vùng văn bản được gán nhãn trên cùng 11.122 bình luận, phục vụ bài toán phát hiện vùng. Đề tài không thực hiện biến thể này nhưng nêu để thể hiện đã khảo sát đầy đủ dòng công trình trên cùng ngữ liệu.

**Thin và Nguyen (2023) \[40\].** Công trình giải bài toán ACSA trên UIT-ViSFD theo hướng sinh văn bản: mô hình nhận câu đánh giá và sinh ra chuỗi mô tả các cặp khía cạnh và cảm xúc. Trên miền điện thoại, mô hình viT5-large đạt macro F1 81,10% cho tác vụ khía cạnh kèm cảm xúc. Cùng bảng kết quả, nhóm tác giả báo cáo PhoBERT đạt 74,44% và XLM-R đạt 74,18% khi dùng như mô hình phân loại không kèm tiền xử lý riêng. Đây là nguồn đối chiếu độc lập thứ hai trên cùng tập dữ liệu, được dùng trong lập luận chọn mô hình ở mục 5.2.4.

**ViTASA \[21\].** Công bố năm 2025, giới thiệu tập dữ liệu đa miền gồm 6.000 bình luận trải ba lĩnh vực điện thoại, nhà hàng và khách sạn, cho bài toán Targeted Aspect Sentiment Analysis. Công trình này liên quan nhưng không thay thế được UIT-ViSFD cho đề tài, vì hai lý do: phần dành cho miền điện thoại chỉ khoảng 2.000 mẫu, nhỏ hơn đáng kể so với 11.122 mẫu của UIT-ViSFD; và TASA là bài toán khác với ACSA về cấu trúc đầu ra, như đã phân tích ở Bảng 2.1.

3.1.3. Công trình về gợi ý dựa trên đánh giá và gợi ý có giải thích

Dòng công trình này liên quan trực tiếp tới tính năng lõi của đề tài. Các công trình nền tảng gồm khảo sát của Zhang và Chen về gợi ý có giải thích \[10\]; mô hình Explicit Factor Models sử dụng cảm xúc mức cụm từ để sinh giải thích \[11\]; mô hình TriRank mô hình hóa khía cạnh cho gợi ý có giải thích \[12\]; và hai công trình tại UMAP 2019 \[13\] và RecSys 2019 \[14\] về việc dùng ABSA để biện minh cho kết quả gợi ý.

Các khảo sát gần đây \[15\], \[16\] ghi nhận xu hướng kết hợp lọc cộng tác với phân tích cảm xúc và phương pháp theo khía cạnh, đồng thời xác định một số khoảng trống gồm xử lý ngôn ngữ nhiễu, căn chỉnh cảm xúc mức khía cạnh với kết quả gợi ý, và bảo đảm khả năng mở rộng.

**Điểm cần lưu ý:** phần lớn công trình trong dòng này dựa trên lọc cộng tác, tức cần ma trận tương tác giữa người dùng và sản phẩm. Đề tài không sử dụng lọc cộng tác do tập dữ liệu không có định danh người dùng, mà dùng xếp hạng dựa trên nội dung. Đây vừa là điểm khác biệt vừa là hạn chế, được nêu trung thực ở mục 8.2.

3.2. Hệ thống và phần mềm tương tự

Nhóm khảo sát hai nhóm hệ thống. Nhóm thứ nhất là các nền tảng lắng nghe mạng xã hội tại Việt Nam, phục vụ doanh nghiệp theo dõi dư luận về thương hiệu và sản phẩm. Nhóm thứ hai là tính năng tóm tắt đánh giá bằng trí tuệ nhân tạo trên các nền tảng thương mại điện tử lớn, phục vụ người mua. Bảng 3.2 tóm tắt kết quả.

***Bảng 3.2.** Các hệ thống và sản phẩm thực tế liên quan*

| **Hệ thống**                             | **Mô tả**                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SA2SL \[4\]                              | Hệ thống lắng nghe mạng xã hội xây trên chính tập dữ liệu UIT-ViSFD, do nhóm tác giả tập dữ liệu phát triển, hướng tới doanh nghiệp theo dõi dư luận                                                                                                                                                                                                                                                            |
| YouNet Media - SocialHeat \[60\], \[61\] | Nền tảng social listening của YouNet Group; phiên bản SocialHeat Generation 3 ra mắt đầu năm 2025. Bảng điều khiển có trí tuệ nhân tạo cho doanh nghiệp tự định nghĩa thuộc tính, xem cảm xúc theo từng thuộc tính và so sánh điểm mạnh, điểm yếu với đối thủ. Cùng tập đoàn có YouNet ECI, theo dõi doanh thu, giá bán và điểm đánh giá của hơn 300.000 sản phẩm trên Shopee, Lazada, Tiki, TikTok Shop \[62\] |
| Buzzmetrics \[63\]                       | Thành viên YouNet Group. Phân tích cảm xúc tự động theo bộ từ điển riêng cho hơn 40 ngành hàng, trong đó có điện tử tiêu dùng như điện thoại, kèm danh sách thuộc tính của từng ngành; kết hợp phân loại thủ công để xử lý câu mỉa mai, từ lóng                                                                                                                                                                 |
| Reputa \[64\]                            | Hệ thống social listening của Trung tâm Dịch vụ dữ liệu và Trí tuệ nhân tạo Viettel. Thu thập và phân loại sắc thái nội dung từ nhiều nguồn như Facebook, TikTok, báo điện tử; cảnh báo tin tiêu cực và tích hợp với hệ thống chăm sóc khách hàng                                                                                                                                                               |
| Kompa \[65\]                             | Nền tảng social listening dùng trí tuệ nhân tạo, phân loại cảm xúc của thảo luận thành ba mức tích cực, trung lập, tiêu cực; theo dõi báo chí, mạng xã hội, diễn đàn để phát hiện sớm khủng hoảng truyền thông                                                                                                                                                                                                  |
| Shopee \[20\]                            | Triển khai “Tóm tắt đánh giá sản phẩm” do AI tạo, giới thiệu tới người bán khoảng tháng 3/2025. Bản tóm tắt chia theo khía cạnh, mỗi khía cạnh một câu ngắn, ví dụ “Hiệu năng: Dùng rất mượt luôn ạ”, “Pin: Pin trâu dùng cả ngày vẫn còn”; không kèm tỉ lệ khen, chê hay số lượt nhắc. Bản web không hiển thị mục này (Hình 3.1)                                                                               |
| Lazada \[58\], \[59\]                    | Công bố trợ lý AI Lazzie có tính năng Smart Reviews tóm tắt đánh giá (cuối năm 2024), và năm 2025 vẫn liệt kê tóm tắt đánh giá bằng AI trong nhóm tính năng AI tạo sinh. Trang web chỉ có các thẻ lọc đánh giá như “Chất lượng cao”, “Hiệu suất tốt”, đều là thẻ khen (Hình 3.2)                                                                                                                                |
| Amazon \[19\]                            | Cung cấp Review Highlights, bản tóm tắt do AI tạo về các chủ đề phổ biến xuyên suốt các đánh giá; gần đây mở rộng sang định dạng âm thanh                                                                                                                                                                                                                                                                       |
| Tiki                                     | Tích hợp trợ lý ảo dựa trên mô hình ngôn ngữ lớn; chưa tìm thấy thông tin về tính năng tóm tắt đánh giá theo khía cạnh                                                                                                                                                                                                                                                                                          |
| Công cụ bên thứ ba                       | Nhiều tiện ích mở rộng trình duyệt tóm tắt đánh giá bằng mô hình ngôn ngữ, hoạt động bên ngoài nền tảng, không tích hợp vào luồng mua hàng chính thức                                                                                                                                                                                                                                                           |

Khảo sát cho thấy hai điều. Thứ nhất, phân tích cảm xúc đến mức thuộc tính, tương tự khía cạnh trong đề tài, đã có thị trường tại Việt Nam ở phía doanh nghiệp: Buzzmetrics dùng bộ từ điển riêng cho từng ngành hàng kèm danh sách thuộc tính \[63\], YouNet Media cho doanh nghiệp tự định nghĩa thuộc tính và so sánh với đối thủ theo từng thuộc tính \[61\]. Tuy nhiên đầu ra của nhóm này là bảng điều khiển cho bộ phận marketing, nguồn dữ liệu chủ yếu là thảo luận trên mạng xã hội, và không nền tảng nào công bố độ chính xác hay đối chiếu trên tập dữ liệu chuẩn; cũng không nền tảng nào đưa kết quả vào luồng mua hàng để người mua chọn sản phẩm. Thứ hai, ở phía người mua, Shopee đã tóm tắt đánh giá theo khía cạnh trên ứng dụng (Hình 3.1). Như vậy việc tổ chức bản tóm tắt theo khía cạnh không còn là điểm khác biệt của đề tài. Khác biệt còn lại nằm ở ba điểm: bản tóm tắt của Shopee chỉ là câu mô tả, không có tỉ lệ khen, chê hay số lượt nhắc; nội dung giống nhau với mọi người xem, người mua không chọn được tiêu chí; và không dùng để xếp hạng hay so sánh các sản phẩm với nhau. Lazada có công bố tính năng tương tự nhưng nhóm chưa thấy trên nền tảng tại Việt Nam; các thẻ lọc trên trang web của Lazada (Hình 3.2) gần với khía cạnh nhưng chỉ gồm thẻ khen, không tách khen, chê cho từng khía cạnh. Các nhận xét này được đưa vào cột đối sánh ở Bảng 3.3.

***Hình 3.1.** Mục “Tóm tắt đánh giá sản phẩm” do AI tạo trên ứng dụng Shopee, trang iPhone 16 128GB của Apple Flagship Store*

***Hình 3.2.** Phần đánh giá trên trang web Lazada, trang iPhone 16 của Apple Flagship Store*

\[CẦN BỔ SUNG\] Nguồn của Hình 3.1 và Hình 3.2: đường dẫn trang sản phẩm và ngày chụp.

**3.3. Kết chương: khoảng trống nghiên cứu và định vị sản phẩm**

***3.3.1. Đối sánh hệ thống***

***Bảng 3.3.** Đối sánh hệ thống của đề tài với các hệ thống liên quan*

| **Tiêu chí**                            | **Hệ thống của nhóm**                     | **SA2SL**                         | **Social listening tại Việt Nam (YouNet Media, Buzzmetrics, Reputa, Kompa)** | **Shopee, Lazada, Amazon**                                                           |
|-----------------------------------------|-------------------------------------------|-----------------------------------|------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Đối tượng chính                         | Người mua và quản lý ngành hàng           | Doanh nghiệp theo dõi dư luận     | Thương hiệu, bộ phận marketing                                               | Người mua                                                                            |
| Phương pháp phân tích                   | Phân loại theo danh mục khía cạnh cố định | Phân loại theo danh mục khía cạnh | Phân loại cảm xúc, có nền tảng theo thuộc tính của ngành hàng                | Mô hình ngôn ngữ sinh tóm tắt; Shopee chia theo khía cạnh, không công bố phương pháp |
| Đầu ra có cấu trúc, định lượng          | Có                                        | Có                                | Có, trên bảng điều khiển                                                     | Một phần: Shopee chia theo khía cạnh nhưng không có tỉ lệ hay số lượt                |
| Truy vết về đánh giá gốc                | Có, theo từng khía cạnh                   | Không rõ                          | Không rõ                                                                     | Có ở mức chung                                                                       |
| Xếp hạng theo khía cạnh người dùng chọn | Có, là tính năng lõi                      | Không                             | Không; so sánh thương hiệu với đối thủ                                       | Không                                                                                |
| Gợi ý có giải thích                     | Có                                        | Không                             | Không                                                                        | Không                                                                                |
| Cá nhân hóa theo tiêu chí người mua     | Có                                        | Không                             | Không                                                                        | Không, bản tóm tắt giống nhau với mọi người dùng                                     |
| Hỗ trợ tiếng Việt                       | Có                                        | Có                                | Có                                                                           | Shopee và Lazada có, Amazon không                                                    |
| Kiểm soát của con người                 | Có quy trình rà soát                      | Không nêu                         | Có ở Buzzmetrics, kết hợp gán nhãn thủ công                                  | Không công bố                                                                        |
| Công khai phương pháp và kết quả        | Có                                        | Có                                | Không công bố độ chính xác; là sản phẩm thương mại                           | Không                                                                                |

3.3.2. Đối sánh công trình khoa học

***Bảng 3.4.** Đối sánh với các công trình khoa học liên quan*

| **Tiêu chí**        | **SA2SL (2021)**  | **Le và cs. (2022)** | **Thin và Nguyen (2023)** | **ViSD4SA (2021)** | **ViTASA (2025)** | **Đề tài**                            |
|---------------------|-------------------|----------------------|---------------------------|--------------------|-------------------|---------------------------------------|
| Biến thể            | ACSA              | ACSA                 | ACSA                      | Phát hiện vùng     | TASA              | ACSA                                  |
| Mô hình             | Bi-LSTM, fastText | PhoBERT              | viT5-large (sinh văn bản) | BiLSTM-CRF         | Transformer       | PhoBERT base-v2; mô hình cơ sở TF-IDF |
| Tập dữ liệu         | UIT-ViSFD         | UIT-ViSFD            | UIT-ViSFD                 | UIT-ViSD4SA        | ViTASA            | UIT-ViSFD                             |
| Macro F1 khía cạnh  | 84,48%            | 86,03%               | \-                        | \-                 | \-                | Mục tiêu tái lập                      |
| Macro F1 cảm xúc    | 63,06%            | 78,76%               | 81,10%                    | \-                 | \-                | Mục tiêu tái lập                      |
| Xây thành hệ thống  | Có                | Không                | Không                     | Không              | Không             | Có                                    |
| Hướng tới người mua | Không             | Không                | Không                     | Không              | Không             | Có                                    |
| Có tính năng gợi ý  | Không             | Không                | Không                     | Không              | Không             | Có                                    |

3.3.3. Khoảng trống nghiên cứu

**Ghi nhận thành quả hiện có.** Nghiên cứu về ABSA tiếng Việt đã đạt kết quả đáng kể, với tập dữ liệu chuẩn UIT-ViSFD \[4\] và các mô hình dựa trên PhoBERT đạt macro F1 lần lượt 86,03% và 78,76% cho hai tác vụ \[5\]. Các nghiên cứu gần đây còn mở rộng sang nhiều miền dữ liệu và biến thể bài toán khác nhau \[21\]. Song song đó, các nền tảng thương mại điện tử lớn đã triển khai tính năng tóm tắt đánh giá bằng AI, cho thấy nhu cầu khai thác nội dung đánh giá là có thật và đã được thị trường xác nhận.

**Hạn chế của các giải pháp hiện tại.** Về dạng đầu ra, các tính năng trên nền tảng thương mại điện tử sinh văn bản tóm tắt bằng mô hình ngôn ngữ. Shopee đã chia bản tóm tắt theo khía cạnh, nhưng mỗi khía cạnh chỉ là một câu mô tả, không có tỉ lệ khen, chê hay số lượt nhắc, nên vẫn không dùng được làm đầu vào cho các thao tác lọc, xếp hạng hay so sánh. Về tính cá nhân hóa, bản tóm tắt giống nhau với mọi người dùng bất kể người mua quan tâm tiêu chí nào. Về khả năng kiểm chứng, các hệ thống thương mại không công bố phương pháp, không đối chiếu kết quả với tập dữ liệu chuẩn, và người dùng không truy vết được bản tóm tắt dựa trên những đánh giá cụ thể nào.

**Về phía nghiên cứu.** Phần lớn công trình ABSA tiếng Việt tập trung vào xây dựng tập dữ liệu hoặc tối ưu chỉ số phân loại, trong khi các công trình gợi ý có giải thích thường dựa trên dữ liệu tương tác người dùng và lọc cộng tác.

**Phát biểu khoảng trống.**

Trong phạm vi các công trình và hệ thống mà nhóm khảo sát được, vẫn còn ít nghiên cứu về một hệ thống thương mại điện tử tiếng Việt sử dụng đầu ra phân tích cảm xúc theo danh mục khía cạnh dưới dạng có cấu trúc và định lượng được, để xếp hạng sản phẩm theo đúng những tiêu chí mà từng người mua lựa chọn, đồng thời sinh giải thích truy vết được về các đánh giá nguồn, với phương pháp và kết quả được công bố và đối chiếu trên tập dữ liệu chuẩn.

3.3.4. Định vị sản phẩm

Ba trục khác biệt cốt lõi của đề tài:

1.  Đầu ra có cấu trúc và định lượng thay vì văn bản tự do, nhờ đó dùng được cho các thao tác lọc, xếp hạng và so sánh.

2.  Kết quả theo tiêu chí của từng người mua thay vì một bản tóm tắt chung cho tất cả.

3.  Minh bạch và kiểm chứng được: phương pháp công bố, kết quả đối chiếu với mốc tham chiếu, và giải thích truy vết được về đánh giá gốc.

Hệ thống của nhóm nằm ở giao điểm giữa hai nhóm giải pháp hiện có: các nền tảng thương mại điện tử có tích hợp vào luồng mua hàng nhưng đầu ra không định lượng và không cá nhân hóa; còn các hệ thống phân tích chuyên biệt có đầu ra có cấu trúc nhưng phục vụ doanh nghiệp chứ không phục vụ người mua, như SA2SL và các nền tảng lắng nghe mạng xã hội tại Việt Nam.

CHƯƠNG 4 - HỆ THỐNG ĐỀ XUẤT

4.1. Ngữ cảnh nghiệp vụ

4.1.1. Mô hình kinh doanh

Mục này xác định mô hình kinh doanh của hệ thống, trả lời câu hỏi doanh thu đến từ đâu và ai trả tiền cho ai. Đây là cơ sở để xác định các nhóm người dùng, quy trình nghiệp vụ và thứ tự ưu tiên của các chức năng.

Điểm phân biệt cốt lõi giữa các mô hình không nằm ở giao diện người dùng mà ở cách hệ thống tạo ra doanh thu. Nhóm cân nhắc ba mô hình:

- **(a) Sàn giao dịch nhiều người bán (marketplace).** Nền tảng không sở hữu hàng hóa, chỉ kết nối người bán độc lập với người mua. Doanh thu đến từ hoa hồng theo giao dịch, phí đăng bán và quảng cáo nội sàn. Ví dụ: Shopee, Lazada, Tiki.

- **(b) Nhà bán lẻ trực tuyến chuyên ngành.** Một doanh nghiệp bán sản phẩm của chính mình trực tiếp cho khách hàng, tự nhập hàng, tự định giá và tự chịu rủi ro tồn kho. Doanh thu đến từ chênh lệch giữa giá nhập và giá bán. Doanh nghiệp nắm toàn bộ dữ liệu khách hàng tại một nơi. Ví dụ tại Việt Nam: Thế Giới Di Động, FPT Shop, CellphoneS.

- **(c) Cung cấp giải pháp phần mềm cho doanh nghiệp.** Không bán hàng hóa mà bán phần mềm phân tích cho các doanh nghiệp thương mại điện tử khác. Doanh thu đến từ thuê bao định kỳ hoặc phí theo lượng sử dụng.

Các tiêu chí đối sánh được chọn sao cho mỗi tiêu chí trả lời một câu hỏi có ảnh hưởng trực tiếp tới thiết kế hệ thống:

***Bảng 4.1.** Tiêu chí đối sánh mô hình kinh doanh*

| **Tiêu chí**                        | **Lý do chọn tiêu chí**                                  |
|-------------------------------------|----------------------------------------------------------|
| Ai trả tiền cho ai                  | Xác định bản chất mô hình kinh doanh                     |
| Nguồn doanh thu chính               | Quyết định chỉ số thành công của hệ thống                |
| Ai sở hữu hàng hóa                  | Quyết định có cần quản lý tồn kho và nhập hàng không     |
| Các vai trò người dùng bắt buộc     | Quyết định phân quyền và số lượng màn hình phải xây dựng |
| Quyền truy cập dữ liệu đánh giá     | Không có dữ liệu đánh giá thì không có hệ thống          |
| Độ phức tạp hệ thống                | Quyết định tính khả thi trong thời lượng của đồ án       |
| Mức độ khớp với tên đề tài          | Tên đề tài đã được thống nhất, không thay đổi            |
| Mức độ khớp với tập dữ liệu hiện có | Tập dữ liệu không có định danh người bán lẫn người mua   |

***Bảng 4.2.** Đối sánh ba mô hình kinh doanh*

| **Tiêu chí**              | **(a) Marketplace**                             | **(b) Nhà bán lẻ**                            | **(c) Giải pháp B2B**                    |
|---------------------------|-------------------------------------------------|-----------------------------------------------|------------------------------------------|
| Ai trả tiền cho ai        | Người bán trả hoa hồng cho nền tảng             | Người mua trả trực tiếp cho doanh nghiệp      | Doanh nghiệp khách hàng trả phí thuê bao |
| Nguồn doanh thu           | Hoa hồng, phí đăng bán, quảng cáo               | Biên lợi nhuận bán hàng                       | Thuê bao, phí theo lượng dùng            |
| Ai sở hữu hàng hóa        | Người bán thứ ba                                | Chính doanh nghiệp                            | Không có hàng hóa                        |
| Vai trò bắt buộc          | Người mua, người bán, kiểm duyệt viên, quản trị | Người mua, quản lý ngành hàng, CSKH, quản trị | Khách hàng doanh nghiệp, quản trị        |
| Truy cập dữ liệu đánh giá | Có                                              | Có toàn quyền                                 | Không - phụ thuộc khách hàng             |
| Độ phức tạp               | Cao                                             | Trung bình                                    | Trung bình                               |
| Khớp tên đề tài           | Khớp                                            | Khớp                                          | Không khớp                               |
| Khớp tập dữ liệu          | Kém                                             | Khớp                                          | Kém                                      |

**Quyết định:** hệ thống là một website bán lẻ trực tuyến chuyên ngành hàng thiết bị điện tử. Doanh nghiệp tự nhập hàng từ nhà phân phối và bán trực tiếp cho người tiêu dùng.

**Lý do thứ nhất - khớp với cấu trúc dữ liệu hiện có.** Tập dữ liệu UIT-ViSFD không có định danh người bán lẫn người mua. Mô hình một người bán duy nhất là mô hình duy nhất trong ba mô hình không đòi hỏi bổ sung thêm chiều dữ liệu nào ngoài chiều sản phẩm, vốn đã được quyết định mô phỏng có kiểm soát.

**Lý do thứ hai - có tiền lệ thị trường rõ ràng.** Đây là mô hình chủ đạo của ngành bán lẻ thiết bị điện tử tại Việt Nam, với các doanh nghiệp như Thế Giới Di Động, FPT Shop và CellphoneS.

**Lý do thứ ba - nhà bán lẻ có động cơ kinh tế rõ ràng.** Ngành bán lẻ thiết bị điện tử có biên lợi nhuận ròng mỏng, chỉ ở mức vài phần trăm. Trong bối cảnh đó, một cải thiện nhỏ ở tỉ lệ chuyển đổi hoặc ở độ chính xác khi quyết định nhập hàng đều tác động rõ rệt lên lợi nhuận. Số liệu công bố của doanh nghiệp đầu ngành cho thấy rõ điều này: năm 2025, Công ty CP Đầu tư Thế Giới Di Động đạt doanh thu thuần 156.166 tỷ đồng \[24\] và lợi nhuận sau thuế khoảng 7.076 tỷ đồng \[25\], tương ứng biên lợi nhuận ròng khoảng 4,5%; doanh thu kênh trực tuyến đạt khoảng 9.200 tỷ đồng, chiếm 5,9% tổng doanh thu \[24\]. Trên một nền doanh thu trực tuyến quy mô nghìn tỷ với biên lợi nhuận mỏng như vậy, mỗi điểm phần trăm cải thiện ở tỉ lệ chuyển đổi hoặc mỗi điểm phần trăm giảm ở tỉ lệ trả hàng đều chuyển thành một khoản tiền đáng kể. Đây là cơ chế quy đổi giá trị của tính năng phân tích đánh giá thành tiền, dù là gián tiếp.

**Lý do thứ tư - thị trường sàn giao dịch đã tập trung tới mức không còn chỗ cho một sàn mới.** Theo báo cáo thị trường của Metric, tổng doanh số bốn sàn Shopee, TikTok Shop, Lazada và Tiki năm 2025 đạt khoảng 429.700 tỷ đồng, tăng 34,75% so với năm 2024. Trong đó Shopee chiếm 56,04% và TikTok Shop chiếm 41,31% doanh số, tức hai nền tảng nắm khoảng 97,35% thị phần; các sàn còn lại cộng lại chỉ khoảng 3%. Số nhà bán hoạt động cũng giảm 7,43%, từ khoảng 650.000 xuống khoảng 601.800 \[23\]. Với hiệu ứng mạng lưới hai phía ở mức độ này, mô hình sàn giao dịch không khả thi với một nhóm ba sinh viên, kể cả ở mức mô phỏng có ý nghĩa.

**Lý do thứ năm - môi trường pháp lý năm 2026 siết chặt nghĩa vụ của nền tảng trung gian.** Luật Thương mại điện tử số 122/2025/QH15, được Quốc hội thông qua ngày 10/12/2025 và có hiệu lực từ 01/7/2026, quy định trách nhiệm của chủ quản nền tảng thương mại điện tử, trong đó có việc xác thực người bán \[26\]. Nhà bán lẻ bán hàng của chính mình không phải nền tảng trung gian nên không gánh nhóm nghĩa vụ này. Tuy nhiên nghĩa vụ về bảo vệ dữ liệu cá nhân vẫn áp dụng, được trình bày ở mục 4.1.4.

**Các mô hình đã loại.** Mô hình marketplace bị loại vì làm phình phạm vi ngoài khả năng thực hiện, đòi hỏi thêm các chức năng quản lý người bán, duyệt sản phẩm và đối soát thanh toán, đồng thời buộc phải mô phỏng thêm chiều người bán. Mô hình giải pháp B2B bị loại vì không khớp tên đề tài, làm mất trải nghiệm mua hàng vốn là nơi tính năng lõi phát huy tác dụng, và trùng hướng với hệ thống SA2SL \[4\].

4.1.2. Dòng tiền và cấu trúc chi phí

Hình 4.1 thể hiện dòng hàng và dòng tiền của mô hình nhà bán lẻ: hàng đi từ nhà phân phối qua doanh nghiệp tới người tiêu dùng, tiền đi theo chiều ngược lại.

***Hình 4.1.** Dòng hàng và dòng tiền của mô hình nhà bán lẻ*

Người mua trả tiền hàng trực tiếp cho doanh nghiệp. Doanh nghiệp trả tiền hàng cho nhà phân phối. Không có bên thứ ba nào trả hoa hồng. Cấu trúc chi phí gồm giá vốn hàng bán, vận hành kho và giao hàng, hạ tầng công nghệ, nhân sự chăm sóc khách hàng, và chi phí cơ hội của hàng tồn kho khi nhập sai sản phẩm.

Trong luồng tiền trên, đồ án hiện thực chiều bán lẻ tới người tiêu dùng ở mức trình diễn: đơn hàng, tồn kho, thanh toán khi nhận hàng và thanh toán trực tuyến giả lập (mục 5.3.1). Giao dịch với nhà phân phối, kế toán và cổng thanh toán thật không được hiện thực; các nội dung đó được mô hình hóa nhằm làm rõ bối cảnh.

4.1.3. Giá trị kinh doanh của tính năng phân tích đánh giá

Nghiên cứu của Trung tâm Spiegel thuộc Đại học Northwestern \[18\] đo tác động của đánh giá trực tuyến lên quyết định mua. Ba kết quả của nghiên cứu liên quan trực tiếp tới đề tài. Thứ nhất, sản phẩm có năm đánh giá có khả năng được mua cao hơn 270% so với sản phẩm chưa có đánh giá nào. Thứ hai, tác động lớn hơn ở sản phẩm giá cao: tỉ lệ chuyển đổi tăng 380%, so với 190% ở sản phẩm giá thấp, đúng với đặc điểm ngành hàng thiết bị điện tử. Thứ ba, nhãn người mua đã xác thực làm khả năng mua tăng 15%; đây là căn cứ cho quy tắc chỉ người đã nhận hàng mới viết được đánh giá (QT-02).

***Bảng 4.3.** Ánh xạ tính năng sang giá trị kinh doanh*

| **Tính năng**                            | **Người hưởng lợi**     | **Giá trị kinh doanh**                                                           |
|------------------------------------------|-------------------------|----------------------------------------------------------------------------------|
| Tóm tắt đánh giá theo khía cạnh          | Người mua               | Rút ngắn thời gian tìm hiểu, giảm do dự                                          |
| Gợi ý theo khía cạnh ưu tiên             | Người mua               | Chọn đúng sản phẩm hợp nhu cầu, tăng tỉ lệ chuyển đổi và giảm tỉ lệ trả hàng     |
| So sánh sản phẩm theo khía cạnh          | Người mua               | Hỗ trợ giai đoạn cân nhắc cuối                                                   |
| Chỉ người đã nhận hàng mới được đánh giá | Người mua, doanh nghiệp | Đánh giá đến từ người dùng thật của sản phẩm, nên số liệu khía cạnh đáng tin hơn |
| Bảng phân tích phản hồi                  | Quản lý ngành hàng      | Biết sản phẩm bị chê ở điểm nào, quyết định nhập hàng chính xác hơn              |
| Tra cứu đánh giá theo khía cạnh          | Chuyên viên CSKH        | Xử lý khiếu nại nhanh hơn                                                        |

4.1.4. Chính sách, vấn đề pháp lý và đạo đức

Phần này nêu các ràng buộc về pháp lý và đạo đức mà hệ thống phải tuân thủ.

**Giấy phép sử dụng dữ liệu.** Tập dữ liệu UIT-ViSFD được cho phép sử dụng miễn phí cho mục đích nghiên cứu, với yêu cầu trích dẫn công trình gốc \[4\]. Đề tài tuân thủ yêu cầu này. Nhóm không phân phối lại dữ liệu thô và không sử dụng cho mục đích thương mại.

**Quyền riêng tư của người viết đánh giá.** Các bình luận trong tập dữ liệu là nội dung do người dùng thật viết. Hệ thống không hiển thị bất kỳ thông tin định danh nào của người viết, và tập dữ liệu gốc cũng không chứa thông tin này.

**Bảo vệ dữ liệu cá nhân của người mua.** Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, thông qua ngày 26/6/2025 và có hiệu lực từ 01/01/2026, đặt mức phạt tiền tối đa 3 tỷ đồng cho phần lớn hành vi vi phạm, riêng vi phạm về chuyển dữ liệu cá nhân ra nước ngoài có thể bị phạt tới 5% doanh thu của năm liền trước \[27\]. Việc lưu lại các tiêu chí ưu tiên của người mua để cá nhân hóa kết quả xếp hạng là hành vi xử lý dữ liệu cá nhân, nên hệ thống phải xin sự đồng ý trước khi lưu; nếu người mua không đồng ý, các tiêu chí chỉ tồn tại trong phiên làm việc. Ở Giai đoạn 1, chức năng gợi ý chỉ giữ tiêu chí trong phiên; cơ chế xin đồng ý (yêu cầu S4 - lưu tiêu chí ưu tiên có xin đồng ý) được hiện thực ở Giai đoạn 2.

**Thông tin giao hàng.** Đơn hàng chứa họ tên, số điện thoại và địa chỉ người nhận, cũng là dữ liệu cá nhân. Hệ thống chỉ dùng các thông tin này để xử lý đơn; chỉ chủ đơn và nhân viên bán hàng xem được. Khi trình diễn, nhóm chỉ dùng thông tin giả. Hệ thống không thu và không lưu số thẻ hay bất kỳ thông tin thanh toán nào, vì thanh toán trực tuyến chỉ được giả lập.

**Dữ liệu lưu trên trình duyệt.** Ba loại dữ liệu chỉ được lưu trên trình duyệt của người dùng: danh sách sản phẩm đã lưu (tối đa 50), danh sách sản phẩm đang so sánh (tối đa 3) và năm từ khóa tìm kiếm gần nhất. Người dùng tự tạo các dữ liệu này; chúng không được gửi về máy chủ và không được dùng để xếp hạng, nên khác với tiêu chí ưu tiên lưu theo tài khoản ở UC09 (lưu tiêu chí ưu tiên) và không cần bước xin đồng ý. Người dùng bỏ được từng mục, hoặc xóa toàn bộ bằng cách xóa dữ liệu trình duyệt.

**Minh bạch về dữ liệu mô phỏng.** Danh mục sản phẩm của hệ thống là dữ liệu mô phỏng. Nhóm công bố rõ điều này trong báo cáo, trong data card của đề tài, khi trình diễn, và ở trang Điều khoản sử dụng của bản triển khai; trang này cũng nêu rõ thanh toán trực tuyến chỉ là giả lập, và đường dây nóng, Zalo, email của cửa hàng hiển thị trên giao diện cũng là thông tin mô phỏng; các cam kết bán hàng (hàng chính hãng, bảo hành 12 tháng, đổi trả 7 ngày, giao toàn quốc) là chính sách mẫu của cửa hàng mô phỏng. Các màn hình nghiệp vụ được thiết kế như sản phẩm vận hành thật nên không đặt ghi chú trình diễn trên từng màn hình (mục 5.3.8). Việc không công bố sẽ khiến người xem hiểu nhầm rằng kết quả xếp hạng phản ánh chất lượng sản phẩm thật trên thị trường.

**Ảnh sản phẩm.** Ảnh sản phẩm lấy từ trang của hãng sản xuất và của nhà bán lẻ CellphoneS, chỉ dùng để minh họa trong đồ án, không dùng để mua bán; trang Điều khoản sử dụng nêu rõ điều này. Nguồn của từng ảnh được ghi lại trong kho mã nguồn giao diện.

**Trách nhiệm với kết quả do mô hình sinh ra.** Mô hình phân tích có sai sót, đặc biệt với các câu mỉa mai hoặc khen chê lẫn lộn. Hệ thống không trình bày kết quả phân tích như một phán quyết tuyệt đối, mà luôn cho phép người dùng truy vết về các đánh giá gốc để tự kiểm chứng. Cơ chế rà soát thủ công với các kết quả có độ tin cậy thấp được trình bày ở mục 4.2.4.

**Tránh so sánh gây bất lợi cho thương hiệu có thật.** Vì danh mục sản phẩm là mô phỏng, kết quả xếp hạng không được trình bày như đánh giá về sản phẩm thương mại có thật. Sản phẩm Nhóm B mang tên và hãng hư cấu, nên số liệu ghép ngẫu nhiên không gắn với một sản phẩm hay thương hiệu có thật nào; chỉ tám dòng máy Nhóm A mang tên thật, vì bình luận của chúng thật sự nói về các dòng máy đó. Trong báo cáo và khi trình bày, nhóm nêu rõ đây là minh họa cơ chế hoạt động.

4.2. Mô tả hệ thống

4.2.1. Tổng quan về hệ thống

Hệ thống là một website bán lẻ trực tuyến chuyên ngành hàng thiết bị điện tử, trong đó cảm xúc khách hàng ở mức khía cạnh được trích xuất tự động từ đánh giá và đưa trực tiếp vào trải nghiệm mua hàng dưới dạng gợi ý có giải thích.

Hệ thống phục vụ năm nhóm người dùng:

***Bảng 4.4.** Các nhóm người dùng trọng tâm*

| **Nhóm**                                         | **Vai trò**              | **Nhu cầu chính**                                                                                                                                                              |
|--------------------------------------------------|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Người mua (End-user)                             | Người dùng cuối          | Tìm sản phẩm phù hợp với các tiêu chí mình ưu tiên; hiểu nhanh ưu và nhược điểm của sản phẩm mà không phải đọc hàng trăm đánh giá                                              |
| Nhân viên bán hàng                               | Người vận hành nghiệp vụ | Xem đơn mới, xác nhận đơn, cập nhật trạng thái đóng gói và giao hàng, hủy đơn không hợp lệ kèm lý do                                                                           |
| Quản lý ngành hàng (Business Admin)              | Quản trị viên nghiệp vụ  | Theo dõi bảng điều khiển tổng quan; phân tích mức độ hài lòng theo từng khía cạnh để định vị lỗi kỹ thuật hoặc lỗi vận hành; ra quyết định nhập hàng                           |
| Chuyên viên chăm sóc khách hàng                  | Người vận hành nghiệp vụ | Tra cứu đánh giá theo khía cạnh và cực cảm xúc để xử lý khiếu nại; rà soát và hiệu chỉnh các nhãn có độ tin cậy thấp                                                           |
| Quản trị viên hệ thống và nền tảng AI (IT Admin) | Quản trị viên kỹ thuật   | Quản lý tài khoản và phân quyền theo vai trò; duy trì hạ tầng; giám sát độ trễ suy luận; quản lý phiên bản mô hình, lịch chạy phân tích theo batch và quy trình tái huấn luyện |

Hình 4.2 là sơ đồ ngữ cảnh của hệ thống. Năm nhóm người dùng ở Bảng 4.4 trao đổi dữ liệu trực tiếp với hệ thống, và tập dữ liệu UIT-ViSFD là nguồn đánh giá ban đầu. Lượt phân tích theo lịch do quản trị viên hệ thống đặt, nên sơ đồ không có tác nhân lập lịch riêng.

***Hình 4.2.** Sơ đồ ngữ cảnh của hệ thống*

4.2.2. Các vấn đề nghiên cứu

Đề tài đặt ra bốn câu hỏi nghiên cứu:

***Bảng 4.5.** Các vấn đề nghiên cứu của đề tài*

| **Mã** | **Câu hỏi nghiên cứu**                                                                                                                                              |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| VĐ-1   | Số sao đánh giá che giấu bao nhiêu thông tin so với phân tích cảm xúc theo khía cạnh? Với cùng một mức sao, hồ sơ cảm xúc theo các khía cạnh khác biệt đến mức nào? |
| VĐ-2   | Giải pháp nào trong các giải pháp được hiện thực cho kết quả tốt hơn trên cùng tập dữ liệu, và khoảng cách so với kết quả đã công bố là bao nhiêu?                  |
| VĐ-3   | Giá trị nào của tham số làm mịn cho sai số ước lượng điểm khía cạnh nhỏ nhất?                                                                                       |
| VĐ-4   | Xếp hạng theo khía cạnh người mua lựa chọn có cho kết quả khác biệt so với xếp hạng theo số sao trung bình không?                                                   |

4.2.3. Các thách thức và khó khăn cần được giải quyết

**Thách thức 1 - Tập dữ liệu không có định danh sản phẩm.** Đây là khó khăn lớn nhất. Nhóm đã kiểm định giả thuyết trích xuất tên sản phẩm từ nội dung bình luận nhưng kết quả cho thấy không khả thi: chỉ 13,3% bình luận có nêu tên máy, độ chính xác của nhãn khoảng 68% khi kiểm tra thủ công 25 mẫu, và chỉ 10 dòng máy đạt từ 20 bình luận trở lên. Kiểm định hoán vị cho thấy dữ liệu đã được xáo trộn hoàn toàn, không còn dấu vết thứ tự thu thập. Hướng xử lý trình bày ở mục 4.3.3.

**Thách thức 2 - Mất cân bằng lớp nghiêm trọng.** Khía cạnh Lưu trữ chỉ xuất hiện trong 132 bình luận, chiếm 1,2%, nghĩa là tập kiểm thử chỉ còn khoảng 26 mẫu. Vì macro F1 cho mỗi khía cạnh trọng số bằng nhau, khía cạnh này đóng góp một phần mười vào điểm số tổng thể dù dữ liệu rất ít. Hướng xử lý: áp dụng hàm mất mát có trọng số, báo cáo riêng kết quả của khía cạnh này kèm ghi chú về độ tin cậy.

**Thách thức 3 - Đặc thù ngôn ngữ của đánh giá tiếng Việt.** Teencode, viết tắt, lỗi chính tả và đặc biệt là mỉa mai. Câu “pin trâu ghê, sáng đầy chiều hết” mang từ ngữ tích cực nhưng ý nghĩa tiêu cực. Đây là nhóm lỗi khó nhất và nhóm dự kiến phân tích riêng ở Chương 7.

4.2.4. Cách tiếp cận khai thác trí tuệ nhân tạo

Hệ thống áp dụng kết hợp hai cơ chế giám sát, phân chia theo từng tính năng dựa trên mức độ rủi ro và khối lượng dữ liệu.

**Human-on-the-loop - giám sát trên diện rộng.** Áp dụng cho phân tích hàng loạt đánh giá theo batch (batch processing: gom nhiều đánh giá lại và phân tích trong một lượt chạy, thay vì phân tích từng đánh giá ngay khi được gửi lên), tổng hợp thống kê lên bảng điều khiển, xếp hạng gợi ý và phân tích tức thời. Mô hình tự động đưa ra kết quả có hiệu lực ngay; quản lý ngành hàng giám sát ở mức tổng thể, theo dõi chỉ số và can thiệp khi phát hiện biến động bất thường. Một khía cạnh được coi là bất thường khi thỏa quy tắc thống kê IQR trình bày ở mục 5.3.6, thay vì dựa vào cảm nhận của người theo dõi.

**Human-in-the-loop - con người tham gia vào quyết định.** Áp dụng cho kiểm định chất lượng nhãn và quy trình tái huấn luyện. Kết quả có độ tin cậy thấp được đưa vào hàng đợi rà soát; chuyên viên chăm sóc khách hàng xác nhận hoặc hiệu chỉnh nhãn; các mẫu đã hiệu chỉnh tạo thành vòng phản hồi làm dữ liệu bổ sung cho tinh chỉnh lại mô hình. Người viết đánh giá cũng tham gia vòng này: ngay sau khi gửi, họ xem các khía cạnh hệ thống nhận ra và có thể xác nhận, sửa cực cảm xúc, bỏ hoặc thêm khía cạnh (UC10 - viết đánh giá). Phần người viết sửa được lưu tách khỏi nhãn của mô hình và chỉ được dùng sau khi chuyên viên chăm sóc khách hàng xác nhận ở hàng đợi rà soát, vì người viết có thể sửa tùy tiện; hàng đợi này thuộc Giai đoạn 2, nên ở Giai đoạn 1 phần sửa chỉ được lưu lại. Quản trị viên hệ thống phê duyệt hai lần, mỗi lần được ghi vết riêng: lần thứ nhất trước khi đưa mô hình mới vào vận hành, lần thứ hai trước khi công bố kết quả phân tích lại toàn bộ dữ liệu bằng mô hình mới (QT-04 - kiểm soát chất lượng phân tích và cập nhật mô hình). Không bước nào diễn ra tự động.

**Về ngưỡng độ tin cậy.** Nhóm không ấn định một con số cố định từ đầu. Điểm tin cậy của mô hình trước hết được hiệu chuẩn bằng kỹ thuật nhiệt độ, vì điểm softmax thô của mạng nơ-ron sâu thường tự tin thái quá \[22\] (mục 2.2.5). Ngưỡng rà soát sau đó được chọn trên tập kiểm định theo quy trình ở mục 5.3.6.

4.3. Yêu cầu

4.3.1. Yêu cầu chức năng

***Bảng 4.6.** Danh mục yêu cầu chức năng*

| **Mã** | **Yêu cầu chức năng**                                                                                                                                                                                     | **Nhóm người dùng** |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| C1     | Duyệt danh mục, tìm kiếm và lọc sản phẩm                                                                                                                                                                  | Người mua           |
| C2     | Xem biểu đồ cảm xúc theo khía cạnh trên trang chi tiết sản phẩm                                                                                                                                           | Người mua           |
| C3     | Xem các đánh giá thật đã được phân loại theo khía cạnh                                                                                                                                                    | Người mua           |
| C4     | Gợi ý sản phẩm theo các khía cạnh ưu tiên, kèm câu giải thích                                                                                                                                             | Người mua           |
| C5     | So sánh nhiều sản phẩm theo từng khía cạnh                                                                                                                                                                | Người mua           |
| C6     | Viết đánh giá gồm nội dung và số sao cho sản phẩm trong đơn đã giao; mỗi sản phẩm trong đơn được đánh giá một lần; sau khi gửi, người viết xem các khía cạnh hệ thống nhận ra và có thể xác nhận hoặc sửa | Người mua           |
| C7     | Gửi yêu cầu hỗ trợ hoặc khiếu nại                                                                                                                                                                         | Người mua           |
| C8     | Giỏ hàng: thêm, sửa số lượng, xóa sản phẩm; không cho vượt số lượng tồn kho                                                                                                                               | Người mua           |
| C9     | Đặt hàng từ giỏ: nhập thông tin nhận hàng, kiểm tra và trừ tồn kho                                                                                                                                        | Người mua           |
| C10    | Thanh toán khi nhận hàng (COD) hoặc thanh toán trực tuyến giả lập, không kết nối cổng thật                                                                                                                | Người mua           |
| C11    | Theo dõi đơn hàng của tôi; tự hủy đơn khi đơn chưa được xác nhận                                                                                                                                          | Người mua           |
| A1     | Phân tích khía cạnh và cảm xúc cho một đánh giá                                                                                                                                                           | Hệ thống            |
| A2     | Phân tích tức thời một đoạn văn bản do người dùng nhập                                                                                                                                                    | Mọi vai trò         |
| A3     | Phân loại đối tượng của phản hồi (sản phẩm, người bán, vận chuyển, nền tảng, không liên quan) bằng luật từ khóa                                                                                           | Hệ thống            |
| B1     | Bảng điều khiển phân tích phản hồi theo khía cạnh                                                                                                                                                         | Quản lý ngành hàng  |
| B2     | Tra cứu đánh giá theo khía cạnh và cực cảm xúc                                                                                                                                                            | CSKH                |
| B3     | Hàng đợi sàng lọc bình luận đã gắn tag: nội dung bị gắn cờ kiểm duyệt và nhãn có độ tin cậy thấp                                                                                                          | CSKH                |
| B4     | Gắn cờ khía cạnh có điểm chê bất thường theo quy tắc IQR                                                                                                                                                  | Quản lý ngành hàng  |
| B5     | Hàng đợi yêu cầu hỗ trợ theo khía cạnh; cấp mã yêu cầu và gửi xác nhận đã tiếp nhận                                                                                                                       | CSKH                |
| B6     | Quản lý danh mục sản phẩm: thêm, sửa, ngừng kinh doanh                                                                                                                                                    | Quản lý ngành hàng  |
| B7     | Xử lý đơn hàng: xác nhận, cập nhật trạng thái giao hàng, hủy đơn kèm lý do                                                                                                                                | Nhân viên bán hàng  |
| B8     | Nhập và điều chỉnh tồn kho thủ công (việc trừ và hoàn tồn khi đặt, hủy đơn thuộc C9 và B7)                                                                                                                | Quản lý ngành hàng  |
| S1     | Đăng nhập, đăng ký và phân quyền theo năm vai trò                                                                                                                                                         | Mọi vai trò         |
| S2     | Quản lý tài khoản và theo dõi thông số mô hình                                                                                                                                                            | IT Admin            |
| S3     | Kết xuất kết quả đã lọc ra tệp báo cáo                                                                                                                                                                    | Quản lý ngành hàng  |
| S4     | Xin sự đồng ý trước khi lưu tiêu chí ưu tiên của người mua; không đồng ý thì chỉ giữ trong phiên                                                                                                          | Người mua           |
| S5     | Chạy lại phân tích theo batch (chạy ngay hoặc theo lịch do quản trị viên đặt), sinh báo cáo khác biệt, kèm hai bước duyệt của quản trị viên hệ thống                                                      | IT Admin            |

4.3.2. Yêu cầu phi chức năng

***Bảng 4.7.** Danh mục yêu cầu phi chức năng*

| **Mã** | **Tiêu chí**                      | **Ngưỡng đặt ra**                                                                                                                                             | **Cách kiểm chứng**                                         |
|--------|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| NF-01  | Độ chính xác của mô hình          | Macro F1 nhận diện khía cạnh (mười khía cạnh) từ 80% trở lên; macro F1 cảm xúc trên 30 cặp khía cạnh#cực từ 70% trở lên (mục 2.1.2)                           | Đánh giá trên tập kiểm thử                                  |
| NF-02  | Hiệu năng của giao diện lập trình | Phân vị thứ 95 của thời gian phản hồi dưới 1.000ms ở mức 100 người dùng đồng thời                                                                             | Kiểm thử tải                                                |
| NF-03  | Độ trễ phân tích tức thời         | Phân vị thứ 95 của thời gian suy luận dưới 150ms cho một đoạn văn bản, chạy trên CPU, tính cả bước tách từ                                                    | Đo trực tiếp, báo cáo kèm cấu hình phần cứng                |
| NF-04  | Bảo mật                           | Xác thực bằng token, mã hóa mật khẩu, phân quyền theo vai trò                                                                                                 | Kiểm thử phân quyền theo từng vai trò                       |
| NF-05  | Khả năng triển khai               | Toàn hệ thống khởi động được bằng một lệnh duy nhất                                                                                                           | Chạy thử trên máy sạch                                      |
| NF-06  | Khả năng sử dụng                  | Giao diện tương thích các kích thước màn hình phổ biến                                                                                                        | Kiểm thử thủ công trên nhiều thiết bị                       |
| NF-07  | Toàn vẹn đơn hàng                 | Không bán vượt tồn kho khi nhiều người đặt cùng lúc; mỗi đơn có tối đa một lần thanh toán thành công; gửi lặp cùng một yêu cầu đặt hàng không tạo đơn thứ hai | Kiểm thử đồng thời và gửi lặp yêu cầu (TC-33, TC-34, TC-37) |

4.3.3. Yêu cầu dữ liệu

Yêu cầu dữ liệu gồm hai phần. Phần thứ nhất là dữ liệu vận hành mà hệ thống tạo ra, tiếp nhận và lưu giữ. Đây là căn cứ trực tiếp cho thiết kế cơ sở dữ liệu ở mục 5.3.5. Phần thứ hai là dữ liệu dùng để huấn luyện và đánh giá mô hình, cùng các quy tắc dựng danh mục sản phẩm từ tập dữ liệu đó.

***Dữ liệu vận hành của hệ thống***

Mỗi yêu cầu dữ liệu nêu nguồn, các ràng buộc phải bảo đảm, quy mô dự kiến ở phạm vi trình diễn, và ai được xem hoặc sửa. Tên bảng hiện thực yêu cầu đó ghi trong ngoặc ở cột thứ hai.

***Bảng 4.8.** Yêu cầu dữ liệu vận hành của hệ thống*

| **Mã** | **Nhóm dữ liệu và bảng**                                                                                                                                                                                        | **Nguồn**                                                                                                                                             | **Yêu cầu chính**                                                                                                                                                                                                                                                                                                                                                                                 | **Quy mô, lưu giữ và quyền truy cập**                                                                                                                     |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| DR-01  | Tài khoản người dùng (users, auth_sessions)                                                                                                                                                                     | Người mua tự đăng ký; tài khoản của bốn vai trò nhân viên do quản trị hệ thống tạo (UC19); tài khoản quản trị đầu tiên được tạo khi khởi tạo hệ thống | Email duy nhất; mật khẩu chỉ lưu dạng băm; mỗi tài khoản đúng một vai trò; phiên đăng nhập hủy được khi đăng xuất                                                                                                                                                                                                                                                                                 | Vài chục tài khoản. Lưu tới khi tài khoản bị vô hiệu hóa; chủ tài khoản và quản trị hệ thống                                                              |
| DR-02  | Danh mục sản phẩm, tồn kho và khía cạnh (brands, products, aspects)                                                                                                                                             | Nhóm nhập theo quy tắc ở phần dưới: Nhóm A từ tên máy nhận dạng được, Nhóm B mô phỏng                                                                 | Giá lớn hơn 0; tồn kho không âm; mỗi sản phẩm thuộc một hãng và một trong hai nhóm A, B; thông số kỹ thuật dạng có cấu trúc, khác nhau theo dòng máy; mười khía cạnh lưu thành bảng tra cứu gồm mã, tên tiếng Việt và thứ tự hiển thị                                                                                                                                                             | 8 sản phẩm Nhóm A cộng 22 sản phẩm Nhóm B. Công khai để xem; quản lý ngành hàng sửa; tồn kho chỉ đổi qua đặt hàng, hủy đơn hoặc điều chỉnh thủ công       |
| DR-03  | Đánh giá sản phẩm (reviews)                                                                                                                                                                                     | Nạp từ UIT-ViSFD; hoặc người mua viết sau khi nhận hàng                                                                                               | Nội dung không rỗng; số sao từ 1 đến 5; luôn ghi nguồn. Đánh giá nạp giữ chỉ số dòng gốc để truy ngược; đánh giá của người mua gắn đúng một dòng đơn đã giao, đúng sản phẩm của dòng đơn đó, và mỗi dòng đơn tối đa một đánh giá                                                                                                                                                                  | 11.122 đánh giá nạp sẵn, cộng phần phát sinh khi trình diễn. Lưu lâu dài; nội dung công khai, không hiển thị thông tin định danh người viết               |
| DR-04  | Giỏ hàng và đơn hàng (cart_items, orders, order_items, order_status_history)                                                                                                                                    | Người mua tạo; nhân viên bán hàng cập nhật trạng thái                                                                                                 | Số lượng lớn hơn 0; đơn lưu bản sao tên và đơn giá tại thời điểm mua; tổng tiền bằng tạm tính cộng phí giao; mã đơn duy nhất; mọi lần đổi trạng thái có lịch sử kèm người thực hiện; trạng thái chỉ đổi theo lược đồ trạng thái                                                                                                                                                                   | Vài trăm đơn khi trình diễn và kiểm thử. Thông tin nhận hàng là dữ liệu cá nhân: chỉ chủ đơn và nhân viên bán hàng xem; trình diễn chỉ dùng thông tin giả |
| DR-05  | Thanh toán (payments)                                                                                                                                                                                           | Hệ thống tạo khi đặt hàng; kết quả từ trang giả lập hoặc khi nhân viên xác nhận đã thu tiền COD                                                       | Không lưu thông tin thẻ; số tiền bằng tổng tiền của đơn; mỗi đơn có tối đa một lần thanh toán thành công; trạng thái thanh toán chỉ lưu ở một nơi                                                                                                                                                                                                                                                 | Một đến vài bản ghi mỗi đơn. Chủ đơn và nhân viên bán hàng                                                                                                |
| DR-06  | Kết quả phân tích (model_versions, analysis_runs, analysis_results, aspect_sentiments, product_aspect_summary, run_metrics)                                                                                     | Lượt chạy batch của mô hình                                                                                                                           | Mỗi đánh giá có đúng một kết quả trong một lượt; độ tin cậy từ 0 đến 1; mỗi lượt gắn một phiên bản mô hình; giao diện chỉ đọc lượt đã công bố                                                                                                                                                                                                                                                     | Khoảng 11.000 kết quả, mỗi kết quả tối đa 10 nhãn khía cạnh, cho mỗi lượt. Giữ các lượt cũ để so sánh và quay lại; quản trị hệ thống chạy và công bố      |
| DR-07  | Tham số tính điểm (aspect_priors)                                                                                                                                                                               | Đo trên tập huấn luyện và Nhóm A (mục 5.3.6, 7.3.3)                                                                                                   | P_global (tỉ lệ khen) và P_global_neg (tỉ lệ chê) từ 0 đến 1 cho mỗi khía cạnh, tổng hai tỉ lệ không vượt 1; C lớn hơn 0; thay đổi bằng cập nhật dữ liệu, không sửa mã                                                                                                                                                                                                                            | 10 dòng. Quản trị hệ thống                                                                                                                                |
| DR-08  | Văn bản phân tích tức thời (không lưu)                                                                                                                                                                          | Người dùng nhập ở UC06                                                                                                                                | Không được lưu vào bất kỳ bảng nào; không tính vào thống kê                                                                                                                                                                                                                                                                                                                                       | \-                                                                                                                                                        |
| DR-09  | Dữ liệu vận hành của khu quản trị (review_aspect_feedback, inventory_movements, audit_logs, batch_schedule); dữ liệu của các chức năng chưa hiện thực (support_tickets, label_reviews, user_preference_aspects) | Yêu cầu hỗ trợ, rà soát nhãn, phần người viết sửa khía cạnh, điều chỉnh tồn kho, nhật ký thao tác, lịch chạy batch; tiêu chí ưu tiên                  | Yêu cầu hỗ trợ có mã theo dõi và có thể gắn mã đơn; mỗi nhãn chỉ rà soát một lần; phần người viết sửa lưu tách khỏi nhãn của mô hình, mỗi đánh giá gửi một lần; mọi thay đổi tồn kho có lý do và người thực hiện; nhật ký chỉ thêm, không sửa, ghi các thao tác liệt kê ở UC19; lịch chạy batch chỉ có một dòng, chu kỳ lớn hơn 0 ngày; tiêu chí ưu tiên chỉ lưu khi người mua đồng ý (mục 4.1.4) | Theo vận hành. Theo ma trận RACI ở Bảng 5.18                                                                                                              |

***Dữ liệu huấn luyện, đánh giá mô hình và danh mục sản phẩm***

**Nguồn dữ liệu.** Đề tài sử dụng tập dữ liệu UIT-ViSFD \[4\], \[29\], gồm 11.122 bình luận đánh giá về điện thoại thông minh, do nhóm nghiên cứu tại Trường Đại học Công nghệ Thông tin - Đại học Quốc gia Thành phố Hồ Chí Minh gán nhãn thủ công theo mười khía cạnh và ba cực cảm xúc, chia sẵn thành tập huấn luyện 7.786 mẫu, kiểm định 1.112 mẫu và kiểm thử 2.224 mẫu.

**Chất lượng dữ liệu.** Kết quả khảo sát của nhóm cho thấy tập dữ liệu không có bình luận trùng lặp, không rò rỉ dữ liệu giữa các tập, và trung bình có 3,27 nhãn khía cạnh trên mỗi bình luận.

**Ba đặc tính cần xử lý riêng.** Thứ nhất, khía cạnh Lưu trữ chỉ xuất hiện trong 132 bình luận (1,2%). Thứ hai, khía cạnh Giá cả lệch mạnh về nhãn trung tính với 1.608 trên 2.882 bình luận - đây là quy ước gán nhãn của nhóm tác giả, không phản ánh phân bố cảm xúc tự nhiên nên không được diễn giải như tín hiệu về thị trường. Thứ ba, nhãn Đánh giá khác không mang cực cảm xúc nên được tách thành bài toán nhận diện nhị phân riêng.

**Quy tắc xây dựng danh mục sản phẩm.** Vì tập dữ liệu không có định danh sản phẩm, nhóm xây dựng danh mục mô phỏng gồm hai nhóm với mức độ tin cậy khác nhau:

***Bảng 4.9.** Hai nhóm sản phẩm trong danh mục*

| **Nhóm**                  | **Cách xây dựng**                                                                                                                                                                                                         | **Dùng để làm gì**                                                                     |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| Nhóm A - có dữ liệu thật  | 8 dòng máy nhận dạng được từ nội dung bình luận, tổng 298 bình luận; mỗi bình luận chỉ nhắc đúng một dòng máy và không có dấu hiệu so sánh, nhắc máy cũ hay hỏi trước khi mua. Toàn bộ bình luận đã được rà soát thủ công | Dùng cho các thí nghiệm định lượng: xác định tham số làm mịn (VĐ-3) và xếp hạng (VĐ-4) |
| Nhóm B - mô phỏng bổ sung | 22 sản phẩm hư cấu của sáu hãng hư cấu; tên, giá và thông số do nhóm đặt. Nhận các bình luận còn lại không nhắc tên hãng hay tên máy có thật (mục 5.2.6)                                                                  | Chỉ phục vụ trình diễn giao diện, không dùng cho đánh giá định lượng                   |

**Cách xây dựng Nhóm A.** Lần thử đầu với bộ nhận dạng tên máy cho độ chính xác khoảng 68% (Thách thức 1). Nhóm siết bộ lọc theo ba quy tắc: bình luận chỉ được nhắc đúng một dòng máy; không nhắc hãng hay mã máy nào khác; và không chứa dấu hiệu so sánh hoặc nhắc máy cũ như “so với”, “thua”, “không bằng”, “lên đời”, “từng dùng”, “máy cũ”, “định mua”.

Kiểm tra thủ công cho thấy lỗi tập trung ở hai dòng máy, nên hai dòng này bị loại. Với Galaxy J7, toàn bộ 6 bình luận được kiểm đều nhắc J7 như máy cũ để so sánh với máy đang đánh giá. Với iPhone 11, kiểm toàn bộ 18 bình luận thì chỉ 11 đúng, phần còn lại nhắc iPhone 11 như máy mơ ước hoặc máy để so sánh. Đây đúng là nguyên nhân cấu trúc đã nêu ở Thách thức 1, biểu hiện ở mức từng dòng máy.

***Bảng 4.10.** Tám dòng máy của Nhóm A sau khi lọc và rà soát thủ công*

| **Dòng máy**       | **Số bình luận** | **Dòng máy**         | **Số bình luận** |
|--------------------|------------------|----------------------|------------------|
| Samsung Galaxy A70 | 63               | Samsung Galaxy A71   | 36               |
| iPhone 7 Plus      | 59               | Samsung Galaxy A50s  | 29               |
| Samsung Galaxy A51 | 51               | Xiaomi Redmi Note 9S | 24               |
| Vsmart Joy 3       | 34               | Samsung Galaxy A50   | 2                |

Trên một mẫu ngẫu nhiên mới gồm 29 bình luận của tám dòng máy này, 27 bình luận được gán đúng dòng máy, tức độ chính xác khoảng 93%. Mẫu này được lấy sau khi đã chốt bộ lọc, nên không bị ảnh hưởng bởi việc điều chỉnh quy tắc. Trước khi chốt kết quả thí nghiệm ở Chương 7, nhóm rà soát thủ công toàn bộ 328 bình luận mà bộ lọc giữ lại, loại thêm 30 bình luận và giữ 298 (90,9%). Phần bị loại chủ yếu là bình luận so sánh hoặc khuyên mua máy khác mà bộ từ khóa không bắt được, chẳng hạn "mua con tầm giá đó ssA50 thì ngon hơn". Galaxy A50 chịu ảnh hưởng nặng nhất: 10 trên 12 bình luận nhắc A50 như máy để so sánh, nên dòng máy này chỉ còn 2 bình luận và gần như không đóng góp vào thống kê theo khía cạnh. Nhóm vẫn giữ A50 trong danh mục như một sản phẩm thật có ít dữ liệu; bỏ hẳn dòng máy này không làm đổi kết luận về tham số C (mục 7.3.3). Mã nguồn, danh sách bình luận và lý do loại được liệt kê ở Phụ lục G.

**Nguyên tắc tránh lập luận vòng tròn.** Quy tắc phân bổ bình luận vào sản phẩm được thiết kế độc lập hoàn toàn với nhãn cảm xúc. Với nhóm A, việc gán dựa trên tên dòng máy nhận dạng được từ nội dung, đã qua rà soát thủ công. Với nhóm B, việc gán không sử dụng bất kỳ thông tin nào từ nhãn khía cạnh hay cực cảm xúc. Các kết quả thống kê và xếp hạng được tính từ đầu ra suy luận của mô hình, không sử dụng trực tiếp nhãn gốc của tập dữ liệu.

**Ranh giới dữ liệu.** Nhóm giữ nguyên phân chia gốc của tập dữ liệu. Trọng số lớp chỉ được tính trên tập huấn luyện. Tập kiểm định dùng để theo dõi hội tụ, tinh chỉnh siêu tham số và xác định ngưỡng. Tập kiểm thử chỉ được sử dụng một lần duy nhất ở bước cuối sau khi toàn bộ tham số đã cố định. Các nguyên tắc chi tiết được trình bày ở mục 5.2.7.

4.4. Kết chương

Chương này đã xác định mô hình kinh doanh của hệ thống là nhà bán lẻ trực tuyến chuyên ngành, cùng các ràng buộc pháp lý và đạo đức đi kèm. Hệ thống phục vụ năm nhóm người dùng; đề tài đặt ra bốn câu hỏi nghiên cứu.

Ba thách thức đã được nhận diện, trong đó thách thức lớn nhất là việc tập dữ liệu không có định danh sản phẩm - đã được giải quyết bằng cách chia danh mục thành hai nhóm với mức độ tin cậy khác nhau và chỉ dùng nhóm có dữ liệu thật cho các kết luận định lượng.

Hai mươi bảy yêu cầu chức năng và bảy yêu cầu phi chức năng đã được xác định. Chín yêu cầu dữ liệu vận hành được xác định làm căn cứ cho thiết kế cơ sở dữ liệu.

CHƯƠNG 5 - PHÂN TÍCH VÀ THIẾT KẾ

5.1. Phân tích

5.1.1. Mô hình hóa quy trình nghiệp vụ

**Ký pháp sử dụng.** Nhóm chọn ký pháp theo tính chất từng quy trình. UML Activity Diagram với làn phân vai theo đặc tả UML 2.5.1 \[33\] được dùng cho QT-01, QT-02, QT-04, QT-05 và QT-06, là các quy trình diễn ra trong nội bộ doanh nghiệp; riêng QT-05 (xử lý khiếu nại và phản hồi dịch vụ) có thêm làn cho bộ phận phụ trách nằm ngoài hệ thống, và trao đổi với bộ phận này được vẽ thành cặp hành động «gửi», «nhận» nền vàng, tương ứng hành động gửi tín hiệu và chấp nhận sự kiện của UML. BPMN 2.0 \[34\] được dùng cho QT-03 (quản lý danh mục hàng hóa), là quy trình duy nhất có một tổ chức bên ngoài tham gia là nhà phân phối: pool và luồng thông điệp của BPMN sinh ra cho đúng tình huống giao tiếp giữa hai tổ chức, còn làn phân vai của UML phù hợp với luồng điều khiển trong cùng một tổ chức.

Các quy trình mô tả công việc của ngành bán lẻ trực tuyến nói chung, độc lập với thiết kế cụ thể của hệ thống; mỗi quy trình được trình bày ở hai trạng thái là hiện trạng khi chưa có hệ thống và trạng thái sau khi áp dụng, nhằm làm rõ giá trị mà hệ thống tạo ra ở từng bước.

**Căn cứ tham chiếu.** Mỗi quy trình được đối chiếu với một chuẩn hoặc một quy trình ngành đã công bố. Phần trùng với khung tham chiếu được trích dẫn; phần đề tài tự thêm được nêu rõ suy ra từ ràng buộc nào của chính đề tài. Việc đối chiếu cũng giúp phát hiện các bước còn thiếu, được nêu ở phần mô tả từng quy trình.

***Bảng 5.1.** Khung tham chiếu của từng quy trình nghiệp vụ*

| **Quy trình** | **Khung tham chiếu**                                                                                                                      |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| QT-01         | Mô hình năm giai đoạn ra quyết định mua của người tiêu dùng \[28\]; giai đoạn quyết định mua được cụ thể hóa thành đặt hàng và thanh toán |
| QT-02         | ISO 20488:2018 về thu thập, kiểm duyệt và công bố đánh giá trực tuyến của người tiêu dùng \[30\]                                          |
| QT-03         | Quy trình quản lý danh mục tám bước của The Partnering Group \[35\]                                                                       |
| QT-04         | Thực hành MLOps của Google Cloud \[32\]                                                                                                   |
| QT-05         | ISO 10002:2018, điều 7 về vận hành quy trình xử lý khiếu nại và điều 8 về duy trì và cải tiến \[31\]                                      |
| QT-06         | Không có chuẩn đã công bố được dùng làm căn cứ; các trạng thái đơn do nhóm tự thiết kế (xem đoạn dưới)                                    |

Riêng chuỗi “người mua chọn tiêu chí, hệ thống xếp hạng theo cảm xúc ở đúng các khía cạnh đó và sinh câu giải thích truy vết được” trong QT-01 (mua hàng trực tuyến) không dựa trên quy trình đã công bố nào. Đây là hệ quả trực tiếp của khoảng trống nghiên cứu ở mục 3.3.3: nếu đã có doanh nghiệp vận hành đúng chuỗi này thì khoảng trống đó không còn đúng.

QT-06 (xử lý đơn hàng) cũng không dựa trên quy trình đã công bố nào. Nhóm tự thiết kế các trạng thái đơn hàng từ ba ràng buộc của chính đề tài: thanh toán trực tuyến chỉ là giả lập, không kết nối đơn vị vận chuyển nên trạng thái giao hàng do nhân viên cập nhật tay, và quyền viết đánh giá chỉ mở khi đơn đã giao.

Các phần tử ký pháp được sử dụng:

***Bảng 5.2.** Các phần tử ký pháp sử dụng trong báo cáo*

| **Phần tử**                              | **Ý nghĩa**                                                                               |
|------------------------------------------|-------------------------------------------------------------------------------------------|
| Làn phân vai (UML) / Lane (BPMN)         | Vai trò thực hiện từng bước                                                               |
| Pool (BPMN, chỉ ở QT-03)                 | Phân định hai tổ chức: doanh nghiệp bán lẻ và nhà phân phối                               |
| Luồng thông điệp (BPMN)                  | Trao đổi giữa hai tổ chức, ví dụ yêu cầu điều chỉnh đơn hàng                              |
| Nút bắt đầu và kết thúc                  | Điều kiện kích hoạt và điểm kết thúc của quy trình                                        |
| Hành động                                | Một bước công việc, do người hoặc hệ thống thực hiện                                      |
| Nút quyết định / cổng loại trừ           | Rẽ nhánh theo điều kiện                                                                   |
| Hộp viền nét đứt                         | Bước bổ sung so với khung tham chiếu của quy trình                                        |
| Hành động «gửi» / «nhận» (UML, nền vàng) | Trao đổi với bộ phận ngoài hệ thống ở QT-05, ví dụ yêu cầu xác minh gửi bộ phận phụ trách |
| Thanh rẽ nhánh song song (UML)           | Các nhánh chạy đồng thời, ví dụ bước 6a và 6b ở QT-02                                     |

***Bảng 5.3.** Danh mục quy trình nghiệp vụ*

| **Mã** | **Quy trình**                                       | **Vai trò tham gia**                                           |
|--------|-----------------------------------------------------|----------------------------------------------------------------|
| QT-01  | Mua hàng trực tuyến                                 | Khách hàng, Hệ thống                                           |
| QT-02  | Đánh giá sau mua và xử lý phản hồi                  | Khách hàng, Hệ thống, Chuyên viên CSKH                         |
| QT-03  | Quản lý danh mục hàng hóa                           | Quản lý ngành hàng, Hệ thống, Nhà phân phối                    |
| QT-04  | Kiểm soát chất lượng phân tích và cập nhật mô hình  | Hệ thống, CSKH, Quản trị hệ thống, Quản lý ngành hàng          |
| QT-05  | Xử lý khiếu nại và phản hồi dịch vụ (quy trình phụ) | Khách hàng, CSKH, Hệ thống, Bộ phận phụ trách (ngoài hệ thống) |
| QT-06  | Xử lý đơn hàng                                      | Hệ thống, Nhân viên bán hàng, Khách hàng                       |

Sơ đồ của cả sáu quy trình được trình bày tại Phụ lục A. Phần dưới đây mô tả từng quy trình.

***QT-01 - Mua hàng trực tuyến***

Quy trình này dựa trên mô hình năm giai đoạn ra quyết định mua của người tiêu dùng: nhận biết nhu cầu, tìm kiếm thông tin, đánh giá các phương án, quyết định mua và hành vi sau mua \[28\]. Hệ thống tác động chủ yếu vào giai đoạn tìm kiếm thông tin và đánh giá phương án - nơi người mua tốn nhiều công sức nhất và cũng dễ bỏ cuộc nhất. Giai đoạn quyết định mua được hiện thực bằng giỏ hàng, đặt hàng và thanh toán; giai đoạn hành vi sau mua thuộc QT-06 và QT-02 (đánh giá sau mua và xử lý phản hồi).

***Bảng 5.4.** Hiện trạng và trạng thái sau khi áp dụng hệ thống cho QT-01*

| **Giai đoạn**      | **Hiện trạng**                                                                         | **Sau khi có hệ thống**                                                         | **Giá trị tạo ra**                                                         |
|--------------------|----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Tìm kiếm thông tin | Kết quả sắp xếp theo giá hoặc độ phổ biến, không theo tiêu chí cá nhân                 | Xếp hạng theo các tiêu chí người mua lựa chọn, kèm giải thích                   | Kết quả phù hợp hơn với nhu cầu thật                                       |
| Đánh giá phương án | Đọc thủ công hàng trăm đánh giá, không đọc hết được                                    | Xem thông tin đã tổng hợp theo từng tiêu chí, có thể xem đánh giá gốc           | Rút ngắn thời gian, giảm tỉ lệ bỏ cuộc                                     |
| So sánh            | Người mua tự tổng hợp trong đầu                                                        | Đối chiếu có cấu trúc theo từng tiêu chí                                        | Quyết định chính xác hơn                                                   |
| Quyết định mua     | Giỏ hàng, đặt hàng và thanh toán đã phổ biến; đây không phải điểm khác biệt của đề tài | Đặt hàng ngay từ trang gợi ý hoặc trang chi tiết; tồn kho được kiểm tra khi đặt | Khép kín chu trình mua, tạo nguồn đánh giá từ người đã nhận hàng cho QT-02 |

***Bảng 5.5.** Luồng chính của QT-01 sau khi áp dụng hệ thống*

| **Bước** | **Vai trò**          | **Công việc**                                                                                                                                                                    |
|----------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Khách hàng           | Nhận biết nhu cầu                                                                                                                                                                |
| 2        | Khách hàng           | Chọn các tiêu chí (khía cạnh) ưu tiên trên hệ thống                                                                                                                              |
| 3        | Hệ thống             | Xếp hạng sản phẩm theo tiêu chí đã chọn và sinh giải thích cho từng gợi ý                                                                                                        |
| 4        | Khách hàng           | Xem thông tin tổng hợp theo từng tiêu chí; tùy chọn xem đánh giá gốc đã phân loại. Chưa chọn được sản phẩm thì quay lại bước 2                                                   |
| 5        | Khách hàng           | Thêm sản phẩm vào giỏ hàng; hoặc bấm Mua ngay để đặt riêng sản phẩm đó, giỏ hàng giữ nguyên                                                                                      |
| 6        | Hệ thống             | Kiểm tra tồn kho; không đủ hàng thì báo và đề nghị giảm số lượng                                                                                                                 |
| 7        | Khách hàng           | Đặt hàng: nhập người nhận, địa chỉ, chọn thanh toán khi nhận hàng hoặc trực tuyến giả lập                                                                                        |
| 8        | Hệ thống             | Kiểm tra lại tồn kho, tạo đơn và trừ tồn kho trong cùng một giao dịch; thiếu hàng thì báo và quay lại giỏ                                                                        |
| 9        | Khách hàng, Hệ thống | Trực tuyến giả lập: khách chọn kết quả trên trang giả lập; thành công thì ghi nhận đã thanh toán, thất bại thì hủy đơn và hoàn tồn kho. Thanh toán khi nhận hàng bỏ qua bước này |
| 10       | Hệ thống             | Chuyển đơn sang trạng thái chờ xác nhận và chuyển sang QT-06                                                                                                                     |

So với mô hình năm giai đoạn \[28\], QT-01 có thêm bước xin sự đồng ý trước khi lưu tiêu chí ưu tiên theo mục 4.1.4, cổng quay lại điều chỉnh tiêu chí khi người mua chưa chọn được sản phẩm, trạng thái “chưa đủ dữ liệu thống kê” khi một khía cạnh có dưới 8 lượt nhắc, và phần đặt hàng, thanh toán ở bước 5 đến 10.

***QT-02 - Đánh giá sau mua và xử lý phản hồi***

Hiện trạng: khách hàng viết đánh giá, hệ thống lưu trữ và hiển thị lại kèm điểm trung bình. Nội dung văn bản không được khai thác; doanh nghiệp muốn biết khách phàn nàn điều gì phải đọc thủ công.

Quy trình sau khi áp dụng hệ thống đi theo thứ tự: khách hàng viết đánh giá, hệ thống gắn tag tự động, chuyên viên chăm sóc khách hàng sàng lọc trên các bình luận **đã được gắn tag sẵn**, rồi nội dung qua sàng lọc mới được nạp lại hệ thống. Hệ thống gắn ba nhóm tag có bản chất khác nhau, dẫn tới ba cách xử lý khác nhau.

**Chỉ người đã nhận hàng mới viết được đánh giá.** QT-02 bắt đầu từ cuối QT-06: hệ thống chỉ mở quyền viết đánh giá cho từng sản phẩm trong đơn đã giao, mỗi sản phẩm một lần. Ràng buộc này bảo đảm đánh giá đến từ người đã thực sự mua và nhận hàng, phục vụ mục tiêu về tính xác thực của đánh giá trực tuyến mà ISO 20488 hướng tới \[30\]. Đánh giá nạp từ UIT-ViSFD là dữ liệu lịch sử, không có đơn hàng đi kèm, và được phân biệt bằng nguồn dữ liệu (mục 5.3.5).

***Bảng 5.6.** Ba nhóm tag hệ thống gắn tự động và cách xử lý tương ứng*

| **Nhóm tag**         | **Nội dung**                                                                                                                                          | **Hậu quả nếu bị gắn cờ**                                                                                                       |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Kiểm duyệt           | Nghi spam, trùng lặp, rỗng nội dung, ngôn từ không phù hợp                                                                                            | Giữ bình luận lại, chưa hiển thị, cho tới khi chuyên viên CSKH duyệt. Đây là vấn đề về nội dung                                 |
| Đối tượng phản hồi   | Bình luận nói về những đối tượng nào trong năm nhãn: sản phẩm, người bán, vận chuyển, nền tảng, không liên quan; một bình luận có thể nhận nhiều nhãn | Quyết định phần nào của bình luận được tính vào điểm sản phẩm, phần nào vào thống kê dịch vụ, và có mở yêu cầu hỗ trợ hay không |
| Khía cạnh và cảm xúc | Cặp khía cạnh, cực cảm xúc kèm độ tin cậy đã hiệu chuẩn                                                                                               | Không chặn hiển thị. Nhãn có độ tin cậy dưới ngưỡng chưa được tính vào thống kê cho tới khi được xác nhận                       |

Việc tách bạch các nhóm tag là bắt buộc, vì bình luận là nội dung do khách hàng tạo ra còn nhãn là suy đoán của mô hình, nên chi phí của một lần sai là khác nhau. Chặn nhầm nội dung làm hỏng trải nghiệm người mua; để lọt nhãn sai làm hỏng số liệu xếp hạng. Hai rủi ro khác nhau thì không dùng chung một chốt chặn.

**Đối tượng của phản hồi.** Mô hình ACSA trả lời câu hỏi khách khen hay chê khía cạnh nào, nhưng không trả lời câu hỏi vấn đề thuộc về đâu: lỗi của sản phẩm, lỗi khâu vận chuyển hay thái độ của nhân viên. Hai loại vấn đề này cần hai bộ phận xử lý khác nhau, và chỉ loại thứ nhất nên tính vào điểm của sản phẩm. Hệ thống vì vậy phân loại thêm đối tượng của phản hồi theo năm nhãn dưới đây. Bộ phân loại này được hiện thực bằng luật từ khóa (yêu cầu A3 - phân loại đối tượng phản hồi); việc huấn luyện một mô hình riêng được nêu ở mục 8.2. Một bình luận có thể nhận nhiều nhãn cùng lúc, ví dụ “Máy ngon trong tầm giá. Phù hợp cho học sinh. Nhân viên bán hàng tư vấn ok. Pin trâu” vừa nói về sản phẩm vừa nói về người bán.

***Bảng 5.7.** Năm nhãn đối tượng của phản hồi*

| **Nhãn**        | **Nội dung**                                       | **Ví dụ**                            |
|-----------------|----------------------------------------------------|--------------------------------------|
| Sản phẩm        | Nói về bản thân món hàng                           | “pin tụt nhanh quá”                  |
| Người bán       | Thái độ, tư vấn, cách xử lý của nhân viên cửa hàng | “nhân viên bán hàng ăn nói xấc xược” |
| Vận chuyển      | Giao hàng, đóng gói, hư hỏng khi nhận              | “hộp móp hết, shipper quăng”         |
| Nền tảng        | Website, thanh toán, khuyến mãi                    | “web cứ lỗi lúc đặt hàng”            |
| Không liên quan | Không nói gì về trải nghiệm                        | quảng cáo, chữ vô nghĩa              |

**Phân loại không đồng nghĩa với xóa.** Câu “nhân viên bán hàng ăn nói xấc xược” không phải spam: đó là phản hồi thật của khách thật về một vấn đề có thật, và xóa nó là che giấu thông tin. Nhưng tính nó vào điểm chất lượng của chiếc điện thoại cũng sai, vì sản phẩm không có lỗi gì. Hệ thống vì vậy xử lý theo từng đối tượng có trong bình luận, thay vì chọn một hành động cho cả bình luận.

***Bảng 5.8.** Cách xử lý theo từng đối tượng của phản hồi*

| **Đối tượng có trong bình luận** | **Hiển thị**                             | **Thống kê**                                                                           | **Chuyển đi**                                                                                     |
|----------------------------------|------------------------------------------|----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Sản phẩm                         | Mục đánh giá sản phẩm                    | Nhãn khía cạnh sản phẩm, nếu đạt ngưỡng tin cậy                                        | Câu hỏi có khía cạnh bị chê: mở yêu cầu hỗ trợ sang QT-05 (đường vào 1b)                          |
| Người bán, vận chuyển, nền tảng  | Mục “Phản hồi về dịch vụ”                | Thống kê dịch vụ theo đối tượng; nhãn Dịch vụ và Phụ kiện không tính vào điểm sản phẩm | Chê và gắn với đơn hàng: mở yêu cầu hỗ trợ sang QT-05 (đường vào 1c); còn lại vào báo cáo định kỳ |
| Chỉ “không liên quan”            | Không, sau khi chuyên viên CSKH xác nhận | Không                                                                                  | Không                                                                                             |

Bình luận có cả sản phẩm và dịch vụ đi theo cả hai dòng đầu và hiện ở cả hai mục. Nhãn Dịch vụ và Phụ kiện của UIT-ViSFD gom cả dịch vụ, phụ kiện lẫn cảm nhận về hãng, nên chỉ những bình luận có đối tượng dịch vụ mới đưa nhãn này sang thống kê dịch vụ; bình luận không có đối tượng dịch vụ giữ cách tính cũ. Nhờ vậy lỗi của nhân viên hay của khâu giao hàng không kéo điểm của sản phẩm xuống. QT-02 không tự liên hệ bộ phận bên ngoài; mọi trường hợp cần bộ phận khác xử lý đều đi qua QT-05.

***Bảng 5.9.** Luồng chính của QT-02 sau khi áp dụng hệ thống*

| **Bước** | **Vai trò**      | **Công việc**                                                                                                                                                                                                                                                                                                                                                                                                           |
|----------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Khách hàng       | Viết đánh giá gồm nội dung và số sao cho sản phẩm trong đơn đã giao (mở từ QT-06)                                                                                                                                                                                                                                                                                                                                       |
| 2        | Hệ thống         | Tiếp nhận và lưu trữ đánh giá, gắn với dòng đơn hàng                                                                                                                                                                                                                                                                                                                                                                    |
| 3        | Hệ thống         | Gắn tag tự động: kiểm duyệt; tập đối tượng phản hồi (một bình luận có thể nhận nhiều nhãn); khía cạnh và cảm xúc kèm độ tin cậy                                                                                                                                                                                                                                                                                         |
| 4        | Khách hàng       | Xem các khía cạnh hệ thống nhận ra; xác nhận hoặc sửa cực, bỏ hoặc thêm khía cạnh (không bắt buộc). Phần sửa được lưu tách khỏi nhãn của mô hình; khía cạnh bị sửa khác mô hình được đánh dấu chờ sàng lọc                                                                                                                                                                                                              |
| 5        | Hệ thống         | Cổng kiểm duyệt: có cờ kiểm duyệt, hoặc tập đối tượng chỉ gồm “không liên quan”, thì giữ bình luận lại và đưa vào hàng đợi sàng lọc; không thì đi tiếp bước 6                                                                                                                                                                                                                                                           |
| 6        | Hệ thống         | Xử lý song song theo từng đối tượng (Bảng 5.8). 6a: có sản phẩm thì hiển thị ở mục đánh giá sản phẩm, nhãn khía cạnh sản phẩm vào luồng thống kê sản phẩm. 6b: có người bán, vận chuyển hoặc nền tảng thì hiển thị ở mục “Phản hồi về dịch vụ”, nhãn Dịch vụ và Phụ kiện vào thống kê dịch vụ; nếu nhãn này tiêu cực và bình luận gắn với đơn hàng thì mở yêu cầu hỗ trợ loại dịch vụ, chuyển sang QT-05 (đường vào 1c) |
| 7        | Hệ thống         | Cổng tin cậy, chỉ áp dụng cho nhãn: đạt ngưỡng thì tính vào thống kê; dưới ngưỡng thì giữ nhãn chờ xác nhận, bình luận vẫn hiển thị                                                                                                                                                                                                                                                                                     |
| 8        | Chuyên viên CSKH | Sàng lọc các bình luận đã gắn tag trong hàng đợi, xếp theo mức rủi ro; chọn một trong bốn việc: duyệt đăng, từ chối kèm lý do, sửa nhãn rồi duyệt, hoặc sửa tập đối tượng rồi định tuyến lại                                                                                                                                                                                                                            |
| 9        | Hệ thống         | Nạp lại: bình luận được duyệt lên web, nhãn đã xác nhận vào thống kê, nhãn đã sửa vào kho dữ liệu phản hồi cho QT-04                                                                                                                                                                                                                                                                                                    |
| 10       | Hệ thống         | Bình luận dạng câu hỏi có khía cạnh sản phẩm bị chê được mở yêu cầu hỗ trợ loại sản phẩm, chuyển sang QT-05 (đường vào 1b)                                                                                                                                                                                                                                                                                              |

**Lưu ý thiết kế.** Cổng tin cậy chỉ giữ lại nhãn, không giữ lại bình luận. Đánh giá có nhãn độ tin cậy thấp vẫn được lưu và hiển thị bình thường; chỉ kết quả phân tích tự động mới chờ xác nhận. Cách này giữ trải nghiệm người dùng liền mạch, và chỉ nội dung bị gắn cờ kiểm duyệt mới bị giữ lại. Ở Giai đoạn 1, cổng kiểm duyệt, phân loại đối tượng phản hồi và hàng đợi sàng lọc (A3, B3) chưa được hiện thực: đánh giá mới được hiển thị ngay, nhãn dưới ngưỡng chưa được tính vào thống kê, và phần người viết sửa khía cạnh ở bước xác nhận sau khi gửi (UC10 - viết đánh giá) được lưu lại. Khi hàng đợi được hiện thực, ngoài nhãn dưới ngưỡng nó nhận cả các nhãn người viết đã sửa khác với mô hình, vì đây là tín hiệu mô hình có thể đã sai.

Bước 6a và 6b chạy song song, nên một bình luận vừa nói về sản phẩm vừa nói về dịch vụ đi cả hai nhánh. Phản hồi dịch vụ tiêu cực gắn đơn hàng được mở thành yêu cầu hỗ trợ ở QT-05, nơi chuyên viên chăm sóc khách hàng là đầu mối duy nhất với các bộ phận bên ngoài.

***QT-03 - Quản lý danh mục hàng hóa***

Đây là quy trình đặc trưng của mô hình nhà bán lẻ: doanh nghiệp tự chịu trách nhiệm về việc nhập sản phẩm nào và số lượng bao nhiêu.

***Bảng 5.10.** Hiện trạng và trạng thái sau khi áp dụng hệ thống cho QT-03*

| **Bước**                | **Hiện trạng**                                                                    | **Sau khi có hệ thống**                                                                     |
|-------------------------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Phát hiện vấn đề        | Nhận biết qua doanh số giảm hoặc tỉ lệ trả hàng tăng, thường muộn khi vốn đã đọng | Nhận biết sớm qua tín hiệu từ đánh giá, với quy tắc thống kê xác định thế nào là bất thường |
| Xác định nguyên nhân    | Dựa vào phản ánh rời rạc từ bộ phận chăm sóc khách hàng hoặc cảm tính             | Định lượng theo từng khía cạnh cụ thể                                                       |
| Phân biệt loại lỗi      | Khó tách lỗi sản phẩm với lỗi vận hành                                            | Tách được theo nhóm khía cạnh                                                               |
| Ra quyết định nhập hàng | Thiếu căn cứ định lượng                                                           | Có dữ liệu phản hồi thực tế làm căn cứ                                                      |

***Bảng 5.11.** Luồng chính của QT-03 sau khi áp dụng hệ thống*

| **Bước** | **Vai trò**        | **Công việc**                                                                                                                                                                                                                                                                |
|----------|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Quản lý ngành hàng | Bắt đầu rà soát khi đến kỳ rà soát định kỳ (1a), hoặc khi nhận tín hiệu khiếu nại sản phẩm lặp lại từ QT-05 (1b)                                                                                                                                                             |
| 2        | Hệ thống           | Tổng hợp kết quả phân tích đánh giá theo khía cạnh                                                                                                                                                                                                                           |
| 3        | Quản lý ngành hàng | Xem tổng quan mức độ hài lòng theo từng khía cạnh                                                                                                                                                                                                                            |
| 4        | Hệ thống           | Gắn cờ các khía cạnh có điểm chê bất thường theo quy tắc IQR (mục 5.3.6)                                                                                                                                                                                                     |
| 5        | Quản lý ngành hàng | Khoan sâu vào khía cạnh được gắn cờ                                                                                                                                                                                                                                          |
| 6        | Hệ thống           | Truy xuất các đánh giá liên quan, tách theo đối tượng phản hồi                                                                                                                                                                                                               |
| 7        | Quản lý ngành hàng | Xác định nguyên nhân: lỗi sản phẩm hay lỗi vận hành                                                                                                                                                                                                                          |
| 8        | Quản lý ngành hàng | Lỗi sản phẩm (8a): điều chỉnh kế hoạch nhập hàng, gửi nhà phân phối yêu cầu điều chỉnh đơn nhập hoặc đổi lô hàng, nhận lại phương án xử lý (đổi lô, giảm giá, ngừng cung cấp). Lỗi vận hành (8b): chuyển yêu cầu cải tiến đóng gói, giao hàng tới nhân viên bán hàng (QT-06) |
| 9        | Quản lý ngành hàng | Theo dõi biến động ở kỳ tiếp theo                                                                                                                                                                                                                                            |

**Đối chiếu với khung tham chiếu.** Quy trình quản lý danh mục tám bước \[35\] gồm: định nghĩa danh mục, xác định vai trò của danh mục, đánh giá hiệu quả hiện tại, đặt mục tiêu và chỉ tiêu, xây dựng chiến lược, xây dựng chiến thuật, triển khai và rà soát. Đối chiếu cho thấy QT-03 ở trên phủ bước đánh giá hiệu quả và bước rà soát, nhưng thiếu bước chiến thuật, trong đó có quyết định đưa sản phẩm mới vào danh mục. Nhóm bổ sung nhánh QT-03b cho bước này. Các bước còn lại không thuộc phạm vi đề tài vì dữ liệu đánh giá không đóng góp vào chúng.

***Bảng 5.12.** Luồng của nhánh QT-03b - đưa sản phẩm mới vào danh mục*

| **Bước** | **Vai trò**        | **Công việc**                                                                                |
|----------|--------------------|----------------------------------------------------------------------------------------------|
| 1        | Quản lý ngành hàng | Quyết định nhập sản phẩm mới, tạo hồ sơ sản phẩm trong danh mục                              |
| 2        | Hệ thống           | Khởi tạo điểm mọi khía cạnh bằng giá trị trung bình toàn hệ thống P_global (mục 5.3.6)       |
| 3        | Hệ thống           | Đưa sản phẩm vào khu “Sản phẩm mới”, gắn trạng thái chưa đủ dữ liệu đánh giá                 |
| 4        | Hệ thống           | Tích lũy đánh giá thật; điểm chuyển dần từ P_global sang dữ liệu thật theo công thức làm mịn |

Ở nhánh lỗi vận hành, đóng gói và giao hàng do nhân viên bán hàng thực hiện theo QT-06; quản lý ngành hàng chuyển yêu cầu cải tiến sang bộ phận này. Nhánh này dành cho lỗi vận hành gắn với một dòng sản phẩm, ví dụ một mẫu máy thường bị móp hộp do bao bì, là điều quản lý ngành hàng phát hiện từ phân tích sản phẩm; phản hồi về giao hàng của từng khách đi qua QT-05.

***QT-04 - Kiểm soát chất lượng phân tích và cập nhật mô hình***

Quy trình này hiện thực phần tái huấn luyện của cơ chế Human-in-the-loop (mục 4.2.4). Việc rà soát và hiệu chỉnh từng nhãn đã chuyển sang QT-02; QT-04 nhận các nhãn đã hiệu chỉnh làm dữ liệu bổ sung. Các bước được đối chiếu với thực hành MLOps đã công bố \[32\].

***Bảng 5.13.** Đối chiếu QT-04 với thực hành MLOps*

| **Bước trong QT-04**                                     | **Tương ứng trong thực hành MLOps \[32\]**                                                                                                                                                                                                                                                                  |
|----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Theo dõi chỉ số và kiểm tra điều kiện bắt đầu một chu kỳ | Giám sát mô hình khi vận hành và kích hoạt tái huấn luyện: theo yêu cầu, theo lịch, khi có dữ liệu mới, hoặc khi hiệu năng suy giảm; QT-04 cụ thể hóa thành bốn tình huống: quản trị viên yêu cầu, quá 90 ngày kể từ lần huấn luyện trước, đủ dữ liệu phản hồi mới, hoặc cờ của chỉ số theo dõi (Bảng 5.55) |
| Đánh giá mô hình mới so với mô hình hiện hành            | Kiểm định mô hình: tính chỉ số trên tập mốc và dữ liệu mới, rồi so với mô hình đang chạy bằng kiểm định ghép cặp                                                                                                                                                                                            |
| Điểm duyệt đưa mô hình vào vận hành                      | Bước đưa lên môi trường vận hành được thực hiện thủ công                                                                                                                                                                                                                                                    |
| Lưu phiên bản mô hình                                    | Kho lưu và đánh phiên bản mô hình; bảng model_versions ở mục 5.3.5 đóng vai trò này, cho phép giữ mô hình hiện hành và quay lui                                                                                                                                                                             |

***Bảng 5.14.** Luồng chính của QT-04*

| **Bước** | **Vai trò**       | **Công việc**                                                                                                                                                                                                                                                                                                               |
|----------|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Hệ thống          | Ghi nhận khía cạnh người viết đã sửa (QT-02) vào kho dữ liệu phản hồi; sau mỗi lượt batch, tính các chỉ số theo dõi (Bảng 5.55) và bật cờ khi vượt ngưỡng                                                                                                                                                                   |
| 2        | Hệ thống          | Kiểm tra hai điều kiện. Điều kiện kích hoạt: có ít nhất một trong bốn tình huống ở Bảng 5.13. Điều kiện đủ dữ liệu: có khoảng 780 đánh giá có phần người viết sửa (mục 5.3.6). Không có kích hoạt thì dừng; có kích hoạt nhưng chưa đủ dữ liệu thì ghi nhận và chờ                                                          |
| 3        | Quản trị hệ thống | Tinh chỉnh lại mô hình với dữ liệu bổ sung                                                                                                                                                                                                                                                                                  |
| 4        | Quản trị hệ thống | Hiệu chuẩn lại tham số nhiệt độ T và chọn lại ngưỡng τ trên tập kiểm định, vì ngưỡng gắn với một mô hình cụ thể                                                                                                                                                                                                             |
| 5        | Quản trị hệ thống | Đánh giá trên tập mốc và trên phần dữ liệu phản hồi giữ lại, so với mô hình hiện hành (mục 5.3.6)                                                                                                                                                                                                                           |
| 6        | Quản trị hệ thống | Điểm duyệt thứ nhất: duyệt đưa mô hình mới vào vận hành khi mô hình mới tốt hơn mô hình hiện hành có ý nghĩa thống kê trên phần dữ liệu phản hồi giữ lại, không thấp hơn quá 1 điểm trên tập mốc, và không khía cạnh nào giảm có ý nghĩa trên tập mốc (mục 5.3.6). Không đạt thì giữ mô hình hiện hành, ghi vết và kết thúc |
| 7        | Hệ thống          | Lưu phiên bản mô hình mới                                                                                                                                                                                                                                                                                                   |
| 8        | Hệ thống          | Chạy lại phân tích theo batch trên toàn bộ dữ liệu; kết quả đưa vào vùng chờ, chưa công bố                                                                                                                                                                                                                                  |
| 9        | Hệ thống          | Sinh báo cáo khác biệt so với kết quả đang công bố                                                                                                                                                                                                                                                                          |
| 10       | Quản trị hệ thống | Điểm duyệt thứ hai: xem báo cáo khác biệt, lấy mẫu kiểm tay khi tỉ lệ đảo cực cảm xúc cao, rồi duyệt công bố; quản lý ngành hàng cho ý kiến khi thay đổi xếp hạng ảnh hưởng tới quyết định nhập hàng                                                                                                                        |
| 11       | Hệ thống          | Cập nhật thống kê và bảng xếp hạng. Không được duyệt thì đánh dấu lượt chạy bị từ chối và giữ nguyên lượt đang công bố                                                                                                                                                                                                      |

**Hai điểm duyệt, không phải một.** Quy trình có hai bước duyệt của quản trị viên hệ thống: bước thứ nhất trước khi đưa mô hình mới vào vận hành, bước thứ hai sau khi chạy lại phân tích trên toàn bộ dữ liệu và trước khi cập nhật thống kê cùng bảng xếp hạng. Hai bước kiểm soát hai rủi ro khác nhau.

***Bảng 5.15.** Hai điểm duyệt trong QT-04*

|                      | **Điểm duyệt thứ nhất**                                 | **Điểm duyệt thứ hai**                                                                                    |
|----------------------|---------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| Duyệt cái gì         | Mô hình mới có tốt hơn mô hình cũ hay không             | Kết quả chạy lại trên toàn bộ dữ liệu có hợp lý hay không                                                 |
| Căn cứ               | Kiểm định ghép cặp trên dữ liệu phản hồi mới và tập mốc | Báo cáo khác biệt                                                                                         |
| Rủi ro nếu duyệt sai | Mô hình kém dần, phát hiện được qua theo dõi chỉ số     | Bảng xếp hạng công khai đảo lộn sau một lần cập nhật, người mua thấy ngay và ảnh hưởng tới quyết định mua |

Rủi ro thứ hai không được chỉ số của mô hình che chắn. Một mô hình tốt hơn trên tập kiểm thử vẫn có thể làm đảo thứ hạng của nhiều sản phẩm khi chạy lại trên toàn bộ dữ liệu cũ. Báo cáo khác biệt vì vậy gồm: số sản phẩm đổi hạng và biên độ đổi; thay đổi của nhóm đứng đầu ở từng khía cạnh; tỉ lệ bình luận bị đảo cực cảm xúc kèm một mẫu để người duyệt tự kiểm; và danh sách sản phẩm chuyển vào hoặc ra khỏi trạng thái chưa đủ dữ liệu. Ngưỡng tỉ lệ đảo bắt buộc kiểm tay sẽ được xác định sau chu kỳ đầu tiên.

Cả hai điểm duyệt do quản trị viên hệ thống thực hiện và được ghi vết riêng. Phương án này không thêm vai trò mới vào hệ thống; việc tách hai điểm duyệt cho hai vai trò khác nhau được nêu ở mục 8.2.

Các ngưỡng trong QT-04 là giá trị khởi điểm, chưa được suy ra từ dữ liệu của đề tài. Mốc 90 ngày do nhóm đặt để mô hình không đứng yên quá lâu khi có ít dữ liệu mới. Mốc khoảng 780 đánh giá sẽ được đo lại bằng thí nghiệm đường cong học (TN-7, Bảng 5.51) trước khi vận hành. Chỉ số theo dõi, ngưỡng bật cờ và cách kiểm định ở điểm duyệt thứ nhất được đặc tả ở mục 5.3.6.

***QT-05 - Xử lý khiếu nại và phản hồi dịch vụ***

ISO 10002:2018 \[31\] là chuẩn quốc tế cho quy trình này. Điều 7 của chuẩn gồm chín bước: truyền thông, tiếp nhận, theo dõi, xác nhận đã tiếp nhận, đánh giá ban đầu, điều tra, phản hồi, thông báo quyết định và kết thúc khiếu nại. Đối chiếu cho thấy luồng ban đầu thiếu điều 7.3 về theo dõi và điều 7.4 về xác nhận đã tiếp nhận; nhóm bổ sung bước cấp mã yêu cầu và gửi xác nhận cho khách, trong đó mã yêu cầu đồng thời là phương tiện theo dõi. Điều 8 về thu thập và phân tích thông tin khiếu nại là căn cứ cho nhánh khiếu nại lặp lại được chuyển thành tín hiệu sang QT-03. Với yêu cầu về dịch vụ, nhóm bổ sung bước đánh giá ban đầu và điều tra theo điều 7.5 và 7.6: chuyên viên chăm sóc khách hàng tra đơn hàng, gửi bộ phận phụ trách yêu cầu xác minh kèm hạn trả lời, nhận kết quả rồi mới phản hồi khách. Điều 8 cũng là căn cứ cho luồng báo cáo phản hồi dịch vụ định kỳ gửi các bộ phận phụ trách.

Yêu cầu hỗ trợ đến từ ba đường. Đường thứ nhất là khách gửi khiếu nại trực tiếp. Đường thứ hai đến từ QT-02: khảo sát dữ liệu cho thấy một phần bình luận không phải là đánh giá mà là câu hỏi xin hỗ trợ, khi người dùng để nguyên số sao mặc định rồi gõ câu hỏi vào ô đánh giá (mục 5.2.9). Hệ thống nhận diện các bình luận có dấu hiệu câu hỏi và có ít nhất một khía cạnh bị chê, rồi mở yêu cầu hỗ trợ thay vì chờ khách tự đi khiếu nại. Đường thứ ba cũng đến từ QT-02: bình luận chê người bán, vận chuyển hoặc nền tảng và gắn với một đơn hàng được mở thành yêu cầu hỗ trợ loại dịch vụ, kèm mã đơn và đối tượng.

***Bảng 5.16.** Luồng chính của QT-05 sau khi áp dụng hệ thống*

| **Bước** | **Vai trò**          | **Công việc**                                                                                                                                                                                                                                                                                                                                     |
|----------|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Khách hàng, Hệ thống | Yêu cầu đến từ ba đường. 1a: khách gửi khiếu nại về sản phẩm hoặc dịch vụ, có thể kèm mã đơn. 1b: từ QT-02, bình luận dạng câu hỏi có khía cạnh sản phẩm bị chê. 1c: từ QT-02, phản hồi dịch vụ tiêu cực gắn với đơn hàng                                                                                                                         |
| 2        | Hệ thống             | Tiếp nhận và phân loại theo đối tượng; gắn sẵn khía cạnh, đơn hàng và bộ phận phụ trách                                                                                                                                                                                                                                                           |
| 3        | Hệ thống             | Cấp mã yêu cầu và gửi xác nhận đã tiếp nhận cho khách (ISO 10002, điều 7.3 và 7.4)                                                                                                                                                                                                                                                                |
| 4        | Chuyên viên CSKH     | Yêu cầu về sản phẩm: tra cứu các đánh giá cùng khía cạnh, cùng cực tiêu cực của chính sản phẩm đó                                                                                                                                                                                                                                                 |
| 5        | Chuyên viên CSKH     | Xác định khiếu nại cá biệt hay lặp lại. Lặp lại khi nhiều khách cùng phản ánh một khía cạnh, hoặc khía cạnh đó đang bị gắn cờ chê bất thường (mục 5.3.6): chuyển tín hiệu sang QT-03                                                                                                                                                              |
| 4'       | Chuyên viên CSKH     | Yêu cầu về dịch vụ: tra đơn hàng và lịch sử trạng thái (ngày giao, người cập nhật, thanh toán); gửi bộ phận phụ trách yêu cầu xác minh kèm bình luận, mã đơn và hạn trả lời; nhận kết quả xác minh và biện pháp đề xuất, ghi vào hồ sơ yêu cầu (ISO 10002, điều 7.5 và 7.6). Quá hạn thì nhắc chuyên viên và báo quản lý trực tiếp của bộ phận đó |
| 6        | Chuyên viên CSKH     | Phản hồi khách: hướng dẫn sử dụng, bảo hành, đổi trả, giao lại hoặc bồi hoàn theo chính sách                                                                                                                                                                                                                                                      |
| 7        | Hệ thống             | Lưu hồ sơ yêu cầu, liên kết với các đánh giá và đơn hàng liên quan để truy vết; đóng yêu cầu                                                                                                                                                                                                                                                      |
| 8        | Chuyên viên CSKH     | Luồng định kỳ: đến kỳ báo cáo, ví dụ hằng tuần                                                                                                                                                                                                                                                                                                    |
| 9        | Hệ thống             | Tổng hợp phản hồi dịch vụ theo đối tượng: số khen, số chê, tỉ lệ chê so với các kỳ trước, yêu cầu đã mở, thời gian xử lý, trích dẫn tiêu biểu                                                                                                                                                                                                     |
| 10       | Chuyên viên CSKH     | Rà báo cáo, bỏ trích dẫn có thông tin cá nhân, gửi cho từng bộ phận phụ trách (ISO 10002, điều 8)                                                                                                                                                                                                                                                 |

Bước tra cứu đánh giá cùng khía cạnh là chỗ QT-05 dùng lại trực tiếp đầu ra có cấu trúc của hệ thống: cùng một kết quả phân tích phục vụ được cả xếp hạng cho người mua, bảng điều khiển cho quản lý ngành hàng và tra cứu cho chuyên viên chăm sóc khách hàng. Khi khiếu nại gắn với một đơn hàng, yêu cầu hỗ trợ lưu mã đơn, nên chuyên viên thấy ngay sản phẩm, ngày giao và tình trạng thanh toán mà không phải hỏi lại khách.

Bộ nhận diện dấu hiệu câu hỏi ban đầu dựa trên từ khóa như “cho hỏi”, “là sao”, “bảo hành” và dấu chấm hỏi. Độ chính xác của bộ nhận diện này sẽ được kiểm tra thủ công trên một mẫu ngẫu nhiên trước khi đưa vào vận hành.

**Định tuyến yêu cầu về dịch vụ.** Bộ phận phụ trách được chọn theo đối tượng: người bán chuyển bộ phận bán hàng; vận chuyển chuyển bộ phận kho vận hoặc đối tác vận chuyển; nền tảng chia hai, lỗi website, đặt hàng, thanh toán chuyển quản trị viên hệ thống, còn khuyến mãi, trả góp, quà tặng chuyển bộ phận kinh doanh. Mọi trao đổi với các bộ phận này đi qua chuyên viên chăm sóc khách hàng, là đầu mối duy nhất; QT-02 không tự gửi đi, vì khi đó không ai theo dõi bộ phận đã trả lời chưa và khách đã được phản hồi chưa. Hạn trả lời của từng bộ phận là tham số do doanh nghiệp đặt.

QT-05 thuộc Giai đoạn 2 (C7 - gửi yêu cầu hỗ trợ, B5 - hàng đợi yêu cầu hỗ trợ). Khi hiện thực, bảng support_tickets cần thêm cột bộ phận phụ trách và hạn trả lời; luồng báo cáo định kỳ dùng chức năng tra cứu đánh giá (B2) và kết xuất (S3).

***QT-06 - Xử lý đơn hàng***

Quy trình bắt đầu khi QT-01 tạo ra một đơn ở trạng thái chờ xác nhận và kết thúc khi đơn đã giao hoặc bị hủy. Xử lý đơn là công việc phổ biến của mọi nhà bán lẻ trực tuyến; giá trị riêng mà hệ thống thêm vào nằm ở bước cuối, nơi đơn đã giao trở thành điều kiện để viết đánh giá ở QT-02.

***Bảng 5.17.** Luồng chính của QT-06*

| **Bước** | **Vai trò**                  | **Công việc**                                                                                                                                                                                                                                                               |
|----------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Hệ thống                     | Đưa đơn ở trạng thái chờ xác nhận vào danh sách đơn của nhân viên bán hàng                                                                                                                                                                                                  |
| 2        | Nhân viên bán hàng           | Kiểm tra thông tin nhận hàng và tình trạng thanh toán                                                                                                                                                                                                                       |
| 3        | Nhân viên bán hàng, Hệ thống | Đơn không hợp lệ: nhân viên hủy đơn kèm lý do; hệ thống hoàn tồn kho, đánh dấu cần hoàn tiền nếu đơn đã thanh toán trực tuyến, và thông báo cho khách; với đơn đã thanh toán trực tuyến, nhân viên hoàn tiền cho khách ngoài hệ thống rồi đánh dấu đã hoàn tiền kèm ghi chú |
| 4        | Nhân viên bán hàng           | Đơn hợp lệ: xác nhận đơn                                                                                                                                                                                                                                                    |
| 5        | Nhân viên bán hàng           | Đóng gói, bàn giao cho đơn vị vận chuyển (ngoài hệ thống), cập nhật trạng thái đang giao                                                                                                                                                                                    |
| 6        | Khách hàng                   | Nhận hàng; với thanh toán khi nhận hàng, khách trả tiền cho người giao                                                                                                                                                                                                      |
| 7        | Nhân viên bán hàng           | Cập nhật trạng thái đã giao; với thanh toán khi nhận hàng, ghi nhận đã thu tiền                                                                                                                                                                                             |
| 8        | Hệ thống                     | Mở quyền viết đánh giá cho từng sản phẩm trong đơn và mời khách đánh giá; chuyển sang QT-02                                                                                                                                                                                 |

Khách hàng được tự hủy đơn khi đơn còn ở trạng thái chờ thanh toán hoặc chờ xác nhận; sau khi nhân viên xác nhận, chỉ nhân viên được hủy. Mọi lần đổi trạng thái được ghi vào lịch sử trạng thái kèm người thực hiện, nên khi có khiếu nại ở QT-05 có thể truy lại ai đã làm gì và lúc nào. Với đơn đã thanh toán trực tuyến rồi bị hủy, hệ thống đánh dấu cần hoàn tiền; nhân viên hoàn tiền cho khách ngoài hệ thống rồi đánh dấu đã hoàn tiền kèm ghi chú, và hệ thống ghi người thực hiện cùng thời điểm. Hệ thống không tự hoàn tiền vì thanh toán là giả lập. Các trạng thái và bước chuyển hợp lệ được đặc tả ở Hình 5.23.

5.1.2. Ma trận vai trò và quy trình

Ma trận dùng ký hiệu RACI: **R** - người trực tiếp thực hiện; **A** - người chịu trách nhiệm cuối cùng và phê duyệt; **C** - được hỏi ý kiến; **I** - được thông báo kết quả. Mỗi quy trình có đúng một vai trò giữ chữ A.

***Bảng 5.18.** Ma trận RACI giữa vai trò và quy trình nghiệp vụ*

| **Vai trò**        | **QT-01** | **QT-02** | **QT-03** | **QT-04** | **QT-05** | **QT-06** |
|--------------------|-----------|-----------|-----------|-----------|-----------|-----------|
| Khách hàng         | A, R      | R         | \-        | \-        | R         | R         |
| Nhân viên bán hàng | \-        | \-        | \-        | \-        | C         | A, R      |
| Quản lý ngành hàng | \-        | I         | A, R      | C         | I         | \-        |
| Chuyên viên CSKH   | \-        | A, R      | C         | C         | A, R      | \-        |
| Quản trị hệ thống  | \-        | \-        | \-        | A, R      | \-        | \-        |
| Hệ thống           | R         | R         | R         | R         | R         | R         |

Ma trận này là căn cứ để thiết kế phân quyền theo vai trò: vai trò giữ R hoặc A ở quy trình nào thì được cấp quyền truy cập các chức năng tương ứng. Chuyên viên chăm sóc khách hàng giữ A, R ở QT-02 (đánh giá sau mua và xử lý phản hồi) vì bước sàng lọc nằm trong quy trình này, và là C ở QT-04 (kiểm soát chất lượng phân tích và cập nhật mô hình); quản lý ngành hàng là C ở QT-04 vì việc chạy lại phân tích làm thay đổi bảng xếp hạng mà họ dùng để quyết định nhập hàng. Nhân viên bán hàng giữ A, R ở QT-06 (xử lý đơn hàng) và là C ở QT-05 (xử lý khiếu nại và phản hồi dịch vụ), vì khiếu nại về giao hàng cần thông tin từ người trực tiếp xử lý đơn.

5.1.3. Mô hình hóa tương tác

Use case được suy ra trực tiếp từ danh mục yêu cầu chức năng ở Bảng 4.6 và các bước có sự tham gia của hệ thống trong các quy trình ở mục 5.1.1. Mỗi use case gắn với một mã yêu cầu, nhờ đó truy vết được từ quy trình nghiệp vụ tới yêu cầu, rồi tới use case.

**Tác nhân.** Hệ thống có sáu tác nhân chính và một tác nhân trừu tượng. Người mua kế thừa Khách vãng lai, vì mọi việc khách chưa đăng nhập làm được thì người mua cũng làm được. Tác nhân trừu tượng Thành viên là cha của năm vai trò có tài khoản, dùng cho các use case cần đăng nhập. Hệ thống không phải tác nhân; nhà phân phối và đơn vị vận chuyển cũng không, vì họ giao tiếp với doanh nghiệp chứ không thao tác trên hệ thống. Hệ thống không có tác nhân lập lịch riêng: chạy phân tích theo lịch là thao tác do quản trị viên hệ thống thiết lập trong UC21 (chạy phân tích theo batch), nên lượt chạy theo lịch được quy về tác nhân này.

***Bảng 5.19.** Các tác nhân của hệ thống*

| **Tác nhân**       | **Loại**   | **Mô tả**                                                                                                                       |
|--------------------|------------|---------------------------------------------------------------------------------------------------------------------------------|
| Khách vãng lai     | Chính      | Chưa đăng nhập; xem sản phẩm, nhận gợi ý, phân tích tức thời, đăng ký                                                           |
| Người mua          | Chính      | Kế thừa Khách vãng lai và Thành viên; mua hàng, theo dõi đơn, viết đánh giá sau khi nhận hàng, gửi yêu cầu hỗ trợ, lưu tiêu chí |
| Nhân viên bán hàng | Chính      | Kế thừa Thành viên; xác nhận, cập nhật trạng thái và hủy đơn hàng                                                               |
| Quản lý ngành hàng | Chính      | Kế thừa Thành viên; theo dõi phản hồi, quản lý danh mục                                                                         |
| Chuyên viên CSKH   | Chính      | Kế thừa Thành viên; sàng lọc bình luận, xử lý yêu cầu hỗ trợ                                                                    |
| Quản trị hệ thống  | Chính      | Kế thừa Thành viên; quản lý tài khoản, mô hình, lịch chạy phân tích theo batch và hai điểm duyệt                                |
| Thành viên         | Trừu tượng | Cha của năm vai trò có tài khoản; đăng nhập, đăng xuất                                                                          |

**Danh mục use case.** Hệ thống có 28 use case hướng tới tác nhân và hai use case nội bộ chỉ được gọi từ use case khác. Hai mươi mốt use case hướng tới tác nhân và UC-A1 (phân tích một đánh giá) thuộc Giai đoạn 1, phủ đúng mười chín yêu cầu chức năng của Giai đoạn 1; yêu cầu S1 (đăng nhập, đăng ký, phân quyền) được tách thành đăng ký và đăng nhập, yêu cầu S2 (tài khoản và theo dõi mô hình) và S5 (chạy lại phân tích theo batch) mỗi yêu cầu ứng với nhiều use case. Bảy use case UC05, UC09, UC11, UC13, UC14, UC17, UC18 và UC-A3 thuộc Giai đoạn 2. UC24 đến UC28 thuộc chu trình mua bán; UC10 (viết đánh giá) là điểm nối giữa mua bán và phân tích.

***Bảng 5.20.** Danh mục use case*

| **Mã** | **Use case**                                               | **Tác nhân**               | **Yêu cầu** | **Quan hệ**                        |
|--------|------------------------------------------------------------|----------------------------|-------------|------------------------------------|
| UC01   | Duyệt, tìm kiếm và lọc sản phẩm                            | Khách vãng lai             | C1          |                                    |
| UC02   | Xem chi tiết sản phẩm và biểu đồ khía cạnh                 | Khách vãng lai             | C2          |                                    |
| UC03   | Xem đánh giá theo khía cạnh                                | Khách vãng lai             | C3          | «extend» UC02                      |
| UC04   | Nhận gợi ý theo khía cạnh ưu tiên                          | Khách vãng lai             | C4          |                                    |
| UC05   | So sánh sản phẩm theo khía cạnh                            | Khách vãng lai             | C5          |                                    |
| UC06   | Phân tích tức thời một đoạn văn bản                        | Khách vãng lai, Thành viên | A2          | «include» UC-A1                    |
| UC07   | Đăng ký tài khoản                                          | Khách vãng lai             | S1          |                                    |
| UC08   | Đăng nhập, đăng xuất                                       | Thành viên                 | S1          |                                    |
| UC09   | Lưu tiêu chí ưu tiên, có xin đồng ý                        | Người mua                  | S4          | «extend» UC04                      |
| UC10   | Viết đánh giá cho sản phẩm đã nhận                         | Người mua                  | C6          | «include» UC-A1; «include» UC-A3   |
| UC11   | Gửi yêu cầu hỗ trợ                                         | Người mua                  | C7          | «include» UC-A1                    |
| UC12   | Xem bảng điều khiển phản hồi theo khía cạnh                | Quản lý ngành hàng         | B1          |                                    |
| UC13   | Xem cảnh báo khía cạnh bất thường                          | Quản lý ngành hàng         | B4          | «extend» UC12                      |
| UC14   | Kết xuất báo cáo                                           | Quản lý ngành hàng         | S3          | «extend» UC12                      |
| UC15   | Quản lý danh mục sản phẩm và tồn kho                       | Quản lý ngành hàng         | B6, B8      |                                    |
| UC16   | Tra cứu đánh giá theo khía cạnh và cực cảm xúc             | CSKH, Quản lý ngành hàng   | B2          |                                    |
| UC17   | Sàng lọc bình luận đã gắn tag                              | CSKH                       | B3          |                                    |
| UC18   | Xử lý yêu cầu hỗ trợ                                       | CSKH                       | B5          | «include» UC16                     |
| UC19   | Quản lý tài khoản và phân quyền                            | Quản trị hệ thống          | S2          |                                    |
| UC20   | Theo dõi thông số mô hình                                  | Quản trị hệ thống          | S2          |                                    |
| UC21   | Chạy phân tích theo batch, chạy ngay hoặc đặt lịch định kỳ | Quản trị hệ thống          | S5          | «include» UC-A1; «include» UC-A3   |
| UC22   | Duyệt đưa mô hình mới vào vận hành                         | Quản trị hệ thống          | S5          |                                    |
| UC23   | Duyệt công bố kết quả phân tích lại                        | Quản trị hệ thống          | S5          |                                    |
| UC24   | Quản lý giỏ hàng                                           | Người mua                  | C8          |                                    |
| UC25   | Đặt hàng                                                   | Người mua                  | C9          | «include» UC26                     |
| UC26   | Thanh toán (khi nhận hàng hoặc trực tuyến giả lập)         | Người mua                  | C10         |                                    |
| UC27   | Theo dõi và hủy đơn hàng của tôi                           | Người mua                  | C11         |                                    |
| UC28   | Xử lý đơn hàng                                             | Nhân viên bán hàng         | B7          |                                    |
| UC-A1  | Phân tích khía cạnh và cảm xúc một đánh giá                | Nội bộ                     | A1          | Được gọi từ UC06, UC10, UC11, UC21 |
| UC-A3  | Phân loại đối tượng của phản hồi                           | Nội bộ                     | A3          | Được gọi từ UC10, UC21             |

Việc tinh chỉnh lại mô hình trong QT-04 (kiểm soát chất lượng phân tích và cập nhật mô hình) do quản trị viên thực hiện bằng script huấn luyện bên ngoài hệ thống, không qua giao diện, nên không là use case. Hệ thống chỉ tham gia ở hai điểm duyệt UC22 (duyệt mô hình mới) và UC23 (duyệt công bố kết quả phân tích lại).

**Sơ đồ use case.** Hình 5.1 là sơ đồ tổng quát, gom các use case thành mười nhóm chức năng. Hình 5.2, Hình 5.3, Hình 5.4 và Hình 5.5 phân rã từng nhóm, có đủ quan hệ include và extend. Use case thuộc Giai đoạn 2 được vẽ nền xám, viền đứt.

***Hình 5.1.** Sơ đồ use case tổng quát*

***Hình 5.2.** Sơ đồ use case phân rã nhóm tìm hiểu sản phẩm và tài khoản*

***Hình 5.3.** Sơ đồ use case phân rã nhóm mua hàng, xử lý đơn và đánh giá sau mua*

***Hình 5.4.** Sơ đồ use case phân rã nhóm vận hành*

***Hình 5.5.** Sơ đồ use case phân rã nhóm quản trị*

**Đặc tả use case Giai đoạn 1.** Các bảng dưới đây đặc tả mười bốn use case của khu mua sắm, mua bán và phân tích; đăng ký và đăng nhập được gộp trong một bảng, đặt hàng và thanh toán được gộp trong một bảng. Tám use case của khu quản trị thuộc Giai đoạn 1 (UC12, UC15, UC16, UC19–UC23) được đặc tả ở Phụ lục B để giữ chương này gọn; phụ lục này đặc tả thêm sáu use case của Giai đoạn 2 (UC11, UC13, UC14, UC17, UC18, UC-A3) để làm rõ ranh giới phạm vi.

***Bảng 5.21.** Đặc tả use case UC01 - Duyệt, tìm kiếm và lọc sản phẩm*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC01 - Duyệt, tìm kiếm và lọc sản phẩm</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai, và mọi tác nhân kế thừa</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người dùng xem danh mục điện thoại, tìm theo tên và lọc theo khoảng giá, hãng</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Danh mục sản phẩm đã được nạp</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng mở trang danh mục.</p>
<p>2. Hệ thống hiển thị danh sách sản phẩm đang kinh doanh: tên, ảnh, giá, số sao trung bình, số lượt đánh giá. Sản phẩm ngừng kinh doanh không xuất hiện trong danh mục và gợi ý, nhưng trang chi tiết vẫn mở được để đơn hàng cũ trỏ tới.</p>
<p>3. Người dùng nhập từ khóa, chọn bộ lọc khoảng giá và hãng, chọn cách sắp xếp.</p>
<p>4. Hệ thống trả về danh sách thỏa điều kiện, có phân trang.</p>
<p>5. Người dùng chọn một sản phẩm và chuyển sang UC02.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>3a. Người dùng chuyển sang nhận gợi ý theo khía cạnh: sang UC04.</p>
<p>4a. Không có sản phẩm thỏa điều kiện: hệ thống báo không tìm thấy và gợi ý bỏ bớt bộ lọc.</p></th>
</tr>
<tr class="odd">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu</th>
</tr>
<tr class="header">
<th>Yêu cầu liên quan</th>
<th>C1; NF-02</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.22.** Đặc tả use case UC02 - Xem chi tiết sản phẩm và biểu đồ khía cạnh*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC02 - Xem chi tiết sản phẩm và biểu đồ khía cạnh</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai, và mọi tác nhân kế thừa</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người dùng xem thông tin sản phẩm cùng tỉ lệ khen, chê, trung tính ở từng khía cạnh</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Sản phẩm tồn tại; kết quả phân tích theo khía cạnh đã được tính theo batch</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng chọn một sản phẩm.</p>
<p>2. Hệ thống hiển thị ảnh, giá, thông số, số sao trung bình và số lượt đánh giá.</p>
<p>3. Hệ thống hiển thị biểu đồ tỉ lệ khen, chê, trung tính của từng khía cạnh trong mười khía cạnh, kèm số lượt nhắc.</p>
<p>4. Người dùng chọn một khía cạnh trên biểu đồ để xem đánh giá tương ứng (điểm mở rộng sang UC03).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Người dùng bấm Lưu: sản phẩm được thêm vào danh sách sản phẩm đã lưu, giữ trên trình duyệt (MH-25).</p>
<p>2b. Người dùng bấm So sánh: sản phẩm được thêm vào danh sách so sánh, tối đa ba sản phẩm; người dùng mở trang so sánh ở UC05 (MH-24).</p>
<p>3a. Khía cạnh có dưới 8 lượt nhắc: hiển thị “chưa đủ dữ liệu thống kê” kèm số lượt thực tế, không hiển thị tỉ lệ.</p>
<p>3b. Sản phẩm chưa có đánh giá nào: hiển thị trạng thái sản phẩm mới.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Thống kê tính từ đầu ra suy luận của mô hình và chỉ gồm các nhãn đạt ngưỡng tin cậy (QT-02, mục 5.3.6)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>C2</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.23.** Đặc tả use case UC03 - Xem đánh giá theo khía cạnh*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC03 - Xem đánh giá theo khía cạnh</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai, và mọi tác nhân kế thừa</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Mở rộng của UC02: người dùng đọc các đánh giá gốc đã được phân loại theo khía cạnh và cực cảm xúc</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người dùng đang ở trang chi tiết sản phẩm (UC02)</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng chọn một khía cạnh trên biểu đồ; hệ thống hiện phần đọc kỹ khía cạnh đó gồm tỉ lệ khen, số lượt khen, trung tính, chê, và trích một đánh giá khen, một đánh giá chê mới nhất. Người dùng bấm số lượt của một cực để lọc danh sách theo đúng cực đó.</p>
<p>2. Hệ thống hiển thị các đánh giá gốc có khía cạnh đó với cực đã chọn, kèm số sao và toàn bộ nhãn khía cạnh của từng đánh giá. Nhãn lấy từ lượt phân tích đã công bố và chỉ gồm nhãn đạt ngưỡng tin cậy τ, giống thống kê ở UC02.</p>
<p>3. Người dùng đổi bộ lọc hoặc xem trang tiếp theo.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th>2a. Không có đánh giá phù hợp: hệ thống thông báo và giữ nguyên bộ lọc để người dùng chọn lại.</th>
</tr>
<tr class="odd">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu</th>
</tr>
<tr class="header">
<th>Yêu cầu liên quan</th>
<th>C3</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.24.** Đặc tả use case UC04 - Nhận gợi ý theo khía cạnh ưu tiên*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC04 - Nhận gợi ý theo khía cạnh ưu tiên</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai, và mọi tác nhân kế thừa</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người dùng chọn các khía cạnh mình ưu tiên; hệ thống xếp hạng sản phẩm theo điểm ở đúng các khía cạnh đó và giải thích từng gợi ý</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Điểm khía cạnh đã làm mịn của các sản phẩm đã được tính (mục 5.3.6)</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng mở chức năng gợi ý.</p>
<p>2. Hệ thống hiển thị mười khía cạnh để chọn.</p>
<p>3. Người dùng chọn một hoặc nhiều khía cạnh ưu tiên, có thể giới hạn khoảng giá.</p>
<p>4. Hệ thống tính điểm tổng hợp của mỗi sản phẩm bằng trung bình các điểm đã làm mịn ở những khía cạnh được chọn.</p>
<p>5. Hệ thống xếp hạng sản phẩm đang kinh doanh theo điểm tổng hợp; mỗi vị trí thứ năm dành cho sản phẩm chưa đủ dữ liệu (mục 5.3.6). Hai sản phẩm bằng điểm sau khi làm tròn về thang 0–100 thì sản phẩm nhiều lượt nhắc hơn đứng trước.</p>
<p>6. Hệ thống sinh câu giải thích cho từng sản phẩm, với tối đa ba sản phẩm đầu và không quá nửa danh sách, ví dụ “Được xếp cao vì 87% đánh giá khen pin trên 54 lượt nhắc”; các sản phẩm sau dùng câu “Xếp hạng như vậy vì…”. Tỉ lệ trong câu là tỉ lệ khen thực tế, khớp với biểu đồ ở UC02; điểm đã làm mịn chỉ dùng để xếp hạng.</p>
<p>7. Người dùng chọn một sản phẩm và chuyển sang UC02.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>3a. Không chọn khía cạnh nào: hệ thống yêu cầu chọn ít nhất một.</p>
<p>3b. Người mua đã đăng nhập muốn lưu tiêu chí: điểm mở rộng sang UC09.</p>
<p>5a. Không có sản phẩm nào trong khoảng giá: hệ thống thông báo và gợi ý nới khoảng giá.</p>
<p>6a. Một khía cạnh được chọn có dưới 8 lượt nhắc: sản phẩm được gắn cờ chưa đủ dữ liệu và câu giải thích nêu rõ khía cạnh đó thay vì nêu tỉ lệ, ví dụ “Chưa đủ dữ liệu ở camera (5 lượt nhắc)”. Chỉ cần một khía cạnh được chọn có dưới 8 lượt nhắc, sản phẩm được tính là chưa đủ dữ liệu ở bước 5.</p></th>
</tr>
<tr class="odd">
<th>Hậu điều kiện</th>
<th>Tiêu chí ưu tiên chỉ được giữ trong phiên làm việc, không lưu vào cơ sở dữ liệu</th>
</tr>
<tr class="header">
<th>Yêu cầu liên quan</th>
<th>C4; S4</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.25.** Đặc tả use case UC06 - Phân tích tức thời một đoạn văn bản*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC06 - Phân tích tức thời một đoạn văn bản</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai, Thành viên</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người dùng nhập một đoạn văn bản bất kỳ và nhận ngay kết quả phân tích khía cạnh và cảm xúc</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Mô hình đã được nạp vào dịch vụ</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng mở trang phân tích tức thời và nhập văn bản.</p>
<p>2. Hệ thống kiểm tra văn bản không rỗng, không vượt độ dài tối đa, và người dùng chưa vượt giới hạn số lượt.</p>
<p>3. Hệ thống gọi UC-A1 để phân tích.</p>
<p>4. Hệ thống hiển thị các khía cạnh được nhắc tới, cực cảm xúc và độ tin cậy của từng khía cạnh.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Văn bản rỗng hoặc vượt độ dài tối đa: hệ thống báo lỗi và yêu cầu nhập lại.</p>
<p>2b. Vượt giới hạn số lượt trong một khoảng thời gian: hệ thống báo thử lại sau.</p>
<p>4a. Không phát hiện khía cạnh nào: hệ thống báo văn bản không nhắc tới khía cạnh nào trong mười khía cạnh được hỗ trợ.</p>
<p>4b. Có khía cạnh dưới ngưỡng tin cậy: kết quả được hiển thị kèm ghi chú “chưa chắc chắn”.</p></th>
</tr>
<tr class="odd">
<th>Hậu điều kiện</th>
<th>Văn bản người dùng nhập không được lưu vào kho đánh giá và không tính vào thống kê</th>
</tr>
<tr class="header">
<th>Yêu cầu liên quan</th>
<th>A2; NF-03</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.26.** Đặc tả use case UC07, UC08 - Đăng ký, đăng nhập, đăng xuất*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC07, UC08 - Đăng ký, đăng nhập, đăng xuất</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai (đăng ký); Thành viên (đăng nhập, đăng xuất)</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Khách vãng lai tạo tài khoản người mua; thành viên đăng nhập để dùng các chức năng theo vai trò</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Đăng ký: chưa có tài khoản. Đăng nhập: đã có tài khoản</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>Đăng ký:</p>
<p>1. Khách vãng lai nhập email, mật khẩu và họ tên.</p>
<p>2. Hệ thống kiểm tra dữ liệu hợp lệ và email chưa được dùng.</p>
<p>3. Hệ thống tạo tài khoản với vai trò Người mua; mật khẩu được lưu dưới dạng băm.</p>
<p>Đăng nhập:</p>
<p>4. Thành viên nhập email và mật khẩu.</p>
<p>5. Hệ thống xác thực và cấp token phiên đăng nhập kèm vai trò.</p>
<p>6. Hệ thống chuyển tới trang tương ứng với vai trò.</p>
<p>Đăng xuất:</p>
<p>7. Thành viên chọn đăng xuất; hệ thống hủy token.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Email đã tồn tại hoặc dữ liệu không hợp lệ: hệ thống báo lỗi cụ thể.</p>
<p>5a. Sai email hoặc mật khẩu: hệ thống báo lỗi chung, không nêu trường nào sai.</p>
<p>5b. Token hết hạn trong khi đang dùng: hệ thống yêu cầu đăng nhập lại.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Tài khoản nhân viên bán hàng, quản lý ngành hàng, chuyên viên CSKH và quản trị hệ thống không tự đăng ký được; tài khoản do quản trị hệ thống tạo qua UC19, riêng tài khoản quản trị đầu tiên được tạo khi khởi tạo hệ thống. Quyền truy cập theo ma trận RACI ở Bảng 5.18</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Tài khoản được tạo; hoặc phiên đăng nhập được thiết lập; hoặc phiên bị hủy</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S1; NF-04</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.27.** Đặc tả use case UC24 - Quản lý giỏ hàng*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC24 - Quản lý giỏ hàng</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Người mua</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người mua gom các sản phẩm định mua vào giỏ trước khi đặt hàng</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người mua đã đăng nhập; sản phẩm đang kinh doanh</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người mua bấm Thêm vào giỏ ở trang chi tiết hoặc trang gợi ý, chọn số lượng.</p>
<p>2. Hệ thống kiểm tra số lượng trong giỏ cộng thêm không vượt tồn kho.</p>
<p>3. Hệ thống lưu vào giỏ và hiển thị số món trong giỏ.</p>
<p>4. Người mua mở giỏ, đổi số lượng hoặc xóa sản phẩm.</p>
<p>5. Hệ thống hiển thị từng dòng với đơn giá hiện hành, thành tiền và tạm tính.</p>
<p>6. Người mua bấm Đặt hàng, chuyển sang UC25.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>1a. Chưa đăng nhập: hệ thống chuyển tới trang đăng nhập rồi quay lại sản phẩm.</p>
<p>2a. Vượt tồn kho: hệ thống báo số lượng còn lại và không thêm.</p>
<p>5a. Một sản phẩm trong giỏ đã ngừng bán hoặc hết hàng: dòng đó được đánh dấu, không tính vào tạm tính và không cho đặt.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Giỏ hàng không giữ hàng: tồn kho chỉ bị trừ khi đặt hàng thành công (UC25)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Giỏ hàng của người mua được cập nhật; tồn kho không đổi</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>C8</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.28.** Đặc tả use case UC25, UC26 - Đặt hàng và thanh toán*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC25, UC26 - Đặt hàng và thanh toán</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Người mua</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người mua chuyển giỏ hàng thành đơn hàng và chọn cách thanh toán. UC25 luôn gọi UC26; người mua cũng có thể đặt thẳng một sản phẩm bằng nút Mua ngay, hoặc đặt lại một đơn đã hủy, mà không qua giỏ</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người mua đã đăng nhập; giỏ hàng có ít nhất một sản phẩm còn hàng, hoặc người mua chọn Mua ngay một sản phẩm còn hàng, hoặc đặt lại một đơn đã hủy</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người mua nhập họ tên người nhận, số điện thoại, địa chỉ, ghi chú.</p>
<p>2. Người mua chọn thanh toán khi nhận hàng (COD) hoặc trực tuyến giả lập, bấm Đặt hàng.</p>
<p>3. Hệ thống kiểm tra dữ liệu, rồi trong một giao dịch: khóa các dòng sản phẩm, kiểm tra tồn kho, trừ tồn kho, tạo đơn và các dòng đơn với tên và đơn giá tại thời điểm mua, ghi lịch sử trạng thái, xóa giỏ hàng.</p>
<p>4. Hệ thống gọi UC26.</p>
<p>UC26, với COD:</p>
<p>5. Hệ thống tạo bản ghi thanh toán chờ thu, đặt đơn ở trạng thái chờ xác nhận và hiển thị trang đặt hàng thành công kèm mã đơn.</p>
<p>UC26, với trực tuyến giả lập:</p>
<p>6. Hệ thống đặt đơn ở trạng thái chờ thanh toán và chuyển người mua tới trang thanh toán giả lập, có mã QR minh họa, số tiền, mã đơn và hai nút Xác nhận đã thanh toán, Hủy giao dịch.</p>
<p>7. Người mua chọn Xác nhận đã thanh toán; hệ thống ghi nhận đã thanh toán, chuyển đơn sang chờ xác nhận.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>1a. Người mua bấm Mua ngay ở trang chi tiết sản phẩm: trang đặt hàng chỉ gồm đúng sản phẩm đó với số lượng đã chọn; ở bước 3 hệ thống tạo đơn từ dòng này, không đọc và không xóa giỏ hàng.</p>
<p>1b. Đơn thanh toán trực tuyến bị hủy vì người mua chọn Hủy giao dịch: ở trang kết quả đặt hàng, người mua bấm Đặt lại đơn hàng để mở trang đặt hàng với đúng các dòng của đơn cũ; giỏ hàng giữ nguyên như luồng 1a.</p>
<p>3a. Dữ liệu nhận hàng không hợp lệ: hệ thống báo lỗi theo từng trường.</p>
<p>3b. Một sản phẩm không đủ hàng hoặc đã ngừng bán: hệ thống hủy toàn bộ giao dịch, không tạo đơn, báo sản phẩm thiếu và đưa người mua về giỏ. Với luồng 1a, hệ thống đưa người mua về trang sản phẩm thay vì giỏ.</p>
<p>3c. Yêu cầu được gửi lặp với cùng khóa chống trùng: hệ thống trả về đơn đã tạo, không tạo đơn thứ hai.</p>
<p>7a. Người mua chọn Hủy giao dịch: hệ thống ghi nhận thanh toán thất bại, hủy đơn và hoàn tồn kho.</p>
<p>7b. Người mua rời trang giả lập: đơn giữ trạng thái chờ thanh toán; người mua thanh toán lại hoặc tự hủy ở UC27.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Không kết nối cổng thanh toán thật và không thu thông tin thẻ. Mỗi đơn có tối đa một lần thanh toán thành công (NF-07). Phí giao hàng là hằng số cấu hình (30.000 đ), hiển thị trước khi đặt</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Đơn được tạo ở trạng thái chờ xác nhận hoặc chờ thanh toán, tồn kho đã trừ; hoặc đơn bị hủy và tồn kho đã hoàn</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>C9, C10; NF-04, NF-07</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.29.** Đặc tả use case UC27 - Theo dõi và hủy đơn hàng của tôi*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC27 - Theo dõi và hủy đơn hàng của tôi</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Người mua</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người mua xem các đơn của mình, trạng thái hiện tại, lịch sử trạng thái, và hủy đơn khi còn được phép</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người mua đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người mua mở Đơn hàng của tôi.</p>
<p>2. Hệ thống hiển thị danh sách đơn mới nhất trước: mã đơn, ngày đặt, tổng tiền, trạng thái đơn, trạng thái thanh toán.</p>
<p>3. Người mua chọn một đơn.</p>
<p>4. Hệ thống hiển thị các dòng đơn, thông tin nhận hàng và lịch sử trạng thái; với đơn đã giao, mỗi dòng có nút Viết đánh giá (UC10) nếu chưa đánh giá. Với đơn chờ thanh toán, hệ thống hiện nút Thanh toán ngay để mở lại trang thanh toán (UC26). Với đơn đã hủy có thanh toán trực tuyến, hệ thống hiện tình trạng hoàn tiền: đang chờ cửa hàng hoàn lại, hoặc đã hoàn tiền kèm ngày.</p>
<p>5. Với đơn chờ thanh toán hoặc chờ xác nhận, người mua chọn Hủy đơn và nhập lý do.</p>
<p>6. Hệ thống chuyển đơn sang đã hủy, hoàn tồn kho, ghi lịch sử; đơn đã thanh toán trực tuyến được đánh dấu cần hoàn tiền và chờ nhân viên hoàn tiền ở UC28 (luồng 3b).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>3a. Mã đơn không thuộc người đang đăng nhập: hệ thống trả về không tìm thấy.</p>
<p>5a. Đơn đã được xác nhận trở đi: nút Hủy không hiển thị; nếu yêu cầu vẫn được gửi, hệ thống từ chối và báo đơn không còn hủy được.</p></th>
</tr>
<tr class="odd">
<th>Hậu điều kiện</th>
<th>Không đổi dữ liệu khi chỉ xem; hoặc đơn bị hủy và tồn kho đã hoàn</th>
</tr>
<tr class="header">
<th>Yêu cầu liên quan</th>
<th>C11; NF-04</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.30.** Đặc tả use case UC28 - Xử lý đơn hàng*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC28 - Xử lý đơn hàng</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Nhân viên bán hàng</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Nhân viên đưa đơn đi qua các trạng thái từ chờ xác nhận tới đã giao, hoặc hủy đơn không hợp lệ</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Nhân viên bán hàng đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Nhân viên mở danh sách đơn, lọc theo trạng thái, tìm theo mã đơn, sắp theo thời gian chờ lâu nhất hoặc mới nhất; thẻ đếm cho biết số đơn ở mỗi trạng thái và số đơn cần hoàn tiền. Bảng đơn sắp xếp được hai chiều theo từng cột và chọn được số đơn mỗi trang (10, 20 hoặc 50).</p>
<p>2. Hệ thống hiển thị đơn kèm thông tin nhận hàng, các dòng đơn, trạng thái thanh toán và lịch sử.</p>
<p>3. Nhân viên chọn bước tiếp theo: xác nhận, đang giao hoặc đã giao.</p>
<p>4. Hệ thống kiểm tra bước chuyển hợp lệ theo lược đồ trạng thái, cập nhật trạng thái và ghi lịch sử kèm người thực hiện.</p>
<p>5. Khi đơn sang đã giao: với COD, hệ thống ghi nhận đã thu tiền; với mọi đơn, hệ thống mở quyền viết đánh giá cho từng dòng đơn.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>3a. Nhân viên chọn Hủy đơn khi đơn chưa giao: bắt buộc nhập lý do; hệ thống hoàn tồn kho, đánh dấu cần hoàn tiền nếu đã thanh toán trực tuyến.</p>
<p>3b. Đơn đã hủy có thanh toán cần hoàn tiền: nhân viên hoàn tiền cho khách ngoài hệ thống rồi chọn Đánh dấu đã hoàn tiền, bắt buộc nhập ghi chú; hệ thống chuyển thanh toán sang đã hoàn tiền, ghi người thực hiện và thời điểm; người mua thấy tình trạng này ở UC27. Thanh toán không ở trạng thái cần hoàn tiền thì hệ thống từ chối.</p>
<p>4a. Bước chuyển không hợp lệ, ví dụ từ chờ xác nhận nhảy thẳng sang đã giao: hệ thống từ chối và giữ nguyên trạng thái.</p>
<p>4b. Hai nhân viên cùng cập nhật một đơn: hệ thống khóa dòng đơn khi cập nhật, yêu cầu tới sau được kiểm tra lại trên trạng thái mới.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Đơn chờ thanh toán không hiện trong danh sách cần xử lý. Quyền truy cập theo ma trận RACI ở Bảng 5.18</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Trạng thái đơn và lịch sử trạng thái được cập nhật; trạng thái thanh toán được cập nhật khi đánh dấu đã hoàn tiền</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B7; NF-04</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.31.** Đặc tả use case UC10 - Viết đánh giá cho sản phẩm đã nhận*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC10 - Viết đánh giá cho sản phẩm đã nhận</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Người mua</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người mua viết đánh giá cho một sản phẩm trong đơn đã giao; hệ thống phân tích ngay và hiển thị các khía cạnh nhận ra được</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người mua đã đăng nhập; dòng đơn thuộc người mua, đơn ở trạng thái đã giao, dòng đơn chưa có đánh giá</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người mua bấm Viết đánh giá trên một dòng của đơn đã giao (UC27).</p>
<p>2. Người mua chọn số sao từ 1 đến 5 và nhập nội dung.</p>
<p>3. Hệ thống kiểm tra ba điều kiện ở tiền điều kiện và độ dài nội dung.</p>
<p>4. Hệ thống lưu đánh giá, gắn với dòng đơn và sản phẩm.</p>
<p>5. Hệ thống gọi UC-A1 và hiển thị cho người viết các khía cạnh, cực cảm xúc nhận ra được.</p>
<p>5b. Người viết xác nhận, sửa cực cảm xúc, bỏ khía cạnh không đúng hoặc thêm khía cạnh bị bỏ sót, rồi bấm Xác nhận. Hệ thống lưu phần này vào review_aspect_feedback, tách khỏi nhãn của mô hình; khía cạnh nào người viết sửa khác mô hình được đánh dấu để rà soát ở hàng đợi sàng lọc (UC17).</p>
<p>6. Đánh giá hiển thị trên trang sản phẩm; số liệu khía cạnh của sản phẩm được cập nhật ở lượt chạy batch kế tiếp.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>3a. Dòng đơn không thuộc người mua: hệ thống từ chối truy cập.</p>
<p>3b. Đơn chưa giao, hoặc dòng đơn đã được đánh giá: hệ thống từ chối và nêu lý do.</p>
<p>3c. Nội dung rỗng hoặc quá dài: hệ thống báo lỗi.</p>
<p>5a. Không nhận ra khía cạnh nào: đánh giá vẫn được lưu; hệ thống báo không phát hiện khía cạnh cụ thể và người viết vẫn có thể tự chọn khía cạnh mình đã nhắc tới ở bước 5b.</p>
<p>5c. Người viết bấm Bỏ qua: chỉ nhãn của mô hình được giữ; bước xác nhận không bắt buộc và chỉ làm được một lần.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Kết quả phân tích ở bước 5 và phần người viết sửa ở bước 5b không làm thay đổi ngay số liệu công khai; mọi con số trên trang sản phẩm đều lấy từ lượt phân tích đã công bố. Phần người viết sửa chỉ trở thành dữ liệu bổ sung cho mô hình sau khi CSKH xác nhận (QT-02, QT-04). Khi bổ sung kiểm duyệt, đánh giá đi qua thêm cổng kiểm duyệt và phân loại đối tượng phản hồi (UC-A3, QT-02)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Đánh giá được lưu với nguồn là người dùng và liên kết tới đúng một dòng đơn; nếu người viết xác nhận, phần xác nhận được lưu riêng</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>C6, A1</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng 5.32.** Đặc tả use case UC-A1 - Phân tích khía cạnh và cảm xúc một đánh giá*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC-A1 - Phân tích khía cạnh và cảm xúc một đánh giá</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Không có tác nhân trực tiếp. Được gọi từ UC06, UC10 và UC21 (phân tích theo batch); UC11 cũng gọi use case này để gắn sẵn khía cạnh cho yêu cầu hỗ trợ</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Nhận một đoạn văn bản, trả về các khía cạnh được nhắc tới cùng cực cảm xúc và độ tin cậy đã hiệu chuẩn</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Mô hình, bộ tách từ và tham số nhiệt độ T đã được nạp</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Chuẩn hóa Unicode về dạng NFC, chuẩn hóa vị trí dấu, thay teencode theo từ điển cố định.</p>
<p>2. Tách từ bằng VnCoreNLP (mục 5.2.5).</p>
<p>3. Mã hóa thành chuỗi token với độ dài tối đa 160 (mục 5.2.8).</p>
<p>4. Mô hình dự đoán mười khía cạnh, mỗi khía cạnh bốn lớp, cùng một bài toán nhị phân cho nhãn Đánh giá khác.</p>
<p>5. Hiệu chuẩn xác suất bằng tham số nhiệt độ T (mục 2.2.5).</p>
<p>6. Với mỗi khía cạnh được nhắc: lấy lớp có xác suất cao nhất làm kết quả, xác suất đó làm độ tin cậy; gắn cờ nếu dưới ngưỡng τ.</p>
<p>7. Trả về cấu trúc JSON: danh sách khía cạnh, cực cảm xúc, độ tin cậy và cờ dưới ngưỡng.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>1a. Văn bản rỗng sau chuẩn hóa: trả về danh sách rỗng.</p>
<p>3a. Văn bản dài hơn độ dài tối đa: phần vượt quá bị cắt và kết quả được đánh dấu là đã cắt.</p></th>
</tr>
<tr class="odd">
<th>Hậu điều kiện</th>
<th>Không tự lưu kết quả; việc lưu do use case gọi quyết định</th>
</tr>
<tr class="header">
<th>Yêu cầu liên quan</th>
<th>A1</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

5.2. Giải pháp công nghệ

Mỗi công nghệ được chọn sau khi đối sánh với ít nhất hai phương án thay thế. Tiêu chí đối sánh được rút ra từ yêu cầu của đề tài: mỗi tiêu chí ghi rõ yêu cầu chức năng, yêu cầu phi chức năng hoặc mục thiết kế mà nó phục vụ. Thông tin trong các bảng lấy từ tài liệu chính thức của từng công nghệ; riêng các con số về bộ tách từ do nhóm đo trực tiếp trên UIT-ViSFD bằng mã ở Phụ lục G.

5.2.1. Frontend

***Bảng 5.33.** Đối sánh công nghệ frontend*

| **Tiêu chí**                                                                                                                                         | **Phục vụ**                           | **React**                                                                                                                               | **Vue**                                                                                                             | **Angular**                                                          |
|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Có thư viện biểu đồ cột chồng khen, chê, trung tính và biểu đồ so sánh nhiều sản phẩm                                                                | C2, C5, B1                            | Có                                                                                                                                      | Có                                                                                                                  | Có                                                                   |
| Giữ trạng thái bộ lọc nhiều điều kiện trên địa chỉ trang, để chia sẻ hoặc quay lại kết quả                                                           | C1, C3, C4                            | Có, qua bộ định tuyến                                                                                                                   | Có, qua bộ định tuyến                                                                                               | Có, qua bộ định tuyến                                                |
| Kiểm tra kiểu khi biên dịch; sinh kiểu dữ liệu từ đặc tả OpenAPI của backend                                                                         | Mục 5.3.7                             | Có, dùng TypeScript                                                                                                                     | Có, dùng TypeScript                                                                                                 | Có, TypeScript là mặc định                                           |
| Kích thước JavaScript tải lần đầu của cùng một ứng dụng mẫu hai trang có bộ định tuyến, nén gzip; trong ngoặc là riêng phần lõi (nhóm đo, Phụ lục G) | Thời gian tải trên điện thoại (NF-06) | 79 KB (66 KB)                                                                                                                           | 33 KB (25 KB)                                                                                                       | 64 KB (35 KB)                                                        |
| Chu kỳ phiên bản lớn và thời gian hỗ trợ                                                                                                             | Bảo trì sau bàn giao (mục 4.1)        | Bốn bản lớn trong bảy năm: 16 (9/2017), 17 (10/2020), 18 (3/2022), 19 (12/2024); các bản cũ vẫn nhận bản vá bảo mật nghiêm trọng \[57\] | Vue 3 là bản lớn hiện hành; chuyển từ Vue 2 lên Vue 3 phá vỡ tương thích, Vue 2 ngừng hỗ trợ ngày 31/12/2023 \[56\] | Một bản lớn mỗi 12 tháng; mỗi bản được hỗ trợ khoảng 24 tháng \[55\] |
| Mức sử dụng trong lập trình viên chuyên nghiệp, khảo sát Stack Overflow 2025 \[47\]                                                                  | Bảo trì sau bàn giao (mục 4.1)        | 46,9%                                                                                                                                   | 18,4%                                                                                                               | 19,8%                                                                |
| Giấy phép                                                                                                                                            | Mục 5.3.10                            | MIT                                                                                                                                     | MIT                                                                                                                 | MIT                                                                  |

Cả ba ứng viên đáp ứng như nhau ba tiêu chí chức năng đầu tiên, nên các tiêu chí này không phân định được. Giấy phép của cả ba đều là MIT. Khác biệt nằm ở ba tiêu chí còn lại, và không ứng viên nào dẫn đầu ở cả ba.

- **Kích thước tải lần đầu: Vue nhỏ nhất.** Nhóm dựng cùng một ứng dụng mẫu bằng cả ba framework: trang danh sách 50 sản phẩm có ô lọc giữ trên địa chỉ trang và trang chi tiết, mỗi bản dùng bộ định tuyến chính thức của framework đó. Sau khi nén gzip, mã JavaScript tải lần đầu là 33 KB với Vue, 64 KB với Angular và 79 KB với React; riêng phần lõi không có bộ định tuyến là 25 KB, 35 KB và 66 KB. React nặng hơn Vue khoảng 46 KB.

- **Chu kỳ nâng cấp: Angular đòi hỏi nhiều nhất.** Angular ra một bản lớn mỗi năm và mỗi bản được hỗ trợ khoảng 24 tháng \[55\], nên một hệ thống vận hành lâu dài phải nâng cấp định kỳ để còn nhận bản vá. React ra bốn bản lớn trong bảy năm và vẫn vá lỗi bảo mật nghiêm trọng cho các bản cũ \[57\]. Vue ổn định ở bản 3 từ năm 2020, nhưng lần chuyển từ Vue 2 lên Vue 3 phá vỡ tương thích và Vue 2 đã ngừng hỗ trợ \[56\].

- **Quy mô sử dụng: React lớn nhất.** Theo khảo sát Stack Overflow 2025 \[47\], React được 46,9% lập trình viên chuyên nghiệp sử dụng, gấp khoảng 2,4 đến 2,5 lần hai phương án còn lại. Quy mô này quyết định số thư viện thành phần có sẵn và khả năng tìm người bảo trì. Giới hạn của số liệu là khảo sát phản ánh cộng đồng toàn cầu, không riêng thị trường Việt Nam.

Hệ thống được thiết kế cho một doanh nghiệp bán lẻ vận hành lâu dài (mục 4.1), nên nhóm ưu tiên hai tiêu chí về bảo trì hơn kích thước tải. React đứng đầu về quy mô sử dụng và có chu kỳ phiên bản dài hơn Angular. Angular nhỏ hơn React ở bản đầy đủ nhưng phải nâng cấp hằng năm. Vue nhẹ nhất và là phương án thay thế gần nhất.

Tiêu chí kết xuất phía máy chủ không được đưa vào đối sánh vì tối ưu cho công cụ tìm kiếm không thuộc phạm vi của đề tài (Bảng 8.1). Khi triển khai thật, yêu cầu này cần bổ sung và Next.js là phương án nên xem xét (Bảng 8.1).

**Lựa chọn: React kết hợp TypeScript.** Đánh đổi được chấp nhận là mã tải lần đầu nặng hơn Vue khoảng 46 KB sau nén. Đề tài không có yêu cầu phi chức năng về thời gian tải trang; phần chênh lệch là mã nền của framework, chỉ tải ở lần truy cập đầu rồi được trình duyệt lưu đệm. Kích thước gói được đo lại khi hiện thực xong Giai đoạn 1 (mục 7.1). Nếu sau này cần đặt ngưỡng thời gian tải trên mạng di động, tiêu chí này cần được cân nhắc lại và Vue là phương án đầu tiên nên xem xét.

5.2.2. Backend

***Bảng 5.34.** Đối sánh công nghệ backend*

| **Tiêu chí**                                           | **Phục vụ**   | **FastAPI**                                                       | **Django REST Framework**                                             | **Flask**                                                   | **Express (Node.js)**                      |
|--------------------------------------------------------|---------------|-------------------------------------------------------------------|-----------------------------------------------------------------------|-------------------------------------------------------------|--------------------------------------------|
| Nạp mô hình PyTorch ngay trong tiến trình phục vụ      | A1, A2, NF-03 | Có                                                                | Có                                                                    | Có                                                          | Không; phải dựng thêm dịch vụ Python riêng |
| Vẫn phục vụ yêu cầu khác khi một yêu cầu đang suy luận | NF-02, NF-03  | Có; hàm khai báo bằng def được chạy trong nhóm luồng riêng \[48\] | View chạy đồng bộ; cần thêm tiến trình phục vụ                        | Mỗi yêu cầu chiếm một worker, kể cả view bất đồng bộ \[50\] | Có, nhưng suy luận nằm ở dịch vụ khác      |
| Tự sinh đặc tả OpenAPI                                 | Mục 5.3.7     | Tích hợp sẵn                                                      | Bản tích hợp đã ngừng khuyến nghị, chuyển sang drf-spectacular \[49\] | Cần thư viện bổ sung                                        | Cần thư viện bổ sung                       |
| Kiểm tra dữ liệu đầu vào theo khai báo kiểu            | NF-04         | Tích hợp (Pydantic)                                               | Tích hợp (serializer)                                                 | Cần thư viện bổ sung                                        | Cần thư viện bổ sung                       |
| Có sẵn ORM và trang quản trị                           | B6, S2        | Không; dùng SQLAlchemy, Alembic                                   | Có                                                                    | Không                                                       | Không                                      |
| Giấy phép                                              | Mục 5.3.10    | MIT                                                               | BSD-3-Clause                                                          | BSD-3-Clause                                                | MIT                                        |

Express bị loại ở tiêu chí đầu tiên: mô hình ACSA chạy bằng PyTorch, nên dùng Node.js buộc phải tách phần suy luận thành dịch vụ thứ hai và tốn thêm một chặng truyền dữ liệu, bất lợi cho ngưỡng 150ms của NF-03 (độ trễ phân tích tức thời). Trong ba framework Python, FastAPI là lựa chọn duy nhất đáp ứng cả hai tiêu chí xử lý đồng thời và tự sinh đặc tả OpenAPI mà không cần thư viện ngoài.

Đánh đổi được chấp nhận là FastAPI không có sẵn ORM và trang quản trị như Django. Backend bổ sung SQLAlchemy và công cụ chuyển đổi lược đồ Alembic. Trang quản trị dựng sẵn của Django cũng không thay được các màn hình vận hành của đề tài, vì các chức năng B3 (hàng đợi sàng lọc), B6 (quản lý danh mục sản phẩm) và S5 (chạy lại phân tích theo batch) có luồng duyệt hai bước và phân quyền theo vai trò riêng (QT-04 - kiểm soát chất lượng phân tích và cập nhật mô hình), không phải thao tác thêm, sửa, xóa đơn thuần.

**Lựa chọn: FastAPI.** Điểm cuối phân tích tức thời được khai báo bằng def để chạy trong nhóm luồng, không chặn vòng lặp sự kiện trong khi mô hình suy luận.

5.2.3. Cơ sở dữ liệu

***Bảng 5.35.** Đối sánh hệ quản trị cơ sở dữ liệu*

| **Tiêu chí**                                                                                                                                         | **Phục vụ**          | **PostgreSQL**                   | **MySQL**                                               | **MongoDB**                                             |
|------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| Ràng buộc toàn vẹn giữa sản phẩm, đánh giá và kết quả phân tích: khóa ngoại, CHECK cho số sao và độ tin cậy                                          | Mục 4.3.3, 5.3.5     | Có                               | Có; CHECK được thực thi từ bản 8.0.16 \[52\]            | Không có khóa ngoại; chỉ kiểm tra theo lược đồ tài liệu |
| Giao dịch nhiều bảng và khóa dòng khi trừ tồn kho, để hai đơn đặt cùng lúc không bán vượt số hàng còn                                                | C9, NF-07            | Có; SELECT … FOR UPDATE \[51\]   | Có, với bộ máy lưu trữ InnoDB                           | Có giao dịch nhiều tài liệu từ bản 4.0                  |
| Đếm khen, chê, trung tính theo khía cạnh trong một truy vấn tổng hợp                                                                                 | C2, B1               | Mệnh đề FILTER \[51\]            | Dùng biểu thức CASE                                     | Aggregation pipeline                                    |
| Ràng buộc duy nhất có điều kiện: mỗi đơn tối đa một lần thanh toán thành công, đúng một mô hình đang hoạt động, đúng một lượt phân tích được công bố | NF-07, QT-04         | Chỉ mục duy nhất một phần \[51\] | Không có chỉ mục một phần; phải kiểm tra trong ứng dụng | Chỉ mục một phần, nhưng không có khóa ngoại             |
| Lưu thông số kỹ thuật có cấu trúc khác nhau giữa các dòng máy, có chỉ mục                                                                            | C1, B6               | Kiểu JSONB, chỉ mục GIN \[51\]   | Kiểu JSON; chỉ mục qua cột sinh                         | Lưu dạng tài liệu                                       |
| Mức sử dụng trong lập trình viên chuyên nghiệp, khảo sát Stack Overflow 2025 \[47\]                                                                  | Bảo trì sau bàn giao | 58,2%                            | 39,6%                                                   | 24,3%                                                   |
| Giấy phép                                                                                                                                            | Mục 5.3.10           | PostgreSQL License (dễ dãi)      | GPLv2 cho bản Community                                 | SSPL \[53\]                                             |

MongoDB bị loại ở tiêu chí đầu tiên: dữ liệu của đề tài có quan hệ xác định giữa sản phẩm, đơn hàng, đánh giá, lượt phân tích và nhãn khía cạnh, và lược đồ ở mục 5.3.5 dựa vào khóa ngoại để bảo đảm mỗi nhãn luôn gắn với đúng một đánh giá và một lượt phân tích. MySQL đáp ứng tiêu chí này và là phương án gần nhất. PostgreSQL được chọn vì có sẵn ba tính năng mà thiết kế dùng trực tiếp: mệnh đề FILTER cho truy vấn thống kê, chỉ mục duy nhất một phần cho các ràng buộc có điều kiện, và JSONB có chỉ mục cho thông số sản phẩm; đồng thời giấy phép dễ dãi hơn.

**Lựa chọn: PostgreSQL.**

5.2.4. Các giải pháp cho bài toán ACSA

Đề tài hiện thực và đối sánh hai giải pháp cho bài toán mục tiêu, ở hai mức độ phức tạp:

***Bảng 5.36.** Hai giải pháp được hiện thực và đối sánh*

| **Mã** | **Giải pháp**         | **Mô tả**                                                                                                                     | **Vai trò**           |
|--------|-----------------------|-------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| GP-1   | Mô hình cơ sở cổ điển | Biểu diễn văn bản bằng TF-IDF, phân loại bằng máy vectơ hỗ trợ hoặc hồi quy logistic, một bộ phân loại cho mỗi khía cạnh      | Mốc so sánh thấp nhất |
| GP-2   | PhoBERT đa đầu ra     | Tinh chỉnh PhoBERT base-v2, một tầng phân loại tuyến tính giải quyết đồng thời mười bài toán bốn lớp và một bài toán nhị phân | Giải pháp chính       |

**Lý do chọn hai giải pháp này.** GP-1 (TF-IDF và hồi quy logistic) cần thiết để chứng minh rằng mô hình ngôn ngữ tiền huấn luyện thực sự mang lại cải thiện, chứ không phải bài toán vốn đã dễ. Hai giải pháp dùng chung một đường ống tiền xử lý và một khung đánh giá, nên khác biệt quan sát được đến từ mô hình chứ không từ cách xử lý dữ liệu. Một giải pháp thứ ba dùng encoder đa ngữ XLM-R, để kiểm chứng lựa chọn mô hình đơn ngữ, được đưa vào hướng phát triển (Bảng 8.1). Trên UIT-ViSFD, PhoBERT và XLM-R chỉ chênh nhau 0,26 điểm trong kết quả đã công bố \[40\]; so sánh giữa hai mô hình được trình bày ở bảng đối sánh mô hình nền dưới đây.

**Lựa chọn mô hình nền cho giải pháp chính.** Nhóm đối sánh sáu ứng viên theo các tiêu chí sau; mỗi tiêu chí trả lời một câu hỏi có ảnh hưởng trực tiếp tới đề tài:

***Bảng 5.37.** Tiêu chí đối sánh mô hình nền*

| **Tiêu chí**                       | **Lý do chọn tiêu chí**                                                                                                      |
|------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| Kết quả đã công bố trên UIT-ViSFD  | Mục tiêu của nhóm là tái lập kết quả; không có mốc trên đúng tập dữ liệu thì không đối chiếu được                            |
| Dạng đầu ra                        | Hệ thống cần nhãn có cấu trúc cho từng khía cạnh để xếp hạng, và xác suất hiệu chuẩn được để chọn ngưỡng rà soát (mục 2.2.5) |
| Số tham số                         | Quyết định chi phí suy luận; hệ thống phải chạy được trên máy chủ không có GPU (mục 5.3.1)                                   |
| Dữ liệu tiền huấn luyện            | Văn phong càng gần bình luận mua sắm thì mô hình càng ít phải học lại                                                        |
| Yêu cầu tiền xử lý                 | Mỗi bước thêm vào đường ống là một nguồn lỗi và một phụ thuộc phải cài đặt                                                   |
| Dữ liệu có rời khỏi hệ thống không | Hệ thống cam kết không gửi nội dung đánh giá ra dịch vụ ngoài (mục 5.3.10)                                                   |
| Giấy phép sử dụng                  | Quyết định phạm vi được phép dùng và nghĩa vụ đi kèm                                                                         |

***Bảng 5.38.** Đối sánh các mô hình nền ứng viên*

| **Tiêu chí**                             | **PhoBERT-base-v2**                                                                                                    | **PhoBERT large**             | **XLM-R base**                               | **ViSoBERT**                                        | **viT5-large**                         | **Mô hình ngôn ngữ lớn qua API** |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------------|-------------------------------|----------------------------------------------|-----------------------------------------------------|----------------------------------------|----------------------------------|
| Loại                                     | Mã hóa, phân loại                                                                                                      | Mã hóa, phân loại             | Mã hóa đa ngữ, phân loại                     | Mã hóa, phân loại                                   | Sinh văn bản                           | Sinh văn bản                     |
| Số tham số                               | 135 triệu \[7\]                                                                                                        | 370 triệu \[7\]               | 270 triệu \[42\]                             | 97 triệu \[41\]                                     | 866 triệu \[43\]                       | Không công bố                    |
| Dữ liệu tiền huấn luyện                  | 20GB báo chí, Wikipedia và 120GB văn bản web OSCAR \[17\]                                                              | 20GB báo chí, Wikipedia \[7\] | 2,5TB, 100 ngôn ngữ; 137GB tiếng Việt \[42\] | Khoảng 1GB bình luận mạng xã hội \[41\]             | 138GB văn bản web tiếng Việt \[43\]    | Không công bố                    |
| Kết quả trên UIT-ViSFD, macro F1 cảm xúc | Bản gốc: 74,44% \[40\]; 78,76% khi kèm tiền xử lý \[5\]; nhóm đo: 66,40 ± 0,66% (30 cặp), 80,53 ± 0,65% (có điều kiện) | Chưa có                       | 74,18% \[40\]                                | Chưa có; nhóm đo: 74,76 ± 0,68% (có điều kiện)      | 81,10% \[40\]                          | Chưa tìm thấy                    |
| Tham khảo: macro F1 trên ViSpamReviews   | Bản gốc: 76,18% \[41\]                                                                                                 | 76,88% \[41\]                 | 76,55% \[41\]                                | 79,06% \[41\]                                       | \-                                     | \-                               |
| Dạng đầu ra                              | Xác suất cho từng nhãn, hiệu chuẩn được                                                                                | Như bên trái                  | Như bên trái                                 | Như bên trái                                        | Chuỗi văn bản, phải tách ra thành nhãn | Văn bản tự do                    |
| Tiền xử lý bắt buộc                      | Tách từ bằng VnCoreNLP                                                                                                 | Tách từ                       | Không                                        | Không                                               | Không                                  | Không                            |
| Dữ liệu rời khỏi hệ thống                | Không                                                                                                                  | Không                         | Không                                        | Không                                               | Không                                  | Có                               |
| Giấy phép                                | AGPL-3.0; bản gốc MIT \[7\]                                                                                            | MIT \[7\]                     | MIT                                          | Chỉ cho nghiên cứu \[41\]                           | Chưa kiểm tra                          | Theo điều khoản nhà cung cấp     |
| Vai trò trong đề tài                     | GP-2, giải pháp chính                                                                                                  | Không dùng                    | Hướng phát triển, đối chứng encoder          | Đối chứng thực nghiệm (mục 7.3.1); hướng phát triển | Hướng phát triển                       | Không dùng                       |

**Quyết định: PhoBERT-base-v2.** Lập luận gồm bốn lý do, mỗi lý do dựa trên một nguồn độc lập.

- **Có mốc đối chiếu trên đúng tập dữ liệu.** PhoBERT có hai kết quả độc lập trên UIT-ViSFD: 74,44% khi dùng nguyên \[40\] và 78,76% khi kèm tiền xử lý phù hợp \[5\]. ViSoBERT và PhoBERT-large chưa có kết quả nào trên tập này, nên không đặt được mục tiêu tái lập.

- **Đầu ra hợp với hệ thống.** Mô hình phân loại trả về xác suất cho từng nhãn của từng khía cạnh. Xác suất này hiệu chuẩn được bằng nhiệt độ (mục 2.2.5) để chọn ngưỡng rà soát, và đi thẳng vào công thức tính điểm và xếp hạng. Mô hình sinh văn bản trả về một chuỗi phải tách ra thành nhãn, và độ tin cậy của cả chuỗi không cho ra xác suất riêng cho từng khía cạnh.

- **Chi phí suy luận thấp với độ chính xác tương đương.** Trên UIT-ViSFD, PhoBERT và XLM-R base cho kết quả gần như bằng nhau \[40\], trong khi PhoBERT-base chỉ có khoảng một nửa số tham số. viT5-large cao hơn khoảng 2,3 điểm so với mốc 78,76% nhưng lớn gấp hơn sáu lần và phải sinh từng token tuần tự, trái với yêu cầu chạy không cần GPU và yêu cầu độ trễ NF-03.

- **Bản v2 gần văn phong đánh giá hơn bản gốc.** Ngoài 20GB báo chí và Wikipedia, bản v2 được huấn luyện thêm 120GB văn bản web \[17\], gần với ngôn ngữ đời thường của bình luận mua sắm.

**Những đánh đổi được chấp nhận.** Thứ nhất, PhoBERT-base-v2 không phải lựa chọn cho kết quả cao nhất đã công bố trên UIT-ViSFD; mục tiêu của đề tài là tái lập mức 78,76% chứ không phải vượt các kết quả đã công bố. Thứ hai, ViSoBERT vượt PhoBERT trên cả năm tác vụ văn bản mạng xã hội tiếng Việt mà nhóm tác giả thử nghiệm \[41\], nên là ứng viên hàng đầu cho hướng phát triển; đề tài chưa dùng vì chưa có kết quả trên UIT-ViSFD để đối chiếu và giấy phép chỉ cho phép dùng trong nghiên cứu. Thứ ba, PhoBERT bắt buộc tách từ trước, thêm một bước vào đường ống (mục 5.2.6). Thứ tư, bản v2 dùng giấy phép AGPL-3.0, có nghĩa vụ công bố mã nguồn khi cung cấp hệ thống dưới dạng dịch vụ mạng; trong phạm vi đồ án học thuật điều này không gây trở ngại, và PhoBERT-base bản gốc với giấy phép MIT là phương án dự phòng có cùng kiến trúc.

**Kiểm chứng bằng thực nghiệm.** Sau khi chốt lựa chọn, nhóm huấn luyện cả PhoBERT-base-v2 và ViSoBERT với cùng đầu ra (mười softmax bốn lớp và một sigmoid), cùng độ dài 160 token và cùng ba hạt giống trên phân chia chuẩn của UIT-ViSFD. PhoBERT-base-v2 cho F1 nhận diện khía cạnh 88,89 ± 0,50% so với 84,09 ± 0,53% của ViSoBERT, và F1 cảm xúc có điều kiện 80,53 ± 0,65% so với 74,76 ± 0,68% (mục 7.3.1), nên lựa chọn được giữ nguyên. Giả thuyết ViSoBERT xử lý tốt hơn các biến thể teencode ngoài từ điển, do không qua bước tách từ, chưa được kiểm chứng và được ghi ở Bảng 8.1.

**Lý do không chọn hướng mô hình sinh.** Trên UIT-ViSFD, hướng sinh văn bản hiện cho kết quả cao nhất đã công bố, với viT5-large đạt 81,10% \[40\]. Nhóm vẫn không chọn hướng này vì bốn lý do: backend cần đầu ra có cấu trúc kèm xác suất cho từng khía cạnh để xếp hạng và chọn ngưỡng rà soát; mô hình phân loại dễ áp dụng hàm mất mát có trọng số cho các khía cạnh hiếm; mô hình sinh lớn hơn nhiều và giải mã tuần tự nên tốn tài nguyên suy luận; và thời lượng cùng tài nguyên tính toán của đồ án có hạn. Hướng này được nêu ở mục 8.2 như một khả năng phát triển.

5.2.5. Bộ tách từ tiếng Việt

PhoBERT nhận đầu vào là văn bản đã tách từ, trong đó các âm tiết của một từ được nối bằng dấu gạch dưới, ví dụ “màn_hình”, “cảm_ứng” (mục 2.2.3). Bộ tách từ vì vậy là một thành phần công nghệ của giải pháp AI. Nhóm đối sánh ba công cụ có giấy phép mã nguồn mở:

***Bảng 5.39.** Đối sánh bộ tách từ tiếng Việt*

| **Tiêu chí**                                                           | **Phục vụ** | **VnCoreNLP (RDRSegmenter)**                            | **PyVi**                                                            | **underthesea**                                                     |
|------------------------------------------------------------------------|-------------|---------------------------------------------------------|---------------------------------------------------------------------|---------------------------------------------------------------------|
| Trùng bộ tách từ đã dùng để tiền xử lý dữ liệu tiền huấn luyện PhoBERT | GP-2, NF-01 | Có; tác giả PhoBERT khuyến nghị dùng đúng bộ này \[17\] | Không                                                               | Không                                                               |
| Độ chính xác đã công bố                                                | NF-01       | F1 97,90% trên tập kiểm thử VLSP 2013 \[44\]            | Tài liệu ghi F1 0,985 nhưng không nêu tập đánh giá \[45\]           | Tài liệu chính không công bố \[46\]                                 |
| Trùng khớp với VnCoreNLP trên tập huấn luyện UIT-ViSFD (nhóm đo)       | GP-2        | \-                                                      | 42,7% bình luận tách giống hệt; tạo lại 92,4% từ ghép của VnCoreNLP | 17,2% bình luận tách giống hệt; tạo lại 93,8% từ ghép của VnCoreNLP |
| Môi trường chạy                                                        | NF-05       | Cần Java 1.8 trở lên trong container                    | Thuần Python                                                        | Thuần Python                                                        |
| Giấy phép                                                              | Mục 5.3.10  | GPL-3.0 trở lên \[8\]                                   | MIT                                                                 | Apache-2.0                                                          |

Tiêu chí quyết định là tiêu chí đầu tiên. Bộ từ vựng của PhoBERT được xây trên văn bản đã tách bằng RDRSegmenter, nên khi suy luận, một từ ghép chỉ được nhận đúng nếu được tách theo cùng ranh giới như lúc tiền huấn luyện. Số liệu đo cho thấy khác biệt là đáng kể: với PyVi, chỉ 42,7% bình luận được tách giống hệt VnCoreNLP. Ví dụ, VnCoreNLP ghép “có_khi” còn PyVi để rời “có khi”; ngược lại PyVi ghép “con_gái” và “kinh_khủng_khiếp” còn VnCoreNLP thì không. Tỉ lệ giống hệt có phần phóng đại khác biệt vì nó tính cả cách tách dấu câu, ví dụ PyVi tách “8/3/2019” thành năm đơn vị; chỉ số tạo lại từ ghép, khoảng 92–94%, phản ánh sát hơn mức khác biệt về từ.

**Lựa chọn: VnCoreNLP**, chỉ dùng thành phần tách từ. Đánh đổi được chấp nhận là container backend cần thêm môi trường Java, và giấy phép GPL; trong phạm vi đồ án học thuật, giấy phép này tương thích với giấy phép AGPL-3.0 của PhoBERT-base-v2 đã chấp nhận ở mục 5.2.4. Độ dài chuỗi đã được đo lại với VnCoreNLP ở mục 5.2.8 và không làm thay đổi quyết định max_seq_length.

5.2.6. Chuẩn bị dữ liệu

Hình 5.6 tóm tắt đường ống chuẩn bị dữ liệu. Đường ống có hai nhánh dùng chung tệp gốc: nhánh mô hình biến bình luận thành dữ liệu huấn luyện, nhánh hệ thống nạp danh mục và đánh giá vào cơ sở dữ liệu. Mọi bước có học tham số thống kê chỉ dùng tập huấn luyện (mục 5.2.7).

***Hình 5.6.** Đường ống chuẩn bị dữ liệu*

**Bước 1 - Kiểm tra toàn vẹn nhãn.** Nhóm kiểm tra cả ba tập: không có nhãn sai cú pháp, không có bình luận thiếu nhãn, và không có khía cạnh nào được gán hai cực cảm xúc khác nhau trong cùng một bình luận. Có 170 bình luận chỉ mang nhãn Đánh giá khác, gồm 115 ở tập huấn luyện, 18 ở tập kiểm định và 37 ở tập kiểm thử; các bình luận này có giá trị không đề cập ở cả mười khía cạnh.

**Bước 2 - Chuẩn hóa văn bản.** Văn bản được đưa về dạng Unicode NFC. Tiếp theo là chuẩn hóa kiểu đặt dấu: tiếng Việt có hai cách đặt dấu thanh ở vần “oa, oe, uy”, ví dụ “khỏe” và “khoẻ”. Trong tập huấn luyện có 398 bình luận dùng kiểu “khỏe” và 203 bình luận dùng kiểu “khoẻ”. Từ điển của bộ tách từ VnCoreNLP chỉ chứa kiểu “khoẻ, hoạ, tuỳ, xoá” (nhóm kiểm tra trực tiếp trong tệp từ điển), nên văn bản được chuẩn hóa về kiểu này để bộ tách từ nhận ra từ. Cuối cùng, dấu câu dính liền giữa hai chữ được tách bằng một khoảng trắng, ví dụ “hết pin.còn” thành “hết pin. còn”; quy tắc chỉ áp dụng giữa hai chữ cái nên không ảnh hưởng số thập phân như “6.3 inch”. Trường hợp này xuất hiện ở 1.367 bình luận, tức 17,6% tập huấn luyện.

**Bước 3 - Thay teencode theo từ điển đóng băng.** Từ điển được lập chỉ từ tập huấn luyện. Nhóm liệt kê các từ không có trong danh sách âm tiết của từ điển VnCoreNLP, xếp theo số bình luận chứa từ đó, rồi đọc ngữ cảnh để chọn cách thay. Kết quả là 43 mục. Từ mang nhiều nghĩa như “h” (giờ, hay mạng H+), “s” (sao, giây), “m”, “t”, “p”, “g”, “tr” không được đưa vào; các đơn vị dính liền với số như “500k”, “4tr”, “30p” được giữ nguyên vì cần ngữ cảnh số để hiểu. Tên riêng và thuật ngữ tiếng Anh như “game”, “camera”, “wifi”, “lag” cũng được giữ nguyên.

***Bảng 5.40.** Một số mục trong từ điển teencode*

| **Nhóm**                 | **Ví dụ mục trong từ điển**                                                                                |
|--------------------------|------------------------------------------------------------------------------------------------------------|
| Phủ định                 | ko, k, kh, hk, hok → không                                                                                 |
| Từ thông dụng viết tắt   | đc, dc, đk → được; cx → cũng; trc → trước; ms → mới; r → rồi; vs → với; wa → quá                           |
| Danh từ trong ngành hàng | đt, dt → điện thoại; sp → sản phẩm; nv → nhân viên; tgdd, tgdđ → thế giới di động; ss → samsung; wf → wifi |
| Đại từ, xưng hô          | mk, mik → mình; mn → mọi người; ae → anh em; ng → người                                                    |

Từ điển chạm tới 50,5% bình luận của tập huấn luyện với 8.257 lượt thay; áp dụng nguyên trạng cho tập kiểm định và kiểm thử, tỉ lệ lần lượt là 51,0% và 52,0%. Tác dụng của bước này lên macro F1 chưa được đo, vì PhoBERT đã gặp nhiều cách viết tắt trong dữ liệu tiền huấn luyện. Thành viên phụ trách AI so sánh mô hình có và không có bước thay teencode trên tập kiểm định rồi mới chốt; tập kiểm thử không được dùng cho quyết định này.

**Bước 4 - Tách từ.** Cả GP-1 (TF-IDF và hồi quy logistic) và GP-2 (PhoBERT-base-v2) dùng VnCoreNLP (mục 5.2.5), nên hai giải pháp nhận cùng một đầu vào.

**Bước 5 - Chuyển nhãn.** Chuỗi nhãn gốc của UIT-ViSFD có dạng một danh sách cặp khía cạnh và cực, ví dụ “{BATTERY#Negative};{GENERAL#Positive};{OTHERS};”. Mỗi bình luận được chuyển thành một vectơ mười vị trí theo thứ tự cố định của mười khía cạnh, mỗi vị trí nhận một trong bốn giá trị: 0 không đề cập, 1 tích cực, 2 tiêu cực, 3 trung tính; cộng một giá trị nhị phân cho nhãn Đánh giá khác. Với ví dụ trên, vị trí Pin nhận 2, vị trí Đánh giá chung nhận 1, tám vị trí còn lại nhận 0, và nhãn Đánh giá khác nhận 1. Hàm chuyển đổi kiểm tra ngược: ghép vectơ trở lại thành chuỗi phải ra đúng tập nhãn gốc.

**Bước 6 - Mã hóa và trọng số lớp.** Văn bản được mã hóa thành chuỗi token với max_seq_length = 160 (mục 5.2.8); trọng số lớp chỉ tính trên tập huấn luyện (mục 5.2.7).

**Nhánh hệ thống.** Bình luận được gán vào các dòng máy của Nhóm A theo bộ lọc tên máy ở mục 4.3.3; bình luận còn lại được gán vào sản phẩm Nhóm B theo quy tắc không dùng nhãn cảm xúc. Mỗi đánh giá nạp vào cơ sở dữ liệu giữ trường source_ref gồm tên tập và chỉ số dòng gốc, để truy ngược về UIT-ViSFD. Bảng aspect_priors nhận P_global của mười khía cạnh tính trên tập huấn luyện và C = 8 (mục 5.3.6, 7.3.3), nên khi đo lại các tham số này chỉ cần cập nhật bảng, không phải sửa mã.

**Quy tắc gán vào Nhóm B.** Nhóm B gồm 22 sản phẩm hư cấu của sáu hãng hư cấu, đời máy và mức giá tương ứng giai đoạn 2019-2020 của dữ liệu; tên, giá, tồn kho ban đầu và thông số do nhóm đặt và chỉ dùng để hiển thị. Tập cần gán gồm mọi bình luận của UIT-ViSFD không thuộc Nhóm A, ở cả ba tập huấn luyện, kiểm định và kiểm thử, giữ nguyên cách chia gốc. Văn bản gốc của từng bình luận, sau khi chuyển về chữ thường và chuẩn NFC, được so với ba nhóm mẫu cố định: tên hãng điện thoại có thật (ví dụ samsung, iphone, oppo, redmi), cách viết tắt (ss, ip, ios, kể cả dạng viết liền như ip7, ssa50; trừ các chuẩn kháng nước IP65 - IP68) và mã dòng máy (ví dụ a51, y19, note 10, reno 3, 7 plus). Bình luận khớp một mẫu bất kỳ bị loại khỏi phần gán. Mỗi bình luận còn lại được gán vào một sản phẩm Nhóm B theo trọng số review_weight, bằng một giá trị u trong khoảng \[0, 1) lấy từ hàm băm SHA-256 của chuỗi "261:" ghép với source_ref. Trọng số chia ba bậc: 6 sản phẩm phổ biến (trọng số 25), 8 sản phẩm trung bình (12) và 8 sản phẩm ít (1).

Mỗi lựa chọn trong quy tắc có lý do riêng. Sản phẩm Nhóm B mang tên hư cấu vì bình luận được ghép ngẫu nhiên: nếu dùng tên thật, trang của một dòng máy có thật sẽ hiện tỉ lệ khen chê không phản ánh dòng máy đó. Bình luận nhắc tên hãng hay tên máy có thật bị loại vì sẽ lộ là dữ liệu ghép khi hiện trên trang một sản phẩm hư cấu; các bình luận này vẫn được dùng để huấn luyện và đánh giá mô hình, chỉ không gắn vào sản phẩm nào. Gán riêng từng bình luận bằng hàm băm, thay vì xáo cả tập rồi chia, giữ phân bổ ổn định: khi một bình luận chuyển giữa Nhóm A và Nhóm B sau lần rà tay, các bình luận khác vẫn ở nguyên sản phẩm cũ. Bậc trọng số không đều để một số sản phẩm có khía cạnh dưới ngưỡng n ≥ 8, nhờ vậy giao diện thể hiện được trạng thái chưa đủ dữ liệu. Quy tắc không dùng nhãn cảm xúc, số sao hay đầu ra mô hình, để điểm khía cạnh của sản phẩm Nhóm B không bị định sẵn theo cách gán (mục 4.3.3); vì chỉ đọc văn bản gốc, việc đổi mô hình hay các tham số T, τ không làm thay đổi phân bổ. Hạt giống 261, danh sách mẫu và danh mục Nhóm B được lưu trong mã nạp dữ liệu để tái lập.

Quy tắc này có ba hệ quả cần lưu ý khi đọc số liệu trên giao diện. Thứ nhất, các sản phẩm Nhóm B nhận bình luận rút từ cùng một phân bố, nên điểm khía cạnh của chúng sát mức trung bình chung; thứ tự gợi ý giữa các sản phẩm Nhóm B không mang ý nghĩa so sánh và chỉ phục vụ trình diễn (DR-02 - danh mục sản phẩm, tồn kho và khía cạnh). Cũng vì vậy, hàng rào IQR của phát hiện khía cạnh bất thường (mục 5.3.6) được tính riêng cho từng nhóm dữ liệu. Thứ hai, lượt phân tích theo batch chạy trên cả các bình luận thuộc tập huấn luyện mà mô hình đã học, nên số liệu hiển thị không được dùng làm bằng chứng về chất lượng mô hình; chất lượng mô hình chỉ được đo trên tập kiểm thử. Thứ ba, bình luận nhắc tên máy có thật thường là bình luận so sánh hoặc nói về trải nghiệm với máy cũ, nên tập gán vào Nhóm B có tỉ lệ các dạng câu này thấp hơn: theo bộ từ khóa so sánh "so với", "hơn", "thua", "không bằng", "lên đời", "từng dùng", "máy cũ", 38,7% bình luận bị loại có các từ này, so với 13,8% bình luận được gán.

**Kết quả gán.** Trong 10.824 bình luận ngoài Nhóm A, 2.310 bình luận (21,3%) nhắc tên hãng hoặc tên máy có thật và bị loại; kiểm tay các trường hợp chỉ khớp mẫu viết tắt hoặc mã dòng máy cho thấy các mẫu này đều chỉ đúng tên máy, tên hãng hoặc tên chip có thật. 8.514 bình luận còn lại được gán vào Nhóm B: mỗi sản phẩm phổ biến nhận 790-887 bình luận, mỗi sản phẩm trung bình 372-436, mỗi sản phẩm ít 27-41. Tính theo nhãn gốc, ở bậc phổ biến và trung bình chỉ khía cạnh Lưu trữ có sản phẩm dưới ngưỡng 8 lượt nhắc (10 trên 140 cặp sản phẩm và khía cạnh); ở bậc ít, 32 trên 80 cặp dưới ngưỡng, chủ yếu ở Màn hình, Thiết kế, Lưu trữ và Dịch vụ & Phụ kiện.

5.2.7. Kiểm soát rò rỉ dữ liệu

Rò rỉ dữ liệu xảy ra khi thông tin của tập kiểm định hoặc tập kiểm thử lọt vào quá trình xây dựng mô hình, trực tiếp hoặc gián tiếp. Hệ quả là kết quả đánh giá đẹp hơn thực tế nhưng mô hình kém đi rõ rệt khi triển khai. Đề tài giữ nguyên phân chia gốc của UIT-ViSFD gồm 7.786 mẫu huấn luyện, 1.112 mẫu kiểm định và 2.224 mẫu kiểm thử, và áp dụng các nguyên tắc sau ở từng khâu.

**Tiền xử lý văn bản.** Chuẩn hóa Unicode về dạng NFC, chuẩn hóa vị trí đặt dấu và thay thế teencode theo từ điển cố định đều thực hiện độc lập trên từng câu, không phụ thuộc phân bố thống kê của toàn ngữ liệu. Từ điển teencode được lập chỉ từ tập huấn luyện rồi đóng băng (mục 5.2.6); nhóm không quét trên toàn bộ 11.122 bình luận để rút từ vựng, vì làm vậy sẽ đưa phân bố tần suất từ của tập kiểm định và kiểm thử vào tập huấn luyện. Bộ tách từ và bộ mã hóa của PhoBERT xử lý từng câu độc lập; bộ từ vựng gốc được giữ nguyên, không bổ sung token mới từ dữ liệu.

**Trọng số lớp.** Tần suất nhãn và trọng số lớp chỉ được tính trên tập huấn luyện, theo công thức:

|                                                                                                         |       |
|---------------------------------------------------------------------------------------------------------|-------|
|  | (5.1) |

trong đó N_train là số mẫu của tập huấn luyện, K là số lớp và N_c,train là số mẫu của lớp c trong tập huấn luyện. Ký hiệu K được dùng thay cho C để tránh nhầm với tham số làm mịn ở mục 5.3.6. Kết quả đo trên tập huấn luyện cho một số khía cạnh tiêu biểu:

***Bảng 5.41.** Trọng số lớp đo trên tập huấn luyện (K = 4)*

| **Khía cạnh**  | **Không đề cập** | **Tích cực** | **Tiêu cực** | **Trung tính** |
|----------------|------------------|--------------|--------------|----------------|
| Đánh giá chung | 0,67             | 0,54         | 2,05         | 6,71           |
| Hiệu năng      | 0,53             | 0,86         | 1,30         | 4,98           |
| Pin            | 0,47             | 0,96         | 1,59         | 5,58           |
| Màn hình       | 0,28             | 3,79         | 5,14         | 34,76          |
| Lưu trữ        | 0,25             | 32,99        | 92,69        | 176,95         |

Ở khía cạnh Lưu trữ, trọng số của lớp trung tính lớn gấp khoảng 700 lần lớp không đề cập, vì lớp này chỉ có 11 mẫu huấn luyện. Trọng số cực đoan như vậy có thể làm quá trình huấn luyện mất ổn định. Thành viên phụ trách AI sẽ thử nghiệm chặn trần hoặc lấy căn bậc hai của trọng số, và ghi kết quả vào nhật ký thí nghiệm. Bảng đầy đủ cho cả mười khía cạnh nằm trong tệp kết quả ở Phụ lục G.

**Vai trò của từng tập.** Tập huấn luyện chỉ dùng để cập nhật trọng số mô hình. Tập kiểm định dùng để theo dõi hội tụ và dừng sớm, tinh chỉnh siêu tham số, học tham số nhiệt độ T, chọn ngưỡng cho bài toán nhị phân Đánh giá khác và chọn ngưỡng rà soát thủ công. Tập kiểm thử bị phong tỏa trong toàn bộ quá trình thử nghiệm và chỉ được chạy một lần duy nhất ở bước cuối, sau khi mọi tham số và ngưỡng đã cố định, để macro F1 báo cáo là khách quan.

**Danh mục sản phẩm mô phỏng.** Quy tắc phân bổ bình luận vào sản phẩm không sử dụng nhãn cảm xúc do con người gán. Thống kê theo khía cạnh và xếp hạng trên giao diện được tính từ đầu ra suy luận của mô hình, mô phỏng đúng luồng vận hành khi hệ thống tiếp nhận đánh giá mới.

**Danh sách kiểm tra mã nguồn.** Mọi bước có học tham số thống kê chỉ gọi fit() trên tập huấn luyện, các tập còn lại chỉ gọi transform(). Chỉ bộ nạp dữ liệu huấn luyện bật xáo trộn (shuffle=True); bộ nạp kiểm định và kiểm thử đặt shuffle=False để giữ thứ tự và bảo đảm tái lập. Không gộp toàn bộ dữ liệu để chia lại ngẫu nhiên hay kiểm định chéo gộp, nhằm giữ khả năng đối chiếu với các kết quả đã công bố.

5.2.8. Độ dài chuỗi đầu vào

Độ phức tạp tính toán và bộ nhớ của cơ chế tự chú ý tăng theo bình phương độ dài chuỗi, nên độ dài chuỗi tối đa (max_seq_length) cần đặt vừa đủ: quá ngắn thì cắt mất nội dung, quá dài thì lãng phí bộ nhớ cho phần đệm. Nhóm khảo sát độ dài của toàn bộ 11.122 bình luận, đo bằng số đơn vị cách nhau bởi khoảng trắng:

***Bảng 5.42.** Phân bố độ dài bình luận theo phân tập (P75–P99: phân vị)*

| **Phân tập** | **Số mẫu** | **Nhỏ nhất** | **Lớn nhất** | **Trung bình** | **Trung vị** | **P75** | **P90** | **P95** | **P99** |
|--------------|------------|--------------|--------------|----------------|--------------|---------|---------|---------|---------|
| Huấn luyện   | 7.786      | 3            | 194          | 36,32          | 30           | 43      | 64      | 78      | 109,0   |
| Kiểm định    | 1.112      | 3            | 143          | 35,11          | 29           | 41      | 62      | 75,5    | 106,9   |
| Kiểm thử     | 2.224      | 2            | 205          | 36,25          | 29           | 43      | 64      | 78      | 103,8   |
| Toàn bộ      | 11.122     | 2            | 205          | 36,19          | 30           | 43      | 64      | 78      | 108,0   |

95,59% bình luận có không quá 80 đơn vị, 98,48% không quá 100, và 99,14% không quá 110. Sau bước tách từ bằng VnCoreNLP, độ dài gần như không đổi: tổng số đơn vị sau tách bằng khoảng 0,99 lần tổng số âm tiết ban đầu, vì việc ghép âm tiết thành từ ghép được bù lại phần lớn bởi việc tách dấu câu thành đơn vị riêng; phân vị 99 sau tách từ là 107. Kết quả đo với PyVi trước đây gần như trùng khớp, với hệ số 1,01 và phân vị 99 là 108,8.

Bước cuối, bộ mã hóa BPE của PhoBERT có thể tách một từ hiếm hoặc teencode thành nhiều đơn vị con. Nhóm ước lượng hệ số nở ở mức 1,25 đến 1,35 lần, cộng hai token đặc biệt đầu và cuối câu; hệ số thực tế sẽ được đo trực tiếp khi dựng đường ống huấn luyện. Với hệ số 1,3, phân vị 99 tương ứng khoảng 107 × 1,3 + 2 ≈ 141 token, và bình luận dài nhất, 201 đơn vị sau tách từ, khoảng 201 × 1,3 + 2 ≈ 263 token.

**Quyết định:** max_seq_length = 160, với phương án dự phòng 192 nếu bộ nhớ cho phép. Với hệ số nở từ 1,25 đến 1,35, mốc 160 giữ nguyên vẹn khoảng 99,4% đến 99,6% bình luận mà không cắt cụt, đồng thời tránh lãng phí bộ nhớ so với mốc mặc định 256 hay 512, cho phép huấn luyện ổn định với kích thước lô 32 trên phần cứng thông thường.

5.2.9. Phát hiện bất thường trong dữ liệu

Đề tài dùng phương pháp khoảng tứ phân vị (IQR) theo quy tắc hàng rào của Tukey \[36\] để phát hiện giá trị bất thường. Sắp xếp các giá trị từ nhỏ đến lớn, lấy Q1 là mốc mà 25% giá trị nằm dưới và Q3 là mốc mà 75% giá trị nằm dưới; khoảng tứ phân vị là IQR = Q3 − Q1. Giá trị nằm ngoài khoảng từ Q1 − 1,5 × IQR đến Q3 + 1,5 × IQR được coi là bất thường. Phương pháp này không cần giả định về dạng phân phối của dữ liệu và ít bị ảnh hưởng bởi chính các giá trị bất thường, nên phù hợp với dữ liệu đánh giá vốn lệch mạnh.

Nguyên tắc chung của nhóm: **phát hiện bất thường không đồng nghĩa với loại bỏ**. Mỗi loại bất thường được xem xét nguyên nhân rồi mới quyết định giữ, sửa hay loại.

**Độ dài bình luận.** Với Q1 = 22 và Q3 = 43 đơn vị, IQR = 21 và hàng rào trên là 74,5. Có 660 bình luận, chiếm 5,9%, dài vượt hàng rào; không bình luận nào ngắn bất thường. Nhóm **giữ lại** các bình luận này vì bình luận dài thường mô tả chi tiết nhiều khía cạnh, và mốc độ dài chuỗi 160 token ở mục 5.2.8 đã chứa được gần như toàn bộ chúng.

**Số sao mâu thuẫn với nội dung.** Có 138 bình luận chấm 5 sao nhưng mọi khía cạnh được nhắc tới đều bị chê, và 15 bình luận chấm 1 sao nhưng mọi khía cạnh đều được khen. Đọc thử một mẫu cho thấy một phần trong số này là câu hỏi xin hỗ trợ chứ không phải đánh giá, ví dụ “máy em mua chưa tới 1 tháng mà độ chai pin đã tụt mất 2%… cho e hỏi như thế máy có bị làm sao không ạ” được chấm 5 sao. Nhóm **giữ nguyên nhãn** của các bình luận này. Chúng được dùng ở ba nơi: làm cơ sở thiết kế quy trình hỗ trợ QT-05 (xử lý khiếu nại và phản hồi dịch vụ), làm dữ liệu cho thí nghiệm về lượng thông tin bị che giấu bởi số sao (mục 7.3.2), và làm một nhóm riêng trong phân tích lỗi (mục 7.3.5).

5.3. Thiết kế

5.3.1. Kiến trúc hệ thống

Hệ thống được chia thành hai luồng xử lý tách biệt. Luồng ngoại tuyến phân tích toàn bộ đánh giá theo batch và ghi kết quả vào cơ sở dữ liệu. Luồng trực tuyến phục vụ người dùng, gồm cả mua bán, chỉ truy vấn và cập nhật cơ sở dữ liệu mà không gọi mô hình, ngoại trừ phân tích tức thời và bước hiển thị kết quả cho người vừa viết đánh giá.

Hình 5.7 là sơ đồ thành phần ở mức tổng quát, chưa gắn công nghệ. Dịch vụ ứng dụng gồm chín thành phần theo nhóm chức năng, trong đó hai thành phần giỏ hàng, đơn hàng, tồn kho và thanh toán phục vụ chu trình mua bán. Thành phần suy luận dùng chung cho cả phân tích tức thời và phân tích theo batch, nên một bình luận luôn được xử lý theo cùng một cách dù đi theo luồng nào. Thành phần vận hành phục vụ giao diện quản trị chung của bốn vai trò nhân viên; thành phần rà soát và hỗ trợ khách hàng thuộc Giai đoạn 2, được vẽ nét đứt.

***Hình 5.7.** Sơ đồ thành phần mức tổng quát*

Hình 5.8 gắn các thành phần với công nghệ đã chọn ở mục 5.2. Hệ thống chạy trong ba container khởi động bằng một lệnh Docker Compose (NF-05). Container backend chứa cả FastAPI, mô hình, bộ tách từ VnCoreNLP và tác vụ nền chạy batch. Tác vụ nền nằm trong cùng tiến trình FastAPI và dùng chung mô hình đã nạp với phân tích tức thời, nên mô hình chỉ chiếm bộ nhớ một lần và hai luồng không lệch nhau. Backend chạy một worker; chỉ tiến trình giữ được khóa advisory của PostgreSQL mới đọc lịch và thực thi lượt chạy, nên không bao giờ có hai lượt cùng chạy. Khi khởi động, lượt còn ở trạng thái đang chạy do tiến trình dừng đột ngột được đánh dấu thất bại. Để không làm chậm phân tích tức thời (NF-03), lượt chạy suy luận theo nhóm 16 bình luận và nhả CPU giữa các nhóm; độ trễ của /analyze trong lúc batch chạy cần đo lại khi có mô hình thật. Trọng số mô hình cùng tham số nhiệt độ T và ngưỡng τ nằm ở một volume riêng, nên thay phiên bản mô hình không cần dựng lại ảnh container.

***Hình 5.8.** Sơ đồ thành phần gắn công nghệ*

**Thanh toán giả lập.** PaymentService làm việc qua giao diện PaymentProvider với hai cài đặt là CodProvider và MockOnlineProvider. MockOnlineProvider trả về địa chỉ một trang thanh toán giả lập thuộc chính hệ thống, trình bày như một trang quét mã thanh toán thông thường, với hai nút Xác nhận đã thanh toán và Hủy giao dịch tương ứng hai kết quả thành công và thất bại; kết quả đi về OrderService theo đúng vị trí mà thông báo từ cổng thanh toán thật sẽ đi vào. Nhờ vậy luồng đơn hàng được trình diễn và kiểm thử đủ cả hai nhánh mà không có giao dịch tiền thật, và việc kết nối một cổng thật sau này chỉ cần thêm một cài đặt PaymentProvider, không phải sửa OrderService (Bảng 8.1).

Thiết kế này giúp hệ thống phản hồi nhanh và không yêu cầu phần cứng tăng tốc trên máy chủ ứng dụng. Mô hình được nạp một lần khi khởi động dịch vụ, không nạp lại theo từng yêu cầu.

5.3.2. Thiết kế sitemap

Hình 5.9 là cấu trúc trang theo sáu khu, ứng với các vai trò. Quyền vào từng khu lấy từ ma trận RACI ở Bảng 5.18: vai trò giữ R hoặc A ở quy trình nào thì được vào khu tương ứng. Giai đoạn 1 hiện thực khu mua sắm, khu tài khoản người mua, khu bán hàng, khu quản lý ngành hàng (trừ cảnh báo và kết xuất), trang tra cứu đánh giá của khu chăm sóc khách hàng và khu quản trị hệ thống. Khu mua sắm gồm cả các trang sản phẩm đã lưu, liên hệ và điều khoản sử dụng. Thuộc Giai đoạn 2 gồm trang so sánh, hộp xin đồng ý lưu tiêu chí, trang gửi và xử lý yêu cầu hỗ trợ, hàng đợi sàng lọc, cảnh báo và kết xuất trên bảng điều khiển. Riêng trang so sánh và hàng đợi sàng lọc đã được dựng giao diện sớm; nghiệp vụ đầy đủ của hai trang này vẫn thuộc Giai đoạn 2. Các khu của nhân viên dùng chung một khung giao diện quản trị; thanh điều hướng chỉ hiện các trang của vai trò đang đăng nhập. Thiết kế giao diện của từng trang trình bày ở mục 5.3.8.

***Hình 5.9.** Sơ đồ cấu trúc trang theo vai trò*

5.3.3. Thiết kế lược đồ tuần tự

Sáu lược đồ dưới đây mô tả các luồng chính, dùng đúng tên lớp ở mục 5.3.4. Năm lược đồ đầu thuộc Giai đoạn 1; lược đồ rà soát nhãn thuộc Giai đoạn 2, được đưa vào vì nó quyết định cấu trúc các bảng rà soát nhãn trong cơ sở dữ liệu.

**Gợi ý theo khía cạnh (Hình 5.10).** Luồng này không gọi mô hình: mọi con số đều đọc từ bảng thống kê đã tính theo batch, nên thời gian phản hồi chỉ phụ thuộc truy vấn cơ sở dữ liệu (NF-02 - hiệu năng giao diện lập trình). Thống kê được lấy từ lượt phân tích đã công bố gần nhất.

***Hình 5.10.** Lược đồ tuần tự UC04 - Nhận gợi ý theo khía cạnh ưu tiên*

**Phân tích tức thời (Hình 5.11).** Đây là luồng duy nhất gọi mô hình trong lúc phục vụ người dùng. Kiểm tra độ dài và giới hạn số lượt được đặt trước lời gọi mô hình để yêu cầu không hợp lệ không tốn thời gian suy luận. Giới hạn độ dài 1.000 ký tự được chọn vì bình luận dài nhất của tập huấn luyện có 846 ký tự. Giới hạn số lượt được cấu hình theo địa chỉ IP với khách và theo tài khoản với thành viên; giá trị mặc định đề xuất là 10 lượt mỗi phút và sẽ được hiệu chỉnh theo kết quả kiểm thử tải (mục 7.2).

***Hình 5.11.** Lược đồ tuần tự UC06 - Phân tích tức thời một đoạn văn bản*

**Phân tích theo batch (Hình 5.12).** Lượt chạy do quản trị viên hệ thống khởi động ngay, hoặc tự bắt đầu theo lịch mà quản trị viên đã đặt; vì vậy lược đồ chỉ có một tác nhân. Mỗi lượt chạy tạo một bản ghi analysis_runs riêng; kết quả và thống kê đều gắn với lượt chạy. Lượt chạy theo lịch chỉ gồm các đánh giá mới và dùng mô hình đang hoạt động, nên được công bố ngay. Lượt chạy lại toàn bộ dữ liệu sau khi đổi mô hình dừng ở trạng thái chờ công bố cho tới khi quản trị viên duyệt (UC23 - duyệt công bố kết quả phân tích lại); trong thời gian đó giao diện vẫn đọc lượt đã công bố trước, nên người dùng không bao giờ thấy thống kê đang tính dở.

**Đánh giá mới là đánh giá đang hiển thị chưa có kết quả trong lượt đã công bố hoặc đã thay thế của mô hình đang hoạt động. Kết quả hiệu lực của một đánh giá là kết quả của lượt gần nhất có chứa nó, trong số lượt hiện tại và các lượt đã công bố hoặc đã thay thế của cùng mô hình. Thống kê của mọi lượt được tính trên kết quả hiệu lực của toàn bộ đánh giá đang hiển thị, nên lượt theo lịch dù chỉ phân tích vài đánh giá mới vẫn công bố số liệu đầy đủ; lượt chạy lại toàn bộ chỉ dùng kết quả của chính nó. Theo định nghĩa này, lượt đầu tiên sau khi nạp dữ liệu là một lượt theo lịch gồm mọi đánh giá và được công bố ngay. Tại mỗi thời điểm chỉ có một lượt đang chạy; yêu cầu tạo lượt khác, kể cả lượt chạy lại toàn bộ do điểm duyệt thứ nhất tạo ra, nhận lỗi RUN_IN_PROGRESS, còn lượt theo lịch đến hạn thì chờ. Khi còn lượt chờ công bố, lượt theo lịch bị bỏ qua và ghi nhật ký, còn yêu cầu chạy ngay chỉ gồm đánh giá mới bị từ chối (PUBLISH_PENDING): sau điểm duyệt thứ nhất mô hình mới đã hoạt động, nên một lượt mới sẽ công bố số liệu của mô hình này trước khi điểm duyệt thứ hai được thông qua. Đánh giá gửi trong thời gian đó được lượt theo lịch đầu tiên sau khi lượt chờ công bố được duyệt xử lý.**

***Hình 5.12.** Lược đồ tuần tự - Phân tích theo batch và tổng hợp thống kê*

**Đặt hàng và thanh toán (Hình 5.13).** Kiểm tra tồn kho, trừ tồn, tạo đơn, xóa giỏ và tạo bản ghi thanh toán nằm trong một giao dịch. InventoryService khóa các dòng sản phẩm liên quan bằng SELECT … FOR UPDATE trước khi trừ, nên khi hai người cùng đặt món hàng cuối cùng thì chỉ một đơn thành công, người còn lại nhận lỗi hết hàng (NF-07 - toàn vẹn đơn hàng). Yêu cầu đặt hàng mang tiêu đề Idempotency-Key; gửi lại cùng khóa thì nhận về đơn đã tạo thay vì một đơn mới, tránh trường hợp người mua bấm hai lần hoặc mạng gửi lại. Đơn lưu tên và đơn giá tại thời điểm mua, nên đổi giá sản phẩm sau đó không làm thay đổi đơn cũ.

***Hình 5.13.** Lược đồ tuần tự UC25, UC26 - Đặt hàng và thanh toán*

**Xử lý đơn và viết đánh giá (Hình 5.14).** OrderService chỉ cho phép các bước chuyển có trên lược đồ trạng thái (Hình 5.23); mọi bước chuyển được ghi vào order_status_history. Khi đơn sang đã giao, từng dòng đơn mở quyền viết đánh giá. ReviewService kiểm tra ba điều kiện: dòng đơn thuộc người đang đăng nhập, đơn đã giao, và dòng đó chưa có đánh giá. Kết quả phân tích được trả về ngay để người viết thấy các khía cạnh hệ thống nhận ra; nếu người viết xác nhận hoặc sửa, ReviewService lưu phần này vào review_aspect_feedback, tách khỏi aspect_sentiments, và đánh dấu các khía cạnh bị sửa khác mô hình để rà soát ở Giai đoạn 2; còn thống kê trên trang sản phẩm chỉ cập nhật ở lượt chạy batch kế tiếp, nên mọi con số công khai vẫn đi qua một đường duy nhất là lượt phân tích đã công bố.

***Hình 5.14.** Lược đồ tuần tự UC28, UC10 - Xử lý đơn đến khi đã giao và viết đánh giá*

**Rà soát nhãn có độ tin cậy thấp (Hình 5.15).** Hàng đợi lấy các nhãn có below_tau bằng đúng và các nhãn người viết đã sửa khác mô hình. Mỗi thao tác xác nhận hoặc sửa được ghi vào nhật ký, và nhãn đã sửa trở thành dữ liệu bổ sung cho lần tinh chỉnh tiếp theo (QT-04 - kiểm soát chất lượng phân tích và cập nhật mô hình).

***Hình 5.15.** Lược đồ tuần tự UC17 - Rà soát nhãn có độ tin cậy thấp (Giai đoạn 2)*

5.3.4. Thiết kế lược đồ lớp

Backend được tổ chức theo ba tầng. Tầng giao tiếp gồm các router của FastAPI, chỉ kiểm tra tham số và chuyển yêu cầu xuống. Tầng dịch vụ chứa toàn bộ quy tắc nghiệp vụ. Tầng truy cập dữ liệu gồm các repository, mỗi repository làm việc với một nhóm bảng. Hình 5.16 là các lớp phục vụ yêu cầu trực tuyến; Hình 5.17 là thành phần suy luận và đường ống ngoại tuyến; Hình 5.18 là các lớp của chu trình mua bán. Các lớp của khu quản trị được đặt vào hình có cùng luồng: DashboardService và AccountAdminService ở Hình 5.16; ModelAdminService ở Hình 5.17, là lớp duy nhất đổi trạng thái của phiên bản mô hình và của lượt chạy qua hai điểm duyệt; ModelMonitor, cũng ở Hình 5.17, tính chỉ số theo dõi mô hình ở cuối mỗi lượt batch (mục 5.3.6); CatalogAdminService ở Hình 5.18, còn số tồn chỉ do InventoryService đổi, kể cả khi điều chỉnh tay. Các lớp chỉ có tên, viền xám nhạt là lớp đã có ở hình khác; các lớp nền xám thuộc Giai đoạn 2 (ReviewQueueService, FeedbackTargetClassifier, SupportTicketService).

***Hình 5.16.** Lược đồ lớp - luồng xử lý yêu cầu trực tuyến*

***Hình 5.17.** Lược đồ lớp - thành phần suy luận và đường ống ngoại tuyến*

***Hình 5.18.** Lược đồ lớp - luồng mua hàng, thanh toán và xử lý đơn*

Ba quyết định thiết kế đáng chú ý. Thứ nhất, công thức làm mịn, ngưỡng hiển thị và quy tắc IQR chỉ nằm trong ScoringService; cả RecommendationService lẫn BatchRunner đều gọi lớp này, nên giao diện và thống kê luôn dùng cùng một công thức. Thứ hai, AcsaPredictor sở hữu Preprocessor, và Preprocessor sở hữu bộ tách từ cùng từ điển teencode; mọi văn bản vào mô hình bắt buộc đi qua cùng một chuỗi tiền xử lý đã dùng khi huấn luyện. Thứ ba, chỉ OrderService được đổi trạng thái đơn và chỉ InventoryService được đổi tồn kho; router của người mua, router của nhân viên và trang thanh toán giả lập đều đi qua OrderService, nên quy tắc chuyển trạng thái chỉ nằm ở một chỗ.

5.3.5. Thiết kế cơ sở dữ liệu

Thiết kế cơ sở dữ liệu đi qua hai mức. Mức khái niệm xác định các thực thể và mối liên kết giữa chúng, độc lập với hệ quản trị. Mức luận lý ánh xạ thực thể thành bảng của PostgreSQL với kiểu dữ liệu, khóa và ràng buộc. Cả hai mức dùng ký hiệu chân quạ (crow's foot, còn gọi là ký hiệu Information Engineering), là ký hiệu phổ biến trong các công cụ thiết kế cơ sở dữ liệu hiện nay. Mỗi đầu đường nối có hai dấu: dấu gần thực thể chỉ số lượng tối đa, dấu xa hơn chỉ số lượng tối thiểu.

***Bảng 5.43.** Ký hiệu dùng trong lược đồ cơ sở dữ liệu*

| **Ký hiệu ở đầu đường nối**                      | **Ý nghĩa**                                                                                                                                                                    |
|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hai vạch đứng                                    | Đúng một                                                                                                                                                                       |
| Vòng tròn và một vạch đứng                       | Không hoặc một                                                                                                                                                                 |
| Vòng tròn và chân quạ                            | Không hoặc nhiều                                                                                                                                                               |
| Vạch đứng và chân quạ                            | Một hoặc nhiều                                                                                                                                                                 |
| PK, FK, UK                                       | Khóa chính, khóa ngoại, cột duy nhất                                                                                                                                           |
| Kiểu dữ liệu in nghiêng, kèm chữ null            | Cột cho phép giá trị rỗng; các cột còn lại là NOT NULL                                                                                                                         |
| Tiêu đề bảng màu xám; dòng nền xám nhạt, chữ xám | Bảng của chức năng chưa hiện thực (support_tickets, label_reviews, user_preference_aspects); cột của chức năng chưa hiện thực (moderation_status, feedback_target của reviews) |
| Bảng viền nét đứt                                | Bảng đã trình bày ở lược đồ khác, chỉ hiện các cột được tham chiếu                                                                                                             |

**Mức khái niệm.** Hình 5.19 gồm 23 thực thể, chia bốn vùng: tài khoản, danh mục và đánh giá, mua bán, phân tích. Hai mối liên kết quyết định cấu trúc của toàn bộ lược đồ. Thứ nhất, kết quả phân tích không gắn thẳng vào đánh giá mà gắn qua lượt chạy batch; nhờ vậy hệ thống giữ được kết quả của nhiều phiên bản mô hình, đủ để sinh báo cáo khác biệt giữa hai lượt chạy (S5 - chạy lại phân tích theo batch) và quay lại kết quả cũ khi lượt mới không được duyệt. Thứ hai, dòng đơn hàng liên kết với không hoặc một đánh giá: đây là quy tắc chỉ người đã nhận hàng mới viết được đánh giá, thể hiện ở mức dữ liệu. Đánh giá nạp từ UIT-ViSFD không có dòng đơn nên đầu phía đánh giá là “không hoặc một”.

***Hình 5.19.** Lược đồ thực thể - mối liên kết mức khái niệm*

**Mức luận lý.** Hình 5.20, Hình 5.22 và Hình 5.21 là 25 bảng trên PostgreSQL, tách ba phần để dễ đọc; đường nối đi từ bảng cha tới đúng cột khóa ngoại của bảng con. Mỗi nhóm bảng hiện thực một yêu cầu dữ liệu ở Bảng 4.8. Lược đồ đạt dạng chuẩn ba: mỗi cột không khóa phụ thuộc vào toàn bộ khóa chính và chỉ vào khóa chính. Các quyết định thiết kế chính:

- **Khía cạnh là bảng tra cứu aspects**, không phải kiểu liệt kê. Tên tiếng Việt và thứ tự hiển thị của mười khía cạnh nằm trong dữ liệu; bảy bảng tham chiếu tới khía cạnh đều dùng khóa ngoại tới cùng một bảng.

- **Giỏ hàng là bảng cart_items với khóa chính (user_id, product_id).** Mỗi người mua có đúng một giỏ, nên không cần bảng giỏ riêng chỉ chứa mã người dùng.

- **Trạng thái thanh toán chỉ lưu ở payments.** Đơn hàng lưu phương thức thanh toán đã chọn; việc đơn đã thanh toán hay chưa được suy ra từ bản ghi thanh toán, nên không có hai nguồn dữ liệu có thể lệch nhau.

- **Đánh giá không lưu mã người viết.** Người viết suy ra được qua dòng đơn và đơn hàng. Khóa ngoại phức hợp (order_item_id, product_id) tới order_items bảo đảm đánh giá luôn gắn đúng sản phẩm của dòng đơn đã mua.

- **Tiêu chí ưu tiên lưu mỗi khía cạnh một dòng** trong user_preference_aspects, thay vì một cột kiểu mảng; thời điểm người mua đồng ý lưu ở users.

- **Phần người viết sửa nằm ở bảng riêng review_aspect_feedback.** Nhãn của mô hình trong aspect_sentiments giữ nguyên; mỗi dòng lưu cực người viết chọn cùng cực và độ tin cậy của mô hình lúc hiển thị. Cực rỗng nghĩa là người viết bỏ khía cạnh đó; cực của mô hình rỗng nghĩa là khía cạnh do người viết thêm.

- **Tồn kho có sổ biến động.** products.stock là số hiện tại; mỗi lần thay đổi ghi một dòng inventory_movements với số lượng có dấu và lý do, nên số tồn luôn đối chiếu được với lịch sử (UC15 - quản lý danh mục và tồn kho).

- **Nhật ký thao tác chỉ thêm dòng, hiện thực bằng trigger.** Cách thu hồi quyền UPDATE, DELETE của tài khoản ứng dụng cũng đạt mục đích nhưng phụ thuộc cấu hình triển khai; trigger nằm ngay trong schema.sql nên được kiểm chứng cùng các ràng buộc khác.

- **Lịch chạy batch là bảng một dòng batch_schedule.** Quản trị viên bật hoặc tắt lịch, chọn chu kỳ theo ngày và giờ chạy (UC21); hệ thống tự tính lần chạy kế tiếp và ghi người đặt lịch vào cột triggered_by của lượt theo lịch. Khóa chính kèm CHECK id = 1 bảo đảm chỉ có một lịch; chu kỳ theo ngày thay cho biểu thức cron vì màn hình chỉ cần hai ô chọn.

- **Tham số làm mịn lưu cả tỉ lệ khen và tỉ lệ chê.** Điểm chê đã làm mịn dùng tỉ lệ chê trung bình P_global_neg (mục 5.3.6), không suy ra được từ 1 − P_global vì còn nhãn trung tính; CHECK bảo đảm tổng hai tỉ lệ không vượt 1.

- **Mã sản phẩm, mô tả và ảnh nằm trên bảng products.** Cột sku là mã do quản lý ngành hàng nhập (UC15), duy nhất trên toàn danh mục; image_url là ảnh đại diện trên thẻ sản phẩm, images là danh sách ảnh của trang chi tiết, lưu dạng mảng JSON.

- **Chỉ số của phiên bản mô hình nằm ở cột metrics.** Hai chỉ số dùng để so sánh ở điểm duyệt thứ nhất (f1_aspect, f1_sentiment) giữ thành cột riêng; F1 từng khía cạnh, ECE và kết quả bootstrap (UC20, UC22) lưu trong metrics dạng JSON vì danh sách chỉ số có thể đổi theo thí nghiệm. Cột created_at cho biết số ngày kể từ lần huấn luyện trước.

- **Khóa chính phức hợp cho bảng liên kết.** aspect_sentiments dùng khóa (result_id, aspect_code), nên mỗi kết quả có tối đa một nhãn cho mỗi khía cạnh mà không cần thêm ràng buộc duy nhất; product_aspect_summary dùng khóa (run_id, product_id, aspect_code).

Ba chỗ lặp dữ liệu được giữ có chủ đích. Tên và đơn giá trong order_items là bản chụp tại thời điểm mua, để đổi giá sản phẩm sau đó không làm thay đổi đơn cũ. Tạm tính và tổng tiền trong orders là bản chụp cùng lúc, có ràng buộc CHECK tổng tiền bằng tạm tính cộng phí giao. product_aspect_summary lưu số liệu tổng hợp của từng lượt chạy, để trang sản phẩm và chức năng gợi ý không phải đếm lại trên toàn bộ nhãn ở mỗi yêu cầu (NF-02 - hiệu năng giao diện lập trình), đồng thời giữ được số liệu của lượt cũ để so sánh.

***Hình 5.20.** Lược đồ cơ sở dữ liệu luận lý - tài khoản, danh mục và đánh giá*

***Hình 5.21.** Lược đồ cơ sở dữ liệu luận lý - giỏ hàng, đơn hàng và thanh toán*

***Hình 5.22.** Lược đồ cơ sở dữ liệu luận lý - phân tích và thống kê*

Hình 5.23 là lược đồ trạng thái của đơn hàng. Đơn thanh toán khi nhận hàng bắt đầu ở chờ xác nhận; đơn thanh toán trực tuyến giả lập bắt đầu ở chờ thanh toán. Mọi nhánh đi vào trạng thái đã hủy đều hoàn tồn kho; chỉ trạng thái đã giao mở quyền viết đánh giá. Trạng thái đơn lưu ở orders.status, trạng thái thanh toán lưu ở payments.status, vì một đơn thanh toán khi nhận hàng có thể đang giao mà chưa thu tiền, và một đơn đã thanh toán trực tuyến có thể bị hủy, chờ hoàn tiền rồi được nhân viên đánh dấu đã hoàn tiền.

***Hình 5.23.** Lược đồ trạng thái của đơn hàng*

Hình 5.24 là lược đồ trạng thái của phiên bản mô hình và lượt chạy batch, hai đối tượng mà hai điểm duyệt của QT-04 làm đổi trạng thái. Điểm duyệt thứ nhất (UC22) đưa phiên bản ứng viên thành đang hoạt động và tạo một lượt chạy lại toàn bộ; lượt này dừng ở chờ công bố cho tới điểm duyệt thứ hai (UC23). Lượt theo lịch đi thẳng từ đang chạy sang đã công bố. Trạng thái failed giúp một lượt lỗi giữa chừng không treo ở running. Mỗi trạng thái là một giá trị của kiểu liệt kê model_status hoặc run_status ở Bảng 5.44.

***Hình 5.24.** Lược đồ trạng thái của phiên bản mô hình và lượt chạy batch*

Hình 5.25 là lược đồ trạng thái của đánh giá do người mua viết. Trạng thái kiểm duyệt (moderation_status) tách khỏi việc đánh giá đã được tính vào thống kê hay chưa: một đánh giá đang hiển thị chỉ được đếm vào thống kê sau khi lượt batch chứa nó được công bố. Hai trạng thái bị giữ và bị từ chối thuộc Giai đoạn 2; ở Giai đoạn 1 mọi đánh giá mới vào thẳng trạng thái đang hiển thị.

***Hình 5.25.** Lược đồ trạng thái của đánh giá do người mua viết*

***Bảng 5.44.** Các kiểu liệt kê trong cơ sở dữ liệu*

| **Kiểu liệt kê**    | **Giá trị**                                                                                                                          |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| user_role           | buyer, sales_staff, category_manager, cs_agent, admin                                                                                |
| review_source       | visfd (nạp từ UIT-ViSFD), user (người mua viết sau khi nhận hàng)                                                                    |
| product_status      | active, discontinued                                                                                                                 |
| order_status        | pending_payment, pending_confirmation, confirmed, shipping, delivered, cancelled                                                     |
| payment_method      | cod, mock_online                                                                                                                     |
| payment_status      | pending, succeeded, failed, refund_pending (đã thu tiền nhưng đơn bị hủy, chờ hoàn), refunded (nhân viên đã đánh dấu hoàn tiền xong) |
| polarity            | positive, negative, neutral                                                                                                          |
| model_status        | candidate, active, retired                                                                                                           |
| run_status          | running, pending_publish, published, superseded (lượt từng công bố, đã có lượt mới thay), rejected, failed                           |
| anomaly_flag        | none, high_negative (chê bất thường), low_negative (tốt bất thường)                                                                  |
| ticket_status       | open (mới tiếp nhận), in_progress, answered, closed                                                                                  |
| label_review_status | pending, confirmed, corrected                                                                                                        |
| label_review_source | below_tau (dưới ngưỡng), author_correction (người viết sửa khác mô hình)                                                             |
| moderation_status   | visible, held (bị giữ chờ duyệt), rejected                                                                                           |
| feedback_target     | product, seller, shipping, platform, irrelevant                                                                                      |
| stock_reason        | order, order_cancel, restock, stocktake, damage                                                                                      |
| monitor_metric      | author_correction_rate, label_review_correction_rate, below_tau_rate, prediction_psi, oov_rate, mean_length, latency_p95_ms          |

***Bảng 5.45.** Ràng buộc và chỉ mục chính*

| **Bảng**               | **Ràng buộc và chỉ mục chính**                                                                                                                                                                                                                 | **Lý do**                                                                                                                           |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| products               | CHECK price \> 0, stock ≥ 0; UNIQUE sku; CHECK images là mảng JSON; chỉ mục (brand_id, price); chỉ mục GIN trên specs                                                                                                                          | Lọc theo hãng và khoảng giá (UC01); tìm theo thông số; chốt chặn cuối chống bán vượt tồn kho (NF-07)                                |
| reviews                | UNIQUE order_item_id; khóa ngoại phức hợp (order_item_id, product_id); CHECK nguồn dữ liệu: đánh giá nạp có source_ref và không có dòng đơn, đánh giá của người mua có dòng đơn; CHECK star từ 1 đến 5                                         | Mỗi dòng đơn được đánh giá một lần, đúng sản phẩm đã mua (C6)                                                                       |
| cart_items             | Khóa chính (user_id, product_id); CHECK quantity \> 0                                                                                                                                                                                          | Mỗi sản phẩm một dòng trong giỏ của mỗi người mua                                                                                   |
| orders                 | UNIQUE code; UNIQUE (user_id, idempotency_key); UNIQUE (id, user_id); CHECK tổng tiền bằng tạm tính cộng phí giao; CHECK đơn hủy phải có lý do; CHECK chỉ đơn trực tuyến giả lập mới ở trạng thái chờ thanh toán; chỉ mục (status, created_at) | Chống tạo đơn trùng khi gửi lặp (NF-07); danh sách đơn theo trạng thái (UC28); làm đích cho khóa ngoại phức hợp của support_tickets |
| order_items            | UNIQUE (order_id, product_id); UNIQUE (id, product_id); CHECK quantity \> 0, unit_price \> 0                                                                                                                                                   | Mỗi sản phẩm một dòng trong đơn; làm đích cho khóa ngoại phức hợp của reviews                                                       |
| payments               | Chỉ mục duy nhất một phần trên order_id với status thuộc (succeeded, refund_pending, refunded); CHECK thanh toán đã hoàn tiền phải có refunded_at và refunded_by                                                                               | Mỗi đơn có tối đa một lần thanh toán thành công (NF-07); việc hoàn tiền truy được người thực hiện (UC28)                            |
| order_status_history   | CHECK trạng thái trước khác trạng thái sau; chỉ mục (order_id, created_at)                                                                                                                                                                     | Lịch sử đơn (UC27, UC28); truy vết khi có khiếu nại (QT-05)                                                                         |
| model_versions         | Hai chỉ mục duy nhất một phần trên status, khi status = active và khi status = candidate; CHECK T \> 0, τ từ 0 đến 1; CHECK metrics là đối tượng JSON                                                                                          | Tại mỗi thời điểm có đúng một mô hình đang hoạt động và tối đa một ứng viên (QT-04, UC20)                                           |
| analysis_runs          | Chỉ mục duy nhất một phần trên status khi status = published; CHECK lượt theo lịch (full_rerun = false) không đi qua chờ duyệt hay bị từ chối; CHECK lượt đã kết thúc phải có finished_at                                                      | Giao diện luôn đọc đúng một lượt đã công bố; lượt theo lịch công bố ngay, lượt chạy lại toàn bộ qua hai điểm duyệt (QT-04)          |
| batch_schedule         | Khóa chính id kèm CHECK id = 1; CHECK interval_days \> 0; CHECK lịch đang bật phải có next_run_at; khóa ngoại set_by tới users                                                                                                                 | Chỉ có một lịch chạy batch; lượt theo lịch truy được người đặt lịch (UC21)                                                          |
| analysis_results       | UNIQUE (run_id, review_id)                                                                                                                                                                                                                     | Mỗi đánh giá được phân tích đúng một lần trong một lượt                                                                             |
| aspect_sentiments      | Khóa chính (result_id, aspect_code); CHECK confidence từ 0 đến 1; chỉ mục (aspect_code, polarity)                                                                                                                                              | Mỗi khía cạnh có một nhãn; lọc theo khía cạnh và cực (UC03, B2)                                                                     |
| product_aspect_summary | Khóa chính (run_id, product_id, aspect_code); CHECK n_total bằng tổng ba cực; chỉ mục (run_id, aspect_code, smoothed_score)                                                                                                                    | Đọc thống kê của lượt đã công bố (UC02); xếp hạng theo khía cạnh (UC04)                                                             |
| aspect_priors          | Khóa chính aspect_code; CHECK p_global và p_global_neg từ 0 đến 1, tổng hai tỉ lệ không vượt 1, c_value \> 0                                                                                                                                   | Tham số làm mịn được cập nhật bằng dữ liệu, không sửa mã                                                                            |
| review_aspect_feedback | Khóa chính (review_id, aspect_code); polarity cho phép rỗng, nghĩa là người viết bỏ khía cạnh đó; lưu kèm cực và độ tin cậy của mô hình lúc hiển thị                                                                                           | Phần người viết sửa tách khỏi nhãn của mô hình; mỗi đánh giá chỉ gửi một lần (UC10)                                                 |
| label_reviews          | Khóa chính (result_id, aspect_code); khóa ngoại tới analysis_results và aspects, không tới aspect_sentiments, vì người viết có thể thêm khía cạnh mô hình bỏ sót; khóa ngoại tới người rà soát                                                 | Mỗi nhãn chỉ rà soát một lần (UC17)                                                                                                 |
| support_tickets        | UNIQUE code; order_id cho phép rỗng; khóa ngoại phức hợp bảo đảm đơn thuộc người gửi                                                                                                                                                           | Mã yêu cầu dùng để theo dõi; truy vết tới đơn (UC11, UC18)                                                                          |
| inventory_movements    | CHECK quantity khác 0; CHECK dòng do đặt hoặc hủy đơn phải gắn mã đơn, dòng điều chỉnh tay phải có người thực hiện; chỉ mục (product_id, created_at)                                                                                           | Mọi thay đổi tồn kho có lý do và người thực hiện (UC15)                                                                             |
| audit_logs             | Trigger chặn UPDATE, DELETE và TRUNCATE nên chỉ thêm được dòng mới, kể cả khi lệnh đến từ tài khoản ứng dụng                                                                                                                                   | Ghi vết duyệt mô hình, duyệt công bố, khóa tài khoản (QT-04, UC19)                                                                  |
| run_metrics            | Khóa chính (run_id, metric_code); CHECK giá trị không âm, các tỉ lệ nằm trong khoảng 0 đến 1; CHECK cờ vượt ngưỡng phải đi kèm ngưỡng                                                                                                          | Mỗi lượt có một giá trị cho mỗi chỉ số; ngưỡng đã dùng được lưu cùng dòng                                                           |

**Kiểm chứng lược đồ.** Lược đồ được viết thành tệp schema.sql và tạo thử trên PostgreSQL 16. Nhóm nạp một bộ dữ liệu mẫu rồi thử 38 thao tác vi phạm quy tắc nghiệp vụ, gồm 21 thao tác của khu quản trị và hỗ trợ như sửa nhật ký thao tác, điều chỉnh tồn kho không có người thực hiện, gửi yêu cầu hỗ trợ cho đơn của người khác; cả 38 đều bị cơ sở dữ liệu từ chối. Mã nguồn và kết quả ở Phụ lục G.

***Bảng 5.46.** Các thao tác vi phạm dùng để kiểm chứng lược đồ*

| **Thao tác vi phạm**                                                                                        | **Ràng buộc từ chối**                                               |
|-------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| Trừ tồn kho xuống dưới 0                                                                                    | CHECK stock ≥ 0                                                     |
| Gửi lặp yêu cầu đặt hàng với cùng khóa chống trùng                                                          | UNIQUE (user_id, idempotency_key)                                   |
| Tạo đơn có tổng tiền khác tạm tính cộng phí giao                                                            | CHECK trên orders                                                   |
| Đơn COD ở trạng thái chờ thanh toán; hủy đơn không có lý do                                                 | CHECK trên orders                                                   |
| Ghi nhận thanh toán thành công lần thứ hai cho một đơn                                                      | Chỉ mục duy nhất một phần trên payments                             |
| Viết đánh giá lần hai cho cùng một dòng đơn                                                                 | UNIQUE order_item_id                                                |
| Viết đánh giá gắn sai sản phẩm của dòng đơn                                                                 | Khóa ngoại phức hợp (order_item_id, product_id)                     |
| Đánh giá của người dùng không gắn dòng đơn; số sao bằng 6                                                   | CHECK trên reviews                                                  |
| Hai mô hình cùng hoạt động; hai lượt chạy cùng được công bố                                                 | Chỉ mục duy nhất một phần                                           |
| Giỏ hàng có số lượng 0; n_total khác tổng ba cực; độ tin cậy lớn hơn 1                                      | CHECK trên cart_items, product_aspect_summary, aspect_sentiments    |
| Sửa, xóa từng dòng hoặc xóa sạch nhật ký thao tác                                                           | Trigger trên audit_logs                                             |
| Biến động tồn kho bằng 0; điều chỉnh tay không có người thực hiện; trừ tồn do đặt hàng mà không gắn đơn     | CHECK trên inventory_movements                                      |
| Người viết gửi phần sửa cho cùng một khía cạnh lần hai                                                      | Khóa chính (review_id, aspect_code)                                 |
| Bỏ một khía cạnh mà mô hình không nhận ra                                                                   | CHECK trên review_aspect_feedback                                   |
| Gửi yêu cầu hỗ trợ nêu đơn của người khác; đóng yêu cầu khi chưa phản hồi                                   | Khóa ngoại phức hợp (order_id, user_id); CHECK trên support_tickets |
| Lượt chạy theo lịch đi qua bước chờ duyệt; rà soát nhãn đã xác nhận mà không ghi thời điểm                  | CHECK trên analysis_runs, label_reviews                             |
| Ghi tỉ lệ theo dõi lớn hơn 1; bật cờ vượt ngưỡng mà không lưu ngưỡng                                        | CHECK trên run_metrics                                              |
| Thêm dòng lịch thứ hai; đặt chu kỳ 0 ngày; bật lịch khi chưa có lần chạy kế tiếp                            | CHECK trên batch_schedule                                           |
| Tỉ lệ khen cộng tỉ lệ chê của một khía cạnh lớn hơn 1                                                       | CHECK trên aspect_priors                                            |
| Thêm sản phẩm trùng mã; lưu danh sách ảnh không phải mảng                                                   | UNIQUE sku; CHECK trên products                                     |
| Tạo ứng viên thứ hai khi đã có một ứng viên                                                                 | Chỉ mục duy nhất một phần trên model_versions                       |
| Đánh dấu đã hoàn tiền mà không ghi người thực hiện; ghi nhận thanh toán thành công mới cho đơn đã hoàn tiền | CHECK và chỉ mục duy nhất một phần trên payments                    |

Kết quả của văn bản phân tích tức thời (UC06) không được lưu vào bảng nào, đúng hậu điều kiện của use case. Mật khẩu chỉ được lưu dưới dạng băm trong password_hash. Bảng auth_sessions cho phép hủy phiên khi đăng xuất mà vẫn dùng token có thời hạn. Không bảng nào lưu số thẻ hay thông tin thanh toán của người mua; bảng payments chỉ lưu số tiền, trạng thái và mã tham chiếu của trang giả lập. Việc chống bán vượt tồn kho khi hai đơn đặt cùng lúc do giao dịch có khóa dòng ở mục 5.3.3 đảm nhận; CHECK stock ≥ 0 là chốt chặn cuối nếu ứng dụng có lỗi.

5.3.6. Thiết kế mô hình trí tuệ nhân tạo

**Kiến trúc đầu ra.** Câu đánh giá sau tiền xử lý được đưa qua encoder, lấy vector ngữ cảnh 768 chiều tại token đại diện. Một tầng phân loại tuyến tính giải quyết đồng thời mười bài toán phân loại bốn lớp, mỗi bài toán ứng với một khía cạnh, - gồm không đề cập, tích cực, tiêu cực, trung tính - trong một lượt suy luận duy nhất, cộng với một bài toán phân loại nhị phân riêng cho nhãn Đánh giá khác. Backend ánh xạ mã nhãn sang cấu trúc JSON trả về cho giao diện.

**Công thức tính điểm khía cạnh.** Điểm của một khía cạnh về bản chất là tỉ lệ khen: số lượt khen chia cho số lượt nhắc tới khía cạnh đó. Công thức này chỉ dùng được khi sản phẩm đã có đánh giá, trong khi hệ thống gặp hai tình huống không có: sản phẩm mới nhập về chưa ai đánh giá, và sản phẩm đã bán lâu nhưng một khía cạnh chưa ai nhắc tới. Khía cạnh Lưu trữ chỉ xuất hiện trong 1,2% bình luận nên rơi vào tình huống thứ hai thường xuyên. Đây là bài toán khởi đầu lạnh.

Dùng tỉ lệ thô trong hai tình huống đó sinh ba lỗi. Mẫu số bằng không khiến chương trình báo lỗi chia cho không. Một lượt khen duy nhất cho tỉ lệ 100% và xếp trên sản phẩm có 95 lượt khen trên 100 lượt đánh giá. Giao diện hiển thị ô trống khiến người mua hiểu nhầm là sản phẩm bị chê.

**Cách xử lý: làm mịn theo hướng Bayes.** Nhóm áp dụng công thức sau, còn gọi là ước lượng M:

|                                                                                                        |       |
|--------------------------------------------------------------------------------------------------------|-------|
|  | (5.2) |

- N_pos: số lượt đánh giá tích cực ở khía cạnh a của sản phẩm.

- N_total: tổng số lượt đánh giá có nhắc tới khía cạnh a của sản phẩm.

- P_global: tỉ lệ khen trung bình của khía cạnh a, tính trên tập huấn luyện. Với khía cạnh Pin, P_global = 56,2%.

- C: số lượt đánh giá giả định, xác định bằng thực nghiệm ở mục 7.3.3. Kết quả: C = 8.

Cách hiểu đơn giản: trước khi đọc đánh giá thật, hệ thống coi như sản phẩm đã có sẵn C lượt đánh giá giả định mang đúng tỉ lệ khen trung bình của khía cạnh đó, rồi mới cộng các đánh giá thật vào. Bảng sau minh họa với khía cạnh Pin.

***Bảng 5.47.** Tác dụng của công thức làm mịn trên khía cạnh Pin*

| **Số liệu thật**    | **Tỉ lệ thô**      | **Điểm sau khi làm mịn (C = 8)** |
|---------------------|--------------------|----------------------------------|
| chưa có lượt nào    | lỗi chia cho không | 56,2%                            |
| 1 khen / 1 lượt     | 100,0%             | 61,1%                            |
| 19 khen / 20 lượt   | 95,0%              | 83,9%                            |
| 95 khen / 100 lượt  | 95,0%              | 92,1%                            |
| 282 khen / 500 lượt | 56,4%              | 56,4%                            |

Khi chưa có đánh giá, điểm nhận giá trị trung bình thay vì báo lỗi hay để trống. Khi có ít đánh giá, phần giả định còn nặng nên kéo điểm về trung bình; nhờ đó sản phẩm có một lượt khen (61,1%) không còn xếp trên sản phẩm có chín mươi lăm lượt khen (92,1%). Khi số đánh giá thật tăng lên, phần giả định loãng dần và điểm hội tụ về tỉ lệ thật, như dòng cuối của bảng.

**Ngưỡng hiển thị.** Công thức luôn trả về một con số, nhưng không phải con số nào cũng đáng tin. Hệ thống chỉ hiển thị tỉ lệ phần trăm khi khía cạnh có từ C = 8 lượt nhắc trở lên, tức khi dữ liệu thật đã nặng ít nhất bằng phần giả định. Dưới ngưỡng này, giao diện hiển thị trạng thái “chưa đủ dữ liệu thống kê” kèm số lượt thực tế, và câu giải thích cho gợi ý chuyển sang nêu rõ tình trạng dữ liệu thay vì nêu thống kê.

**Cân bằng khám phá và khai thác.** Nếu danh sách gợi ý chỉ xếp theo điểm, sản phẩm mới sẽ luôn ở mức trung bình, ít được tiếp cận, nên càng lâu không thu được đánh giá. Hệ thống dành một tỉ lệ vị trí hiển thị cho các sản phẩm chưa đủ dữ liệu nhằm phá vòng lặp này: mỗi vị trí thứ năm trong danh sách (vị trí 5, 10, 15...), tức 20%, dành cho sản phẩm có ít nhất một khía cạnh đã chọn dưới 8 lượt nhắc; các sản phẩm này cũng được xếp theo điểm tổng hợp. Khi hết sản phẩm thuộc một loại, vị trí còn lại được lấp bằng loại kia. Tỉ lệ 1/5 là giá trị cấu hình khởi điểm, chưa có số đo làm căn cứ, và cần điều chỉnh khi có dữ liệu về tương tác của người mua. Hai sản phẩm bằng điểm tổng hợp sau khi làm tròn về thang 0–100 được xếp theo số lượt nhắc, sản phẩm nhiều lượt hơn đứng trước. Câu giải thích của tối đa ba sản phẩm đầu, không quá nửa danh sách, mở đầu bằng “Được xếp cao vì”; các sản phẩm sau mở đầu bằng “Xếp hạng như vậy vì”, để câu chữ không khen một sản phẩm xếp cuối.

**Điểm chê.** Ma trận điểm chê trên bảng điều khiển (MH-15 - tổng quan phản hồi) và phát hiện bất thường dùng cùng cách làm mịn, với số lượt chê N_neg và tỉ lệ chê trung bình P_global_neg của khía cạnh trên tập huấn luyện: điểm chê = (N_neg + C · P_global_neg) / (N_total + C). P_global_neg không bằng 1 - P_global vì còn nhãn trung tính; với Hiệu năng, P_global_neg = 36,1%, nên dòng máy chưa có lượt nhắc nào nhận đúng điểm chê này (Bảng 5.48).

**Phát hiện khía cạnh bất thường.** Quản lý ngành hàng cần biết sản phẩm nào bị chê ở một khía cạnh nhiều bất thường so với các sản phẩm khác (QT-03 - quản lý danh mục hàng hóa). Hệ thống dùng phương pháp IQR (mục 5.2.9) với quy tắc hai tầng. Tầng thứ nhất: chỉ xét sản phẩm có từ C = 8 lượt nhắc tới khía cạnh đó trở lên, trùng với ngưỡng hiển thị. Tầng thứ hai: tính hàng rào IQR trên **điểm chê đã làm mịn** của các sản phẩm đủ điều kiện; sản phẩm vượt hàng rào trên được gắn cờ chê bất thường để quản lý ngành hàng xem xét, sản phẩm dưới hàng rào dưới được ghi nhận là điểm mạnh nổi bật. Tứ phân vị tính bằng nội suy tuyến tính giữa các giá trị đã sắp xếp; hàng rào tính riêng cho từng khía cạnh và từng nhóm dữ liệu (Nhóm A, Nhóm B), và chỉ tính khi có ít nhất hai sản phẩm đủ điều kiện. Không gộp hai nhóm vì bình luận Nhóm B được gán ngẫu nhiên (mục 5.2.6), điểm của các sản phẩm Nhóm B dồn sát trung bình chung và làm hẹp khoảng tứ phân vị. Với nhãn gốc, gộp chung khiến bốn dòng máy Nhóm A (Galaxy A50s, Galaxy A51, Galaxy A70, Redmi Note 9S) bị gắn cờ chê bất thường ở Đánh giá chung, trong khi xét riêng Nhóm A thì không dòng máy nào bị gắn cờ.

Bảng dưới minh họa trên khía cạnh Hiệu năng của Nhóm A. Với bảy dòng máy đủ điều kiện, Q1 = 35,5%, Q3 = 47,4%, hàng rào dưới 17,8% và hàng rào trên 65,2%.

***Bảng 5.48.** Phát hiện bất thường trên khía cạnh Hiệu năng của Nhóm A*

| **Dòng máy**         | **Lượt nhắc hiệu năng** | **Tỉ lệ chê thô** | **Điểm chê đã làm mịn** | **Kết luận**                |
|----------------------|-------------------------|-------------------|-------------------------|-----------------------------|
| Samsung Galaxy A50   | 0                       | \-                | 36,1%                   | Không xét: dưới 8 lượt nhắc |
| Samsung Galaxy A50s  | 16                      | 43,8%             | 41,2%                   | Bình thường                 |
| Samsung Galaxy A51   | 29                      | 51,7%             | 48,4%                   | Bình thường                 |
| Samsung Galaxy A70   | 32                      | 50,0%             | 47,2%                   | Bình thường                 |
| Samsung Galaxy A71   | 10                      | 40,0%             | 38,3%                   | Bình thường                 |
| Vsmart Joy 3         | 17                      | 52,9%             | 47,6%                   | Bình thường                 |
| Xiaomi Redmi Note 9S | 13                      | 30,8%             | 32,8%                   | Bình thường                 |
| iPhone 7 Plus        | 34                      | 0,0%              | 6,9%                    | Tốt bất thường              |

Ví dụ này cho thấy vì sao cần cả hai tầng. Ở đầu ra của bộ lọc tự động, trước bước rà soát thủ công, Galaxy A50 có 3 lượt chê trên 4 lượt nhắc hiệu năng, tức 75%; nếu dùng tỉ lệ thô và không có ngưỡng tối thiểu, dòng máy này sẽ bị gắn cờ chê bất thường. Rà soát cho thấy cả bốn bình luận đó đều nhắc A50 để so sánh với máy đang đánh giá. Báo động giả này vì thế có hai nguồn, quá ít dữ liệu và nhãn dòng máy sai, và tầng thứ nhất chặn được nó ngay cả khi chưa rà soát. Ngược lại, iPhone 7 Plus không có lượt chê nào trên 34 lượt nhắc, nên được gắn cờ tốt bất thường ở cả hai cách - đây là bất thường thật.

Áp dụng cho toàn bộ Nhóm A, không dòng máy nào bị gắn cờ chê bất thường; iPhone 7 Plus được gắn cờ tốt bất thường ở hai khía cạnh: Hiệu năng và Tính năng. Quy tắc này có một giới hạn: IQR chỉ so các sản phẩm với nhau, không so với mặt bằng chung. Khi nhiều sản phẩm cùng bị chê cao ở một khía cạnh, hàng rào cũng dâng lên theo và không sản phẩm nào bị gắn cờ. Với danh mục nhỏ như Nhóm A, nhóm ghi nhận giới hạn này ở mục 8.2.

**Khuyến nghị kèm bằng chứng.** Mỗi cờ bất thường sinh ra một khuyến nghị có cấu trúc cố định cho quản lý ngành hàng, theo ba quy tắc. Thứ nhất, luôn hiển thị cỡ mẫu, để người đọc tự đánh giá độ tin cậy thay vì phải tin hệ thống. Thứ hai, chỉ sinh khuyến nghị khi đạt ngưỡng tối thiểu 8 lượt nhắc; dưới ngưỡng thì hiển thị trạng thái chưa đủ dữ liệu. Thứ ba, khuyến nghị là đề xuất chứ không phải quyết định: người phụ trách nhập hàng là người quyết. Một khuyến nghị có dạng: “Dòng máy X, khía cạnh Pin: điểm chê 52% so với trung vị các dòng máy khác 38%, vượt hàng rào trên của IQR; dựa trên 24 lượt nhắc. Đề nghị xem xét các đánh giá liên quan.” Các con số trong câu mẫu chỉ mang tính minh họa.

**Một hướng đã cân nhắc và không hiện thực.** Tài liệu về khởi đầu lạnh nêu một hướng khác: suy ra điểm khởi đầu của sản phẩm mới từ cấu hình phần cứng, chẳng hạn đoán điểm Pin từ dung lượng pin, điểm Hiệu năng từ vi xử lý và RAM. Ưu điểm của hướng này là phân biệt được các sản phẩm mới với nhau, trong khi giá trị trung bình gán cho mọi sản phẩm mới cùng một điểm.

Để hiện thực, hệ thống cần một quy tắc quy đổi bằng số, dạng “mỗi 1.000 mAh tăng thêm thì tỉ lệ khen pin tăng bao nhiêu điểm phần trăm”. Con số này phải được đo từ dữ liệu mới có cơ sở. Nhóm kiểm tra khả năng đo trên Nhóm A gồm 8 dòng máy và 298 bình luận (Bảng 4.9). Sai số của một ước lượng tỉ lệ khen được tính theo công thức:

|                                                                                                           |       |
|-----------------------------------------------------------------------------------------------------------|-------|
|  | (5.3) |

***Bảng 5.49.** Độ chính xác của ước lượng tỉ lệ khen trên Nhóm A*

| **Khía cạnh** | **Tỉ lệ bình luận có nhắc** | **Lượt nhắc mỗi dòng máy (thấp nhất – cao nhất)** | **Sai số của một ước lượng** |
|---------------|-----------------------------|---------------------------------------------------|------------------------------|
| Pin           | 46,1%                       | ≈ 14 (1 -- 27)                                    | ± 13,2 điểm %                |
| Hiệu năng     | 53,0%                       | ≈ 19 (0 -- 34)                                    | ± 11,5 điểm %                |
| Màn hình      | 12,0%                       | ≈ 4 (0 -- 7)                                      | ± 26,6 điểm %                |
| Lưu trữ       | 1,2%                        | \< 1 (0 – 2)                                      | không ước lượng được         |

Mỗi dòng máy chỉ có khoảng mười bốn lượt nhắc về pin, nên tỉ lệ khen đo được xê dịch khoảng mười ba điểm phần trăm quanh giá trị thật. Hình 5.26 minh họa hệ quả: với tám điểm dữ liệu có độ xê dịch như vậy, đường thẳng khớp được có thể dốc lên trong khi thực tế không có quan hệ, hoặc nằm ngang trong khi thực tế có quan hệ mạnh. Quy tắc quy đổi vì thế không kiểm chứng được trên quy mô dữ liệu hiện có.

***Hình 5.26.** Mô phỏng khớp quan hệ giữa dung lượng pin và tỉ lệ khen pin với quy mô dữ liệu của Nhóm A*

Lựa chọn còn lại là nhóm tự quy ước con số. Nhóm loại phương án này vì danh mục sản phẩm vốn đã là dữ liệu mô phỏng: nếu cả thông số kỹ thuật lẫn quy tắc quy đổi đều do nhóm nhập, thì chênh lệch điểm giữa các sản phẩm mới chỉ phản ánh lựa chọn thủ công của nhóm chứ không phải thông tin rút ra từ dữ liệu. Đây đúng là dạng lập luận vòng tròn mà mục 4.3.3 đã đặt nguyên tắc phòng ngừa. Hướng này được nêu ở mục 8.2 như khả năng phát triển khi có danh mục sản phẩm thật với số dòng máy đủ lớn.

**Cơ chế xếp hạng.** Người mua chọn các khía cạnh ưu tiên. Hệ thống tính điểm tổng hợp của mỗi sản phẩm từ điểm đã làm mịn ở đúng các khía cạnh được chọn, xếp hạng theo điểm tổng hợp, rồi sinh câu giải thích dựa trên các tỉ lệ đã tính. Đây là gợi ý dựa trên nội dung, không phải lọc cộng tác, nên không yêu cầu định danh người dùng hay lịch sử hành vi.

**Ngưỡng rà soát thủ công.** Sau khi hiệu chuẩn bằng nhiệt độ (mục 2.2.5), ngưỡng τ phân luồng giữa tự động hóa và rà soát thủ công được chọn trên tập kiểm định. Mô hình chạy trên toàn bộ tập kiểm định để lấy độ tin cậy đã hiệu chuẩn; nhóm khảo sát các giá trị τ từ 0,50 đến 0,95 và với mỗi giá trị tính hai đại lượng: độ chính xác của các dự đoán có độ tin cậy từ τ trở lên, và tỉ lệ dự đoán rơi xuống dưới τ. Hai mục tiêu ban đầu là độ chính xác của luồng tự động khoảng 92% đến 95% và khối lượng đẩy sang hàng đợi rà soát từ 10% đến 20%. Đường cong đo được (Bảng 6.2) cho thấy hai mục tiêu này không đạt cùng lúc: độ chính xác 92,38% cần τ = 0,90, khi đó 36,57% nhãn bị gắn cờ; còn giữ tỉ lệ gắn cờ dưới 20% thì độ chính xác không vượt 88,51%. Nhãn dưới τ bị loại khỏi thống kê, nên τ cao làm nhiều khía cạnh rơi xuống dưới ngưỡng hiển thị n ≥ 8. Nhóm chọn τ = 0,80, với độ chính xác 89,66% và tỉ lệ gắn cờ 22,73% (mục 6.1); tỉ lệ 22,73% là giá trị nền của chỉ số below_tau_rate khi vận hành (Bảng 5.55).

**Thiết kế huấn luyện.** Hai giải pháp nhận cùng đầu vào là văn bản sau bước 1 đến 4 của đường ống ở mục 5.2.6 và cùng cách chuyển nhãn ở bước 5, nên khác biệt kết quả chỉ đến từ mô hình. Bảng dưới là cấu hình khởi đầu. Các giá trị trong ngoặc là tập giá trị được thử; lựa chọn cuối cùng chỉ dựa trên macro F1 cảm xúc trên tập kiểm định, đúng nguyên tắc ở mục 5.2.7.

***Bảng 5.50.** Cấu hình huấn luyện khởi đầu của hai giải pháp*

| **Thành phần**       | **GP-1 - mô hình cơ sở cổ điển**                                                                                         | **GP-2 - PhoBERT đa đầu ra**                                                                                                                                                                             |
|----------------------|--------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Biểu diễn văn bản    | TF-IDF trên từ đã tách, n-gram độ dài 1 và 2, bỏ từ xuất hiện ở ít hơn 2 bình luận; học từ vựng chỉ trên tập huấn luyện  | PhoBERT-base-v2, vectơ 768 chiều tại token đại diện đầu câu; độ dài tối đa 160 token (mục 5.2.8)                                                                                                         |
| Bộ phân loại         | Mười bộ phân loại bốn lớp và một bộ nhị phân, hồi quy logistic (thử thêm LinearSVC); hệ số điều chuẩn trong (0,1; 1; 10) | Một tầng tuyến tính 768 → 10 × 4 + 1, dropout 0,1 trước tầng này                                                                                                                                         |
| Xử lý mất cân bằng   | Trọng số lớp theo mục 5.2.7                                                                                              | Hàm mất mát: tổng mười cross-entropy có trọng số lớp và một binary cross-entropy cho nhãn Đánh giá khác; trọng số lớp ở ba dạng (nguyên bản, chặn trần, căn bậc hai); các cách xử lý khác so sánh ở TN-8 |
| Tối ưu hóa           | Bộ giải mặc định của thư viện                                                                                            | AdamW, tốc độ học trong (2e-5; 3e-5; 5e-5), khởi động tuyến tính 10% số bước rồi giảm tuyến tính, weight decay 0,01, kích thước batch 32; khoảng giá trị theo khuyến nghị tinh chỉnh của BERT \[54\]     |
| Số epoch và dừng sớm | \-                                                                                                                       | Tối đa 5 epoch; dừng nếu macro F1 cảm xúc trên tập kiểm định không tăng sau 2 epoch; giữ trạng thái tốt nhất                                                                                             |
| Thử nghiệm bỏ bớt    | Có và không thay teencode                                                                                                | Có và không thay teencode; ba dạng trọng số lớp                                                                                                                                                          |
| Độ lặp lại           | Hạt giống ngẫu nhiên cố định                                                                                             | Chạy cấu hình cuối với ba hạt giống, báo cáo trung bình và độ lệch chuẩn                                                                                                                                 |
| Phần cứng            | CPU                                                                                                                      | GPU khi huấn luyện; suy luận trên CPU (mục 5.3.1)                                                                                                                                                        |

**Hiệu chuẩn và ngưỡng.** Sau khi chốt cấu hình, tham số nhiệt độ T của GP-2 (PhoBERT-base-v2) được học trên tập kiểm định bằng cách cực tiểu hóa negative log-likelihood, giữ nguyên trọng số mô hình (mục 2.2.5). Mức độ hiệu chuẩn được đo bằng sai số hiệu chuẩn kỳ vọng (ECE) \[22\] trước và sau khi chia cho T. Ngưỡng τ được chọn sau bước này, theo quy trình ở đoạn trên. Ngưỡng cho nhãn nhị phân Đánh giá khác cũng được chọn trên tập kiểm định. GP-1 (TF-IDF và hồi quy logistic) dùng hồi quy logistic khi cần xác suất, vì LinearSVC không trả về xác suất.

Giá trị T, ngưỡng Đánh giá khác và ngưỡng τ = 0,80 của phiên bản mô hình đầu tiên được trình bày ở mục 6.1 (Bảng 6.2).

**Lược đồ đánh giá mô hình.** Việc đánh giá gồm bốn phần: ma trận thí nghiệm so sánh nhiều mô hình và nhiều cách làm trên cùng một mô hình (Bảng 5.51), bộ thước đo gồm cả các thước đo ngoài macro F1 (Bảng 5.52), bộ kiểm thử theo tình huống (Bảng 5.53) và mẫu nhật ký cho từng lượt chạy (Bảng 5.54). Mọi lựa chọn cấu hình dựa trên tập kiểm định; với cấu hình cuối của mỗi giải pháp, mỗi hạt giống chạy tập kiểm thử một lần (mục 5.2.7).

***Bảng 5.51.** Ma trận thí nghiệm*

| **Mã** | **Mô hình**                        | **Biến thể được thử**                                                                                                                                               | **Câu hỏi cần trả lời**                                                                                      | **Tập dữ liệu**                                   |
|--------|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| TN-1   | GP-1: TF-IDF và hồi quy logistic   | Hệ số điều chuẩn trong (0,1; 1; 10); có và không thay teencode                                                                                                      | Mô hình cổ điển đạt tới đâu; làm mốc để đo phần cải thiện của mô hình tiền huấn luyện                        | Chọn trên tập kiểm định; tập kiểm thử một lần     |
| TN-2   | GP-2: PhoBERT-base-v2              | Tốc độ học (2e-5; 3e-5; 5e-5); có và không thay teencode                                                                                                            | Cấu hình nào cho macro F1 cảm xúc cao nhất; bước thay teencode đóng góp bao nhiêu                            | Tập kiểm định                                     |
| TN-3   | GP-2, cấu hình tốt nhất của TN-2   | 8 và 12 epoch                                                                                                                                                       | Mô hình đã hội tụ chưa, vì F1 trên tập kiểm định vẫn tăng ở epoch 8 (Bảng 6.1)                               | Tập kiểm định                                     |
| TN-4   | GP-2, cấu hình cuối                | Ba hạt giống 42, 100, 2026                                                                                                                                          | Kết quả dao động bao nhiêu giữa các lần huấn luyện                                                           | Tập kiểm thử, mỗi hạt giống một lần               |
| TN-5   | ViSoBERT \[41\], đối chứng         | Cùng đầu ra, độ dài 160 token và ba hạt giống như TN-4                                                                                                              | Mô hình tiền huấn luyện trên văn bản mạng xã hội có xử lý bình luận chứa teencode tốt hơn không              | Tập kiểm thử và hai tập con có, không có teencode |
| TN-6   | GP-1 và GP-2, cấu hình cuối        | Bộ kiểm thử theo tình huống (Bảng 5.53)                                                                                                                             | Mô hình sai ở loại câu nào                                                                                   | Bộ câu tình huống; chỉ để chẩn đoán               |
| TN-7   | GP-2, cấu hình cuối                | Huấn luyện trên 25%, 50%, 75% và 100% tập huấn luyện                                                                                                                | Thêm bao nhiêu dữ liệu thì F1 còn tăng đo được; căn cứ đặt mốc số đánh giá cho chu kỳ tinh chỉnh lại (QT-04) | Tập kiểm định                                     |
| TN-8   | GP-2, tốc độ học tốt nhất của TN-2 | Sáu cách xử lý mất cân bằng: không xử lý; trọng số lớp nguyên bản, chặn trần, căn bậc hai; focal loss; lấy mẫu lại hoặc tăng cường dữ liệu cho lớp hiếm (mục 2.2.4) | Cách nào cho macro F1 cảm xúc cao nhất mà không làm giảm F1 của các lớp hiếm (Lưu trữ, các nhãn trung tính)  | Tập kiểm định, cùng một hạt giống                 |

Các mô hình khác đã đối sánh ở Bảng 5.38, như PhoBERT-large, XLM-R và viT5, không nằm trong ma trận; kết quả đã công bố của chúng chỉ dùng làm mốc tham khảo ở Bảng 7.1. Các dự đoán sai trên tập kiểm thử được phân nhóm theo các tình huống ở Bảng 5.53 (mục 7.3.5).

***Bảng 5.52.** Các thước đo dùng để đánh giá mô hình*

| **Nhóm**     | **Thước đo**                                                  | **Cách tính**                                                                                                 | **Dùng để**                                                                                                                       |
|--------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Độ chính xác | Macro F1 nhận diện khía cạnh                                  | Trung bình F1 nhị phân của mười khía cạnh; báo thêm bản mười một nhãn gồm Đánh giá khác (mục 2.1.2)           | NF-01; đặt cạnh kết quả của \[4\], \[5\]                                                                                          |
| Độ chính xác | Macro F1 cảm xúc trên 30 cặp                                  | Trung bình F1 của 30 cặp khía cạnh#cực trên toàn bộ bình luận                                                 | Thước đo chính: chọn cấu hình, NF-01                                                                                              |
| Độ chính xác | F1 cảm xúc có điều kiện                                       | Chỉ xét khía cạnh có trong nhãn gốc, trung bình F1 ba cực                                                     | Tách khả năng phân loại cực khỏi khả năng nhận diện khía cạnh                                                                     |
| Độ chính xác | F1 từng khía cạnh; ma trận nhầm lẫn ba cực của từng khía cạnh | Trên tập kiểm thử                                                                                             | Tìm khía cạnh yếu; biết lỗi là nhầm cực hay bỏ sót khía cạnh                                                                      |
| Độ chính xác | Precision và recall                                           | Macro trên mười khía cạnh (nhận diện) và trên 30 cặp khía cạnh#cực (cảm xúc), cùng cách tính với F1 tương ứng | Biết mô hình sai vì gán thừa (precision thấp) hay vì bỏ sót (recall thấp)                                                         |
| Độ chính xác | Accuracy theo khía cạnh; tỉ lệ bình luận đúng hoàn toàn       | Accuracy bốn lớp của từng khía cạnh; tỉ lệ bình luận được dự đoán đúng cả mười khía cạnh                      | Chỉ để tham khảo: accuracy bị lớp không đề cập chi phối (98,8% bình luận không nhắc tới Lưu trữ), nên không dùng để chọn cấu hình |
| Độ tin cậy   | ECE \[22\]                                                    | Xác suất của lớp được chọn ở mười khía cạnh gộp lại, 15 ngăn; trước và sau khi chia cho T                     | Kiểm tra độ tin cậy có dùng được để đặt ngưỡng τ                                                                                  |
| Độ tin cậy   | Độ chính xác của nhãn giữ lại; tỉ lệ nhãn dưới τ              | Theo từng nhãn khía cạnh dự đoán, với mỗi giá trị τ                                                           | Chọn τ (Bảng 6.2); giá trị nền khi vận hành                                                                                       |
| Vận hành     | Thời gian suy luận trên CPU                                   | Một bình luận (trung vị và P95), tính cả bước tách từ; một batch                                              | NF-03                                                                                                                             |
| Độ ổn định   | Độ lệch chuẩn qua ba hạt giống                                | Trên tập kiểm thử                                                                                             | Biết chênh lệch nào giữa hai mô hình là đáng kể                                                                                   |
| Độ ổn định   | Chênh lệch F1 giữa tập con có và không có teencode            | Chia tập kiểm thử theo từ điển teencode 43 mục                                                                | Mức phụ thuộc vào bước thay teencode                                                                                              |
| Độ ổn định   | Tỉ lệ đúng trên bộ kiểm thử theo tình huống                   | Theo từng tình huống ở Bảng 5.53                                                                              | Chẩn đoán lỗi (mục 7.3.5)                                                                                                         |

**Kiểm thử theo tình huống.** Macro F1 cho biết mô hình đúng bao nhiêu nhưng không cho biết mô hình sai ở loại câu nào. Nhóm áp dụng cách kiểm thử hành vi CheckList \[66\] với ba loại: kiểm thử chức năng tối thiểu (MFT) dùng các câu ngắn có nhãn rõ ràng; kiểm thử bất biến (INV) đổi một chi tiết không liên quan, nhãn không được đổi; kiểm thử định hướng (DIR) sửa câu theo một hướng biết trước, độ tin cậy của cực tương ứng phải đổi theo hướng đó. Mỗi tình huống có từ 20 đến 50 câu, lấy từ tập kiểm thử theo từ khóa hoặc do hai thành viên viết và gắn nhãn độc lập; chỉ giữ những câu hai người gán nhãn trùng nhau. Hai tình huống cuối là tập con của tập kiểm thử chứ không phải câu viết mới. Bộ câu chỉ dùng để chẩn đoán, không dùng để chọn cấu hình.

***Bảng 5.53.** Bộ kiểm thử theo tình huống*

| **Mã** | **Tình huống**                 | **Ví dụ**                                                                | **Loại** | **Kỳ vọng**                             |
|--------|--------------------------------|--------------------------------------------------------------------------|----------|-----------------------------------------|
| TH-01  | Phủ định                       | “pin không trâu lắm”                                                     | MFT      | Pin: chê                                |
| TH-02  | Mỉa mai                        | “pin trâu thật, ngày sạc ba lần”                                         | MFT      | Pin: chê                                |
| TH-03  | Khen chê lẫn lộn trong một câu | “camera chụp đẹp nhưng pin tụt nhanh”                                    | MFT      | Camera: khen; Pin: chê                  |
| TH-04  | So sánh với máy khác           | “pin thua con máy cũ của mình”                                           | MFT      | Pin: chê                                |
| TH-05  | Câu hỏi xin hỗ trợ             | “máy mua chưa tới 1 tháng pin đã chai 2%, cho em hỏi vậy có sao không ạ” | MFT      | Không gán khen cho Pin                  |
| TH-06  | Teencode ngoài từ điển         | Đổi “trâu” thành “trâuuu”, “không” thành “hong”                          | INV      | Nhãn giống câu gốc                      |
| TH-07  | Đổi tên máy, tên hãng          | Đổi tên dòng máy trong câu sang một dòng máy khác                        | INV      | Nhãn giống câu gốc                      |
| TH-08  | Thêm câu không nói về máy      | Thêm “mua hôm thứ bảy” vào cuối câu                                      | INV      | Nhãn giống câu gốc                      |
| TH-09  | Tăng mức độ                    | “màn hình hơi tối” thành “màn hình tối quá”                              | DIR      | Độ tin cậy của Màn hình: chê không giảm |
| TH-10  | Bình luận dài hơn 160 token    | Bình luận của tập kiểm thử bị cắt bớt                                    | Tập con  | Báo F1 riêng cho nhóm này               |
| TH-11  | Khía cạnh hiếm                 | Bình luận của tập kiểm thử có nhắc tới Lưu trữ                           | Tập con  | Báo F1 riêng cho nhóm này               |

**Nhật ký thí nghiệm.** Mỗi lượt chạy, kể cả lượt cho kết quả kém, được ghi một mục theo mẫu ở Bảng 5.54. Tệp dự đoán được giữ lại để tính lại thước đo khi cần, và mọi con số trong báo cáo chỉ lấy từ các lượt có đủ các trường.

***Bảng 5.54.** Mẫu nhật ký cho một lượt chạy thí nghiệm*

| **Trường**                 | **Nội dung ghi**                                                                                          |
|----------------------------|-----------------------------------------------------------------------------------------------------------|
| Mã lượt chạy               | Mã duy nhất, trùng tên thư mục chứa kết quả; ghi kèm mã thí nghiệm ở Bảng 5.51                            |
| Mục đích                   | Câu hỏi mà lượt chạy trả lời                                                                              |
| Mã nguồn và dữ liệu        | Mã commit; phiên bản từ điển teencode; phân chia dữ liệu                                                  |
| Cấu hình                   | Mô hình; tốc độ học; số epoch; kích thước batch; dạng trọng số lớp; có thay teencode hay không; hạt giống |
| Kết quả trên tập kiểm định | Các thước đo ở Bảng 5.52 theo từng epoch; epoch được giữ                                                  |
| Kết quả trên tập kiểm thử  | Chỉ điền với cấu hình cuối                                                                                |
| Hiệu chuẩn                 | T; ECE trước và sau hiệu chuẩn                                                                            |
| Môi trường                 | Phần cứng; thời gian chạy; phiên bản PyTorch và Transformers                                              |
| Tệp kết quả                | Đường dẫn tệp dự đoán và trọng số                                                                         |
| Kết luận                   | Quyết định rút ra; lượt chạy kế tiếp                                                                      |

**Đóng gói và phục vụ.** Mỗi phiên bản mô hình là một thư mục trong volume riêng (mục 5.3.1), gồm trọng số, cấu hình và bộ mã hóa của PhoBERT, tệp tham số chứa T, τ và ngưỡng Đánh giá khác, cùng phiên bản từ điển teencode đã dùng khi huấn luyện. Bảng model_versions lưu đường dẫn thư mục và các chỉ số đánh giá. AcsaPredictor nạp phiên bản đang hoạt động một lần khi dịch vụ khởi động; luồng batch chia bình luận thành các nhóm bình luận để suy luận, còn phân tích tức thời xử lý từng văn bản. Hai luồng dùng chung Preprocessor, nên văn bản luôn được xử lý giống lúc huấn luyện.

**Theo dõi mô hình khi vận hành.** Mô hình được huấn luyện trên bình luận của UIT-ViSFD, còn đánh giá mới đến từ người mua của hệ thống, nói về các dòng máy mới và với cách viết đổi theo thời gian. Khi dữ liệu đầu vào, hoặc quan hệ giữa câu chữ và cảm xúc, khác với lúc huấn luyện, độ chính xác có thể giảm mà hệ thống không báo lỗi nào \[68\]. Đánh giá mới không có nhãn thật, nên hệ thống dùng hai loại tín hiệu: tín hiệu có nhãn từ phần người viết sửa khía cạnh (bảng review_aspect_feedback), và tín hiệu không cần nhãn từ phân phối đầu vào và đầu ra của mô hình. Cuối mỗi lượt batch, ModelMonitor tính các chỉ số ở Bảng 5.55 trên các đánh giá của lượt, so với giá trị nền, rồi ghi vào bảng run_metrics (mục 5.3.5); trang MH-22 (mô hình phân tích) vẽ các chỉ số theo thời gian (UC20 - theo dõi mô hình).

***Bảng 5.55.** Các chỉ số theo dõi mô hình khi vận hành*

| **Chỉ số (metric_code)**                                | **Cách tính**                                                                                                                                      | **Giá trị nền**                                           | **Ngưỡng bật cờ (khởi điểm)**                        |
|---------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|------------------------------------------------------|
| Tỉ lệ khía cạnh người viết sửa (author_correction_rate) | Số khía cạnh người viết đổi cực, bỏ hoặc thêm, chia cho số khía cạnh mô hình gán cho các đánh giá của người dùng trong lượt                        | Trung bình bốn lượt theo lịch đầu tiên sau khi triển khai | Cao hơn nền từ 5 điểm phần trăm ở hai lượt liên tiếp |
| Tỉ lệ nhãn bị CSKH sửa (label_review_correction_rate)   | Số nhãn rà soát có trạng thái corrected chia cho số nhãn đã rà soát trong lượt                                                                     | Như trên                                                  | Như trên                                             |
| Tỉ lệ nhãn dưới τ (below_tau_rate)                      | Số dòng aspect_sentiments có below_tau chia cho tổng số dòng của lượt                                                                              | 22,73% (tập kiểm định, τ = 0,80, Bảng 6.2)                | Ngoài khoảng 17,73% đến 27,73%                       |
| PSI của phân phối dự đoán (prediction_psi)              | Với mỗi khía cạnh, PSI giữa phân phối bốn lớp (không đề cập, khen, chê, trung tính) của lượt và của mốc; lấy giá trị lớn nhất trong mười khía cạnh | Phân phối dự đoán của mô hình trên tập kiểm thử UIT-ViSFD | Lớn hơn 0,25; từ 0,10 đến 0,25 chỉ ghi nhận \[67\]   |
| Tỉ lệ từ ngoài từ vựng (oov_rate)                       | Tỉ lệ từ, sau chuẩn hóa và tách từ, không có trong từ vựng của tập huấn luyện                                                                      | Đo trên tập kiểm thử UIT-ViSFD                            | Gấp 1,5 lần nền                                      |
| Độ dài trung bình (mean_length)                         | Số âm tiết trung bình của một đánh giá trong lượt                                                                                                  | Đo trên tập huấn luyện                                    | Lệch quá 30% so với nền                              |
| Độ trễ P95 của phân tích tức thời (latency_p95_ms)      | Phân vị 95 của thời gian xử lý /analyze trong khoảng thời gian của lượt                                                                            | 121,5 ms (mục 7.3.1)                                      | Lớn hơn 150 ms (NF-03)                               |

PSI được tính theo công thức PSI = Σ (aᵢ − eᵢ) · ln(aᵢ / eᵢ), trong đó aᵢ và eᵢ là tỉ lệ của lớp i ở lượt đang xét và ở mốc; lớp có tỉ lệ bằng 0 được thay bằng 0,0001 để tránh chia cho 0. Các mức 0,10 và 0,25 là quy ước thực hành, chưa gắn với một mức ý nghĩa thống kê \[67\], nên được xem là giá trị khởi điểm như các ngưỡng còn lại.

**Cỡ mẫu tối thiểu.** Lượt theo lịch chỉ gồm đánh giá mới nên có thể nhỏ. Chỉ số vẫn được ghi ở mọi lượt, nhưng chỉ được xét bật cờ khi cỡ mẫu (cột sample_size) đạt tối thiểu 200 khía cạnh với các tỉ lệ, 500 đánh giá với PSI, 200 đánh giá với độ dài trung bình và 100 lần gọi /analyze với độ trễ; dưới mức này, giao diện ghi “chưa đủ mẫu”. Ngưỡng đặt trong cấu hình của Backend và được ghi kèm từng dòng run_metrics, nên đổi ngưỡng về sau không làm sai cách đọc các lượt cũ. Sau bốn lượt đầu, quản trị viên xem dao động thực tế của từng chỉ số và đặt lại ngưỡng sao cho cờ không bật ở các lượt bình thường.

**Nền và cách bật cờ.** Từ vựng của tập huấn luyện gồm 9.145 từ, lập sau đúng chuỗi tiền xử lý của mô hình (chuẩn hóa, thay teencode, tách từ, chữ thường); trên tập kiểm thử, tỉ lệ từ ngoài từ vựng là 1,74%, và đó là nền của oov_rate. Nền của độ dài trung bình là 36,7 âm tiết. Nền của tỉ lệ người viết sửa là trung bình bốn lượt theo lịch đầu tiên có đủ mẫu của cùng mô hình; chưa đủ bốn lượt thì chưa đặt ngưỡng. Nền của PSI là phân phối dự đoán của mô hình trên tập kiểm thử, lưu kèm phiên bản mô hình; chưa có tệp này thì chỉ ghi giá trị, không bật cờ. Cột threshold luôn lưu ngưỡng trên; với hai chỉ số xét cả hai phía (tỉ lệ nhãn dưới τ, độ dài trung bình), cờ bật khi giá trị ra ngoài khoảng từ 2 × nền - threshold đến threshold. Cờ được xét riêng cho từng lượt; điều kiện hai lượt liên tiếp của QT-04 được đọc từ chuỗi lượt khi hiển thị ở MH-22. Độ trễ P95 tính trên các lần gọi /analyze kể từ lượt trước và giữ trong bộ nhớ của tiến trình; sau khi khởi động lại, lượt kế tiếp ghi chưa đủ mẫu.

**Khi nào tinh chỉnh lại.** Chu kỳ QT-04 (kiểm soát chất lượng phân tích và cập nhật mô hình) bắt đầu khi có một trong bốn tình huống: quản trị viên yêu cầu; quá 90 ngày kể từ lần huấn luyện trước; số đánh giá có phần người viết sửa, tích lũy từ chu kỳ trước, đạt khoảng 780, tức 10% số bình luận của tập huấn luyện (7.786); hoặc cờ của chỉ số theo dõi bật. Với chỉ số có nhãn, cờ phải bật ở hai lượt liên tiếp; với chỉ số không cần nhãn, quản trị viên đọc một mẫu đánh giá của lượt rồi mới xác nhận, vì dữ liệu đổi không nhất thiết làm mô hình kém đi. Dù có tình huống kích hoạt, chu kỳ chỉ chạy khi đã có khoảng 780 đánh giá có phần sửa; chưa đủ thì ghi nhận và chờ, vì dữ liệu bổ sung quá ít so với dữ liệu gốc khó tạo ra thay đổi đo được. Con số 780 là giá trị khởi điểm và được đo lại bằng thí nghiệm đường cong học (TN-7): huấn luyện GP-2 trên 25%, 50%, 75% và 100% tập huấn luyện, rồi xem F1 trên tập kiểm định còn tăng bao nhiêu khi thêm một lượng dữ liệu cỡ đó.

**Giữ mốc đánh giá và kiểm định ở điểm duyệt thứ nhất.** Tập kiểm thử của UIT-ViSFD được giữ nguyên làm tập mốc qua mọi chu kỳ. Dữ liệu phản hồi mới được chia 80% để huấn luyện và 20% để đánh giá. Mô hình ứng viên chỉ được duyệt khi thỏa cả ba điều kiện: tốt hơn mô hình hiện hành có ý nghĩa thống kê trên phần 20% dữ liệu mới; không thấp hơn quá 1 điểm macro F1 cảm xúc trên tập mốc, nhằm ngăn mô hình học dữ liệu mới mà quên dữ liệu cũ; và không khía cạnh nào giảm có ý nghĩa trên tập mốc. Ý nghĩa thống kê được kiểm bằng bootstrap ghép cặp theo bình luận \[69\]: lấy mẫu lặp có hoàn lại 1.000 lần các bình luận của tập đánh giá, mỗi lần tính chênh lệch macro F1 cảm xúc của hai mô hình trên cùng mẫu, rồi lấy khoảng tin cậy 95% của chênh lệch. Điều kiện thứ nhất cần cận dưới của khoảng này lớn hơn 0 trên dữ liệu mới; điều kiện thứ hai cần cận dưới không thấp hơn -1 điểm trên tập mốc. Cách này được chọn thay cho kiểm định McNemar vì McNemar so tỉ lệ đúng trên từng mẫu, trong khi mỗi bình luận có mười khía cạnh và thước đo chính là macro F1. Phần 20% dữ liệu mới chỉ khoảng 160 đánh giá, nên chỉ chênh lệch đủ lớn mới đạt ý nghĩa; đây cũng là lý do mốc dữ liệu được đặt theo đường cong học. Vì tập mốc được dùng lại qua nhiều chu kỳ, nó chỉ dùng ở điểm duyệt, không dùng để chọn cấu hình.

**Giới hạn của tín hiệu từ người viết.** Phần người viết sửa không phải mẫu ngẫu nhiên: chỉ người mua đã nhận hàng mới viết được đánh giá, và người thấy nhãn sai dễ gửi phần sửa hơn người thấy nhãn đúng. Tỉ lệ sửa vì vậy không ước lượng được độ chính xác tuyệt đối của mô hình; nó chỉ dùng để theo dõi xu hướng, với giả định tỉ lệ người viết gửi phần sửa ổn định giữa các lượt. Từ Giai đoạn 2, nhãn do CSKH rà soát là nguồn nhãn thứ hai, nhưng cũng lệch về phía các nhãn có độ tin cậy thấp.

5.3.7. Thiết kế giao diện lập trình ứng dụng

Giao diện lập trình theo kiểu REST, trao đổi JSON, mọi đường dẫn có tiền tố /api/v1. Đặc tả OpenAPI được FastAPI sinh tự động từ mã nguồn và dùng để sinh kiểu dữ liệu cho giao diện, nên hai phía luôn khớp nhau. Các điểm cuối cần đăng nhập nhận token JWT trong tiêu đề Authorization. Bảng dưới đặc tả các điểm cuối của khu mua sắm, mua bán và đánh giá; các điểm cuối của khu quản trị, cùng các điểm cuối dự kiến của Giai đoạn 2, đặc tả ở Phụ lục C.

***Bảng 5.56.** Đặc tả các điểm cuối của khu mua sắm, mua bán và đánh giá*

| **Phương thức và đường dẫn**      | **UC**     | **Quyền**                      | **Tham số hoặc thân yêu cầu**                                                                                                                                                                                                | **Phản hồi thành công**                                                                                                                                                                                                                                                 | **Mã lỗi**                                                                                   |
|-----------------------------------|------------|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| GET /products                     | UC01       | Công khai                      | q, brand_id, price_min, price_max, sort (price_asc, price_desc, rating, newest), page, size ≤ 50                                                                                                                             | 200: items (id, name, brand, brand_id, price, image_url, avg_star, review_count, stock, is_new, top_praise, top_complaint), page, size, total; top_praise và top_complaint gồm aspect_code, ratio, n_total, chỉ xét khía cạnh đủ 8 lượt nhắc, không tính Đánh giá chung | 422                                                                                          |
| GET /brands                       | UC01       | Công khai                      | \-                                                                                                                                                                                                                           | 200: danh sách hãng                                                                                                                                                                                                                                                     | \-                                                                                           |
| GET /products/{id}                | UC02       | Công khai                      | \-                                                                                                                                                                                                                           | 200: thông tin sản phẩm, sku, description, images, specs, stock, is_new, avg_star, review_count                                                                                                                                                                         | 404                                                                                          |
| GET /products/{id}/aspects        | UC02       | Công khai                      | \-                                                                                                                                                                                                                           | 200: mười khía cạnh, mỗi khía cạnh có n_pos, n_neg, n_neu, n_total, smoothed_score, enough_data, anomaly                                                                                                                                                                | 404                                                                                          |
| GET /products/{id}/reviews        | UC03       | Công khai                      | aspect, polarity, page, size (mặc định 10)                                                                                                                                                                                   | 200: đánh giá gốc mới nhất trước, số sao, posted_at, source (visfd hoặc user, để gắn nhãn Đã mua hàng), toàn bộ nhãn khía cạnh của từng đánh giá                                                                                                                        | 404, 422                                                                                     |
| GET /aspects                      | UC04       | Công khai                      | \-                                                                                                                                                                                                                           | 200: mã, tên tiếng Việt và thứ tự hiển thị của mười khía cạnh                                                                                                                                                                                                           | \-                                                                                           |
| GET /recommendations              | UC04       | Công khai                      | aspects (ít nhất một mã), price_min, price_max, limit ≤ 20                                                                                                                                                                   | 200: sản phẩm theo thứ tự, điểm tổng hợp, câu giải thích, cờ chưa đủ dữ liệu kèm khía cạnh thiếu                                                                                                                                                                        | 422                                                                                          |
| POST /analyze                     | UC06       | Công khai, có giới hạn số lượt | text: 1–1.000 ký tự                                                                                                                                                                                                          | 200: các khía cạnh được nhắc, cực, độ tin cậy, cờ dưới ngưỡng, cờ bị cắt, cờ Đánh giá khác; tiêu đề Server-Timing ghi thời gian suy luận                                                                                                                                | 422, 429                                                                                     |
| POST /auth/register               | UC07       | Công khai                      | email, password (tối thiểu 8 ký tự), full_name                                                                                                                                                                               | 201: id, email, role = buyer                                                                                                                                                                                                                                            | 409, 422                                                                                     |
| POST /auth/login                  | UC08       | Công khai                      | email, password                                                                                                                                                                                                              | 200: access_token, expires_in, role                                                                                                                                                                                                                                     | 401                                                                                          |
| POST /auth/logout                 | UC08       | Thành viên                     | \-                                                                                                                                                                                                                           | 204                                                                                                                                                                                                                                                                     | 401                                                                                          |
| GET /auth/me                      | UC08       | Thành viên                     | \-                                                                                                                                                                                                                           | 200: id, email, full_name, role                                                                                                                                                                                                                                         | 401                                                                                          |
| GET /cart                         | UC24       | Người mua                      | \-                                                                                                                                                                                                                           | 200: các dòng (sản phẩm, hãng, số lượng, đơn giá, thành tiền, còn hàng), tạm tính                                                                                                                                                                                       | 401                                                                                          |
| POST /cart/items                  | UC24       | Người mua                      | product_id, quantity ≥ 1                                                                                                                                                                                                     | 200: giỏ hàng                                                                                                                                                                                                                                                           | 401, 404, 409, 422                                                                           |
| PATCH /cart/items/{product_id}    | UC24       | Người mua                      | quantity ≥ 1                                                                                                                                                                                                                 | 200: giỏ hàng                                                                                                                                                                                                                                                           | 401, 404, 409, 422                                                                           |
| DELETE /cart/items/{product_id}   | UC24       | Người mua                      | \-                                                                                                                                                                                                                           | 204                                                                                                                                                                                                                                                                     | 401, 404                                                                                     |
| POST /orders                      | UC25, UC26 | Người mua                      | recipient_name, phone, address, note, payment_method (cod, mock_online); items (tùy chọn): danh sách (product_id, quantity) cho Mua ngay và Đặt lại đơn hàng, khi có thì không đọc và không xóa giỏ; tiêu đề Idempotency-Key | 201: code, status, total; redirect_url = /thanh-toan/{payment_id} nếu mock_online                                                                                                                                                                                       | 401, 409 (CART_EMPTY, OUT_OF_STOCK), 422                                                     |
| GET /mock-pay/{payment_id}        | UC26       | Chủ đơn                        | \-                                                                                                                                                                                                                           | 200: mã đơn, số tiền                                                                                                                                                                                                                                                    | 401, 404                                                                                     |
| POST /mock-pay/{payment_id}       | UC26       | Chủ đơn                        | success: true hoặc false                                                                                                                                                                                                     | 200: trạng thái đơn và thanh toán                                                                                                                                                                                                                                       | 401, 404, 409 (đã xử lý)                                                                     |
| GET /me/orders                    | UC27       | Người mua                      | status, page, size                                                                                                                                                                                                           | 200: danh sách đơn (mã, ngày đặt, tổng tiền, trạng thái đơn và thanh toán, first_item_name, line_count)                                                                                                                                                                 | 401                                                                                          |
| GET /me/orders/{id}               | UC27       | Chủ đơn                        | \-                                                                                                                                                                                                                           | 200: dòng đơn kèm image_url và review_id, thông tin nhận hàng, lịch sử trạng thái kèm actor_name (Cửa hàng hoặc Bạn), refund nếu đã hoàn tiền, quyền viết đánh giá từng dòng                                                                                            | 401, 404                                                                                     |
| POST /me/orders/{id}/cancel       | UC27       | Chủ đơn                        | reason                                                                                                                                                                                                                       | 200: đơn đã hủy                                                                                                                                                                                                                                                         | 401, 404, 409 (INVALID_TRANSITION)                                                           |
| POST /order-items/{id}/review     | UC10       | Chủ đơn                        | star 1–5, content 1–1.000 ký tự                                                                                                                                                                                              | 201: review (như một dòng danh sách đánh giá, posted_at là ngày viết) và analysis (như kết quả /analyze)                                                                                                                                                                | 401, 403, 409 (ORDER_NOT_DELIVERED, ALREADY_REVIEWED), 422                                   |
| PUT /reviews/{id}/aspect-feedback | UC10       | Người viết                     | items: danh sách (aspect_code, polarity hoặc null để bỏ)                                                                                                                                                                     | 200: từng khía cạnh kèm cực đã xác nhận, cực và độ tin cậy của mô hình, cờ khác mô hình                                                                                                                                                                                 | 401, 403, 404, 409 (FEEDBACK_EXISTS), 422                                                    |
| GET /admin/orders                 | UC28       | Nhân viên bán hàng             | status, q (mã đơn), sort (waiting_longest, newest) hoặc sort_by (code, created_at, customer_name, total, status, payment) kèm order, page, size                                                                              | 200: danh sách đơn kèm customer_name, refund_pending; counts theo trạng thái và số đơn cần hoàn tiền; không gồm đơn chờ thanh toán                                                                                                                                      | 401, 403                                                                                     |
| GET /admin/orders/{id}            | UC28       | Nhân viên bán hàng             | \-                                                                                                                                                                                                                           | 200: chi tiết đơn như GET /me/orders/{id}, lịch sử kèm tên nhân viên thực hiện                                                                                                                                                                                          | 401, 403, 404                                                                                |
| PATCH /admin/orders/{id}/status   | UC28       | Nhân viên bán hàng             | to_status, note; bắt buộc có lý do khi hủy                                                                                                                                                                                   | 200: đơn sau cập nhật                                                                                                                                                                                                                                                   | 401, 403, 404, 409 (INVALID_TRANSITION), 422                                                 |
| PATCH /admin/orders/{id}/payment  | UC28       | Nhân viên bán hàng             | status = refunded, note                                                                                                                                                                                                      | 200: đơn sau cập nhật, kèm refund (actor_name, note, refunded_at)                                                                                                                                                                                                       | 401, 403, 404, 409 (INVALID_TRANSITION khi thanh toán không ở trạng thái cần hoàn tiền), 422 |

Mọi lỗi trả về cùng một cấu trúc {error: {code, message, fields}} gồm mã lỗi dạng chữ, thông điệp cho người dùng và chi tiết theo từng trường nếu có; danh mục mã lỗi ở Bảng C.2. Ý nghĩa mã trạng thái: 401 chưa đăng nhập hoặc token không hợp lệ; 403 đã đăng nhập nhưng vai trò không có quyền; 404 không tìm thấy; 409 xung đột dữ liệu như email đã tồn tại, hết hàng, chuyển trạng thái đơn không hợp lệ hoặc đánh giá trùng; 422 dữ liệu đầu vào không hợp lệ; 429 vượt giới hạn số lượt, kèm tiêu đề Retry-After. Thông điệp lỗi đăng nhập không nêu trường nào sai, đúng luồng thay thế 5a của UC08 (đăng nhập, đăng xuất). Đơn hàng của người khác trả về 404 thay vì 403, để không lộ việc mã đơn đó có tồn tại.

**Phân trang và sắp xếp.** Các danh sách nhận page (đếm từ 1) và size (mặc định 20, riêng danh sách đánh giá 10, tối đa 50), phản hồi gồm items, page, size, total. Các danh sách của nhân viên nhận thêm sort_by và order (asc, mặc định, hoặc desc): hệ thống sắp xếp trước khi chia trang, giá trị trống luôn ở cuối, cột hoặc chiều sắp xếp không hợp lệ trả 422 VALIDATION_ERROR. Cột được phép sắp xếp của từng danh sách ghi ở Bảng 5.56 và Bảng C.1.

5.3.8. Thiết kế giao diện người dùng

Giao diện được thiết kế theo sitemap ở Hình 5.9. Danh sách màn hình gồm hai mươi bảy màn hình: hai mươi ba màn hình nghiệp vụ MH-01 đến MH-23, trong đó MH-14 (gửi yêu cầu hỗ trợ), MH-19 (hàng đợi sàng lọc) và MH-20 (xử lý yêu cầu hỗ trợ) thuộc Giai đoạn 2, và bốn trang của khu mua sắm MH-24 đến MH-27: so sánh sản phẩm, sản phẩm đã lưu, liên hệ, điều khoản sử dụng. Giao diện đã được hiện thực thành ứng dụng web cho mọi màn hình Giai đoạn 1, hiện chạy trên bộ dữ liệu mẫu và chưa nối với Backend. Trong các màn hình Giai đoạn 2, trang so sánh (MH-24) và hàng đợi sàng lọc (MH-19) đã dựng giao diện, còn MH-14, MH-20 chưa dựng; hai trang đã dựng không tính vào các chức năng của Giai đoạn 1. Phụ lục D trình bày ảnh chụp ba màn hình tiêu biểu MH-02, MH-03 và MH-15. Mục này nêu ngôn ngữ thiết kế, các nguyên tắc rút ra từ yêu cầu, danh sách màn hình và các luồng trình diễn.

**Ngôn ngữ thiết kế.** Giao diện dùng hai tông xanh lam dịu và vàng sao. Xanh lam cho thanh đầu trang, nút chính, liên kết và chân trang; xanh đậm cho tiêu đề và chữ chính; nền trang trắng ngả xanh rất nhạt để các thẻ nội dung màu trắng nổi lên. Vàng sao chỉ dùng làm nền, cho banner, nhãn khen trên thẻ sản phẩm, mục đang chọn và nút mua; chữ trên nền vàng luôn dùng màu nâu đậm, không dùng vàng làm màu chữ trên nền sáng. Giá hiển thị màu đỏ. Kiểu chữ dùng họ phông Be Vietnam Pro, thiết kế riêng cho tiếng Việt, với chữ số thẳng hàng để các cột giá và tỉ lệ dễ so. Nội dung cỡ 14 px, tiêu đề trang 20–26 px; trang tác vụ như giỏ hàng, đặt hàng, đơn hàng, viết đánh giá dùng tiêu đề cỡ vừa để nội dung chính nằm ngay trong màn hình đầu, và ba bước mua hàng có một thanh tiến trình chung. Nội dung nằm trong khung rộng tối đa 1.200 px; danh mục xếp lưới năm cột trên máy tính. Ba màu ngữ nghĩa khen, chê, trung tính được tách riêng khỏi màu thương hiệu: khen màu xanh mòng két, chê màu cam, trung tính màu xám; khen và chê khác nhau cả về độ sáng nên vẫn phân biệt được khi in đen trắng. Khu quản trị của bốn vai trò nhân viên dùng chung một bố cục gồm thanh điều hướng dọc màu xanh lam đậm, mục đang chọn có vạch vàng, và vùng nội dung dạng bảng; thanh điều hướng chỉ hiện các mục của vai trò đang đăng nhập, kèm số mục đang chờ xử lý, đúng phân quyền theo ma trận RACI. Bảng D.1 liệt kê các giá trị cụ thể.

**Nguyên tắc thiết kế.**

- **Con số luôn đi kèm cỡ mẫu.** Mọi tỉ lệ khen, chê hiển thị kèm số lượt nhắc, để người mua tự đánh giá độ tin cậy (mục 5.3.6). Tỉ lệ khen từ 70% trở lên tô xanh; khía cạnh có lượt chê nhiều hơn lượt khen tô cam.

- **Chưa đủ dữ liệu khác với điểm thấp.** Khía cạnh dưới 8 lượt nhắc dùng một kiểu hiển thị riêng, không phải thanh rỗng hay số 0, để người mua không hiểu nhầm là sản phẩm bị chê. Quy ước này dùng chung cho trang sản phẩm, trang gợi ý và ma trận của bảng điều khiển.

- **Mọi con số truy vết được.** Bấm vào một khía cạnh trên biểu đồ mở phần đọc kỹ khía cạnh đó, gồm tỉ lệ khen, số lượt theo từng cực và hai đánh giá trích dẫn, đồng thời lọc sẵn danh sách đánh giá theo khía cạnh; bấm vào số lượt của một cực hoặc nút Xem mọi đánh giá thì trang cuộn xuống chính các đánh giá tạo nên con số đó (UC03 - xem đánh giá theo khía cạnh). Ở bảng điều khiển, bấm vào một ô dẫn tới chi tiết và các đánh giá liên quan (UC12 - bảng điều khiển phản hồi, UC16 - tra cứu đánh giá).

- **Không dùng màu làm tín hiệu duy nhất.** Khen, chê, trung tính có cả màu, nhãn chữ và số; cờ chê bất thường và tốt bất thường (Giai đoạn 2) có thêm ký hiệu riêng, để người không phân biệt được màu vẫn đọc được.

- **Kết quả của mô hình luôn sửa được bởi con người.** Người viết đánh giá xác nhận hoặc sửa khía cạnh ngay sau khi gửi (MH-11); chuyên viên CSKH xác nhận hoặc sửa nhãn trong hàng đợi (MH-19, Giai đoạn 2). Phần sửa được lưu tách khỏi nhãn của mô hình và chỉ ảnh hưởng tới số liệu công khai sau khi qua rà soát (mục 4.2.4).

- **Chỉ hiện thao tác hợp lệ.** Nút Hủy đơn, Viết đánh giá, các bước chuyển trạng thái của nhân viên và nút duyệt trong chu kỳ cập nhật mô hình chỉ xuất hiện khi trạng thái cho phép; phía máy chủ vẫn kiểm tra lại (mục 5.3.3).

- **Bước có hậu quả lớn luôn có xác nhận.** Hủy đơn, ngừng kinh doanh sản phẩm, khóa tài khoản, duyệt mô hình và duyệt công bố đều có bước xác nhận; hủy đơn và từ chối bình luận bắt buộc nêu lý do.

- **Thông báo lỗi theo mã lỗi của API.** Mỗi mã lỗi ở mục 5.3.7 và Phụ lục C có một thông điệp và hướng xử lý tương ứng, ví dụ hết hàng thì đưa người mua về giỏ với dòng sản phẩm được đánh dấu.

- **Giao diện như sản phẩm vận hành thật.** Màn hình không chứa chú thích kỹ thuật hay ghi chú trình diễn. Tính chất mô phỏng của danh mục và của thanh toán trực tuyến được công bố ở trang Điều khoản sử dụng của bản triển khai, trong báo cáo và data card (mục 4.1.4). Trang thanh toán vì vậy được trình bày như một trang quét mã thanh toán thông thường; hai nút Xác nhận đã thanh toán và Hủy giao dịch tương ứng hai nhánh thành công và thất bại của trang giả lập (mục 5.3.1).

- **Tương thích nhiều kích thước màn hình (NF-06 - khả năng sử dụng trên nhiều kích thước màn hình).** Bố cục một cột trên điện thoại; biểu đồ khía cạnh chuyển từ dạng cột ngang sang danh sách khi màn hình hẹp; bảng dữ liệu của khu quản trị cuộn ngang trong khung riêng.

- **Danh sách dài chia trang và sắp xếp được.** Mọi danh sách có phân trang cho chọn số dòng mỗi trang: 10, 20 hoặc 50, riêng kết quả gợi ý ở MH-03 là 5, 10 hoặc 20. Các bảng của khu nhân viên (MH-12, MH-16, MH-18, MH-21) sắp xếp được hai chiều theo từng cột, bằng cách bấm tiêu đề cột hoặc chọn ở ô Sắp xếp.

- **Tiện ích mua sắm quen thuộc.** Khu mua sắm có các tiện ích người mua đã quen ở các trang bán lẻ: ô tìm kiếm gợi ý sản phẩm ngay khi gõ và nhớ năm từ khóa vừa tìm; thanh lọc dính dưới thanh đầu trang khi cuộn; thẻ sản phẩm cho xem nhanh tỉ lệ khen từng khía cạnh khi dừng chuột; trang chi tiết có thanh mua dính đáy màn hình và xem ảnh cỡ lớn; nút Liên hệ và Lên đầu ở góc phải dưới. Trên điện thoại có thanh điều hướng dưới, được ẩn ở trang đặt hàng và thanh toán (MH-07, MH-08) để người mua tập trung hoàn tất đơn.

**Vì sao người mua không chấm điểm thẳng theo từng khía cạnh.** Nhóm đã cân nhắc thay ô nội dung tự do bằng danh sách mười khía cạnh để người mua tự chọn khen hay chê, và không chọn phương án này vì ba lý do. Thứ nhất, mô hình không còn việc gì ở UC10 (viết đánh giá), trong khi đây là điểm nối giữa mua bán và phân tích. Thứ hai, nhãn người mua tự khai và nhãn suy ra từ văn bản của UIT-ViSFD có bản chất khác nhau; trộn chung vào công thức làm mịn ở mục 5.3.6 làm số liệu khó diễn giải, và người đang hài lòng thường chọn khen ở mọi khía cạnh. Thứ ba, không có câu chữ để trích dẫn thì nguyên tắc mọi con số truy vết được bị yếu đi. Thiết kế được chọn giữ văn bản làm nguồn chính và thêm hai lớp hỗ trợ: trong lúc viết, hàng chip khía cạnh gợi ý người mua nên nhắc tới điều gì; sau khi gửi, người mua thấy các khía cạnh hệ thống nhận ra và có thể xác nhận hoặc sửa. Bước xác nhận không bắt buộc và không làm thay đổi ngay số liệu công khai.

***Bảng 5.57.** Danh sách màn hình*

| **Mã** | **Màn hình**                         | **Vai trò**                          | **Use case**                 | **Thành phần chính**                                                                                                                                                                                                                                                                                                                                                                                        | **Trạng thái cần thiết kế riêng**                                                                       |
|--------|--------------------------------------|--------------------------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| MH-01  | Trang chủ và danh mục                | Mọi vai trò                          | UC01, UC04                   | Ô tìm kiếm có gợi ý; menu Danh mục theo ngành hàng; banner gợi ý theo nhu cầu, mỗi nhu cầu ba máy có điểm cao nhất; bảng xếp hạng Pin, Camera, Hiệu năng; kệ “Gợi ý theo túi tiền” theo mức giá; bộ lọc hãng, khoảng giá dính dưới thanh đầu trang; sắp xếp; thẻ sản phẩm gồm ảnh, tên, giá, số sao, số đánh giá, khía cạnh được khen nhiều và ngăn xem nhanh khía cạnh; phân trang, chọn số dòng mỗi trang | Không có kết quả: gợi ý bỏ bớt bộ lọc                                                                   |
| MH-02  | Chi tiết sản phẩm                    | Mọi vai trò                          | UC02, UC03, UC24, UC25, UC05 | Ảnh kèm xem ảnh cỡ lớn, giá, thông số, số lượng còn; nút Thêm vào giỏ, Mua ngay, Lưu, So sánh; thanh mua dính đáy; biểu đồ mười khía cạnh kèm số lượt nhắc; phần đọc kỹ khía cạnh đang chọn với tỉ lệ khen, số lượt từng cực và hai đánh giá trích dẫn; danh sách đánh giá lọc theo khía cạnh và cực, nhãn Đã mua hàng; mục Phản hồi về dịch vụ                                                             | Khía cạnh chưa đủ dữ liệu; sản phẩm mới chưa có đánh giá; hết hàng                                      |
| MH-03  | Gợi ý theo khía cạnh                 | Mọi vai trò                          | UC04                         | Chọn khía cạnh ưu tiên, khoảng giá; danh sách xếp hạng kèm điểm phù hợp và câu giải thích; vị trí dành cho sản phẩm mới; chia trang kết quả, chọn 5, 10 hoặc 20 sản phẩm mỗi trang                                                                                                                                                                                                                          | Chưa chọn khía cạnh; sản phẩm chưa đủ dữ liệu; khoảng giá không có sản phẩm                             |
| MH-04  | Phân tích tức thời                   | Mọi vai trò                          | UC06                         | Ô nhập có bộ đếm 1.000 ký tự, văn bản mẫu; kết quả từng khía cạnh với cực và độ tin cậy; khía cạnh không được nhắc                                                                                                                                                                                                                                                                                          | Văn bản không hợp lệ; vượt giới hạn số lượt; kết quả chưa chắc chắn; không có khía cạnh; văn bản bị cắt |
| MH-05  | Đăng ký, đăng nhập                   | Khách vãng lai, Thành viên           | UC07, UC08                   | Biểu mẫu email, mật khẩu, họ tên; chuyển qua lại giữa đăng nhập và đăng ký                                                                                                                                                                                                                                                                                                                                  | Lỗi theo trường; sai thông tin đăng nhập                                                                |
| MH-06  | Giỏ hàng                             | Người mua                            | UC24                         | Thanh tiến trình ba bước; các dòng sản phẩm, tăng giảm số lượng, xóa; tạm tính; nút Đặt hàng                                                                                                                                                                                                                                                                                                                | Giỏ rỗng; dòng hết hàng hoặc ngừng bán, khóa nút Đặt hàng                                               |
| MH-07  | Đặt hàng                             | Người mua                            | UC25                         | Thanh tiến trình; thông tin người nhận; chọn COD hoặc thanh toán trực tuyến; tóm tắt đơn và phí giao                                                                                                                                                                                                                                                                                                        | Lỗi theo trường; hết hàng lúc đặt                                                                       |
| MH-08  | Thanh toán trực tuyến                | Người mua                            | UC26                         | Thanh tiến trình; mã QR, số tiền, nội dung chuyển khoản; tóm tắt đơn; nút Xác nhận đã thanh toán và Hủy giao dịch                                                                                                                                                                                                                                                                                           | Đơn đã thanh toán                                                                                       |
| MH-09  | Kết quả đặt hàng                     | Người mua                            | UC25, UC26                   | Mã đơn, trạng thái đơn và thanh toán, tổng tiền, liên kết tới đơn hàng; nút Thanh toán ngay khi đơn còn chờ thanh toán; nút Đặt lại đơn hàng khi thanh toán thất bại                                                                                                                                                                                                                                        | Thanh toán thất bại, đơn đã hủy                                                                         |
| MH-10  | Đơn hàng của tôi                     | Người mua                            | UC27                         | Danh sách đơn lọc theo trạng thái; chi tiết đơn với dòng thời gian trạng thái; nút Hủy đơn có bước xác nhận; nút Viết đánh giá từng dòng; nút Thanh toán ngay cho đơn chờ thanh toán; tình trạng hoàn tiền của đơn đã hủy                                                                                                                                                                                   | Đơn không còn hủy được; đơn đã hủy kèm lý do; dòng đã đánh giá                                          |
| MH-11  | Viết đánh giá                        | Người mua                            | UC10                         | Thẻ sản phẩm của dòng đơn; chọn số sao; chip khía cạnh gợi ý khi viết; ô nội dung; sau khi gửi: danh sách khía cạnh hệ thống nhận ra, mỗi khía cạnh chọn lại được Khen, Trung tính, Chê hoặc bỏ, thêm được khía cạnh bị bỏ sót; nút Xác nhận và Bỏ qua                                                                                                                                                      | Không nhận ra khía cạnh nào; hoàn tất                                                                   |
| MH-12  | Bán hàng: danh sách đơn              | Nhân viên bán hàng                   | UC28                         | Thẻ đếm theo trạng thái và số đơn cần hoàn tiền; bảng đơn lọc theo trạng thái, tìm theo mã, sắp theo thời gian chờ; nhãn cần hoàn tiền; sắp xếp hai chiều theo từng cột; phân trang, chọn số dòng mỗi trang                                                                                                                                                                                                 | Không có đơn chờ xử lý                                                                                  |
| MH-13  | Bán hàng: chi tiết đơn               | Nhân viên bán hàng                   | UC28                         | Thông tin nhận hàng, dòng đơn, thanh toán, lịch sử; nút bước tiếp theo hợp lệ; hủy đơn bắt buộc nhập lý do; ghi nhận đã thu tiền COD khi giao; đánh dấu cần hoàn tiền khi hủy đơn đã thanh toán; nút Đánh dấu đã hoàn tiền với ghi chú bắt buộc, sau đó hiện người và ngày hoàn tiền                                                                                                                        | Đơn COD; đơn vừa được người khác cập nhật; đơn đã hoàn tiền                                             |
| MH-14  | Gửi yêu cầu hỗ trợ                   | Người mua                            | UC11                         | Chọn đơn và sản phẩm liên quan, chủ đề, mô tả, email nhận phản hồi; danh sách yêu cầu của tôi                                                                                                                                                                                                                                                                                                               | Đã gửi: mã yêu cầu và thông báo đã gửi xác nhận                                                         |
| MH-15  | Ngành hàng: tổng quan phản hồi       | Quản lý ngành hàng                   | UC12, UC13, UC14             | Bộ lọc thời gian, hãng; thẻ chỉ số; ma trận điểm chê theo sản phẩm và khía cạnh; chi tiết ô được chọn với phân bố khen, chê, trung vị. Bản đầy đủ thêm cảnh báo chê bất thường và tốt bất thường theo mẫu khuyến nghị ở mục 5.3.6, hàng rào IQR và kết xuất CSV, PDF (UC13, UC14)                                                                                                                           | Ô dưới 8 lượt nhắc                                                                                      |
| MH-16  | Ngành hàng: sản phẩm và tồn kho      | Quản lý ngành hàng                   | UC15                         | Bảng sản phẩm với giá, tồn kho, số sao, trạng thái; lọc theo hãng, sắp hết, hết hàng, ngừng kinh doanh; nút sửa và điều chỉnh tồn; sắp xếp theo cột, chọn số dòng mỗi trang                                                                                                                                                                                                                                 | Không có sản phẩm khớp bộ lọc                                                                           |
| MH-17  | Ngành hàng: hồ sơ sản phẩm           | Quản lý ngành hàng                   | UC15                         | Thông tin cơ bản, ảnh, thông số; khung tồn kho với loại điều chỉnh, số lượng, ghi chú và lịch sử thay đổi; tóm tắt phản hồi khách hàng; ngừng kinh doanh có bước xác nhận                                                                                                                                                                                                                                   | Thêm sản phẩm mới: nhãn sản phẩm mới, điểm khởi đầu theo mức trung bình                                 |
| MH-18  | CSKH: tra cứu đánh giá               | Chuyên viên CSKH, Quản lý ngành hàng | UC16                         | Lọc theo từ khóa, sản phẩm, khía cạnh, cực, độ tin cậy, nguồn; đánh giá kèm nhãn và độ tin cậy, đánh dấu nhãn dưới ngưỡng; tóm tắt đơn liên quan, không gồm thông tin nhận hàng; sắp xếp hai chiều theo từng cột; chọn số dòng mỗi trang                                                                                                                                                                    | Không có kết quả                                                                                        |
| MH-19  | CSKH: hàng đợi sàng lọc              | Chuyên viên CSKH                     | UC17                         | Ba nhóm: nhãn chờ xác nhận (gồm nhãn người viết đã sửa), nội dung bị gắn cờ, không liên quan; danh sách xếp theo rủi ro; nhãn của mô hình và chọn lại cực; đối tượng phản hồi; bốn thao tác duyệt, sửa rồi duyệt, chuyển bộ phận, từ chối kèm lý do; ba trạng thái cần xử lý, đang xử lý, đã xử lý; nhận xử lý, trả lại hàng đợi, nhận thay khi người giữ quá 1 tiếng. Giao diện đã dựng                    | Hết mục trong nhóm                                                                                      |
| MH-20  | CSKH: xử lý yêu cầu hỗ trợ           | Chuyên viên CSKH                     | UC18                         | Danh sách lọc theo trạng thái, khía cạnh; khách, đơn, nội dung, khía cạnh tự gắn; đánh giá cùng khía cạnh; chọn cá biệt hoặc lặp lại; soạn phản hồi từ mẫu; đóng yêu cầu; lịch sử                                                                                                                                                                                                                           | Không có yêu cầu ở trạng thái đang lọc                                                                  |
| MH-21  | Hệ thống: tài khoản và phân quyền    | Quản trị hệ thống                    | UC19                         | Bảng tài khoản lọc theo vai trò; tạo tài khoản nhân viên với mật khẩu ban đầu; khóa, mở khóa, đổi vai trò; nhật ký thao tác; sắp xếp hai chiều theo từng cột; chọn số dòng mỗi trang                                                                                                                                                                                                                        | Không thao tác được trên tài khoản của chính mình                                                       |
| MH-22  | Hệ thống: mô hình phân tích          | Quản trị hệ thống                    | UC20                         | Phiên bản đang hoạt động; biểu đồ chỉ số theo dõi qua các lượt batch, kèm giá trị nền và ngưỡng; F1 theo khía cạnh; tham số T, τ, C; số đánh giá có phần người viết sửa so với mốc bắt đầu chu kỳ kế tiếp; bảng phiên bản                                                                                                                                                                                   | Chỉ số có cờ vượt ngưỡng được tô màu cảnh báo; lượt dưới cỡ mẫu tối thiểu ghi “chưa đủ mẫu”             |
| MH-23  | Hệ thống: phân tích lại và phê duyệt | Quản trị hệ thống                    | UC21, UC22, UC23             | Chạy phân tích ngay; đặt lịch chạy (bật, chu kỳ theo ngày, giờ chạy); tiến trình bốn bước của chu kỳ cập nhật; điểm duyệt 1 so sánh chỉ số; tiến độ chạy lại; điểm duyệt 2 với báo cáo khác biệt, mẫu đảo cực và xác nhận đã kiểm tay; lịch sử lượt chạy                                                                                                                                                    | Chờ duyệt mô hình; đang chạy lại; chờ duyệt công bố; đã công bố                                         |
| MH-24  | So sánh sản phẩm                     | Mọi vai trò                          | UC05                         | Giao diện đã dựng. Tối đa ba sản phẩm thành cột: ảnh, giá, số sao, tồn kho, thông số, tùy chọn chỉ hiện thông số khác nhau; điểm, tỉ lệ khen và số lượt nhắc ở mười khía cạnh, đánh dấu sản phẩm cao nhất; thanh so sánh ở cuối màn hình                                                                                                                                                                    | Chưa chọn sản phẩm nào; đã đủ ba sản phẩm; khía cạnh chưa đủ dữ liệu                                    |
| MH-25  | Sản phẩm đã lưu                      | Mọi vai trò                          | UC02                         | Lưới thẻ sản phẩm đã lưu, tối đa 50, giữ trên trình duyệt; bỏ lưu từng sản phẩm; thêm vào giỏ                                                                                                                                                                                                                                                                                                               | Chưa lưu sản phẩm nào                                                                                   |
| MH-26  | Liên hệ                              | Mọi vai trò                          | \-                           | Đường dây nóng, Zalo, email của cửa hàng; bốn cam kết bán hàng                                                                                                                                                                                                                                                                                                                                              | \-                                                                                                      |
| MH-27  | Điều khoản sử dụng                   | Mọi vai trò                          | \-                           | Tính chất mô phỏng của danh mục, thanh toán trực tuyến và thông tin liên hệ; nguồn ảnh sản phẩm; chính sách đổi trả, bảo hành                                                                                                                                                                                                                                                                               | \-                                                                                                      |

**Luồng trình diễn chính.** Luồng dùng khi báo cáo đi qua đủ hai nửa của hệ thống: người mua chọn khía cạnh ưu tiên ở MH-03 (gợi ý theo khía cạnh), xem chi tiết và đánh giá theo khía cạnh ở MH-02, thêm vào giỏ ở MH-06 (giỏ hàng), đặt hàng ở MH-07 và thanh toán ở MH-08; nhân viên bán hàng xác nhận và chuyển đơn tới đã giao ở MH-13 (chi tiết đơn); người mua viết đánh giá ở MH-11, thấy ngay các khía cạnh hệ thống nhận ra và sửa một khía cạnh chưa đúng.

**Luồng trình diễn khu quản trị.** Nối tiếp luồng chính: quản lý ngành hàng xem ma trận điểm chê ở MH-15 (tổng quan phản hồi), khoan sâu vào khía cạnh bị chê nhiều và đọc các đánh giá liên quan ở MH-18 (tra cứu đánh giá); quản trị hệ thống duyệt mô hình mới và công bố lượt chạy lại sau khi xem báo cáo khác biệt ở MH-23 (phân tích lại và phê duyệt).

**Trong ứng dụng web, các màn hình được liên kết với nhau theo đúng các luồng này. Phần lớn màn hình có tương tác thật để minh họa cơ chế, ví dụ MH-03 xếp hạng lại ngay khi bật hoặc tắt một khía cạnh, MH-11 cho chọn lại cực của từng khía cạnh, MH-13 chỉ hiện bước chuyển hợp lệ tiếp theo, MH-15 hiện chi tiết của ô vừa chọn, MH-23 khóa nút duyệt công bố cho tới khi xác nhận đã kiểm mẫu. Các trạng thái ở cột cuối Bảng 5.57 là trạng thái thật của màn hình, xuất hiện khi dữ liệu rơi vào trường hợp tương ứng.**

Số liệu hiển thị trên giao diện, gồm giá, số sao, số lượt nhắc, điểm chê trên bảng điều khiển và các chỉ số mô hình ở MH-22, MH-23, là dữ liệu minh họa. Ở bản bảng điều khiển của Giai đoạn 2, cờ tốt bất thường của iPhone 7 Plus lấy theo Bảng 5.48; cảnh báo chê bất thường được minh họa trên một sản phẩm Nhóm B, vì theo mục 5.3.6 không dòng máy nào của Nhóm A bị gắn cờ này. *Khi nối Backend, MH-22 và MH-23 đọc chỉ số thật của Chương 7. \[CẦN BỔ SUNG\] Ảnh ở Phụ lục D chụp sau khi dữ liệu mẫu của giao diện dùng đúng danh mục ở mục 5.2.6: tên và giá tám máy Nhóm A, hai mươi hai sản phẩm Nhóm B của sáu hãng hư cấu.*

5.3.9. Thiết kế test case

Test case được thiết kế cho mười chín chức năng của Giai đoạn 1, chia thành năm nhóm. Dữ liệu kiểm thử là một bộ dữ liệu mẫu nạp sẵn có số liệu biết trước, tách khỏi dữ liệu thật, để kết quả mong đợi tính được bằng tay. Các con số ở TC-11 (điểm làm mịn của năm bộ số liệu Pin) và TC-12 (sản phẩm nhiều lượt khen xếp trên sản phẩm một lượt khen) lấy từ Bảng 5.47 với P_global của khía cạnh Pin là 56,24% và C = 8.

***Bảng 5.58.** Test case nhóm mua sắm: duyệt sản phẩm và xem đánh giá*

| **Mã** | **Chức năng** | **Điều kiện đầu vào**                          | **Các bước**                                                      | **Kết quả mong đợi**                                                                     |
|--------|---------------|------------------------------------------------|-------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| TC-01  | C1            | Danh mục mẫu có sản phẩm tên chứa “A51”        | Gọi GET /products?q=A51                                           | Danh sách chỉ gồm sản phẩm có tên chứa “A51”                                             |
| TC-02  | C1            | Danh mục mẫu nhiều hãng, nhiều mức giá         | Lọc brand_id của Samsung, price_max = 8.000.000, sort = price_asc | Mọi sản phẩm là Samsung, giá không quá 8.000.000, sắp xếp giá tăng dần                   |
| TC-03  | C1            | Không sản phẩm nào thỏa điều kiện              | Lọc price_max = 1.000                                             | 200 với danh sách rỗng; giao diện báo không tìm thấy và gợi ý bỏ bớt bộ lọc              |
| TC-04  | C1            | Có 60 sản phẩm                                 | Gọi với size = 50, rồi page = 2                                   | Trang 1 có 50 mục, trang 2 có 10 mục, total = 60; size = 51 trả về 422                   |
| TC-05  | C2            | Sản phẩm mẫu đã có thống kê                    | Mở trang chi tiết                                                 | Hiển thị đủ mười khía cạnh, mỗi khía cạnh có tỉ lệ khen, chê, trung tính và số lượt nhắc |
| TC-06  | C2            | Khía cạnh Màn hình của sản phẩm có 4 lượt nhắc | Mở trang chi tiết                                                 | Khía cạnh Màn hình hiện “chưa đủ dữ liệu thống kê” và số 4, không hiện tỉ lệ             |
| TC-07  | C2            | Sản phẩm chưa có đánh giá nào                  | Mở trang chi tiết                                                 | Hiện trạng thái sản phẩm mới; không có lỗi chia cho không                                |
| TC-08  | C2            | Mã sản phẩm không tồn tại                      | Gọi GET /products/999999                                          | 404                                                                                      |
| TC-09  | C3            | Sản phẩm có đánh giá chê Pin và khen Pin       | Chọn khía cạnh Pin, cực chê                                       | Chỉ hiện các đánh giá có nhãn Pin tiêu cực, kèm số sao và toàn bộ nhãn                   |
| TC-10  | C3            | Không có đánh giá khen Lưu trữ                 | Chọn Lưu trữ, cực khen                                            | Thông báo không có đánh giá phù hợp; bộ lọc được giữ nguyên                              |

***Bảng 5.59.** Test case nhóm gợi ý theo khía cạnh*

| **Mã** | **Chức năng**      | **Điều kiện đầu vào**                                                         | **Các bước**                                     | **Kết quả mong đợi**                                                              |
|--------|--------------------|-------------------------------------------------------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------|
| TC-11  | C4, ScoringService | Năm bộ số liệu Pin: 0/0, 1/1, 19/20, 95/100, 282/500 lượt khen trên lượt nhắc | Gọi smoothed() cho từng bộ                       | Lần lượt 56,2%; 61,1%; 83,9%; 92,1%; 56,4%, sai lệch không quá 0,1 điểm %         |
| TC-12  | C4                 | Sản phẩm X có 95/100 lượt khen Pin; sản phẩm Y có 1/1                         | Gọi GET /recommendations?aspects=BATTERY         | X xếp trên Y; Y được gắn cờ chưa đủ dữ liệu                                       |
| TC-13  | C4                 | Chọn Pin và Camera; sản phẩm có điểm làm mịn 0,80 và 0,60                     | Gọi gợi ý                                        | Điểm tổng hợp của sản phẩm là 0,70                                                |
| TC-14  | C4                 | Sản phẩm đủ dữ liệu ở Pin                                                     | Gọi gợi ý với Pin                                | Câu giải thích nêu tỉ lệ khen Pin và số lượt nhắc khớp với bảng thống kê          |
| TC-15  | C4                 | Không chọn khía cạnh nào                                                      | Gọi GET /recommendations không có aspects        | 422; giao diện yêu cầu chọn ít nhất một khía cạnh                                 |
| TC-16  | C4                 | Khoảng giá không có sản phẩm                                                  | Gọi gợi ý với price_max = 1.000                  | Danh sách rỗng; giao diện gợi ý nới khoảng giá                                    |
| TC-66  | C4                 | Chọn Pin và Lưu trữ; sản phẩm đủ dữ liệu ở Pin, Lưu trữ chỉ có 3 lượt nhắc    | Gọi GET /recommendations?aspects=BATTERY,STORAGE | Sản phẩm được gắn cờ chưa đủ dữ liệu; câu giải thích nêu Lưu trữ kèm số lượt nhắc |

***Bảng 5.60.** Test case nhóm phân tích và tài khoản*

| **Mã** | **Chức năng** | **Điều kiện đầu vào**                           | **Các bước**                                      | **Kết quả mong đợi**                                                                                                        |
|--------|---------------|-------------------------------------------------|---------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| TC-17  | A1, A2        | Văn bản “pin trâu, camera chụp mờ”              | Gọi POST /analyze                                 | Trả về Pin tích cực và Camera tiêu cực, mỗi khía cạnh có độ tin cậy từ 0 đến 1. Đây là kiểm thử chấp nhận phụ thuộc mô hình |
| TC-18  | A2            | Văn bản rỗng, hoặc dài 1.001 ký tự              | Gọi POST /analyze                                 | 422 với mã lỗi TEXT_INVALID; mô hình không được gọi                                                                         |
| TC-19  | A2            | Giới hạn 10 lượt mỗi phút                       | Gửi 11 yêu cầu trong một phút từ cùng địa chỉ     | Yêu cầu thứ 11 nhận 429 kèm Retry-After                                                                                     |
| TC-20  | A2            | Văn bản “xin chào shop”                         | Gọi POST /analyze                                 | Danh sách khía cạnh rỗng; giao diện báo không nhắc tới khía cạnh được hỗ trợ                                                |
| TC-21  | A2            | Đếm số dòng bảng reviews trước khi gọi          | Gọi POST /analyze với văn bản bất kỳ              | Số dòng bảng reviews không đổi                                                                                              |
| TC-22  | A1            | Văn bản dài hơn 160 token sau mã hóa            | Gọi POST /analyze                                 | Kết quả có cờ bị cắt bằng đúng                                                                                              |
| TC-23  | A1 (batch)    | Bộ dữ liệu mẫu 200 đánh giá; một số nhãn dưới τ | Chạy lệnh phân tích theo batch                    | analysis_results có đúng 200 dòng cho lượt chạy; thống kê không tính các nhãn dưới τ                                        |
| TC-24  | S1            | Email chưa đăng ký                              | Đăng ký với email, mật khẩu 8 ký tự, họ tên       | 201, vai trò buyer; password_hash khác chuỗi mật khẩu gốc                                                                   |
| TC-25  | S1            | Email đã tồn tại                                | Đăng ký lại cùng email                            | 409                                                                                                                         |
| TC-26  | S1            | Tài khoản đã có                                 | Đăng nhập sai mật khẩu; rồi sai email             | Cả hai trả 401 với cùng một thông điệp                                                                                      |
| TC-27  | S1            | Đã đăng nhập                                    | Đăng xuất, rồi dùng lại token cũ gọi GET /auth/me | 401                                                                                                                         |
| TC-28  | S1, NF-04     | Không gửi token                                 | Gọi GET /auth/me                                  | 401                                                                                                                         |

***Bảng 5.61.** Test case nhóm mua bán và đánh giá sau mua*

| **Mã** | **Chức năng**  | **Điều kiện đầu vào**                                                 | **Các bước**                                                                                     | **Kết quả mong đợi**                                                                                        |
|--------|----------------|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| TC-29  | C8             | Sản phẩm còn 5 chiếc                                                  | Thêm 2 vào giỏ; rồi thêm tiếp 4                                                                  | Lần đầu 200, giỏ có 2; lần sau 409 vì tổng 6 vượt tồn kho                                                   |
| TC-30  | C8, NF-04      | Chưa đăng nhập                                                        | Gọi POST /cart/items                                                                             | 401                                                                                                         |
| TC-31  | C9             | Giỏ có hai sản phẩm đủ hàng; chọn COD                                 | Gọi POST /orders                                                                                 | 201, đơn ở chờ xác nhận; tồn kho mỗi sản phẩm giảm đúng số lượng; giỏ rỗng; dòng đơn lưu đơn giá lúc đặt    |
| TC-32  | C9             | Giỏ rỗng                                                              | Gọi POST /orders                                                                                 | 409 với mã CART_EMPTY                                                                                       |
| TC-33  | C9, NF-07      | Sản phẩm còn 1 chiếc, có trong giỏ của hai người mua                  | Gửi đồng thời hai POST /orders                                                                   | Đúng một yêu cầu 201, yêu cầu còn lại 409 OUT_OF_STOCK; tồn kho bằng 0, không âm                            |
| TC-34  | C9, NF-07      | Giỏ hợp lệ                                                            | Gửi hai lần POST /orders với cùng Idempotency-Key                                                | Chỉ một đơn được tạo; lần thứ hai trả về đơn đã có; tồn kho chỉ bị trừ một lần                              |
| TC-35  | C10            | Đơn mock_online ở chờ thanh toán                                      | Gọi POST /mock-pay/{id} với success = true                                                       | Đơn sang chờ xác nhận; bản ghi thanh toán chuyển succeeded                                                  |
| TC-36  | C10            | Như TC-35                                                             | Gọi với success = false                                                                          | Đơn sang đã hủy; thanh toán failed; tồn kho hoàn lại đúng số lượng                                          |
| TC-37  | C10, NF-07     | Thanh toán đã thành công                                              | Gọi lại POST /mock-pay/{id}                                                                      | 409; vẫn chỉ có một bản ghi thanh toán succeeded cho đơn                                                    |
| TC-38  | C11            | Đơn ở chờ xác nhận                                                    | Gọi POST /me/orders/{id}/cancel                                                                  | Đơn sang đã hủy; tồn kho hoàn lại; lịch sử trạng thái có thêm một dòng                                      |
| TC-39  | C11            | Đơn đã xác nhận                                                       | Người mua gọi hủy đơn                                                                            | 409 với mã INVALID_TRANSITION; trạng thái giữ nguyên                                                        |
| TC-40  | C11, NF-04     | Đơn của người mua khác                                                | Gọi GET /me/orders/{id}                                                                          | 404                                                                                                         |
| TC-41  | B7             | Đơn ở chờ xác nhận                                                    | Nhân viên chuyển thẳng sang đã giao                                                              | 409 với mã INVALID_TRANSITION                                                                               |
| TC-42  | B7             | Đơn COD đang giao                                                     | Nhân viên chuyển sang đã giao                                                                    | 200; bản ghi thanh toán COD chuyển succeeded; các dòng đơn mở quyền viết đánh giá                           |
| TC-43  | B7, NF-04      | Đăng nhập bằng tài khoản người mua                                    | Gọi PATCH /admin/orders/{id}/status                                                              | 403                                                                                                         |
| TC-44  | C6, A1         | Dòng đơn của đơn đã giao, chưa có đánh giá                            | Gọi POST /order-items/{id}/review                                                                | 201; đánh giá có source = user và order_item_id đúng; phản hồi có kết quả phân tích                         |
| TC-45  | C6             | Đơn đang giao                                                         | Viết đánh giá cho một dòng đơn                                                                   | 409 với mã ORDER_NOT_DELIVERED                                                                              |
| TC-46  | C6             | Dòng đơn đã được đánh giá                                             | Gửi đánh giá lần thứ hai                                                                         | 409 với mã ALREADY_REVIEWED                                                                                 |
| TC-47  | C6, A1 (batch) | Một đánh giá mới vừa được gửi ở TC-44                                 | Chạy lượt phân tích theo batch                                                                   | Đánh giá có trong analysis_results của lượt mới; số lượt nhắc khía cạnh của sản phẩm tăng tương ứng         |
| TC-64  | C9             | Giỏ có sản phẩm A; sản phẩm B còn hàng                                | Gọi POST /orders với items gồm một chiếc B (Mua ngay)                                            | 201; đơn chỉ gồm B; tồn kho B giảm 1; giỏ vẫn còn A                                                         |
| TC-65  | B7             | Đơn mock_online đã thanh toán rồi bị hủy, thanh toán ở refund_pending | Nhân viên gọi PATCH /admin/orders/{id}/payment với status = refunded và ghi chú; gọi lại lần hai | Lần đầu 200, thanh toán sang refunded, có refunded_by và refunded_at; lần hai 409 với mã INVALID_TRANSITION |

***Bảng 5.62.** Test case nhóm quản trị*

| **Mã** | **Chức năng** | **Điều kiện đầu vào**                                                                                                                                                                                    | **Các bước**                                                               | **Kết quả mong đợi**                                                                                                                             |
|--------|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| TC-48  | C6            | Đánh giá vừa gửi ở TC-44; mô hình nhận Hiệu năng chê                                                                                                                                                     | Gọi PUT /reviews/{id}/aspect-feedback: Hiệu năng trung tính, thêm Pin khen | 200; review_aspect_feedback có hai dòng; aspect_sentiments của đánh giá không đổi; khía cạnh Hiệu năng được đánh dấu người viết sửa khác mô hình |
| TC-49  | C6            | Đã gửi phần xác nhận ở TC-48                                                                                                                                                                             | Gửi lần thứ hai                                                            | 409 với mã FEEDBACK_EXISTS                                                                                                                       |
| TC-50  | B1            | Lượt công bố của bộ dữ liệu mẫu, số liệu biết trước                                                                                                                                                      | Gọi GET /dashboard/aspects                                                 | Điểm chê đã làm mịn của từng ô khớp số tính tay; ô dưới 8 lượt nhắc có enough_data bằng sai                                                      |
| TC-51  | B6            | Sản phẩm đang bán, có trong giỏ của một người mua                                                                                                                                                        | Ngừng kinh doanh sản phẩm                                                  | Sản phẩm không còn trong GET /products; dòng giỏ được đánh dấu ngừng bán; đơn cũ có sản phẩm này không đổi                                       |
| TC-52  | B8            | Tồn kho bằng 3                                                                                                                                                                                           | Ghi nhận hư hỏng 5 chiếc                                                   | 409 với mã NEGATIVE_STOCK; tồn kho giữ 3; không có dòng lịch sử mới                                                                              |
| TC-53  | B8            | Tồn kho bằng 12                                                                                                                                                                                          | Ghi nhận nhập hàng 10 chiếc                                                | Tồn kho bằng 22; lịch sử tồn kho có một dòng nhập hàng +10 kèm người thực hiện                                                                   |
| TC-54  | B2            | Bộ dữ liệu mẫu                                                                                                                                                                                           | Gọi GET /reviews/search?aspect=BATTERY&polarity=negative&below_tau=true    | Chỉ trả về đánh giá có nhãn Pin tiêu cực dưới ngưỡng τ                                                                                           |
| TC-55  | S2            | Tài khoản nhân viên đang có phiên đăng nhập                                                                                                                                                              | Quản trị viên khóa tài khoản đó                                            | Token cũ trả 401; đăng nhập lại trả 401; nhật ký thao tác có một dòng                                                                            |
| TC-56  | S2, NF-04     | Đăng nhập bằng tài khoản CSKH                                                                                                                                                                            | Gọi GET /admin/users                                                       | 403                                                                                                                                              |
| TC-57  | S5            | Có một mô hình ứng viên                                                                                                                                                                                  | Gọi POST /admin/models/{id}/approve                                        | Ứng viên thành đang hoạt động, mô hình cũ ngừng dùng; một lượt chạy lại toàn bộ được tạo; GET /products/{id}/aspects vẫn trả số liệu của lượt cũ |
| TC-58  | S5            | Lượt chờ công bố có tỉ lệ đảo cực vượt ngưỡng, chưa xác nhận kiểm mẫu                                                                                                                                    | Gọi POST /admin/runs/{id}/publish                                          | 409 với mã SAMPLE_CHECK_REQUIRED; trạng thái giữ nguyên                                                                                          |
| TC-59  | S5            | Như TC-58, đã xác nhận kiểm mẫu                                                                                                                                                                          | Gọi lại duyệt công bố                                                      | Lượt mới đã công bố, lượt cũ đã thay thế; GET /products/{id}/aspects trả số liệu của lượt mới                                                    |
| TC-60  | S2            | Nền của author_correction_rate là 10%; lượt theo lịch trước đã bật cờ chỉ số này; lượt mới có 300 khía cạnh do mô hình gán cho đánh giá của người dùng, trong đó 60 khía cạnh bị người viết sửa          | Lượt batch kết thúc; gọi GET /admin/models/{id}/monitoring                 | run_metrics có dòng author_correction_rate với value 0,20, threshold 0,15, flagged = true; phản hồi trả dòng này kèm cờ                          |
| TC-61  | S2            | Phân phối mốc của Pin (không đề cập, khen, chê, trung tính) là (0,60; 0,25; 0,10; 0,05); lượt mới có 1.000 đánh giá, phân phối Pin là (0,40; 0,30; 0,20; 0,10); chín khía cạnh còn lại giữ phân phối mốc | Lượt batch kết thúc                                                        | prediction_psi = 0,194, sai lệch không quá 0,001; flagged = false vì chưa vượt 0,25                                                              |
| TC-62  | S5            | Có một lượt chạy lại toàn bộ đang chờ công bố; lịch chạy đã đến hạn                                                                                                                                      | Tác vụ nền xét lịch; sau đó gọi POST /admin/runs với scope = new           | Không tạo lượt theo lịch; audit_logs có một dòng batch.schedule_skipped; lần chạy kế tiếp lùi một chu kỳ; POST trả 409 với mã PUBLISH_PENDING    |
| TC-63  | S5            | Quản trị viên đã đăng nhập; lịch đang tắt                                                                                                                                                                | Gọi PUT /admin/runs/schedule với interval_days = 0                         | 422; lịch giữ nguyên; audit_logs không có dòng mới                                                                                               |

5.3.10. Chính sách đối với xử lý của hệ thống và các bên thứ ba

**Thư viện và mô hình bên thứ ba.** Hệ thống sử dụng mô hình PhoBERT \[7\], các thư viện xử lý ngôn ngữ tiếng Việt, và các thư viện mã nguồn mở khác. Nhóm rà soát giấy phép của từng thành phần và chỉ sử dụng các thành phần cho phép dùng trong mục đích nghiên cứu và học thuật. Riêng PhoBERT-base-v2 dùng giấy phép AGPL-3.0: nếu hệ thống được cung cấp công khai dưới dạng dịch vụ mạng thì mã nguồn hệ thống phải được công bố theo cùng giấy phép; phương án thay thế là PhoBERT-base bản gốc với giấy phép MIT. Danh sách đầy đủ kèm giấy phép được liệt kê ở phụ lục.

**Dữ liệu người dùng.** Hệ thống lưu trữ tài khoản người dùng; các tiêu chí ưu tiên của người mua chỉ được lưu khi người mua đồng ý (mục 4.1.4). Thông tin này chỉ dùng trong phạm vi hệ thống, không chia sẻ với bên thứ ba. Mật khẩu được lưu dưới dạng băm, không lưu dạng rõ.

**Không gửi dữ liệu ra dịch vụ ngoài.** Toàn bộ quá trình phân tích diễn ra cục bộ trên hạ tầng của hệ thống. Hệ thống không gửi nội dung đánh giá hay dữ liệu người dùng tới bất kỳ dịch vụ bên ngoài nào.

**Ghi nhận công cụ hỗ trợ.** Nhóm có sử dụng công cụ trí tuệ nhân tạo trong quá trình soạn thảo tài liệu và rà soát mã nguồn. Các phần có sự hỗ trợ này được ghi nhận cụ thể tại Phụ lục F.

5.4. Kết chương

Chương này đã trình bày phân tích quy trình nghiệp vụ, mô hình use case và đặc tả hai mươi hai use case của Giai đoạn 1, gồm mười bốn use case ở mục 5.1.3 và tám use case của khu quản trị ở Phụ lục B; phụ lục này đặc tả thêm bảy use case của Giai đoạn 2. Công nghệ cho giao diện, backend, cơ sở dữ liệu và bộ tách từ được chọn bằng đối sánh theo tiêu chí rút ra từ yêu cầu. Đường ống chuẩn bị dữ liệu đã được xác định cụ thể và đo trên UIT-ViSFD: kiểm tra toàn vẹn nhãn, chuẩn hóa, từ điển teencode 43 mục lập từ tập huấn luyện, tách từ bằng VnCoreNLP và chuyển nhãn. Chu trình mua bán được bổ sung xuyên suốt: quy trình QT-06 (xử lý đơn hàng), năm use case UC24 đến UC28, thanh toán khi nhận hàng và thanh toán trực tuyến giả lập, ràng buộc chỉ người đã nhận hàng mới được đánh giá, và bước người viết xác nhận khía cạnh hệ thống nhận ra. Phần thiết kế gồm kiến trúc hai mức, sitemap, sáu lược đồ tuần tự, ba lược đồ lớp, lược đồ cơ sở dữ liệu ba phần, ba lược đồ trạng thái (đơn hàng, phiên bản mô hình cùng lượt chạy batch, đánh giá), đặc tả giao diện lập trình, thiết kế huấn luyện, lược đồ đánh giá và cơ chế theo dõi mô hình khi vận hành, nguyên tắc và danh sách hai mươi bảy màn hình, 66 test case. Công thức tính điểm khía cạnh được xác định cùng cách chọn tham số bằng kiểm định chéo. Giao diện đã được hiện thực thành ứng dụng web cho các màn hình Giai đoạn 1, cùng trang so sánh và hàng đợi sàng lọc của Giai đoạn 2.

Các phần thiết kế chi tiết còn lại gồm lược đồ cơ sở dữ liệu của khu quản trị, tham số và mã lỗi chi tiết của các điểm cuối ở Phụ lục C, và test case bổ sung sẽ được hoàn thiện trong quá trình thực hiện.

CHƯƠNG 6 - HIỆN THỰC VÀ KIỂM THỬ

6.1. Hiện thực

Chương này trình bày quá trình hiện thực mười chín chức năng của Giai đoạn 1 theo mã ở Bảng 4.6, tức mọi yêu cầu chức năng trừ C5, C7, A3, B3, B4, B5, S3 và S4.

*\[CẦN BỔ SUNG\] Trình bày quá trình hiện thực từng chức năng: công nghệ sử dụng, các thành phần chính, khó khăn gặp phải và cách giải quyết. Kèm ảnh chụp màn hình kết quả.*

**Hiện thực hai giải pháp.** Cấu hình cuối được chọn trên tập kiểm định theo macro F1 cảm xúc 30 cặp (mục 2.1.2). So với cấu hình khởi đầu ở Bảng 5.50 có hai thay đổi. GP-2 (PhoBERT-base-v2) huấn luyện tối đa 8 epoch thay vì 5 sau khi xem đường cong trên tập kiểm định, giữ trạng thái tốt nhất theo macro F1 cảm xúc 30 cặp; GP-2 dùng trọng số lớp nghịch đảo tần suất và có bước thay teencode. GP-1 (TF-IDF và hồi quy logistic) dùng hồi quy logistic với hệ số điều chuẩn 10, chọn trong (0,1; 1; 10) trên tập kiểm định (80,26% F1 khía cạnh, 51,74% macro F1 cảm xúc). Với mười khía cạnh, hai giải pháp lấy lớp có xác suất cao nhất đúng như thiết kế ở mục 5.3.6.

Bảng 6.1 cho thấy macro F1 cảm xúc 30 cặp trên tập kiểm định của GP-2 qua tám epoch với ba hạt giống. Độ lệch giữa ba hạt giống giảm còn 0,41 điểm ở epoch 8. Hai trong ba hạt giống đạt giá trị cao nhất ở epoch cuối và giá trị trung bình vẫn tăng (63,93% ở epoch 7, 64,21% ở epoch 8), nên chưa thể kết luận mô hình đã đạt mức cao nhất; tăng số epoch và chọn điểm dừng trên tập kiểm định là bước tiếp theo.

***Bảng 6.1.** Macro F1 cảm xúc 30 cặp (%) của GP-2 trên tập kiểm định qua tám epoch*

| **Epoch** | **Hạt giống 42** | **Hạt giống 100** | **Hạt giống 2026** | **Trung bình** | **Độ lệch chuẩn** |
|-----------|------------------|-------------------|--------------------|----------------|-------------------|
| 1         | 39,87            | 38,53             | 38,80              | 39,07          | 0,71              |
| 2         | 54,75            | 53,35             | 48,69              | 52,26          | 3,17              |
| 3         | 58,92            | 59,25             | 56,04              | 58,07          | 1,77              |
| 4         | 59,21            | 60,75             | 58,60              | 59,52          | 1,11              |
| 5         | 61,91            | 62,97             | 61,63              | 62,17          | 0,71              |
| 6         | 63,66            | 64,20             | 62,56              | 63,47          | 0,84              |
| 7         | 64,41            | 64,36             | 63,01              | 63,93          | 0,79              |
| 8         | 63,82            | 64,64             | 64,18              | 64,21          | 0,41              |

**Hiệu chuẩn.** Phiên bản triển khai đầu tiên là trạng thái tốt nhất của hạt giống 42. Nhiệt độ học trên tập kiểm định là T = 0,5936 (trung bình ba hạt giống 0,6822). T nhỏ hơn 1 nghĩa là trước hiệu chuẩn mô hình thiếu tự tin, hiện tượng thường gặp khi dùng trọng số lớp; chia logit cho T làm phân bố xác suất sắc hơn. ECE (Expected Calibration Error - Sai số hiệu chuẩn kỳ vọng) tính trên xác suất của lớp được chọn ở toàn bộ 22.240 đầu ra softmax của tập kiểm thử (2.224 bình luận nhân mười khía cạnh), chia 15 ngăn, giảm từ 11,56% xuống 0,29%. Phần lớn các đầu ra này là lớp không đề cập, vốn dễ đoán, nên ECE gộp có thể thấp hơn mức sai lệch trên riêng các khía cạnh được nhắc. Ngưỡng cho nhãn Đánh giá khác chọn trên tập kiểm định là 0,39 (F1 56,15% trên tập kiểm định, 57,22% trên tập kiểm thử).

**Ngưỡng rà soát τ.** Nhóm khảo sát trên 3.454 nhãn khía cạnh mà GP-2 dự đoán là có đề cập trong tập kiểm định, sau hiệu chuẩn. Với mỗi giá trị τ, Bảng 6.2 ghi độ chính xác của các nhãn có độ tin cậy từ τ trở lên và tỉ lệ nhãn có độ tin cậy dưới τ, tức bị gắn cờ below_tau. Nhóm chọn τ = 0,80: các nhãn giữ lại đúng 89,66% và 22,73% nhãn bị gắn cờ. Nhãn bị gắn cờ không được đếm vào thống kê sản phẩm (lược đồ phân tích theo batch, mục 5.3.3), nên τ càng cao thì càng nhiều khía cạnh rơi xuống dưới ngưỡng hiển thị n ≥ 8. So với τ = 0,85, mức đã chọn thấp hơn 1,26 điểm độ chính xác nhưng giữ lại thêm khoảng 5 điểm phần trăm số nhãn.

***Bảng 6.2.** Độ chính xác và tỉ lệ gắn cờ theo ngưỡng τ trên tập kiểm định (3.454 nhãn khía cạnh dự đoán)*

| **Ngưỡng τ** | **Độ chính xác của nhãn giữ lại (%)** | **Tỉ lệ nhãn gắn cờ dưới τ (%)** |
|--------------|---------------------------------------|----------------------------------|
| 0,50         | 83,58                                 | 4,28                             |
| 0,55         | 84,64                                 | 6,86                             |
| 0,60         | 85,75                                 | 9,58                             |
| 0,65         | 86,98                                 | 12,59                            |
| 0,70         | 87,71                                 | 15,40                            |
| 0,75         | 88,51                                 | 18,59                            |
| 0,80         | 89,66                                 | 22,73                            |
| 0,85         | 90,92                                 | 27,65                            |
| 0,90         | 92,38                                 | 36,57                            |
| 0,95         | 93,84                                 | 54,86                            |

*\[CẦN BỔ SUNG\] Tốc độ học đã chọn, kết quả các thử nghiệm bỏ bớt trên tập kiểm định (có và không thay teencode), kết quả TN-8 so sánh sáu cách xử lý mất cân bằng (macro F1 cảm xúc và F1 của các lớp hiếm), thời gian huấn luyện và cấu hình phần cứng khi huấn luyện.*

6.2. Kiểm thử

*\[CẦN BỔ SUNG\] Trình bày kết quả thực hiện các test case đã thiết kế ở mục 5.3.9, bao gồm kiểm thử đơn vị cho các thành phần chính và kiểm thử tích hợp cho các luồng chức năng.*

6.3. Kết chương

*\[CẦN BỔ SUNG\] Tổng kết những gì đã hiện thực và kiểm thử được, nêu các phần còn lại chuyển sang giai đoạn sau.*

CHƯƠNG 7 - ĐÁNH GIÁ HỆ THỐNG

7.1. Đánh giá phần frontend

**Đo bằng Lighthouse.** Hiệu năng tải trang và khả năng truy cập của giao diện được đo bằng Lighthouse \[70\], công cụ đo trong môi trường thử nghiệm tích hợp sẵn trong trình duyệt Chrome. Lighthouse chấm điểm Performance từ 0 đến 100 theo năm chỉ số có trọng số: First Contentful Paint 10%, Speed Index 10%, Largest Contentful Paint (LCP) 25%, Total Blocking Time (TBT) 30% và Cumulative Layout Shift (CLS) 25%; điểm từ 90 trở lên được xếp loại tốt. Nhóm đo các trang công khai MH-01, MH-02, MH-03, MH-04 và MH-06 trên bản build triển khai, ở cả cấu hình di động mặc định của công cụ và cấu hình máy tính, mỗi trang ba lần và lấy trung vị vì điểm dao động giữa các lần chạy. Ngoài điểm, nhóm báo LCP và CLS, đối chiếu tham khảo với ngưỡng "tốt" của Core Web Vitals là LCP không quá 2,5 giây và CLS không quá 0,1 \[71\]; TBT được dùng thay cho chỉ số độ trễ tương tác vì phép đo trong môi trường thử nghiệm không có thao tác thật của người dùng. Nhóm điểm SEO không được đánh giá vì SEO không thuộc phạm vi của đề tài (Bảng 8.1). Đây là phép đánh giá chứ không phải yêu cầu phi chức năng: kết quả dùng để kiểm tra lại lựa chọn React ở mục 5.2.1 và phát hiện vấn đề cần sửa, còn điểm Accessibility bổ sung cho kiểm thử thủ công của NF-06.

*\[CẦN BỔ SUNG\] Bảng kết quả Lighthouse theo trang và cấu hình (Performance, Accessibility, Best Practices; LCP, CLS, TBT); đánh giá khả năng sử dụng và tương thích đa thiết bị theo NF-06; đo lại kích thước gói JavaScript của hệ thống thật để đối chiếu với số đo ở mục 5.2.1.*

7.2. Đánh giá phần backend

*\[CẦN BỔ SUNG\] Kiểm thử tải cho các điểm cuối chính, báo cáo phân vị thứ 50, 95 và 99 của thời gian phản hồi, thông lượng và tỉ lệ lỗi ở các mức tải khác nhau. Đối chiếu với ngưỡng NF-02. Kiểm thử đồng thời cho đặt hàng và thanh toán theo NF-07.*

7.3. Đánh giá phần trí tuệ nhân tạo

7.3.1. Đối sánh hai giải pháp

Thí nghiệm trả lời vấn đề nghiên cứu VĐ-2 (so sánh các giải pháp). GP-1 (TF-IDF và hồi quy logistic), GP-2 (PhoBERT-base-v2) và mô hình đối chứng ViSoBERT được đánh giá trên tập kiểm thử của phân chia chuẩn, với các thước đo định nghĩa ở mục 2.1.2. Hai mô hình học sâu chạy với ba hạt giống (42, 100, 2026); với cấu hình đã chốt trên tập kiểm định, mỗi hạt giống chạy tập kiểm thử một lần, và kết quả ghi dạng trung bình ± độ lệch chuẩn. Thời gian suy luận đo tuần tự từng bình luận trên 500 bình luận của tập kiểm thử, dùng CPU Intel Xeon 2,00 GHz với 2 luồng, tính cả bước thay teencode và tách từ VnCoreNLP.

***Bảng 7.1.** Đối sánh kết quả hai giải pháp, mô hình đối chứng và các mốc đã công bố*

| **Giải pháp**                                  | **Macro F1 khía cạnh**                                     | **Macro F1 cảm xúc**                                 | **Thời gian suy luận (ms/bình luận)** |
|------------------------------------------------|------------------------------------------------------------|------------------------------------------------------|---------------------------------------|
| GP-1 - TF-IDF và hồi quy logistic              | 80,59%                                                     | 54,40% (30 cặp); 71,88% (có điều kiện)               | 5,08 ± 0,59 (P95: 6,05)               |
| GP-2 - PhoBERT-base-v2                         | 88,89 ± 0,50%; 86,41% khi gồm Đánh giá khác (hạt giống 42) | 66,40 ± 0,66% (30 cặp); 80,53 ± 0,65% (có điều kiện) | 82,23 ± 19,02 (P95: 121,50)           |
| ViSoBERT - đối chứng                           | 84,09 ± 0,53%                                              | 74,76 ± 0,68% (có điều kiện)                         | \-                                    |
| SA2SL (đã công bố) \[4\]                       | 84,48% (gồm Đánh giá khác)                                 | 63,06% (cách tính không nêu rõ)                      | \-                                    |
| Le và cộng sự (đã công bố) \[5\]               | 86,03%                                                     | 78,76% (cách tính không nêu rõ)                      | \-                                    |
| Thin và Nguyen, PhoBERT (đã công bố) \[40\]    | \-                                                         | 74,44%                                               | \-                                    |
| Thin và Nguyen, viT5-large (đã công bố) \[40\] | \-                                                         | 81,10%                                               | \-                                    |

**GP-2 so với GP-1.** GP-2 cao hơn GP-1 8,30 điểm ở F1 khía cạnh, 12,00 điểm ở macro F1 cảm xúc 30 cặp và 8,65 điểm ở F1 cảm xúc có điều kiện. Đổi lại, thời gian suy luận trung bình tăng từ 5,08 ms lên 82,23 ms cho mỗi bình luận.

**GP-2 so với ViSoBERT.** Với cùng đầu ra và cùng ba hạt giống, PhoBERT-base-v2 cao hơn 4,80 điểm ở F1 khía cạnh và 5,77 điểm ở F1 cảm xúc có điều kiện. Một cách giải thích có thể, chưa được kiểm chứng bằng thí nghiệm riêng, là PhoBERT-base-v2 được tiền huấn luyện trên lượng văn bản lớn hơn nhiều (Bảng 5.38) với đầu vào đã tách từ như ở đường ống của đề tài.

**Đối chiếu với kết quả đã công bố.** Tính trên mười một nhãn như bài báo gốc \[4\], F1 khía cạnh của GP-2 là 86,41% (hạt giống 42), so với 84,48% của \[4\]. Với F1 cảm xúc, \[4\] và \[5\] không nêu cách tính cụ thể nên nhóm không kết luận về chênh lệch: macro F1 30 cặp của GP-2 (66,40%) thấp hơn 78,76% của \[5\], còn F1 có điều kiện (80,53%) cao hơn, và không xác định được số đã công bố tương ứng với cách tính nào.

**Mức đáp ứng yêu cầu.** Với NF-01 (độ chính xác của mô hình), F1 khía cạnh 88,89% đạt ngưỡng 80%, còn macro F1 cảm xúc 30 cặp 66,40 ± 0,66% chưa đạt ngưỡng 70% (Bảng 8.1). Với NF-03 (độ trễ phân tích tức thời), thời gian suy luận P95 của GP-2 là 121,50 ms, dưới ngưỡng 150 ms. Phép đo này chưa gồm thời gian truyền qua giao diện lập trình, nên phần dư khoảng 28 ms cần được kiểm lại khi đo đầu cuối trên máy chủ triển khai (chỉ số latency_p95_ms, Bảng 5.55).

Bảng 7.2 cho F1 nhận diện từng khía cạnh trên tập kiểm thử của GP-1 và GP-2 (hạt giống 42).

***Bảng 7.2.** F1 nhận diện từng khía cạnh trên tập kiểm thử*

| **Khía cạnh**             | **Số bình luận trong tập kiểm thử** | **GP-1 (%)** | **GP-2 (%)** | **Chênh lệch (điểm)** |
|---------------------------|-------------------------------------|--------------|--------------|-----------------------|
| Pin                       | 1.014                               | 94,32        | 96,66        | +2,34                 |
| Camera                    | 588                                 | 91,75        | 95,91        | +4,16                 |
| Giá cả                    | 569                                 | 85,79        | 92,97        | +7,18                 |
| Hiệu năng                 | 1.172                               | 86,64        | 90,97        | +4,33                 |
| Đánh giá chung            | 1.381                               | 81,80        | 90,18        | +8,38                 |
| Thiết kế                  | 398                                 | 77,90        | 89,43        | +11,53                |
| Tính năng                 | 711                                 | 83,59        | 89,43        | +5,84                 |
| Màn hình                  | 269                                 | 75,28        | 86,83        | +11,55                |
| Dịch vụ & Phụ kiện        | 593                                 | 80,14        | 85,95        | +5,81                 |
| Lưu trữ                   | 27                                  | 48,65        | 75,00        | +26,35                |
| Trung bình mười khía cạnh | \-                                  | 80,59        | 89,33        | +8,74                 |
| Đánh giá khác (nhị phân)  | 513                                 | \-           | 57,22        | \-                    |
| Trung bình mười một nhãn  | \-                                  | \-           | 86,41        | \-                    |

Lưu trữ chỉ có 27 bình luận trong tập kiểm thử (1,21%). Chênh lệch 26,35 điểm giữa hai giải pháp ở khía cạnh này lớn nhưng không ổn định: với cỡ mẫu này, vài dự đoán đúng hay sai đã làm F1 đổi nhiều điểm phần trăm.

*\[CẦN BỔ SUNG\] Precision, recall và accuracy theo khía cạnh, tỉ lệ bình luận đúng hoàn toàn của GP-1 và GP-2 (Bảng 5.52), tính từ tệp dự đoán trên tập kiểm thử.*

**Bình luận có teencode.** Tập kiểm thử được chia thành hai tập con theo việc bình luận có chứa từ thuộc từ điển teencode 43 mục hay không. Kết quả của GP-2 (hạt giống 42) ở Bảng 7.3 gần như nhau trên hai tập con, tức các từ teencode đã có trong từ điển không làm giảm chất lượng khi có bước thay teencode. Phép đo này chưa trả lời trường hợp teencode ngoài từ điển, và ViSoBERT chưa được đo trên hai tập con này (Bảng 8.1).

***Bảng 7.3.** Kết quả của GP-2 trên hai tập con có và không có teencode*

| **Tập con của tập kiểm thử**       | **Số bình luận** | **F1 khía cạnh (%)** | **Macro F1 cảm xúc 30 cặp (%)** |
|------------------------------------|------------------|----------------------|---------------------------------|
| Có từ thuộc từ điển teencode       | 1.123 (50,49%)   | 89,41                | 67,48                           |
| Không có từ thuộc từ điển teencode | 1.101 (49,51%)   | 89,09                | 66,77                           |

7.3.2. Thí nghiệm về lượng thông tin bị che giấu bởi số sao

Thí nghiệm trả lời vấn đề nghiên cứu VĐ-1 (thông tin số sao che giấu). Phương pháp: với mỗi mức sao, phân tích phân bố cảm xúc theo khía cạnh của các bình luận thuộc mức sao đó. Nếu các bình luận cùng mức sao có hồ sơ cảm xúc khác biệt rõ rệt, điều đó cho thấy số sao là tín hiệu mất mát thông tin.

Thí nghiệm thực hiện ở mức bình luận trên dữ liệu gốc, không phụ thuộc vào danh mục sản phẩm mô phỏng.

**Cách đo.** Dữ liệu là toàn bộ 11.122 bình luận của UIT-ViSFD (gộp ba tập) với nhãn khía cạnh do người gán, nên kết quả phản ánh bản thân dữ liệu chứ không phụ thuộc chất lượng mô hình. Hồ sơ cảm xúc của một bình luận là tập các cặp khía cạnh và cực mà bình luận đó có. Với mỗi mức sao, nhóm đếm tỉ lệ bình luận có ít nhất một khía cạnh được khen, ít nhất một khía cạnh bị chê, và có cả hai, cùng số hồ sơ khác nhau. Với từng khía cạnh, nhóm đo mức số sao giải thích được cực cảm xúc của khía cạnh đó bằng hệ số bất định U = I(sao; cực) / H(cực), tính trên các lượt nhắc: U = 0 nghĩa là biết số sao không giúp đoán cực, U = 1 nghĩa là số sao xác định hoàn toàn cực. Kèm theo là độ chính xác khi đoán cực của khía cạnh chỉ từ số sao (ở mỗi mức sao chọn cực phổ biến nhất), so với khi luôn đoán cực phổ biến nhất của khía cạnh.

***Bảng 7.4. Hồ sơ cảm xúc theo khía cạnh của bình luận ở từng mức sao (UIT-ViSFD, nhãn gốc)***

| **Số sao** | **Số bình luận** | **Có khía cạnh được khen** | **Có khía cạnh bị chê** | **Vừa khen vừa chê** | **Số hồ sơ khác nhau** | **Số khía cạnh trung bình** |
|------------|------------------|----------------------------|-------------------------|----------------------|------------------------|-----------------------------|
| 1 sao      | 1.831 (16,5%)    | 12,5%                      | 97,2%                   | 11,7%                | 506                    | 2,57                        |
| 2 sao      | 829 (7,5%)       | 25,2%                      | 94,9%                   | 22,8%                | 362                    | 2,47                        |
| 3 sao      | 1.426 (12,8%)    | 41,9%                      | 90,4%                   | 36,6%                | 601                    | 2,50                        |
| 4 sao      | 1.851 (16,6%)    | 77,1%                      | 65,2%                   | 46,5%                | 956                    | 3,04                        |
| 5 sao      | 5.185 (46,6%)    | 95,0%                      | 20,8%                   | 18,1%                | 1.555                  | 3,46                        |
| Tổng       | 11.122           | 66,4%                      | 55,2%                   | 24,5%                | 2.912                  | 3,05                        |

**Kết quả theo mức sao.** Số sao phân biệt được hai đầu thang đo: 97,2% bình luận 1 sao có khía cạnh bị chê và 95,0% bình luận 5 sao có khía cạnh được khen. Ở giữa thang đo, số sao mất nhiều thông tin: 46,5% bình luận 4 sao và 36,6% bình luận 3 sao vừa khen vừa chê. Gộp hai mức 4 và 5 sao, 32,5% trong 7.036 bình luận có ít nhất một khía cạnh bị chê; ngược lại, 16,5% trong 2.660 bình luận 1-2 sao có ít nhất một khía cạnh được khen. Ngay ở mức 5 sao, các khía cạnh bị chê nhiều nhất là Tính năng (311 lượt), Pin (289 lượt) và Hiệu năng (189 lượt). Hồ sơ cảm xúc cũng rất phân tán: 1.851 bình luận 4 sao có 956 hồ sơ khác nhau, hồ sơ phổ biến nhất chỉ chiếm 3,0%.

***Bảng 7.5. Mức số sao giải thích được cực cảm xúc của từng khía cạnh (tính trên các lượt nhắc)***

| **Khía cạnh**       | **Số lượt nhắc** | **Hệ số U** | **Đoán cực từ số sao** | **Luôn đoán cực phổ biến nhất** |
|---------------------|------------------|-------------|------------------------|---------------------------------|
| Đánh giá chung      | 6.936            | 0,51        | 88,3%                  | 74,4%                           |
| Dịch vụ và Phụ kiện | 2.878            | 0,42        | 86,6%                  | 69,5%                           |
| Hiệu năng           | 5.894            | 0,35        | 79,2%                  | 54,0%                           |
| Tính năng           | 3.734            | 0,28        | 77,3%                  | 63,0%                           |
| Màn hình            | 1.339            | 0,27        | 76,1%                  | 53,2%                           |
| Camera              | 3.030            | 0,23        | 73,0%                  | 57,7%                           |
| Pin                 | 5.122            | 0,22        | 72,8%                  | 56,3%                           |
| Lưu trữ             | 132              | 0,21        | 75,0%                  | 66,7%                           |
| Giá cả              | 2.882            | 0,16        | 59,0%                  | 55,8%                           |
| Thiết kế            | 1.963            | 0,14        | 75,8%                  | 71,7%                           |

**Kết quả theo khía cạnh.** Số sao giải thích nhiều nhất cực của Đánh giá chung (U = 0,51), điều dễ hiểu vì nhãn này gần với nhận xét tổng thể mà số sao thể hiện. Với các khía cạnh cụ thể mà người mua thường cân nhắc, số sao giải thích ít hơn nhiều: Camera 0,23, Pin 0,22, Giá cả 0,16, Thiết kế 0,14. Với Pin, gần bốn phần năm độ bất định về việc pin được khen hay chê vẫn còn sau khi đã biết số sao; đoán cực của Pin chỉ từ số sao đúng 72,8%, tức hơn một phần tư lượt nhắc Pin bị đoán sai. Hình 7.1 cho thấy cùng hiện tượng theo từng ô: ở mức 4 sao, tỉ lệ chê trên lượt nhắc là 61,2% với Tính năng, 39,5% với Màn hình và 37,2% với Pin, trong khi Đánh giá chung chỉ 2,3%.

***Hình 7.1. Tỉ lệ chê trên số lượt nhắc theo mức sao và khía cạnh (UIT-ViSFD, nhãn gốc)***

Hai bình luận 4 sao trong tập kiểm định minh họa điều này. Bình luận “Tui dung đc mấy ngày thấy cũng OK .chụp hình ko đep lấy đc cái là pin trâu choi game OK rồi” được gán Pin khen, Camera chê; bình luận “Máy chụp hình đẹp. Mỗi dung lượng pin k thích sài rất nhanh hết pin. 6h sáng sạc pin. Sài mới 15h đã còn 20% pin. Trong khi máy k sài liên tục” được gán Camera khen, Pin chê. Theo số sao, hai bình luận như nhau; với người mua quan tâm đến pin, hai bình luận nói điều ngược nhau.

**Kết luận cho VĐ-1.** Số sao giữ được hướng chung của bình luận nhưng che giấu phần lớn thông tin theo khía cạnh, rõ nhất ở mức 3 và 4 sao và ở các khía cạnh cụ thể như Pin, Camera, Giá cả, Thiết kế. Kết quả này là cơ sở để hệ thống hiển thị và xếp hạng theo từng khía cạnh thay vì chỉ theo số sao.

**Giới hạn.** Thí nghiệm dùng nhãn do người gán; số liệu hệ thống hiển thị đi qua mô hình nên có thêm sai số phân loại (mục 7.3.1). Hệ số U ước lượng trực tiếp từ tần suất; với các khía cạnh có từ 1.339 lượt nhắc trở lên, sai lệch của ước lượng nhỏ, riêng Lưu trữ chỉ có 132 lượt nhắc nên giá trị của khía cạnh này chỉ để tham khảo.

7.3.3. Thí nghiệm xác định tham số làm mịn

Thí nghiệm trả lời vấn đề nghiên cứu VĐ-3: giá trị nào của tham số C cho sai số ước lượng điểm khía cạnh nhỏ nhất. Thí nghiệm dùng Nhóm A sau rà soát thủ công (Bảng 4.10, 298 bình luận) và nhãn khía cạnh do con người gán của UIT-ViSFD, gộp mười khía cạnh có phân cực để ước lượng một giá trị C chung.

**Phương pháp 1 - kiểm định chéo chia đôi.** Với mỗi dòng máy, chia ngẫu nhiên các bình luận thành hai nửa. Dùng nửa thứ nhất để tính điểm làm mịn với từng giá trị C từ 0 đến 300, rồi so với tỉ lệ khen thô của nửa thứ hai. Lặp lại 400 lần với các cách chia khác nhau và lấy sai số trung bình. Giá trị C cho sai số nhỏ nhất là giá trị được chọn.

**Phương pháp 2 - Bayes thực nghiệm.** Công thức làm mịn tương đương với giả định tỉ lệ khen thật của các dòng máy tuân theo phân phối Beta có trung bình P_global và độ tập trung C. Ước lượng C bằng cách cực đại hóa hàm hợp lý của mô hình Beta – nhị thức trên toàn bộ các cặp dòng máy và khía cạnh. Phương pháp này không chia dữ liệu, nên là một kiểm chứng độc lập với phương pháp 1.

Để đánh giá độ ổn định khi chỉ có tám dòng máy, nhóm lấy mẫu lại có hoàn lại theo dòng máy 300 lần và chạy lại cả hai phương pháp.

***Bảng 7.6. Kết quả xác định tham số làm mịn C***

| **Phương pháp**                 | **C tốt nhất** | **Khoảng**                                       |
|---------------------------------|----------------|--------------------------------------------------|
| Kiểm định chéo chia đôi         | 7,5            | 5,5 -- 11 (sai số chênh dưới 1% so với cực tiểu) |
| Bayes thực nghiệm               | 7              | 4 -- 12,5 (khoảng tin cậy 95%)                   |
| Lấy mẫu lại - kiểm định chéo    | trung vị 8,25  | 4,5 -- 23 (90% số lần)                           |
| Lấy mẫu lại - Bayes thực nghiệm | trung vị 7     | 3,5 -- 22 (90% số lần)                           |

***Hình 7.2.** Sai số dự đoán theo tham số C, kiểm định chéo chia đôi trên Nhóm A*

**Kết quả.** Hai phương pháp độc lập cho kết quả gần nhau, và cùng rơi vào khoảng 5 đến 10 mẫu giả định thường được dùng trong thực tế. Kiểm định chéo đạt cực tiểu tại C = 7,5, nhưng đường sai số gần như phẳng từ 5,5 đến 11. Nhóm chọn **C = 8**: giá trị này nằm trong vùng phẳng, cho sai số 21,1 điểm phần trăm, bằng cực tiểu khi làm tròn tới một chữ số thập phân, và là số nguyên nên dùng trực tiếp được làm ngưỡng số lượt nhắc. So sánh với 26,8 điểm khi dùng tỉ lệ thô và 24,6 điểm khi chỉ dùng trung bình toàn hệ thống (Hình 7.2), kết quả cho thấy hai điều: làm mịn thực sự giảm nhiễu so với tỉ lệ thô, và các dòng máy thực sự khác nhau ở mức đo được - nếu không, dùng trung bình toàn hệ thống sẽ cho sai số thấp nhất. Giá trị tuyệt đối của sai số còn bao gồm nhiễu của chính nửa dùng để đối chiếu, nên chỉ có ý nghĩa khi so sánh giữa các giá trị C.

**Hệ quả với ngưỡng hiển thị.** Với ngưỡng từ 8 lượt nhắc trở lên, 40 trên 80 cặp dòng máy và khía cạnh của Nhóm A, tức 50%, đủ điều kiện hiển thị tỉ lệ. Đánh giá chung, Hiệu năng, Pin và Tính năng đạt ở bảy trên tám dòng máy; Galaxy A50 chỉ còn 2 bình luận nên không đạt ở khía cạnh nào. Camera và Dịch vụ & Phụ kiện đạt ở bốn dòng máy; Giá cả ở ba; Thiết kế ở một; còn Màn hình và Lưu trữ không đạt ở dòng máy nào. Giao diện vì vậy sẽ hiển thị trạng thái chưa đủ dữ liệu cho hai khía cạnh này trên các sản phẩm của Nhóm A, và đây là kết quả trung thực của quy mô dữ liệu chứ không phải lỗi hệ thống.

**Giới hạn.** Thứ nhất, thí nghiệm dùng nhãn do con người gán vì chưa có mô hình; ở Giai đoạn 2 nhóm chạy lại trên đầu ra suy luận của mô hình. Việc dùng nhãn của cả ba phân tập ở đây không ảnh hưởng tới nguyên tắc phong tỏa tập kiểm thử, vì tham số C chỉ tác động tới điểm xếp hạng, không tác động tới macro F1 của mô hình phân loại. Thứ hai, với tám dòng máy, khoảng dao động khi lấy mẫu lại còn rộng. Thứ ba, kết quả phụ thuộc vào chất lượng nhãn dòng máy. Chạy cùng mã trên 328 bình luận trước bước rà soát thủ công cho C tốt nhất là 8 (kiểm định chéo) và 6,5 (Bayes thực nghiệm); bỏ hẳn Galaxy A50 cho 7,5 và 7. Cả ba biến thể đều đặt C = 8 trong vùng sai số gần như bằng nhau, nên lựa chọn này không phụ thuộc vào cách xử lý các bình luận gán sai.

7.3.4. Thí nghiệm về xếp hạng theo khía cạnh

Thí nghiệm trả lời vấn đề nghiên cứu VĐ-4 (xếp hạng theo khía cạnh so với số sao). Phương pháp: với nhóm sản phẩm có dữ liệu thật (Nhóm A ở Bảng 4.9), so sánh thứ tự xếp hạng theo điểm cảm xúc ở các khía cạnh được chọn với thứ tự xếp hạng theo số sao trung bình, trên các bộ tiêu chí ưu tiên khác nhau.

Thí nghiệm này chỉ thực hiện trên nhóm sản phẩm có dữ liệu thật và kết quả được diễn giải như minh họa cơ chế, không phải kết luận về sản phẩm thương mại.

Theo kết quả ở mục 7.3.3, chỉ những khía cạnh có từ 8 lượt nhắc trở lên ở đa số dòng máy - Đánh giá chung, Hiệu năng, Pin và Tính năng - được dùng làm tiêu chí xếp hạng trong thí nghiệm này.

**Cách đo.** Với 298 bình luận của tám dòng máy Nhóm A, nhóm tính số sao trung bình và, cho từng khía cạnh, số lượt khen trên số lượt nhắc theo nhãn gốc. Điểm tính đúng như hệ thống: điểm làm mịn với C = 8 và P_global lấy từ tập huấn luyện (mục 5.3.6); điểm tổng hợp là trung bình điểm làm mịn của các khía cạnh được chọn; sản phẩm có khía cạnh được chọn dưới 8 lượt nhắc được tính là chưa đủ dữ liệu và đưa vào vị trí thứ năm như bước 5 của UC04. Nhóm thử chín bộ tiêu chí: từng khía cạnh trong bốn khía cạnh nêu trên, ba cặp lấy từ Hiệu năng, Pin, Tính năng, bộ ba này và cả bốn khía cạnh. Mức giống nhau giữa thứ tự theo khía cạnh và thứ tự theo số sao trung bình được đo bằng hệ số Kendall τ (1 là trùng hoàn toàn, 0 là không liên quan) trên bảy dòng máy đủ dữ liệu; Galaxy A50 chỉ có 2 bình luận nên ở mọi bộ tiêu chí đều thuộc nhóm chưa đủ dữ liệu.

***Bảng 7.7. Thứ hạng của tám dòng máy Nhóm A theo số sao và theo một số bộ tiêu chí khía cạnh (\* chưa đủ dữ liệu)***

| **Dòng máy**      | **Số bình luận** | **Số sao trung bình** | **Hạng theo số sao** | **Đánh giá chung** | **Hiệu năng** | **Pin** | **Tính năng** | **Hiệu năng, Pin, Tính năng** | **Cả bốn** |
|-------------------|------------------|-----------------------|----------------------|--------------------|---------------|---------|---------------|-------------------------------|------------|
| iPhone 7 Plus     | 59               | 4,36                  | 1                    | 1                  | 1             | 2       | 1             | 1                             | 1          |
| Note 9S           | 24               | 3,67                  | 2                    | 4                  | 2             | 1       | 2             | 2                             | 2          |
| Joy 3             | 34               | 3,50                  | 3                    | 2                  | 7             | 4       | 7             | 4                             | 3          |
| A71               | 36               | 3,44                  | 4                    | 3                  | 3             | 6       | 8             | 6                             | 6          |
| A51               | 51               | 3,12                  | 5                    | 8                  | 6             | 8       | 6             | 7                             | 8          |
| A70               | 63               | 3,05                  | 6                    | 6                  | 8             | 7       | 4             | 8                             | 7          |
| A50               | 2                | 3,00                  | 7                    | 5\*                | 5\*           | 5\*     | 5\*           | 5\*                           | 5\*        |
| A50s              | 29               | 2,93                  | 8                    | 7                  | 4             | 3       | 3             | 3                             | 4          |
| Kendall τ (7 máy) |                  |                       |                      | 0,62               | 0,52          | 0,43    | 0,14          | 0,62                          | 0,62       |

**Kết quả.** Thứ tự theo khía cạnh khác thứ tự theo số sao ở cả chín bộ tiêu chí, và mức khác phụ thuộc tiêu chí người mua chọn: τ từ 0,14 với Tính năng đến 0,62 với Đánh giá chung; ba cặp tiêu chí cho τ lần lượt 0,43 (Hiệu năng và Pin), 0,24 (Hiệu năng và Tính năng), 0,33 (Pin và Tính năng). Đánh giá chung gần với số sao nhất, khớp với kết quả ở mục 7.3.2. Ba thay đổi rõ nhất:

\- Galaxy A50s có số sao trung bình thấp nhất (2,93) nhưng đứng thứ ba hoặc thứ tư ở mọi bộ tiêu chí trừ Đánh giá chung, vì tỉ lệ khen Hiệu năng (7/16), Pin (7/13) và Tính năng (4/16) của máy này ngang hoặc cao hơn bốn máy Vsmart Joy 3, Galaxy A71, Galaxy A51 và Galaxy A70 vốn xếp trên nó theo số sao.

\- Vsmart Joy 3 đứng thứ ba theo số sao (3,50) nhưng xuống thứ bảy theo Hiệu năng và theo Tính năng, vì chỉ 6/17 lượt nhắc Hiệu năng và 2/15 lượt nhắc Tính năng là khen.

\- Theo Pin, Redmi Note 9S lên thứ nhất (9/9 lượt nhắc là khen), vượt iPhone 7 Plus (15/27) là máy có số sao trung bình cao nhất.

iPhone 7 Plus giữ vị trí đầu ở 7 trên 9 bộ tiêu chí. Trong ba vị trí đầu, thứ tự theo khía cạnh và thứ tự theo số sao có chung hai dòng máy ở 8 bộ tiêu chí và ba dòng máy ở 1 bộ. Galaxy A50 xếp thứ bảy theo số sao nhờ trung bình của 2 bình luận; khi xếp theo khía cạnh, máy này luôn ở vị trí thứ năm dành cho sản phẩm chưa đủ dữ liệu, kèm câu giải thích nêu khía cạnh còn thiếu lượt nhắc.

**Kết luận cho VĐ-4.** Với cùng một tập sản phẩm, xếp hạng theo khía cạnh cho kết quả khác xếp hạng theo số sao trung bình, và người mua ưu tiên khía cạnh khác nhau nhận được thứ tự khác nhau, điều số sao trung bình không làm được. Cơ chế làm mịn cùng nhãn chưa đủ dữ liệu ngăn một sản phẩm ít đánh giá được xếp cao chỉ nhờ vài bình luận.

**Giới hạn.** Với tám dòng máy và từ 9 đến 42 lượt nhắc mỗi ô, chênh lệch điểm giữa hai vị trí liền nhau nhiều khi nhỏ, nên thứ tự cụ thể có thể đổi khi có thêm vài bình luận; kết quả vì vậy chỉ minh họa cơ chế, không phải nhận định về các sản phẩm thương mại. Thí nghiệm dùng nhãn do người gán; ở Giai đoạn 2 nhóm chạy lại trên nhãn do mô hình dự đoán như ở mục 7.3.3.

7.3.5. Phân tích lỗi

Phân tích lỗi dùng bộ kiểm thử theo tình huống ở Bảng 5.53 cho hai giải pháp, và phân nhóm các dự đoán sai trên tập kiểm thử theo cùng các tình huống. Kết quả chỉ dùng để chẩn đoán, không dùng để chọn lại cấu hình.

***Bảng 7.8.** Kết quả trên bộ kiểm thử theo tình huống*

| **Tình huống (Bảng 5.53)**        | **Số câu** | **Tỉ lệ đúng GP-1 (%)** | **Tỉ lệ đúng GP-2 (%)** | **Ví dụ dự đoán sai** |
|-----------------------------------|------------|-------------------------|-------------------------|-----------------------|
| TH-01 Phủ định                    |            |                         |                         |                       |
| TH-02 Mỉa mai                     |            |                         |                         |                       |
| TH-03 Khen chê lẫn lộn            |            |                         |                         |                       |
| TH-04 So sánh với máy khác        |            |                         |                         |                       |
| TH-05 Câu hỏi xin hỗ trợ          |            |                         |                         |                       |
| TH-06 Teencode ngoài từ điển      |            |                         |                         |                       |
| TH-07 Đổi tên máy, tên hãng       |            |                         |                         |                       |
| TH-08 Thêm câu không nói về máy   |            |                         |                         |                       |
| TH-09 Tăng mức độ                 |            |                         |                         |                       |
| TH-10 Bình luận dài hơn 160 token |            |                         |                         |                       |
| TH-11 Khía cạnh hiếm              |            |                         |                         |                       |

*\[CẦN BỔ SUNG\] Điền Bảng 7.8 với GP-1 và GP-2 (cấu hình cuối, hạt giống 42). Với các tình huống INV và DIR, tỉ lệ đúng là tỉ lệ cặp câu thỏa kỳ vọng. Báo thêm tỉ lệ của từng tình huống trong số dự đoán sai trên tập kiểm thử; với hai tình huống có tỉ lệ đúng thấp nhất, nêu hai đến ba ví dụ và một cách giải thích có thể.*

7.4. Đối chiếu với các yêu cầu đã đặt ra

*\[CẦN BỔ SUNG\] Lập bảng đối chiếu từng yêu cầu chức năng ở Bảng 4.6 và phi chức năng ở Bảng 4.7 với mức độ đáp ứng thực tế và bằng chứng kiểm thử tương ứng.*

7.5. Kết chương

*\[CẦN BỔ SUNG\] Tổng kết kết quả đánh giá, nêu các điểm đạt và chưa đạt so với ngưỡng đã đặt ra.*

CHƯƠNG 8 - TỔNG KẾT

8.1. Kết quả đạt được

**Phạm vi yêu cầu.** Đề tài đã xác định hai mươi bảy yêu cầu chức năng (Bảng 4.6), bảy yêu cầu phi chức năng (Bảng 4.7) và chín yêu cầu dữ liệu vận hành (Bảng 4.8). Giai đoạn 1 hiện thực mười chín chức năng: duyệt và tìm kiếm sản phẩm, biểu đồ và đánh giá theo khía cạnh, gợi ý theo khía cạnh (C1 đến C4); viết đánh giá sau mua (C6); giỏ hàng, đặt hàng, thanh toán và theo dõi đơn (C8 đến C11); phân tích khía cạnh và phân tích tức thời (A1, A2); bảng điều khiển và tra cứu đánh giá (B1, B2); quản lý danh mục, xử lý đơn và tồn kho (B6 đến B8); tài khoản, theo dõi mô hình và chạy lại phân tích theo batch (S1, S2, S5).

*\[CẦN BỔ SUNG\] Tổng kết những gì đã hoàn thành trong Giai đoạn 1, đối chiếu với các mục tiêu đặt ra ở mục 1.2.*

8.2. Hướng phát triển

**Các chức năng chuyển sang Giai đoạn 2.** Tám chức năng còn lại được thực hiện ở Giai đoạn 2 theo kế hoạch ở mục 8.3: so sánh sản phẩm theo khía cạnh (C5), gửi yêu cầu hỗ trợ (C7), phân loại đối tượng của phản hồi (A3), hàng đợi sàng lọc bình luận (B3), cảnh báo khía cạnh bất thường theo IQR (B4), hàng đợi yêu cầu hỗ trợ (B5), kết xuất báo cáo (S3) và lưu tiêu chí ưu tiên có xin sự đồng ý (S4); cùng với đổi mật khẩu và khôi phục mật khẩu qua email. Thiết kế của các chức năng này đã có ở Chương 5 và Phụ lục B, C.

Các hạn chế hiện tại của đề tài và hướng khắc phục tương ứng:

***Bảng 8.1.** Hạn chế và hướng phát triển*

| **Hạn chế hiện tại**                                                                                                                                | **Hướng phát triển**                                                                                                                                                                |
|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Danh mục sản phẩm là dữ liệu mô phỏng, nên kết quả xếp hạng chỉ mang tính minh họa cơ chế                                                           | Thu thập dữ liệu đánh giá có định danh sản phẩm thật, hoặc hợp tác với một đơn vị bán lẻ để lấy dữ liệu vận hành                                                                    |
| Không hiện thực lọc cộng tác và cá nhân hóa theo lịch sử, do tập dữ liệu không có định danh người dùng                                              | Bổ sung chiều người dùng khi có dữ liệu tương tác thật, kết hợp xếp hạng theo nội dung với lọc cộng tác                                                                             |
| Mô hình chưa xử lý tốt các câu mỉa mai và khen chê lẫn lộn                                                                                          | Khảo sát các phương pháp chuyên biệt cho phát hiện mỉa mai; bổ sung dữ liệu gán nhãn cho nhóm lỗi này                                                                               |
| Chưa thử nghiệm hướng sinh văn bản, hiện cho kết quả cao nhất đã công bố trên UIT-ViSFD                                                             | Hiện thực thêm một giải pháp theo hướng sinh văn bản như viT5 \[40\], \[43\] và đối sánh cả về độ chính xác lẫn chi phí suy luận                                                    |
| Khía cạnh Lưu trữ có quá ít mẫu kiểm thử để kết luận đáng tin cậy                                                                                   | Bổ sung dữ liệu cho khía cạnh này, hoặc gộp với khía cạnh gần nghĩa nếu phù hợp về mặt nghiệp vụ                                                                                    |
| Chưa đánh giá với người dùng thật                                                                                                                   | Tổ chức khảo sát người dùng về mức độ hữu ích của gợi ý và câu giải thích                                                                                                           |
| Các sản phẩm chưa có đánh giá đều nhận cùng một điểm tiên nghiệm nên không phân biệt được với nhau trong danh sách gợi ý                            | Khớp hàm suy diễn điểm khởi đầu từ thông số kỹ thuật khi có danh mục sản phẩm thật với số dòng máy đủ lớn để kiểm chứng hàm quy đổi                                                 |
| Khía cạnh Màn hình và Lưu trữ không đạt ngưỡng hiển thị ở bất kỳ dòng máy nào của Nhóm A                                                            | Bổ sung dữ liệu đánh giá có định danh sản phẩm, hoặc gộp ngưỡng theo phân khúc sản phẩm thay vì theo từng dòng máy                                                                  |
| Quy tắc phát hiện bất thường bằng IQR chỉ so các sản phẩm với nhau, và hàng rào chưa ổn định khi danh mục có ít sản phẩm                            | Bổ sung so sánh với mặt bằng chung của toàn hệ thống, có tính đến số lượt nhắc, khi danh mục đủ lớn                                                                                 |
| Phân loại đối tượng phản hồi chỉ dựa trên luật từ khóa                                                                                              | Huấn luyện bộ phân loại riêng, tham khảo bộ dữ liệu ViSpamReviews gồm 19.836 bình luận thương mại điện tử tiếng Việt \[38\]                                                         |
| Chưa phân biệt được loại lỗi của sản phẩm, như lỗi sản xuất, hỏng trong khi dùng hay tuổi thọ ngắn                                                  | Bộ phân loại loại vấn đề theo tám chiều chất lượng của Garvin \[37\], cần bộ dữ liệu gán nhãn riêng                                                                                 |
| Chưa theo dõi được biến động theo thời gian của từng sản phẩm                                                                                       | Biểu đồ kiểm soát tỉ lệ (p-chart) \[39\] khi có dữ liệu đánh giá gắn với sản phẩm và thời gian                                                                                      |
| Cả hai điểm duyệt trong QT-04 do cùng một vai trò thực hiện                                                                                         | Tách thành hai vai trò theo nguyên tắc phân tách nhiệm vụ: người thay đổi mô hình không đồng thời là người cho phép công bố kết quả                                                 |
| Chưa thử nghiệm mô hình chuyên cho văn bản mạng xã hội tiếng Việt                                                                                   | Thử ViSoBERT \[41\], mô hình vượt PhoBERT trên năm tác vụ văn bản mạng xã hội, sau khi kiểm tra điều kiện sử dụng                                                                   |
| Chưa tối ưu cho công cụ tìm kiếm, vì danh mục là dữ liệu mô phỏng và hệ thống không công khai                                                       | Kết xuất phía máy chủ cho trang danh mục và chi tiết sản phẩm, ví dụ bằng Next.js, khi triển khai thật                                                                              |
| Thanh toán trực tuyến chỉ được giả lập; tiền của đơn đã thanh toán rồi bị hủy được hoàn ngoài hệ thống, nhân viên chỉ đánh dấu đã hoàn tiền         | Thêm một cài đặt PaymentProvider kết nối cổng thanh toán thật, kèm kiểm tra chữ ký của thông báo kết quả từ cổng và hoàn tiền tự động                                               |
| Đơn chờ thanh toán bị bỏ dở vẫn giữ tồn kho cho tới khi người mua tự hủy                                                                            | Tác vụ định kỳ tự hủy đơn chờ thanh toán quá thời hạn và hoàn tồn kho                                                                                                               |
| Chưa kết nối đơn vị vận chuyển; trạng thái giao hàng do nhân viên cập nhật tay                                                                      | Kết nối giao diện lập trình của đơn vị vận chuyển để cập nhật trạng thái tự động                                                                                                    |
| Chưa kiểm chứng lựa chọn mô hình đơn ngữ bằng chính đường ống của nhóm                                                                              | Hiện thực thêm giải pháp dùng encoder đa ngữ XLM-R \[42\] làm đối chứng, vì trên UIT-ViSFD PhoBERT và XLM-R chỉ chênh 0,26 điểm theo kết quả đã công bố \[40\]                      |
| Macro F1 cảm xúc trên 30 cặp khía cạnh#cực của GP-2 đạt 66,40%, chưa đạt ngưỡng 70% của NF-01                                                       | Tăng số epoch và chọn điểm dừng trên tập kiểm định vì đường kiểm định còn tăng ở epoch 8 (Bảng 6.1); thử các dạng trọng số lớp còn lại; phân tích F1 từng cặp để tìm các cặp yếu    |
| Từ điển teencode đóng băng ở 43 mục theo tập huấn luyện (mục 5.2.7), chưa phủ các biến thể mới; mỗi lần đổi từ điển phải huấn luyện và đánh giá lại | Cập nhật từ điển định kỳ từ dữ liệu rà soát nhãn (QT-04) kèm huấn luyện lại; đo ViSoBERT trên các bình luận có teencode ngoài từ điển, nếu tốt hơn thì cân nhắc kết hợp hai mô hình |
| Giao diện đã có menu theo ngành hàng, nhưng hệ thống chỉ có một ngành hàng; mười khía cạnh và mô hình chỉ áp dụng cho điện thoại                    | Thêm bảng categories và cột products.category_id; mỗi ngành hàng có bộ khía cạnh và mô hình riêng                                                                                   |
| Danh sách sản phẩm đã lưu và danh sách so sánh chỉ nằm trên trình duyệt, mất khi đổi máy hoặc xóa dữ liệu trình duyệt                               | Đồng bộ sản phẩm đã lưu theo tài khoản, kèm xin sự đồng ý như với tiêu chí ưu tiên (S4)                                                                                             |
| Cột feedback_target chỉ lưu một đối tượng, trong khi một bình luận có thể nói về nhiều đối tượng cùng lúc, ví dụ sản phẩm và giao hàng              | Đổi thành bảng phụ nhiều dòng cho mỗi đánh giá trước khi hiện thực A3, và cho UC-A3 luồng 2b chọn nhiều đối tượng                                                                   |

8.3. Kế hoạch thực hiện Giai đoạn 2

***Bảng 8.2.** Kế hoạch thực hiện Giai đoạn 2*

| **Tuần** | **Nội dung công việc**                                                                                                                                               | **Kết quả dự kiến**                                                                                                  | **Phụ trách** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|---------------|
| 1–2      | Hoàn thiện các giải pháp mô hình; bổ sung dữ liệu gán nhãn cho các khía cạnh hiếm nếu cần                                                                            | Phiên bản mô hình chốt trên tập kiểm định; kết quả trên tập kiểm thử và nhật ký thí nghiệm                           | AI            |
| 3–4      | Hiện thực các chức năng còn lại: C5, C7, A3, B3, B4, B5, S3, S4; đổi mật khẩu và quên mật khẩu                                                                       | Các chức năng chạy được trên hệ thống, kèm test case tương ứng                                                       | FE, BE        |
| 5–6      | Hoàn thiện hàng đợi rà soát nhãn, gồm cả phần người viết đã sửa trước đó; chạy chu kỳ tái huấn luyện đầu tiên và chốt ngưỡng tỉ lệ đảo cực bắt buộc kiểm tay (QT-04) | Hàng đợi rà soát hoạt động; một chu kỳ tái huấn luyện hoàn tất, có báo cáo khác biệt và quyết định duyệt             | BE, AI        |
| 7–8      | Hoàn thiện giao diện các chức năng mới và giao diện trên điện thoại; kiểm thử tương thích đa thiết bị                                                                | Giao diện đủ chức năng, dùng được trên màn hình điện thoại (NF-06)                                                   | FE            |
| 9–10     | Kiểm thử tải, tối ưu hiệu năng, hoàn thiện đóng gói triển khai và quy trình tích hợp liên tục                                                                        | Báo cáo kiểm thử tải đối chiếu NF-02; khởi động bằng một lệnh (NF-05); kiểm thử tự động chạy trong tích hợp liên tục | BE            |
| 11–12    | Thực hiện đầy đủ bốn thí nghiệm; chạy lại thí nghiệm tham số C trên đầu ra của mô hình; phân tích lỗi theo nhóm                                                      | Kết quả bốn thí nghiệm trên đầu ra của mô hình; bảng phân tích lỗi theo nhóm                                         | AI, cả nhóm   |
| 13       | Đối chiếu toàn bộ yêu cầu chức năng và phi chức năng với kết quả thực tế                                                                                             | Bảng đối chiếu yêu cầu với kết quả thực tế                                                                           | Cả nhóm       |
| 14       | Viết báo cáo hoàn chỉnh; rà soát danh mục tài liệu tham khảo                                                                                                         | Báo cáo hoàn chỉnh                                                                                                   | Cả nhóm       |
| 15       | Chuẩn bị bảo vệ; chạy thử phần trình diễn; dự phòng phát sinh                                                                                                        | Bản trình diễn và kịch bản bảo vệ                                                                                    | Cả nhóm       |

TÀI LIỆU THAM KHẢO

Danh mục trình bày theo chuẩn IEEE. Nguồn trực tuyến ghi kèm ngày truy cập.

\[1\] W. Zhang, X. Li, Y. Deng, L. Bing, and W. Lam, “A survey on aspect-based sentiment analysis: Tasks, methods, and challenges,” IEEE Transactions on Knowledge and Data Engineering, vol. 35, no. 11, pp. 11019–11038, Nov. 2023, doi: 10.1109/TKDE.2022.3230975.

\[2\] S. U. Chebolu, F. Dernoncourt, N. Lipka, and T. Solorio, “A review of datasets for aspect-based sentiment analysis,” in Proc. 13th Int. Joint Conf. on Natural Language Processing and 3rd Conf. of the Asia-Pacific Chapter of the ACL (IJCNLP-AACL 2023), Nusa Dua, Bali, 2023, pp. 611–628, doi: 10.18653/v1/2023.ijcnlp-main.41.

\[3\] M. Pontiki, D. Galanis, J. Pavlopoulos, H. Papageorgiou, I. Androutsopoulos, and S. Manandhar, “SemEval-2014 Task 4: Aspect based sentiment analysis,” in Proc. 8th Int. Workshop on Semantic Evaluation (SemEval 2014), Dublin, Ireland, 2014, pp. 27–35, doi: 10.3115/v1/S14-2004.

\[4\] L. Luc Phan, P. Huynh Pham, K. Thi-Thanh Nguyen, T. Thi Nguyen, S. Khai Huynh, L. Thanh Nguyen, T. Van Huynh, and K. Van Nguyen, “SA2SL: From aspect-based sentiment analysis to social listening system for business intelligence,” in Knowledge Science, Engineering and Management (KSEM 2021), Lecture Notes in Computer Science, vol. 12816. Cham, Switzerland: Springer, 2021, pp. 647–658, doi: 10.1007/978-3-030-82147-0_53.

\[5\] B. H. Le, H. M. Nguyen, N. K.-P. Nguyen, and B. T. Nguyen, “A new approach for Vietnamese aspect-based sentiment analysis,” in Proc. 14th Int. Conf. on Knowledge and Systems Engineering (KSE 2022), Nha Trang, Vietnam, 2022, pp. 1–6, doi: 10.1109/KSE56063.2022.9953759.

\[6\] K. Thi-Thanh Nguyen et al., “Span detection for aspect-based sentiment analysis in Vietnamese,” in Proc. 35th Pacific Asia Conf. on Language, Information and Computation (PACLIC 35), Shanghai, China, 2021, pp. 318–328.

\[7\] D. Q. Nguyen and A. T. Nguyen, “PhoBERT: Pre-trained language models for Vietnamese,” in Findings of the Association for Computational Linguistics: EMNLP 2020, Online, 2020, pp. 1037–1042, doi: 10.18653/v1/2020.findings-emnlp.92.

\[8\] T. Vu, D. Q. Nguyen, D. Q. Nguyen, M. Dras, and M. Johnson, “VnCoreNLP: A Vietnamese natural language processing toolkit,” in Proc. 2018 Conf. of the North American Chapter of the ACL: Demonstrations, New Orleans, LA, USA, 2018, pp. 56–60, doi: 10.18653/v1/N18-5012. Mã nguồn và giấy phép: https://github.com/vncorenlp/VnCoreNLP

\[9\] T.-Y. Lin, P. Goyal, R. Girshick, K. He, and P. Dollár, “Focal loss for dense object detection,” in Proc. IEEE Int. Conf. on Computer Vision (ICCV), Venice, Italy, 2017, pp. 2980–2988, doi: 10.1109/ICCV.2017.324.

\[10\] Y. Zhang and X. Chen, “Explainable recommendation: A survey and new perspectives,” Foundations and Trends in Information Retrieval, vol. 14, no. 1, pp. 1–101, 2020, doi: 10.1561/1500000066.

\[11\] Y. Zhang, G. Lai, M. Zhang, Y. Zhang, Y. Liu, and S. Ma, “Explicit factor models for explainable recommendation based on phrase-level sentiment analysis,” in Proc. 37th Int. ACM SIGIR Conf. on Research and Development in Information Retrieval, Gold Coast, Australia, 2014, pp. 83–92, doi: 10.1145/2600428.2609579.

\[12\] X. He, T. Chen, M.-Y. Kan, and X. Chen, “TriRank: Review-aware explainable recommendation by modeling aspects,” in Proc. 24th ACM Int. Conf. on Information and Knowledge Management (CIKM 2015), Melbourne, Australia, 2015, pp. 1661–1670, doi: 10.1145/2806416.2806504.

\[13\] C. Musto, P. Lops, M. de Gemmis, and G. Semeraro, “Justifying recommendations through aspect-based sentiment analysis of users reviews,” in Proc. 27th ACM Conf. on User Modeling, Adaptation and Personalization (UMAP 2019), Larnaca, Cyprus, 2019, pp. 4–12, doi: 10.1145/3320435.3320457.

\[14\] C. Musto, G. Rossiello, M. de Gemmis, P. Lops, and G. Semeraro, “Combining text summarization and aspect-based sentiment analysis of users’ reviews to justify recommendations,” in Proc. 13th ACM Conf. on Recommender Systems (RecSys 2019), Copenhagen, Denmark, 2019, pp. 383–387, doi: 10.1145/3298689.3347024.

\[15\] E. Hasan, M. Rahman, C. Ding, J. X. Huang, and S. Raza, “Review-based recommender systems: A survey of approaches, challenges and future perspectives,” arXiv:2405.05562, 2024, doi: 10.48550/arXiv.2405.05562.

\[16\] Y. Gajula, “Sentiment-aware recommendation systems in e-commerce: A review from a natural language processing perspective,” arXiv:2505.03828, 2025, doi: 10.48550/arXiv.2505.03828.

\[17\] VinAI Research, “PhoBERT: Pre-trained language models for Vietnamese,” kho mã nguồn GitHub. \[Trực tuyến\]. Địa chỉ: https://github.com/VinAIResearch/PhoBERT (truy cập 14/12/2026). Nguồn cho dữ liệu huấn luyện của bản base-v2, giấy phép và khuyến nghị dùng RDRSegmenter.

\[18\] Spiegel Research Center, Northwestern University, “How online reviews influence sales,” 2017. \[Trực tuyến\]. Địa chỉ: https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales (truy cập 14/12/2026).

\[19\] Amazon, “Amazon’s new generative AI-powered audio feature synthesizes product summaries and reviews to make shopping easier,” About Amazon, 21/05/2025. \[Trực tuyến\]. Địa chỉ: https://www.aboutamazon.com/news/retail/amazon-ai-shopping-features-hear-the-highlights (truy cập 14/12/2026).

\[20\] Minh Hằng, “Shopee ra mắt 2 tính năng AI giúp để tăng tỷ lệ chuyển đổi,” BigSeller Blog, 19/03/2025. \[Trực tuyến\]. Địa chỉ: https://www.bigseller.com/blog/articleDetails/3050.htm (truy cập 14/12/2026).

\[21\] K. Q. Tran, Q. P.-M. Huynh, O. T.-H. Le, K. V. Nguyen, and N. L.-T. Nguyen, “ViTASA: New benchmark and methods for Vietnamese targeted aspect sentiment analysis for multiple textual domains,” Computer Speech & Language, vol. 93, Art. no. 101800, 2025.

\[22\] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, “On calibration of modern neural networks,” in Proc. 34th Int. Conf. on Machine Learning (ICML), Proceedings of Machine Learning Research, vol. 70, Sydney, Australia, 2017, pp. 1321–1330.

\[23\] Metric, “Thị trường TMĐT Việt Nam năm 2025 - Những chuyển dịch đáng chú ý,” Brands Vietnam, 19/01/2026. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/thi-truong-tmdt-viet-nam-nam-2025-nhung-chuyen-dich-dang-chu (truy cập 14/12/2026).

\[24\] An Khang, “Thế Giới Di Động (MWG) ghi nhận doanh thu thuần năm 2025 đạt kỷ lục 156.166 tỷ đồng,” Báo Pháp luật Việt Nam, 22/01/2026. \[Trực tuyến\]. Địa chỉ: https://doanhnhan.baophapluat.vn/the-gioi-di-dong-mwg-ghi-nhan-doanh-thu-thuan-nam-2025-dat-ky-luc-156-166-ty-dong.html (truy cập 14/12/2026).

\[25\] Mekong ASEAN, “MWG lãi kỷ lục, ‘ngồi không’ cũng có hơn 8 tỷ đồng mỗi ngày,” 31/01/2026. \[Trực tuyến\]. Địa chỉ: https://mekongasean.vn/mwg-lai-ky-luc-ngoi-khong-cung-co-hon-8-ty-dong-moi-ngay-51491.html (truy cập 14/12/2026).

\[26\] Quốc hội nước CHXHCN Việt Nam, Luật Thương mại điện tử, số 122/2025/QH15, thông qua ngày 10/12/2025, hiệu lực từ 01/7/2026.

\[27\] Quốc hội nước CHXHCN Việt Nam, Luật Bảo vệ dữ liệu cá nhân, số 91/2025/QH15, thông qua ngày 26/6/2025, hiệu lực từ 01/01/2026.

\[28\] P. Kotler and K. L. Keller, Marketing Management, 15th ed. Pearson, 2016.

\[29\] L. Luc Phan et al., “UIT-ViSFD: Vietnamese Smartphone Feedback Dataset,” kho mã nguồn GitHub. \[Trực tuyến\]. Địa chỉ: https://github.com/LuongPhan/UIT-ViSFD (truy cập 14/12/2026).

\[30\] ISO 20488:2018, Online consumer reviews - Principles and requirements for their collection, moderation and publication. Geneva, Switzerland: International Organization for Standardization, 2018.

\[31\] ISO 10002:2018, Quality management - Customer satisfaction - Guidelines for complaints handling in organizations, 3rd ed. Geneva, Switzerland: International Organization for Standardization, 2018.

\[32\] Google Cloud, “MLOps: Continuous delivery and automation pipelines in machine learning,” Cloud Architecture Center, cập nhật 28/08/2024. \[Trực tuyến\]. Địa chỉ: https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning (truy cập 14/12/2026).

\[33\] Object Management Group, OMG Unified Modeling Language (OMG UML), Version 2.5.1, OMG Document formal/17-12-05, Dec. 2017.

\[34\] Object Management Group, Business Process Model and Notation (BPMN), Version 2.0.2, OMG Document formal/13-12-09, Dec. 2013.

\[35\] The Partnering Group and ECR Best Practices Operating Committee, Category Management Report: Enhancing Consumer Value in the Grocery Industry, 1995.

\[36\] J. W. Tukey, Exploratory Data Analysis. Reading, MA, USA: Addison-Wesley, 1977.

\[37\] D. A. Garvin, “Competing on the eight dimensions of quality,” Harvard Business Review, pp. 101–109, Nov.–Dec. 1987.

\[38\] C. Van Dinh and S. T. Luu, “Metadata integration for spam reviews detection on Vietnamese e-commerce websites,” International Journal of Asian Language Processing, 2024, doi: 10.1142/S2717554524500024.

\[39\] D. C. Montgomery, Introduction to Statistical Quality Control, 8th ed. Hoboken, NJ, USA: Wiley, 2019.

\[40\] D. V. Thin and N. L.-T. Nguyen, “Aspect-category based sentiment analysis with unified sequence-to-sequence transfer transformers,” VNU Journal of Science: Computer Science and Communication Engineering, vol. 39, no. 2, pp. 79–89, 2023, doi: 10.25073/2588-1086/vnucsce.662.

\[41\] Q.-N. Nguyen, T. C. Phan, D.-V. Nguyen, and K. V. Nguyen, “ViSoBERT: A pre-trained language model for Vietnamese social media text processing,” in Proc. 2023 Conf. on Empirical Methods in Natural Language Processing (EMNLP 2023), Singapore, 2023, pp. 5191–5207, doi: 10.18653/v1/2023.emnlp-main.315.

\[42\] A. Conneau, K. Khandelwal, N. Goyal, V. Chaudhary, G. Wenzek, F. Guzmán, E. Grave, M. Ott, L. Zettlemoyer, and V. Stoyanov, “Unsupervised cross-lingual representation learning at scale,” in Proc. 58th Annual Meeting of the ACL, Online, 2020, pp. 8440–8451, doi: 10.18653/v1/2020.acl-main.747.

\[43\] L. Phan, H. Tran, H. Nguyen, and T. H. Trinh, “ViT5: Pretrained text-to-text transformer for Vietnamese language generation,” in Proc. 2022 Conf. of the North American Chapter of the ACL: Human Language Technologies: Student Research Workshop, Seattle, WA, USA, 2022, pp. 136–142, doi: 10.18653/v1/2022.naacl-srw.18.

\[44\] D. Q. Nguyen, D. Q. Nguyen, T. Vu, M. Dras, and M. Johnson, “A fast and accurate Vietnamese word segmenter,” in Proc. 11th Int. Conf. on Language Resources and Evaluation (LREC 2018), Miyazaki, Japan, 2018, pp. 2582–2587.

\[45\] V.-T. Tran, “pyvi - Python Vietnamese core NLP toolkit,” kho mã nguồn GitHub. \[Trực tuyến\]. Địa chỉ: https://github.com/trungtv/pyvi (truy cập 14/12/2026).

\[46\] Underthesea NLP, “underthesea - Vietnamese NLP toolkit,” kho mã nguồn GitHub. \[Trực tuyến\]. Địa chỉ: https://github.com/undertheseanlp/underthesea (truy cập 14/12/2026).

\[47\] Stack Overflow, “2025 Developer Survey - Technology,” 2025. \[Trực tuyến\]. Địa chỉ: https://survey.stackoverflow.co/2025/technology (truy cập 14/12/2026).

\[48\] FastAPI, tài liệu chính thức, gồm mục “Concurrency and async / await.” \[Trực tuyến\]. Địa chỉ: https://fastapi.tiangolo.com/ và https://fastapi.tiangolo.com/async/ (truy cập 14/12/2026).

\[49\] Django REST framework, “Schemas,” API Guide. \[Trực tuyến\]. Địa chỉ: https://www.django-rest-framework.org/api-guide/schemas/ (truy cập 14/12/2026).

\[50\] Pallets, “Using async and await,” tài liệu Flask. \[Trực tuyến\]. Địa chỉ: https://flask.palletsprojects.com/en/stable/async-await/ (truy cập 14/12/2026).

\[51\] The PostgreSQL Global Development Group, PostgreSQL 16 Documentation: Aggregate Expressions; Partial Indexes; JSON Types; Explicit Locking. \[Trực tuyến\]. Địa chỉ: https://www.postgresql.org/docs/16/ (truy cập 14/12/2026).

\[52\] Oracle, “CHECK Constraints,” MySQL 8.4 Reference Manual, mục 15.1.20.6. \[Trực tuyến\]. Địa chỉ: https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html (truy cập 14/12/2026).

\[53\] MongoDB, Inc., “On-Demand Materialized Views,” MongoDB Manual; và “Server Side Public License (SSPL).” \[Trực tuyến\]. Địa chỉ: https://www.mongodb.com/docs/manual/core/materialized-views/ (truy cập 14/12/2026).

\[54\] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, “BERT: Pre-training of deep bidirectional transformers for language understanding,” in Proc. 2019 Conf. of the North American Chapter of the ACL: Human Language Technologies, Minneapolis, MN, USA, 2019, pp. 4171–4186, doi: 10.18653/v1/N19-1423.

\[55\] Angular, “Angular versioning and releases,” tài liệu chính thức. \[Trực tuyến\]. Địa chỉ: https://angular.dev/reference/releases (truy cập 14/12/2026).

\[56\] Vue.js, “Vue 2 is now EOL,” The Vue Point (Vue.js Blog). \[Trực tuyến\]. Địa chỉ: https://blog.vuejs.org/posts/vue-2-eol (truy cập 14/12/2026).

\[57\] endoflife.date, “React.” \[Trực tuyến\]. Địa chỉ: https://endoflife.date/react (truy cập 03/11/2026).

\[58\] TechNave, “AI Lazzie coming soon on Lazada app as a new AI shopping assistant,” 29/10/2024. \[Trực tuyến\]. Địa chỉ: https://technave.com/gadget/AI-Lazzie-coming-soon-on-Lazada-app-as-a-new-AI-shopping-assistant-40506.html (truy cập 14/12/2026).

\[59\] e27, “AI at the core: Lazada shows how tech can supercharge sellers and shoppers,” 11/09/2025. \[Trực tuyến\]. Địa chỉ: https://e27.co/ai-at-the-core-lazada-shows-how-tech-can-supercharge-sellers-and-shoppers-20250911/ (truy cập 14/12/2026).

\[60\] YouNet Media, “Chính thức ra mắt: SocialHeat Generation 3 - phiên bản nâng cấp của nền tảng Social Listening,” Brands Vietnam, 2025. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/346122-chinh-thuc-ra-mat-socialheat-generation-3-phien-ban-nang-cap-cua-nen-tang-social-listening (truy cập 14/12/2026).

\[61\] YouNet Media, “YouNet Media ra mắt AI-Enhanced Social Listening Dashboard,” Brands Vietnam. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/younet-media-ra-mat-ai-enhanced-social-listening-dashboard (truy cập 14/12/2026).

\[62\] YouNet ECI, “Theo dõi và phân tích đối thủ cạnh tranh bằng sức mạnh dữ liệu thương mại điện tử,” Brands Vietnam. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/337480-theo-doi-va-phan-tich-doi-thu-canh-tranh-bang-suc-manh-du-lieu-thuong-mai-dien-tu (truy cập 14/12/2026).

\[63\] N. Nguyễn (Buzzmetrics), “Vén màn bí mật công nghệ phân tích sentiment (cảm xúc) của các Social Listening Tool,” Brands Vietnam. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/1412-ven-man-bi-mat-cong-nghe-phan-tich-sentiment-cam-xuc-cua-cac-social-listening-tool (truy cập 14/12/2026).

\[64\] Reputa - Trung tâm Dịch vụ dữ liệu và Trí tuệ nhân tạo Viettel, “Social Listening Reputa: Giải pháp công nghệ ứng dụng cho doanh nghiệp,” Brands Vietnam. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/329148-Social-Listening-Reputa-Giai-phap-cong-nghe-ung-dung-cho-Doanh-nghiep (truy cập 14/12/2026).

\[65\] Kompa, “Kompa: AI-Driven Social Listening giải mã sâu cảm xúc - chạm gần hơn đến khách hàng thời AI,” Brands Vietnam. \[Trực tuyến\]. Địa chỉ: https://www.brandsvietnam.com/congdong/topic/346398-kompa-ai-driven-social-listening-giai-ma-sau-cam-xuc-cham-gan-hon-den-khach-hang-thoi-ai (truy cập 14/12/2026).

\[66\] M. T. Ribeiro, T. Wu, C. Guestrin, and S. Singh, “Beyond accuracy: Behavioral testing of NLP models with CheckList,” in Proc. 58th Annual Meeting of the ACL, Online, 2020, pp. 4902–4912, doi: 10.18653/v1/2020.acl-main.442.

\[67\] B. Yurdakul and J. Naranjo, “Statistical properties of the population stability index,” Journal of Risk Model Validation, vol. 14, no. 4, pp. 89–100, Dec. 2020, doi: 10.21314/JRMV.2020.227.

\[68\] J. Lu, A. Liu, F. Dong, F. Gu, J. Gama, and G. Zhang, “Learning under concept drift: A review,” IEEE Transactions on Knowledge and Data Engineering, vol. 31, no. 12, pp. 2346–2363, Dec. 2019, doi: 10.1109/TKDE.2018.2876857.

\[69\] R. Dror, G. Baumer, S. Shlomov, and R. Reichart, “The hitchhiker’s guide to testing statistical significance in natural language processing,” in Proc. 56th Annual Meeting of the ACL (Volume 1: Long Papers), Melbourne, Australia, 2018, pp. 1383–1392, doi: 10.18653/v1/P18-1128.

\[70\] Google, “How Lighthouse calculates your overall Performance score,” Chrome for Developers. \[Trực tuyến\]. Địa chỉ: https://developer.chrome.com/docs/lighthouse/performance/performance-scoring (truy cập 01/12/2026).

\[71\] Google, “How the Core Web Vitals metrics thresholds were defined,” web.dev. \[Trực tuyến\]. Địa chỉ: https://web.dev/articles/defining-core-web-vitals-thresholds (truy cập 01/12/2026).

\[72\] J. Wei and K. Zou, “EDA: Easy data augmentation techniques for boosting performance on text classification tasks,” in Proc. 2019 Conf. on Empirical Methods in Natural Language Processing and 9th Int. Joint Conf. on Natural Language Processing (EMNLP-IJCNLP), Hong Kong, China, 2019, pp. 6382–6388, doi: 10.18653/v1/D19-1670.

\[73\] R. Sennrich, B. Haddow, and A. Birch, “Improving neural machine translation models with monolingual data,” in Proc. 54th Annual Meeting of the ACL (Volume 1: Long Papers), Berlin, Germany, 2016, pp. 86–96, doi: 10.18653/v1/P16-1009.

PHỤ LỤC

Phụ lục A - Sơ đồ quy trình nghiệp vụ

Quy ước màu: viền xanh lục đánh dấu bước hệ thống thực hiện tự động; viền cam đánh dấu bước con người quyết định; viền tím đánh dấu hoạt động của khách hàng. Hộp viền nét đứt là bước bổ sung so với khung tham chiếu của quy trình. Các sơ đồ vẽ theo luồng ở mục 5.1.1; sơ đồ QT-02 (đánh giá sau mua và xử lý phản hồi) có ghi chú các bước thuộc Giai đoạn 2.

Hình A.1 là bản đồ tổng thể; Hình A.2 đến Hình A.7 là sơ đồ của từng quy trình.

Hình A.1 cho thấy sáu quy trình QT-01 đến QT-06 nối với nhau và với các bên ngoài hệ thống; mỗi mũi tên là một điểm chuyển giữa hai quy trình, ví dụ đơn hàng tạo ở QT-01 được xử lý ở QT-06.

***Hình A.1.** Bản đồ quy trình nghiệp vụ*

Hình A.2 là sơ đồ hoạt động của QT-01, đi từ lúc khách hàng chọn các khía cạnh ưu tiên, xem gợi ý, đặt hàng, thanh toán đến khi đơn chuyển sang chờ xác nhận; các bước khớp với Bảng 5.5.

***Hình A.2.** Sơ đồ hoạt động UML của QT-01 - Mua hàng trực tuyến*

Hình A.3 là sơ đồ hoạt động của QT-06, gồm kiểm tra và xác nhận đơn, nhánh hủy đơn kèm hoàn tồn kho và hoàn tiền, giao hàng, rồi mở quyền viết đánh giá; các bước khớp với Bảng 5.17.

***Hình A.3.** Sơ đồ hoạt động UML của QT-06 - Xử lý đơn hàng*

Hình A.4 là sơ đồ hoạt động của QT-04, từ khi theo dõi chỉ số và kích hoạt tái huấn luyện đến hai điểm duyệt: duyệt đưa mô hình mới vào vận hành và duyệt công bố kết quả phân tích lại; các bước khớp với Bảng 5.14.

***Hình A.4.** Sơ đồ hoạt động UML của QT-04 - Kiểm soát chất lượng phân tích và cập nhật mô hình*

Hình A.5 là sơ đồ hoạt động của QT-02, từ khi khách hàng viết đánh giá, hệ thống gắn tag tự động, người viết xác nhận khía cạnh, đến các cổng kiểm duyệt, cổng tin cậy và hàng đợi sàng lọc; các bước khớp với Bảng 5.9.

***Hình A.5.** Sơ đồ hoạt động UML của QT-02 - Đánh giá sau mua và xử lý phản hồi*

Hình A.6 là sơ đồ BPMN của QT-03, gồm luồng rà soát mức độ hài lòng theo khía cạnh của quản lý ngành hàng và nhánh QT-03b đưa sản phẩm mới vào danh mục; các bước khớp với Bảng 5.11 và Bảng 5.12.

***Hình A.6.** Sơ đồ BPMN của QT-03 - Quản lý danh mục hàng hóa, kèm nhánh QT-03b*

Hình A.7 là sơ đồ hoạt động của QT-05, gồm ba đường tiếp nhận yêu cầu, hai nhánh xử lý cho sản phẩm và dịch vụ, và luồng báo cáo định kỳ; các bước khớp với Bảng 5.16.

***Hình A.7.** Sơ đồ hoạt động UML của QT-05 - Xử lý khiếu nại và phản hồi dịch vụ*

Phụ lục B - Đặc tả use case của khu quản trị và hỗ trợ

Các bảng dưới đây đặc tả mười lăm use case chưa trình bày ở mục 5.1.3. Tám use case thuộc Giai đoạn 1: UC12, UC15, UC16 và UC19–UC23. Bảy use case thuộc Giai đoạn 2: UC05, UC11, UC13, UC14, UC17, UC18 và UC-A3; chúng được đặc tả sớm vì quyết định cấu trúc dữ liệu đã có từ Giai đoạn 1, riêng UC05 (so sánh sản phẩm) vì giao diện so sánh đã dựng. Màn hình tương ứng ở Bảng 5.57, điểm cuối ở Phụ lục C. UC09 (lưu tiêu chí ưu tiên) sẽ được đặc tả khi bước vào Giai đoạn 2.

***Bảng B.1.** Đặc tả use case UC11 - Gửi yêu cầu hỗ trợ*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC11 - Gửi yêu cầu hỗ trợ</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Người mua</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người mua gửi khiếu nại hoặc câu hỏi về sản phẩm, đơn hàng và nhận mã yêu cầu để theo dõi</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người mua đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người mua mở trang hỗ trợ từ Đơn hàng của tôi hoặc từ chi tiết một đơn.</p>
<p>2. Người mua chọn đơn và sản phẩm liên quan (không bắt buộc), chủ đề, nhập mô tả và email nhận phản hồi.</p>
<p>3. Hệ thống kiểm tra dữ liệu và gọi UC-A1 để gắn sẵn khía cạnh được nhắc tới trong mô tả.</p>
<p>4. Hệ thống cấp mã yêu cầu, lưu ở trạng thái mới tiếp nhận và gửi email xác nhận đã tiếp nhận.</p>
<p>5. Hệ thống hiển thị mã yêu cầu; yêu cầu xuất hiện trong danh sách Yêu cầu của tôi.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Đơn được chọn không thuộc người mua: hệ thống từ chối.</p>
<p>3a. Mô tả rỗng hoặc dài quá 2.000 ký tự: hệ thống báo lỗi theo trường.</p>
<p>4a. Gửi email thất bại: yêu cầu vẫn được lưu, mã vẫn hiện trên giao diện, hệ thống gửi lại sau.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Mã yêu cầu là duy nhất và là phương tiện theo dõi (ISO 10002, điều 7.3 và 7.4). Ngoài đường này, hệ thống tự mở yêu cầu từ đánh giá dạng câu hỏi có khía cạnh bị chê (QT-02, bước 10)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Một yêu cầu ở trạng thái mới tiếp nhận, có mã, khía cạnh và mã đơn nếu có</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>C7, B5</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.2.** Đặc tả use case UC12 - Xem bảng điều khiển phản hồi theo khía cạnh*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC12 - Xem bảng điều khiển phản hồi theo khía cạnh</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản lý ngành hàng</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Xem tổng quan mức độ hài lòng theo từng khía cạnh và từng sản phẩm để định vị vấn đề (QT-03, bước 3 và 5)</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Quản lý ngành hàng đã đăng nhập; có ít nhất một lượt phân tích đã công bố</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản lý ngành hàng mở bảng điều khiển.</p>
<p>2. Hệ thống đọc lượt phân tích đã công bố, hiển thị chỉ số tổng hợp và ma trận điểm chê đã làm mịn theo sản phẩm và khía cạnh, mỗi ô kèm số lượt nhắc.</p>
<p>3. Quản lý ngành hàng lọc theo thời gian (7, 30, 90 ngày gần nhất hoặc toàn bộ, theo ngày đăng đánh giá) và hãng; hệ thống tính lại.</p>
<p>4. Quản lý ngành hàng chọn một ô; hệ thống hiển thị phân bố khen, chê, trung tính, và trung vị điểm chê của khía cạnh đó trên các sản phẩm (hàng rào IQR thuộc UC13), kèm liên kết tới các đánh giá tạo nên con số (UC16).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Ô có dưới 8 lượt nhắc: hiển thị chưa đủ dữ liệu, không hiện tỉ lệ.</p>
<p>3a. Bộ lọc không có dữ liệu: thông báo và giữ nguyên bộ lọc.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Chỉ đọc lượt đã công bố; chỉ đánh giá có đối tượng phản hồi là sản phẩm được tính (Bảng 5.8)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B1</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.3.** Đặc tả use case UC13 - Xem cảnh báo khía cạnh bất thường*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC13 - Xem cảnh báo khía cạnh bất thường («extend» UC12)</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản lý ngành hàng</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Xem các cặp sản phẩm, khía cạnh bị gắn cờ chê bất thường hoặc tốt bất thường theo quy tắc IQR hai tầng</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Lượt đã công bố có ít nhất một cờ bất thường</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Thanh điều hướng hiển thị số cảnh báo chưa xem.</p>
<p>2. Bảng điều khiển liệt kê cảnh báo; mỗi cảnh báo nêu sản phẩm, khía cạnh, điểm chê đã làm mịn, trung vị, hàng rào và số lượt nhắc, theo mẫu khuyến nghị ở mục 5.3.6.</p>
<p>3. Quản lý ngành hàng mở chi tiết hoặc đọc các đánh giá liên quan (UC16).</p>
<p>4. Quản lý ngành hàng đánh dấu đã xem; cảnh báo chuyển vào lịch sử.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th>2a. Không có cảnh báo: hiển thị trạng thái không có bất thường.</th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Chỉ xét sản phẩm có từ 8 lượt nhắc tới khía cạnh đó; khuyến nghị là đề xuất, quyết định nhập hàng thuộc về quản lý ngành hàng</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Trạng thái đã xem của cảnh báo được ghi lại</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B4</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.4.** Đặc tả use case UC14 - Kết xuất báo cáo*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC14 - Kết xuất báo cáo («extend» UC12)</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản lý ngành hàng</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Kết xuất số liệu đang xem theo bộ lọc hiện tại ra tệp</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Đang ở bảng điều khiển</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản lý ngành hàng chọn Kết xuất báo cáo, chọn CSV hoặc PDF.</p>
<p>2. Hệ thống tạo tệp theo bộ lọc hiện tại, ghi rõ mã lượt phân tích và thời điểm kết xuất.</p>
<p>3. Trình duyệt tải tệp về.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th>2a. Không có dữ liệu theo bộ lọc: hệ thống báo không có gì để kết xuất.</th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Tệp không chứa thông tin định danh người viết đánh giá hay thông tin nhận hàng</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Lần kết xuất được ghi vào nhật ký thao tác</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S3</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.5.** Đặc tả use case UC15 - Quản lý danh mục sản phẩm và tồn kho*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC15 - Quản lý danh mục sản phẩm và tồn kho</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản lý ngành hàng</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Thêm, sửa, ngừng kinh doanh sản phẩm; nhập và điều chỉnh tồn kho thủ công</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Quản lý ngành hàng đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản lý ngành hàng mở danh sách sản phẩm, lọc theo hãng, tình trạng tồn kho hoặc trạng thái kinh doanh.</p>
<p>2. Chọn Thêm hoặc Sửa; nhập tên, hãng, mã sản phẩm, giá, mô tả, ảnh và thông số kỹ thuật.</p>
<p>3. Hệ thống kiểm tra và lưu.</p>
<p>4. Để điều chỉnh tồn kho, chọn loại điều chỉnh (nhập hàng, kiểm kê, hư hỏng hoặc thất lạc), số lượng và ghi chú; hệ thống cập nhật tồn kho và ghi một dòng lịch sử kèm người thực hiện.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Ngừng kinh doanh: hệ thống yêu cầu xác nhận; sản phẩm ẩn khỏi cửa hàng và không thêm được vào giỏ, dòng giỏ đang có được đánh dấu ngừng bán; đơn đang xử lý và đánh giá cũ giữ nguyên.</p>
<p>3a. Giá không lớn hơn 0 hoặc mã sản phẩm trùng: báo lỗi theo trường.</p>
<p>4a. Điều chỉnh làm tồn kho âm: hệ thống từ chối.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Việc trừ và hoàn tồn khi đặt, hủy đơn do hệ thống tự làm (C9, B7) và cũng được ghi vào lịch sử tồn kho. Sản phẩm mới nhận điểm khởi đầu P_global và trạng thái sản phẩm mới (QT-03b)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Thông tin sản phẩm và lịch sử tồn kho được cập nhật</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B6, B8</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.6.** Đặc tả use case UC16 - Tra cứu đánh giá theo khía cạnh và cực cảm xúc*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC16 - Tra cứu đánh giá theo khía cạnh và cực cảm xúc</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Chuyên viên CSKH, Quản lý ngành hàng</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Tìm các đánh giá theo khía cạnh, cực, đối tượng phản hồi và độ tin cậy để xử lý khiếu nại hoặc tìm nguyên nhân</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Người dùng đã đăng nhập với một trong hai vai trò</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng mở trang tra cứu.</p>
<p>2. Lọc theo sản phẩm, khía cạnh, cực, độ tin cậy, nguồn đánh giá và từ khóa; bộ lọc đối tượng phản hồi có khi bổ sung UC-A3.</p>
<p>3. Hệ thống trả danh sách đánh giá kèm toàn bộ nhãn và độ tin cậy, đánh dấu nhãn đang chờ xác nhận.</p>
<p>4. Từ một kết quả, người dùng mở đơn liên quan ở dạng chỉ đọc (mã đơn, trạng thái, ngày giao, thanh toán, sản phẩm), mở yêu cầu hỗ trợ (UC18) hoặc chuyển nhãn sang rà soát (UC17).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th>3a. Không có kết quả: gợi ý bỏ bớt bộ lọc.</th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Đánh giá không hiển thị thông tin định danh người viết; khi mở đơn liên quan, thông tin nhận hàng không hiển thị với hai vai trò này</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B2</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.7.** Đặc tả use case UC17 - Sàng lọc bình luận đã gắn tag*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC17 - Sàng lọc bình luận đã gắn tag</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Chuyên viên CSKH</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Xử lý hàng đợi gồm nhãn dưới ngưỡng τ, nhãn người viết đã sửa khác mô hình, bình luận bị gắn cờ kiểm duyệt và bình luận không liên quan (QT-02, bước 8)</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Chuyên viên CSKH đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Chuyên viên mở hàng đợi, chọn nhóm; hệ thống xếp các mục theo mức rủi ro. Mỗi mục ở một trong ba trạng thái: cần xử lý, đang xử lý, đã xử lý.</p>
<p>2. Chọn một mục; hệ thống hiển thị nội dung, số sao, nhãn của mô hình kèm độ tin cậy, phần người viết đã sửa nếu có, và đối tượng phản hồi. Chuyên viên bấm Nhận xử lý; mục chuyển sang đang xử lý và chỉ người nhận được thao tác.</p>
<p>3. Chuyên viên chọn một trong bốn việc: duyệt đăng hoặc xác nhận nhãn; sửa nhãn rồi duyệt; đổi đối tượng và chuyển bộ phận; từ chối kèm lý do.</p>
<p>4. Hệ thống áp dụng: nhãn được xác nhận vào thống kê ở lượt kế tiếp, nhãn đã sửa vào kho dữ liệu phản hồi cho QT-04, bình luận bị từ chối không hiển thị; ghi nhật ký và chuyển sang mục kế tiếp.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Chuyên viên bấm Trả lại hàng đợi: mục quay về cần xử lý.</p>
<p>2b. Người nhận giữ mục quá 1 tiếng mà chưa xử lý xong: chuyên viên khác được nhận thay.</p>
<p>3a. Mục vừa được chuyên viên khác xử lý: hệ thống báo và tải mục kế tiếp.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Mỗi nhãn chỉ rà soát một lần. Bình luận có nhãn dưới ngưỡng vẫn hiển thị bình thường; chỉ bình luận bị gắn cờ kiểm duyệt mới bị giữ lại. Tại mỗi thời điểm, một mục chỉ do một chuyên viên giữ, tối đa 1 tiếng</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Trạng thái rà soát của nhãn, trạng thái hiển thị và đối tượng phản hồi của bình luận được cập nhật</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B3</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.8.** Đặc tả use case UC18 - Xử lý yêu cầu hỗ trợ*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC18 - Xử lý yêu cầu hỗ trợ («include» UC16)</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Chuyên viên CSKH</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Xử lý một yêu cầu hỗ trợ từ lúc tiếp nhận tới khi đóng (QT-05)</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Chuyên viên CSKH đã đăng nhập; có yêu cầu chưa đóng</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Chuyên viên mở hàng đợi yêu cầu, lọc theo trạng thái và khía cạnh.</p>
<p>2. Chọn một yêu cầu; hệ thống hiển thị khách hàng, đơn liên quan, nội dung, khía cạnh đã gắn và các đánh giá cùng khía cạnh, cùng cực chê của sản phẩm đó (UC16).</p>
<p>3. Chuyên viên xác định khiếu nại cá biệt hay lặp lại; với khiếu nại lặp lại, hệ thống gửi tín hiệu tới quản lý ngành hàng kèm các đánh giá liên quan.</p>
<p>4. Chuyên viên soạn phản hồi từ mẫu và gửi cho khách; yêu cầu chuyển sang đã phản hồi.</p>
<p>5. Chuyên viên đóng yêu cầu; hệ thống lưu hồ sơ và liên kết với các đánh giá đã tra cứu.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Yêu cầu do hệ thống tự mở từ một đánh giá: hiển thị đánh giá gốc thay cho nội dung khách gửi.</p>
<p>3a. Yêu cầu về dịch vụ (người bán, vận chuyển, nền tảng): chuyên viên tra đơn hàng và lịch sử trạng thái, gửi bộ phận phụ trách yêu cầu xác minh kèm hạn trả lời, ghi kết quả xác minh vào hồ sơ rồi mới phản hồi khách (QT-05, bước 4').</p>
<p>5a. Yêu cầu chưa được phản hồi: không cho đóng.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Khiếu nại được coi là lặp lại khi nhiều khách cùng phản ánh một khía cạnh của cùng sản phẩm, hoặc khía cạnh đó đang có cờ chê bất thường (UC13)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Trạng thái và lịch sử của yêu cầu được cập nhật</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>B5</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.9.** Đặc tả use case UC19 - Quản lý tài khoản và phân quyền*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC19 - Quản lý tài khoản và phân quyền</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản trị hệ thống</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Tạo tài khoản nhân viên, đổi vai trò, khóa và mở khóa tài khoản</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Quản trị hệ thống đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản trị viên mở danh sách tài khoản, lọc theo vai trò; bảng tài khoản sắp xếp được theo từng cột và chọn được số dòng mỗi trang.</p>
<p>2. Tạo tài khoản nhân viên với họ tên, email công việc, vai trò và mật khẩu ban đầu, tối thiểu 8 ký tự; quản trị viên trao mật khẩu này trực tiếp cho nhân viên. Không tạo được tài khoản vai trò người mua.</p>
<p>3. Đổi vai trò, khóa hoặc mở khóa một tài khoản.</p>
<p>4. Hệ thống áp dụng, hủy mọi phiên đăng nhập của tài khoản vừa bị khóa và ghi nhật ký thao tác.</p>
<p>5. Quản trị viên xem nhật ký thao tác, mới nhất trước: người thực hiện, thao tác, đối tượng, chi tiết và thời điểm.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Email đã tồn tại: báo lỗi.</p>
<p>2b. Mật khẩu ban đầu dưới 8 ký tự: báo lỗi tại ô mật khẩu.</p>
<p>3a. Quản trị viên tự khóa hoặc tự đổi vai trò của chính mình: hệ thống không cho phép.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Mỗi tài khoản đúng một vai trò; người mua tự đăng ký; tài khoản không bị xóa mà chỉ bị khóa, để giữ lịch sử thao tác. Nhật ký ghi các thao tác: tạo tài khoản, đổi vai trò, khóa, mở khóa; chạy lượt phân tích; duyệt hoặc từ chối mô hình; duyệt hoặc từ chối công bố; khôi phục mô hình; đổi lịch chạy và lượt theo lịch bị bỏ qua</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Tài khoản và nhật ký thao tác được cập nhật</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S2, NF-04</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.10.** Đặc tả use case UC20 - Theo dõi thông số mô hình*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC20 - Theo dõi thông số mô hình</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản trị hệ thống</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Theo dõi chất lượng và vận hành của mô hình đang hoạt động, xem các phiên bản</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Quản trị hệ thống đã đăng nhập</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản trị viên mở trang mô hình.</p>
<p>2. Hệ thống hiển thị phiên bản đang hoạt động; chỉ số trên tập kiểm thử gồm macro F1 hai tác vụ, F1 từng khía cạnh và ECE; các tham số T, τ, ngưỡng Đánh giá khác và C; biểu đồ các chỉ số theo dõi qua những lượt batch gần nhất (Bảng 5.55), mỗi chỉ số kèm giá trị nền, ngưỡng và cờ; số đánh giá có phần người viết sửa tích lũy từ chu kỳ trước, so với mốc bắt đầu chu kỳ kế tiếp, và số ngày kể từ lần huấn luyện trước.</p>
<p>3. Quản trị viên xem danh sách phiên bản, mở phiên bản ứng viên để duyệt (UC22) hoặc chọn khôi phục một phiên bản đã ngừng dùng; phiên bản đó trở lại làm ứng viên.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Một chỉ số có cờ vượt ngưỡng ở lượt gần nhất: chỉ số được tô màu cảnh báo; nếu đó là chỉ số có nhãn và cờ bật ở hai lượt liên tiếp, trang hiện gợi ý bắt đầu chu kỳ tinh chỉnh lại (QT-04).</p>
<p>2b. Lượt có cỡ mẫu dưới mức tối thiểu: chỉ số ghi “chưa đủ mẫu” và không được xét cờ.</p>
<p>3a. Đã có một ứng viên, hoặc phiên bản được chọn không ở trạng thái ngừng dùng: hệ thống từ chối khôi phục.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Tại mỗi thời điểm có tối đa một ứng viên. Khôi phục phiên bản cũ đi qua đúng hai điểm duyệt như một mô hình mới</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu, trừ khi khôi phục: phiên bản trở lại trạng thái ứng viên và nhật ký thao tác có thêm một dòng</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S2, NF-01, NF-03</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.11.** Đặc tả use case UC21 - Chạy phân tích theo batch*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC21 - Chạy phân tích theo batch («include» UC-A1, UC-A3)</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản trị hệ thống</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Phân tích các đánh giá theo lượt, tính thống kê và cờ bất thường</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Có một mô hình đang hoạt động; không có lượt nào đang chạy</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản trị viên bấm chạy ngay, hoặc lượt chạy tự bắt đầu theo lịch quản trị viên đã đặt (bật hoặc tắt, chu kỳ theo ngày, giờ chạy), hoặc hệ thống tạo lượt sau điểm duyệt thứ nhất (UC22).</p>
<p>2. Hệ thống tạo lượt chạy gắn với phiên bản mô hình, gọi UC-A1 (và UC-A3) cho từng đánh giá trong phạm vi.</p>
<p>3. Hệ thống tính thống kê theo sản phẩm và khía cạnh, cờ bất thường theo IQR.</p>
<p>4. Lượt theo lịch chỉ phân tích đánh giá mới, chạy bằng mô hình đang hoạt động; thống kê tính trên kết quả hiệu lực của toàn bộ đánh giá đang hiển thị (mục 5.3.3); công bố ngay.</p>
<p>5. Lượt chạy lại toàn bộ dữ liệu sau khi đổi mô hình: chuyển sang chờ công bố và sinh báo cáo khác biệt (UC23).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>1a. Đang có lượt khác chạy: từ chối yêu cầu mới; lượt theo lịch đến hạn thì chờ lượt đó kết thúc.</p>
<p>1b. Còn lượt chờ công bố: lượt theo lịch bị bỏ qua và ghi nhật ký; yêu cầu chạy ngay chỉ gồm đánh giá mới bị từ chối.</p>
<p>2a. Lỗi giữa chừng, kể cả khi tiến trình dừng đột ngột và khởi động lại: lượt bị đánh dấu thất bại, lượt đã công bố giữ nguyên.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Giao diện chỉ đọc lượt đã công bố; tại mỗi thời điểm có đúng một lượt đã công bố (Bảng 5.45)</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Một lượt mới với kết quả và thống kê đầy đủ</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S5</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.12.** Đặc tả use case UC22 - Duyệt đưa mô hình mới vào vận hành*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC22 - Duyệt đưa mô hình mới vào vận hành</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản trị hệ thống</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Điểm duyệt thứ nhất của QT-04: quyết định mô hình ứng viên có thay mô hình hiện hành hay không</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Có một phiên bản ứng viên đã hiệu chuẩn T, chọn τ và đánh giá trên tập mốc và phần dữ liệu phản hồi giữ lại</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản trị viên mở phiên bản ứng viên.</p>
<p>2. Hệ thống so sánh chỉ số với mô hình hiện hành trên cùng tập mốc và phần dữ liệu phản hồi giữ lại, kèm khoảng tin cậy bootstrap của chênh lệch (mục 5.3.6), và đánh dấu các khía cạnh giảm có ý nghĩa.</p>
<p>3. Quản trị viên nhập ghi chú và duyệt.</p>
<p>4. Hệ thống đặt ứng viên làm mô hình đang hoạt động cho các phân tích mới, chuyển mô hình cũ sang ngừng dùng và tạo lượt chạy lại toàn bộ dữ liệu (UC21).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th>3a. Mô hình mới không thỏa các điều kiện ở mục 5.3.6: quản trị viên giữ mô hình hiện hành; ứng viên chuyển sang ngừng dùng.</th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Người duyệt, thời điểm và ghi chú được ghi vết riêng. Số liệu công khai vẫn đọc lượt cũ cho tới điểm duyệt thứ hai</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Trạng thái các phiên bản mô hình được cập nhật</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S5</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.13.** Đặc tả use case UC23 - Duyệt công bố kết quả phân tích lại*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC23 - Duyệt công bố kết quả phân tích lại</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Quản trị hệ thống</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Điểm duyệt thứ hai của QT-04: quyết định có thay số liệu công khai bằng kết quả chạy lại hay không</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Có một lượt ở trạng thái chờ công bố</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Quản trị viên mở lượt chờ công bố.</p>
<p>2. Hệ thống hiển thị báo cáo khác biệt: số sản phẩm đổi hạng và biên độ, thay đổi sản phẩm đứng đầu từng khía cạnh, tỉ lệ bình luận đảo cực kèm mẫu, sản phẩm vào hoặc ra trạng thái chưa đủ dữ liệu.</p>
<p>3. Nếu tỉ lệ đảo cực vượt ngưỡng kiểm tay (giá trị cấu hình, mặc định 3%; một bình luận đảo cực khi có ít nhất một khía cạnh có mặt ở cả hai lượt mà cực khác nhau), quản trị viên kiểm mẫu và xác nhận đã kiểm.</p>
<p>4. Quản trị viên duyệt công bố; hệ thống đặt lượt này là đã công bố, lượt trước thành đã thay thế; cửa hàng, bảng điều khiển và gợi ý đọc số liệu mới.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>3a. Chưa xác nhận đã kiểm mẫu: không cho duyệt.</p>
<p>4a. Quản trị viên từ chối: lượt chuyển sang bị từ chối, số liệu công khai giữ nguyên.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Ngưỡng tỉ lệ đảo cực bắt buộc kiểm tay được xác định sau chu kỳ đầu tiên (mục 5.1.1); giao diện dùng giá trị minh họa 3%</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Đúng một lượt ở trạng thái đã công bố; lượt cũ được giữ để quay lại</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>S5</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.14.** Đặc tả use case UC-A3 - Phân loại đối tượng của phản hồi*

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC-A3 - Phân loại đối tượng của phản hồi</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Không có tác nhân trực tiếp. Được gọi từ UC10 và UC21</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Gắn đối tượng phản hồi và cờ kiểm duyệt cho một đánh giá bằng luật từ khóa</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Có nội dung đánh giá</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Nhận nội dung đánh giá.</p>
<p>2. Áp dụng luật từ khóa cho năm nhãn đối tượng (Bảng 5.7) và luật kiểm duyệt: số điện thoại, liên kết, từ ngữ quảng cáo, ngôn từ không phù hợp, nội dung rỗng hoặc trùng lặp.</p>
<p>3. Trả về đối tượng phản hồi và cờ kiểm duyệt nếu có.</p>
<p>4. Bên gọi xử lý theo từng đối tượng có trong bình luận (Bảng 5.8).</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>2a. Không khớp luật nào: mặc định là Sản phẩm.</p>
<p>2b. Khớp nhiều đối tượng: chọn đối tượng có nhiều từ khóa khớp nhất; hòa thì chọn Sản phẩm.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Bộ luật có số phiên bản, cập nhật bằng dữ liệu; chuyên viên CSKH đổi được kết quả ở UC17</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Đánh giá có đối tượng phản hồi và trạng thái hiển thị</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>A3</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

***Bảng B.15. Đặc tả use case UC05 - So sánh sản phẩm theo khía cạnh***

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Mục</strong></th>
<th><strong>Nội dung</strong></th>
</tr>
<tr class="odd">
<th>Mã, tên</th>
<th>UC05 - So sánh sản phẩm theo khía cạnh</th>
</tr>
<tr class="header">
<th>Tác nhân</th>
<th>Khách vãng lai, và mọi tác nhân kế thừa</th>
</tr>
<tr class="odd">
<th>Mô tả</th>
<th>Người dùng đặt tối đa ba sản phẩm cạnh nhau để so điểm khía cạnh, tỉ lệ khen và số lượt nhắc ở mười khía cạnh. Giao diện đã dựng (MH-24)</th>
</tr>
<tr class="header">
<th>Tiền điều kiện</th>
<th>Kết quả phân tích theo khía cạnh của các sản phẩm đã được tính theo batch</th>
</tr>
<tr class="odd">
<th>Luồng chính</th>
<th><p>1. Người dùng bấm So sánh ở trang chi tiết sản phẩm (UC02); hệ thống thêm sản phẩm vào danh sách so sánh và hiện thanh so sánh ở cuối màn hình.</p>
<p>2. Người dùng mở trang so sánh.</p>
<p>3. Hệ thống hiển thị các sản phẩm thành cột: ảnh, giá, số sao, tồn kho và thông số; người dùng có thể chỉ xem các thông số khác nhau.</p>
<p>4. Với mỗi khía cạnh, hệ thống hiển thị điểm, tỉ lệ khen và số lượt nhắc của từng sản phẩm, và đánh dấu sản phẩm cao nhất.</p>
<p>5. Người dùng bỏ một sản phẩm, thêm sản phẩm khác hoặc chuyển sang trang chi tiết của một sản phẩm.</p></th>
</tr>
<tr class="header">
<th>Luồng thay thế</th>
<th><p>1a. Danh sách đã đủ ba sản phẩm: hệ thống báo đã đủ và không thêm; người dùng bỏ bớt một sản phẩm trước.</p>
<p>4a. Khía cạnh có dưới 8 lượt nhắc ở một sản phẩm: ô đó hiển thị chưa đủ dữ liệu kèm số lượt thực tế và không được đem ra so.</p></th>
</tr>
<tr class="odd">
<th>Quy tắc nghiệp vụ</th>
<th>Danh sách so sánh chỉ lưu trên trình duyệt, không gửi về máy chủ (mục 4.1.4). Giao diện ghép dữ liệu từ GET /products/{id} và GET /products/{id}/aspects; điểm cuối GET /compare chưa chốt</th>
</tr>
<tr class="header">
<th>Hậu điều kiện</th>
<th>Không thay đổi dữ liệu trên máy chủ</th>
</tr>
<tr class="odd">
<th>Yêu cầu liên quan</th>
<th>C5</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Phụ lục C - Đặc tả giao diện lập trình ứng dụng

Các điểm cuối của khu mua sắm, mua bán và đánh giá đã đặc tả ở Bảng 5.56. Bảng dưới đặc tả các điểm cuối của khu quản trị thuộc Giai đoạn 1 và các điểm cuối dự kiến cho bảy use case của Giai đoạn 2 (UC05, UC09, UC11, UC13, UC14, UC17, UC18); quy ước chung về xác thực, cấu trúc lỗi và mã trạng thái giống mục 5.3.7. Bảng C.2 liệt kê các mã lỗi và cách giao diện xử lý từng mã, theo nguyên tắc thông báo lỗi theo mã lỗi ở mục 5.3.8.

***Bảng C.1.** Các điểm cuối của khu quản trị và của các use case chưa hiện thực*

| **Phương thức và đường dẫn**                                                                | **UC** | **Quyền**                | **Tham số hoặc thân yêu cầu**                                                                                                                                                                                                     | **Phản hồi thành công và lỗi riêng**                                                                                                                                                                                                                                                                                                        |
|---------------------------------------------------------------------------------------------|--------|--------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| POST /support-tickets                                                                       | UC11   | Người mua                | order_id, product_id (tùy chọn), topic, content 1–2.000 ký tự, email                                                                                                                                                              | 201: code, status; 404 khi đơn không thuộc người mua                                                                                                                                                                                                                                                                                        |
| GET /me/support-tickets                                                                     | UC11   | Người mua                | page, size                                                                                                                                                                                                                        | 200: các yêu cầu của người mua                                                                                                                                                                                                                                                                                                              |
| GET /dashboard/aspects                                                                      | UC12   | Quản lý ngành hàng       | period (7d, 30d, 90d, all, theo ngày đăng), brand_id                                                                                                                                                                              | 200: run_id; summary (số đánh giá, số sản phẩm, tỉ lệ chê chung); ma trận sản phẩm × khía cạnh gồm smoothed_negative, n_pos, n_neg, n_neu, n_total, enough_data, anomaly; trung vị điểm chê từng khía cạnh                                                                                                                                  |
| GET /dashboard/anomalies; PATCH /dashboard/anomalies/{id}                                   | UC13   | Quản lý ngành hàng       | aspect; seen                                                                                                                                                                                                                      | 200: danh sách cảnh báo kèm câu khuyến nghị                                                                                                                                                                                                                                                                                                 |
| GET /dashboard/export                                                                       | UC14   | Quản lý ngành hàng       | format (csv, pdf) cùng bộ lọc của UC12                                                                                                                                                                                            | 200: tệp; 404 khi không có dữ liệu                                                                                                                                                                                                                                                                                                          |
| GET, POST /admin/products; GET, PUT /admin/products/{id}; PATCH /admin/products/{id}/status | UC15   | Quản lý ngành hàng       | name, brand_id, sku, price \> 0, description, specs, images; status (active, discontinued); danh sách: q, brand_id, stock_state (low: tồn 1–5, out: 0), status, page, size, sort_by (name, price, stock, avg_star, status), order | 200, 201: sản phẩm gồm sku, description, images; 409 SKU_EXISTS                                                                                                                                                                                                                                                                             |
| GET, POST /admin/products/{id}/stock-movements                                              | UC15   | Quản lý ngành hàng       | reason (restock, stocktake, damage), quantity (với kiểm kê là số đếm thực tế, máy chủ tự tính chênh lệch), note                                                                                                                   | 201: tồn kho mới và dòng lịch sử; GET: lý do, số lượng có dấu, ghi chú, người thực hiện, mã đơn, thời điểm; 409 NEGATIVE_STOCK                                                                                                                                                                                                              |
| GET /reviews/search                                                                         | UC16   | CSKH, Quản lý ngành hàng | product_id, aspect, polarity, below_tau, source, q, page, size, sort_by (created_at, star, product, confidence, source), order; target khi bổ sung UC-A3                                                                          | 200: đánh giá kèm sản phẩm, nguồn, has_order, toàn bộ nhãn kể cả nhãn dưới τ và độ tin cậy                                                                                                                                                                                                                                                  |
| GET /reviews/{id}/order                                                                     | UC16   | CSKH, Quản lý ngành hàng | \-                                                                                                                                                                                                                                | 200: mã đơn, trạng thái, ngày giao, thanh toán, sản phẩm; không gồm thông tin nhận hàng; 404 khi đánh giá không gắn đơn                                                                                                                                                                                                                     |
| GET /review-queue                                                                           | UC17   | CSKH                     | kind (label, flagged, irrelevant), page                                                                                                                                                                                           | 200: các mục xếp theo mức rủi ro                                                                                                                                                                                                                                                                                                            |
| POST /review-queue/{id}/resolve                                                             | UC17   | CSKH                     | action (approve, correct, retarget, reject), labels, target, reason                                                                                                                                                               | 200: mục đã xử lý; 409 ALREADY_REVIEWED                                                                                                                                                                                                                                                                                                     |
| GET /support-tickets; GET, PATCH /support-tickets/{id}; POST /support-tickets/{id}/replies  | UC18   | CSKH                     | status, aspect; to_status, is_repeated; content                                                                                                                                                                                   | 200: yêu cầu và lịch sử; 409 INVALID_TRANSITION                                                                                                                                                                                                                                                                                             |
| GET, POST /admin/users; PATCH /admin/users/{id}                                             | UC19   | Quản trị hệ thống        | full_name, email, role, password (mật khẩu ban đầu); is_locked; danh sách: role, page, size, sort_by (full_name, role, is_locked, last_login_at), order                                                                           | 200, 201: tài khoản kèm last_login_at; 409 EMAIL_EXISTS kèm fields.email; 422 SELF_CHANGE; 422 ROLE_NOT_ALLOWED khi tạo tài khoản vai trò người mua                                                                                                                                                                                         |
| GET /admin/audit-logs                                                                       | UC19   | Quản trị hệ thống        | page, size, sort_by (created_at, actor, action, target), order                                                                                                                                                                    | 200: tên người thực hiện, action, loại và tên đối tượng, detail, thời điểm; mới nhất trước                                                                                                                                                                                                                                                  |
| GET /admin/models; GET /admin/models/{id}                                                   | UC20   | Quản trị hệ thống        | \-                                                                                                                                                                                                                                | 200: mỗi phiên bản gồm chỉ số kiểm thử (metrics: F1 từng khía cạnh, ECE, bootstrap), T, τ, các ngưỡng, C từng khía cạnh, trạng thái, created_at; số đánh giá có phần người viết sửa so với mốc 780                                                                                                                                          |
| POST /admin/models/{id}/restore                                                             | UC20   | Quản trị hệ thống        | \-                                                                                                                                                                                                                                | 200: phiên bản trở lại ứng viên; 409 INVALID_TRANSITION khi phiên bản không ở trạng thái ngừng dùng hoặc đã có một ứng viên                                                                                                                                                                                                                 |
| GET /admin/models/{id}/monitoring                                                           | UC20   | Quản trị hệ thống        | metric_code (tùy chọn), from, to                                                                                                                                                                                                  | 200: chuỗi theo lượt batch gồm run_id, thời điểm, value, baseline, threshold, sample_size, flagged                                                                                                                                                                                                                                          |
| POST /admin/runs; GET /admin/runs; GET /admin/runs/{id}; GET /admin/runs/{id}/diff          | UC21   | Quản trị hệ thống        | scope (new, all); danh sách: page, size                                                                                                                                                                                           | 202: lượt chạy; 200: lượt chạy kèm tiến độ đã xử lý trên tổng khi đang chạy; báo cáo khác biệt (số sản phẩm đổi hạng, biên độ, đổi sản phẩm đứng đầu, vào hoặc ra trạng thái chưa đủ dữ liệu, số và tỉ lệ đảo cực, ngưỡng, tối đa 20 mẫu đảo cực); 409 RUN_IN_PROGRESS, PUBLISH_PENDING, NO_ACTIVE_MODEL; mỗi lượt có scheduled, model_name |
| GET, PUT /admin/runs/schedule                                                               | UC21   | Quản trị hệ thống        | enabled, interval_days (1 đến 365), run_time                                                                                                                                                                                      | 200: lịch chạy gồm cả lần chạy kế tiếp và người đặt; thay đổi ghi nhật ký thao tác; 422 khi giá trị không hợp lệ                                                                                                                                                                                                                            |
| POST /admin/models/{id}/approve; POST /admin/models/{id}/reject                             | UC22   | Quản trị hệ thống        | note                                                                                                                                                                                                                              | 200: trạng thái các phiên bản và lượt chạy lại được tạo                                                                                                                                                                                                                                                                                     |
| POST /admin/runs/{id}/publish; POST /admin/runs/{id}/reject                                 | UC23   | Quản trị hệ thống        | sample_checked, note; từ chối: note                                                                                                                                                                                               | 200: lượt đã công bố; 409 SAMPLE_CHECK_REQUIRED; 409 INVALID_TRANSITION khi lượt không ở trạng thái chờ công bố                                                                                                                                                                                                                             |
| GET /compare?ids=                                                                           | UC05   | Công khai                | UC05, Bảng B.15; giao diện so sánh đã dựng dùng GET /products/{id} và GET /products/{id}/aspects                                                                                                                                  | Chưa đặc tả                                                                                                                                                                                                                                                                                                                                 |
| PUT /me/preferences                                                                         | UC09   | Người mua                | Chưa đặc tả                                                                                                                                                                                                                       | Chưa đặc tả                                                                                                                                                                                                                                                                                                                                 |

***Bảng C.2. Danh mục mã lỗi của giao diện lập trình***

| **HTTP** | **Mã**                    | **Khi nào**                                                                    | **Giao diện xử lý**                                          |
|----------|---------------------------|--------------------------------------------------------------------------------|--------------------------------------------------------------|
| 422      | VALIDATION_ERROR          | Dữ liệu không hợp lệ, kèm chi tiết từng trường                                 | Báo dưới từng ô, giữ dữ liệu đã nhập                         |
| 422      | TEXT_INVALID              | Văn bản phân tích tức thời rỗng hoặc quá 1.000 ký tự                           | Báo độ dài cho phép tại ô nhập                               |
| 422      | SELF_CHANGE               | Quản trị viên tự khóa hoặc tự đổi vai trò                                      | Ẩn thao tác trên dòng của chính mình                         |
| 422      | ROLE_NOT_ALLOWED          | Tạo tài khoản vai trò người mua                                                | Ô vai trò không có lựa chọn người mua                        |
| 401      | UNAUTHORIZED              | Chưa đăng nhập, token hết hạn hoặc bị hủy                                      | Về trang đăng nhập, xong quay lại trang đang mở              |
| 401      | INVALID_CREDENTIALS       | Sai email hoặc mật khẩu                                                        | Một thông điệp chung, không nêu trường sai                   |
| 401      | ACCOUNT_LOCKED            | Tài khoản bị khóa                                                              | Báo liên hệ quản trị                                         |
| 403      | FORBIDDEN                 | Vai trò không có quyền                                                         | Về trang chính của vai trò                                   |
| 404      | NOT_FOUND                 | Không tìm thấy, gồm cả đơn của người khác                                      | Trang không tìm thấy                                         |
| 409      | PRODUCT_UNAVAILABLE       | Thêm vào giỏ sản phẩm ngừng kinh doanh                                         | Khóa nút Thêm vào giỏ                                        |
| 409      | EMAIL_EXISTS              | Email đã có                                                                    | Báo tại ô email                                              |
| 409      | OUT_OF_STOCK              | Thêm giỏ vượt tồn kho; đặt hàng khi thiếu hàng                                 | Báo số còn lại; khi đặt hàng thì về giỏ, đánh dấu dòng thiếu |
| 409      | CART_EMPTY                | Đặt hàng khi giỏ trống                                                         | Về giỏ hàng                                                  |
| 409      | PAYMENT_ALREADY_PROCESSED | Gửi lại kết quả thanh toán                                                     | Sang trang kết quả đặt hàng                                  |
| 409      | INVALID_TRANSITION        | Bước chuyển không hợp lệ của đơn, thanh toán, lượt chạy hoặc phiên bản mô hình | Báo thao tác không còn hợp lệ, tải lại                       |
| 409      | ORDER_NOT_DELIVERED       | Viết đánh giá khi đơn chưa giao                                                | Không hiện nút Viết đánh giá                                 |
| 409      | ALREADY_REVIEWED          | Đánh giá lần hai cho cùng dòng đơn                                             | Mở đánh giá đã có                                            |
| 409      | FEEDBACK_EXISTS           | Gửi xác nhận khía cạnh lần hai                                                 | Báo đã lưu                                                   |
| 409      | SKU_EXISTS                | Mã sản phẩm trùng                                                              | Báo tại ô mã sản phẩm                                        |
| 409      | NEGATIVE_STOCK            | Điều chỉnh làm tồn kho âm                                                      | Báo tồn hiện tại, giữ biểu mẫu                               |
| 409      | RUN_IN_PROGRESS           | Tạo lượt khi đang có lượt chạy                                                 | Hiện tiến độ lượt đang chạy                                  |
| 409      | PUBLISH_PENDING           | Chạy lượt mới khi còn lượt chờ công bố                                         | Báo phải duyệt hoặc từ chối lượt đó trước                    |
| 409      | NO_ACTIVE_MODEL           | Chưa có mô hình đang hoạt động                                                 | Báo và khóa nút chạy                                         |
| 409      | SAMPLE_CHECK_REQUIRED     | Duyệt công bố khi chưa xác nhận đã kiểm mẫu                                    | Khóa nút duyệt tới khi xác nhận                              |
| 429      | TOO_MANY_REQUESTS         | Vượt giới hạn số lượt, kèm Retry-After                                         | Đếm ngược số giây                                            |
| 500      | INTERNAL_ERROR            | Lỗi không lường trước                                                          | Báo thử lại sau                                              |
| 503      | CHECKOUT_RETRY            | Không tạo được đơn sau ba lần thử                                              | Báo thử lại; giữ nguyên khóa chống trùng                     |

Phụ lục D - Thiết kế giao diện người dùng

Phụ lục này trình bày ngôn ngữ thiết kế chung của giao diện (Bảng D.1) và ảnh chụp ba màn hình tiêu biểu cho hướng tiếp cận của đề tài: chi tiết sản phẩm với phân tích theo khía cạnh (MH-02), gợi ý theo khía cạnh (MH-03) và bảng điều khiển tổng quan phản hồi của ngành hàng (MH-15). Danh sách đầy đủ hai mươi bảy màn hình và trạng thái của từng màn hình ở Bảng 5.57. Ảnh chụp từ ứng dụng web ở khổ màn hình máy tính rộng 1.440 điểm ảnh; bố cục co giãn, các cột xếp chồng thành một cột khi màn hình hẹp (NF-06 - khả năng sử dụng trên nhiều kích thước màn hình). Hình D.3 là bản Giai đoạn 1 của bảng điều khiển, chưa có cảnh báo và kết xuất.

***Bảng D.1.** Thông số ngôn ngữ thiết kế*

| **Thành phần**  | **Giá trị**                                                                                                                               | **Dùng cho**                                                         |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Màu chủ đạo     | Xanh lam \#2B569B; đậm \#1F4380; nền nhạt \#EBF1FA                                                                                        | Thanh đầu trang, nút chính, liên kết, chân trang                     |
| Màu nhấn        | Vàng sao \#FFDB78, đậm \#EEBD45, nhạt \#FFF5D8; chữ trên nền vàng \#3D2F08                                                                | Banner, nhãn khen trên thẻ, mục đang chọn, nút mua; chỉ dùng làm nền |
| Màu chữ chính   | Xanh đậm \#1B3565                                                                                                                         | Tiêu đề, nội dung                                                    |
| Màu chữ phụ     | \#45526D và \#5C6882                                                                                                                      | Đoạn mô tả, nhãn, chú thích                                          |
| Nền và bề mặt   | Nền trang \#F7F9FC; thẻ \#FFFFFF; viền \#E1E8F2                                                                                           | Mọi màn hình                                                         |
| Giá             | Đỏ \#D92D20                                                                                                                               | Thẻ sản phẩm, trang chi tiết, giỏ hàng, đơn hàng                     |
| Khu quản trị    | Thanh điều hướng \#264B88, mục đang chọn \#34609F với vạch vàng \#FFDB78; nền \#F7F9FC; chữ nội dung 14 px, tiêu đề 22 px                 | MH-12, MH-13, MH-15 đến MH-23                                        |
| Màu ngữ nghĩa   | Khen \#0F766E; chê \#F97316 (thanh) và \#9A3412 (chữ); trung tính \#CBD5E1; cờ chê bất thường kèm ký hiệu ▲, tốt bất thường kèm ký hiệu ★ | Biểu đồ khía cạnh, nhãn cảm xúc, ma trận bảng điều khiển             |
| Chưa đủ dữ liệu | Viền nét đứt, nền sọc chéo, kèm số lượt nhắc                                                                                              | Khía cạnh dưới 8 lượt nhắc                                           |
| Kiểu chữ        | Be Vietnam Pro 400–700, chữ số thẳng hàng; nội dung 14 px; tiêu đề trang 20–26 px; banner trang chủ tới 40 px                             | Mọi màn hình                                                         |
| Bo góc          | Nút, ô nhập và thẻ sản phẩm 8 px; khối nội dung 12 px; nhãn và thanh lọc bo tròn hoàn toàn                                                | Mọi màn hình                                                         |
| Bố cục          | Khung nội dung rộng tối đa 1.200 px; danh mục lưới năm cột trên máy tính, một cột trên điện thoại                                         | Khu mua sắm                                                          |
| Kích thước nút  | Cao 40 px; vùng chạm tối thiểu 44 × 44 px trên màn hình hẹp dưới 768 px                                                                   | Nút, ô nhập, chip lọc, phân trang                                    |

*\[CẦN BỔ SUNG\] Chèn ảnh chụp từ ứng dụng web cho Hình D.1 đến Hình D.3 dưới đây, sau khi dữ liệu mẫu dùng đúng danh mục ở mục 5.2.6.*

Hình D.1 là trang chi tiết sản phẩm: thông tin sản phẩm, biểu đồ tỉ lệ khen chê của mười khía cạnh và danh sách đánh giá lọc theo khía cạnh.

> *\[Ảnh màn hình MH-02\]*

***Hình D.1. MH-02 - Chi tiết sản phẩm***

Hình D.2 là trang gợi ý: người mua chọn các khía cạnh ưu tiên, hệ thống trả về danh sách sản phẩm đã xếp hạng, mỗi sản phẩm kèm câu giải thích.

> *\[Ảnh màn hình MH-03\]*

***Hình D.2. MH-03 - Gợi ý theo khía cạnh***

Hình D.3 là bảng điều khiển của quản lý ngành hàng: ma trận điểm chê theo sản phẩm và khía cạnh, cùng chi tiết của ô đang chọn.

> *\[Ảnh màn hình MH-15\]*

***Hình D.3. MH-15 - Ngành hàng: tổng quan phản hồi***

Phụ lục E - Danh sách thư viện và giấy phép

Danh sách dưới đây là các thành phần đã chọn ở mục 5.2 và 5.3. Phiên bản cụ thể và giấy phép được đối chiếu lại khi khóa phiên bản thư viện ở Chương 6.

***Bảng E.1.** Thư viện và giấy phép*

| **Thành phần**                     | **Vai trò**                             | **Giấy phép**                           |
|------------------------------------|-----------------------------------------|-----------------------------------------|
| React, TypeScript                  | Giao diện người dùng                    | MIT; Apache-2.0                         |
| FastAPI, Uvicorn, Pydantic         | Backend, máy chủ ASGI, kiểm tra dữ liệu | MIT; BSD-3-Clause; MIT                  |
| SQLAlchemy, Alembic                | Truy cập dữ liệu, chuyển đổi lược đồ    | MIT; MIT                                |
| PostgreSQL                         | Hệ quản trị cơ sở dữ liệu               | PostgreSQL License                      |
| PyTorch, Hugging Face Transformers | Huấn luyện và suy luận mô hình          | BSD-3-Clause; Apache-2.0                |
| PhoBERT-base-v2; PhoBERT-base      | Encoder của GP-2; phương án dự phòng    | AGPL-3.0; MIT \[17\]                    |
| scikit-learn                       | GP-1: TF-IDF và bộ phân loại cổ điển    | BSD-3-Clause                            |
| VnCoreNLP (RDRSegmenter)           | Tách từ tiếng Việt                      | GPL-3.0 trở lên \[8\]                   |
| UIT-ViSFD                          | Tập dữ liệu                             | Theo điều khoản của nhóm tác giả \[29\] |
| Docker, Docker Compose             | Đóng gói triển khai                     | Apache-2.0                              |

Phụ lục F - Ghi nhận việc sử dụng công cụ hỗ trợ

Phần này ghi nhận các nội dung có sử dụng công cụ trí tuệ nhân tạo hỗ trợ.

***Bảng F.1.** Ghi nhận việc sử dụng công cụ hỗ trợ*

| **Nội dung**                                                                                                                                                                                                           | **Mức độ hỗ trợ**                                                                                                                                                                                                                            | **Người rà soát**                      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| Quy trình nghiệp vụ QT-01 đến QT-05, ma trận RACI, sơ đồ QT-01 và QT-03 (mục 5.1)                                                                                                                                      | Nội dung gốc do Đỗ Minh Huy soạn; công cụ AI rút gọn phạm vi và ghép vào báo cáo                                                                                                                                                             | Đỗ Minh Huy                            |
| Đo tham số C, P_global, trọng số lớp, độ dài chuỗi; dựng lại Nhóm A; kiểm tra mẫu 40 và 29 bình luận (mục 4.3.3, 5.2.7, 5.2.8, 7.3.3)                                                                                  | Công cụ AI viết mã, chạy đo, kiểm tra mẫu và rà soát nháp toàn bộ 328 bình luận Nhóm A kèm lý do giữ hoặc loại. Nhóm kiểm lại các bình luận bị loại và chạy lại mã ở Phụ lục G                                                               | \[Tên thành viên\]                     |
| Phân tích bất thường bằng IQR và đề xuất QT-05 (mục 5.1.1, 5.2.9, 5.3.6)                                                                                                                                               | Công cụ AI viết mã, chạy đo và soạn thảo nháp; nhóm chạy lại anomaly.py ở Phụ lục G                                                                                                                                                          | \[Tên thành viên\]                     |
| Soạn thảo các mục 2.2.5, 4.1, 5.1.1, 5.2.7, 5.2.8, 5.3.6, 7.3.3 từ tài liệu mô tả đề tài của nhóm                                                                                                                      | Soạn thảo nháp, rà soát ngôn ngữ                                                                                                                                                                                                             | \[Tên thành viên\]                     |
| \[Tên mục hoặc chương\]                                                                                                                                                                                                | \[Soạn thảo nháp / rà soát ngôn ngữ / gợi ý cấu trúc\]                                                                                                                                                                                       | \[Tên thành viên\]                     |
| Đối sánh công nghệ, bộ tách từ, chuẩn bị dữ liệu và thiết kế (mục 5.2.1–5.2.6, 5.3.1–5.3.5, 5.3.7, 5.3.9)                                                                                                              | Công cụ AI tra cứu tài liệu chính thức, viết mã đo, vẽ sơ đồ và soạn thảo nháp; nhóm chạy lại teencode.py, seg_vncore.py, seg_compare.py ở Phụ lục G                                                                                         | \[Tên thành viên\]                     |
| Bổ sung chu trình mua bán: yêu cầu, QT-01 vẽ lại, QT-06, use case UC24–UC28, thiết kế và test case (mục 1.2, 4.3, 5.1, 5.3)                                                                                            | Công cụ AI rà soát chỗ thiếu, đề xuất phạm vi, vẽ sơ đồ và soạn thảo nháp; nhóm duyệt phạm vi trước khi đưa vào báo cáo                                                                                                                      | \[Tên thành viên\]                     |
| Yêu cầu dữ liệu (mục 4.3.3), thiết kế huấn luyện (mục 5.3.6), nguyên tắc và danh sách màn hình (mục 5.3.8), sơ đồ QT-02, QT-04, QT-05                                                                                  | Công cụ AI soạn thảo nháp và vẽ sơ đồ; cấu hình huấn luyện là giá trị khởi đầu, thành viên phụ trách AI chốt trên tập kiểm định                                                                                                              | \[Tên thành viên\]                     |
| Thiết kế giao diện hai mươi ba màn hình MH-01 đến MH-23, ngôn ngữ thiết kế, Phụ lục D; phân định phạm vi hiện thực của khu quản trị (Bảng 4.6, 5.20, 5.57, 5.62, Phụ lục B, C)                                         | Công cụ AI rà soát yêu cầu, hỗ trợ dựng nguyên mẫu giao diện từ danh sách màn hình và bản thiết kế dự án trước của nhóm, soạn thảo nháp đặc tả use case, điểm cuối và test case; nhóm quyết định phạm vi; số liệu trên giao diện là minh họa | \[Tên thành viên phụ trách giao diện\] |
| Cập nhật báo cáo theo phần giao diện đã hiện thực: QT-01, QT-06, UC02–UC05, UC12, UC16, UC17, UC19, UC25–UC28, mục 4.1.4, 5.3.2, 5.3.8, Bảng 5.44, 5.45, 5.57, 8.1, Phụ lục B, D; vẽ lại Hình 5.9 và chụp ảnh màn hình | Công cụ AI đối chiếu mã nguồn giao diện với báo cáo, soạn thảo nháp phần sửa, vẽ lại sơ đồ và chụp ảnh màn hình; nhóm duyệt trước khi đưa vào báo cáo                                                                                        | Đỗ Minh Huy                            |

Nhóm chịu trách nhiệm hoàn toàn về nội dung và tính chính xác của toàn bộ báo cáo. Mọi số liệu, kết quả thí nghiệm và kết luận đều do nhóm tự thực hiện và kiểm chứng.

Phụ lục G - Mã nguồn và tệp kết quả

Phụ lục này liệt kê kho mã nguồn của hệ thống và vị trí của mã, dữ liệu, kết quả cho từng phép đo và thí nghiệm được trình bày trong báo cáo. Dữ liệu UIT-ViSFD không được đưa vào kho mã nguồn; tệp README.md hướng dẫn tải đúng phiên bản và kiểm tra mã băm SHA-256. Các script có hạt giống ngẫu nhiên cố định, nên chạy lại cho đúng các số trong báo cáo.

***Bảng G.1. Kho mã nguồn của hệ thống***

| **Kho mã nguồn** | **Địa chỉ**                                | **Nội dung**                                                                                                                                                                                                                                                         |
|------------------|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Aspectra-core    | https://github.com/SUCA-Team/Aspectra-core | Backend (FastAPI, ba tầng router, service, repository; migration Alembic; tác vụ batch), gói ml dùng chung cho huấn luyện và Backend (tiền xử lý, AcsaPredictor, mô hình giả), cấu hình Docker Compose, lược đồ cơ sở dữ liệu, mã và kết quả các phép đo, thí nghiệm |
| Aspectra-ui      | https://github.com/SUCA-Team/Aspectra-ui   | Frontend (React, TypeScript), bản đồ màn hình, nguồn ảnh sản phẩm (docs/ANH-SAN-PHAM.md)                                                                                                                                                                             |

\[CẦN BỔ SUNG\] Mã commit của hai kho mã nguồn ứng với bản báo cáo nộp.

***Bảng G.2. Vị trí mã nguồn và tệp kết quả theo nội dung báo cáo***

| **Nội dung**                                                                   | **Mục trong báo cáo**           | **Tệp trong Aspectra-core**                                                                                                                                       |
|--------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tải UIT-ViSFD, kiểm tra SHA-256, khởi động hệ thống bằng một lệnh, nạp dữ liệu | 4.3.2 (NF-05), 5.2.6            | README.md                                                                                                                                                         |
| Đối sánh bộ tách từ                                                            | 5.2.5                           | docs/research/do_tham_so/seg_vncore.py; seg_compare.py; seg_compare.json                                                                                          |
| Từ điển teencode và độ phủ                                                     | 5.2.6                           | docs/research/do_tham_so/teencode.py; teencode_result.json; ml/aspectra_ml/preprocess/teencode_v1.json                                                            |
| Nhóm A: bộ lọc tên dòng máy, rà soát thủ công 328 bình luận kèm lý do loại     | 4.3.3, 5.2.6                    | docs/research/nhom_a/groupA.py; groupA_reviewed.csv; groupA_final.csv; docs/research/nhom_b/nhom_A_ra_soat.csv                                                    |
| Danh mục Nhóm A, Nhóm B và gán bình luận cho sản phẩm                          | 4.3.3 (Bảng 4.9), 5.2.6         | docs/research/nhom_b/products_groupA.csv; products_groupB.csv; real_names.py; assign_groupB.py; review_assignment.csv; excluded_real_names.csv; tools/thong_ke.py |
| P_global, trọng số lớp đủ mười khía cạnh, độ dài bình luận                     | 5.2.7 (Bảng 5.41), 5.2.8, 5.3.6 | docs/research/do_tham_so/measure2.py; measure2.json                                                                                                               |
| Phát hiện bất thường IQR hai tầng                                              | 5.2.9, 5.3.6 (Bảng 5.48)        | docs/research/nhom_a/anomaly.py; anomaly_result.json                                                                                                              |
| Mô phỏng suy điểm từ thông số kỹ thuật                                         | 5.3.6 (Hình 5.26)               | docs/research/do_tham_so/kiem_dinh_power_spec_prior.py; docs/research/nhom_a/ve_hinh_spec_prior.py                                                                |
| Lược đồ cơ sở dữ liệu và 38 thao tác vi phạm                                   | 5.3.5                           | docs/db/schema_spec.py; gen_sql.py; schema.sql; kiem_tra_rang_buoc.sql; kiem_tra_ket_qua.txt                                                                      |
| Công thức điểm, gợi ý, theo dõi mô hình                                        | 5.3.6 (Bảng 5.55), UC04         | backend/app/services/scoring.py; recommendation.py; backend/app/batch/monitor.py                                                                                  |
| Đo độ trễ phân tích tức thời                                                   | 4.3.2 (NF-03)                   | backend/scripts/measure_nf03.py                                                                                                                                   |
| Kiểm thử tự động                                                               | 6.2                             | backend/tests/; ml/tests/                                                                                                                                         |
| Thí nghiệm số sao che giấu thông tin                                           | 7.3.2                           | docs/research/thi_nghiem/tn_so_sao.py; common.py; ket_qua/tn_so_sao.json                                                                                          |
| Thí nghiệm xác định tham số làm mịn C                                          | 7.3.3                           | docs/research/nhom_a/estimate_C.py; C_result.json; ve_hinh_chon_C.py                                                                                              |
| Thí nghiệm xếp hạng theo khía cạnh                                             | 7.3.4                           | docs/research/thi_nghiem/tn_xep_hang.py; ket_qua/tn_xep_hang.json                                                                                                 |
| Mã huấn luyện GP-1, GP-2, tệp dự đoán trên tập kiểm thử, nhật ký thí nghiệm    | 6.1, 7.3.1, 7.3.5               | \[CẦN BỔ SUNG\]                                                                                                                                                   |
