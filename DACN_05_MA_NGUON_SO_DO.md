# Mã nguồn các sơ đồ trong báo cáo (v4.10.17, cập nhật 14/12/2026)

> Dùng để vẽ lại khi sửa báo cáo. PlantUML: `java -jar plantuml.jar -tpng <tệp>.puml` (đã dùng bản 1.2024.7); các tệp `_*.iuml` là style dùng chung, đặt cùng thư mục. Sitemap (Hình 5.9) và CSDL (Hình 5.19–5.22) vẽ bằng Graphviz: `dot -Tpng -Gdpi=170 <tệp>.dot -o <tệp>.png`. Lưu ý cú pháp PlantUML: không dùng dấu `;` bên trong nội dung một bước của sơ đồ hoạt động.

> 14/12 (v4.10.14 - v4.10.17): không đổi mã sơ đồ. Hình mới không có mã ở đây: Hình 7.1 (vẽ bằng matplotlib từ `docs/research/thi_nghiem/`), ảnh công thức (2.1)-(2.6) (matplotlib mathtext).
> 09/12 (v4.10.13): TK06_sitemap.dot (Hình 5.9): Sản phẩm đã lưu vẽ nét liền (Giai đoạn 1).
> 02/12 (v4.10.12): schema_spec thêm `products.sku/description/images`, `model_versions.created_at/metrics` + chỉ mục tối đa một ứng viên, `payment_status` thêm `refunded` và `payments.refunded_at/refunded_by/refund_note` (kiem_tra_rang_buoc: 38 thao tác); QT06 (Hình A.3) thêm nhánh hoàn tiền ngoài hệ thống rồi đánh dấu đã hoàn tiền; TK06_sitemap.dot (Hình 5.9) thêm Liên hệ và Sản phẩm đã lưu (nét đứt).
> 01/12 (v4.10.10): SD01 (Hình 5.10): chỉ sản phẩm đang kinh doanh, mỗi vị trí thứ 5 dành cho sản phẩm chưa đủ dữ liệu, câu giải thích nêu tỉ lệ thô.
> 30/11 (v4.10.9): thêm bảng `batch_schedule` (một dòng) và cột `aspect_priors.p_global_neg` (schema_spec, gen_sql, gen_erd, gen_concept: 23 thực thể, kiem_tra_rang_buoc: 33 thao tác); TK02 (Hình 5.8) đổi "lệnh chạy batch" thành tác vụ nền trong tiến trình FastAPI; SD03 (Hình 5.12) thêm khóa advisory, quy tắc PUBLISH_PENDING, kết quả hiệu lực, điểm chê, IQR riêng từng nhóm, sửa ghi chú ModelMonitor theo Bảng 5.55.
> 25/11 (v4.10.5): QT02 (xử lý song song theo đối tượng, đường vào 1b/1c), QT04 (bốn tình huống kích hoạt + điều kiện đủ dữ liệu, điểm duyệt 1 có ý nghĩa thống kê), QT05 (ba đường vào, nhánh dịch vụ, báo cáo định kỳ, làn bộ phận phụ trách) vẽ lại; thêm TK09, TK10 (Hình 5.24, 5.25).
> 25/11 (v4.10.4): thêm bảng `run_metrics` + enum `monitor_metric` (schema_spec, gen_sql, gen_erd, gen_concept, kiem_tra_rang_buoc: 29 thao tác); SD03 pha 4 thêm ModelMonitor → run_metrics; TK05b thêm ModelMonitor, RunMetricRepository; QT04 bước theo dõi chỉ số + tập mốc.
> 16/11: bỏ tác nhân Bộ lập lịch (UC00, UC03, SD03); SD03 thêm pha dữ liệu đầu vào. Hình 3.1, 3.2 (ảnh chụp), 4.1, 4.2, A.1 (bản đồ quy trình) chỉ có ảnh, không có mã nguồn ở đây.
>
> Ánh xạ hình: 5.1 UC00, 5.2 UC01, 5.3 UC04, 5.4 UC02, 5.5 UC03; 5.6 TK07; 5.7 TK01; 5.8 TK02; 5.9 TK06_sitemap.dot; 5.10–5.15 SD01, SD02, SD03, SD05, SD06, SD04; 5.16–5.18 TK05a/b/c; 5.19 CSDL01; 5.20–5.22 CSDL02, CSDL03, CSDL04; 5.23 TK08; 5.24 TK09; 5.25 TK10; 5.26 ảnh mô phỏng (không có mã ở đây); A.1 bản đồ quy trình (ảnh), A.2 QT01, A.3 QT06, A.4 QT04, A.5 QT02, A.7 QT05 (A.6 là BPMN QT-03 của Huy, tệp ảnh riêng).

## Use case (mục 5.1.3)

### _style.iuml

```plantuml
skinparam dpi 170
skinparam defaultFontName "DejaVu Sans"
skinparam defaultFontSize 13
skinparam shadowing false
skinparam actorStyle awesome
skinparam packageStyle rectangle
skinparam ArrowColor #444444
skinparam ActorBorderColor #333333
skinparam ActorBackgroundColor #FFFFFF
skinparam usecase {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
  ArrowColor #444444
}
skinparam usecase<<GĐ2>> {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
  BorderStyle dashed
  FontColor #444444
  StereotypeFontColor #8A8984
}
skinparam usecase<<nội bộ>> {
  BackgroundColor #FFF7E6
  BorderColor #C98500
  StereotypeFontColor #C98500
}
skinparam rectangle {
  BorderColor #9A9A96
  FontStyle bold
}
hide stereotype
```

### UC00_tong_quan.puml

```plantuml
@startuml
!include _style.iuml
left to right direction
title Sơ đồ use case tổng quát

actor "Khách vãng lai" as Guest
actor "Người mua" as Buyer
actor "Thành viên" as Member
Buyer --|> Guest
Buyer --|> Member

rectangle "Hệ thống bán lẻ Aspectra" {
  usecase "Tìm hiểu sản phẩm theo khía cạnh\n(UC01, UC02, UC03, UC05)" as G1
  usecase "Nhận gợi ý theo khía cạnh ưu tiên\n(UC04, UC09)" as G2
  usecase "Phân tích tức thời một đoạn văn bản\n(UC06)" as G3
  usecase "Đăng ký, đăng nhập\n(UC07, UC08)" as G4
  usecase "Mua hàng và thanh toán\n(UC24 – UC27)" as G9
  usecase "Viết đánh giá, gửi yêu cầu hỗ trợ\n(UC10, UC11)" as G5
  usecase "Xử lý đơn hàng\n(UC28)" as G10
  usecase "Phân tích phản hồi và quản lý danh mục\n(UC12 – UC16)" as G6
  usecase "Sàng lọc bình luận, hỗ trợ khách hàng\n(UC16 – UC18)" as G7
  usecase "Quản trị tài khoản, mô hình\nvà lịch chạy phân tích (UC19 – UC23)" as G8
}

actor "Quản lý\nngành hàng" as QLNH
actor "Chuyên viên\nCSKH" as CSKH
actor "Nhân viên\nbán hàng" as NVBH
actor "Quản trị\nhệ thống" as QTHT

Guest --> G1
Guest --> G2
Guest --> G3
Guest --> G4
Buyer --> G9
Buyer --> G5
Member --> G3
Member --> G4

G6 <-- QLNH
G7 <-- CSKH
G10 <-- NVBH
G8 <-- QTHT

NVBH -[hidden]- QLNH
QLNH -[hidden]- CSKH
CSKH -[hidden]- QTHT

note "Nhân viên bán hàng, Quản lý ngành hàng,\nChuyên viên CSKH và Quản trị hệ thống\nđều kế thừa Thành viên\n(xem các sơ đồ phân rã)" as N1

legend right
  Mỗi nhóm đều có use case thuộc Giai đoạn 1;
  use case thuộc Giai đoạn 2 vẽ nền xám, viền đứt
  ở các sơ đồ phân rã
endlegend
@enduml
```

### UC01_mua_sam.puml

```plantuml
@startuml
!include _style.iuml
left to right direction
title Sơ đồ use case phân rã - Nhóm tìm hiểu sản phẩm và tài khoản

actor "Khách vãng lai" as Guest
actor "Người mua" as Buyer
actor "Thành viên" as Member
Buyer --|> Guest
Buyer --|> Member

rectangle "Hệ thống bán lẻ Aspectra - Tìm hiểu sản phẩm" {
  usecase "UC01 Duyệt, tìm kiếm\nvà lọc sản phẩm" as UC01
  usecase "UC02 Xem chi tiết sản phẩm\nvà biểu đồ khía cạnh" as UC02
  usecase "UC03 Xem đánh giá\ntheo khía cạnh" as UC03
  usecase "UC04 Nhận gợi ý theo\nkhía cạnh ưu tiên" as UC04
  usecase "UC05 So sánh sản phẩm\ntheo khía cạnh" as UC05 <<GĐ2>>
  usecase "UC06 Phân tích tức thời\nmột đoạn văn bản" as UC06
  usecase "UC07 Đăng ký tài khoản" as UC07
  usecase "UC08 Đăng nhập, đăng xuất" as UC08
  usecase "UC09 Lưu tiêu chí ưu tiên\n(xin sự đồng ý)" as UC09 <<GĐ2>>
  usecase "UC-A1 Phân tích khía cạnh\nvà cảm xúc một đánh giá" as A1 <<nội bộ>>
}

Guest --> UC01
Guest --> UC02
Guest --> UC04
Guest --> UC05
Guest --> UC06
Guest --> UC07
Member --> UC06
Member --> UC08

UC03 .> UC02 : <<extend>>
UC09 .> UC04 : <<extend>>
UC06 ..> A1 : <<include>>

legend right
  Nền xanh, viền liền: Giai đoạn 1
  Nền xám, viền đứt: Giai đoạn 2
  Nền vàng: use case nội bộ, chỉ được gọi
  từ use case khác (Giai đoạn 1)
endlegend
@enduml
```

### UC02_van_hanh.puml

```plantuml
@startuml
!include _style.iuml
left to right direction
title Sơ đồ use case phân rã - Nhóm vận hành

actor "Quản lý\nngành hàng" as QLNH
actor "Chuyên viên\nCSKH" as CSKH

rectangle "Hệ thống bán lẻ Aspectra - Vận hành" {
  usecase "UC12 Xem bảng điều khiển\nphản hồi theo khía cạnh" as UC12
  usecase "UC13 Xem cảnh báo\nkhía cạnh bất thường" as UC13 <<GĐ2>>
  usecase "UC14 Kết xuất báo cáo" as UC14 <<GĐ2>>
  usecase "UC15 Quản lý danh mục\nvà tồn kho" as UC15
  usecase "UC16 Tra cứu đánh giá theo\nkhía cạnh và cực cảm xúc" as UC16
  usecase "UC17 Sàng lọc bình luận\nđã gắn tag" as UC17 <<GĐ2>>
  usecase "UC18 Xử lý yêu cầu hỗ trợ" as UC18 <<GĐ2>>
}

QLNH --> UC12
QLNH --> UC15
QLNH --> UC16
UC12 <.. UC13 : <<extend>>
UC12 <.. UC14 : <<extend>>

UC16 <-- CSKH
UC17 <-- CSKH
UC18 <-- CSKH
UC18 .> UC16 : <<include>>


legend right
  Nền xanh, viền liền: Giai đoạn 1
  Nền xám, viền đứt: Giai đoạn 2
endlegend
@enduml
```

### UC03_quan_tri.puml

```plantuml
@startuml
!include _style.iuml
left to right direction
title Sơ đồ use case phân rã - Nhóm quản trị

actor "Quản trị\nhệ thống" as QTHT

rectangle "Hệ thống bán lẻ Aspectra - Quản trị" {
  usecase "UC19 Quản lý tài khoản\nvà phân quyền" as UC19
  usecase "UC20 Theo dõi thông số\nmô hình" as UC20
  usecase "UC21 Chạy phân tích theo batch\n(chạy ngay hoặc đặt lịch định kỳ)" as UC21
  usecase "UC22 Duyệt đưa mô hình mới\nvào vận hành\n(điểm duyệt thứ nhất)" as UC22
  usecase "UC23 Duyệt công bố kết quả\nphân tích lại\n(điểm duyệt thứ hai)" as UC23
  usecase "UC-A1 Phân tích khía cạnh\nvà cảm xúc một đánh giá" as A1 <<nội bộ>>
  usecase "UC-A3 Phân loại đối tượng\ncủa phản hồi" as A3 <<GĐ2>>
}

QTHT --> UC19
QTHT --> UC20
QTHT --> UC21
QTHT --> UC22
QTHT --> UC23
UC21 ..> A1 : <<include>>
UC21 ..> A3 : <<include>>\n(từ Giai đoạn 2)


legend right
  Nền xanh, viền liền: Giai đoạn 1
  Nền xám, viền đứt: Giai đoạn 2
  Nền vàng: use case nội bộ (Giai đoạn 1)
  Việc tinh chỉnh lại mô hình chạy bằng script
  ngoài hệ thống nên không là use case
  Lượt chạy theo lịch do quản trị viên đặt ở UC21,
  nên không có tác nhân lập lịch riêng
endlegend
@enduml
```

### UC04_mua_hang.puml

```plantuml
@startuml
!include _style.iuml
left to right direction
title Sơ đồ use case phân rã - Nhóm mua hàng và sau mua

actor "Người mua" as Buyer
actor "Nhân viên\nbán hàng" as NVBH

rectangle "Hệ thống bán lẻ Aspectra - Mua hàng" {
  usecase "UC24 Quản lý giỏ hàng" as UC24
  usecase "UC25 Đặt hàng" as UC25
  usecase "UC26 Thanh toán\n(COD hoặc online giả lập)" as UC26
  usecase "UC27 Theo dõi và hủy\nđơn hàng của tôi" as UC27
  usecase "UC10 Viết đánh giá\ncho sản phẩm đã nhận" as UC10
  usecase "UC11 Gửi yêu cầu hỗ trợ" as UC11 <<GĐ2>>
  usecase "UC28 Xử lý đơn hàng" as UC28
  usecase "UC-A1 Phân tích khía cạnh\nvà cảm xúc một đánh giá" as A1 <<nội bộ>>
  usecase "UC-A3 Phân loại đối tượng\ncủa phản hồi" as A3 <<GĐ2>>
}

Buyer --> UC24
Buyer --> UC25
Buyer --> UC27
Buyer --> UC10
Buyer --> UC11
UC25 ..> UC26 : <<include>>
UC10 ..> A1 : <<include>>
UC10 ..> A3 : <<include>>
UC11 ..> A1 : <<include>>
UC28 <-- NVBH

legend right
  Nền xanh, viền liền: Giai đoạn 1
  Nền xám, viền đứt: Giai đoạn 2
  Nền vàng: use case nội bộ
  UC10 chỉ mở khi đơn hàng ở trạng thái “đã giao”
endlegend
@enduml
```

## Quy trình nghiệp vụ (Phụ lục A)

### _qt.iuml

```plantuml
skinparam dpi 170
skinparam defaultFontName "DejaVu Sans"
skinparam defaultFontSize 13
skinparam shadowing false
skinparam ArrowColor #444444
skinparam swimlane {
  BorderColor #9A9A96
  TitleFontStyle bold
}
skinparam activity {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
  DiamondBackgroundColor #FFF7E6
  DiamondBorderColor #C98500
}
skinparam note {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
}
```

### QT01_mua_hang.puml

