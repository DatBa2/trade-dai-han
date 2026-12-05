# KHOÁ THIẾT KẾ — màu nến D1 BTC lúc 07:00 VN, trọng số từ video (nhãn LLM) + nến thật

Khoá lúc **2026-11-25 13:57**, TRƯỚC khi chạy chế độ đầy đủ. Đến lúc khoá chỉ chạy `--mau` (đếm mẫu + kiểm rò tương
lai: cắt nến sau X, đầu độc F&G mốc ≥ X thành 999, đảo dấu nhãn buổi kết thúc ≥ X → đặc trưng mọi ngày ≤ X y hệt,
PASS ×3; đối chứng: 146/146 ngày sau X bị lệch, tức phép thử có tác dụng) và một lượt soát code độc lập (subagent
Sonnet, không được chạy chế độ đầy đủ). Soát tìm ra và đã sửa trước khi khoá: (1) mục live crash vì ngày tháng 11 không
có khoá video; (2) cột "Chiều" lấy hệ số học trên cả tập kiểm → đổi sang hệ số học chỉ trên tập học; (3) kiểm rò chỉ cắt
nến → thêm đầu độc F&G + nhãn video. Không thấy rò ở đặc trưng, đích, ghép buổi, chuẩn hoá, chọn λ.

Yêu cầu user (25/11/2026): trích trọng số từ video + nến thật để đoán nến ngày BTC đóng xanh hay đỏ; nguồn video = nhãn
LLM đã rút; chốt dự đoán lúc 07:00 VN cho cây D1 vừa mở; đánh giá từng trọng số nên tăng hay bớt. User nêu giả thuyết
"sách dạy trade là luật chơi MM đặt ra cho mọi người theo" → kiểm bằng dấu hệ số (xem "Chiều" bên dưới).

## Thiết kế

- **Đích**: nến D1 Binance USDT-M perp BTCUSDT mở 00:00 UTC (07:00 VN) ngày d. XANH (y = 1) khi giá đóng > giá mở, ĐỎ
  (y = 0) khi nhỏ hơn, bằng → bỏ. Dựng từ 6 nến 4h `hoc_v5/thi_truong/du_lieu/btcusdt_perp_4h.csv` (mở = open nến 4h mở
  lúc T, đóng = close nến 4h mở lúc T + 20h).
- **Quyết định**: 00:00 UTC ngày d. **22 đặc trưng nến** = `DT` của `thi_truong.py`, gọi lại đúng `lap_mau` với
  `GIO_QD = 0`, chỉ nến 4h đã đóng ≤ T; F&G lấy giá trị ngày d−1 (giá trị gắn mốc 00:00 UTC ngày d coi như chưa có).
- **5 đặc trưng video** (±1 / 0) từ buổi live gần nhất có giờ kết thúc (`C_vn`, `hoc_v5/giu_lat/dac_trung_moi.csv`)
  trước 07:00 VN ngày d, nhãn `hoc_v5/nhan/` (180 buổi, LLM rút mù, bộ khoá `KHOA_NHAN.md`):
  `v_h4` hướng H4 cuối buổi · `v_d1` view D1 · `v_w1` view W1 (dấu tổng các mục cùng khung; PHÂN VÂN = 0) ·
  `v_chang` hướng chặng kế tiếp · `v_lenh` dấu tổng lệnh đang giữ + đề xuất mới (LONG +1 / SHORT −1).
  Buổi cũ hơn 96h → bỏ ngày đó khỏi mọi mô hình và mốc so (25 ngày: Tết, nghỉ lễ…).
- **Mẫu**: ngày d 2026-01-07 → 2026-11-02 (buổi 30/10 phủ tới thứ Hai 02/11) = 275 ngày. Chỉ giai đoạn người đó live
  (≤ 15 tháng, theo yêu cầu user 24/11); nến trước 2026 chỉ để khởi động EMA.
  **Học** = d < 2026-07-01 (157 ngày). **Kiểm** = 2026-07-01 → 2026-11-02 (118 ngày).
- **Mô hình**: logistic L2 (`thi_truong.fit`), chuẩn hoá theo tập học từng lần, không phạt hệ số chặn. Walk-forward theo
  tháng: đầu tháng m học trên mọi ngày 2026-01-07 ≤ d < m, đoán các ngày trong tháng m. Đoán XANH khi P > 0,5.
  - M1 **CHÍNH** = 5 video + 22 nến · M2 = chỉ nến · M3 = chỉ video · M0 = chỉ hệ số chặn (tỉ lệ xanh).
  - **Chọn λ** ∈ {10000, 3000, 1000, 300, 100, 30, 10, 3, 1} riêng cho từng mô hình: log-loss nhỏ nhất khi đoán thử
    2026-03 → 2026-06 trên tập học; hoà → λ lớn hơn.
- **Mốc so**: luôn XANH, luôn ĐỎ, theo / ngược màu nến hôm qua, theo / ngược hướng H4 cuối buổi của người đó, theo chặng
  kế tiếp của người đó.
- **Chấm**: % đúng màu, p nhị thức chính xác một phía (đúng > 50%); lãi TB/lệnh = vào giá mở, ra giá đóng nến D1 theo
  màu đoán, trừ phí khứ hồi 0,1% (bỏ qua funding), p một phía (ngày không chồng nhau); log-loss. McNemar chính xác một
  phía: M1 vs M2 (video có thêm thông tin không), M1 vs theo người đó.
