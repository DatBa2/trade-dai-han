# Công cụ của người đó vs thị trường — BTC, đúng hướng sau 72h

Tạo lúc 2026-11-24 23:12 · `python -X utf8 hoc_v5/thi_truong/thi_truong.py` · sha256(thi_truong.py) = `c7b586d6a4df0e3b9eeddee50ddd971bf5234f39ec21704fee99dd9a1846b813`.
Nến Binance USDT-M perp BTCUSDT 4h 2019-09-08 16:00 → 2026-11-24 16:00 UTC; quyết định 11:00 VN mỗi ngày; 2403 ngày đủ đặc trưng từ 2020-04-27. Phí khứ hồi 0.1%, bỏ qua funding. p = một phía, sai số Newey-West lag 2 (đích 72h chồng nhau). Thiết kế: `KHOA_THIET_KE.md`.

## 1. Tập phát triển

### Chọn λ trên tập phát triển (2021-01-01 → 2024-12-28, walk-forward theo quý; chọn log-loss nhỏ nhất)

| λ | log-loss | Đúng hướng 72h | Lãi TB/lệnh sau phí |
|---|---|---|---|
| 10000 | 0.6980 | 52.1% | +0.284% |
| 3000 | 0.6985 | 52.1% | +0.284% |
| 1000 | 0.6998 | 50.1% | +0.124% |
| 300 | 0.7036 | 49.5% | +0.076% |
| 100 | 0.7111 | 50.1% | +0.105% |
| 30 | 0.7248 | 50.3% | +0.180% |
| 10 | 0.7403 | 50.2% | +0.196% |
| 3 | 0.7588 | 50.6% | +0.164% |
| 1 | 0.7762 | 50.5% | +0.189% |

→ **λ = 10000**

| Cách đoán | n | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| **Mô hình (trọng số học walk-forward)** | 1458 | 52.1% | 0.117 | +0.284% | 0.088 |
| Luôn TĂNG | 1458 | 52.1% | 0.117 | +0.284% | 0.088 |
| Luôn GIẢM | 1458 | 47.9% | 0.883 | -0.484% | 0.989 |
| Theo đà 72h | 1458 | 49.3% | 0.668 | +0.072% | 0.345 |

Từng công cụ đứng riêng (luật cố định, không học → cả giai đoạn là ngoài mẫu):

| Công cụ (đi theo dấu; 0 = không vào) | Số ngày có tín hiệu | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| `h4_dai34` Giá H4 so với dải EMA34 (trên +1 / trong 0 / dưới −1) | 1150/1458 | 48.2% | 0.837 | -0.044% | 0.581 |
| `h4_e89` Giá H4 trên/dưới EMA89 | 1458/1458 | 50.5% | 0.369 | +0.074% | 0.352 |
| `h4_e200` Giá H4 trên/dưới EMA200 | 1458/1458 | 51.9% | 0.135 | +0.233% | 0.123 |
| `h4_e610` Giá H4 trên/dưới EMA610 | 1458/1458 | 51.0% | 0.286 | +0.252% | 0.107 |
| `h4_xep` EMA34/89/200 H4 xếp tăng (+1) / giảm (−1) | 1160/1458 | 51.5% | 0.220 | +0.078% | 0.369 |
| `h4_rsi` RSI14 H4 (−50 → ±1) | 1458/1458 | 48.8% | 0.778 | +0.071% | 0.351 |
| `h4_keo` Khoảng cách giá − EMA34 H4 theo ATR (kéo giãn) | 1458/1458 | 49.7% | 0.584 | +0.097% | 0.303 |
| `h4_pha_ct` Giá H4 vượt fractal đỉnh (+1) / thủng fractal đáy (−1) gần nhất | 500/1458 | 48.6% | 0.719 | +0.303% | 0.154 |
| `d1_dai34` Nến D1 so với dải EMA34 D1 | 1191/1458 | 50.9% | 0.318 | +0.197% | 0.195 |
| `d1_e89` D1 trên/dưới EMA89 | 1458/1458 | 50.5% | 0.374 | +0.163% | 0.210 |
| `d1_e200` D1 trên/dưới EMA200 | 1458/1458 | 49.8% | 0.548 | +0.113% | 0.292 |
| `d1_rsi` RSI14 D1 | 1458/1458 | 51.9% | 0.123 | +0.149% | 0.229 |
| `d1_mau` Màu nến D1 vừa đóng | 1458/1458 | 49.4% | 0.683 | +0.100% | 0.252 |
| `d1_nhan_chim` Nến D1 nhấn chìm tăng (+1) / giảm (−1) | 275/1458 | 46.5% | 0.883 | -0.134% | 0.680 |
| `d1_vol` Nến D1 volume ≥ 1,5 × TB20 (theo màu nến) | 182/1458 | 48.4% | 0.670 | -0.366% | 0.810 |
| `d1_pha_ct` D1 vượt fractal đỉnh / thủng fractal đáy gần nhất | 486/1458 | 50.8% | 0.391 | +0.384% | 0.162 |
| `d1_song` Vị trí giá trong sóng D1 (fractal đáy → đỉnh gần nhất, −0,5…+0,5) | 1445/1458 | 51.3% | 0.219 | +0.190% | 0.163 |
| `w1_e34` Nến tuần trên/dưới EMA34 tuần | 1458/1458 | 49.5% | 0.610 | +0.071% | 0.367 |
| `w1_mau` Màu nến tuần vừa đóng | 1458/1458 | 49.7% | 0.582 | -0.024% | 0.548 |
| `da_1n` Đà giá 24h qua (%) | 1458/1458 | 49.1% | 0.751 | -0.088% | 0.723 |
| `da_3n` Đà giá 72h qua (%) | 1458/1458 | 49.3% | 0.668 | +0.072% | 0.345 |
| `fng` Fear & Greed (−50 → ±1) | 1406/1458 | 49.8% | 0.549 | +0.044% | 0.417 |

