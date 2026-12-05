
## Mục 3 — `bot_v5/ngu_canh.py` bổ sung (giữ nhân quả)

| Việc | Sửa gì | Chỗ |
|---|---|---|
| 3a Fibo nhịp GIẢM tuần | Hàm mới `nhip_giam_tu_dinh(nen, so)`: đỉnh cao nhất (râu) trong 104 nến tuần → đáy thấp nhất (râu) SAU đỉnh đó; thoái lui 0.236 / 0.382 / 0.5 / 0.618 đo từ đáy lên (hằng `FIBO_GIAM_TUAN`). Đỉnh là nến cuối → ghi "chưa có nhịp giảm sau đỉnh". JSON `fibo_tuan_nhip_giam`; Markdown mục 3, dòng "**Tuần — nhịp GIẢM từ đỉnh cao nhất …**" ngay dưới "Tuần — nhịp lớn", ghi neo + ngày tuần (tính cho mọi khung hỏi, kể cả 1W) | `ngu_canh.py`: `nhip_giam_tu_dinh`, `tao_ho_so`, `ve_markdown` |
| 3b Trạng thái lúc T−24h | Hàm mới `trang_thai_truoc(h4, d1, t, gio=24)`: nến H4 cuối ĐÓNG ≤ T−24h → giá đóng, dải EMA34 (TRÊN/TRONG/DƯỚI + 2 mép), EMA89 / EMA200 (trên/dưới + giá), phân loại L01; nến D1 cuối đã đóng ≤ T−24h → màu + O/đóng + thân %. EMA tính trên chuỗi cắt tại nến đó. Mục "0. Thời gian" in 3 dòng: trạng thái T−24h, nến D1, "So với lúc T" (H4 đóng, dải EMA34, L01). JSON `truoc_24h`. Tách 2 helper dùng chung `_loai_L01`, `_vi_tri_dai` (phân loại L01 của `phan_tich` giữ nguyên kết quả) | `ngu_canh.py`: `trang_thai_truoc`, `_md_truoc` |
| 3c Trendline +24h / +48h | Mỗi đường (H4/D1, chính + khác) thêm `gia_sau_24h` = giá tại T + dốc/ngày, `gia_sau_48h` = + 2×dốc (đường tuyến tính theo giá, `trendline.Duong.gia`). Markdown: "đường sau 24h ≈ …, sau 48h ≈ … (theo dốc)"; dòng trendline BTC ở mục 6 (coin khác BTC) cũng có | `ngu_canh.py`: `trendline_tai.gon`, `_md_trendline`, `_md_btc` |

**Kiểm** — `python3 bot_v5/kiem_tra_ngu_canh.py` → **PASS hết** (~30 giây, offline với cache sẵn có):
- (a) cắt cụt XOÁ / ĐẦU ĐỘC sau T: 6 ca, Markdown + JSON giống hệt. Ba phần mới nằm trong `hs`, nên (a) đã phủ.
- **(a3) mới**: đầu độc mọi nến / F&G có giờ đóng > T−24h (cả khoảng T−24h → T) → khối `truoc_24h` giống hệt, 6/6 ca.
- **(d) mới**, 6 ca × 3 kiểm:
  - T−24h: đúng nến H4/D1 (đóng ≤ T−24h < nến sau); EMA34 dải / 89 / 200 tính lại độc lập bằng `chi_bao.ema` khớp; dòng có trong Markdown.
  - Nhịp giảm tuần: đúng max râu 104 tuần, min râu sau đỉnh và công thức mức Fibo.
  - Trendline: mọi đường có +24h / +48h đúng = giá tại T + dốc × 1 / × 2, đủ trong Markdown.
- (c) EMA / RSI / bot_v4 / trendline cũ: vẫn PASS.
- Ví dụ BTC 4H 2026-09-21 11:00: T−24h = H4 2026-09-20 11:00 TRÊN dải EMA34, L01 TĂNG; D1 2026-09-19 xanh. Nhịp giảm tuần 126.200 (tuần 2025-10-06) → 57.809 (tuần 2026-06-29), 0.382 = 83.935, 0.5 = 92.005.

## Làm rõ chỗ mơ hồ — `NHAP_VAI.md` §3–§9 + `MAU_TRA_LOI.md` (31/10/2026)

| Việc | Sửa gì | Nguồn |
|---|---|---|
| a. Kẹp giữa | Định nghĩa: H4 đóng TRONG dải EMA34 hoặc giữa dải EMA34 và EMA89/200 → GIỮ hướng view đang có, hành động CHỜ, đổi chỉ khi có công tắc nến đóng; kẹp ≠ PHÂN VÂN trừ khi đủ L35 (Bước 5, §4.1, MAU mục 1 + bảng) | [03-12, 01-28, 04-28], L07, L35 |
| b. "GIẢM (điều chỉnh)" | Nhãn đối xứng của "TĂNG (hồi kỹ thuật)"; đích = hỗ trợ khung lớn chưa test = vùng LONG trung hạn. Quan hệ L06: hàng D1/W1 giữ hướng khung lớn (= "nhãn vẫn là GIẢM"), hàng H4 ghi hướng H4 thật kèm chữ đánh dấu; lệnh theo H4 = lệnh phụ (§4.1, MAU) | L05, L06, L33, [ST1 B4], [ST3 C1–C2], [04-06], A0 |
| c. Mốc sai | Số = giá RÂU đỉnh/đáy cấu trúc gần nhất của chính khung đó; điều kiện "nến <khung> ĐÓNG qua"; view vừa đổi vì công tắc → lấy lại mức công tắc; W1 khi giá đã bên kia đỉnh/đáy tuần mà tuần chưa đóng → cản/hỗ trợ tuần gần nhất phía bất lợi (§5, Bước 3, Bước 5, MAU bảng mục 3) | L25, L27, L03, L24, [03-04], [03-27], [ST1 B2, B3, D4, A5] |
| d. D1 ngược W1 | Trung hạn chính theo W1; lệnh theo D1 ngược W1 = lướt, vốn nhỏ, chốt sớm (§4.1, MAU mục 1 + bảng mục 1, 4) | L05, L33, [ST3 D5] [09-21], [05-04] |
| e. Độ chắc | "cao" cần thêm: không có khung xung đột; xung đột → tối đa "vừa" (bỏ "thấp vì xung đột") | L07, A4.3, L34, [07-07], [07-31] |
| f. Mục 3 tách 3 khung | "Đích H4 (chặng gần)" · "Đích D1" · "Đích W1", mỗi khung theo hướng của chính nó + "View <khung> sai khi: nến <khung> ĐÓNG …"; luật chung 1 ghi rõ đây là 3 view chứ không phải nước đôi; phần B "Tóm tắt để chấm" + "Chấm D1"/"Chấm W1" tách riêng | (định dạng) L20, L21, L25 |
| g. Không ảnh | Dòng "Ảnh: không có — user ghi thẳng `<MÃ> <KHUNG> "<T>"`", bỏ kiểm chéo giá ảnh (khuôn A, bảng "Đầu", phần B) | NHAP_VAI §2.4 (thủ tục) |
| h. Coin khác BTC | Ngưỡng "giá" BTC → dùng % [ST3 B1–B2] (vùng ~1,3%, đích D1 ~2%, W1 ~3%, tránh ~1,9%, non TP ≈ 0,2%); số tròn theo bậc giá của coin (§5, MAU luật chung 3) | [ST3 B1–B2], A4.7 [01-06], [05-27] |
| i. View đang giữ | Bước 0 dùng dòng "Trạng thái lúc T−24h" của hồ sơ: L01 H4 lúc T−24h → view hôm trước; kẹp → hướng D1 (rồi W1); rồi xét tác động §4.2 | [ST1 B1], B0, A2, L05 |
| Rò rỉ giá | Bỏ số/diễn biến thật: MAU luật chung 2 (số tháng 10 → số giả 1.208 / 1.150 / 1.240), luật chung 3 ("vùng 82" → "vùng N"); NHAP_VAI §5 "vùng 82 = 81.900→82.550" → "đầu số N", "[09-30] thủng 75…72…69" → "thủng mốc này lại về nấc tiếp…"; §6.3 "chốt 90% ở 90–100k" → "chốt dần ~90%"; A4.7 altcoin bỏ giá. Giữ bối cảnh chu kỳ ~126k (10/2025). §0–§2: quét không thấy giá thật | yêu cầu điều phối |

**Gỡ vì là ý riêng (không dẫn được về người đó)**
- MAU bảng mục 7: "KHÔNG test khi râu ngắn khung nhỏ đã đi xa và có EMA chắn giữa" (không nguồn) → thay bằng "râu lưng chừng không tính là căn cứ" (A4.9).
- MAU bảng mục 7: "KHÔNG test khi râu nằm ngược phía chặng 2" (trái L45 / [ST3 E3]: chặng 1 thường về test râu) → thay "râu ngược chặng 2 vẫn có thể là đích chặng 1 (L45)".
- NHAP_VAI §7: "Vàng (tuỳ chọn, khi BTC ở mốc quyết định)" → họ xem vàng gần như mọi buổi (A2 bước 5); Bước 7 bỏ "(vàng nếu cần)".
- NHAP_VAI §5: "Vùng rộng hơn mức đó = chưa đủ hội tụ" → viết lại theo [ST3 A6] "khi hội tụ, vùng hẹp lại ở chỗ trùng"; sửa số sai "vùng tránh trung vị 1.400" → 1.300 (~1,9%) theo [ST3 B1].
- MAU mục 2–3: "chặng 3 / đích 2 chỉ khi thuận khung tuần" gốc là dòng ▸ A4.10 → giữ ý nhưng dẫn lại về L05/L33.

**Còn nghi là ý riêng, CHƯA gỡ (để duyệt)**
- NHAP_VAI §6.3 "lệnh trung hạn: nến D1; H4 đóng qua là cảnh báo sớm" — L25 nói swing dùng D1 nhưng [03-27] họ ra swing khi H4 thủng đáy H4; "cảnh báo sớm" là cách người viết dung hoà.
- MAU bảng mục 2 hạn "chặng H4 ~1–3 ngày; đích W1 2–4 tuần" — cận trên do người viết chọn (số đo: D1 2,5 ngày, W1 15,4 ngày).
- NHAP_VAI Bước 1 "coin khác: thiên hướng theo BTC ('98% là trade Bitcoin')" — câu trích không chứng minh luật.
- NHAP_VAI §6.3 "chưa nói lệnh → trả lời cả LONG và SHORT", MAU luật chung 5 — yêu cầu của user, không phải luật người đó (giữ).
- Mốc sai lấy giá RÂU: A4.2 ghi "tính bằng giá đóng nến / không dùng râu" — đã hiểu là ĐIỀU KIỆN đóng nến, số vẫn là râu cực trị (theo chỉ đạo + L25 + fractal râu của hồ sơ).