```plantuml
@startuml
!include _qt.iuml
title QT-01 — Mua hàng trực tuyến (sau khi áp dụng hệ thống)
|Khách hàng|
start
:Nhận biết nhu cầu;
repeat
  :Chọn các tiêu chí (khía cạnh) ưu tiên;
  |Hệ thống|
  :Xếp hạng sản phẩm theo tiêu chí đã chọn;
  :Sinh câu giải thích cho từng gợi ý;
  |Khách hàng|
  :Xem thông tin tổng hợp theo từng tiêu chí;
  :(tùy chọn) Xem đánh giá gốc đã phân loại;
repeat while (Đã chọn được sản phẩm?) is (chưa) not (rồi)
:Thêm sản phẩm vào giỏ hàng;
|Hệ thống|
if (Còn đủ hàng?) then (không)
  :Báo hết hàng hoặc giảm số lượng;
  |Khách hàng|
  stop
else (có)
endif
|Khách hàng|
:Đặt hàng: nhập người nhận, địa chỉ,
chọn cách thanh toán;
|Hệ thống|
:Kiểm tra lại tồn kho, tạo đơn,
trừ tồn kho để giữ hàng;
if (Cách thanh toán?) then (online giả lập)
  |Khách hàng|
  :Thanh toán trên trang giả lập;
  |Hệ thống|
  if (Kết quả?) then (thành công)
    :Ghi nhận đã thanh toán;
  else (thất bại)
    :Hủy đơn, hoàn tồn kho;
    |Khách hàng|
    stop
  endif
else (COD)
endif
|Hệ thống|
:Chuyển đơn sang “chờ xác nhận”,
gửi thông báo đặt hàng thành công;
:Chuyển sang QT-06 Xử lý đơn hàng;
stop
@enduml
```

### QT02_danh_gia.puml

```plantuml
@startuml
!include _qt.iuml
title QT-02 - Đánh giá sau mua và xử lý phản hồi
|Khách hàng|
start
:1. Viết đánh giá (nội dung, số sao)
cho sản phẩm trong đơn đã giao
(mở từ QT-06);
|Hệ thống|
:2. Tiếp nhận và lưu đánh giá,
gắn với dòng đơn hàng;
:3. Gắn tag tự động: kiểm duyệt,
tập đối tượng phản hồi (nhiều nhãn),
khía cạnh và cảm xúc kèm độ tin cậy;
|Khách hàng|
:4. Xem các khía cạnh hệ thống nhận ra;
if (Xác nhận hoặc sửa khía cạnh?) then (có)
  :Chọn lại Khen, Trung tính, Chê,
  bỏ hoặc thêm khía cạnh (một lần);
  |Hệ thống|
  :Lưu phần sửa tách khỏi nhãn của mô hình,
  khía cạnh bị sửa khác mô hình
  được đánh dấu chờ sàng lọc;
else (bỏ qua)
  |Hệ thống|
endif
if (5. Có cờ kiểm duyệt, hoặc đối tượng
chỉ gồm "không liên quan"?) then (có)
  :Giữ bình luận lại, chưa hiển thị,
  đưa vào hàng đợi sàng lọc;
else (không)
  fork
    if (6a. Có đối tượng sản phẩm?) then (có)
      :Hiển thị ở mục đánh giá sản phẩm;
      if (7. Nhãn đạt ngưỡng tin cậy τ?) then (đạt)
        :Tính nhãn vào thống kê sản phẩm;
      else (dưới τ)
        :Giữ nhãn chờ xác nhận,
        đưa vào hàng đợi sàng lọc;
      endif
    else (không)
    endif
  fork again
    if (6b. Có người bán, vận chuyển
    hoặc nền tảng?) then (có)
      :Hiển thị ở mục "Phản hồi về dịch vụ",
      nhãn Dịch vụ và Phụ kiện vào
      thống kê dịch vụ, không vào điểm sản phẩm;
      if (Tiêu cực và gắn đơn hàng?) then (có)
        :Mở yêu cầu hỗ trợ loại dịch vụ
        (sang QT-05, đường vào 1c);
      else (không)
        :Ghi vào thống kê dịch vụ
        (báo cáo định kỳ ở QT-05);
      endif
    else (không)
    endif
  end fork
endif
if (Có mục trong hàng đợi sàng lọc?) then (có)
  |Chuyên viên CSKH|
  :8. Sàng lọc các mục đã gắn tag,
  xếp theo mức rủi ro: duyệt, từ chối kèm lý do,
  sửa nhãn rồi duyệt, hoặc sửa tập đối tượng
  rồi định tuyến lại;
  |Hệ thống|
  :9. Nạp lại: bình luận được duyệt lên web,
  nhãn đã xác nhận vào thống kê,
  nhãn đã sửa vào kho phản hồi (QT-04);
else (không)
endif
if (10. Dạng câu hỏi và có khía cạnh
sản phẩm bị chê?) then (có)
  :Mở yêu cầu hỗ trợ loại sản phẩm
  (sang QT-05, đường vào 1b);
else (không)
endif
stop
note right
  Bước 6a và 6b chạy song song: một bình luận
  có thể đi cả hai nhánh.
  Giai đoạn 1: gắn nhãn khía cạnh và cảm xúc,
  người viết xác nhận hoặc sửa khía cạnh;
  kiểm duyệt, đối tượng phản hồi và
  hàng đợi sàng lọc thuộc Giai đoạn 2
end note
@enduml
```

### QT04_cap_nhat_mo_hinh.puml

```plantuml
@startuml
!include _qt.iuml
title QT-04 - Kiểm soát chất lượng phân tích và cập nhật mô hình
|Hệ thống|
start
:Ghi nhận khía cạnh người viết đã sửa (QT-02)
vào kho dữ liệu phản hồi;
:Sau mỗi lượt batch, tính chỉ số theo dõi
và so với giá trị nền, bật cờ khi vượt ngưỡng;
if (Có tình huống kích hoạt?
quản trị viên yêu cầu, quá 90 ngày, đủ dữ liệu,
hoặc cờ của chỉ số theo dõi) then (không)
  stop
else (có)
endif
if (Đủ dữ liệu? (khoảng 780 đánh giá
có phần người viết sửa)) then (chưa)
  :Ghi nhận, chờ thêm dữ liệu;
  stop
else (đủ)
endif
|Quản trị hệ thống|
:Tinh chỉnh lại mô hình với dữ liệu bổ sung
(script ngoài hệ thống);
:Hiệu chuẩn lại T, chọn lại τ trên tập kiểm định;
:Đánh giá trên tập mốc và dữ liệu phản hồi giữ lại,
so với mô hình hiện hành;
if (Điểm duyệt 1: tốt hơn có ý nghĩa trên dữ liệu mới,\nkhông kém quá 1 điểm trên tập mốc?) then (không)
  :Giữ mô hình hiện hành;
  stop
else (có)
endif
|Hệ thống|
:Lưu phiên bản mô hình mới;
:Chạy lại phân tích theo batch trên toàn bộ dữ liệu,
kết quả vào vùng chờ, chưa công bố;
:Sinh báo cáo khác biệt so với kết quả đang công bố;
|Quản trị hệ thống|
:Xem báo cáo khác biệt,
lấy mẫu kiểm tay nếu tỉ lệ đảo cực cảm xúc cao,
hỏi ý kiến quản lý ngành hàng khi
thứ hạng đổi ảnh hưởng tới nhập hàng;
if (Điểm duyệt 2: công bố?) then (không)
  :Từ chối lượt chạy,
  giữ kết quả đang công bố;
  stop
else (có)
endif
|Hệ thống|
:Cập nhật thống kê và bảng xếp hạng;
stop
@enduml
```

### QT05_khieu_nai.puml

```plantuml
@startuml
!include _qt.iuml
skinparam activity {
  BackgroundColor<<io>> #FFF7E6
  BorderColor<<io>> #C98500
}
title QT-05 - Xử lý khiếu nại và phản hồi dịch vụ
|Khách hàng|
|Hệ thống|
|Chuyên viên CSKH|
|Bộ phận phụ trách|
|Hệ thống|
start
split
  |Khách hàng|
  :1a. Gửi khiếu nại về sản phẩm
  hoặc dịch vụ (có thể kèm mã đơn);
split again
  |Hệ thống|
  :1b. Từ QT-02: bình luận dạng câu hỏi
  có khía cạnh sản phẩm bị chê;
split again
  |Hệ thống|
  :1c. Từ QT-02: phản hồi dịch vụ tiêu cực
  gắn đơn hàng;
end split
|Hệ thống|
:2. Tiếp nhận, phân loại theo đối tượng; gắn sẵn
khía cạnh, đơn hàng, bộ phận phụ trách;
:3. Cấp mã yêu cầu, gửi xác nhận đã tiếp nhận
(ISO 10002, điều 7.3 và 7.4);
|Chuyên viên CSKH|
if (Loại yêu cầu?) then (sản phẩm)
  :4. Tra cứu đánh giá cùng khía cạnh,
  cùng cực tiêu cực của sản phẩm đó;
  if (5. Lặp lại? (nhiều khách cùng khía cạnh,
  hoặc khía cạnh đang có cờ IQR)) then (có)
    :Chuyển tín hiệu sang QT-03;
  else (cá biệt)
  endif
else (dịch vụ)
  :4'. Tra đơn hàng và lịch sử trạng thái
  (ngày giao, người cập nhật, thanh toán);
  :<<gửi>> Yêu cầu xác minh kèm bình luận,
  mã đơn, hạn trả lời; <<io>>
  note right: Quá hạn: nhắc chuyên viên\nvà báo quản lý của bộ phận
  |Bộ phận phụ trách|
  :<<nhận>> Yêu cầu xác minh; <<io>>
  :Xác minh nội bộ;
  :<<gửi>> Kết quả xác minh
  và biện pháp đề xuất; <<io>>
  |Chuyên viên CSKH|
  :<<nhận>> Kết quả xác minh,
  ghi vào hồ sơ yêu cầu; <<io>>
endif
:6. Phản hồi khách: hướng dẫn sử dụng, bảo hành,
đổi trả, giao lại hoặc bồi hoàn theo chính sách;
|Hệ thống|
:7. Lưu hồ sơ, liên kết với đánh giá
và đơn hàng để truy vết; đóng yêu cầu;
stop
|Chuyên viên CSKH|
start
:8. Đến kỳ báo cáo (ví dụ hằng tuần);
|Hệ thống|
:9. Tổng hợp phản hồi dịch vụ theo đối tượng:
số khen, số chê, tỉ lệ chê so với kỳ trước,
yêu cầu đã mở, thời gian xử lý, trích dẫn tiêu biểu;
|Chuyên viên CSKH|
:10. Rà báo cáo, bỏ trích dẫn có thông tin cá nhân;
:<<gửi>> Báo cáo phản hồi dịch vụ cho từng
bộ phận phụ trách (ISO 10002, điều 8); <<io>>
|Bộ phận phụ trách|
:<<nhận>> Báo cáo, cải tiến quy trình
nội bộ (ngoài phạm vi hệ thống); <<io>>
stop
legend right
  Nền vàng «gửi», «nhận»: trao đổi với bộ phận ngoài hệ thống
  Bộ phận phụ trách: bán hàng (người bán); kho vận hoặc đối tác
  vận chuyển (vận chuyển); quản trị hệ thống hoặc kinh doanh (nền tảng)
  Cả quy trình thuộc Giai đoạn 2
endlegend
@enduml
```

### QT06_xu_ly_don.puml

```plantuml
@startuml
!include _qt.iuml
title QT-06 — Xử lý đơn hàng
|Hệ thống|
start
:Đơn mới ở trạng thái “chờ xác nhận”
(từ QT-01);
|Nhân viên bán hàng|
:Kiểm tra thông tin đơn hàng;
if (Đơn hợp lệ?) then (không)
  :Hủy đơn, ghi lý do;
  |Hệ thống|
  :Hoàn tồn kho; đơn đã thanh toán online
  được đánh dấu cần hoàn tiền;
  :Thông báo khách hàng;
  if (Đơn đã thanh toán trực tuyến?) then (có)
    |Nhân viên bán hàng|
    :Hoàn tiền cho khách
    (ngoài hệ thống);
    :Đánh dấu đã hoàn tiền, kèm ghi chú;
    |Hệ thống|
    :Ghi người thực hiện và thời điểm;
  else (không)
  endif
  stop
else (có)
endif
|Nhân viên bán hàng|
:Xác nhận đơn;
:Đóng gói, bàn giao vận chuyển
(ngoài hệ thống);
:Cập nhật “đang giao”;
|Khách hàng|
:Nhận hàng;
note right: Với COD, khách trả tiền khi nhận
|Nhân viên bán hàng|
:Cập nhật “đã giao”;
note right: Với COD, ghi nhận đã thu tiền
|Hệ thống|
:Mở quyền viết đánh giá
cho các sản phẩm trong đơn;
:Mời khách đánh giá (sang QT-02);
stop
@enduml
```

## Thiết kế (mục 5.2.6, 5.3)

### _tk.iuml

```plantuml
skinparam dpi 170
skinparam defaultFontName "DejaVu Sans"
skinparam defaultFontSize 12
skinparam shadowing false
skinparam ArrowColor #444444
skinparam componentStyle rectangle
skinparam component {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
}
skinparam component<<GĐ2>> {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
  BorderStyle dashed
  FontColor #444444
}
skinparam database {
  BackgroundColor #FFF7E6
  BorderColor #C98500
}
skinparam package {
  BorderColor #9A9A96
  FontStyle bold
}
skinparam node {
  BorderColor #9A9A96
  BackgroundColor #FFFFFF
}
hide stereotype
```

### _sd.iuml

```plantuml
skinparam dpi 170
skinparam defaultFontName "DejaVu Sans"
skinparam defaultFontSize 12
skinparam shadowing false
skinparam ArrowColor #444444
skinparam sequence {
  ParticipantBackgroundColor #EAF2FB
  ParticipantBorderColor #2A78D6
  LifeLineBorderColor #9A9A96
  GroupBorderColor #9A9A96
  GroupBackgroundColor #F6F6F4
}
skinparam database {
  BackgroundColor #FFF7E6
  BorderColor #C98500
}
skinparam actorStyle awesome
autonumber
```

### SD01_goi_y.puml

```plantuml
@startuml
!include _sd.iuml
title Lược đồ tuần tự UC04 — Nhận gợi ý theo khía cạnh ưu tiên
actor "Người dùng" as U
participant "Giao diện React" as FE
participant "RecommendationRouter" as R
participant "RecommendationService" as S
participant "ScoringService" as SC
participant "SummaryRepository" as SR
database "PostgreSQL" as DB
U -> FE : chọn khía cạnh, khoảng giá
alt chưa chọn khía cạnh nào
  FE --> U : yêu cầu chọn ít nhất một khía cạnh
else đã chọn
  FE -> R : GET /recommendations?aspects=...&price_max=...
  R -> R : kiểm tra tham số (Pydantic)
  R -> S : recommend(aspects, price_range, limit)
  S -> SR : for_aspects(aspects, run công bố gần nhất,\nchỉ sản phẩm đang kinh doanh)
  SR -> DB : SELECT thống kê theo sản phẩm × khía cạnh
  DB --> SR : n_pos, n_total, smoothed_score
  SR --> S : danh sách thống kê
  alt không có sản phẩm trong khoảng giá
    S --> R : danh sách rỗng
    R --> FE : 200, items = []
    FE --> U : báo không có sản phẩm, gợi ý nới khoảng giá
  else có sản phẩm
    loop mỗi sản phẩm
      S -> SC : enough_data(n_total) cho từng khía cạnh
      S -> S : điểm tổng hợp = trung bình smoothed_score\ncủa các khía cạnh đã chọn
    end
    S -> S : xếp hạng theo điểm tổng hợp; mỗi vị trí thứ 5\ndành cho sản phẩm có khía cạnh đã chọn dưới 8 lượt nhắc
    S -> S : explain(): nêu tỉ lệ khen thô và số lượt nhắc\n(nêu "chưa đủ dữ liệu" nếu n < 8)
    S --> R : danh sách gợi ý kèm giải thích
    R --> FE : 200, JSON
    FE --> U : hiển thị danh sách và câu giải thích
  end
end
@enduml
```

