# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Dự án

Bot nhận định BTC học **công cụ / tham số / tầm nhìn** của một người phân tích (kênh YouTube FAM Trading, 180 buổi
livestream 06/01 → 30/10/2026) nhưng **chấm bằng thị trường**: từ 24/11/2026 thước đo chính là **đúng hướng sau 72h**
(+ lãi/lỗ sau phí, so với mốc luôn TĂNG / luôn GIẢM / giữ view / view người đó). Người đó cũng sai — không phải đáp án;
độ giống họ chỉ còn là phụ. Yêu cầu user đã chốt: `DESIGN.md`.

**Base để phát triển: bot v5** (`bot_v5/`, lệnh `/nhan-dinh`). v1, v2, v3 (bộ thi `thi/`), v4 đã gỡ khỏi repo ngày
02/11/2026 — đừng dựng lại; cần tra thì `git show c19482b:<đường dẫn>`. Của v3 chỉ còn `thi/du_lieu/btc_*_bo_sung.csv`
(nến bổ sung `cong_cu/dieu_kien.py` đọc) và `thi/dap_an_v2/nhan/` (nhãn T7–T10 mà `hoc_v5/kiem_nhan.py` so) — không xoá.
`AGENTS.md` (cho Codex / agent khác) chỉ trỏ về file này + nhắc các điều cấm.

## Môi trường Windows

- Chỉ có `python` 3.11 (không có `python3`). Console cp1258 → in tiếng Việt crash `UnicodeEncodeError`.
  **Luôn chạy `python -X utf8 <script>`**. Docs/docstring ghi `python3` thì đổi thành vậy.
- `allowed-tools` của `/nhan-dinh` chỉ whitelist `python3 bot_v5/...` → trên máy này sẽ hỏi quyền.
- Chỉ stdlib, không có dependency manifest; script tự `sys.path.insert(0, GOC / "cong_cu")`. Chạy từ thư mục gốc repo.

## Lệnh

Không có test framework: mỗi phần có script tự kiểm in PASS/FAIL, exit 1 khi FAIL; chạy một test = chạy đúng script đó.
Đều offline (dùng cache có sẵn):

```
python -X utf8 bot_v5/kiem_tra_so_tay_den.py     # sổ tay lọc theo T không còn ngày ≥ T
python -X utf8 bot_v5/kiem_tra_ngu_canh.py       # xoá / đầu độc dữ liệu sau T → hồ sơ giống hệt
python -X utf8 hoc_v5/kiem_nhan.py               # 180 file nhãn, trích dẫn phải nguyên văn trong transcripts/
python -X utf8 hoc_v5/trendline/kiem_tra.py
python -X utf8 bot_v5/cham_thi_truong.py --kiem   # bộ chấm theo thị trường tự kiểm
```

```
python -X utf8 bot_v5/chuan_bi.py live BTC ETH                    # MỘT lệnh cho /nhan-dinh: sổ tay lọc + Polymarket +
                                                                  # hồ sơ từng mã (+ bản _gon) + vàng + chụp web; hoặc "<T>"
python -X utf8 bot_v5/so_tay_den.py "2026-09-21 11:00"            # → bot_v5/_so_tay_T/20260921_1100/
python -X utf8 bot_v5/ngu_canh.py BTC 4H "2026-08-14 11:00"       # --json · --so-nen N · --utc · --offline · --gon
python -X utf8 bot_v5/cham_thi_truong.py                          # chấm mọi bot_v5/doi_chieu/*.md: hướng sau 72h vs
                                                                  # luôn TĂNG / luôn GIẢM / giữ view, lệnh theo plan,
                                                                  # mốc sai nào đã bị đóng qua · --ma · --tu · --csv
```

## Kiến trúc

**Luồng dữ liệu** (tầng trước là input chỉ đọc của tầng sau): `transcripts/` → phiếu + mốc giá (`phieu/`, `moc/`) →
nhãn v5 rút mù (`hoc_v5/nhan/`) → phân tích hành vi (`hoc_v5/giu_lat/`, `hoc_v5/trendline/`) → sổ tay
(`so_tay/SO_TAY_TINH_HOA.md`, `bot_v5/so_tay/`) → bot v5.