## Sổ tay lọc theo T — chặn đọc đáp án ở/sau T (31/10/2026)

Vấn đề: `bot_v5/so_tay/*.md` và phần C `so_tay/SO_TAY_TINH_HOA.md` ghi view thật của người đó theo ngày (bảng đợt D1/W1,
bảng pha theo tháng, trích dẫn có ngày, "Đo:" diễn biến sau lúc nói) → thử ảnh ở T trong 2026 thì bot đọc được đáp án.

| Việc | Sửa gì | Chỗ |
|---|---|---|
| Lọc | `python3 bot_v5/so_tay_den.py "<T>"` → `bot_v5/_so_tay_T/` = 3 sổ tay + `giong_noi.md`. Bỏ CẢ dòng / hàng bảng có bất kỳ mốc ≥ NGÀY của T (cùng ngày cũng bỏ) + dòng con thụt sâu hơn + bảng ngay sau dòng bị bỏ kết thúc ':' + nhãn "Ví dụ" trơ trọi. Mốc: `[MM-DD · …](link)`, `[MM-DD]`, `MM-DD`, `MM-DD/DD`, `DD/MM`, `DD/MM/YYYY`, `MM/YYYY`, `2026-MM-DD`, ô `T7` / nhãn `**Tháng 9–10**` (tháng ≥ tháng của T), link YouTube + tên ảnh `<id>_<hhmmss>.jpg` (ngày buổi theo `transcripts/danh_sach.tsv`). Không tính: phân số `10/22 = 45%`, năm dự báo (`4/2028`, `Q2/2027`). Dòng có dấu hiệu kết quả ("Đo:", "đạt", "quá mép", "không về"…) tính thêm 30 ngày. Cột "Ngày tới lần đổi" vượt T → "—". Giọng nói: mỗi câu mẫu `"…" [MM-DD]` là một mục ví dụ → bỏ từng câu, hàng hết câu thì bỏ hàng. Thêm: dòng KHÔNG ngày nhưng có mức giá chỉ xuất hiện (có ngày) từ T trở đi → bỏ (vd "(85,0–85,5k; 81–82k)" lấy từ ví dụ 10-02). Giữ tiêu đề, `<details>`, hàng tiêu đề bảng (bảng lọc hết → 1 dòng ghi chú), luật + số [đo] không ngày. Dòng đầu mỗi file: "Lọc theo T = …; bỏ N dòng có ngày ≥ T" | `bot_v5/so_tay_den.py` (mới) |
| Kiểm | `python3 bot_v5/kiem_tra_so_tay_den.py` → **PASS hết**: 4 mốc T (2026-09-21 11:00, 07-15 10:00, 03-01 10:00, 2025-12-01 10:00) quét regex độc lập không còn mốc ≥ T; đủ mọi tiêu đề (case `## A1.`…, `# A.`…) đúng thứ tự; bảng / `<details>` hợp lệ; số dòng còn lại tăng dần theo T; T 2027-01-15 không bỏ gì; ca đơn vị nhận dạng ngày / bảng / giọng nói / giá không ngày | `bot_v5/kiem_tra_so_tay_den.py` (mới) |
| Lệnh | Thứ tự mới: (1) NHAP_VAI + MAU_TRA_LOI → (2) ảnh / tham số lấy MÃ, KHUNG, T → (3) `so_tay_den.py "<T>"` rồi đọc `bot_v5/_so_tay_T/` (cấm `bot_v5/so_tay/`, `SO_TAY_TINH_HOA.md`) → (4) `ngu_canh.py` … như cũ. `allowed-tools` thêm `so_tay_den.py` (+ biến thể `rtk proxy`) | `.claude/commands/nhan-dinh.md` |
| Luật | Đầu file: sổ tay đọc từ `bot_v5/_so_tay_T/`, mọi chỗ nhắc `bot_v5/so_tay/…` / phần C `SO_TAY_TINH_HOA.md` = bản lọc; [ST1–3] trỏ `_so_tay_T/`. §1.3: chỉ đọc bản lọc, dòng đầu phải khớp T. §1.4: CẤM `bot_v5/so_tay/` + `so_tay/SO_TAY_TINH_HOA.md` (bản gốc có view thật theo ngày, kể cả sau T); `thi/SO_TAY_T1_T6.md` chỉ khi T sau 2026-06-25 (ghi view tới 25/06). §0–§1: không có trích dẫn kèm giá thật | `bot_v5/NHAP_VAI.md` đầu file, §1 |

Số dòng bị lọc ở T = 2026-09-21 11:00: ST1 bỏ 50 / 536 · ST2 bỏ 32 / 452 · ST3 bỏ 28 / 330 · giọng nói bỏ 0 dòng + 11 câu mẫu.
T = 2026-03-01: ST1 200 · ST2 193 · ST3 87 · giọng nói 3 dòng + 37 câu.

**Còn để ý**
- Bỏ cả dòng (đúng yêu cầu) nên dòng LUẬT có trích dẫn ≥ T cũng mất (vd ST2 bảng tra nhanh "Phá = nến đóng cửa qua đường" khi T < 10-19); luật cốt lõi vẫn có trong NHAP_VAI. Muốn giữ phần luật thì đổi sang cắt theo vế câu (rủi ro: câu không ngày nối sau trích dẫn có thể còn lộ diễn biến).
- Số tần suất / [đo] tổng hợp cả năm (vd "GIẢM 105/119") và tiêu đề "2026 là năm downtrend" vẫn giữ theo yêu cầu — là thông tin gộp có cả sau T.
- NHAP_VAI §8 dòng "Nguồn: `so_tay/SO_TAY_TINH_HOA.md` phần C" và MAU_TRA_LOI mục 10 vẫn ghi đường dẫn gốc (ngoài phần được sửa) — đã phủ bằng câu "= bản lọc cùng tên" ở đầu NHAP_VAI; nên đổi chữ ở lượt sau.

## Đọc lại 180 buổi — giữ / lật view, vàng (02/11/2026)

21 subagent đọc trọn 180 transcript (`transcripts/zip_clean/` + `lam_sach/`), so với mục lục sổ tay hiện có; 311 phát
hiện, 1717/1728 câu trích khớp nguyên văn (kiểm bằng tìm chuỗi). Báo cáo từng lô để ngoài repo (scratchpad phiên).

| Việc | Sửa gì | Căn cứ |
|---|---|---|
| a. B3 nói "→ LẬT" trái số đo của chính nó (GIỮ 58%) | Đổi tiêu đề + bảng tra nhanh: nến đóng qua mốc sai = điều kiện CẦN (thoát lệnh), đổi nhãn khi đủ B11 | 373 ca mốc bị phá/quét trong 21 lô: GIỮ 268 = 72%; nến H4 đóng qua GIỮ 20 / LẬT 15 |
| b. B11 mới — thang ba tầng | Mốc lệnh → chỉ thoát lệnh; mốc cấu trúc + ≥ 2 thứ gãy → đổi nhãn; mốc tuần → chỉ nến tuần | 11/21 lô ghi LAM_RO B3; râu quét GIỮ 69 / LẬT 3; D1 đóng qua GIỮ 15 / LẬT 5; tuần GIỮ 6 / LẬT 0 |
| c. B12 mới — sóng hồi ngược khung tuần | "TĂNG (hồi kỹ thuật)" chỉ khi H4 qua đỉnh H4 gần nhất + cụm EMA và D1 đáy/đỉnh cao dần, chưa chạm cản khung lớn; còn lại GIẢM | Lỗi chính bài thi v3 (14 buổi người GIẢM, bot TĂNG); `dac_trung_moi.csv`: view GIẢM + H4 trên dải EMA34/EMA89 → người đó GIẢM 11 / TĂNG 8 (EMA lật đúng 42%, giữ view 58%) |
| d. NHAP_VAI Bước 0 / Bước 5 / §4.1 / §4.2 / §9 | Công thức EMA H4 = bộ lọc hành động; đòi đổi nhãn ngược W1 → xét B12; suy view T−24h ngược W1 → xét B12; §4.2 (a) trỏ B11 | như b, c |
| e. C7 mới — vàng / dầu | Quan hệ vàng–BTC đổi theo giai đoạn (01: không liên quan · 03: ngược · 06–07: cùng chiều · 08: chỉ lường rủi ro) → chỉ HOÃN; 2 câu vàng có ngày chuyển từ NHAP_VAI (không lọc theo T) sang sổ tay (có lọc) | 14/21 lô nhắc vàng; 5 lô ghi trái luật cũ L13 |

**Kiểm** — `python -X utf8 bot_v5/kiem_tra_so_tay_den.py` → PASS hết (sau khi đổi "11/19", "12/14", "02/11/2026" sang
chữ: bộ quét độc lập đọc chúng thành ngày). Lọc thử T = 01-10 / 03-01 / 08-20 / 10-31: B11, B12, C7 + dòng tần suất còn ở
mọi T; ví dụ bị cắt đúng ngày (0 → 9 ví dụ B11).

**Đã thử mà KHÔNG đưa vào luật** (mô phỏng khung quyết định hướng H4 trên 172 buổi có hướng, học < 07-01 / kiểm ≥ 07-01):
- Khung v5 hiện tại (suy view từ L01 H4 lúc T−24h + công tắc EMA): học 71% · kiểm 57% — thua "luôn GIẢM" ở tập kiểm (70%).
- Bất đối xứng cơ học (không lật ngược pha W1): học 63% · kiểm 70% = y hệt "luôn theo pha W1".
- Suy view có quán tính (chạy từng nến H4 từ T−30 ngày, ngược W1 phải giữ N nến): N = 1–12 → kiểm 51–56%.
- Cấu trúc fractal H4 (BOS, k = 3), lọc thêm D1: 69–71%, kém giữ view (75%, khi có view thật).
- "Đã lên trên EMA34 tuần → GIẢM": học 62% (−9) · kiểm 81% (+24) → phụ thuộc giai đoạn, không dùng.
→ Không quy tắc cơ học nào vượt mốc đơn giản ổn định ở cả hai giai đoạn (khớp `hoc_v5/giu_lat/GIU_LAT.md`). B11 / B12 là
  luật định tính theo lời người đó; **chưa chấm lại v5 hàng loạt** nên chưa có số chứng minh độ giống tăng.

**Còn để ý / chưa làm**
- Phát hiện chưa đưa vào: thứ Hai (nến D1 thứ Hai xanh hay đỏ đều không dùng đổi view; T2–T3 đang hồi thì chưa short
  tới thứ Tư), gap CME (nam châm / đích hồi, hoãn short — hồ sơ chưa có; `du_lieu/cme_btc_1h.csv` có sẵn), Hyblock /
  heatmap (chỉ hoãn short, không đổi nhãn), tin đỏ khi giá kẹt dưới cản lớn (quét lên rồi đảo).