### SD02_phan_tich_tuc_thoi.puml

```plantuml
@startuml
!include _sd.iuml
title Lược đồ tuần tự UC06 — Phân tích tức thời một đoạn văn bản
actor "Người dùng" as U
participant "Giao diện React" as FE
participant "AnalyzeRouter" as R
participant "RateLimiter" as RL
participant "AnalysisService" as S
participant "AcsaPredictor" as P
participant "Preprocessor" as PRE
participant "VnCoreNLP" as SEG
U -> FE : nhập văn bản, bấm Phân tích
FE -> R : POST /analyze {text}
R -> R : kiểm tra rỗng, độ dài ≤ 1.000 ký tự
alt không hợp lệ
  R --> FE : 422, mã lỗi TEXT_INVALID
  FE --> U : báo lỗi, yêu cầu nhập lại
else hợp lệ
  R -> RL : check(địa chỉ IP hoặc mã người dùng)
  alt vượt giới hạn
    RL --> R : false
    R --> FE : 429, kèm Retry-After
    FE --> U : báo thử lại sau
  else trong giới hạn
    R -> S : analyze_text(text)
    S -> P : predict([text])
    P -> PRE : normalize, expand_teencode
    PRE -> SEG : segment(text)
    SEG --> PRE : chuỗi đã tách từ
    PRE --> P : chuỗi chuẩn hóa
    P -> P : mã hóa (tối đa 160 token),\nsuy luận, chia logit cho T
    P -> P : chọn lớp xác suất cao nhất,\ngắn cờ nếu dưới τ
    P --> S : dự đoán 10 khía cạnh + Đánh giá khác
    S --> R : AnalysisDTO
    R --> FE : 200, JSON
    alt không có khía cạnh nào
      FE --> U : báo không nhắc tới khía cạnh được hỗ trợ
    else có khía cạnh
      FE --> U : hiển thị khía cạnh, cực cảm xúc, độ tin cậy;\nghi chú "chưa chắc chắn" nếu dưới τ
    end
  end
end
note over S, P : Văn bản không được lưu vào cơ sở dữ liệu
@enduml
```

### SD03_phan_tich_theo_me.puml

```plantuml
@startuml
!include _sd.iuml
title Lược đồ tuần tự - Phân tích theo batch và tổng hợp thống kê
actor "Quản trị\nhệ thống" as A
participant "CatalogLoader" as CL
participant "BatchRunner" as B
participant "ModelVersionRepository" as MV
participant "ProductRepository" as PR
participant "ReviewRepository" as RR
participant "AcsaPredictor" as P
participant "ScoringService" as SC
participant "SummaryRepository" as SR
participant "ModelMonitor" as MM
database "PostgreSQL" as DB
== Pha 1 - Dữ liệu đầu vào ==
alt lần chạy đầu: nạp từ UIT-ViSFD
  A -> CL : load(products.csv, review_assignment.csv, UIT-ViSFD)
  CL -> CL : kiểm tra cột bắt buộc, kiểu dữ liệu,\nsố sao 1..5, source_ref không trùng
  CL -> PR : upsert(products)
  PR -> DB : INSERT ... ON CONFLICT (brands, products)
  CL -> RR : insert(reviews, source = visfd, source_ref)
  RR -> DB : INSERT reviews
  CL --> A : báo cáo nạp: số dòng đã nạp,\nsố dòng bị loại kèm lý do
else các lượt chạy sau
  note over CL, DB : Đánh giá mới do người mua viết (UC10) đã nằm trong bảng reviews,\nkhông cần pha này
end
== Pha 2 - Khởi tạo lượt chạy ==
A -> B : run(scope), bấm chạy ngay hoặc tác vụ nền\nđến giờ theo batch_schedule (UC21)
note right of A : scope = new: lượt theo lịch, chỉ đánh giá mới\nscope = all: chạy lại toàn bộ sau khi đổi mô hình
B -> MV : active() hoặc candidate được duyệt (UC22)
MV --> B : đường dẫn trọng số, T, τ
note over B, DB : Khóa advisory: đang có lượt running → 409 RUN_IN_PROGRESS.\nscope = new khi còn lượt pending_publish → lượt theo lịch bị bỏ qua,\nchạy ngay trả 409 PUBLISH_PENDING
B -> DB : INSERT analysis_runs (status = running,\nfull_rerun = scope là all)
== Pha 3 - Suy luận và tổng hợp ==
group try
loop từng nhóm bình luận
  B -> RR : pending(run, scope)
  note right : scope = new: đánh giá hiển thị chưa có kết quả\nvới mô hình đang hoạt động; nhóm 16 bình luận
  RR --> B : nhóm bình luận
  B -> P : predict(nhóm)
  P --> B : dự đoán đã hiệu chuẩn
  B -> RR : save_results(...) → analysis_results, aspect_sentiments
end
B -> DB : đếm n_pos, n_neg, n_neu theo sản phẩm × khía cạnh\n(chỉ nhãn đạt ngưỡng τ) trên kết quả hiệu lực\ncủa toàn bộ đánh giá hiển thị
loop mỗi sản phẩm × khía cạnh
  B -> SC : smoothed(n_pos, n_total, aspect), điểm chê\nvới P_global, P_global_neg, C từ aspect_priors
end
B -> SC : iqr_flags(điểm chê đã làm mịn, chỉ n ≥ 8,\nriêng từng nhóm dữ liệu A, B)
== Pha 4 - Công bố ==
B -> SR : replace(run, rows)
SR -> DB : INSERT product_aspect_summary
B -> MM : compute(run)
note right of MM : tỉ lệ người viết sửa, tỉ lệ nhãn dưới τ,\nPSI phân phối dự đoán, tỉ lệ từ ngoài từ vựng,\nđộ dài trung bình, độ trễ P95 (Bảng 5.55)
MM -> DB : INSERT run_metrics (value, baseline,\nthreshold, flagged)
alt lượt theo lịch (scope = new)
  B -> DB : lượt cũ: superseded;\nlượt này: published, finished_at
else chạy lại toàn bộ (scope = all)
  B -> DB : status = pending_publish, finished_at;\nsinh báo cáo khác biệt
  note right : Chờ quản trị viên duyệt công bố (UC23);\nlượt đã công bố trước vẫn hiển thị
end
end
opt lỗi giữa chừng (hết bộ nhớ, mất kết nối)
  B -> DB : status = failed, finished_at
  note right : Lượt hỏng không bao giờ được công bố;\ngiao diện vẫn đọc lượt đã công bố trước
end
B --> A : báo cáo số bình luận, số nhãn dưới τ, số cờ bất thường,\nsố chỉ số theo dõi vượt ngưỡng
@enduml
```

### SD04_ra_soat_nhan.puml

```plantuml
@startuml
!include _sd.iuml
title Lược đồ tuần tự UC17 — Rà soát nhãn có độ tin cậy thấp (Giai đoạn 2)
actor "Chuyên viên CSKH" as U
participant "Giao diện vận hành" as FE
participant "LabelReviewRouter" as R
participant "LabelReviewService" as S
participant "ReviewRepository" as RR
database "PostgreSQL" as DB
U -> FE : mở hàng đợi rà soát
FE -> R : GET /label-reviews?status=pending (JWT)
R -> R : kiểm tra vai trò = CSKH
R -> S : queue(page)
S -> RR : nhãn có below_tau = true và chưa rà soát
RR -> DB : SELECT ...
DB --> RR : danh sách
S --> R : danh sách kèm văn bản gốc
R --> FE : 200, JSON
FE --> U : hiển thị văn bản, khía cạnh, cực dự đoán, độ tin cậy
alt xác nhận nhãn đúng
  U -> FE : chọn Xác nhận
  FE -> R : POST /label-reviews/{id}/confirm
  R -> S : confirm(id)
else sửa nhãn
  U -> FE : chọn cực cảm xúc đúng
  FE -> R : POST /label-reviews/{id}/correct {polarity}
  R -> S : correct(id, polarity)
end
S -> DB : UPDATE label_reviews (status, reviewer_id, reviewed_at)
S -> DB : INSERT audit_logs
R --> FE : 200
FE --> U : chuyển sang mục tiếp theo
note over S, DB : Nhãn đã sửa được dùng làm dữ liệu bổ sung\ncho lần tinh chỉnh tiếp theo (QT-04)
@enduml
```

### SD05_dat_hang_thanh_toan.puml

```plantuml
@startuml
!include _sd.iuml
title Lược đồ tuần tự UC25, UC26 - Đặt hàng và thanh toán (COD hoặc online giả lập)
actor "Người mua" as U
participant "Giao diện React" as FE
participant "OrderRouter" as R
participant "OrderService" as OS
participant "InventoryService" as INV
participant "PaymentService" as PS
participant "MockPaymentRouter" as MR
database "PostgreSQL" as DB
U -> FE : nhập người nhận, địa chỉ,\nchọn phương thức, bấm Đặt hàng
FE -> R : POST /orders {recipient, phone, address,\npayment_method, Idempotency-Key}
R -> OS : checkout(user, dto)
OS -> DB : BEGIN; đọc giỏ hàng
group Một giao dịch
  OS -> INV : reserve(items)
  INV -> DB : SELECT ... FROM products\nWHERE id IN (...) FOR UPDATE
  alt thiếu hàng hoặc sản phẩm ngừng bán
    INV --> OS : OutOfStock(danh sách)
    OS -> DB : ROLLBACK
    OS --> R : lỗi
    R --> FE : 409, OUT_OF_STOCK
    FE --> U : báo sản phẩm thiếu, quay lại giỏ
  else đủ hàng
    INV -> DB : UPDATE products SET stock = stock − qty;\nINSERT inventory_movements (reason = order)
    OS -> DB : INSERT orders (status = chờ thanh toán\nhoặc chờ xác nhận), order_items\n(lưu tên, đơn giá tại thời điểm mua)
    OS -> DB : INSERT order_status_history; xóa giỏ hàng
    OS -> PS : start(order)
    PS -> DB : INSERT payments (status = pending)
    OS -> DB : COMMIT
  end
end
alt COD
  PS --> OS : không cần chuyển trang
  OS --> R : order (chờ xác nhận)
  R --> FE : 201
  FE --> U : trang đặt hàng thành công
else Online giả lập
  PS --> OS : url trang giả lập
  OS --> R : order (chờ thanh toán), url
  R --> FE : 201, redirect_url
  FE -> MR : GET /mock-pay/{payment_id}
  MR --> FE : trang thanh toán: số tiền, mã QR,\nnút Xác nhận đã thanh toán / Hủy giao dịch
  U -> FE : bấm Xác nhận đã thanh toán\nhoặc Hủy giao dịch
  FE -> MR : POST /mock-pay/{payment_id} {success}
  MR -> OS : on_payment_result(payment_id, success)
  alt Xác nhận đã thanh toán
    OS -> DB : payments = succeeded;\norders: đã thanh toán, chờ xác nhận
    FE --> U : thanh toán thành công
  else Hủy giao dịch
    OS -> INV : release(items)
    INV -> DB : UPDATE products SET stock = stock + qty;\nINSERT inventory_movements (reason = order_cancel)
    OS -> DB : payments = failed; orders = đã hủy
    FE --> U : thanh toán thất bại, đơn đã hủy
  end
end
note over MR : Không gọi cổng thanh toán thật.\nThay MockOnlineProvider bằng nhà cung cấp\nthật mà không sửa OrderService.
@enduml
```

### SD06_xu_ly_don_danh_gia.puml

```plantuml
@startuml
!include _sd.iuml
title Lược đồ tuần tự UC28, UC10 - Xử lý đơn đến khi đã giao và viết đánh giá
actor "Nhân viên bán hàng" as NV
actor "Người mua" as U
participant "Giao diện React" as FE
participant "AdminOrderRouter" as AR
participant "OrderService" as OS
participant "ReviewRouter" as RR
participant "ReviewService" as RS
participant "AnalysisService" as AS
participant "ReviewFeedbackService" as FS
database "PostgreSQL" as DB
NV -> FE : mở đơn chờ xác nhận, chọn trạng thái mới
FE -> AR : PATCH /admin/orders/{id}/status {to_status}
AR -> OS : transition(staff, id, to_status)
OS -> DB : SELECT orders ... FOR UPDATE
OS -> OS : assert_transition(from, to)
alt chuyển trạng thái không hợp lệ
  OS --> AR : lỗi
  AR --> FE : 409, INVALID_TRANSITION
else hợp lệ
  OS -> DB : UPDATE orders.status;\nINSERT order_status_history
  opt to_status = đã giao và COD
    OS -> DB : payments = succeeded (đã thu tiền)
  end
  AR --> FE : 200
end
note over NV, OS : Lặp lại cho các bước: chờ xác nhận → đã xác nhận → đang giao → đã giao
== Sau khi đơn ở trạng thái đã giao ==
U -> FE : vào Đơn hàng của tôi, bấm Viết đánh giá
FE -> RR : POST /order-items/{id}/review {rating, content}
RR -> RS : create(user, order_item_id, dto)
RS -> DB : đọc order_item, order
alt không phải đơn của người mua, chưa giao,\nhoặc đã đánh giá
  RS --> RR : lỗi
  RR --> FE : 403 / 409
else hợp lệ
  RS -> DB : INSERT reviews (source = user,\norder_item_id UNIQUE)
  RS -> AS : analyze_text(content)
  AS --> RS : khía cạnh, cực, độ tin cậy (UC-A1)
  RR --> FE : 201, review kèm kết quả phân tích
  FE --> U : hiển thị các khía cạnh hệ thống nhận ra,\nmỗi khía cạnh có Khen / Trung tính / Chê
end
opt người viết xác nhận hoặc sửa (UC10, bước 5b)
  U -> FE : chọn lại cực, bỏ hoặc thêm khía cạnh,\nbấm Xác nhận
  FE -> RR : PUT /reviews/{id}/aspect-feedback {aspects}
  RR -> FS : submit(user, review_id, aspects)
  alt đã gửi trước đó
    FS --> RR : lỗi
    RR --> FE : 409, FEEDBACK_EXISTS
  else lần đầu
    FS -> DB : INSERT review_aspect_feedback\n(cực người viết chọn, cực và độ tin cậy của mô hình)
    RR --> FE : 200, khía cạnh bị sửa khác mô hình được đánh dấu
  end
end
note over RS, DB : Kết quả phân tích và phần người viết sửa không đổi ngay số liệu công khai.\nĐánh giá mới được tính vào thống kê sản phẩm ở lượt\nphân tích theo batch kế tiếp (lược đồ phân tích theo batch),\nnên mọi con số trên trang sản phẩm vẫn đi qua một đường duy nhất.
@enduml
```

### TK01_thanh_phan_tong_quat.puml