Mô hình học đầu quý 2024-10-01 trên 1615 mẫu (hệ số trên đặc trưng đã chuẩn hoá; dương = đẩy về TĂNG):

| Đặc trưng | Hệ số |
|---|---|
| `d1_nhan_chim` Nến D1 nhấn chìm tăng (+1) / giảm (−1) | -0.003 |
| `h4_e200` Giá H4 trên/dưới EMA200 | +0.003 |
| `h4_dai34` Giá H4 so với dải EMA34 (trên +1 / trong 0 / dưới −1) | -0.003 |
| `w1_mau` Màu nến tuần vừa đóng | -0.002 |
| `d1_song` Vị trí giá trong sóng D1 (fractal đáy → đỉnh gần nhất, −0,5…+0,5) | +0.002 |
| `d1_rsi` RSI14 D1 | +0.002 |
| `fng` Fear & Greed (−50 → ±1) | +0.002 |
| `h4_e610` Giá H4 trên/dưới EMA610 | +0.002 |
| `d1_vol` Nến D1 volume ≥ 1,5 × TB20 (theo màu nến) | -0.002 |
| `h4_xep` EMA34/89/200 H4 xếp tăng (+1) / giảm (−1) | +0.002 |
| `d1_dai34` Nến D1 so với dải EMA34 D1 | +0.002 |
| `da_3n` Đà giá 72h qua (%) | +0.002 |
| `da_1n` Đà giá 24h qua (%) | -0.002 |
| `d1_pha_ct` D1 vượt fractal đỉnh / thủng fractal đáy gần nhất | +0.001 |
| `d1_e89` D1 trên/dưới EMA89 | +0.001 |
| `w1_e34` Nến tuần trên/dưới EMA34 tuần | -0.001 |
| `h4_pha_ct` Giá H4 vượt fractal đỉnh (+1) / thủng fractal đáy (−1) gần nhất | -0.001 |
| `h4_e89` Giá H4 trên/dưới EMA89 | +0.000 |
| `d1_e200` D1 trên/dưới EMA200 | -0.000 |
| `h4_keo` Khoảng cách giá − EMA34 H4 theo ATR (kéo giãn) | +0.000 |
| `d1_mau` Màu nến D1 vừa đóng | -0.000 |
| `h4_rsi` RSI14 H4 (−50 → ±1) | +0.000 |
| (hệ số chặn) | +0.125 |

## 2. Tập kiểm 2025-01-01 → 2026-10-31 (khoá trước khi chạy; λ = 10000 chọn ở mục 1)

| Cách đoán | n | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| **Mô hình** | 669 | 51.3% | 0.303 | -0.123% | 0.727 |
| Luôn TĂNG | 669 | 51.3% | 0.303 | -0.123% | 0.727 |
| Luôn GIẢM | 669 | 48.7% | 0.697 | -0.077% | 0.646 |
| Theo đà 72h | 669 | 45.7% | 0.979 | -0.072% | 0.664 |

