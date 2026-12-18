# Bằng chứng NF-04, NF-05 - cho mục 7.4 (18/12/2026)

Theo mục 4.4 của `Viec_Backend_09-12.md`. Mã nguồn: nhánh `feat/backend-phase1-complete`, commit `e924065`, cộng test `tests/test_nf04_roles.py` (chưa commit). NF-03 chưa đo được: cần tệp mô hình PhoBERT (công cụ đo đã có ở `backend/scripts/measure_nf03.py`).

## NF-04: Bảo mật (xác thực bằng token, mã hóa mật khẩu, phân quyền theo vai trò)

### Kiểm thử phân quyền theo từng vai trò
`backend/tests/test_nf04_roles.py` gọi **toàn bộ 57 endpoint** (56 endpoint Giai đoạn 1 của Bảng 5.56 và C.1, cộng `/health`) với từng vai trò trong 5 vai trò (người mua, nhân viên bán hàng, quản lý ngành hàng, chuyên viên CSKH, quản trị hệ thống) và khi không có token:

| Nhóm | Số endpoint | Kỳ vọng | Kết quả |
|---|---|---|---|
| Công khai (danh mục, gợi ý, `/analyze`, đăng ký, đăng nhập, `/health`) | 11 | Không đòi token | Đạt |
| Mọi vai trò đã đăng nhập (`/auth/me`, `/auth/logout`) | 2 | Không token: 401; cả 5 vai trò: được phép | Đạt |
| Người mua (giỏ, đặt hàng, thanh toán, đơn của tôi, viết đánh giá, xác nhận khía cạnh) | 12 | Không token: 401; 4 vai trò còn lại: 403 `FORBIDDEN` | Đạt |
| Nhân viên bán hàng (`/admin/orders`) | 4 | Như trên | Đạt |
| Quản lý ngành hàng (`/admin/products`, `/dashboard/aspects`) | 8 | Như trên | Đạt |
| CSKH và quản lý ngành hàng (`/reviews/search`, `/reviews/{id}/order`) | 2 | Như trên | Đạt |
| Quản trị hệ thống (tài khoản, nhật ký thao tác, lượt chạy, lịch, mô hình) | 18 | Như trên | Đạt |

- Tổng cộng 236 lượt gọi kiểm quyền, cộng phần đăng xuất của cả 5 vai trò; toàn bộ đạt.
- Bảng quyền mong đợi trong test được **viết tay theo cột tác nhân của Bảng 5.56 và C.1**, không đọc từ code. Test cũng thất bại khi có endpoint mới chưa được xếp vai trò.
- Đã thử cố ý gán sai vai trò cho `GET /admin/audit-logs` (cho quản lý ngành hàng): test thất bại đúng chỗ, rồi đạt lại sau khi trả về như cũ.

Các TC phân quyền của Bảng 5.58-5.62, đều đạt (`Ket_qua_kiem_thu_6.2.md`): TC-28 (không token → 401), TC-30 (thêm vào giỏ khi chưa đăng nhập → 401), TC-40 (xem đơn của người khác → 404, không lộ đơn có tồn tại), TC-43 (người mua đổi trạng thái đơn → 403), TC-56 (CSKH mở danh sách tài khoản → 403). Liên quan: TC-27 (token sau khi đăng xuất → 401), TC-55 (khóa tài khoản → token cũ và đăng nhập lại đều 401).

### Xác thực bằng token
- Token JWT ký HS256, khóa bí mật đặt trong biến môi trường `JWT_SECRET` (không nằm trong mã nguồn), hạn mặc định 720 phút. Token bắt buộc có `sub`, `sid`, `exp`.
- Mỗi token gắn với một phiên trong bảng `auth_sessions`. Mỗi yêu cầu kiểm phiên còn hạn, chưa bị thu hồi và tài khoản chưa bị khóa, nên đăng xuất (TC-27) và khóa tài khoản (TC-55) có hiệu lực ngay, không phải đợi token hết hạn.
- Đăng nhập sai mật khẩu và sai email trả cùng một thông điệp (TC-26). Email không tồn tại vẫn chạy một lần kiểm băm giả, để thời gian phản hồi không lộ email nào đã đăng ký.

### Mã hóa mật khẩu
- **Argon2id** (thư viện `pwdlib`, cấu hình khuyến nghị): bộ nhớ 64 MiB (m = 65.536 KiB), 3 vòng lặp (t = 3), 4 luồng (p = 4); mỗi mật khẩu có muối ngẫu nhiên riêng. Chuỗi lưu trong `users.password_hash` có dạng `$argon2id$v=19$m=65536,t=3,p=4$...` (TC-24 kiểm chuỗi lưu khác mật khẩu gốc).
- Mật khẩu tối thiểu 8 ký tự (đăng ký, và khi quản trị viên tạo tài khoản nhân viên).
- Băm chạy ở luồng phụ để không chặn các yêu cầu khác (lỗi phát hiện khi kiểm thử tải, mục 7.2).