```plantuml
@startuml
!include _tk.iuml
title Sơ đồ thành phần mức tổng quát
actor "Người mua /\nKhách vãng lai" as B
actor "Nhân viên bán hàng /\nQuản lý ngành hàng /\nCSKH / Quản trị" as O
package "Phía người dùng" {
  [Giao diện mua sắm] as UI1
  [Giao diện vận hành] as UI2
}
package "Dịch vụ ứng dụng" {
  [Xác thực và phân quyền] as AUTH
  [Danh mục sản phẩm] as CAT
  [Thống kê khía cạnh\nvà đánh giá] as REV
  [Gợi ý theo khía cạnh] as REC
  [Phân tích tức thời] as LIVE
  [Giỏ hàng, đơn hàng\nvà tồn kho] as ORD
  [Thanh toán\n(COD, online giả lập)] as PAY
  [Vận hành\n(bảng điều khiển, danh mục, tồn kho,\ntài khoản, mô hình và hai điểm duyệt)] as OPS
  [Rà soát và hỗ trợ khách hàng\n(hàng đợi sàng lọc, yêu cầu hỗ trợ)] <<GĐ2>> as SUP
}
package "Thành phần suy luận" {
  [Tiền xử lý văn bản] as PRE
  [Mô hình ACSA\nvà hiệu chuẩn] as MOD
}
package "Đường ống ngoại tuyến" {
  [Nạp dữ liệu\nvà danh mục] as LOAD
  [Phân tích theo batch] as BATCH
  [Tổng hợp, làm mịn\nvà phát hiện bất thường] as AGG
}
database "Cơ sở dữ liệu" as DB
folder "Kho tệp mô hình" as MS

B --> UI1
O --> UI2
UI1 --> AUTH : API
UI1 --> CAT : API
UI1 --> REV : API
UI1 --> REC : API
UI1 --> LIVE : API
UI2 --> OPS : API
UI2 ..> SUP : API
UI1 ..> SUP : API
UI1 --> ORD : API
UI2 --> ORD : API
ORD --> PAY
ORD --> DB
PAY --> DB
LIVE --> PRE
PRE --> MOD
MOD ..> MS : nạp trọng số
BATCH --> PRE
LOAD --> DB
BATCH --> DB
AGG --> DB
AUTH --> DB
CAT --> DB
REV --> DB
REC --> DB
OPS --> DB
SUP ..> DB
OPS --> BATCH : chạy lại
@enduml
```

### TK02_thanh_phan_cong_nghe.puml

```plantuml
@startuml
!include _tk.iuml
title Sơ đồ thành phần gắn công nghệ (triển khai bằng Docker Compose)
node "Trình duyệt" {
  [Ứng dụng React + TypeScript\n(trang mua sắm, giỏ hàng, thanh toán,\ntrang vận hành)] as SPA
}
node "Container frontend" {
  [Máy chủ tệp tĩnh\n(bản build của React)] as WEB
}
node "Container backend (Python)" {
  [FastAPI\n(chạy trên Uvicorn)] as API
  [Tầng dịch vụ\n(Product, Review, Recommendation, Scoring,\nAnalysis, Auth, Cart, Order, Inventory)] as SVC
  [PaymentService\n(CodProvider, MockOnlineProvider)] as PAYS
  [Tầng truy cập dữ liệu\n(SQLAlchemy)] as REPO
  [AcsaPredictor\n(PyTorch + Transformers,\nPhoBERT-base-v2)] as PRED
  [Bộ tách từ VnCoreNLP\n(RDRSegmenter, chạy trên JRE)] as SEG
  [Tác vụ nền batch\n(BatchRunner, hẹn giờ theo lịch;\nmột worker, khóa advisory)] as CLI
}
node "Container cơ sở dữ liệu" {
  database "PostgreSQL" as PG
}
folder "Volume: tệp mô hình\n(trọng số, tham số T, τ)" as VOL

SPA --> WEB : tải ứng dụng (HTTPS)
SPA --> API : REST/JSON + JWT
API --> SVC
SVC --> REPO
SVC --> PAYS
PAYS --> REPO
REPO --> PG : SQL
SVC --> PRED : phân tích tức thời
PRED --> SEG
PRED ..> VOL : nạp một lần khi khởi động
CLI --> PRED : dùng chung mô hình\nđã nạp, theo nhóm nhỏ
CLI --> REPO
@enduml
```

### TK05a_lop_truc_tuyen.puml

```plantuml
@startuml
!include _tk.iuml
skinparam class<<ref>> {
  BackgroundColor #FFFFFF
  BorderColor #9A9A96
  FontColor #666666
}
hide <<ref>> members
skinparam classAttributeIconSize 0
skinparam defaultFontSize 11
skinparam class {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
}
skinparam class<<GĐ2>> {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
  BorderStyle dashed
}

left to right direction
title Lược đồ lớp - luồng xử lý yêu cầu trực tuyến
package "Tầng giao tiếp (router FastAPI)" {
  class ProductRouter {
  +list_products()
  +get_product()
  +get_aspects()
  +list_reviews()
}
  class RecommendationRouter {
  +recommend()
}
  class AnalyzeRouter {
  +analyze()
}
  class DashboardRouter {
  +aspect_matrix()
  +cell_detail()
}
  class ReviewSearchRouter {
  +search()
}
  class AccountAdminRouter {
  +list_users()
  +create_staff()
  +update_user()
}
  class AuthRouter {
  +register()
  +login()
  +logout()
  +me()
}
}
package "Tầng dịch vụ" {
  class ProductService {
  +search(filter, page) : Page<ProductDTO>
  +detail(id) : ProductDetailDTO
}
  class ReviewService {
  +aspect_stats(product_id) : list<AspectStatDTO>
  +by_aspect(product_id, aspect, polarity, page)
  +search(aspect, polarity, product, source, page)
}
  class DashboardService {
  +aspect_matrix(filter) : MatrixDTO
  +cell_detail(product_id, aspect)
}
  class AccountAdminService {
  +create_staff(dto)
  +change_role(user_id, role)
  +lock(user_id) / unlock(user_id)
}
  class RecommendationService {
  +recommend(aspects, price_range, limit) : list<RecommendationDTO>
  -explain(stats) : str
}
  class ScoringService {
  +smoothed(n_pos, n_total, aspect) : float
  +enough_data(n_total) : bool
  +iqr_flags(scores) : dict
}
  class AnalysisService {
  +analyze_text(text) : AnalysisDTO
}
  class AuthService {
  +register(dto)
  +login(email, password) : Token
  +logout(session_id)
  +current_user(token) : User
}
  class RateLimiter {
  +check(client_key) : bool
}
  class ReviewQueueService <<GĐ2>> {
  +queue(kind, page)
  +confirm(id)
  +correct(id, polarity)
  +moderate(review_id, decision, reason)
}
}
package "Tầng truy cập dữ liệu (SQLAlchemy, ánh xạ tới các bảng ở lược đồ CSDL)" {
  class ProductRepository {
  +search(filter, page)
  +get(id)
  +upsert(product)
}
  class ReviewRepository {
  +by_product_aspect(...)
  +unanalyzed(run)
  +save_results(results)
}
  class SummaryRepository {
  +for_product(id, run)
  +for_aspects(aspects, run)
  +replace(run, rows)
}
  class UserRepository {
  +by_email(email)
  +create(user)
  +create_session(user)
}
  class ModelVersionRepository {
  +active()
  +get(id)
}
  class AuditLogRepository {
  +append(actor, action, target)
}
}
class AcsaPredictor <<ref>>
ProductRouter --> ProductService
ProductRouter --> ReviewService
RecommendationRouter --> RecommendationService
AnalyzeRouter --> RateLimiter
AnalyzeRouter --> AnalysisService
AuthRouter --> AuthService
RecommendationService --> SummaryRepository
RecommendationService --> ScoringService
ReviewService --> SummaryRepository
ReviewService --> ReviewRepository
ProductService --> ProductRepository
AuthService --> UserRepository
AnalysisService --> AcsaPredictor
ReviewQueueService --> ReviewRepository
DashboardRouter --> DashboardService
ReviewSearchRouter --> ReviewService
AccountAdminRouter --> AccountAdminService
DashboardService --> SummaryRepository
DashboardService --> ScoringService
AccountAdminService --> UserRepository
AccountAdminService --> AuditLogRepository
@enduml
```

### TK05b_lop_suy_luan.puml

```plantuml
@startuml
!include _tk.iuml
skinparam class<<ref>> {
  BackgroundColor #FFFFFF
  BorderColor #9A9A96
  FontColor #666666
}
hide <<ref>> members
skinparam classAttributeIconSize 0
skinparam defaultFontSize 11
skinparam class {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
}
skinparam class<<GĐ2>> {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
  BorderStyle dashed
}

title Lược đồ lớp - thành phần suy luận và đường ống ngoại tuyến
package "Thành phần suy luận" {
  class AcsaPredictor {
  -model
  -temperature : float
  -tau : float
  +predict(texts) : list<Prediction>
}
  class Preprocessor {
  +normalize(text) : str
  +expand_teencode(text) : str
  +segment(text) : str
}
  class WordSegmenter {
  +segment(text) : list<str>
}
  class TeencodeDictionary {
  -entries : dict
  +expand(text) : str
}
}
package "Đường ống ngoại tuyến" {
  class BatchRunner {
  +run(scope) : AnalysisRun
  +aggregate(run)
  -mark_failed(run)
}
  class DiffReporter {
  +diff(run_new, run_published) : DiffReport
}
  class FeedbackTargetClassifier <<GĐ2>> {
  +classify(text) : FeedbackTarget
}
  class ModelMonitor {
  +compute(run) : list[RunMetric]
  +psi(expected, actual) : float
  -flag(metric, value, baseline) : bool
}
  class CatalogLoader {
  +load_products(path)
  +load_reviews(path)
}
}
package "Khu quản trị mô hình" {
  class ModelAdminRouter {
  +list_models()
  +approve_model()
  +start_run()
  +get_diff()
  +get_monitoring()
  +publish_run() / reject_run()
}
  class ModelAdminService {
  +metrics(model_id)
  +monitoring(model_id)
  +approve_model(admin, model_id)
  +start_rerun(admin)
  +publish_run(admin, run_id, sample_checked)
  +reject_run(admin, run_id, note)
}
}
class AuditLogRepository <<ref>>
class ScoringService <<ref>> {
  +smoothed(n_pos, n_total, aspect) : float
  +iqr_flags(scores) : dict
}
class ReviewRepository <<ref>>
class SummaryRepository <<ref>>
class ModelVersionRepository <<ref>>
class ProductRepository <<ref>>
class AnalysisService <<ref>>
class RunMetricRepository <<ref>>
AnalysisService --> AcsaPredictor
AcsaPredictor *-- Preprocessor
Preprocessor *-- WordSegmenter
Preprocessor *-- TeencodeDictionary
BatchRunner --> AcsaPredictor
BatchRunner --> ScoringService
BatchRunner --> ReviewRepository
BatchRunner --> SummaryRepository
BatchRunner --> ModelVersionRepository
BatchRunner ..> FeedbackTargetClassifier
BatchRunner --> DiffReporter
BatchRunner --> ModelMonitor
ModelMonitor --> RunMetricRepository
ModelAdminRouter --> ModelAdminService
ModelAdminService --> ModelVersionRepository
ModelAdminService --> BatchRunner
ModelAdminService --> DiffReporter
ModelAdminService --> AuditLogRepository
ModelAdminService --> RunMetricRepository
CatalogLoader --> ProductRepository
CatalogLoader --> ReviewRepository
@enduml
```

### TK05c_lop_ban_hang.puml

```plantuml
@startuml
!include _tk.iuml
skinparam class<<ref>> {
  BackgroundColor #FFFFFF
  BorderColor #9A9A96
  FontColor #666666
}
hide <<ref>> members
skinparam classAttributeIconSize 0
skinparam defaultFontSize 11
skinparam class {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
}
skinparam class<<GĐ2>> {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
  BorderStyle dashed
}
left to right direction
title Lược đồ lớp - luồng mua hàng, thanh toán và xử lý đơn
package "Tầng giao tiếp (router FastAPI)" {
  class CartRouter {
  +get_cart()
  +add_item()
  +update_item()
  +remove_item()
}
  class OrderRouter {
  +checkout()
  +list_my_orders()
  +get_my_order()
  +cancel_my_order()
}
  class MockPaymentRouter {
  +get_mock_page()
  +confirm_mock(result)
}
  class AdminOrderRouter {
  +list_orders()
  +get_order()
  +update_status()
}
  class ReviewRouter {
  +create_review()
  +submit_aspect_feedback()
}
  class CatalogAdminRouter {
  +create_product()
  +update_product()
  +adjust_stock()
}
  class SupportTicketRouter <<GĐ2>> {
  +create_ticket()
  +my_tickets()
  +reply() / close()
}
}
package "Tầng dịch vụ" {
  class CartService {
  +get(user) : CartDTO
  +add(user, product_id, qty)
  +update(user, product_id, qty)
  +remove(user, product_id)
}
  class OrderService {
  +checkout(user, dto) : CheckoutResult
  +cancel(user, order_id, reason)
  +on_payment_result(payment_id, success)
  +transition(staff, order_id, to_status, note)
  -assert_transition(from, to)
}
  class InventoryService {
  +reserve(items, order) // khóa dòng, trừ tồn
  +release(items, order) // hoàn tồn khi hủy
  +adjust(product_id, qty, reason, actor)
}
  class CatalogAdminService {
  +create(dto)
  +update(product_id, dto)
  +discontinue(product_id)
}
  class ReviewFeedbackService {
  +submit(user, review_id, aspects)
}
  class SupportTicketService <<GĐ2>> {
  +create(user, dto)
  +reply(agent, ticket_id, content)
  +close(agent, ticket_id)
}
  class PaymentService {
  +start(order) : PaymentStart
  +complete(payment_id, success)
}
  interface PaymentProvider {
  +start(order) : PaymentStart
  +complete(payment, success)
}
  class CodProvider {
  +start(order)
  +complete(payment, success)
}
  class MockOnlineProvider {
  +start(order) : url trang thanh toán
  +complete(payment, success)
}
  class ReviewService {
  +create(user, order_item_id, dto)
  -assert_delivered(order_item)
}
}
package "Tầng truy cập dữ liệu (SQLAlchemy)" {
  class CartRepository {
  +by_user(user_id)
  +upsert_item(...)
  +clear(user_id)
}
  class OrderRepository {
  +create(order, items)
  +get_for_update(id)
  +by_user(user_id, page)
  +search(filter, page)
  +add_history(order_id, from, to, actor)
}
  class PaymentRepository {
  +create(payment)
  +get(id)
  +update(payment)
}
  class InventoryMovementRepository {
  +append(product_id, qty, reason, order, actor)
  +history(product_id, page)
}
  class FeedbackRepository {
  +exists(review_id)
  +save(review_id, rows)
}
  class TicketRepository <<GĐ2>> {
  +create(ticket)
  +search(filter, page)
}
  class ProductRepository <<ref>>
  class ReviewRepository <<ref>>
}
CartRouter --> CartService
OrderRouter --> OrderService
MockPaymentRouter --> OrderService
AdminOrderRouter --> OrderService
ReviewRouter --> ReviewService
CartService --> CartRepository
CartService --> ProductRepository
OrderService --> CartRepository
OrderService --> OrderRepository
OrderService --> InventoryService
OrderService --> PaymentService
InventoryService --> ProductRepository
PaymentService --> PaymentProvider
PaymentService --> PaymentRepository
PaymentProvider <|.. CodProvider
PaymentProvider <|.. MockOnlineProvider
CatalogAdminRouter --> CatalogAdminService
CatalogAdminRouter --> InventoryService
CatalogAdminService --> ProductRepository
InventoryService --> InventoryMovementRepository
ReviewRouter --> ReviewFeedbackService
ReviewFeedbackService --> FeedbackRepository
SupportTicketRouter ..> SupportTicketService
SupportTicketService ..> TicketRepository
SupportTicketService ..> OrderRepository
ReviewService --> OrderRepository
ReviewService --> ReviewRepository
@enduml
```

### TK07_duong_ong_du_lieu.puml