**v5 — Claude nhập vai, code chỉ chuẩn bị dữ liệu.** Lập luận nằm trong `bot_v5/NHAP_VAI.md` (quy trình từ trên xuống,
định nghĩa TĂNG/GIẢM/PHÂN VÂN, giữ view) + `bot_v5/MAU_TRA_LOI.md` (khuôn 11 mục + file đối chiếu). `/nhan-dinh`: đọc 2
file luật → MÃ/KHUNG/T → `so_tay_den.py` → đọc 4 file sổ tay đã lọc → `ngu_canh.py` → phân tích → lưu
`bot_v5/doi_chieu/<ngày T>_<MÃ>.md` (user tự điền "Kết quả thật"). Mọi sửa ghi vào `bot_v5/NHAT_KY_SUA.md`.
- `nen.py`: nến crypto Binance USDT-M perp (`<MÃ>USDT`, như chart người đó) → Binance spot → OKX; tài sản truyền thống
  lấy perp OKX (user chốt 05/12: ưu tiên dữ liệu sàn): VANG = `XAU-USDT-SWAP` (từ 04/2025), DAU = `CL-USDT-SWAP` (từ
  03/2026), NASDAQ = `US100-USDT-SWAP` (từ 09/2026) — lịch sử ngắn nên khung lớn thiếu EMA dài; Yahoo chỉ còn DXY và
  CME = BTC=F (gap CME) + proxy BTC.D / USDT.D từ CoinMarketCap (`lay_dom`, lưu cache dạng nến để phép thử đầu độc phủ luôn); cache `bot_v5/cache/`
  giờ UTC; cửa sổ cố định theo T nên kết quả chỉ phụ thuộc T. Yahoo / CMC trả giá nến cũ khác nhau giữa các lần tải →
  nến đã đóng hơn 1 ngày ở lần tải trước không bị ghi đè (`_nhap_moi`). Ghi cache bằng file tạm riêng từng tiến trình
  (chạy nhiều mã song song được).
- `ngu_canh.py`: EMA34/89/200/610, RSI, fractal, Fibo, trendline, râu chưa test, lịch tin + FOMC + Polymarket
  (`du_lieu/tin_tuc/*.csv`), F&G, tóm tắt BTC; mục 7 (chỉ crypto): gap CME chưa lấp + BTC.D / USDT.D proxy. Chỉ báo / L01
  tính trên nến đã đóng của từng khung; khung lớn hơn khung hỏi có thêm dòng "So với giá hiện tại" (định vị, không tính
  là phá). Hỏi trong 120 giây sau khi nến đóng → báo lỗi kèm giờ chạy lại (không lặng lẽ dùng nến trước). Hồ sơ tự cảnh
  báo khi Polymarket cũ hơn T quá 24 giờ / lịch tin sắp hết.
- `du_lieu/tin_tuc/`: lịch + kết quả FOMC theo năm (`lich_kinh_te_<năm>.csv`, `fomc_ket_qua_<năm>.csv` — thêm năm mới chỉ
  cần thêm file; 2027 đã có, thiếu JOLTS), Polymarket (`_noi_polymarket.py` nối điểm mới, chỉ thêm dòng, chạy trước khi
  hỏi live; `--them <kỳ> <slug>` khởi tạo kỳ mới). Sau mỗi kỳ FOMC phải thêm tay kết quả + thông cáo: xem `NGUON.md`.
- `so_tay_den.py`: bỏ mọi dòng sổ tay có mốc ngày ≥ ngày của T để chặn lộ view thật của người đó (mốc không ghi năm lấy
  năm theo buổi live mới nhất trong `transcripts/danh_sach.tsv`; ghi chú mới viết ngày 2 chữ số `MM-DD` / `DD/MM` hoặc
  `YYYY-MM-DD`); kèm bản gọn `gon/`
  (bỏ ví dụ / trích dẫn, ~50% dung lượng) mà `/nhan-dinh` đọc mặc định.
- `chup_ngoai.py`: dữ liệu không có API (Coinglass heatmap / thanh lý / ETF / số dư sàn, TradingView BTC.D / USDT.D, chart
  CME BTC1! và DXY) chụp
  bằng Chrome thật (hồ sơ riêng `%LOCALAPPDATA%/trade-dai-han/chrome`, cổng 9333, `cong_cu/chup_web.mjs`) → ảnh + chữ ở
  `bot_v5/_web/`. Chỉ cho hỏi live (lúc chụp − T ≤ 4h). **Nguồn nào chặn gọi API / curl thì vào bằng Chrome này** (user
  chốt 05/12): chụp giao diện rồi đọc ảnh + chữ, hoặc lưu HTML bằng `node cong_cu/lay_html.mjs <url> <file>` (đã dùng cho
  lịch BLS 2027).