- **Sức mạnh thống kê**: 118 ngày kiểm → cần ≥ 69/118 = 58,5% đúng mới p < 0,05. Lợi thế nhỏ hơn không phát hiện được.

## Đánh giá từng trọng số (M1) — tăng / giữ / bớt

- Hệ số học = M1 học trên 157 ngày tập học → "Chiều" và khuyến nghị. Hệ số cuối = M1 học trên toàn bộ 275 ngày (λ của
  M1) — bộ trọng số dùng cho dự đoán sau này, không dùng để quyết định tăng/bớt.
- Δ học tính trên chính khoảng đã chọn λ (2026-03 → 06) → hơi lạc quan; chỉ dùng xếp hạng đặc trưng.
- Δ = log-loss khi BỎ riêng đặc trưng đó − log-loss đủ (cùng λ, cùng walk-forward). Δ > 0 = đặc trưng có ích.
- **Khuyến nghị lấy theo tập học** (đoán thử 2026-03 → 06): **TĂNG** khi Δ học > 0,002 và hệ số cùng dấu cả 4 lần học;
  **GIỮ** khi Δ học > 0; **BỚT/BỎ** khi Δ học ≤ 0. Δ trên tập kiểm và tỉ lệ đúng khi đi theo dấu riêng đặc trưng đó chỉ để
  đối chiếu ("khớp" = Δ học và Δ kiểm cùng dấu).
- **Chiều** (giả thuyết MM của user): mọi đặc trưng định hướng dương = nghiêng TĂNG theo cách đọc của sách / người đó. Hệ
  số học dương = thị trường đi THEO sách; âm = đi NGƯỢC. Giả thuyết "MM làm ngược sách" chỉ đứng được nếu hệ số âm VÀ
  cùng dấu qua các lần học VÀ Δ > 0 ở cả học lẫn kiểm.

## Luật kết luận (M1 trên tập kiểm)

- Đúng > 50% với p < 0,05 VÀ lãi TB > 0 VÀ đúng hơn cả luôn XANH lẫn luôn ĐỎ VÀ log-loss < M0 → **CÓ LỢI THẾ**.
- Đúng > 50% và lãi TB > 0 nhưng thiếu điều kiện trên → **Dương nhưng chưa chứng minh được**.
- Còn lại → **Không có lợi thế**.
- Video có thêm thông tin: M1 vs M2 McNemar p < 0,05 và M1 đúng hơn M2 → **có**; còn lại **chưa thấy**.
- Live mới từ 2026-11-03: chỉ M2 (buổi tháng 11 chưa có nhãn video), chỉ để theo dõi.

## Minh bạch

- Các thử nghiệm 24/11 (`hoc_v5/thi_truong/`, `hoc_v5/dieu_chinh/`, `hoc_v5/hoi_quy/`) đều không thấy lợi thế; màu nến
  ngày còn nhiễu hơn hướng 72h → dự kiến trước: M1 rất có thể chỉ quanh tỉ lệ nền.
- Tôi (Claude) biết giá BTC tới ~06/2026 và đã thấy giá trong cache tới 25/11/2026 (≈60k), tức biết hướng lớn cả hai tập.
  Đặc trưng / lưới λ / luật kết luận / ngưỡng khuyến nghị chốt trước; mọi lựa chọn là tự động trên dữ liệu trước tháng m.
- Mẫu nhỏ (157 / 118 ngày) → hệ số từng đặc trưng dao động mạnh; khuyến nghị tăng/bớt là gợi ý, không phải kết luận.
  Đặc trưng hiếm khác 0 trong cửa sổ học đầu (nhấn chìm, vài đặc trưng video) có thể cho xác suất cực đoan; L2 hãm bớt.
- Mục live học tới 31/10 (thiếu 2 ngày 01–02/11 đã biết đích) — cũ chứ không rò.

## Băm (sha256 nội dung chuẩn hoá LF)

- `hoc_v5/mau_d1/mau_d1.py` = `88c20c5ca28728ce7e9bf24dd8565b706653f3cb858b31f3871e12854d3faf73`
- `hoc_v5/thi_truong/thi_truong.py` = `c7b586d6a4df0e3b9eeddee50ddd971bf5234f39ec21704fee99dd9a1846b813`
- `hoc_v5/thi_truong/du_lieu/btcusdt_perp_4h.csv` = `32168614f9f8d5a4cd2feadd5b7df8353d12c1af457ca4b255b0525c43159748`
- `bot_v5/cache/fng.json` = `3ac56de9a0cdef921cb55a51ec0776ceb004af3901a0f3a01bd88d63ab83e6a4`
- `cong_cu/chi_bao.py` = `1f0a0cde1ccfa7b1d6ba6bc9f043b4bc8cd5a21e2212ae9d23073dd60f02a757`
- `hoc_v5/giu_lat/dac_trung_moi.csv` = `b8dac8712d796463946c84de094e54758c392246d19f2c5bebe21a3ad7cad96c`
- `hoc_v5/nhan/` = bộ khoá trong `hoc_v5/KHOA_NHAN.md`