```plantuml
@startuml
skinparam dpi 170
skinparam defaultFontName "DejaVu Sans"
skinparam defaultFontSize 12
skinparam shadowing false
skinparam ArrowColor #444444
skinparam activity {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
}
skinparam note {
  BackgroundColor #FFF7E6
  BorderColor #C98500
}
title Đường ống chuẩn bị dữ liệu
start
:Tệp gốc UIT-ViSFD
Train.csv, Dev.csv, Test.csv;
:Kiểm tra toàn vẹn nhãn
(cú pháp, xung đột cực, nhãn rỗng);
fork
  partition "Nhánh mô hình" {
    :Chuẩn hóa Unicode NFC
    và kiểu đặt dấu;
    :Tách dấu câu dính liền chữ;
    :Thay teencode theo
    từ điển đóng băng (43 mục);
    :Tách từ bằng VnCoreNLP
    (RDRSegmenter);
    :Chuyển nhãn sang
    10 × 4 lớp + 1 nhị phân;
    :Mã hóa BPE,
    max_seq_length = 160;
    :Tính trọng số lớp
    chỉ trên Train;
  }
fork again
  partition "Nhánh hệ thống" {
    :Gán bình luận vào dòng máy
    Nhóm A (bộ lọc tên máy);
    :Gán bình luận còn lại vào
    sản phẩm Nhóm B (không dùng nhãn);
    :Nạp brands, products,
    reviews vào PostgreSQL;
    :Nạp aspect_priors
    (P_global từ Train, C = 8);
  }
end fork
:Huấn luyện và chọn mô hình
(Dev chọn T, τ; Test chạy một lần);
:Phân tích theo batch
→ product_aspect_summary;
stop
note right
  Mọi bước học tham số thống kê
  chỉ dùng tập Train (mục 5.2.7)
end note
@enduml
```

### TK08_trang_thai_don.puml

```plantuml
@startuml
!include _tk.iuml
skinparam state {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
  ArrowColor #444444
}
title Lược đồ trạng thái của đơn hàng
[*] --> ChoThanhToan : đặt hàng,\nchọn online giả lập
[*] --> ChoXacNhan : đặt hàng, chọn COD
state "Chờ thanh toán" as ChoThanhToan
state "Chờ xác nhận" as ChoXacNhan
state "Đã xác nhận" as DaXacNhan
state "Đang giao" as DangGiao
state "Đã giao" as DaGiao : mở quyền viết đánh giá
state "Đã hủy" as DaHuy : hoàn tồn kho
ChoThanhToan --> ChoXacNhan : thanh toán thành công
ChoThanhToan --> DaHuy : thanh toán thất bại\nhoặc khách hủy
ChoXacNhan --> DaXacNhan : nhân viên xác nhận
ChoXacNhan --> DaHuy : khách hủy hoặc\nnhân viên hủy
DaXacNhan --> DangGiao : bàn giao vận chuyển
DaXacNhan --> DaHuy : nhân viên hủy
DangGiao --> DaGiao : giao thành công
DangGiao --> DaHuy : giao thất bại
DaGiao --> [*]
DaHuy --> [*]
@enduml
```

### TK09_trang_thai_luot_chay.puml

```plantuml
@startuml
!include _tk.iuml
skinparam state {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
  ArrowColor #444444
}
title Lược đồ trạng thái của phiên bản mô hình và lượt chạy batch
state "Phiên bản mô hình (model_status)" as MV {
  state "Ứng viên\ncandidate" as cand
  state "Đang hoạt động\nactive" as act
  state "Ngừng dùng\nretired" as ret
  [*] --> cand : nạp phiên bản đã huấn luyện,\nhiệu chuẩn T, chọn τ
  cand --> act : điểm duyệt thứ nhất\nđạt (UC22)
  cand --> ret : điểm duyệt thứ nhất\nkhông đạt (UC22)
  act --> ret : phiên bản khác\nđược duyệt
  ret --> cand : khôi phục phiên bản cũ\n(UC20), duyệt lại từ đầu
}
state "Lượt chạy batch (run_status)" as RUN {
  state "Đang chạy\nrunning" as running
  state "Chờ công bố\npending_publish" as pend
  state "Đã công bố\npublished" as pub
  state "Đã thay thế\nsuperseded" as sup
  state "Bị từ chối\nrejected" as rej
  state "Lỗi\nfailed" as fail
  [*] --> running : chạy ngay hoặc theo lịch (UC21);\nsau điểm duyệt thứ nhất: chạy lại toàn bộ
  running --> pub : lượt theo lịch\n(full_rerun = false) xong
  running --> pend : lượt chạy lại toàn bộ xong,\nsinh báo cáo khác biệt
  running --> fail : lỗi giữa chừng
  pend --> pub : điểm duyệt thứ hai\nđạt (UC23)
  pend --> rej : điểm duyệt thứ hai\nkhông đạt (UC23)
  pub --> sup : lượt khác được công bố
  fail --> [*]
  rej --> [*]
  sup --> [*]
}
note bottom of RUN
  Tại mỗi thời điểm có đúng một lượt published (chỉ mục duy nhất một phần);
  giao diện luôn đọc lượt này, nên lượt failed hoặc rejected không làm đổi số liệu công khai
end note
note bottom of MV
  Tại mỗi thời điểm có đúng một phiên bản active
end note
@enduml
```

### TK10_trang_thai_danh_gia.puml

```plantuml
@startuml
!include _tk.iuml
skinparam state {
  BackgroundColor #EAF2FB
  BorderColor #2A78D6
  ArrowColor #444444
}
skinparam state<<GĐ2>> {
  BackgroundColor #F6F6F4
  BorderColor #8A8984
  FontColor #555555
}
title Lược đồ trạng thái của đánh giá do người mua viết
state "Bị giữ chờ sàng lọc\nmoderation_status = held" as held <<GĐ2>>
state "Bị từ chối\nmoderation_status = rejected" as rej <<GĐ2>>
state "Đang hiển thị (moderation_status = visible)" as vis {
  state "Chờ lượt batch" as wait : đã có kết quả phân tích tức thời\nđể hiện cho người viết
  state "Đã có trong thống kê" as stat : nhãn đạt τ được đếm\nvào product_aspect_summary
  [*] --> wait
  wait --> stat : lượt batch chứa đánh giá\nđược công bố
  stat --> stat : lượt chạy lại toàn bộ\nđược công bố
}
[*] --> vis : người mua gửi đánh giá\n(dòng đơn đã giao, mỗi dòng một lần)
[*] --> held : có cờ kiểm duyệt,\nhoặc đối tượng chỉ gồm "không liên quan"
held --> vis : CSKH duyệt\n(UC17)
held --> rej : CSKH từ chối\nkèm lý do (UC17)
rej --> [*]
note right of vis
  Người viết xác nhận hoặc sửa khía cạnh một lần,
  không bắt buộc, ở bất kỳ trạng thái con nào;
  phần sửa lưu ở review_aspect_feedback,
  không đổi số liệu công khai ngay
end note
legend right
  Nền xám: trạng thái thuộc Giai đoạn 2
  (kiểm duyệt và sàng lọc); ở Giai đoạn 1
  mọi đánh giá mới vào thẳng "Đang hiển thị"
endlegend
@enduml
```

> Sitemap: `TK06_sitemap.puml` (dạng WBS) vẫn là nơi khai báo cây trang; tệp `.dot` dưới đây là bản vẽ dọc dùng trong báo cáo, sinh từ cây đó (nền xám, viền đứt = Giai đoạn 2).

### TK06_sitemap.puml

```plantuml
@startwbs
skinparam dpi 170
skinparam defaultFontName "DejaVu Sans"
skinparam defaultFontSize 12
skinparam shadowing false
<style>
wbsDiagram {
  node { BackgroundColor #EAF2FB; LineColor #2A78D6 }
  .gd2 { BackgroundColor #F6F6F4; LineColor #8A8984; FontColor #555555 }
  .root { BackgroundColor #FFF7E6; LineColor #C98500 }
}
</style>
title Sơ đồ cấu trúc trang (sitemap) theo vai trò
* Aspectra <<root>>
** Khu mua sắm (công khai)
*** Trang chủ
*** Danh mục sản phẩm\n(tìm kiếm, lọc)
**** Chi tiết sản phẩm\n(biểu đồ khía cạnh)
***** Đánh giá theo khía cạnh
*** Gợi ý theo khía cạnh
*** So sánh sản phẩm <<gd2>>
*** Phân tích tức thời
*** Giỏ hàng
**** Đặt hàng và thanh toán
***** Thanh toán trực tuyến
*** Đăng ký / Đăng nhập
*** Điều khoản sử dụng
** Tài khoản người mua
*** Hồ sơ
**** Tiêu chí ưu tiên\n(xin sự đồng ý) <<gd2>>
*** Đơn hàng của tôi
**** Chi tiết đơn, hủy đơn
**** Viết đánh giá
*** Yêu cầu hỗ trợ của tôi <<gd2>>
** Khu bán hàng
*** Danh sách đơn hàng
**** Chi tiết và cập nhật trạng thái
** Khu quản lý ngành hàng
*** Bảng điều khiển phản hồi
**** Cảnh báo bất thường <<gd2>>
**** Kết xuất báo cáo <<gd2>>
*** Sản phẩm và tồn kho
**** Hồ sơ sản phẩm
*** Tra cứu đánh giá
** Khu chăm sóc khách hàng
*** Hàng đợi sàng lọc <<gd2>>
*** Hàng đợi yêu cầu hỗ trợ <<gd2>>
*** Tra cứu đánh giá
** Khu quản trị hệ thống
*** Tài khoản và phân quyền
*** Phiên bản mô hình, thông số
*** Lượt chạy batch\nvà hai điểm duyệt
legend right
  Nền xám: trang thuộc Giai đoạn 2
endlegend
@endwbs
```

### TK06_sitemap.dot

```dot
digraph G { graph [rankdir=LR, fontname="DejaVu Sans", fontsize=15, labelloc=t, label=<<B>Sơ đồ cấu trúc trang (sitemap) theo vai trò</B>>, nodesep=0.12, ranksep=0.35, splines=spline, pad=0.2];
node [shape=box, style="rounded,filled", fontname="DejaVu Sans", fontsize=11, margin="0.12,0.05", fillcolor="#EAF2FB", color="#2A78D6"]; edge [color="#5A6270", arrowhead=none, tailport=e, headport=w];
n0 [label="Aspectra", fillcolor="#FFF7E6", color="#C98500", fontsize=13];
n1 [label="Khu mua sắm (công khai)", penwidth=1.6, fontname="DejaVu Sans Bold"];
n2 [label="Trang chủ"];
n3 [label="Danh mục sản phẩm\n(tìm kiếm, lọc)"];
n4 [label="Chi tiết sản phẩm\n(biểu đồ khía cạnh)"];
n5 [label="Đánh giá theo khía cạnh"];
n6 [label="Gợi ý theo khía cạnh"];
n7 [label="So sánh sản phẩm", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n8 [label="Phân tích tức thời"];
n9 [label="Giỏ hàng"];
n10 [label="Đặt hàng và thanh toán"];
n11 [label="Thanh toán trực tuyến"];
n12 [label="Đăng ký / Đăng nhập"];
n13 [label="Điều khoản sử dụng"];
n39 [label="Liên hệ"];
n40 [label="Sản phẩm đã lưu"];
n14 [label="Tài khoản người mua", penwidth=1.6, fontname="DejaVu Sans Bold"];
n15 [label="Hồ sơ"];
n16 [label="Tiêu chí ưu tiên\n(xin sự đồng ý)", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n17 [label="Đơn hàng của tôi"];
n18 [label="Chi tiết đơn, hủy đơn"];
n19 [label="Viết đánh giá"];
n20 [label="Yêu cầu hỗ trợ của tôi", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n21 [label="Khu bán hàng", penwidth=1.6, fontname="DejaVu Sans Bold"];
n22 [label="Danh sách đơn hàng"];
n23 [label="Chi tiết và cập nhật trạng thái"];
n24 [label="Khu quản lý ngành hàng", penwidth=1.6, fontname="DejaVu Sans Bold"];
n25 [label="Bảng điều khiển phản hồi"];
n26 [label="Cảnh báo bất thường", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n27 [label="Kết xuất báo cáo", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n28 [label="Sản phẩm và tồn kho"];
n29 [label="Hồ sơ sản phẩm"];
n30 [label="Tra cứu đánh giá"];
n31 [label="Khu chăm sóc khách hàng", penwidth=1.6, fontname="DejaVu Sans Bold"];
n32 [label="Hàng đợi sàng lọc", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n33 [label="Hàng đợi yêu cầu hỗ trợ", fillcolor="#F6F6F4", color="#8A8984", style="rounded,filled,dashed", fontcolor="#555555"];
n34 [label="Tra cứu đánh giá"];
n35 [label="Khu quản trị hệ thống", penwidth=1.6, fontname="DejaVu Sans Bold"];
n36 [label="Tài khoản và phân quyền"];
n37 [label="Phiên bản mô hình, thông số"];
n38 [label="Lượt chạy batch\nvà hai điểm duyệt"];
n0 -> n1;
n1 -> n2;
n1 -> n3;
n3 -> n4;
n4 -> n5;
n1 -> n6;
n1 -> n7;
n1 -> n8;
n1 -> n9;
n9 -> n10;
n10 -> n11;
n1 -> n12;
n1 -> n13;
n1 -> n39;
n1 -> n40;
n0 -> n14;
n14 -> n15;
n15 -> n16;
n14 -> n17;
n17 -> n18;
n17 -> n19;
n14 -> n20;
n0 -> n21;
n21 -> n22;
n22 -> n23;
n0 -> n24;
n24 -> n25;
n25 -> n26;
n25 -> n27;
n24 -> n28;
n28 -> n29;
n24 -> n30;
n0 -> n31;
n31 -> n32;
n31 -> n33;
n31 -> n34;
n0 -> n35;
n35 -> n36;
n35 -> n37;
n35 -> n38;
legend [shape=box, style="filled,dashed", fillcolor="#F6F6F4", color="#8A8984", fontcolor="#555555", label="Nền xám, viền đứt: trang thuộc Giai đoạn 2"];
}
```

## Cơ sở dữ liệu (mục 5.3.5)

> Ký hiệu chân quạ, vẽ bằng Graphviz. **Nguồn duy nhất là `schema_spec.py`** (25 bảng, 17 kiểu liệt kê; cờ cột `G` = cột Giai đoạn 2): `python3 gen_sql.py` sinh `schema.sql` (kèm trigger chỉ-thêm-dòng của audit_logs), `python3 gen_erd.py` sinh CSDL02–04, `python3 gen_concept.py` sinh CSDL01 (23 thực thể). Kiểm chứng: `psql -f schema.sql` rồi `psql -f kiem_tra_rang_buoc.sql`: **38/38 thao tác vi phạm bị từ chối** trên PostgreSQL 16 (02/12/2026).

### schema_spec.py