**Đo với thị trường** (thước chính từ 24/11/2026): hướng đúng sau 72h. Nhãn hướng H4 cuối buổi của người đó
(`hoc_v5/nhan/`, 180 buổi) là một mốc so sánh / nguồn đặc trưng, không phải đáp án. Thử học trọng số theo nhãn người đó
(24/11): `hoc_v5/hoi_quy/` — không hơn giữ view. 22 công cụ của người đó vs giá thật 72h, nến Binance perp 2019→nay,
logistic walk-forward (24/11): `hoc_v5/thi_truong/` (`--tai` để nối nến) — không có lợi thế. Lệnh theo view người đó, giữ tới TP / nến
đóng qua mốc sai, không SL (24/11): `hoc_v5/lenh/` — +15,4% / 38 lệnh, chưa có ý nghĩa thống kê. Lấy người đó làm
tham khảo + tự chỉnh trọng số, học T1–T6 / kiểm T7–T10 (24/11): `hoc_v5/dieu_chinh/` — không cải thiện; plan người đó
+28% ở T1–T6 nhưng −4,5% / 20 lệnh ở T7–T10. Màu nến D1 lúc 07:00 VN từ nhãn video + 22 công cụ nến, logistic
walk-forward (25/11): `hoc_v5/mau_d1/` — λ chọn = lớn nhất (mọi trọng số ≈ 0), kiểm 46,6% / 118 ngày, video không thêm gì. Luật ngược dải EMA34 H4 cho màu D1, kiểm độc lập 08–12/2025 (25/11):
`hoc_v5/nguoc_h4/` — 52,5% / 122 lệnh, lỗ −0,18%/lệnh, không đứng được. Lệnh máy móc theo sổ tay (phe EMA, vào Fibo
0.5, TP mở rộng 1.0, cắt khi nến đóng qua đáy/đỉnh sóng), 09/2025 → 11/2026 (25/11): `hoc_v5/lenh_may/` — H4 −4,5% / 29
lệnh, D1 −44,7% / 10 lệnh, trong khi giữ SHORT +44,7%. Nhận định của bot v5 chấm bằng `bot_v5/cham_thi_truong.py`
(05/12): 57 nhận định đã tới hạn — H4 đúng 79,2% / 53 lệnh, luôn GIẢM 82,5%; không chồng lấn 78,3% vs 82,6% (n = 23) —
chưa hơn "luôn GIẢM" trong tháng giá rơi ~40%. Lệnh theo plan của bot (vào ở vùng "Chỗ VÀO", TP đích H4, cắt khi nến
H4 đóng qua mốc sai): +35,7% / 35 lệnh, thua vào thẳng giữ 72h (+156%) — 13 / 13 lệnh không khớp là giá đi thẳng tới đích. Đo độ giống gần nhất (02/11/2026, thước cũ): `bot_v5/NHAT_KY_SUA.md`.
Kết luận thật cần buổi live MỚI (sau 30/10/2026), dự báo lưu trước khi xem đáp án.

**Thư viện chung `cong_cu/`**: `chi_bao.py`, `trendline.py`, `tin_tuc.py`, `chup_web.mjs` (bot_v5 + hoc_v5 dùng);
`dieu_kien.py` (file khoá `hoc_v5/giu_lat/dac_trung.py` dùng), `cham_dich.py` + `lay_nen.py` (thước phụ cũ, khoá). Dữ liệu
bản cũ còn được đọc, không xoá: `bot_v4/du_lieu/` (`trendline.py` mặc định, `kiem_tra_ngu_canh.py`, `dac_trung.py`),
`thi/du_lieu/btc_*_bo_sung.csv` (`dieu_kien.py`), `du_lieu/btc_{5m,1H,4H,1Dutc,1m_cache}.csv`, `phieu/`. Công cụ dựng các
tầng đầu, sổ tay / quy tắc còn dẫn làm nguồn số liệu nên giữ: `lay_transcript.py`, `chup_khung.py`, `soat_lam_sach.py`,
`ve_sinh_moc.py` + `chon_moc.py`, `gan_bang_chung.py`, `kiem_can_cu.py` + `truy_fibo.py` + `truy_nguoc.py`. Đã gỡ 05/12/2026
(7 script bản v1 không ai gọi + ảnh thử): tra bằng `git show <commit trước đó>:cong_cu/<tên>.py`.

## Bất biến