Theo nửa năm:

| Cách đoán | n | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| Mô hình 2025-01…2025-06 | 181 | 55.2% | 0.124 | +0.169% | 0.333 |
|   Luôn TĂNG 2025-01…2025-06 | 181 | 55.2% | 0.124 | +0.169% | 0.333 |
| Mô hình 2025-07…2025-12 | 184 | 48.4% | 0.636 | -0.352% | 0.846 |
|   Luôn TĂNG 2025-07…2025-12 | 184 | 48.4% | 0.636 | -0.352% | 0.846 |
| Mô hình 2026-01…2026-06 | 181 | 48.6% | 0.615 | -0.654% | 0.941 |
|   Luôn TĂNG 2026-01…2026-06 | 181 | 48.6% | 0.615 | -0.654% | 0.941 |
| Mô hình 2026-07…2026-10 | 123 | 53.7% | 0.265 | +0.570% | 0.115 |
|   Luôn TĂNG 2026-07…2026-10 | 123 | 53.7% | 0.265 | +0.570% | 0.115 |

### Trên các ngày người đó live (165 ngày, 2026-01-06 → 2026-10-30; buổi gần 11:00 VN nhất, chấm từ 11:00 VN)

| Cách đoán | n | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| Người đó (hướng H4 cuối buổi) | 165 | 51.5% | 0.361 | +0.200% | 0.305 |
| Mô hình | 165 | 47.9% | 0.675 | -0.309% | 0.740 |
| Luôn TĂNG | 165 | 47.9% | 0.675 | -0.309% | 0.740 |
| Luôn GIẢM | 165 | 52.1% | 0.325 | +0.109% | 0.410 |
| Theo đà 72h | 165 | 44.8% | 0.905 | -0.039% | 0.536 |

Từng công cụ đứng riêng trên tập kiểm:

| Công cụ (đi theo dấu; 0 = không vào) | Số ngày có tín hiệu | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| `h4_dai34` Giá H4 so với dải EMA34 (trên +1 / trong 0 / dưới −1) | 509/669 | 45.8% | 0.953 | +0.050% | 0.406 |
| `h4_e89` Giá H4 trên/dưới EMA89 | 669/669 | 49.0% | 0.662 | +0.099% | 0.301 |
| `h4_e200` Giá H4 trên/dưới EMA200 | 669/669 | 48.1% | 0.787 | +0.167% | 0.193 |
| `h4_e610` Giá H4 trên/dưới EMA610 | 669/669 | 48.6% | 0.720 | +0.023% | 0.453 |
| `h4_xep` EMA34/89/200 H4 xếp tăng (+1) / giảm (−1) | 503/669 | 45.9% | 0.928 | -0.057% | 0.594 |
| `h4_rsi` RSI14 H4 (−50 → ±1) | 669/669 | 45.0% | 0.987 | +0.002% | 0.495 |
| `h4_keo` Khoảng cách giá − EMA34 H4 theo ATR (kéo giãn) | 669/669 | 47.1% | 0.900 | +0.077% | 0.336 |
| `h4_pha_ct` Giá H4 vượt fractal đỉnh (+1) / thủng fractal đáy (−1) gần nhất | 211/669 | 46.0% | 0.875 | +0.017% | 0.477 |
| `d1_dai34` Nến D1 so với dải EMA34 D1 | 505/669 | 46.7% | 0.888 | +0.061% | 0.392 |
| `d1_e89` D1 trên/dưới EMA89 | 669/669 | 47.4% | 0.859 | -0.041% | 0.585 |
| `d1_e200` D1 trên/dưới EMA200 | 669/669 | 48.6% | 0.720 | -0.101% | 0.691 |
| `d1_rsi` RSI14 D1 | 669/669 | 49.0% | 0.662 | +0.137% | 0.239 |
| `d1_mau` Màu nến D1 vừa đóng | 669/669 | 43.6% | 0.999 | -0.191% | 0.906 |
| `d1_nhan_chim` Nến D1 nhấn chìm tăng (+1) / giảm (−1) | 123/669 | 52.0% | 0.323 | +0.342% | 0.138 |
| `d1_vol` Nến D1 volume ≥ 1,5 × TB20 (theo màu nến) | 98/669 | 43.9% | 0.882 | +0.227% | 0.325 |
| `d1_pha_ct` D1 vượt fractal đỉnh / thủng fractal đáy gần nhất | 220/669 | 46.8% | 0.786 | +0.025% | 0.472 |
| `d1_song` Vị trí giá trong sóng D1 (fractal đáy → đỉnh gần nhất, −0,5…+0,5) | 666/669 | 50.3% | 0.447 | +0.151% | 0.205 |
| `w1_e34` Nến tuần trên/dưới EMA34 tuần | 669/669 | 49.6% | 0.560 | -0.018% | 0.536 |
| `w1_mau` Màu nến tuần vừa đóng | 669/669 | 49.6% | 0.562 | -0.116% | 0.721 |
| `da_1n` Đà giá 24h qua (%) | 669/669 | 46.3% | 0.971 | -0.078% | 0.698 |
| `da_3n` Đà giá 72h qua (%) | 669/669 | 45.7% | 0.979 | -0.072% | 0.664 |
| `fng` Fear & Greed (−50 → ±1) | 653/669 | 48.5% | 0.726 | +0.014% | 0.472 |