```python
# -*- coding: utf-8 -*-
"""Nguồn duy nhất của lược đồ CSDL Aspectra: sinh ra schema.sql và các sơ đồ ERD (Graphviz)."""

ENUMS = {
    "user_role": ["buyer", "sales_staff", "category_manager", "cs_agent", "admin"],
    "product_status": ["active", "discontinued"],
    "review_source": ["visfd", "user"],
    "order_status": ["pending_payment", "pending_confirmation", "confirmed", "shipping", "delivered", "cancelled"],
    "payment_method": ["cod", "mock_online"],
    "payment_status": ["pending", "succeeded", "failed", "refund_pending", "refunded"],
    "polarity": ["positive", "negative", "neutral"],
    "model_status": ["candidate", "active", "retired"],
    "run_status": ["running", "pending_publish", "published", "superseded", "rejected", "failed"],
    "anomaly_flag": ["none", "high_negative", "low_negative"],
    "ticket_status": ["open", "in_progress", "answered", "closed"],
    "label_review_status": ["pending", "confirmed", "corrected"],
    "label_review_source": ["below_tau", "author_correction"],
    "moderation_status": ["visible", "held", "rejected"],
    "feedback_target": ["product", "seller", "shipping", "platform", "irrelevant"],
    "stock_reason": ["order", "order_cancel", "restock", "stocktake", "damage"],
    "monitor_metric": ["author_correction_rate", "label_review_correction_rate", "below_tau_rate", "prediction_psi",
                       "oov_rate", "mean_length", "latency_p95_ms"],
}
# Kiểu liệt kê chỉ dùng ở Giai đoạn 2 (vẽ xám trên sơ đồ)
ENUMS_GD2 = {"ticket_status", "label_review_status", "label_review_source", "moderation_status", "feedback_target"}

# Cột: (tên, kiểu, cờ, tham chiếu). Cờ: P = khóa chính, N = NOT NULL, U = duy nhất một cột,
# G = cột thuộc Giai đoạn 2 (vẽ chữ xám).
# Tham chiếu "bảng.cột" tạo khóa ngoại một cột. Khóa ngoại phức hợp ghi trong "fks".
T = []
def table(name, area, cols, gd2=False, pk=None, uniques=(), checks=(), fks=(), indexes=(), note="", extra_sql=""):
    T.append(dict(name=name, area=area, cols=cols, gd2=gd2, pk=pk, uniques=list(uniques),
                  checks=list(checks), fks=list(fks), indexes=list(indexes), note=note, extra_sql=extra_sql))

ID = ("id", "bigint GENERATED ALWAYS AS IDENTITY", "PN", None)
NOW = "timestamptz NOT_NULL_DEFAULT"

# ---------- Tài khoản ----------
table("users", "account", [
    ID,
    ("email", "varchar(255)", "NU", None),
    ("password_hash", "varchar(255)", "N", None),
    ("full_name", "varchar(120)", "N", None),
    ("role", "user_role", "N", None),
    ("is_active", "boolean DEFAULT true", "N", None),
    ("preference_consent_at", "timestamptz", "", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    checks=["email = lower(email)"])
table("auth_sessions", "account", [
    ("id", "uuid", "PN", None),
    ("user_id", "bigint", "N", "users.id"),
    ("created_at", "timestamptz DEFAULT now()", "N", None),
    ("expires_at", "timestamptz", "N", None),
    ("revoked_at", "timestamptz", "", None)],
    checks=["expires_at > created_at"], indexes=["(user_id)"])
table("user_preference_aspects", "account", [
    ("user_id", "bigint", "PN", "users.id"),
    ("aspect_code", "varchar(12)", "PN", "aspects.code"),
    ("weight", "smallint DEFAULT 1", "N", None)],
    gd2=True, pk=["user_id", "aspect_code"], checks=["weight BETWEEN 1 AND 3"])
table("audit_logs", "account", [
    ID,
    ("actor_id", "bigint", "", "users.id"),
    ("action", "varchar(40)", "N", None),
    ("target_type", "varchar(40)", "N", None),
    ("target_id", "bigint", "N", None),
    ("detail", "jsonb", "", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    indexes=["(target_type, target_id)", "(actor_id, created_at)"],
    note="Chỉ thêm dòng: trigger chặn UPDATE, DELETE và TRUNCATE.",
    extra_sql="""CREATE FUNCTION audit_logs_append_only() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'audit_logs chỉ cho phép thêm dòng (%)', TG_OP USING ERRCODE = 'insufficient_privilege';
END $$;
CREATE TRIGGER audit_logs_no_update_delete BEFORE UPDATE OR DELETE ON audit_logs
  FOR EACH ROW EXECUTE FUNCTION audit_logs_append_only();
CREATE TRIGGER audit_logs_no_truncate BEFORE TRUNCATE ON audit_logs
  FOR EACH STATEMENT EXECUTE FUNCTION audit_logs_append_only();""")

# ---------- Danh mục và đánh giá ----------
table("brands", "catalog", [
    ("id", "int GENERATED ALWAYS AS IDENTITY", "PN", None),
    ("name", "varchar(60)", "NU", None)])
table("products", "catalog", [
    ID,
    ("brand_id", "int", "N", "brands.id"),
    ("sku", "varchar(40)", "NU", None),
    ("name", "varchar(160)", "N", None),
    ("price", "numeric(12,0)", "N", None),
    ("description", "text", "", None),
    ("image_url", "text", "", None),
    ("images", "jsonb DEFAULT '[]'", "N", None),
    ("specs", "jsonb DEFAULT '{}'", "N", None),
    ("data_group", "char(1)", "N", None),
    ("stock", "int DEFAULT 0", "N", None),
    ("status", "product_status DEFAULT 'active'", "N", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    checks=["price > 0", "stock >= 0", "data_group IN ('A', 'B')", "jsonb_typeof(images) = 'array'"],
    indexes=["(brand_id, price)", "USING gin (specs)"])
table("inventory_movements", "catalog", [
    ID,
    ("product_id", "bigint", "N", "products.id"),
    ("quantity", "int", "N", None),
    ("reason", "stock_reason", "N", None),
    ("order_id", "bigint", "", "orders.id"),
    ("actor_id", "bigint", "", "users.id"),
    ("note", "text", "", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    checks=["quantity <> 0",
            "(reason IN ('order', 'order_cancel')) = (order_id IS NOT NULL)",
            "reason <> 'order' OR quantity < 0",
            "reason NOT IN ('order_cancel', 'restock') OR quantity > 0",
            "reason IN ('order', 'order_cancel') OR actor_id IS NOT NULL"],
    indexes=["(product_id, created_at)"],
    note="Mỗi thay đổi tồn kho một dòng: số lượng có dấu, lý do và người thực hiện; điều chỉnh tay bắt buộc có người thực hiện.")
table("aspects", "catalog", [
    ("code", "varchar(12)", "PN", None),
    ("name_vi", "varchar(40)", "NU", None),
    ("sort_order", "smallint", "NU", None)])
table("reviews", "catalog", [
    ID,
    ("product_id", "bigint", "N", "products.id"),
    ("order_item_id", "bigint", "U", None),
    ("source", "review_source", "N", None),
    ("source_ref", "varchar(40)", "U", None),
    ("content", "text", "N", None),
    ("star", "smallint", "N", None),
    ("posted_at", "date", "", None),
    ("moderation_status", "moderation_status DEFAULT 'visible'", "NG", None),
    ("feedback_target", "feedback_target", "G", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    checks=["star BETWEEN 1 AND 5", "length(btrim(content)) > 0",
            "(source = 'visfd' AND source_ref IS NOT NULL AND order_item_id IS NULL) OR (source = 'user' AND order_item_id IS NOT NULL AND source_ref IS NULL)"],
    fks=[(["order_item_id", "product_id"], "order_items", ["id", "product_id"])],
    indexes=["(product_id)"],
    note="Khóa ngoại phức hợp (order_item_id, product_id) bảo đảm đánh giá gắn đúng sản phẩm của dòng đơn.")
table("support_tickets", "catalog", [
    ID,
    ("code", "varchar(20)", "NU", None),
    ("user_id", "bigint", "", "users.id"),
    ("order_id", "bigint", "", None),
    ("product_id", "bigint", "", "products.id"),
    ("source_review_id", "bigint", "", "reviews.id"),
    ("aspect_code", "varchar(12)", "", "aspects.code"),
    ("topic", "varchar(40)", "N", None),
    ("content", "text", "N", None),
    ("contact_email", "varchar(255)", "", None),
    ("status", "ticket_status DEFAULT 'open'", "N", None),
    ("is_repeated", "boolean DEFAULT false", "N", None),
    ("reply", "text", "", None),
    ("assignee_id", "bigint", "", "users.id"),
    ("created_at", "timestamptz DEFAULT now()", "N", None),
    ("answered_at", "timestamptz", "", None)],
    gd2=True,
    checks=["length(content) BETWEEN 1 AND 2000",
            "user_id IS NOT NULL OR source_review_id IS NOT NULL",
            "order_id IS NULL OR user_id IS NOT NULL",
            "user_id IS NULL OR contact_email IS NOT NULL",
            "status NOT IN ('answered', 'closed') OR (reply IS NOT NULL AND answered_at IS NOT NULL)"],
    fks=[(["order_id", "user_id"], "orders", ["id", "user_id"])],
    indexes=["(status, created_at)"],
    note="Khóa ngoại phức hợp (order_id, user_id) bảo đảm đơn được nêu thuộc chính người gửi; yêu cầu do hệ thống mở từ một đánh giá có source_review_id.")

# ---------- Mua bán ----------
table("cart_items", "sales", [
    ("user_id", "bigint", "PN", "users.id"),
    ("product_id", "bigint", "PN", "products.id"),
    ("quantity", "int", "N", None),
    ("added_at", "timestamptz DEFAULT now()", "N", None)],
    pk=["user_id", "product_id"], checks=["quantity > 0"])
table("orders", "sales", [
    ID,
    ("code", "varchar(20)", "NU", None),
    ("user_id", "bigint", "N", "users.id"),
    ("idempotency_key", "uuid", "N", None),
    ("status", "order_status", "N", None),
    ("payment_method", "payment_method", "N", None),
    ("subtotal", "numeric(12,0)", "N", None),
    ("shipping_fee", "numeric(12,0)", "N", None),
    ("total", "numeric(12,0)", "N", None),
    ("recipient_name", "varchar(120)", "N", None),
    ("phone", "varchar(20)", "N", None),
    ("address", "text", "N", None),
    ("note", "text", "", None),
    ("cancel_reason", "text", "", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None),
    ("updated_at", "timestamptz DEFAULT now()", "N", None)],
    uniques=[["user_id", "idempotency_key"], ["id", "user_id"]],
    checks=["subtotal >= 0 AND shipping_fee >= 0", "total = subtotal + shipping_fee",
            "status <> 'cancelled' OR cancel_reason IS NOT NULL",
            "status <> 'pending_payment' OR payment_method = 'mock_online'"],
    indexes=["(status, created_at)", "(user_id, created_at)"])
table("order_items", "sales", [
    ID,
    ("order_id", "bigint", "N", "orders.id"),
    ("product_id", "bigint", "N", "products.id"),
    ("product_name", "varchar(160)", "N", None),
    ("unit_price", "numeric(12,0)", "N", None),
    ("quantity", "int", "N", None)],
    uniques=[["order_id", "product_id"], ["id", "product_id"]],
    checks=["unit_price > 0", "quantity > 0"])
table("payments", "sales", [
    ID,
    ("order_id", "bigint", "N", "orders.id"),
    ("amount", "numeric(12,0)", "N", None),
    ("status", "payment_status DEFAULT 'pending'", "N", None),
    ("mock_ref", "varchar(40)", "U", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None),
    ("completed_at", "timestamptz", "", None),
    ("refunded_at", "timestamptz", "", None),
    ("refunded_by", "bigint", "", "users.id"),
    ("refund_note", "text", "", None)],
    checks=["amount > 0", "status = 'pending' OR completed_at IS NOT NULL",
            "(status = 'refunded') = (refunded_at IS NOT NULL AND refunded_by IS NOT NULL)"],
    indexes=["UNIQUE (order_id) WHERE status IN ('succeeded', 'refund_pending', 'refunded')"],
    note="Chỉ mục duy nhất một phần: mỗi đơn có tối đa một lần thanh toán thành công, kể cả khi đã chuyển sang cần hoàn tiền hoặc đã hoàn tiền.")
table("order_status_history", "sales", [
    ID,
    ("order_id", "bigint", "N", "orders.id"),
    ("from_status", "order_status", "", None),
    ("to_status", "order_status", "N", None),
    ("actor_id", "bigint", "", "users.id"),
    ("note", "text", "", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    checks=["from_status IS DISTINCT FROM to_status"], indexes=["(order_id, created_at)"])

# ---------- Phân tích ----------
table("model_versions", "analysis", [
    ("id", "int GENERATED ALWAYS AS IDENTITY", "PN", None),
    ("name", "varchar(60)", "NU", None),
    ("encoder", "varchar(60)", "N", None),
    ("artifact_path", "text", "N", None),
    ("temperature", "real", "N", None),
    ("tau", "real", "N", None),
    ("others_threshold", "real", "N", None),
    ("f1_aspect", "real", "", None),
    ("f1_sentiment", "real", "", None),
    ("metrics", "jsonb DEFAULT '{}'", "N", None),
    ("status", "model_status DEFAULT 'candidate'", "N", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None),
    ("approved_by", "bigint", "", "users.id"),
    ("approved_at", "timestamptz", "", None)],
    checks=["temperature > 0", "tau BETWEEN 0 AND 1", "others_threshold BETWEEN 0 AND 1",
            "status = 'candidate' OR approved_at IS NOT NULL", "jsonb_typeof(metrics) = 'object'"],
    indexes=["UNIQUE (status) WHERE status = 'active'", "UNIQUE (status) WHERE status = 'candidate'"],
    note="Hai chỉ mục duy nhất một phần: tại mỗi thời điểm có đúng một mô hình đang hoạt động và tối đa một ứng viên.")
table("analysis_runs", "analysis", [
    ID,
    ("model_version_id", "int", "N", "model_versions.id"),
    ("full_rerun", "boolean DEFAULT false", "N", None),
    ("triggered_by", "bigint", "", "users.id"),
    ("started_at", "timestamptz DEFAULT now()", "N", None),
    ("finished_at", "timestamptz", "", None),
    ("status", "run_status DEFAULT 'running'", "N", None),
    ("published_by", "bigint", "", "users.id"),
    ("published_at", "timestamptz", "", None)],
    checks=["status NOT IN ('published', 'superseded') OR published_at IS NOT NULL",
            "status IN ('running', 'failed') OR finished_at IS NOT NULL",
            "full_rerun OR status NOT IN ('pending_publish', 'rejected')"],
    indexes=["UNIQUE (status) WHERE status = 'published'"],
    note="Tại mỗi thời điểm có đúng một lượt chạy được công bố; lượt cũ chuyển sang superseded. Lượt theo lịch (full_rerun = false) công bố ngay, không qua chờ duyệt.")
table("batch_schedule", "analysis", [
    ("id", "smallint DEFAULT 1", "PN", None),
    ("enabled", "boolean DEFAULT false", "N", None),
    ("interval_days", "smallint DEFAULT 1", "N", None),
    ("run_time", "time DEFAULT '02:00'", "N", None),
    ("next_run_at", "timestamptz", "", None),
    ("set_by", "bigint", "", "users.id"),
    ("updated_at", "timestamptz DEFAULT now()", "N", None)],
    checks=["id = 1", "interval_days > 0", "NOT enabled OR next_run_at IS NOT NULL"],
    note="Lịch chạy batch do quản trị viên đặt (UC21); bảng chỉ có một dòng. Lượt theo lịch ghi triggered_by = set_by.")
table("aspect_priors", "analysis", [
    ("aspect_code", "varchar(12)", "PN", "aspects.code"),
    ("p_global", "real", "N", None),
    ("c_value", "real", "N", None),
    ("updated_at", "timestamptz DEFAULT now()", "N", None),
    ("p_global_neg", "real", "N", None)],
    checks=["p_global BETWEEN 0 AND 1", "c_value > 0", "p_global_neg BETWEEN 0 AND 1", "p_global + p_global_neg <= 1"],
    note="P_global (tỉ lệ khen) và P_global_neg (tỉ lệ chê) đo trên tập huấn luyện; C là tham số làm mịn. Điểm chê đã làm mịn dùng P_global_neg.")
table("analysis_results", "analysis", [
    ID,
    ("run_id", "bigint", "N", "analysis_runs.id"),
    ("review_id", "bigint", "N", "reviews.id"),
    ("is_others", "boolean", "N", None),
    ("truncated", "boolean", "N", None)],
    uniques=[["run_id", "review_id"]], indexes=["(review_id)"])
table("aspect_sentiments", "analysis", [
    ("result_id", "bigint", "PN", "analysis_results.id"),
    ("aspect_code", "varchar(12)", "PN", "aspects.code"),
    ("polarity", "polarity", "N", None),
    ("confidence", "real", "N", None),
    ("below_tau", "boolean", "N", None)],
    pk=["result_id", "aspect_code"], checks=["confidence BETWEEN 0 AND 1"],
    indexes=["(aspect_code, polarity)"])
table("product_aspect_summary", "analysis", [
    ("run_id", "bigint", "PN", "analysis_runs.id"),
    ("product_id", "bigint", "PN", "products.id"),
    ("aspect_code", "varchar(12)", "PN", "aspects.code"),
    ("n_pos", "int", "N", None),
    ("n_neg", "int", "N", None),
    ("n_neu", "int", "N", None),
    ("n_total", "int", "N", None),
    ("smoothed_score", "real", "N", None),
    ("anomaly", "anomaly_flag DEFAULT 'none'", "N", None)],
    pk=["run_id", "product_id", "aspect_code"],
    checks=["n_pos >= 0 AND n_neg >= 0 AND n_neu >= 0", "n_total = n_pos + n_neg + n_neu",
            "smoothed_score BETWEEN 0 AND 1"],
    indexes=["(run_id, aspect_code, smoothed_score DESC)"])
table("label_reviews", "analysis", [
    ("result_id", "bigint", "PN", "analysis_results.id"),
    ("aspect_code", "varchar(12)", "PN", "aspects.code"),
    ("source", "label_review_source", "N", None),
    ("status", "label_review_status DEFAULT 'pending'", "N", None),
    ("corrected_polarity", "polarity", "", None),
    ("reviewer_id", "bigint", "", "users.id"),
    ("reviewed_at", "timestamptz", "", None)],
    gd2=True, pk=["result_id", "aspect_code"],
    checks=["status <> 'corrected' OR corrected_polarity IS NOT NULL",
            "(status = 'pending') = (reviewed_at IS NULL)"],
    note="Khóa ngoại tới analysis_results và aspects (không tới aspect_sentiments) vì người viết có thể thêm khía cạnh mô hình bỏ sót.")
table("review_aspect_feedback", "analysis", [
    ("review_id", "bigint", "PN", "reviews.id"),
    ("aspect_code", "varchar(12)", "PN", "aspects.code"),
    ("polarity", "polarity", "", None),
    ("model_polarity", "polarity", "", None),
    ("model_confidence", "real", "", None),
    ("created_at", "timestamptz DEFAULT now()", "N", None)],
    pk=["review_id", "aspect_code"],
    checks=["polarity IS NOT NULL OR model_polarity IS NOT NULL",
            "(model_polarity IS NULL) = (model_confidence IS NULL)",
            "model_confidence BETWEEN 0 AND 1"],
    note="Phần người viết sửa, tách khỏi nhãn của mô hình. polarity rỗng: người viết bỏ khía cạnh; model_polarity rỗng: khía cạnh người viết thêm.")

table("run_metrics", "analysis", [
    ("run_id", "bigint", "PN", "analysis_runs.id"),
    ("metric_code", "monitor_metric", "PN", None),
    ("value", "real", "N", None),
    ("baseline", "real", "", None),
    ("threshold", "real", "", None),
    ("sample_size", "int", "N", None),
    ("flagged", "boolean DEFAULT false", "N", None),
    ("computed_at", "timestamptz DEFAULT now()", "N", None)],
    pk=["run_id", "metric_code"],
    checks=["sample_size >= 0", "value >= 0",
            "metric_code NOT IN ('author_correction_rate', 'label_review_correction_rate', 'below_tau_rate', 'oov_rate') OR value BETWEEN 0 AND 1",
            "NOT flagged OR threshold IS NOT NULL"],
    note="Chỉ số theo dõi mô hình, tính ở cuối mỗi lượt batch. Cờ flagged bật khi chỉ số vượt ngưỡng; ngưỡng lưu cùng dòng để biết dòng được đánh giá theo ngưỡng nào.")

BY = {t["name"]: t for t in T}
AREAS = {"account": "Tài khoản", "catalog": "Danh mục và đánh giá", "sales": "Mua bán", "analysis": "Phân tích"}
```

