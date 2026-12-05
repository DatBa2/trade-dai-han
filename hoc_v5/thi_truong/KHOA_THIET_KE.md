# KHOÁ THIẾT KẾ — công cụ của người đó vs thị trường (BTC, đúng hướng sau 72h)

Khoá lúc **2026-11-24 23:13**, TRƯỚC khi chạy tập kiểm (quyết định ≥ 2025-01-01). Đến lúc khoá chỉ chạy `--phat-trien`
(nến cắt ở 2025-01-01 00:00 UTC) và phép kiểm rò tương lai (cắt / đầu độc nến sau X → đặc trưng ≤ X y hệt: PASS ×4).

Thước đo = thước chính mới của dự án (`DESIGN.md`, user chốt 24/11/2026): **đúng hướng sau 72h**, kèm lãi/lỗ sau phí.

## Thiết kế

- **Nến**: Binance USDT-M perp BTCUSDT 4h, 2019-09-08 → 2026-11-24 (`du_lieu/btcusdt_perp_4h.csv`, 15.804 nến, không
  thiếu). D1 / W1 gộp từ 4h (D1 mở 00:00 UTC = 07:00 VN, tuần mở thứ Hai 00:00 UTC). F&G: `bot_v5/cache/fng.json`.
- **Quyết định**: mỗi ngày lúc 11:00 VN (nến H4 00:00–04:00 UTC vừa đóng). Đích = giá đóng nến H4 72h sau.
  Đúng = cùng dấu với biến động; lãi = hướng × biến động − 0,1% phí khứ hồi (bỏ qua funding).
- **22 đặc trưng = công cụ người đó dùng**, chỉ từ nến đã đóng ≤ T (`DT` trong `thi_truong.py`): dải EMA34 / EMA89 /
  200 / 610 H4, xếp EMA, RSI, kéo giãn theo ATR, phá fractal H4 / D1, dải EMA34 / EMA89 / 200 D1, RSI D1, màu nến D1 / tuần,
  nhấn chìm, volume D1, vị trí trong sóng D1, EMA34 tuần, đà 24h / 72h, F&G.
- **Mô hình**: logistic L2 trên đặc trưng chuẩn hoá (theo tập học từng lần), không phạt hệ số chặn. Walk-forward theo
  quý: đầu quý Q học trên mọi mẫu có đích ≤ Q, đoán các ngày trong quý. Đoán TĂNG khi P > 0,5, không đứng ngoài.
- **Chọn λ** ∈ {10000, 3000, 1000, 300, 100, 30, 10, 3, 1}: log-loss nhỏ nhất trên tập phát triển (quyết định
  2021-01-01 → 2024-12-28). Kết quả `--phat-trien`: **λ = 10000** (mô hình ≈ chỉ hệ số chặn ≈ luôn TĂNG).
- **Tập kiểm**: quyết định 2025-01-01 → 2026-10-31. **Live mới**: từ 2026-11-01 (ít ngày, chỉ theo dõi).
- **Mốc so**: luôn TĂNG, luôn GIẢM, theo đà 72h; từng công cụ đứng riêng (đi theo dấu, 0 = không vào); view của người
  đó trên các ngày họ live (buổi gần 11:00 VN nhất, chấm từ 11:00 VN — gần đúng giờ).
- **Thống kê**: p một phía, sai số Newey-West lag 2 (đích 72h của các ngày liền nhau chồng lên nhau).

## Luật kết luận (mô hình trên tập kiểm)

- Đúng > 50% với p < 0,05 VÀ lãi TB sau phí > 0 VÀ đúng nhiều hơn cả luôn TĂNG lẫn luôn GIẢM → **CÓ LỢI THẾ**.
- Đúng > 50% và lãi > 0 nhưng thiếu điều kiện trên → **Dương nhưng chưa chứng minh được**.
- Còn lại → **Không có lợi thế**.

## Minh bạch

- Tập phát triển đã cho thấy: không công cụ nào đứng riêng vượt 50% có ý nghĩa (46,5–51,9%); mọi λ có log-loss tệ hơn
  đoán 50/50 (0,693); λ chọn ra triệt tiêu đặc trưng. Vì vậy **kết quả mô hình ở tập kiểm gần như chỉ là luôn TĂNG
  hay luôn GIẢM theo tỉ lệ nền của tập học** — nói trước để không ai đọc nó như một tín hiệu.
- Tôi (Claude) biết giá BTC tới ~06/2026 và đã thấy giá trong cache (≈101k 06/2025 → ≈60k 11/2026), tức biết hướng lớn
  của tập kiểm. Thiết kế đặc trưng / lưới λ / luật kết luận chốt trước, mọi lựa chọn là tự động trên dữ liệu trước Q.

## Băm (sha256 nội dung chuẩn hoá LF)

- `hoc_v5/thi_truong/thi_truong.py` = `c7b586d6a4df0e3b9eeddee50ddd971bf5234f39ec21704fee99dd9a1846b813`
- `hoc_v5/thi_truong/du_lieu/btcusdt_perp_4h.csv` = `32168614f9f8d5a4cd2feadd5b7df8353d12c1af457ca4b255b0525c43159748`
- `bot_v5/cache/fng.json` = `3ac56de9a0cdef921cb55a51ec0776ceb004af3901a0f3a01bd88d63ab83e6a4`
- `cong_cu/chi_bao.py` = `1f0a0cde1ccfa7b1d6ba6bc9f043b4bc8cd5a21e2212ae9d23073dd60f02a757`