- Dữ liệu họ dùng nhiều nhất mà hồ sơ không có: USDT.D / BTC.D (gần như mọi lô) — chỉ để cảnh báo / xác nhận.

## Đo lại độ giống: bản TRƯỚC vs SAU đợt đọc lại 180 buổi — thiết kế chốt TRƯỚC khi chạy (02/11/2026)

- **Mẫu**: 77 buổi thi v3 (`thi/ho_so_v3/`) xếp theo tên, lấy chỉ số 0, 4, 8, …, 76 → 20 buổi (07-01 → 10-30).
  T = mốc cắt C của hồ sơ v3 (giờ kết thúc live). Không chọn tay.
- **Đáp án**: nhãn H4 cuối buổi của người đó theo đáp án v2 (`thi/cham.py --phieu thi/dap_an_v2/phieu`, mục 7 cột
  "Người"). Trên mẫu: GIẢM 16 · TĂNG 3 · PHÂN VÂN 1. Mốc trên cùng 20 buổi: luôn GIẢM 16 · giữ view 13 · bot v3 12.
- **Hai bản**: TRƯỚC = HEAD (`NHAP_VAI.md`, `MAU_TRA_LOI.md`, 3 sổ tay, `ngu_canh.py` chưa có gap CME / BTC.D / USDT.D) ·
  SAU = bản làm việc khi đã thêm hết (B11, B12, C7 + các mục và dữ liệu mới của đợt này). Gói đầu vào dựng sẵn cho từng
  buổi: sổ tay lọc theo T + hồ sơ BTC 4H, BTC 1H (`--so-nen 12`), VANG 4H (`--so-nen 8`) tại T, chạy `--offline`.
- **Chạy**: mỗi buổi × mỗi bản = 1 subagent mới (cùng model với phiên chính) nhập vai theo `/nhan-dinh`, chỉ đọc gói của
  mình; tên gói che bằng A/B gán ngẫu nhiên từng buổi nên agent không biết bản nào mới.
- **Chỉ số chính**: số buổi trùng nhãn H4 (3 nhãn) trên 20 buổi, TRƯỚC vs SAU. Báo thêm: cặp lệch (SAU đúng–TRƯỚC sai /
  ngược lại), tách 5 buổi thuộc 14 ca lỗi v3 (07-28, 08-18, 08-25, 10-05, 10-20) với 15 buổi còn lại.
- **Giới hạn biết trước**: (1) B12 rút từ chính 14 ca lỗi v3 và sổ tay v5 rút từ cả 180 buổi → mọi số trên T7–T10 là
  TRONG MẪU, chỉ dùng để so trước/sau, không phải độ chính xác ngoài mẫu; (2) n = 20 → chênh 1–3 buổi chưa phân biệt được
  với nhiễu; (3) mỗi lần nhập vai có tính ngẫu nhiên, chỉ chạy 1 lần mỗi ô.

## Hoàn thiện phần còn lại của đợt đọc lại: dữ liệu ngoài chart + 4 nhóm luật (02/11/2026)

| Việc | Sửa gì | Căn cứ |
|---|---|---|
| a. Hồ sơ mục 7 — gap CME | `nen.py` thêm mã CME (Yahoo BTC=F 1h); `ngu_canh.gap_cme()`: gap = giá đóng trước kỳ nghỉ > 3 giờ vs giá mở sau, gốc ≥ 0,5%, lấp dần theo râu, lấp hết khi râu đi hết vùng; liệt kê ≤ 4 gap chưa lấp mỗi phía (±30%), gap vừa lấp 7 ngày, chênh CME − spot ở giờ đóng H4 | Khớp gap người đó nêu: 01-14 còn gap 88,1–88,8k (họ nói "gap 88"), 03-18 còn gap 80k + 92k ("gap 80 và 93"), 09-17 còn gap 92k ("gap 90 đến 92") |
| b. Hồ sơ mục 7 — BTC.D / USDT.D | `nen.lay_dom()`: proxy CMC theo ngày (như `thi/tao_ho_so.py`), biết sau ảnh chụp + 1 giờ; lưu cache dạng nến để phép thử đầu độc phủ luôn; hồ sơ in giá trị, đổi 1/7/30 ngày, vị trí so EMA34/89 ngày, cao/thấp 30 ngày | Mức % lệch chart TradingView người đó xem → luật chỉ dùng hướng |
| c. `kiem_tra_ngu_canh.py` (e) | BTC.D / USDT.D = dòng cache cuối biết ≤ T; mỗi gap tính lại từ CSV thô; tại 09-17 gap 92k còn phía trên | Đột biến cố ý cho CMC / CME nhìn quá T → (a) bắt được cả hai |
| d. ST1 C8 gap CME, C9 USDT.D / BTC.D, C10 phe đông | Cả ba chỉ HOÃN / làm đích, không đổi nhãn H4 một mình; C10 dặn thiếu dữ liệu thì không suy TĂNG từ "không short"; luật theo giai đoạn của gap gắn ngày ([05-11], [08-25]) để bộ lọc T ẩn đúng lúc | 10 / 17 / 19 trong 21 lô; 50 câu trích mới đều khớp nguyên văn đúng 1 buổi |
| e. ST1 A2 nến D1 thứ Hai | Xanh hay đỏ không tự đổi view, chỉ phòng thủ / hoãn short đầu tuần; ngoại lệ: nến thứ Hai thân lớn bị từ chối ở cản + Fibo | 8 trong 21 lô |
| f. ST1 C2 tin đỏ dưới cản lớn | Quét lên qua cản rồi đảo xuống trong 1–2 nến H4, kể cả tin "tốt"; dòng luật gắn [10-01] (lần đầu nói rõ) | 2 tin đỏ liền nhau (PCE, NFP) cùng một kiểu |
| g. NHAP_VAI §1.5, Bước 0, §7; MAU_TRA_LOI mục 9; README | Hồ sơ có gap CME + proxy USDT.D / BTC.D; trỏ tới C8–C10, A2 | |

**Kiểm** — `kiem_tra_so_tay_den.py` PASS hết; lọc thử T = 04-30 / 09-01 / 10-03: luật "từ 05-11", "từ 08-25" và luật
tin đỏ ẩn trước ngày của chúng, ví dụ cắt đúng ngày. `kiem_tra_ngu_canh.py` PASS hết (gồm (e)).

## Đo lại độ giống: kết quả (02/11/2026, theo thiết kế đã chốt ở trên)

40 lần nhập vai (20 buổi × 2 bản, Opus, gói che A/B), ~290 nghìn token mỗi lần. Nhãn H4 (đáp án v2):

| # | Buổi | Người | v3 | TRƯỚC | SAU | 14 ca lỗi v3 |
|---|---|---|---|---|---|---|
| 01 | 2026-07-01 | GIẢM | GIẢM | GIẢM | GIẢM |  |
| 02 | 2026-07-07 | GIẢM | GIẢM | TĂNG | GIẢM |  |
| 03 | 2026-07-14 | GIẢM | GIẢM | GIẢM | GIẢM |  |
| 04 | 2026-07-22 | TĂNG | TĂNG | TĂNG | TĂNG |  |
| 05 | 2026-07-28 | GIẢM | TĂNG | GIẢM | GIẢM | x |
| 06 | 2026-07-31 | GIẢM | PHÂN VÂN | GIẢM | GIẢM |  |
| 07 | 2026-08-06 | TĂNG | GIẢM | TĂNG | GIẢM |  |
| 08 | 2026-08-12 | GIẢM | PHÂN VÂN | GIẢM | GIẢM |  |
| 09 | 2026-08-18 | GIẢM | TĂNG | TĂNG | GIẢM | x |
| 10 | 2026-08-25 | GIẢM | TĂNG | TĂNG | TĂNG | x |
| 11 | 2026-09-03 | GIẢM | GIẢM | TĂNG | GIẢM |  |
| 12 | 2026-09-14 | GIẢM | GIẢM | TĂNG | GIẢM |  |
| 13 | 2026-09-17 | GIẢM | GIẢM | GIẢM | GIẢM |  |
| 14 | 2026-09-23 | TĂNG | TĂNG | TĂNG | TĂNG |  |
| 15 | 2026-09-29 | GIẢM | GIẢM | GIẢM | TĂNG |  |
| 16 | 2026-10-05 | GIẢM | TĂNG | TĂNG | TĂNG | x |
| 17 | 2026-10-14 | PHÂN VÂN | PHÂN VÂN | TĂNG | TĂNG |  |
| 18 | 2026-10-20 | GIẢM | TĂNG | TĂNG | TĂNG | x |
| 19 | 2026-10-27 | GIẢM | GIẢM | GIẢM | GIẢM |  |
| 20 | 2026-10-30 | GIẢM | GIẢM | GIẢM | GIẢM |  |

- **TRƯỚC 12/20 = 60% · SAU 14/20 = 70%**. Mốc trên cùng 20 buổi: luôn GIẢM 16, giữ view 13, bot v3 12.
- Cặp lệch: SAU đúng–TRƯỚC sai 4 (02, 09, 11, 12), TRƯỚC đúng–SAU sai 2 (07, 15) → McNemar chính xác p ≈ 0,69:
  **chưa phân biệt được với nhiễu**. 5 buổi thuộc 14 ca lỗi v3: 1 → 2; 15 buổi còn lại: 11 → 12.
- Cả hai bản vẫn **thua "luôn GIẢM"** (16/20). Hướng sai còn lại gần như một chiều: nói TĂNG khi người đó GIẢM (10, 15, 16, 18).
- **Vì sao B12 không cứu 16, 18, 15**: từ cuối tháng 9 giá đóng tuần trên EMA34 + EMA89 tuần, đỉnh tuần bị vượt → bot đọc
  W1 = TĂNG, nên "hồi ngược khung tuần" không áp dụng; người đó vẫn coi là nhịp hồi trong năm downtrend (A1). Ca 10:
  bot cho là đủ điều kiện B12 (2)(3) và cản lớn chưa chạm → "TĂNG (hồi kỹ thuật)", người đó vẫn GIẢM.
- **Không sửa luật theo kết quả này** (đây là tập đo, sửa theo nó = chỉnh theo đáp án). Ứng viên cho vòng sau, phải chốt
  trước rồi đo trên buổi live MỚI (sau 30/10): W1 không đổi sang TĂNG chỉ vì giá trên EMA tuần khi pha chu kỳ [ST1 A1]
  còn là downtrend — trùng phép thử "đã lên trên EMA34 tuần → GIẢM" ở mục trên (học 62% / kiểm 81%, phụ thuộc giai đoạn).

## v5 thành base, gỡ v3 (02/11/2026)