### gen_sql.py

```python
import sys; sys.path.insert(0, '.')
from schema_spec import ENUMS, T, BY
out = ["-- Lược đồ CSDL Aspectra, sinh từ schema_spec.py. PostgreSQL 16.", "BEGIN;"]
for n, v in ENUMS.items():
    out.append(f"CREATE TYPE {n} AS ENUM ({', '.join(repr(x) for x in v)});")
order = ["users", "brands", "aspects", "products", "auth_sessions", "user_preference_aspects", "audit_logs",
         "cart_items", "orders", "inventory_movements", "order_items", "reviews", "support_tickets", "payments", "order_status_history",
         "model_versions", "analysis_runs", "batch_schedule", "aspect_priors", "analysis_results", "aspect_sentiments",
         "product_aspect_summary", "label_reviews", "review_aspect_feedback", "run_metrics"]
assert sorted(order) == sorted(BY)
for n in order:
    t = BY[n]; lines = []
    pk = t["pk"] or [c[0] for c in t["cols"] if "P" in c[2]]
    for c, ty, fl, ref in t["cols"]:
        s = f"  {c} {ty}"
        if "N" in fl and "IDENTITY" not in ty and c not in pk: s += " NOT NULL"
        if "U" in fl and "P" not in fl: s += " UNIQUE"
        if ref:
            rt, rc = ref.split("."); s += f" REFERENCES {rt} ({rc})"
            if n in ("auth_sessions", "cart_items", "user_preference_aspects"): s += " ON DELETE CASCADE"
        lines.append(s)
    lines.append(f"  PRIMARY KEY ({', '.join(pk)})")
    for u in t["uniques"]: lines.append(f"  UNIQUE ({', '.join(u)})")
    for ch in t["checks"]: lines.append(f"  CHECK ({ch})")
    for cols, rt, rcols in t["fks"]:
        lines.append(f"  FOREIGN KEY ({', '.join(cols)}) REFERENCES {rt} ({', '.join(rcols)})")
    out.append(f"CREATE TABLE {n} (\n" + ",\n".join(lines) + "\n);")
    for k, ix in enumerate(t["indexes"]):
        if ix.startswith("UNIQUE"):
            body = ix[len("UNIQUE "):]
            cols, where = body.split(" WHERE ")
            out.append(f"CREATE UNIQUE INDEX {n}_uq{k} ON {n} {cols} WHERE {where};")
        elif ix.startswith("USING"):
            out.append(f"CREATE INDEX {n}_ix{k} ON {n} {ix};")
        else:
            out.append(f"CREATE INDEX {n}_ix{k} ON {n} {ix};")
    if t.get("extra_sql"):
        out.append(t["extra_sql"])
# FK reviews.order_item_id -> order_items is the composite one; order_items created before reviews
out.append("COMMIT;")
open("schema.sql", "w").write("\n".join(out) + "\n")
print("tables", len(order))
```

### gen_erd.py

```python
# -*- coding: utf-8 -*-
"""Sinh sơ đồ ERD ký hiệu chân quạ (crow's foot / IE) bằng Graphviz từ schema_spec.py."""
import sys, re, subprocess, html
sys.path.insert(0, '.')
from schema_spec import T, BY

FONT = "DejaVu Sans"
C = dict(head="#1F5FAE", head2="#8A8984", body="#FFFFFF", key="#FFF4D6", fk="#EAF2FB",
         line="#3A3A3A", ref="#F2F2F0", text="#14213D", mute="#7A7A7A", gd2="#F6F6F4")

def base_type(ty):
    ty = re.sub(r"\s+GENERATED ALWAYS AS IDENTITY", "", ty)
    ty = re.sub(r"\s+DEFAULT .*", "", ty)
    return ty

def fk_cols(t):
    d = {c[0]: c[3] for c in t["cols"] if c[3]}
    for cols, rt, rcols in t["fks"]:
        for c, rc in zip(cols, rcols):
            d.setdefault(c, f"{rt}.{rc}")
    return d

def uniq_cols(t):
    s = {c[0] for c in t["cols"] if "U" in c[2]}
    return s

def node(t, ref=False, only=None):
    name = t["name"]; fks = fk_cols(t); uq = uniq_cols(t)
    pk = t["pk"] or [c[0] for c in t["cols"] if "P" in c[2]]
    head = C["head2"] if t["gd2"] else C["head"]
    title = html.escape(name)
    if ref:
        rows = [f'<TR><TD COLSPAN="3" BGCOLOR="white" ALIGN="LEFT"><FONT COLOR="{C["mute"]}"><B>{title}</B></FONT></TD></TR>']
    else:
        rows = [f'<TR><TD COLSPAN="3" BGCOLOR="{head}" ALIGN="LEFT"><FONT COLOR="white"><B>{title}</B></FONT></TD></TR>']
    cols = [c for c in t["cols"] if (only is None or c[0] in only)]
    for c, ty, fl, _ in cols:
        badges = []
        if c in pk: badges.append("PK")
        if c in fks: badges.append("FK")
        if c in uq: badges.append("UK")
        bg = C["key"] if c in pk else (C["fk"] if c in fks else C["body"])
        if ref: bg = "white"
        nn = ("N" in fl) or (c in pk)
        tyt = html.escape(base_type(ty))
        tycell = f'<FONT COLOR="{C["mute"]}">{tyt}</FONT>' if nn else f'<FONT COLOR="{C["mute"]}"><I>{tyt} null</I></FONT>'
        cname = f"<B>{html.escape(c)}</B>" if c in pk else html.escape(c)
        if "G" in fl and not ref:
            bg = C["gd2"]
            cname = f'<FONT COLOR="{C["mute"]}">{cname}</FONT>'

        bd = f'<FONT POINT-SIZE="9" COLOR="#9A3412"><B>{" ".join(badges)}</B></FONT>' if badges else " "
        rows.append(f'<TR><TD PORT="{c}_w" BGCOLOR="{bg}" ALIGN="CENTER">{bd}</TD>'
                    f'<TD BGCOLOR="{bg}" ALIGN="LEFT">{cname}</TD><TD PORT="{c}_e" BGCOLOR="{bg}" ALIGN="LEFT">{tycell}</TD></TR>')
    if only is not None and len(only) < len(t["cols"]):
        rows.append(f'<TR><TD COLSPAN="3" BGCOLOR="white" ALIGN="LEFT"><FONT COLOR="{C["mute"]}" POINT-SIZE="9"><I>bảng ở lược đồ khác</I></FONT></TD></TR>')
    style = ' STYLE="dashed"' if ref else ""
    color = C["mute"] if ref else head
    return f'"{name}" [label=<<TABLE BORDER="1"{style} COLOR="{color}" CELLBORDER="0" CELLSPACING="0" CELLPADDING="4">{"".join(rows)}</TABLE>>];'

def edges_of(t):
    """(bảng cha, cột cha, bảng con, cột con, cột con NOT NULL, cột con duy nhất)"""
    out = []; uq = uniq_cols(t); pk = t["pk"] or [c[0] for c in t["cols"] if "P" in c[2]]
    nn = {c[0] for c in t["cols"] if "N" in c[2] or "P" in c[2]}
    for c, ty, fl, ref in t["cols"]:
        if ref:
            rt, rc = ref.split(".")
            one = c in uq or (pk == [c])
            out.append((rt, rc, t["name"], c, c in nn, one))
    for cols, rt, rcols in t["fks"]:
        one = all(x in pk for x in cols) and len(cols) == len(pk) or cols[0] in uq
        out.append((rt, rcols[0], t["name"], cols[0], all(x in nn for x in cols), one))
    return out

def render(fname, tables, title, rankdir="LR", extra=""):
    names = set(tables); lines = []
    refs = {}
    allE = []
    for n in tables:
        for e in edges_of(BY[n]):
            allE.append(e)
            if e[0] not in names: refs.setdefault(e[0], set()).add(e[1])
    lines.append(f'digraph G {{ graph [rankdir={rankdir}, fontname="{FONT}", fontsize=16, labelloc=t, label=<<B>{html.escape(title)}</B>>, nodesep=0.35, ranksep=0.9, splines=spline, pad=0.3, bgcolor=white];')
    lines.append(f'node [shape=plaintext, fontname="{FONT}", fontsize=10, fontcolor="{C["text"]}"]; edge [color="{C["line"]}", penwidth=1.1, arrowsize=0.9, dir=both];')
    for n in tables: lines.append(node(BY[n]))
    for r, cols in refs.items():
        t = BY[r]; pk = t["pk"] or [c[0] for c in t["cols"] if "P" in c[2]]
        lines.append(node(t, ref=True, only=set(pk) | cols))
    for (pt, pc, ct, cc, nn, one) in allE:
        tail = "teetee" if nn else "teeodot"
        head = "teeodot" if one else "crowodot"
        lines.append(f'"{pt}" -> "{ct}":"{cc}_w" [arrowtail={tail}, arrowhead={head}];')
    lines.append(extra); lines.append("}")
    open(fname + ".dot", "w").write("\n".join(lines))
    subprocess.run(["dot", "-Tpng", "-Gdpi=170", fname + ".dot", "-o", fname + ".png"], check=True)
    subprocess.run(["dot", "-Tsvg", fname + ".dot", "-o", fname + ".svg"], check=True)

render("CSDL02_tai_khoan_danh_muc", ["users", "auth_sessions", "user_preference_aspects", "audit_logs", "brands", "products", "inventory_movements", "aspects", "reviews", "support_tickets"],
       "Lược đồ luận lý - tài khoản, danh mục và đánh giá")
render("CSDL03_mua_ban", ["cart_items", "orders", "order_items", "payments", "order_status_history"],
       "Lược đồ luận lý - giỏ hàng, đơn hàng và thanh toán")
render("CSDL04_phan_tich", ["model_versions", "analysis_runs", "batch_schedule", "aspect_priors", "analysis_results", "aspect_sentiments", "product_aspect_summary", "label_reviews", "review_aspect_feedback", "run_metrics"],
       "Lược đồ luận lý - phân tích và thống kê", rankdir="TB")
print("ok")
```

### gen_concept.py

