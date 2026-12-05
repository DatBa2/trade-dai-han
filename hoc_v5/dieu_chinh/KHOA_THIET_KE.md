# KHOÁ THIẾT KẾ — lấy người đó làm tham khảo, tự chỉnh trọng số, thử lại 2 bài

Khoá lúc **2026-11-24 23:30**, TRƯỚC khi chạy tập kiểm. Đến lúc khoá chỉ chạy `--chi-hoc` (giá cắt ở 2026-07-01 00:00 VN).

Yêu cầu user (24/11/2026): lấy người đó làm tham khảo rồi tự điều chỉnh trọng số, thử lại các bài trên. Chỉ giai đoạn
người đó live. Học = buổi < 2026-07-01 VN; kiểm = buổi 2026-07-01 → 2026-10-30. Chi tiết: docstring `dieu_chinh.py`.

## Bài 1 — hướng sau 72h

- Đích: hướng người đó có đúng sau 72h không (từ giá lúc C). Đặc trưng: 22 công cụ của `hoc_v5/thi_truong` tại nến H4
  đã đóng cuối ≤ C, nhân với hướng họ; độ chắc; có lật view; có mốc sai.
- Logistic L2, chọn tiến ≤ 3, λ ∈ {10, 3, 1, 0,3}; (k, λ) theo log-loss kiểm chéo theo tháng (từ 2026-03); tập kiểm
  walk-forward theo tháng (chỉ học trên buổi đã biết đích trước đầu tháng).
- **Người đó là tham khảo**: P(họ đúng) ≥ 0,45 → theo họ; < 0,45 → đánh ngược. (Sửa trong lúc chạy tập học: luật cũ
  ngưỡng 0,5 khiến mô hình k = 0 với P = 0,49 đánh ngược MỌI buổi chỉ vì nhiễu 1%.)
- Kết luận so với "theo người đó" trên tập kiểm: b > c và McNemar một phía p < 0,05 → **Cải thiện**; b > c →
  **Nhỉnh hơn nhưng chưa chứng minh được**; còn lại → **Không cải thiện**.

## Bài 2 — lệnh giữ tới TP / nến đóng qua mốc sai (cách cầm của user)

- Như bản chính `hoc_v5/lenh` (mỗi lúc 1 lệnh, vào lúc C, buổi có đích + mốc sai, không SL, phí 0,1%).
- Núm chỉnh (36 tổ hợp): hệ số đích m ∈ {1; 0,5; 0,75; 1,5}; khung xác nhận sai ∈ {người đó, ép H4, ép D1};
  lọc buổi ∈ {tất cả, bỏ buổi độ chắc thấp, chỉ khi dải EMA34 D1 thuận hướng họ}. Chọn tổng lãi cao nhất trên tập học
  (lệnh chưa đóng tính theo giá 2026-07-01); hoà → mặc định. Kết quả `--chi-hoc`: **m = 1, khung người đó, tất cả** =
  đúng plan người đó (+28,0% tập học) → trên tập kiểm bản đã chỉnh trùng bản mặc định.
- Kết luận: đã chỉnh > mặc định, > 0 và t một phía p < 0,05 → **Cải thiện có ý nghĩa**; đã chỉnh > mặc định →
  **Nhỉnh hơn nhưng chưa chứng minh được**; còn lại → **Không cải thiện**.
- Phụ: núm đã chọn + hướng theo bài 1 (đánh ngược ở buổi bài 1 bảo ngược).

## Minh bạch

- Tôi (Claude) đã thấy kết quả từng lệnh T7–T10 của bản mặc định (`hoc_v5/lenh/KET_QUA.md`) trước khi chọn lưới núm.
  Mọi lựa chọn núm là tự động trên tập học; lưới chốt trước khi chạy tập kiểm của bài này.
- Ngưỡng 0,45 và núm lọc được thêm sau lần chạy `--chi-hoc` đầu (chỉ tập học), trước khi chạy tập kiểm.

## Băm (sha256 nội dung chuẩn hoá LF)

- `hoc_v5/dieu_chinh/dieu_chinh.py` = `e03a6aa7cf562bfb1770b11a9a491f027c3a1c233348882c13b66cfcab04d888`
- Dữ liệu dùng chung, băm ở `hoc_v5/lenh/KHOA_THIET_KE.md` và `hoc_v5/thi_truong/KHOA_THIET_KE.md`.
