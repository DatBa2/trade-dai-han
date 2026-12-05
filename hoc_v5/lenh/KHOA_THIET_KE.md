# KHOÁ THIẾT KẾ — lệnh theo view người đó, giữ tới TP hoặc nến đóng xác nhận sai

Khoá lúc **2026-11-24 23:22**, TRƯỚC khi chạy mô phỏng trên dữ liệu thật. Đến lúc khoá chỉ tải nến và chạy 5 phép thử
logic thoát lệnh trên dữ liệu giả (PASS).

Cách cầm lệnh (user 24/11/2026): view trung hạn — vào rồi giữ, đánh theo H4 hoặc D1 tuỳ lúc; chỉ thoát khi chạm TP hoặc
khi sai, mà sai phải chờ nến đóng xác nhận rõ mới cắt, không đặt lệnh SL. Giai đoạn: chỉ lúc người đó live (≤ 12–15 tháng).

## Thiết kế

- **Buổi**: `hoc_v5/nhan/*.json` có `cuoi_buoi.thien_huong_h4` ∈ {TĂNG, GIẢM} và `dich_chinh` (167 buổi, 06/01 → 30/10/2026;
  112 có `vo_hieu` kèm giá). Giờ vào C = `C_vn` trong `hoc_v5/giu_lat/dac_trung_moi.csv`.
- **Giá**: Binance USDT-M perp BTCUSDT 5m, 2026-01-01 → 2026-11-24 (94.372 nến, không thiếu). Khung lớn gộp từ 5m theo
  giờ UTC (H4 03/07/11… VN, D1 07:00 VN, tuần thứ Hai).
- **Vào**: giá đóng nến 5m cuối cùng đóng ≤ C; quét từ nến 5m mở ≥ C. Bỏ lệnh nếu giá vào đã vượt đích.
- **Thoát**: râu chạm đích chính (vùng → mép gần: TĂNG mép dưới, GIẢM mép trên) → thoát tại đích; hoặc đủ `so_nen` nến
  `khung` liên tiếp ĐÓNG qua `vo_hieu.gia` (chỉ nến đóng sau lúc vào) → thoát ở giá đóng. Cùng lúc → TP trước. Không SL,
  không hạn; hết dữ liệu → "còn mở", tính theo giá cuối. Lãi = hướng × biến động − 0,1% phí (bỏ qua funding).
- **Bản CHÍNH**: mỗi lúc 1 lệnh; chỉ buổi có đủ đích + mốc sai; đang có lệnh thì bỏ qua các buổi tới khi thoát; vào giá
  thị trường lúc C.
- **Phụ**: (a) mỗi lúc 1 lệnh nhưng vào theo vùng người đó (lệnh cùng chiều `de_xuat_moi` / `dang_giu` có `vao`; giá
  lúc C đã ở phía có lợi của mép → vào luôn, không thì chờ râu chạm mép tới C buổi kế tiếp); (b) từng buổi riêng có mốc
  sai (chồng lệnh); (c) từng buổi riêng KHÔNG có mốc sai (chỉ thoát khi TP).
- **Mốc so**: lệnh gương (đảo chiều, đích / mốc sai đối xứng qua giá vào, cùng cách cầm) và giữ TĂNG / giữ GIẢM cả kỳ.

## Luật kết luận (bản CHÍNH)

- Tổng lãi > 0 VÀ lãi TB/lệnh > 0 có ý nghĩa (t một phía p < 0,05) VÀ tổng lãi > max(giữ TĂNG, giữ GIẢM) cả kỳ → **THẮNG**.
- Tổng lãi > 0 nhưng thiếu điều kiện trên → **Có lãi nhưng chưa chứng minh được**.
- Còn lại → **Lỗ**.

## Minh bạch

- Tôi biết hướng lớn của giá 2026 (đã thấy cache) nhưng chưa xem kết quả lệnh nào; quy tắc là của user, chi tiết chốt ở trên.
- Đây là chấm view THẬT của người đó trong mẫu — chỉ cho biết cách làm của họ có lãi trong kỳ hay không, không phải dự báo.

## Băm (sha256 nội dung chuẩn hoá LF)

- `hoc_v5/lenh/lenh.py` = `f57043f60c56c12e85e83d84eb2d0e8581a37f2b79a91811351d7fb5294b5906`
- `hoc_v5/lenh/du_lieu/btcusdt_perp_5m.csv` = `a8b7765265b08ca8a695cdec93465b0cdac29b0b00005f1dbb63801884ff3002`
- `hoc_v5/giu_lat/dac_trung_moi.csv` = `b8dac8712d796463946c84de094e54758c392246d19f2c5bebe21a3ad7cad96c`
- nối mọi `hoc_v5/nhan/*.json` theo tên = `4e65121dd277b83c8c29f7dc3a038543a42e87d1f7d6a6dae6ab6aae14d130cf`