```python
# -*- coding: utf-8 -*-
import subprocess
F = "DejaVu Sans"
E = {  # id: (tên, cụm, GĐ2)
 "user": ("Người dùng", "a", 0), "sess": ("Phiên đăng nhập", "a", 0),
 "brand": ("Hãng", "c", 0), "prod": ("Sản phẩm", "c", 0), "asp": ("Khía cạnh", "n", 0), "rev": ("Đánh giá", "c", 0),
 "cart": ("Dòng giỏ hàng", "s", 0), "ord": ("Đơn hàng", "s", 0), "oi": ("Dòng đơn hàng", "s", 0), "pay": ("Thanh toán", "s", 0), "hist": ("Lịch sử trạng thái đơn", "s", 0),
 "mv": ("Phiên bản mô hình", "n", 0), "run": ("Lượt chạy batch", "n", 0), "res": ("Kết quả phân tích", "n", 0), "lab": ("Nhãn khía cạnh", "n", 0),
 "prior": ("Tham số làm mịn", "n", 0), "sum": ("Thống kê khía cạnh\ncủa sản phẩm", "n", 0),
 "inv": ("Biến động tồn kho", "c", 0), "fb": ("Phản hồi khía cạnh\ncủa người viết", "n", 0),
 "met": ("Chỉ số theo dõi\nmô hình", "n", 0), "sched": ("Lịch chạy batch", "n", 0),
 "tick": ("Yêu cầu hỗ trợ", "c", 1), "lrev": ("Rà soát nhãn", "n", 1),
}
ONE, ZONE, MANY0, MANY1 = "teetee", "teeodot", "crowodot", "crowtee"
R = [  # (cha, con, nhãn, đầu cha, đầu con)
 ("user", "sess", "mở", ONE, MANY0), ("user", "ord", "đặt", ONE, MANY0), ("user", "cart", "có", ONE, MANY0),
 ("prod", "cart", "nằm trong", ONE, MANY0), ("brand", "prod", "sản xuất", ONE, MANY0),
 ("ord", "oi", "gồm", ONE, MANY1), ("prod", "oi", "được bán qua", ONE, MANY0), ("ord", "pay", "được trả qua", ONE, MANY0),
 ("ord", "hist", "ghi lại", ONE, MANY1), ("oi", "rev", "được đánh giá", ZONE, ZONE), ("prod", "rev", "nhận", ONE, MANY0),
 ("mv", "run", "dùng trong", ONE, MANY0), ("run", "res", "sinh ra", ONE, MANY0), ("rev", "res", "được phân tích", ONE, MANY0),
 ("res", "lab", "gồm", ONE, MANY0), ("asp", "lab", "phân loại", ONE, MANY0), ("asp", "prior", "có", ONE, ZONE),
 ("run", "sum", "tổng hợp", ONE, MANY0), ("prod", "sum", "có", ONE, MANY0), ("asp", "sum", "theo", ONE, MANY0),
 ("user", "tick", "gửi", ONE, MANY0), ("ord", "tick", "liên quan", ZONE, MANY0), ("res", "lrev", "được rà soát", ONE, MANY0),
 ("prod", "inv", "ghi nhận", ONE, MANY0), ("ord", "inv", "gây ra", ZONE, MANY0),
 ("run", "met", "đo bằng", ONE, MANY0), ("user", "sched", "đặt", ZONE, MANY0),
 ("rev", "fb", "được người viết sửa", ONE, MANY0), ("asp", "fb", "theo", ONE, MANY0),
]
CL = {"a": "Tài khoản", "c": "Danh mục và đánh giá", "s": "Mua bán", "n": "Phân tích"}
L = [f'digraph G {{ graph [rankdir=LR, fontname="{F}", fontsize=16, labelloc=t, label=<<B>Lược đồ thực thể - mối liên kết mức khái niệm</B>>, nodesep=0.45, ranksep=1.0, splines=spline, pad=0.3];',
     f'node [shape=box, style="rounded,filled", fontname="{F}", fontsize=12, margin="0.18,0.08"]; edge [fontname="{F}", fontsize=10, fontcolor="#3E4A5C", color="#3A3A3A", dir=both, arrowsize=0.9];']
for c, title in CL.items():
    L.append(f'subgraph cluster_{c} {{ label="{title}"; fontsize=12; fontcolor="#6B7685"; style="rounded,dashed"; color="#B8C2CF";')
    for k, (n, cc, g) in E.items():
        if cc == c:
            fill, bd = ("#F6F6F4", "#8A8984") if g else ("#EAF2FB", "#1F5FAE")
            L.append(f'"{k}" [label="{n}", fillcolor="{fill}", color="{bd}"{", fontcolor=\"#6B7685\"" if g else ""}];')
    L.append("}")
for a, b, lab, ta, hb in R:
    L.append(f'"{a}" -> "{b}" [label=" {lab} ", arrowtail={ta}, arrowhead={hb}];')
L.append("}")
open("CSDL01_khai_niem.dot", "w").write("\n".join(L))
subprocess.run(["dot", "-Tpng", "-Gdpi=170", "CSDL01_khai_niem.dot", "-o", "CSDL01_khai_niem.png"], check=True)
print("ok")
```

### kiem_tra_rang_buoc.sql

```sql
-- Kiểm tra các ràng buộc của schema.sql trên dữ liệu mẫu. Mỗi khối "phải bị từ chối" in ra OK nếu CSDL chặn đúng.
\set ON_ERROR_STOP 1
\pset tuples_only on
SET client_min_messages = notice;
INSERT INTO aspects VALUES ('BATTERY','Pin',3),('CAMERA','Camera',5);
INSERT INTO users (email,password_hash,full_name,role) VALUES ('a@x.vn','h','Người mua A','buyer'),('b@x.vn','h','Người mua B','buyer'),('nv@x.vn','h','Nhân viên','sales_staff');
INSERT INTO brands (name) VALUES ('Samsung');
INSERT INTO products (brand_id,sku,name,price,data_group,stock) VALUES (1,'SS-A51-128','Galaxy A51',6000000,'A',1),(1,'SS-A71-128','Galaxy A71',8000000,'A',5);
INSERT INTO orders (code,user_id,idempotency_key,status,payment_method,subtotal,shipping_fee,total,recipient_name,phone,address)
  VALUES ('DH0001',1,'11111111-1111-1111-1111-111111111111','delivered','cod',6000000,30000,6030000,'A','090','HCM');
INSERT INTO order_items (order_id,product_id,product_name,unit_price,quantity) VALUES (1,1,'Galaxy A51',6000000,1);
INSERT INTO payments (order_id,amount,status,completed_at) VALUES (1,6030000,'succeeded',now());
INSERT INTO reviews (product_id,order_item_id,source,content,star) VALUES (1,1,'user','pin trâu',5);
INSERT INTO reviews (product_id,source,source_ref,content,star) VALUES (2,'visfd','train:12','camera đẹp',4);
INSERT INTO model_versions (name,encoder,artifact_path,temperature,tau,others_threshold,status,approved_at) VALUES ('m1','phobert-base-v2','/models/m1',1.3,0.7,0.5,'active',now());
INSERT INTO analysis_runs (model_version_id,full_rerun,status,finished_at,published_at) VALUES (1,true,'published',now(),now());

CREATE FUNCTION expect_fail(label text, stmt text) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  BEGIN EXECUTE stmt;
  EXCEPTION WHEN check_violation OR unique_violation OR foreign_key_violation OR not_null_violation OR insufficient_privilege THEN
    RAISE NOTICE 'OK  bị từ chối: % (%)', label, SQLERRM; RETURN;
  END;
  RAISE EXCEPTION 'LỖI: không bị từ chối: %', label;
END $$;

SELECT expect_fail('tồn kho âm', $q$UPDATE products SET stock = stock - 2 WHERE id = 1$q$);
SELECT expect_fail('giỏ hàng số lượng 0', $q$INSERT INTO cart_items (user_id,product_id,quantity) VALUES (1,2,0)$q$);
SELECT expect_fail('tổng tiền sai', $q$INSERT INTO orders (code,user_id,idempotency_key,status,payment_method,subtotal,shipping_fee,total,recipient_name,phone,address) VALUES ('DH2',1,gen_random_uuid(),'pending_confirmation','cod',100,10,999,'A','0','x')$q$);
SELECT expect_fail('gửi lặp cùng khóa chống trùng', $q$INSERT INTO orders (code,user_id,idempotency_key,status,payment_method,subtotal,shipping_fee,total,recipient_name,phone,address) VALUES ('DH3',1,'11111111-1111-1111-1111-111111111111','pending_confirmation','cod',100,10,110,'A','0','x')$q$);
SELECT expect_fail('COD ở trạng thái chờ thanh toán', $q$INSERT INTO orders (code,user_id,idempotency_key,status,payment_method,subtotal,shipping_fee,total,recipient_name,phone,address) VALUES ('DH4',1,gen_random_uuid(),'pending_payment','cod',100,10,110,'A','0','x')$q$);
SELECT expect_fail('hủy đơn không có lý do', $q$UPDATE orders SET status = 'cancelled' WHERE id = 1$q$);
SELECT expect_fail('thanh toán thành công lần hai', $q$INSERT INTO payments (order_id,amount,status,completed_at) VALUES (1,6030000,'succeeded',now())$q$);
SELECT expect_fail('đánh giá lần hai cho cùng dòng đơn', $q$INSERT INTO reviews (product_id,order_item_id,source,content,star) VALUES (1,1,'user','lần hai',4)$q$);
INSERT INTO orders (code,user_id,idempotency_key,status,payment_method,subtotal,shipping_fee,total,recipient_name,phone,address)
  VALUES ('DH0002',2,gen_random_uuid(),'delivered','cod',8000000,30000,8030000,'B','091','HN');
INSERT INTO order_items (order_id,product_id,product_name,unit_price,quantity) SELECT id,2,'Galaxy A71',8000000,1 FROM orders WHERE code='DH0002';
SELECT expect_fail('đánh giá gắn sai sản phẩm của dòng đơn', $q$INSERT INTO reviews (product_id,order_item_id,source,content,star) SELECT 1,id,'user','sai máy',4 FROM order_items WHERE product_id=2$q$);
SELECT expect_fail('đánh giá của người dùng không gắn đơn', $q$INSERT INTO reviews (product_id,source,content,star) VALUES (1,'user','không mua',5)$q$);
SELECT expect_fail('số sao 6', $q$INSERT INTO reviews (product_id,source,source_ref,content,star) VALUES (1,'visfd','train:1','x',6)$q$);
SELECT expect_fail('hai mô hình cùng hoạt động', $q$INSERT INTO model_versions (name,encoder,artifact_path,temperature,tau,others_threshold,status,approved_at) VALUES ('m2','x','/m2',1,0.5,0.5,'active',now())$q$);
SELECT expect_fail('hai lượt chạy cùng được công bố', $q$INSERT INTO analysis_runs (model_version_id,full_rerun,status,finished_at,published_at) VALUES (1,true,'published',now(),now())$q$);
SELECT expect_fail('n_total không khớp', $q$INSERT INTO product_aspect_summary VALUES (1,1,'BATTERY',3,1,0,5,0.6,'none')$q$);
SELECT expect_fail('độ tin cậy ngoài [0, 1]', $q$INSERT INTO analysis_results (run_id,review_id,is_others,truncated) VALUES (1,1,false,false); INSERT INTO aspect_sentiments VALUES (currval('analysis_results_id_seq'),'BATTERY','positive',1.2,false)$q$);
-- Khu quản trị và hỗ trợ (bổ sung)
INSERT INTO audit_logs (actor_id,action,target_type,target_id) VALUES (3,'approve_model','model_version',1);
SELECT expect_fail('sửa nhật ký thao tác', $q$UPDATE audit_logs SET action = 'x'$q$);
SELECT expect_fail('xóa nhật ký thao tác', $q$DELETE FROM audit_logs$q$);
SELECT expect_fail('xóa sạch nhật ký thao tác', $q$TRUNCATE audit_logs$q$);
SELECT expect_fail('biến động tồn kho bằng 0', $q$INSERT INTO inventory_movements (product_id,quantity,reason,actor_id) VALUES (1,0,'stocktake',3)$q$);
SELECT expect_fail('điều chỉnh tồn kho tay không có người thực hiện', $q$INSERT INTO inventory_movements (product_id,quantity,reason) VALUES (1,-1,'damage')$q$);
SELECT expect_fail('trừ tồn do đặt hàng mà không gắn đơn', $q$INSERT INTO inventory_movements (product_id,quantity,reason,actor_id) VALUES (1,-1,'order',1)$q$);
INSERT INTO review_aspect_feedback (review_id,aspect_code,polarity,model_polarity,model_confidence) VALUES (1,'BATTERY','neutral','positive',0.91);
SELECT expect_fail('người viết sửa cùng khía cạnh lần hai', $q$INSERT INTO review_aspect_feedback (review_id,aspect_code,polarity) VALUES (1,'BATTERY','negative')$q$);
SELECT expect_fail('bỏ khía cạnh mà mô hình không nhận ra', $q$INSERT INTO review_aspect_feedback (review_id,aspect_code) VALUES (1,'CAMERA')$q$);
SELECT expect_fail('yêu cầu hỗ trợ nêu đơn của người khác', $q$INSERT INTO support_tickets (code,user_id,order_id,topic,content,contact_email) SELECT 'HT0001',1,id,'Đơn hàng','máy lỗi','a@x.vn' FROM orders WHERE code='DH0002'$q$);
SELECT expect_fail('đóng yêu cầu khi chưa phản hồi', $q$INSERT INTO support_tickets (code,user_id,topic,content,contact_email,status) VALUES ('HT0002',1,'Sản phẩm','pin yếu','a@x.vn','closed')$q$);
SELECT expect_fail('lượt chạy theo lịch đi qua bước chờ duyệt', $q$INSERT INTO analysis_runs (model_version_id,status,finished_at) VALUES (1,'pending_publish',now())$q$);
SELECT expect_fail('tỉ lệ theo dõi vượt 1', $q$INSERT INTO run_metrics (run_id,metric_code,value,sample_size) VALUES (1,'below_tau_rate',1.4,500)$q$);
SELECT expect_fail('bật cờ vượt ngưỡng mà không lưu ngưỡng', $q$INSERT INTO run_metrics (run_id,metric_code,value,baseline,sample_size,flagged) VALUES (1,'prediction_psi',0.31,0,500,true)$q$);
-- Lịch chạy batch và tham số làm mịn (bổ sung)
INSERT INTO batch_schedule (id, enabled, interval_days, run_time, next_run_at, set_by) VALUES (1, true, 1, '02:00', now() + interval '1 day', 3);
SELECT expect_fail('thêm dòng lịch thứ hai', $q$INSERT INTO batch_schedule (id) VALUES (2)$q$);
SELECT expect_fail('chu kỳ lịch bằng 0 ngày', $q$UPDATE batch_schedule SET interval_days = 0$q$);
SELECT expect_fail('bật lịch khi chưa có lần chạy kế tiếp', $q$UPDATE batch_schedule SET next_run_at = NULL$q$);
SELECT expect_fail('tỉ lệ khen cộng tỉ lệ chê vượt 1', $q$INSERT INTO aspect_priors (aspect_code,p_global,c_value,p_global_neg) VALUES ('BATTERY',0.7,8,0.4)$q$);
-- Mã sản phẩm, phiên bản mô hình và hoàn tiền (bổ sung)
SELECT expect_fail('mã sản phẩm trùng', $q$INSERT INTO products (brand_id,sku,name,price,data_group) VALUES (1,'SS-A51-128','Galaxy A51 bản 2',6000000,'A')$q$);
SELECT expect_fail('danh sách ảnh không phải mảng', $q$UPDATE products SET images = '{"a": 1}' WHERE id = 1$q$);
INSERT INTO model_versions (name,encoder,artifact_path,temperature,tau,others_threshold,metrics) VALUES ('m3','phobert-base-v2','/models/m3',1.2,0.7,0.5,'{"ece": 0.04}');
SELECT expect_fail('hai ứng viên cùng lúc', $q$INSERT INTO model_versions (name,encoder,artifact_path,temperature,tau,others_threshold) VALUES ('m4','x','/m4',1,0.5,0.5)$q$);
UPDATE payments SET status = 'refund_pending' WHERE id = 1;
SELECT expect_fail('đánh dấu đã hoàn tiền mà không ghi người thực hiện', $q$UPDATE payments SET status = 'refunded', refunded_at = now() WHERE id = 1$q$);
UPDATE payments SET status = 'refunded', refunded_at = now(), refunded_by = 3, refund_note = 'Chuyển khoản lại' WHERE id = 1;
SELECT expect_fail('thanh toán thành công mới cho đơn đã hoàn tiền', $q$INSERT INTO payments (order_id,amount,status,completed_at) VALUES (1,6030000,'succeeded',now())$q$);
-- Truy vấn thống kê theo khía cạnh bằng mệnh đề FILTER (mục 5.2.3)
INSERT INTO analysis_results (run_id,review_id,is_others,truncated) VALUES (1,1,false,false),(1,2,false,false);
INSERT INTO aspect_sentiments VALUES (2,'BATTERY','positive',0.95,false),(3,'CAMERA','positive',0.62,true);
SELECT expect_fail('rà soát nhãn đã xác nhận mà không ghi thời điểm', $q$INSERT INTO label_reviews (result_id,aspect_code,source,status,reviewer_id) SELECT id,'BATTERY','below_tau','confirmed',3 FROM analysis_results WHERE review_id = 1 LIMIT 1$q$);
SELECT r.product_id, s.aspect_code,
       count(*) FILTER (WHERE s.polarity = 'positive') AS n_pos,
       count(*) FILTER (WHERE s.polarity = 'negative') AS n_neg,
       count(*) AS n_total
FROM aspect_sentiments s JOIN analysis_results a ON a.id = s.result_id JOIN reviews r ON r.id = a.review_id
WHERE a.run_id = 1 AND NOT s.below_tau GROUP BY 1, 2;
```
