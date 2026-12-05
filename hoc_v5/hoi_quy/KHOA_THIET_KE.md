# KHOÁ THIẾT KẾ — hồi quy logistic GIỮ / LẬT view H4

Khoá lúc **2026-11-24 23:00**, TRƯỚC khi chạy trên tập kiểm (≥ 2026-07-01). Đến lúc khoá mới chỉ chạy
`--chi-hoc` (không đọc nhãn tập kiểm) và chạy thử nhánh đầy đủ trên dữ liệu giả (T5–T6 của tập học làm "kiểm").

Câu hỏi: học **trọng số** từ dữ liệu (thay vì luật viết tay) có đoán hướng H4 cuối buổi của người đó tốt hơn mốc
**giữ view** (50/77 = 65% ngoài mẫu, `hoc_v5/giu_lat/LUAT_KHOA.md`) không?

## Thiết kế

- **Dữ liệu**: `hoc_v5/giu_lat/dac_trung_moi.csv` (179 buổi có view trước + nhãn: học 102, kiểm 77). Điều kiện = hàm
  trong `DK` / `DK_TL` của `phan_tich.py` (file khoá, chỉ import), True → 1, False/thiếu → 0.
- **Ứng viên bản CHÍNH**: 41 điều kiện = danh sách `ung_vien` của `LUAT_KHOA.md` (đã chọn trên tập học theo lời /
  hành vi người đó) trừ 6 điều kiện `tl_*` (biến thể trendline bị khoá trên cả 180 buổi → không sạch ngoài mẫu).
  Không dùng điều kiện "mô tả" (`di_nguoc_2`…) vì không phải lời người đó.
- **Đích**: y = 1 nếu nhãn N ngược view (LẬT), 0 nếu bằng view. Buổi nhãn PHÂN VÂN bỏ khi học (đoán gì cũng sai)
  nhưng vẫn tính khi chấm.
- **Mô hình**: logistic, hệ số chặn + L2 λ/2·Σw² (không phạt hệ số chặn), Newton. Chọn tiến tham lam theo
  log-likelihood có phạt trên tập đang học; điều kiện phải bật ở ≥ 4 buổi của tập đang học. k ∈ {0..5},
  λ ∈ {10, 3, 1, 0,3}. k = 0 = chỉ tỉ lệ nền = luôn giữ view.
- **Đoán**: P(LẬT) > 0,5 → hướng ngược view, ngược lại → view. Không bao giờ đoán PHÂN VÂN. Ngưỡng cố định, không chỉnh.
- **Chọn (k, λ)**: kiểm chéo mở rộng theo tháng: tháng t (từ 2026-03) đoán bởi mô hình học trên buổi < t; chọn
  log-loss trung bình gộp nhỏ nhất (hoà → k nhỏ, λ lớn).
- **Kết quả CHÍNH — walk-forward**: mỗi tháng kiểm m ∈ {07, 08, 09, 10}: chọn (k, λ) trên các tháng [03, m), học trên
  mọi buổi < m, đoán tháng m. Gộp 77 buổi.
- **Phụ (chỉ tham khảo, không dùng để kết luận)**: (a) bản tĩnh như `LUAT_KHOA.md` (chọn + học chỉ trên < 07/01);
  (b) cùng quy trình với 47 điều kiện có trendline; (c) log-loss ngoài mẫu của mô hình so với tỉ lệ nền k = 0.

## Luật kết luận (bản CHÍNH, 77 buổi, so với giữ view trên cùng buổi)

b = buổi mô hình đúng mà giữ view sai, c = ngược lại; p = McNemar chính xác một phía P(Binom(b+c, ½) ≥ b).

- b > c và p < 0,05 → **CÓ GIÁ TRỊ**.
- b > c và p ≥ 0,05 → **Nhỉnh hơn nhưng chưa chứng minh được**.
- còn lại → **Không hơn giữ view**.

Kết luận thật vẫn cần buổi live MỚI (sau 30/10/2026), như bot v5.

## Minh bạch

- Trước khi viết thiết kế, tôi (Claude) đã đọc `GIU_LAT.md`, trong đó có thống kê trên cả 180 buổi (gồm Δ trên tập
  kiểm) → không chọn tay đặc trưng nào; mọi lựa chọn đặc trưng / k / λ là tự động trên dữ liệu trước tháng được đoán.
- `--chi-hoc` trên tập học đã cho: chọn k = 1, λ = 1, `h4_sai_dai34` (+1,55, chặn −1,56) → P(LẬT) khi bật ≈ 0,497, sát
  ngưỡng 0,5. Ghi lại để thấy kết quả tập kiểm không thể đã được nhìn trước khi chốt.

## Băm (sha256 nội dung chuẩn hoá LF — git `core.autocrlf=true`)

- `hoc_v5/hoi_quy/hoi_quy.py` = `4986d918ff3b9346bd69dfbf9dafde72b26ef82f9689eeb2480eff6279a5c20a`
- `hoc_v5/giu_lat/dac_trung_moi.csv` = `b8dac8712d796463946c84de094e54758c392246d19f2c5bebe21a3ad7cad96c` (khớp bản ở HEAD)
- `hoc_v5/giu_lat/phan_tich.py` = `d78dbb13806ce64beee15e10ce2f3fa6148a270fa0bf10a48795e5bcc01fda59` (khớp `LUAT_KHOA.md`)
