# KHOÁ THIẾT KẾ — lệnh máy móc theo sổ tay người đó, giữ tới TP hoặc nến đóng qua mốc sai (H4, D1)

Khoá lúc **2026-11-25 14:06**, TRƯỚC khi chạy mô phỏng. Đến lúc khoá chỉ tải nến 1h và chạy `--mau`: 5 phép tự kiểm logic
thoát lệnh trên dữ liệu giả (PASS ×5), nến 1h gộp 4h khớp file 4h (lệch 0), kiểm rò tương lai (cắt nến sau X → mọi setup
≤ X y hệt, PASS ×3), đếm số nến có setup (H4 1.039, D1 153 — chưa tính khớp, không có kết quả lệnh nào).

Yêu cầu user (25/11/2026): thử lệnh giữ tới TP hoặc mốc sai theo H4–D1. Cách cầm lệnh (user 24/11): vào rồi giữ, chỉ
thoát khi chạm TP hoặc khi nến đúng khung ĐÓNG xác nhận qua mốc sai; không SL sẵn; dữ liệu ≤ 15 tháng.
Khác `hoc_v5/lenh/` (lệnh theo view THẬT của người đó): ở đây lệnh sinh hoàn toàn bằng luật máy móc từ sổ tay
(`bot_v5/NHAP_VAI.md`), không dùng video.

## Thiết kế

- **Giá**: Binance USDT-M perp BTCUSDT. Tín hiệu trên nến 4h `hoc_v5/thi_truong/du_lieu/btcusdt_perp_4h.csv` (D1 / W1 gộp
  từ 4h theo giờ UTC); khớp / chạm TP / đóng nến trên 1h `du_lieu/btcusdt_perp_1h.csv` (2025-08-01 → 2026-11-24 16:00 UTC,
  11.536 nến, không thiếu).
- **Hai hệ độc lập**: khung K = H4 (khung lớn D1) và K = D1 (khung lớn W1). Mỗi hệ 1 lệnh một lúc. Lệnh đặt từ
  2025-09-01 07:00 VN tới hết dữ liệu.
- Mỗi nến K đóng (lúc T), đang không có lệnh:
  1. **Phe** (NHAP_VAI Bước 5): đóng trên dải EMA34 (EMA34 của high / low) và trên EMA89 → chỉ LONG; đóng dưới dải
     EMA34, dưới EMA89 và EMA200 → chỉ SHORT; còn lại → không đặt. Khung lớn đóng cùng phía EMA89 của nó ("khung lớn
     thắng khung nhỏ"), không thì không đặt.
  2. **Sóng**: B = fractal 7 nến (k = 3, `chi_bao.fractal`) gần nhất đã xác nhận theo chiều lệnh (đỉnh cho LONG, đáy
     cho SHORT); A = fractal ngược chiều gần nhất trước B. Từ B tới T chưa có nến K đóng qua A.
  3. **Vào** (§6.1, Fibo thoái lui 0.5 nhịp vừa chạy): limit ở A→B Fibo 0.5; giá đóng tại T chưa tới mức đó. Limit
     chỉ sống trong nến K kế tiếp (T, T + K]; chạm (râu 1h) → khớp đúng giá limit.
  4. **TP**: CHÍNH = Fibo mở rộng 1.0 tính từ giá vào (vào ± |B − A|, tức R:R ≈ 2 nếu bị cắt ở A); PHỤ = B (về lại
     đỉnh / đáy cũ, R:R ≈ 1). Râu 1h chạm (từ nến 1h sau nến khớp) → thoát đúng giá TP.
  5. **Mốc sai** (§5, L25): A — nến K ĐÓNG qua A (kể cả nến K chứa lúc khớp) → thoát ở giá đóng. Cùng nến 1h vừa chạm
     TP vừa là nến đóng K qua A → TP trước. Không SL, không hạn; hết dữ liệu → "còn mở", tính theo giá cuối.
- **Lãi** = chiều × (ra / vào − 1) − 0,1% phí khứ hồi; bỏ qua funding. Tổng = cộng % (vốn 1×, không lãi kép).
- **Mốc so**: giữ LONG / giữ SHORT cả kỳ (giá mở 2025-09-01 00:00 UTC → giá đóng cuối, trừ phí).
- **Thống kê**: t một phía (Student) cho lãi TB/lệnh > 0. Hai hệ CHÍNH → ngưỡng p < 0,025 mỗi hệ (Bonferroni).

## Luật kết luận (mỗi hệ CHÍNH)

- Tổng lãi > 0 VÀ lãi TB/lệnh > 0 với p < 0,025 VÀ tổng lãi > max(giữ LONG, giữ SHORT) cả kỳ → **THẮNG**.
- Tổng lãi > 0 nhưng thiếu điều kiện trên → **Có lãi nhưng chưa chứng minh được**.
- Còn lại → **Lỗ**. Hệ PHỤ (TP = B) và phần tách LONG / SHORT / giai đoạn chỉ để đọc thêm.

## Minh bạch

- Tôi (Claude) biết hướng lớn của giá cả kỳ (đỉnh ~126k 10/2025 → ~60k 11/2026; đã thấy cache), chưa xem kết quả lệnh
  nào. Luật lấy từ sổ tay, mỗi tham số một giá trị (EMA34/89/200, fractal k = 3, Fibo 0.5, mở rộng 1.0), không thử
  biến thể nào trước khi khoá. Kỳ này có xu hướng giảm mạnh → hệ thuận xu hướng có lợi tự nhiên; vì vậy điều kiện THẮNG
  bắt buộc vượt cả "giữ SHORT".
- Không có lượt soát code độc lập lần này (logic thoát lệnh tự kiểm 5 ca, rò tương lai kiểm 3 mốc cắt); đặc trưng EMA /
  fractal dùng `cong_cu/chi_bao.py` đã soát ở các thử nghiệm trước.
- D1 dự kiến ít lệnh (vài chục trở xuống) → khó đạt ý nghĩa thống kê dù có lãi.

## Băm (sha256 nội dung chuẩn hoá LF)

- `hoc_v5/lenh_may/lenh_may.py` = `aba66881d1b461dd5be821897bbdbf4b88f8203b032dd935deb2eed2c2382590`
- `hoc_v5/lenh_may/du_lieu/btcusdt_perp_1h.csv` = `68c532f25fa20a4092b786332f5e3671c317a75a647411d632c570d5c5ea582c`
- `hoc_v5/thi_truong/du_lieu/btcusdt_perp_4h.csv` = `32168614f9f8d5a4cd2feadd5b7df8353d12c1af457ca4b255b0525c43159748`
- `hoc_v5/thi_truong/thi_truong.py` = `c7b586d6a4df0e3b9eeddee50ddd971bf5234f39ec21704fee99dd9a1846b813`
- `cong_cu/chi_bao.py` = `1f0a0cde1ccfa7b1d6ba6bc9f043b4bc8cd5a21e2212ae9d23073dd60f02a757`