### Biện pháp liên quan khác
- Dữ liệu đầu vào được kiểm theo kiểu khai báo (Pydantic); trường lạ trong thân yêu cầu đặt hàng bị từ chối.
- Chuyên viên CSKH và quản lý ngành hàng xem đơn liên quan của một đánh giá mà không thấy tên, số điện thoại, địa chỉ người nhận (UC16).
- `audit_logs` chỉ thêm dòng: trigger trong CSDL chặn sửa, xóa, truncate.
- `/analyze` giới hạn 10 lượt mỗi phút cho mỗi địa chỉ (TC-19).

## NF-05: Khả năng triển khai (toàn hệ thống khởi động được bằng một lệnh)

### Cách thử (lần 2, 18/12/2026, đủ ba container)
Máy sạch được mô phỏng trên máy dev như sau:
- Clone mới **cả hai repo** cạnh nhau (`aspectra` commit `9988e3f` cộng thay đổi Compose thêm container `frontend`; `aspectra-ui` commit `2240c71`) vào thư mục trống.
- Dùng dự án Docker Compose riêng (`-p aspectra-nf05`), với mạng, volume CSDL, cổng và tệp `.env` riêng.
- Build cả hai image với `--no-cache --pull`: tải lại ảnh nền và cài lại mọi thư viện.
- Làm đúng các bước trong `README.md`, cuối cùng mở các màn hình bằng trình duyệt qua chính container `frontend`.

Hạn chế: Docker Engine của máy dev vẫn được dùng chung, và chưa thử trên một máy vật lý khác.

Máy: Intel Core i5-9300H, 16 GB RAM, Arch Linux, Docker 29.10.

### Kết quả
| Bước | Lệnh | Thời gian | Kết quả |
|---|---|---|---|
| 1 | Clone hai repo cạnh nhau; `cp infra/env.example infra/.env`, đặt `POSTGRES_PASSWORD`, `JWT_SECRET` | thủ công | |
| 2 | Tải UIT-ViSFD (ghim commit, kiểm SHA-256), giải nén | dưới 1 giây | SHA-256 khớp |
| 3a | Build hai image lần đầu (không cache) | 110 giây | Backend 572 MB (Python 3.12, JRE, VnCoreNLP 1.2); Frontend 50 MB (nginx và bản build React, gói JS chính 119 kB sau nén) |
| 3b | **`docker compose -f infra/docker-compose.yml up -d --wait`** | **27 giây** | Ba container `db`, `backend`, `frontend` đều `healthy`; Backend tự chạy migration Alembic tới `0004` |
| | `curl localhost:8080/api/v1/health` (qua nginx của Frontend) | | `{"status":"ok","db":"ok"}` |
| 4 | `python -m app.cli seed-reference`, `load-catalog`, `create-admin`, `seed-users` | 5 giây | 10 khía cạnh, 10 hãng, 30 sản phẩm, 8.812 đánh giá, 0 dòng bị loại; tài khoản quản trị và bốn tài khoản mẫu |
| 5 | Đăng nhập quản trị, `POST /admin/runs` (scope new) | 34 giây | Lượt batch đầu tiên `published` |
| 6 | Mở 23 trang bằng Chromium qua `http://localhost:8081` (đủ 20 màn hình Giai đoạn 1, cùng Liên hệ, Điều khoản, thêm sản phẩm), đăng nhập theo 5 vai trò | | **23/23 trang không lỗi JavaScript, không yêu cầu API nào lỗi** |

Lần build đầu phụ thuộc tốc độ mạng. Từ lần sau, toàn hệ thống khởi động bằng đúng một lệnh ở bước 3b. Người dùng mở cửa hàng và khu quản trị ở `http://localhost:8080`.

### Kiến trúc triển khai (khớp mục 5.3.1, Hình 5.8)
- `frontend`: nginx phục vụ bản build React, chuyển `/api` sang `backend:8000`, nén gzip, cache dài hạn cho tài nguyên đã băm tên.
- `backend`: FastAPI một tiến trình, kèm tác vụ batch, VnCoreNLP và mô hình. Backend chỉ tin tiêu đề `X-Forwarded-For` khi yêu cầu đến từ mạng nội bộ của Compose, nên giới hạn lượt `/analyze` tính theo địa chỉ thật của từng người (đã kiểm: log Backend ghi địa chỉ người dùng, không phải địa chỉ container nginx).
- `db`: PostgreSQL 16, dữ liệu trong volume.
- Ba cổng chỉ mở cho `localhost`; muốn cho máy khác trong mạng truy cập thì sửa phần `ports` của `frontend`.

### Bước thủ công còn phải làm (một lần, khi cài đặt)
1. Clone hai repo cạnh nhau, tạo `infra/.env` và đặt hai giá trị bí mật. Việc đặt bí mật cố ý để thủ công, để bí mật không nằm trong mã nguồn.
2. Tải UIT-ViSFD theo README. Bộ dữ liệu không được đưa vào repo.
3. Các lệnh nạp dữ liệu và tạo quản trị viên (bước 4), rồi chạy lượt batch đầu tiên (bước 5). Các lệnh nạp chạy lại được mà không nạp trùng.

### Lần thử trước (sáng 18/12, hai container)
Khi chưa có container `frontend`: build Backend 121 giây, `up` 16 giây, nạp dữ liệu 6 giây, lượt batch đầu 33 giây. Thiếu container Frontend so với mục 5.3.1; nay đã đủ.