`thi/` (bộ thi v3: sổ tay T1–T6, hồ sơ, bài làm, bộ chấm, snapshot) gỡ khỏi repo — tra lại bằng `git show c19482b:thi/…`.
Giữ `thi/du_lieu/btc_*_bo_sung.csv` (`cong_cu/dieu_kien.py` → `hoc_v5/giu_lat/`) và `thi/dap_an_v2/nhan/` (`hoc_v5/kiem_nhan.py`).
NHAP_VAI: bỏ ngoại lệ "được đọc `thi/SO_TAY_T1_T6.md` khi T sau 06-25" (file không còn); `thi/` vẫn cấm đọc (còn nhãn đáp án).

## Buổi live mới đầu tiên ngoài mẫu: 02/11/2026 (bot trả lời TRƯỚC khi đọc transcript)

- Bot chạy `/nhan-dinh BTC 4H "2026-11-02 11:00"` lúc 14:16, file `bot_v5/doi_chieu/2026-11-02_BTC.md`. Sau đó mới tải
  transcript ([MEKVe_u8BA8](https://www.youtube.com/watch?v=MEKVe_u8BA8), live 10:08 → 11:10) bằng `cong_cu/lay_transcript.py --moi-nhat 1`
  (cài `yt-dlp` 2026.10.26 theo yêu cầu user). Bảng so sánh chi tiết nằm trong file đối chiếu.
- **Khớp**:
  - H4 / D1 / W1 cùng GIẢM;
  - chặng 1 hồi lên 79–80k rồi mới short, chờ nến H1 (bot đặt 79,6–80,2k, cao hơn ~500 giá);
  - hôm nay không short sớm;
  - BTC.D lên thì bỏ altcoin; F&G bỏ qua; vàng giảm.
- **Lệch**:
  1. Sau chặng 1, người đó đặt **vùng quyết định 78–77k** (giữ thì có cơ sở tăng, đóng dưới 77,5k thì về 75 / 74k). Bot đi thẳng
     xuống 76,3–76,9k, thiếu mốc này.
  2. **USDT.D**: bot đọc mức đổi 30 ngày (+0,46 → cảnh báo); người đó đọc mấy ngày gần nhất (đang nhích xuống → nhịp hồi).
  3. Bot không có Hyblock (500k short → lên quét 79k), dòng tiền ETF, dòng rút Binance, lịch bầu cử giữa kỳ Mỹ.
- **Sửa** (ví dụ gắn [11-02] nên bộ lọc T ẩn với T ≤ 02/11 — đã thử T = 02/11 11:00 → 0 dòng, 03/11 → hiện):
  - ST1 C9 + NHAP_VAI §7: hướng USDT.D theo mấy ngày gần nhất, không theo đổi 30 ngày.
  - ST3 E1: sau chặng 1 là vùng QUYẾT ĐỊNH, phải ghi mức nến cần đóng ở đó.
  - Thêm ví dụ 11-02 vào ST1 A2 (nến tuần "giữ nhịp chứ không phải đang tăng"), C6 (bầu cử = nhiễu, giảm volume),
    C10 (500k short → lên quét).
  - `kiem_tra_so_tay_den.py` PASS hết.
- **Chưa làm**: nhãn `hoc_v5/nhan/` cho buổi này; lịch tin `du_lieu/tin_tuc/` chưa có sự kiện chính trị.
- Một buổi chưa nói được gì về độ chính xác.
- Từ nay buổi 02/11 đã dùng để sửa luật, không còn là buổi kiểm sạch; buổi kiểm sạch tiếp theo bắt đầu từ 03/11.
- **Xem thêm ảnh** (02/11, sau khi user hỏi):
  - Chụp 15 khung bằng `cong_cu/chup_khung.py`. Script đã sửa để chạy trên Windows: khoá file bằng `msvcrt` khi không có
    `fcntl`; dùng `ffmpeg` của gói pip `imageio-ffmpeg` (cài theo yêu cầu user).
  - Hình vẽ cho thấy kế hoạch **hai hộp + hai nhánh**: hộp tím 79,4–80k để quan sát short, hộp vàng 77–78k là vùng quyết
    định. Nhánh tăng (phá kênh D1 → 81 / 86k) được vẽ kỹ ngang nhánh giảm (→ 74,2k → 67k). Lời nói nghiêng giảm.
  - **Lỗi rõ nhất của bot**: ghi "KHÔNG VÀO GIỮA 77,2–79,5k", tức đặt hộp hỗ trợ của người đó vào khoảng giữa. Hồ sơ có đủ
    căn cứ (EMA34 tuần đường giữa 77,007, Fibo 0.5 / 0.618 nhịp đang chạy 77,566 / 77,259, râu tuần test rồi đóng trên)
    nhưng bot không gom lại thành hỗ trợ.
  - Neo Fibo khác: người đó neo đỉnh nhỏ 79.820 ngay trước cú xả; hồ sơ neo pivot fractal 81.970.
  - Ghi vào ST3 E1: vùng nến tăng thẳng không có hỗ trợ ở giữa ("phải về đến tận 67") + ảnh.
  - Chưa sửa code Fibo: một buổi chưa đủ để đổi cách neo.

## Buổi live kiểm sạch: 03/11/2026 (bot trả lời 08:27–09:57, TRƯỚC buổi live 10:07)

- Bot: `doi_chieu/2026-11-03_BTC.md` (T 07:00), ETH, ZEC, VANG, XAU_OKX, XEP_HANG_20_COIN. Transcript
  [i0N3Yho0JvE](https://www.youtube.com/watch?v=i0N3Yho0JvE) tải bằng `lay_transcript.lay_phu_de` (phải đặt
  `PYTHONIOENCODING=utf-8`, không thì yt-dlp in tiêu đề cp1258 làm vỡ đọc stdout). 24 khung `so_tay/khung/i0N3Yho0JvE_*`.
- **Khớp**: BTC H4 / D1 / W1 cùng GIẢM; không short tại hỗ trợ; BTC.D lên, USDT.D đi ngang/giảm; ETH yếu hơn BTC; NEAR,
  SOL, GRAM đứng ngoài; vàng còn một nhịp về "38 mấy" (bot 3.875–3.905).
- **Lệch**:
  1. **Vùng short BTC**: người đó giữ 79,15–79,85k từ hôm qua ("tầm này gãy thì lấy được ít tiền"). Hộp = Fibo D1 nhịp
     81.970 → 76.265 (0.5 / 0.618) + EMA89 H4 + EMA34 D1 + đáy cũ đổi vai — hồ sơ có đủ. Bot đo trên nhịp H4 con
     78.866 → 76.700 → 77,9–78,05k, tức hạ vùng theo giá.
  2. **Thứ tự đường đi** (BTC và vàng): giá sát hỗ trợ → người đó cho test / quét hỗ trợ trước rồi hồi lớn; bot cho hồi nhỏ
     trước rồi về hỗ trợ. Hai mã cùng một buổi, chưa đủ để thành luật → chỉ ghi, theo dõi thêm.
  3. **Đích xa**: người đó 72k → 69–67k; bot W1 75k (vẫn đúng luật bậc thang). Vàng: người đó "đáy gần rồi", bot W1 3.700.
  4. Thiếu dữ liệu: Fibo D1 từ đỉnh đợt giảm (người đó neo 87.386 → 76.295, 0.5 = 81.840 "hồi lên 81"); cạnh dưới kênh
     giảm (đường hỗ trợ dốc xuống, ảnh `003510`); Hyblock / heatmap; tin hack Binance, rút ròng sàn / ETF.
- **Sửa** (ví dụ gắn [11-03], bộ lọc T ẩn với T ≤ 03/11):
  - NHAP_VAI §6.1 + ST3 C2: vùng vào chính đo trên nhịp D1 (hai pivot fractal D1 gần nhất), nhịp H4 con chỉ cho chỗ lướt;
    giá chưa tới thì giữ vùng qua buổi sau. Căn cứ: 11-02 + 11-03 cùng hộp 79–80k; 01-20 "giá thấp hơn vùng swing thì chỉ
    scalp"; ví dụ 10-02 (hộp 85,0–85,5k) cũng là nhịp D1.
  - ST1 C10: ví dụ 11-03 (delta −331k, heatmap 76,5k vừa bị lụm → không short tại đây).
  - ST1 C6: ví dụ 11-03 (hack → biên độ 18–20% hai chiều, nhưng không short theo tin).
- **Code** (user yêu cầu làm luôn): `ngu_canh.py` thêm hàm `nhip_sau_lon` → JSON `fibo[].nhip_sau_lon`, Markdown mục 3
  dòng "Nhịp ngược sau nhịp lớn" cho mọi khung trong `fibo`: từ cực trị cuối của nhịp lớn 90 nến tới cực trị ngược xa
  nhất sau đó. T = 03/11 07:00 D1: 87.399 → 76.265, 0.382 / 0.5 / 0.618 = 80.518 / 81.832 / 83.146 (người đó trên Binance:
  80.532 / 81.840 / 83.149). NHAP_VAI Bước 4 + §6.1 nhắc dòng này. `kiem_tra_ngu_canh.py`, `kiem_tra_so_tay_den.py` PASS.
- **Chưa làm**: trendline hỗ trợ dốc xuống / kênh giảm — phải đổi `cong_cu/trendline.py` (LOAI chỉ có kháng cự giảm và
  hỗ trợ tăng, biến thể khoá ở `hoc_v5/trendline/CHON.md`, dùng chung với `hoc_v5`) → cần thiết kế riêng; nhãn
  `hoc_v5/nhan/` cho 02/11, 03/11 (bộ nhãn khoá sha256 ở `hoc_v5/KHOA_NHAN.md`).
- Từ nay buổi 03/11 đã dùng để sửa luật; buổi kiểm sạch tiếp theo bắt đầu từ 04/11.

## Đổi nguồn dữ liệu: Binance perp cho crypto, OKX cho vàng, Chrome cho dữ liệu không có API (03/11/2026)

- User yêu cầu: dùng OKX / Binance / TradingView; cái gì không có API thì lấy bằng trình duyệt trên máy user.
- **`nen.py`**: crypto lấy Binance USDT-M perp `<MÃ>USDT` (fapi, đúng chart BTCUSDT.P Binance người đó xem) → Binance
  spot → OKX (spot / swap). Ánh xạ lưu `cache/nguon.json`; cache `binance_fapi_<SYM>_<khung>.csv/json` cùng định dạng
  OKX (khoảng giờ mở `phu`). Hai sàn cùng mốc mở nến (D1 00:00 UTC, tuần thứ Hai, tháng ngày 1) → hồ sơ không đổi cấu trúc.
  Kiểm: T = 03/11 07:00 đỉnh D1 87.385 = mức 1 Fibo người đó vẽ (87.385,7).
- **VANG**: Yahoo GC=F (futures) → OKX `XAU-USDT-SWAP` (Binance XAUUSDT perp chỉ có từ 12/2025, OKX từ 04/2025). Thiếu
  EMA200 tuần / EMA610 ngày; nến ngày theo UTC thay vì phiên New York. DAU, DXY, NASDAQ, CME vẫn Yahoo (sàn crypto không có).
- `ngu_canh.py`: `giai_nguon` thay `giai_inst`; mục gap CME + BTC.D / USDT.D theo `NG.la_crypto` (VANG không phải crypto).
- `kiem_tra_ngu_canh.py`: so `bot_v4/du_lieu` (dữ liệu OKX) bằng nến OKX dự phòng (`_chuoi_okx`); trendline so trên nến
  OKX; bỏ phép so EMA hồ sơ ↔ bot_v4 (hồ sơ giờ là Binance; EMA đã có phép tính lại độc lập ở (c)). PASS hết.
- **`chup_ngoai.py`** (mới) + `cong_cu/chup_web.mjs` ghi thêm `<tên>.txt` (chữ trên trang): Chrome ≥ 136 không cho điều
  khiển hồ sơ mặc định → mở cửa sổ Chrome riêng, hồ sơ cố định `%LOCALAPPDATA%/trade-dai-han/chrome`, cổng 9333. Trang:
  Coinglass heatmap (Binance BTC perp), thanh lý, long/short, OI, ETF, số dư sàn; TradingView CRYPTOCAP BTC.D / USDT.D H4.
  Chạy thử 03/11 ~14:00: đủ 8 trang có số thật (ETF ngày −398,6 tr USD, Binance 7 ngày −49.456 BTC, thanh lý 24h 379 tr
  USD với BTC 93,1% long, BTC.D 60,40%, USDT.D 7,026%; heatmap có cụm ~78,7k và ~76,2k).
- Chỉ dùng cho hỏi live (lúc chụp − T ≤ 4h) — NHAP_VAI §1.5, §7 C10, `/nhan-dinh` bước 4b. Backtest T quá khứ không đọc.
- **Hệ quả**: hồ sơ crypto từ nay lệch vài chục giá so với các bản OKX cũ (`doi_chieu/` trước 03/11 14:00); vàng đổi hẳn
  sản phẩm. Chưa có: Hyblock (cần tài khoản — đăng nhập một lần trong cửa sổ Chrome riêng rồi thêm URL vào `TRANG`).

## Buổi live kiểm sạch: 05/11/2026 (bot trả lời 09:20, TRƯỚC buổi live 10:11)

- Bot: `doi_chieu/2026-11-05_BTC.md`, `_ETH.md` (T 07:00 = nến D1 04/11 đóng). Transcript
  [gGf5XeFmMiE](https://www.youtube.com/watch?v=gGf5XeFmMiE) lấy bằng `lay_transcript.py --moi-nhat 1`. Chưa trích khung hình
  chart. Bảng so từng mục ở phần "Đối chiếu buổi live 05/11" của 2 file.
- **Khớp**: chặng 1 BTC = Fibo 0.5 ~81,4k trong ngày (bot 81.400–81.550, Fibo 0.5 nhịp ngược D1 81.538 — dòng `nhip_sau_lon`
  thêm 03/11); chưa short lúc này, chờ quét lên rồi mới tính short; D1 chỉ đổi cấu trúc khi đóng > 81,5–82k (bot 81.954);
  râu trên 81.188 sẽ được test; USDT.D H4 gãy, D1 chưa; NFP / CPI / FOMC; không cản vàng. ETH: cùng nhận xét "phá trendline
  giảm, D1 đóng khỏe"; ngoài ra người đó không nói gì riêng về ETH.
- **Lệch**:
  1. Nhãn H4: người đó nói hướng hôm nay là lên ("vẫn còn cái nhịp tăng… chưa gãy"), bot ghi GIẢM (nhịp hồi để short) theo
     §4.1. Cùng đường đi, khác chữ nhãn.
  2. Mốc sai W1: bot 80.600 (đáy tuần cũ đổi vai), người đó 82k (tuần đóng trên 82k mới tính sóng lên 90k).
  3. Trendline H4 + EMA200 H4: người đó coi trendline đã phá và H4 lên trên MA200 là cò lên 0.618 ~83k; bot coi cả hai là
     cản đang giữ.
  4. Nhánh vượt: người đó để ngỏ quét lên 0.618 ~83k, cảnh báo SL đám đông ở 81,5k có thể bị quét; bot chỉ có mốc sai
     H4 81.954, vùng short trùng đúng chỗ SL đám đông.
  5. Đích dưới: người đó "ngày mai quay về 76 cũng không bất ngờ", thanh lý 77,7k; bot D1 78.000–78.450, H4 79.850–79.950.
  6. BTC.D: người đó "tăng khá mạnh", bot "đi ngang". Spot: người đó "không dành để lướt" trong downtrend, bot viết "spot
     lướt tới 50 là phải chốt".
- Không sửa luật (một buổi, user chưa yêu cầu). Buổi 05/11 chưa dùng để sửa luật.

## Buổi live kiểm sạch: 06/11 và 09/11/2026

- Bot: 06/11 ← `doi_chieu/2026-11-05_BTC_2.md`, `_ETH_2.md`, `_ZEC.md` (T 05/11 23:00, trả lời 23:19, trước live 10:07 ~11
  giờ); 09/11 ← `doi_chieu/2026-11-09_BTC.md`, `_ETH.md` (T 07:00, trả lời 09:37, trước live 10:07). Transcript
  [qbadZQQNOdc](https://www.youtube.com/watch?v=qbadZQQNOdc) (06/11) và [W3INbFmep1Q](https://www.youtube.com/watch?v=W3INbFmep1Q)
  (09/11) lấy bằng `lay_transcript.lay_phu_de()` theo đúng 2 ID user đưa. Chưa trích khung hình chart. Bảng so từng mục ở phần
  "Đối chiếu buổi live" của từng file. ETH 06/11 không được nhắc; ZEC 06/11 chỉ có "con Z" (nhiều khả năng là ZEC).
- **Khớp**: hướng GIẢM BTC cả 3 khung (cả hai buổi); không short đuổi ở hỗ trợ; có nhịp hồi trước rồi mới xuống; né NFP;
  BTC.D; thanh lý ~1 tỷ/ngày; chốt short từng phần quanh 74k (09/11). 09/11 khớp rất sát: đích W1 69,2–70,1k (người đó Fibo 69k
  + MA200 tuần ~70,2k), râu 73,333 sẽ test vào giữa tuần (hạn H4 bot 11/11 07:00), USDT.D về test dưới → BTC hồi rồi quay
  về, short chủ lực "trên 77k" (bot 78,0–78,3k). ETH 09/11: trung hạn về ~2.000 (bot D1 1.945–1.985).
- **Lệch** (đánh số tiếp từ buổi 05/11):
  7. Đích dưới 06/11: người đó 72–73k (MA200 D1 70–72k), bot H4/D1/W1 73,7–75,5k → lần thứ hai người đó đặt đích sâu hơn
     bot (05/11: 76k so với 78–79,9k).
  8. Vùng short: 06/11 người đó tính từ ~76,6–78k, bot chủ lực 79,1–79,8k (cao hơn ~2k) và cấm vào giữa 76,5–79,1k. 09/11
     bot short lướt 75,5–76,2k, người đó "hôm nay mình không sót" cho tới khi "kill hết cái đám ở 76.000 trở lên".
  9. Phe đông 09/11: người đó dùng Hyblock delta (short dồn 600k BTC → không short, chờ kill short); bot không có Hyblock,
     dùng L/S retail 2,82 → "long đông" — kết luận ngược chiều.
  10. Long ngược trend: người đó cho long nhỏ "để test" ở vùng test râu 72–73k (09/11); bot cấm long tuyệt đối.
  11. Mốc sai: 06/11 người đó dùng mốc ngắn hạn rất gần (nến đóng qua ~76,3–77k), bot H4 81.188. 09/11 ngược lại: bot D1
     76,270 / W1 76,560, người đó coi D1 đóng 77k là bẫy kéo đám đông, tăng bền vững chỉ khi > 87k.
  12. RSI: người đó lấy "RSI H4/D1 chưa quá bán" làm lý do còn nhịp giảm, khung nhỏ quá bán → hồi ngắn (06/11, 09/11).
  13. Râu trên gần (06/11): người đó "quét lên cái râ này" trước khi xuống; bot chỉ xét râu 81.188.
  14. Tin 09/11: bot nhấn CPI 10/11, người đó không nhắc CPI (nói vụ hack Binance / MEXC / NVIDIA là cớ để xả). Vàng 06/11:
     người đó "xấu ác rồi", bot "chưa gãy, bỏ qua". F&G 29: người đó "hoảng loạn", bot "vùng giữa, bỏ qua".
  15. ZEC 06/11 (nếu "con Z" = ZEC): người đó "không nghĩ nó xu hướng tăng", quét lên rồi sập; bot TĂNG cả 3 khung, long
     1.210–1.230. Thực tế: lên 1.388 (06/11 21:00) rồi sập về 1.152 (10/11).
- Không sửa luật (user chưa yêu cầu). Mục 7, 8 và mục 4 buổi 05/11 (vùng short trùng chỗ SL đám đông) đã lặp lại qua 2–3
  buổi → ứng viên khi user muốn sửa.

## Buổi live 26/11/2026 (bot trả lời 17:18, SAU giờ live 10:04 nhưng TRƯỚC khi mở transcript)

- Bot: `doi_chieu/2026-11-26_BTC.md`, `_ETH.md` (T 07:00 = nến H4 cuối trước live; sha256 lúc lưu BTC f1823e02…8dce, ETH
  140f1735…a1, ghi trong file). Giờ live lấy bằng `yt-dlp --print release_timestamp` (không in tiêu đề). Transcript
  [PJv2TRB0bcc](https://www.youtube.com/watch?v=PJv2TRB0bcc) lấy 17:21 bằng `lay_transcript.py --moi-nhat 2` (phụ đề, 8.061 từ).
  Không chạy `chup_ngoai.py` vì giờ hỏi − T > 4h → bot không có heatmap / Hyblock / USDT.D TradingView.
- **Khớp**: W1 vẫn giảm; không short đuổi ở 60k; F&G 11; vàng chỉ hồi rồi rơi tiếp; spot gom nhỏ. Mức giá phía trên trùng
  sát: BTC 63–65k và 70–72k (bot 64,1–65,0k và 69,5–70,2k), ETH 1.900–2.000 (bot 1.980–2.005) — nhưng vai ngược (xem 17).
- **Lệch** (đánh số tiếp từ buổi 09/11):
  16. Người đó lật sang hồi ("trên Fibo 0.5 thì… không có sale nữa", kỳ vọng 63–64k) vì: tin PCE **xấu** mà giá quét 57k rồi
      rút chân D1, hai đáy D1 (55.127 → 57.256), RSI D1 vượt đường trung bình RSI, H4 đóng lại trên Fibo 0.5 nhịp vừa bán. Bot
      thấy đúng cú quét-rút chân nhưng hồ sơ chỉ có lịch tin, không có kết quả PCE → áp [ST1 C3] "tin là cái cớ, GIỮ"; luật
      §4.2 (c) / [ST1 C6] "tin xấu mà giá vẫn hồi → thôi short" chỉ được dùng tới mức "thôi short đuổi"; [ST2 D3] "hai đáy…
      đừng có short" không được xét; H4 trong dải EMA34 → "kẹp giữa → GIỮ" thắng.
  17. Cùng vùng giá, ngược phe: người đó lấy 63–65k / 70–72k (ETH 1.900–2.000) làm TP long, bot lấy làm vùng short. Bot còn
      cho short lướt 61,6–62,3k (ETH 1.722–1.736) ngay dưới đích hồi của người đó.
  18. USDT.D ngược kết luận: người đó xem TradingView live (quét 8,91 rồi rụng, khung ngày điều chỉnh → BTC hưởng lợi); bot
      dùng proxy CMC ảnh chụp 25/11 07:00 (trễ 24h so với T, trước cú quét) → "nhích lại, hạn chế long".
  19. Heatmap: người đó thấy cụm thanh lý mới 62–62,5k + khối bắt đáy SL ~57,0k → nghiêng lên quét trên; bot không có dữ liệu.
  20. Long theo xác nhận: người đó vào long khi nến 30m đóng qua ~60,9–61k hoặc chờ về 58k, SL dưới 56k; ETH giữ long 1.650.
      Bot cấm long (lặp mục 10).
  21. Vùng 57k: người đó coi là đã test xong (thiếu 300 giá); bot coi râu 57.256 "sẽ test lại" và đặt làm đích H4.
- Giá tới 15:00 (8h sau T): BTC H4 11:00 râu 61.603 (chạm mép dưới vùng short lướt của bot) rồi đóng 60.757, H4 15:00 đóng
  60.498; ETH râu 1.729,4 rồi đóng 1.689,1. Chưa chạm đích bên nào. Thước chính: hướng lúc 29/11 07:00 so với 60.430 / 1.691,8.
- Không sửa luật (user chưa yêu cầu). Ứng viên: (c) "tin xấu mà vẫn rút chân" + [ST2 D3] hai đáy khi giá ở trong dải EMA34
  (mục 16); thêm kết quả tin (thực tế vs dự báo) vào `du_lieu/tin_tuc/`; USDT.D proxy trễ 1 ngày (mục 18).

## 30/11/2026 — nhận định BTC + ETH live, chấm lại 34 nhận định cũ, tăng tốc

- Bot: `doi_chieu/2026-11-30_BTC.md`, `_ETH.md` (T 07:00 = nến H4 + D1 + tuần vừa đóng; hỏi 10:38, trả lời 10:46). Cả hai
  GIỮ GIẢM 3 khung; SHORT BTC 60,6–60,95k + 61,35–61,8k, ETH 1.689–1.699. Lưu file TRƯỚC khi sửa luật bên dưới.
- **Chấm 34 nhận định 04–26/11 bằng giá Binance perp** (nến 5m, phí khứ hồi 0,1%; script tạm ở scratchpad, không vào repo):
  - Đúng hướng 72h: bot 31/34 = 91% · luôn GIẢM 85% · luôn TĂNG 15% · giữ hướng nhận định trước 87%. Bot GIẢM 32/34 lần →
    gần như trùng "luôn GIẢM" trong một tháng giá rơi ~80k → 60k; chưa chứng minh được lợi thế.
  - Lệnh theo plan (vào ở vùng gần nhất của "Chỗ VÀO", TP = mép gần đích H4, cắt khi nến H4 đóng qua mốc sai): 14 khớp
    (9 TP +30,0%, 4 cắt −8,0%, 1 mở), **20 không khớp** vì giá đi thẳng tới TP không hồi về vùng. Tổng +24,1%.
    Biến thể vào thẳng ở giá đóng T: +49,9% (nhờ thị trường một chiều, KHÔNG lấy làm luật).
  - 4 lệnh cắt đều tối 04/11: mốc sai = đỉnh H4 gần nhất nằm sát trên vùng vào (vd ETH vào 2.310, mốc 2.317,6) → cắt 1–4h
    sau khi khớp rồi giá vẫn giảm. Chưa sửa (4 ca, cùng một buổi).
  - 3 lần sai 72h: BTC 05/11 23h, BTC + ETH 24/11 15h — giá đi ngang quanh hỗ trợ sau cú rơi / sau khi chạm đích H4.
- **Sửa luật** (khoá từ 30/11, chấm tiếp trên dữ liệu MỚI): NHAP_VAI §6.1 thêm "không để cụm xa là chỗ vào duy nhất" —
  cụm D1 cách giá > ~3% thành phần 2, thêm phần 1 = cụm ≥ 3 căn cứ gần nhất trong ~1–2,5%; vùng vào phải nằm phía an
  toàn của mốc sai D1. Nguồn: hành vi người đó [ST3 C đo: vùng vào cách giá trung vị ~2%, chạm 69%; ST3 C2 chia entry].
- **Tăng tốc** (nội dung hồ sơ không đổi — so từng byte `ngu_canh.py BTC/ETH 4H "2026-11-30 07:00" --offline` cả text lẫn
  `--json`, và BTC "2026-08-14 11:00", trước/sau giống hệt):
  - `cong_cu/tin_tuc.py` đọc `polymarket_fed.csv` bằng `fromisoformat` thay `strptime`; `bot_v5/nen.py tu_s_utc` cắt chuỗi
    tay. Hồ sơ offline BTC 2,1s → 1,4s, ETH 3,2s → 1,9s.
  - `chup_ngoai.py` chụp song song (`--luong 4`, `--luong 1` = như cũ); `chup_web.mjs` bật focus emulation + `bringToFront`
    trước khi chụp. 8 trang ~4 phút → 57 giây, đủ 8 trang, cỡ chữ / ảnh tương đương bản tuần tự.
  - `so_tay_den.py` ghi thêm `gon/` (bỏ mục Ví dụ, <details>, dòng trích dẫn): 3 sổ tay 245KB → 123KB. `/nhan-dinh` đọc bản
    gọn, cần ví dụ thì Grep bản đầy đủ. `kiem_tra_so_tay_den.py` thêm kiểm: mọi dòng của `gon/` phải có trong bản đã lọc.
  - `.claude/commands/nhan-dinh.md`: chạy các script trong cùng message, `chup_ngoai` chạy nền, nhiều mã đọc luật + sổ tay
    một lần; whitelist thêm `python -X utf8 bot_v5/…`.
- Kiểm: `kiem_tra_so_tay_den.py` PASS hết. `kiem_tra_ngu_canh.py` 1 FAIL **có từ trước** (chạy với `nen.py` / `tin_tuc.py`
  bản HEAD cũng FAIL): test ghi cứng gap CME 20/01 = 92.075–92.730, cache Yahoo hiện cho 92.075–92.755 (Yahoo sửa giá đóng
  trước kỳ nghỉ). Chưa sửa test — chờ user quyết.
- Dữ liệu cũ cần biết: Polymarket trong `du_lieu/tin_tuc/` dừng ở 31/10 (Δ luôn 0); CMC lỗi `WinError 5` khi hai tiến trình
  cùng ghi `cmc_BTCD_1D.csv` (đổi tên .tmp) → chạy BTC trước rồi mới tới mã khác.
- 10:58: đăng nhập Google (tài khoản riêng user cấp) + Coinglass "Continue with Google" trong hồ sơ Chrome riêng
  (`%LOCALAPPDATA%/trade-dai-han/chrome`) → `cg_heatmap.txt` giờ có "Key liquidation levels" + tổng long/short mở. Mất
  phiên thì file lại hiện "Sign in to view the liquidation heatmap". Mật khẩu không lưu trong repo.
- 11:07: bản cập nhật `doi_chieu/2026-11-30_BTC_2.md` / `_ETH_2.md` (T 11:00, heatmap Coinglass BTC + ETH) + ảnh `_2.png`
  vẽ bằng `bot_v5/ve_chart.py` mới (nến ≤ T từ cache, dải EMA34 / EMA89 / EMA200, vùng, mốc, heatmap; chụp HTML/SVG bằng
  Chrome 9333). H4 cả hai đổi sang PHÂN VÂN (CHỜ): kẹp trong dải EMA34 + phe short đông ngay trên (BTC 59%, ETH 58%
  thanh lý mở) → theo yêu cầu user "chưa chắc thì vẽ vùng chờ, không ép hướng": không vẽ đường đi, không ghi đích H4;
  D1 / W1 giữ GIẢM. `chup_ngoai.py` thêm trang `cg_heatmap_eth` (link `?coin=ETH&type=pair&symbol=Binance_ETHUSDT`).

## 05/12/2026 — nhận định BTC live + rà lại code (Fable), sửa độ tin cậy dữ liệu

- Bot: `doi_chieu/2026-12-05_BTC.md` (T 11:00, hỏi 10:56, lưu 11:08; sha256 lúc lưu 3f45bcc9…92bd). GIỮ GIẢM 3 khung, hành
  động KHÔNG LỆNH (không short đuổi ở 41,7–45k, không long); SHORT 48,9–49,5k + 51,6–52,0k. Hồ sơ đã dùng (bản TRƯỚC khi
  sửa code bên dưới): `_so_tay_T/BTC_20261205_1100.md`, `VANG_20261205_1100.md`. Web chụp 10:57 (trước T 3 phút).
- **Sửa SAU khi lưu nhận định** (không đổi luật NHAP_VAI / MAU_TRA_LOI; chỉ đổi code chuẩn bị dữ liệu):
  1. `nen.py` — **nến Yahoo / CMC cũ không còn bị lần tải sau ghi đè** (`_nhap_moi`): Yahoo trả giá khác nhau cho nến ít
     giao dịch giữa các lần tải (cache CME 1h lệch 516 dòng so với bản đã commit; gap 20/01 lúc 92.730 lúc 92.755) → hồ sơ
     của cùng một T đổi theo ngày chạy, trái bất biến "kết quả chỉ phụ thuộc T". Nay nến đã đóng hơn 1 ngày tính tới lần
     tải trước thì giữ nguyên. Đây cũng là nguyên nhân 1 FAIL "có từ trước" của `kiem_tra_ngu_canh.py` — giờ PASS.
  2. `nen.py` — ghi cache bằng file tạm riêng từng tiến trình + thử lại khi `PermissionError` (`_thay`), cả `.json`. Thử 4
     tiến trình × 40 lần ghi cùng file: bản cũ lỗi 159/160 lần (WinError 32), bản mới 0 lỗi → chạy BTC + ETH song song được.
  3. `ngu_canh.py` — hỏi live trong 120 giây sau khi nến đóng: trước đây LẶNG LẼ dùng nến trước đó (hồ sơ ghi T 11:00 nhưng
     nến cuối là 07:00); nay báo lỗi kèm giờ chạy lại. Hằng số `nen.TRE_CHOT`.
  4. `ngu_canh.py` — khung lớn hơn khung hỏi thêm dòng **"So với giá hiện tại"** (+ "S/R gần giá hiện tại" khi khác bậc
     thang cũ). Lý do: "cách %", vị trí EMA và bậc thang S/R của W1 / Tháng tính theo giá ĐÓNG của nến khung đó; hôm nay
     giá 44,1k mà tuần đóng 59,98k → hồ sơ ghi EMA200 tuần "−14%" (thật −36,7%), S/R tuần "phía dưới" toàn mức trên giá
     và không liệt kê mức nào dưới giá (42.126 · 41.413 · 40.889 · 39.504 · 38.545). L01 và mọi chỉ báo vẫn tính trên nến
     đã đóng; dòng mới chỉ để định vị, nến chưa đóng không tính là phá.
  5. `ngu_canh.py` / `tin_tuc.py` — bỏ năm ghi cứng (`"2026-%02d"`, `lich_kinh_te_2026.csv`): đọc mọi `lich_kinh_te_*.csv`,
     `fomc_ket_qua_*.csv`; cảnh báo khi Polymarket cũ hơn T quá 24 giờ, khi lịch tin hết trong 7 ngày tới (lịch hiện dừng
     23/12/2026), khi không có kỳ FOMC kế tiếp trong lịch.
  6. `du_lieu/tin_tuc/_noi_polymarket.py` (mới) — nối giá Polymarket của kỳ FOMC chưa quyết định, chỉ THÊM dòng (đã nối
     31/10 → 05/12: +3.991 dòng; tăng 25bps 70% → 96,6%). `/nhan-dinh` chạy file này trước `ngu_canh.py` khi hỏi live.
- So từng byte 7 ca hồ sơ offline trước / sau: chỉ thêm dòng mới của mục 4; ca T 30/11 đổi thêm bảng Polymarket (dữ liệu
  01–29/11 trước đây chưa tải, Δ luôn 0); 3 ca đổi 92.755 → 92.730 (mục 1, do lần tải Yahoo lúc 11:02 chứ không do code).
- Kiểm: `kiem_tra_ngu_canh.py` PASS hết (69), `kiem_tra_so_tay_den.py` PASS hết, `cong_cu/tin_tuc.py` kiem_thu OK.
- Đo tốc độ: hồ sơ offline ~1,0 giây, nửa thời gian ở `cong_cu/trendline.py` (`liet_ke_duong`). KHÔNG tối ưu file đó vì
  sha256 của nó ghi trong `hoc_v5/trendline/CHON.md`; lợi ~0,3 giây không đáng làm mất mốc khoá.
- **Bộ chấm theo thị trường** `bot_v5/cham_thi_truong.py` (mới, Opus viết theo thiết kế chốt trước ở DESIGN "Thước đo thành
  công"; `--kiem` 26 PASS): đọc bảng "Tóm tắt để chấm" của mọi `doi_chieu/*.md`, giá vào / ra = close nến 15m cuối đóng
  ≤ `gio_phat_hanh` / + 72h, phí 0,1%, so luôn TĂNG / luôn GIẢM / giữ view, khoảng tin cậy Wilson, tập không chồng lấn 72h.
  Kết quả 05/12 (72 file, parse 62, tới hạn 57): **H4 bot 79,2% (42/53, +165,1%) · luôn GIẢM 82,5% (47/57, +200,7%) ·
  giữ view 77,6%**; không chồng lấn n = 23: bot 78,3% (+83,5%) vs luôn GIẢM 82,6% (+82,1%); D1 82,5% = luôn GIẢM; W1 86,0%.
  Bot GIẢM 46 · TĂNG 7 · PV 4 trong tháng BTC −42%. 4 lần PHÂN VÂN (30/11–01/12) đều rơi vào lúc giá giảm. Từ ngày khoá
  30/11 mới có 2 lệnh H4 tới hạn → chưa kết luận được gì. 8 file bỏ qua vì không có mục "Tóm tắt để chấm" (4 file 03/11,
  4 bản ngắn 03/12), 13 nhận định chạy bù (phát hành > 24h sau `gio_cat`) có lát cắt riêng.
- **Nguồn dữ liệu — user chốt 05/12: lấy từ sàn / nơi uy tín, bỏ nguồn cũ và chậm.** `nen.py`: DAU = OKX `CL-USDT-SWAP`
  (từ 03/2026), NASDAQ = OKX `US100-USDT-SWAP` (từ 09/2026), cùng kiểu VANG = `XAU-USDT-SWAP` (perp 24/7, nến chốt ngay, lịch
  sử không bị sửa). Đổi lại lịch sử ngắn: NASDAQ D1 chưa có EMA89 / EMA200, khung tháng thiếu nến. Yahoo chỉ còn DXY
  (không sàn nào có) và CME BTC=F cho gap CME (gap là của riêng chart CME). BTC.D / USDT.D lịch sử vẫn là proxy CMC theo
  ngày; hỏi live dùng TradingView chụp H4.
- **Sửa theo lượt rà lỗi độc lập (Opus)** — đã kiểm lại từng điểm trước khi sửa:
  - Yahoo 1d lưu phần tử "đang chạy" thành nến ngày đã đóng, giờ đóng TRƯỚC giờ mở (bằng chứng: 1 dòng trong
    `cache/yahoo_VANG_1d.csv`, đã bỏ) → `_yahoo_tai` bỏ phần tử có `dong ≤ mo`.
  - Yahoo 4H gộp nến 1h theo giờ MỞ → nến mở lệch :30 lọt vào nến 4H đóng sớm hơn nó (nhìn trước 30 phút) → gộp theo giờ đóng.
  - Lỗi mạng sau 5 lần thử ném `URLError` làm hồ sơ chết bằng traceback → nay là `LoiDuLieu` (in "LỖI: …", exit 2).
  - `fng.json` ghi nguyên tử + đọc hỏng thì tải lại; kết quả FOMC khoá theo (năm, tên kỳ); `ve_chart.so_tien` hiểu hậu tố
    M / B; `chup_ngoai.py` hết giờ từng trang (chờ + 90 giây) thay vì treo vô hạn.
  - `kiem_tra_ngu_canh.py` thêm mục (f): mọi dòng cache phải có giờ đóng > giờ mở (bắt đúng dòng sai trên trước khi bỏ) +
    ca Yahoo 4H lệch :30. Tổng 71 PASS.
- **Bộ lọc sổ tay `so_tay_den.py`** (user 05/12: "làm đầy đủ các ý"):
  - Bỏ `NAM = 2026`. Mốc không ghi năm lấy năm gần nhất mà mốc đó không muộn hơn buổi live mới nhất trong
    `transcripts/danh_sach.tsv` (`moc_cuoi()`, hiện 2026-12-03); năm lớn hơn năm của `moc_cuoi()` mới là dự báo. Thử với
    buổi mới nhất giả định 2027-02-10, T 2027-01-10: `[01-12]`, `2027-01-12`, `12/01/2027`, ô `T1`, "tháng 2", `T1/2027` đều
    bị lọc; `[03-12]` (2026), `2026-12-20`, "halving 4/2028", "Q3/2027" được giữ.
  - Nhận thêm: chữ "tháng N" / `**Tháng N**` ở bất kỳ đâu trong dòng nhưng NGOÀI lời trích (trong lời trích là điều người
    đó nói vào ngày của câu trích — ngày đó đã tính riêng), `MM-DD:` (trước đây dấu hai chấm làm sót), `MM-DD–DD`,
    `T10/2026` đã qua (trước đây mọi `Tn/20xx` bị coi là dự báo).
  - Đo trước / sau ở 8 mốc T (02/2026 → 01/2027), bản đầy đủ: chỉ MẤT thêm 3 dòng của người tổng hợp — "tỉ trọng mốc có
    trendline: tháng 1 2%, tháng 7 5%, tháng 8 8%, tháng 10 5%" (T ≤ 10/2026), "lên 22% mốc tháng 10" (T ≤ 10/2026), "chỉ 1
    lô (cuối tháng 6 – đầu tháng 7) thấy họ dùng vàng…" (T ≤ 07/2026); không dòng nào được giữ thêm; T từ 11/2026 và T
    live không đổi. Các nhận định T trước 11/2026 làm trước hôm nay đã đọc 3 dòng đó (lộ nhẹ: tần suất, không phải hướng).
  - Chưa nhận (ghi trong docstring): ngày / tháng một chữ số không kèm chữ "ngày" (`4/11`, lẫn với phân số `8/9`) → ghi chú
    mới viết hai chữ số hoặc `YYYY-MM-DD`.
  - `kiem_tra_so_tay_den.py`: bộ quét độc lập cũng bắt "tháng N" ngoài lời trích; thêm ca nhận dạng mới + phép thử sang
    năm 2027. PASS hết (68).
- **Dọn code chết** (`git rm`, tra lại bằng `git show <commit trước>:<đường dẫn>`): 7 script bản v1 không ai import, không
  tài liệu sống nào dẫn — `cong_cu/{anh_thi_truong,thong_tin_them,cham_gia,lay_gia,tong_hop_phieu,do_giong,kiem_phieu}.py`
  (605 dòng) — cùng đầu ra / đầu vào chỉ chúng dùng: `du_lieu/anh/`, `du_lieu/anh_web/` (ảnh thử 9,2M), `du_lieu/btc_15m.csv`,
  và `codex_nhan_xet.log`. GIỮ những thứ lượt rà gọi là "chết" nhưng sổ tay / quy tắc còn dẫn làm nguồn số liệu:
  `kiem_can_cu.py`, `truy_fibo.py`, `truy_nguoc.py` (+ `du_lieu/cme_btc_1h.csv`), `ve_sinh_moc.py`, `chon_moc.py`,
  `gan_bang_chung.py` (+ `bang_chung/`), `soat_lam_sach.py`, `hoc_v5/_lo/` (21 lô đọc lại), `transcripts_clean.zip` (nguồn
  gốc 131 buổi). `cong_cu/chi_bao.py` không sửa cả docstring: sha256 của nó khoá trong 4 file `KHOA_THIET_KE.md`.
- **Sửa nốt các điểm lượt rà nêu** (đợt 2, 05/12; 7 hồ sơ offline giống hệt từng byte trước / sau): `nen.py` khoá liên
  tiến trình `<file>.lock` quanh đoạn đọc – tải – ghi của cache sàn (thử 4 tiến trình tải 100 khoảng chồng nhau: 0 nến
  bị mất, không sót file khoá); offline mà cache chưa đủ cửa sổ thì in cảnh báo; cửa sổ Yahoo 1D / 1W / 1M rút còn 9 năm
  tính từ T (Yahoo chỉ trả 10 năm tính từ lúc tải; chỉ DXY bị ảnh hưởng); nhãn ngày mốc neo trendline D1 lấy theo ngày
  của nến (DXY hết lệch 1 ngày, crypto không đổi); `chup_ngoai.py` báo ✗ khi trang chụp được là trang đòi đăng nhập
  ("Sign in to view…"). `AGENTS.md` viết lại thành bản trỏ về `CLAUDE.md`; `CACH_DUNG.md` thêm mục chấm tự động.
- **Lịch tin 2027** (Opus nhập, chỉ từ nguồn chính thức, HTML / PDF gốc lưu ở `du_lieu/tin_tuc/_goc/`): `lich_kinh_te_2027.csv`
  80 sự kiện — 8 kỳ FOMC + họp báo (trang Fed bản cập nhật 18/11/2026: 27/01, 17/03, 28/04, 09/06, 28/07, 15/09, 27/10,
  17/11 giờ ET; năm 2027 không còn kỳ tháng 12), CPI / PPI / NFP / ECI (lịch OMB PFEI 2027, giờ 08:30 ET theo thông lệ vì
  PDF không ghi giờ), PCE / GDP (BEA). Dựng bằng `_xay_dung_2027.py`; file 2026 không đổi. **Thiếu**: JOLTS cả năm (bls.gov
  trả 403, Wayback 429) và biên bản FOMC; kỳ 26–27/10/2027 có ghi chú "Monetary Policy Strategy Meeting" — chưa rõ có quyết
  định lãi suất. Polymarket: khởi tạo 3 kỳ đã mở market (2027-01 / 03 / 04, +23.387 dòng, chỉ thêm) bằng
  `_noi_polymarket.py --them <kỳ> <slug>`. Việc tay sau mỗi kỳ FOMC ghi ở `du_lieu/tin_tuc/NGUON.md` (kỳ 8–9/12/2026: sau
  10/12 02:00 VN thêm dòng kết quả + tải thông cáo + chạy `_noi_polymarket.py`).
- **Bộ chấm thêm "Lệnh theo plan" + "Theo dõi mốc sai"** (`cham_thi_truong.py`, `--kiem` 59 PASS). Luật chấm plan (chốt
  trước khi chạy, theo DESIGN "Cách cầm lệnh"): lệnh = vùng đầu tiên bị chạm ở dòng "Chỗ VÀO", vào ở mép gần, TP = mép gần
  đích H4, cắt ở giá ĐÓNG của nến H4 đầu tiên đóng qua mốc sai H4, chờ khớp ≤ 7 ngày, phí 0,1%. Kết quả 05/12:
  - 51 plan chấm được: khớp 35 (TP 24, cắt 11), không khớp 13 — **cả 13 đều là giá đi thẳng tới đích H4 mà không hồi về
    vùng vào**. Tổng **+35,7% / 35 lệnh**, trong khi trên cùng 48 nhận định: vào thẳng theo hướng H4 giữ 72h +156,0%,
    luôn GIẢM +165,4%. Không chồng lấn (23): plan +27,7% · vào thẳng +82,6% · luôn GIẢM +85,8%.
  - TP trung bình +3,36%, cắt trung bình −4,08%: đích H4 gần, mốc sai xa hơn → một lệnh cắt xoá hơn một lệnh TP.
  - Cần đọc kèm: 8 / 11 lệnh cắt là "khớp ảo" (giá lúc phát hành đã ở trong / vượt vùng vào, hoặc bot ghi điều kiện "chỉ
    vào sau khi nến … đóng" mà luật chấm không đọc); bỏ chạy bù + khớp ảo (32 nhận định) plan vẫn thua: +67,3% vs +97,9%.
  - Từ ngày sửa luật 30/11 ("không để cụm xa là chỗ vào duy nhất") mới có 2 lệnh (cả 2 TP, +7,0%) → chưa kết luận được.
  - "Theo dõi mốc sai": in mốc sai H4 / D1 / W1 của nhận định mới nhất mỗi mã và nến nào đã đóng qua. Hôm nay: VANG D1
    (mốc 3.776,1 của nhận định 19/11) đã bị nến D1 04/12 đóng qua (3.787,8); các mốc khác còn nguyên.
- **Bộ chấm plan thêm luật B "khớp thật" và "chốt theo nấc"** (`cham_thi_truong.py`, `--kiem` 67 PASS; luật A giữ nguyên
  để so; thiết kế chốt trước khi chạy). B: giá phát hành nằm trong vùng → vào ở giá phát hành; vùng đã bị giá vượt qua lúc
  phát hành → bỏ vùng đó. Chốt theo nấc (nguồn [ST1 D3], [ST1 D7]): nửa lệnh chốt ở đích H4, nửa còn lại chạy tới đích D1,
  sau khi chạm đích H4 thì cắt hoà khi nến H4 đóng quay lại qua giá vào. Kết quả 05/12:
  | Luật | Khớp | TP / cắt / hoà | Tổng lãi | Lãi TB lệnh thắng | Lỗ TB lệnh thua | Cùng tập: vào thẳng 72h · luôn GIẢM |
  |---|---|---|---|---|---|---|
  | A (mép gần, TP đích H4) | 35 / 51 | 24 / 11 / 0 | +35,7% | +3,36% | −4,08% | +156,0% · +165,4% (48) |
  | B (khớp thật) | 30 / 48 | 24 / 6 / 0 | +65,6% | +3,38% | −2,58% | +150,2% · +146,2% (45) |
  | B + chốt theo nấc | 30 / 48 | 20 / 6 / 4 | +85,2% | +4,19% | −2,58% | +150,2% · +146,2% (45) |
  - Plan vẫn thua hai mốc ở mọi lát cắt (không chồng lấn 20 nhận định: +53,2% vs +87,6% / +82,2%). Gần hết khoảng cách là
    do KHÔNG VÀO ĐƯỢC LỆNH: 15 / 45 nhận định giá đi thẳng tới đích. Chỉ tính 30 nhận định có lệnh: B + nấc +85,2% · vào
    thẳng +90,4% · luôn GIẢM +83,2% — ngang nhau. Tức là khi đã vào được thì chỗ ra của bot không tệ; cái tốn tiền là chờ
    hồi mới vào trong một tháng giá đi một chiều.
  - 6 / 8 lệnh "khớp ảo" của luật A biến mất ở luật B (7 nhận định bị loại vì mọi vùng đã qua lúc phát hành).
  - 30 lệnh, gần hết là SHORT BTC / ETH cùng chiều trong một tháng −42% → không đủ để nói plan có hay không có lợi thế;
    từ ngày sửa luật 30/11 mới có 2 lệnh đóng.
- **Nguồn bị chặn → vào bằng Chrome của bot** (user 05/12: "cái nào chặn call api thì vào bằng chrome, chụp bằng giao
  diện rồi phân tích ảnh"). Lịch BLS 2027: lưu 12 trang lịch tháng bằng `cong_cu/lay_html.mjs` (Chrome cổng 9333) →
  `lich_kinh_te_2027.csv` đủ 92 sự kiện, có 12 kỳ JOLTS; ngày CPI / PPI / NFP từ BLS trùng khớp 36 / 36 với bản dựng từ
  lịch OMB. `chup_ngoai.py` thêm 2 trang TradingView: `tv_cme` (CME BTC1! H1) và `tv_dxy` (DXY H4) — hai thứ không sàn nào
  có, hồ sơ vẫn lấy nến từ Yahoo; hỏi live thì nhìn chart thật để đối chiếu (đã chụp thử: chart CME tuần này liền mạch,
  không có gap mới, khớp mục 7 hồ sơ).
- **Hyblock → Coinglass** (user 05/12: "hyblock thì có thằng coinglass báo rồi, về cơ bản biết long short nghiêng lệch bao
  nhiêu"): không thêm Hyblock vào danh sách chụp. `NHAP_VAI.md` §1.5 + §7 và `MAU_TRA_LOI.md` mục 9: độ lệch phe đông lấy
  từ Coinglass (thanh lý mở short phía trên / long phía dưới, cụm lớn, long/short 24h, long/short ratio); hỏi live có các
  file đó thì không ghi "không có dữ liệu Hyblock". Cách dùng theo [ST1 C10] giữ nguyên: chỉ để HOÃN lệnh, không đổi hướng.
- **Nới luật "không subagent" cho hỏi LIVE** (user 05/12: "dùng agent để ra kết quả nhanh hơn" → "sửa đi"). Lý do cấm cũ là
  chống lộ đáp án ở T quá khứ; hỏi live thì repo không có gì sau T. Từ nay khi giờ hiện tại − T ≤ 4h: được giao (a) một
  agent đọc web chụp, (b) mỗi mã ngoài mã đầu tiên một agent, sau khi phiên chính đã tự chốt mã đầu tiên; phiên chính soát
  lại và chịu trách nhiệm cuối. T quá khứ giữ nguyên cấm. Sửa `.claude/commands/nhan-dinh.md` (mục "Agent phụ khi hỏi
  LIVE") và `CLAUDE.md` mục Bất biến. Cần theo dõi: nhận định của mã do agent làm có lệch chất lượng so với phiên chính
  không (bộ chấm tách theo mã sẵn).
- **Công cụ hỗ trợ** (user 05/12: "được làm đi"; không đổi luật nhận định):
  - `bot_v5/chuan_bi.py` — một lệnh thay các bước 3 → 4b của `/nhan-dinh`: sổ tay lọc, nối Polymarket, hồ sơ từng mã (mã
    đầu trước, còn lại song song) + vàng, chụp web chạy nền, tự chờ sàn chốt nến khi `live`, lưu bản hồ sơ đã dùng vào
    `_so_tay_T/`. Thử T 04/12 11:00 với BTC + ETH + vàng: 6 giây (không web).
  - `ngu_canh.py --gon` — bản đọc nhanh: bảng nến Tháng 6 / W1 8 / D1 14 / khung hỏi 20 dòng cuối, mọi thứ khác giữ nguyên
    (BTC 41,5KB → 34,1KB). Bản mặc định không đổi một byte.
  - `.claude/hooks/chan_file_khoa.py` + `.claude/settings.json` — chặn Edit / Write lên file khoá sha256 (thử 8 / 8 đường
    dẫn đúng; thử thật: sửa `cong_cu/chi_bao.py` bị từ chối). `settings.json` cũng cho chạy sẵn 12 script chỉ đọc.
  - `.claude/agents/doc-web-chup.md` (sonnet) và `nhan-dinh-ma-phu.md` (opus) — brief cố định, kèm danh sách cấm, cho hai
    việc được giao khi hỏi live.
