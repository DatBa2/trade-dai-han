# KHOÁ THIẾT KẾ — luật "ngược động lượng H4", màu nến D1 BTC, mẫu độc lập 08–12/2025

Khoá lúc **2026-11-25 14:00**, TRƯỚC khi chạy chế độ đầy đủ. Đến lúc khoá chỉ chạy `--mau` (153 ngày; luật CHÍNH có lệnh
122 ngày, PHỤ 153 ngày — không có màu nến hay lãi).

Nguồn giả thuyết: `hoc_v5/mau_d1/KET_QUA.md` (25/11) — các tín hiệu động lượng H4 có hệ số âm ở hầu hết lần học 2026;
đi theo dấu dải EMA34 H4 chỉ đúng 40,2% / 92 ngày ở tập kiểm 2026. User nêu giả thuyết "sách dạy trade là luật MM đặt ra",
yêu cầu kiểm trên nến 08–12/2025 (25/11/2026).

## Thiết kế

- **Đích / giờ / đặc trưng**: y hệt `hoc_v5/mau_d1/` (quyết định 00:00 UTC = 07:00 VN; nến D1 Binance USDT-M perp vừa mở
  đóng trên / dưới giá mở; đặc trưng nến chỉ từ nến 4h đã đóng ≤ T; đã soát + kiểm rò ở đó). Không dùng video.
- **Luật CHÍNH**: nến H4 vừa đóng (00:00 UTC) TRÊN dải EMA34 (EMA34 của high và của low) → đoán ĐỎ; DƯỚI dải → XANH;
  trong dải → không vào. Vào giá mở, ra giá đóng nến D1, trừ phí khứ hồi 0,1%.
- **Luật PHỤ** (báo cáo, không dùng kết luận): ngược dấu tổng 6 dấu `h4_dai34`, `h4_e200`, `h4_rsi`, `h4_keo`, `da_1n`,
  `da_3n`; tổng = 0 → không vào.
- **Mẫu kiểm**: nến D1 mở 2025-08-01 → 2025-12-31 (153 ngày), chưa dùng ở `mau_d1` (chỉ 2026). Trong giới hạn 15 tháng.
- **Mốc so cùng ngày có lệnh**: luôn XANH, luôn ĐỎ, theo sách (theo dải EMA34). Chẩn đoán hai phía: tỉ lệ đúng khi đoán ĐỎ
  so với nền ngày đỏ, khi đoán XANH so với nền ngày xanh (để tách hiệu ứng thật khỏi tỉ lệ nền).
- **Tham chiếu** (trong mẫu, không kết luận): cùng luật trên 2026-01-07 → 2026-11-02 và live từ 2026-11-03.
- **Sức mạnh**: 122 lệnh → cần ≥ 71/122 = 58,2% mới p < 0,05.

## Luật kết luận (luật CHÍNH trên 08–12/2025)

- Đúng > 50% với p nhị thức một phía < 0,05 VÀ lãi TB/lệnh sau phí > 0 VÀ đúng hơn cả luôn XANH lẫn luôn ĐỎ trên cùng
  ngày → **ĐỨNG ĐƯỢC trên mẫu độc lập**.
- Đúng > 50% và lãi > 0 nhưng thiếu điều kiện trên → **Dương nhưng chưa chứng minh được**.
- Còn lại → **KHÔNG đứng được**.

## Minh bạch

- Tôi (Claude) biết giá BTC tới ~06/2026: biết hướng lớn 08–12/2025 (lên đỉnh ~126k đầu 10/2025 rồi giảm mạnh tới cuối
  năm), không nhớ màu từng nến ngày. Luật máy móc, một tham số (dải EMA34 H4 của người đó), chốt trước; điều kiện "hơn
  luôn XANH / luôn ĐỎ cùng ngày" để hướng lớn không tự làm luật thắng.
- `hoc_v5/thi_truong/KET_QUA.md` (24/11) có bảng từng công cụ đứng riêng trên 2025–2026 cho đích khác (hướng 72h, quyết
  định 11:00 VN); trong phiên này tôi chưa đọc bảng đó.
- Giả thuyết nảy ra sau khi xem kết quả 2026 → kết quả 2026 ở mục tham chiếu là trong mẫu, lạc quan theo định nghĩa.

## Băm (sha256 nội dung chuẩn hoá LF)

- `hoc_v5/nguoc_h4/nguoc_h4.py` = `39bd3ce50ec48251882e2c985fae9e7d0dc76b8d01368789a347462dc0b93ecc`
- `hoc_v5/mau_d1/mau_d1.py` = `88c20c5ca28728ce7e9bf24dd8565b706653f3cb858b31f3871e12854d3faf73`
- Dữ liệu: như `hoc_v5/mau_d1/KHOA_THIET_KE.md` (nến 4h `32168614…`, F&G `3ac56de9…`, `chi_bao.py` `1f0a0cde…`)
