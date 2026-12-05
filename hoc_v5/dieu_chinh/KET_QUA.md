# Lấy người đó làm tham khảo, tự chỉnh trọng số — thử lại hướng 72h và lệnh TP / mốc sai

Tạo lúc 2026-11-24 23:30 · `python -X utf8 hoc_v5/dieu_chinh/dieu_chinh.py` · sha256(dieu_chinh.py) = `e03a6aa7cf562bfb1770b11a9a491f027c3a1c233348882c13b66cfcab04d888`. Thiết kế: `KHOA_THIET_KE.md`.
Học = buổi < 2026-07-01 VN (giá cắt ở mốc đó); kiểm = buổi ≥ 2026-07-01. Giá Binance USDT-M perp. Phí 0,1%.

## Bài 1 — hướng sau 72h: khi nào theo, khi nào đánh ngược người đó

- **2026-07**: k = 0, λ = 10 → chặn -0.04
- **2026-08**: k = 0, λ = 10 → chặn -0.23
- **2026-09**: k = 0, λ = 10 → chặn -0.15
- **2026-10**: k = 0, λ = 10 → chặn -0.13

| Cách (tập kiểm, buổi người đó) | n | Đúng hướng 72h | Lãi TB/lệnh sau phí |
|---|---|---|---|
| **Mô hình (người đó + chỉnh)** | 69 | 32/69 = 46% | -0.14% |
| Theo người đó | 69 | 33/69 = 48% | -0.63% |
| Ngược người đó | 69 | 36/69 = 52% | +0.43% |
| Luôn TĂNG | 69 | 35/69 = 51% | +0.85% |
| Luôn GIẢM | 69 | 34/69 = 49% | -1.05% |

Số buổi mô hình đánh ngược người đó: 19/69. So với theo người đó: b (mô hình đúng, theo sai) = 9, c = 10, McNemar một phía p = 0.676.
→ Bài 1: **Không cải thiện**.

## Bài 2 — lệnh giữ tới TP / nến đóng qua mốc sai: chỉnh hệ số đích và khung xác nhận

Tập học (mỗi lúc 1 lệnh, vào lúc C; lệnh chưa đóng tới 2026-07-01 tính theo giá lúc đó):

| Hệ số đích m | Khung xác nhận sai | Lọc buổi | Số lệnh | Tổng lãi | Lệnh lãi |
|---|---|---|---|---|---|
| 1 | nguoi_do | tat_ca | 20 | +28.0% | 65% |
| 1 | nguoi_do | bo_chac_thap | 14 | +12.5% | 57% |
| 1 | nguoi_do | thuan_d1 | 6 | +21.6% | 83% |
| 1 | H4 | tat_ca | 20 | +28.0% | 65% |
| 1 | H4 | bo_chac_thap | 14 | +12.5% | 57% |
| 1 | H4 | thuan_d1 | 6 | +21.6% | 83% |
| 1 | D1 | tat_ca | 19 | +24.6% | 68% |
| 1 | D1 | bo_chac_thap | 14 | +9.8% | 57% |
| 1 | D1 | thuan_d1 | 6 | +19.3% | 83% |
| 0.5 | nguoi_do | tat_ca | 31 | -12.4% | 61% |
| 0.5 | nguoi_do | bo_chac_thap | 21 | +9.1% | 71% |
| 0.5 | nguoi_do | thuan_d1 | 11 | +3.0% | 64% |
| 0.5 | H4 | tat_ca | 31 | -10.4% | 61% |
| 0.5 | H4 | bo_chac_thap | 21 | +9.1% | 71% |
| 0.5 | H4 | thuan_d1 | 11 | +4.2% | 64% |
| 0.5 | D1 | tat_ca | 29 | -11.7% | 62% |
| 0.5 | D1 | bo_chac_thap | 21 | +6.8% | 71% |
| 0.5 | D1 | thuan_d1 | 11 | +1.7% | 64% |
| 0.75 | nguoi_do | tat_ca | 22 | +11.7% | 64% |
| 0.75 | nguoi_do | bo_chac_thap | 15 | +13.5% | 67% |
| 0.75 | nguoi_do | thuan_d1 | 6 | +16.4% | 83% |
| 0.75 | H4 | tat_ca | 23 | +10.5% | 61% |
| 0.75 | H4 | bo_chac_thap | 15 | +13.5% | 67% |
| 0.75 | H4 | thuan_d1 | 6 | +16.4% | 83% |
| 0.75 | D1 | tat_ca | 21 | +8.5% | 67% |
| 0.75 | D1 | bo_chac_thap | 15 | +11.9% | 67% |
| 0.75 | D1 | thuan_d1 | 6 | +14.1% | 83% |
| 1.5 | nguoi_do | tat_ca | 14 | +22.0% | 50% |
| 1.5 | nguoi_do | bo_chac_thap | 10 | -2.6% | 50% |
| 1.5 | nguoi_do | thuan_d1 | 5 | +21.0% | 80% |
| 1.5 | H4 | tat_ca | 14 | +21.8% | 50% |
| 1.5 | H4 | bo_chac_thap | 10 | -2.6% | 50% |
| 1.5 | H4 | thuan_d1 | 5 | +21.0% | 80% |
| 1.5 | D1 | tat_ca | 13 | +16.4% | 54% |
| 1.5 | D1 | bo_chac_thap | 10 | -5.6% | 50% |
| 1.5 | D1 | thuan_d1 | 5 | +18.7% | 80% |

→ Chọn **m = 1, khung = nguoi_do, lọc = tat_ca** (tổng tập học +28.0%).

Tập kiểm (buổi ≥ 2026-07-01, giá tới cuối dữ liệu):

| Cách | Số lệnh | Tổng lãi | Lệnh lãi | Lãi TB/lệnh p (> 0) |
|---|---|---|---|---|
| **Đã chỉnh (núm chọn ở tập học)** | 20 | -4.5% | 60% | 0.607 |
| Mặc định — đúng plan người đó | 20 | -4.5% | 60% | 0.607 |
| Đã chỉnh + hướng theo bài 1 (phụ) | 16 | +11.7% | 62% | 0.201 |

Giữ một chiều cả kỳ kiểm (59,170 → 78,243): TĂNG +32.1% · GIẢM -32.3%.

→ Bài 2: đã chỉnh -4.5% vs mặc định -4.5% → **Không cải thiện**.