Mô hình học đầu quý 2026-10-01 trên 2345 mẫu (hệ số trên đặc trưng đã chuẩn hoá; dương = đẩy về TĂNG):

| Đặc trưng | Hệ số |
|---|---|
| `d1_mau` Màu nến D1 vừa đóng | -0.004 |
| `h4_dai34` Giá H4 so với dải EMA34 (trên +1 / trong 0 / dưới −1) | -0.004 |
| `da_1n` Đà giá 24h qua (%) | -0.003 |
| `d1_vol` Nến D1 volume ≥ 1,5 × TB20 (theo màu nến) | -0.003 |
| `h4_e200` Giá H4 trên/dưới EMA200 | +0.002 |
| `d1_nhan_chim` Nến D1 nhấn chìm tăng (+1) / giảm (−1) | -0.002 |
| `d1_song` Vị trí giá trong sóng D1 (fractal đáy → đỉnh gần nhất, −0,5…+0,5) | +0.002 |
| `w1_mau` Màu nến tuần vừa đóng | -0.002 |
| `h4_e610` Giá H4 trên/dưới EMA610 | +0.002 |
| `h4_pha_ct` Giá H4 vượt fractal đỉnh (+1) / thủng fractal đáy (−1) gần nhất | -0.002 |
| `fng` Fear & Greed (−50 → ±1) | +0.001 |
| `h4_rsi` RSI14 H4 (−50 → ±1) | -0.001 |
| `da_3n` Đà giá 72h qua (%) | +0.001 |
| `d1_rsi` RSI14 D1 | +0.001 |
| `h4_keo` Khoảng cách giá − EMA34 H4 theo ATR (kéo giãn) | -0.001 |
| `h4_e89` Giá H4 trên/dưới EMA89 | +0.001 |
| `d1_dai34` Nến D1 so với dải EMA34 D1 | +0.000 |
| `d1_e200` D1 trên/dưới EMA200 | -0.000 |
| `w1_e34` Nến tuần trên/dưới EMA34 tuần | -0.000 |
| `h4_xep` EMA34/89/200 H4 xếp tăng (+1) / giảm (−1) | +0.000 |
| `d1_pha_ct` D1 vượt fractal đỉnh / thủng fractal đáy gần nhất | +0.000 |
| `d1_e89` D1 trên/dưới EMA89 | -0.000 |
| (hệ số chặn) | +0.117 |

## 3. Live mới từ 2026-11-01 (21 ngày đã có đích — quá ít để kết luận, chỉ để theo dõi)

| Cách đoán | n | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| Mô hình | 21 | 9.5% | 1.000 | -3.569% | 0.999 |
| Luôn TĂNG | 21 | 9.5% | 1.000 | -3.569% | 0.999 |
| Luôn GIẢM | 21 | 90.5% | 0.000 | +3.369% | 0.002 |
| Theo đà 72h | 21 | 90.5% | 0.000 | +3.054% | 0.008 |

## Kết luận (luật chốt trước — mô hình trên tập kiểm)

Mô hình đúng hướng 51.3% / 669 ngày (p = 0.303), lãi TB -0.123%/lệnh (p = 0.727) → **Không có lợi thế**.