- **Không nhìn tương lai**: mọi dữ liệu cắt ở nến **đã đóng** ≤ T trước khi tính. Sửa `nen.py`, `ngu_canh.py`,
  `so_tay_den.py` → chạy lại 2 script kiểm bot_v5, phải PASS. Model biết giá tới ~06/2026 → T < 2026-07-01 phải in cảnh báo.
- **Giờ VN (UTC+7)**, `YYYY-MM-DD HH:MM`. H4 đóng 03/07/11/15/19/23h; D1 07:00; tuần 07:00 thứ Hai.
  Ghi 3 trường riêng `gio_live`, `gio_cat`, `gio_phat_hanh` (DESIGN.md "Quy ước giờ").
- **Khi chạy `/nhan-dinh`**: T quá khứ → không subagent; hỏi LIVE (giờ hiện tại − T ≤ 4h; user chốt 05/12/2026) → được
  giao agent phụ đọc web chụp và làm các mã ngoài mã đầu tiên, theo đúng mục "Agent phụ khi hỏi LIVE" của lệnh — lập luận
  mã đầu tiên luôn do phiên chính làm, phiên chính soát lại mọi kết quả. Luôn: không WebSearch/WebFetch, không đọc file cấm ở `NHAP_VAI.md` §1.4
  (`bot_v5/so_tay/` gốc, `so_tay/SO_TAY_TINH_HOA.md`, `transcripts/`, `phieu/`, `moc/`, `bang_chung/`, `hoc_v5/`, `thi/`,
  `so_tay/ghi_chu/`, `so_tay/khung/`, `nhan_dinh_bot/`, `doi_chieu/`, `bot_v5/doi_chieu/`) — đọc là thấy đáp án.
- **File khoá sha256 — không sửa** (sửa = kết quả cũ mất hiệu lực); cần đổi thì báo user, làm bản mới. Hook
  `.claude/hooks/chan_file_khoa.py` (khai trong `.claude/settings.json`) chặn Edit / Write lên các file này; lệnh shell
  thì không bị chặn nên vẫn phải tự giữ. Thêm file khoá mới → thêm vào danh sách `KHOA` của hook:
  - `hoc_v5/KHOA_NHAN.md` (bộ nhãn), `hoc_v5/giu_lat/LUAT_KHOA.md` (gồm `dac_trung.py`, `phan_tich.py`).
  - `cong_cu/cham_dich.py`, `cong_cu/dieu_kien.py`, `thi/dap_an_v2/nhan/` (từng khoá trong `thi/KHOA_CHAM.md` đã gỡ;
    kết quả `hoc_v5/giu_lat/` dựa vào chúng).
  - `cong_cu/chi_bao.py` (sha256 ghi trong 4 file `hoc_v5/{thi_truong,mau_d1,nguoc_h4,lenh_may}/KHOA_THIET_KE.md`) và
    `cong_cu/trendline.py` (sha256 ghi trong `hoc_v5/trendline/CHON.md`) — không sửa kể cả comment / docstring; mọi
    `hoc_v5/*/KHOA_THIET_KE.md`. Mã băm tính trên bản LF trong git (`git show HEAD:<file> | sha256sum`), bản trên đĩa
    Windows là CRLF nên băm khác.
- **Trung thực, không chỉnh theo kết quả**: thiết kế/luật chốt trước khi chạy; luật sổ tay phải có nguồn là lời/hành vi
  người đó. Phản biện độc lập bằng Codex: prompt `GUI_CODEX_*.md`, kết quả `CODEX_NHAN_XET.md`, `kiem_cheo/`.
- **Thu transcript** (`cong_cu/lay_transcript.py`): giữ giãn cách 60 giây/lần gọi YouTube, dừng khi bị chặn, Whisper
  luôn `--vad`; không đụng `transcripts/_cu/`, phụ đề gốc, schema `transcripts/danh_sach.tsv`.

## Cấu hình Claude Code của repo (`.claude/`)

- `commands/nhan-dinh.md`: lệnh `/nhan-dinh`. `agents/doc-web-chup.md` (sonnet, đọc web chụp → bảng số) và
  `agents/nhan-dinh-ma-phu.md` (opus, nhận định một mã ngoài mã đầu tiên) — chỉ dùng khi hỏi LIVE.
- `settings.json`: cho chạy sẵn các script chỉ đọc / chuẩn bị dữ liệu (`python -X utf8 bot_v5/…`), và hook chặn file khoá.
- `hooks/chan_file_khoa.py`: xem mục Bất biến.

## Commit

Subject ngắn, mệnh lệnh, tiếng Anh. Tách commit code với commit nhập dữ liệu hàng loạt.
