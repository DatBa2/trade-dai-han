# Luật ngược động lượng H4 — màu nến D1 BTC, mẫu độc lập 08–12/2025

Tạo lúc 2026-11-25 14:01 · `python -X utf8 hoc_v5/nguoc_h4/nguoc_h4.py` · sha256(nguoc_h4.py) = `39bd3ce50ec48251882e2c985fae9e7d0dc76b8d01368789a347462dc0b93ecc`. Quyết định 07:00 VN, đích = nến D1 Binance USDT-M perp vừa mở đóng xanh/đỏ, vào giá mở ra giá đóng, phí khứ hồi 0.1%. Thiết kế: `KHOA_THIET_KE.md`.

## 1. Mẫu kiểm độc lập (khoá trước khi chạy)

### 08–12/2025: 153 ngày 2025-08-01 → 2025-12-31

| Cách đoán | n | Đúng màu | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| **CHÍNH: ngược dải EMA34 H4** (ngày ngoài dải) | 122 | 64/122 = 52.5% | 0.325 | -0.183% | 0.857 |
|   Luôn XANH — cùng ngày có lệnh | 122 | 59/122 = 48.4% | 0.675 | -0.197% | 0.875 |
|   Luôn ĐỎ — cùng ngày có lệnh | 122 | 63/122 = 51.6% | 0.393 | -0.003% | 0.508 |
|   Theo sách (theo dải EMA34 H4) | 122 | 58/122 = 47.5% | 0.737 | -0.017% | 0.540 |
| PHỤ: ngược đa số 6 tín hiệu động lượng | 153 | 78/153 = 51.0% | 0.436 | -0.202% | 0.899 |
|   Luôn XANH — cùng ngày có lệnh | 153 | 74/153 = 48.4% | 0.686 | -0.262% | 0.951 |
|   Luôn ĐỎ — cùng ngày có lệnh | 153 | 79/153 = 51.6% | 0.373 | +0.062% | 0.347 |
| Luôn XANH — mọi ngày | 153 | 74/153 = 48.4% | 0.686 | -0.262% | 0.951 |

Hai phía của luật CHÍNH (tỉ lệ nền: 48.4% ngày xanh / 51.6% ngày đỏ trong mẫu):

- H4 trên dải → đoán ĐỎ: 49 ngày, đúng 55.1% (nền đỏ 51.6%), lãi TB -0.083%
- H4 dưới dải → đoán XANH: 73 ngày, đúng 50.7% (nền xanh 48.4%), lãi TB -0.250%

Theo tháng (luật CHÍNH · luôn XANH cùng ngày):

| Tháng | n | Luật CHÍNH đúng | Lãi TB | Luôn XANH đúng |
|---|---|---|---|---|
| 2025-08 | 27 | 15/27 = 55.6% | -0.146% | 48.1% |
| 2025-09 | 23 | 12/23 = 52.2% | -0.232% | 52.2% |
| 2025-10 | 25 | 11/25 = 44.0% | -0.305% | 56.0% |
| 2025-11 | 25 | 12/25 = 48.0% | -0.638% | 40.0% |
| 2025-12 | 22 | 14/22 = 63.6% | +0.481% | 45.5% |

## 2. Tham chiếu (trong mẫu — nơi giả thuyết nảy ra, không dùng để kết luận)

### 2026-01-07 → 2026-11-02: 300 ngày 2026-01-07 → 2026-11-02

| Cách đoán | n | Đúng màu | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| **CHÍNH: ngược dải EMA34 H4** (ngày ngoài dải) | 240 | 126/240 = 52.5% | 0.239 | -0.075% | 0.682 |
|   Luôn XANH — cùng ngày có lệnh | 240 | 114/240 = 47.5% | 0.799 | -0.115% | 0.766 |
|   Luôn ĐỎ — cùng ngày có lệnh | 240 | 126/240 = 52.5% | 0.239 | -0.085% | 0.705 |
|   Theo sách (theo dải EMA34 H4) | 240 | 114/240 = 47.5% | 0.799 | -0.125% | 0.786 |
| PHỤ: ngược đa số 6 tín hiệu động lượng | 300 | 155/300 = 51.7% | 0.302 | -0.066% | 0.688 |
|   Luôn XANH — cùng ngày có lệnh | 300 | 145/300 = 48.3% | 0.737 | -0.139% | 0.849 |
|   Luôn ĐỎ — cùng ngày có lệnh | 300 | 155/300 = 51.7% | 0.302 | -0.061% | 0.674 |
| Luôn XANH — mọi ngày | 300 | 145/300 = 48.3% | 0.737 | -0.139% | 0.849 |

Hai phía của luật CHÍNH (tỉ lệ nền: 48.3% ngày xanh / 51.7% ngày đỏ trong mẫu):

- H4 trên dải → đoán ĐỎ: 114 ngày, đúng 55.3% (nền đỏ 51.7%), lãi TB -0.058%
- H4 dưới dải → đoán XANH: 126 ngày, đúng 50.0% (nền xanh 48.3%), lãi TB -0.090%

### Live mới từ 2026-11-03 (rất ít ngày): 21 ngày 2026-11-03 → 2026-11-23

| Cách đoán | n | Đúng màu | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |
|---|---|---|---|---|---|
| **CHÍNH: ngược dải EMA34 H4** (ngày ngoài dải) | 20 | 10/20 = 50.0% | 0.588 | -0.640% | 0.842 |
|   Luôn XANH — cùng ngày có lệnh | 20 | 9/20 = 45.0% | 0.748 | -1.189% | 0.976 |
|   Luôn ĐỎ — cùng ngày có lệnh | 20 | 11/20 = 55.0% | 0.412 | +0.989% | 0.050 |
|   Theo sách (theo dải EMA34 H4) | 20 | 10/20 = 50.0% | 0.588 | +0.440% | 0.245 |
| PHỤ: ngược đa số 6 tín hiệu động lượng | 21 | 11/21 = 52.4% | 0.500 | -0.614% | 0.844 |
|   Luôn XANH — cùng ngày có lệnh | 21 | 10/21 = 47.6% | 0.668 | -1.137% | 0.976 |
|   Luôn ĐỎ — cùng ngày có lệnh | 21 | 11/21 = 52.4% | 0.500 | +0.937% | 0.052 |
| Luôn XANH — mọi ngày | 21 | 10/21 = 47.6% | 0.668 | -1.137% | 0.976 |

Hai phía của luật CHÍNH (tỉ lệ nền: 47.6% ngày xanh / 52.4% ngày đỏ trong mẫu):

- H4 trên dải → đoán ĐỎ: 1 ngày, đúng 100.0% (nền đỏ 52.4%), lãi TB +5.388%
- H4 dưới dải → đoán XANH: 19 ngày, đúng 47.4% (nền xanh 47.6%), lãi TB -0.957%

## Kết luận (luật chốt trước — luật CHÍNH trên 08–12/2025)

- Luật CHÍNH đúng 64/122 = 52.5% (p = 0.325), lãi TB -0.183%/lệnh (p = 0.857); cùng ngày: luôn XANH 48.4%, luôn ĐỎ 51.6% → **KHÔNG đứng được**.
