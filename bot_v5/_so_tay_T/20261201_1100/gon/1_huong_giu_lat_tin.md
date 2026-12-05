> Lọc theo T = 2026-12-01 11:00 (giờ VN); bỏ 0 dòng có ngày ≥ T (mọi mốc ≥ 2026-12-01; dòng kết quả "Đo:" tính thêm 30 ngày; dòng không ngày mà có mức giá chỉ xuất hiện từ T trở đi cũng bỏ). Ví dụ còn lại đều trước T — không mở bản gốc.

# SỔ TAY BOT V5 — Phần 1: Hướng lớn · Giữ/lật view · Tin tức & Fed · Giữ/đóng lệnh trung hạn

> **Cập nhật**: 2026-10-31 12:41 · **Số buổi đã dùng**: 180 buổi có nhãn đầy đủ trong `hoc_v5/nhan/*.json` (2026-01-06 → 2026-10-30; T01: 19, T02: 9, T03: 25, T04: 18, T05: 13, T06: 19, T07: 21, T08: 19, T09: 18, T10: 19) · Bảng đo giữ/lật bằng giá: `hoc_v5/giu_lat/GIU_LAT.md` (tạo 2026-10-31 12:35).
> **Nguồn duy nhất là người đó** (BTC, kênh FAM Trading): câu trong "…" là lời họ, link mở đúng giây trong video. Phần **Tần suất** đếm trên nhãn từng buổi (`hoc_v5/nhan`) hoặc trên bảng đo giá (`GIU_LAT.md`), có ghi nguồn. Chỗ đánh **[đo]** là số máy đo trên giá/lịch (hành vi đo được của họ), không phải lời họ. Không có luật hay ý của người tổng hợp.
> **Từ ngữ**: *view* = hướng H4 TĂNG/GIẢM gần nhất của người đó trước buổi đang xét. **GIỮ** = buổi này cùng hướng. **LẬT** = ngược hướng. **PV** = phân vân. *Mốc sai* = mức giá họ nói "đóng qua đây thì view sai". *Nền* = tỉ lệ LẬT chung 24% (GIU_LAT).

## Bảng tra nhanh

| Mã | Tình huống | Người đó làm gì | Tần suất |
|---|---|---|---|
| A1 | Hỏi dài hạn / bất kỳ buổi nào | Pha chu kỳ: 2026 là năm downtrend, mọi nhịp tăng là hồi | view dài hạn GIẢM 105/119 = 88% buổi có nói |
| A2 | Thứ Hai, nến tuần vừa đóng | Đọc lại nến tuần, đặt view cho cả tuần; nến D1 thứ Hai (xanh hay đỏ) không tự đổi view | nhắc khung tuần 36/36 = 100% buổi thứ Hai |
| A3 | Buổi đầu tháng | Đọc nến tháng | 7/10 = 70% buổi đầu tháng |
| A4 | Đang có view D1/W1 | View D1 giữ trung vị 3 ngày, W1 6 ngày | 66 đợt D1 · 34 đợt W1 |
| A5 | Nến tuần/ngày đóng qua mốc lớn, chạm đích lớn | Đổi view lớn | xem A5 |
| B1 | Buổi mới, plan hôm qua chưa bị tác động | GIỮ view | GIỮ 128/179 = 72% |
| B2 | Râu quét qua mốc, nến chưa đóng | GIỮ, gọi là quét/fake/trap | [đo] GIỮ 61% |
| B3 | Nến H4/D1 ĐÓNG qua mốc sai | Điều kiện CẦN: thoát lệnh ngược phía ngay; đổi NHÃN chỉ khi đủ tầng 2 của B11 | [đo] LẬT 10/22 = 45%, GIỮ 58% |
| B4 | Giá chạy xa ngược view, H4 nằm sai phía MA | LẬT | [đo] LẬT 21/40 = 52% |
| B5 | Một cây nến lớn / nhấn chìm ngược view | LẬT hoặc bỏ lệnh | [đo] LẬT 10/24 = 42% |
| B6 | Nến D1 hôm qua đóng ngược màu view | Không đánh ngược màu nến ngày | [đo] LẬT 25/82 = 30% |
| B7 | Trendline bị nến đóng phá | Đi theo hướng phá | [đo] LẬT 12/28 = 43% |
| B8 | Giá chạm đích ("xong việc") | Hành động với lệnh; view thường GIỮ | [đo] GIỮ 71% |
| B9 | Giá kẹt giữa 2 mốc, sát tin | PHÂN VÂN, ngồi chờ nến phá | 8 buổi PHÂN VÂN / 180 buổi có nhãn (học 1, kiểm 7) |
| B10 | Nến H4 11:00 đóng ngay trên live | Đổi ý giữa buổi | 8/180 = 4% buổi |
| B11 | Mốc bị nến đóng qua / SL bị quét | Xác định tầng của mốc: mốc lệnh → chỉ thoát lệnh; mốc cấu trúc + hội tụ → đổi nhãn; mốc tuần → đổi view W1 | [đọc lại] GIỮ 268/373 = 72% ca mốc bị phá |
| B12 | W1 GIẢM, giá hồi mạnh, H4 lên trên EMA | Vẫn GIẢM ("hồi để short") tới khi cấu trúc H4 + D1 đổi; chạm cản khung lớn → GIẢM | [đo] GIỮ GIẢM 11 trong 19 ca EMA H4 đòi lật |
| C1 | Tin lớn sắp ra (≤ 24h) | Né giờ tin, không giữ lệnh qua tin; view không đổi | dặn né/thận trọng 52/161 lời |
| C2 | Giá chạy trước tin | Đoán sau tin chạy ngược | 16 buổi |
| C3 | Tin đã ra | Tin là "cái cớ", GIỮ view | [đo] GIỮ 81% |
| C4 | Trước/sau FOMC, khi CPI/PPI/PCE ra | Đọc Fed theo KỲ TỚI + xác suất | 55 buổi |
| C5 | Đêm FOMC | Kết quả → hành động định sẵn | [đo] LẬT trong cửa sổ FOMC 2/28 = 7% |
| C6 | Tin chiến sự, Trump, hack, chủ tịch Fed | Xem giá phản ứng, không theo tin | 52 + 18 + 7 lời |
| C7 | Vàng / dầu chạy mạnh hoặc gãy | Chỉ HOÃN lệnh BTC; quan hệ đổi theo giai đoạn, không đổi hướng BTC | [đọc lại] 14/21 lô nhắc, 5 lô ghi ngược luật cũ |
| C8 | Còn gap CME chưa lấp gần giá | Đích / TP, lý do hoãn lệnh ngược phía gap; không chọn hướng, không chọn entry | [đọc lại] 10 trong 21 lô nhắc |
| C9 | USDT.D / BTC.D chạy mạnh, chạm mốc của nó | Cảnh báo cho BTC, lọc altcoin; đứng sau cấu trúc giá BTC | [đọc lại] 17 trong 21 lô nhắc |
| C10 | Phe đông (Hyblock, heatmap thanh lý) | Chỉ hoãn lệnh; "không short" ≠ long; hồ sơ không có dữ liệu này | [đọc lại] 19 trong 21 lô nhắc |
| D1 | Lệnh short từ đỉnh 124–126k | Giữ cả năm, chốt dần | 14 mục / 14 buổi |
| D2 | Giá chạm đích/cản đã định | Chốt ngay | 145 mục / 104 buổi |
| D3 | Lệnh lãi, nhiều đích | Chốt từng phần theo nấc | 123 mục chốt một phần |
| D4 | Lý do vào lệnh mất | Đóng | 158 mục / 106 buổi |
| D5 | Tin, đêm Chủ nhật, thứ Hai | Đóng lệnh ngắn; cuối tuần giữ chung nhịp | 41 mục / 38 buổi |
| D6 | Spot | Giữ phần dài hạn, chốt lướt theo F&G/cản, DCA đều | 102 mục / 84 buổi |
| D7 | Muốn gồng | Chỉ gồng khi SL đã về entry | 27 mục |
| D8 | Bot lưới short | Giữ tới vùng đích, đủ thì chốt | 13 mục / 12 buổi |

---

# A. KHUNG LỚN & CHU KỲ

## A1. Pha chu kỳ: 2026 là năm downtrend (đầu năm → nay)

- **Tình huống**: bất kỳ buổi nào, nhất là khi người xem hỏi "dài hạn", "bao giờ đáy", "có nên HODL".
- **Người đó nhìn/kiểm**: lịch halving (đáy trước halving khoảng 1 năm, đỉnh sau halving khoảng 1 năm); đỉnh mùa này 126k; % giảm từ đỉnh; Fibo khung tuần.
- **Kết luận + hành động**: view dài hạn GIẢM suốt năm; nhịp tăng nào cũng là "hồi"; spot chỉ gom ở vùng sâu. Giá đáy và thời điểm đáy được dời dần theo thời gian (bảng dưới).
- **Tần suất**: view dài hạn (nhãn `view_trung_han` khung M1) nêu ở 119 buổi: GIAM 105, TANG 11, PHAN_VAN 3 → GIẢM 105/119 = 88%. Buổi có nói chu kỳ / downtrend / mùa: 106/180 = 59%. Các buổi nêu TĂNG/PV ở khung dài (nhãn, kèm hạn họ nói): 03-31 TĂNG (tháng 4 (cảm nhận cá nhân, tăng rồi gãy tiếp)); 04-01 TĂNG (tháng 4 (có thể cuối tháng sập)); 04-07 TĂNG (trong tháng 4 (nến tháng 4 có thể xanh)); 04-17 TĂNG (tháng 4); 04-20 TĂNG (tháng 4); 05-27 PV (tháng 6); 06-08 PV (sideway tới khoảng tháng 10; cuối năm/đầu năm sau mới nhấn s); 08-13 TĂNG (nhiều năm tháng (không nêu cụ thể)); 08-17 TĂNG (từ đây đến cuối năm, sang năm); 08-21 TĂNG (tháng 9 (từ giờ đến hết 26 lòng vòng rồi lên)); 09-08 PV (đến cuối năm: nhịp tăng này có lẽ là nhịp tăng gần cuối cùng); 09-21 TĂNG (dài hạn 5 năm tới; gom trong ~2 năm); 10-01 TĂNG (không nói hạn); 10-13 TĂNG (Theo chu kỳ halving (chỉ là 'nếu'): đáy khoảng T11-12/2026, ); 10-27 TĂNG (Khoảng giữa năm sau hoặc trong năm 2027: thị trường quay đầu); 10-28 TĂNG (Dài hạn / mùa tới (BTC khoảng x3 là hết sức)).
- **Pha theo thời gian (lời họ)**:

| Tháng | Họ nói pha nào | Trích |
|---|---|---|

## A2. Thứ Hai: đọc lại nến tuần, đặt view cho cả tuần

- **Tình huống**: buổi đầu tuần, nến tuần vừa đóng (7:00 sáng thứ Hai giờ VN), hoặc cuối tuần thị trường đứng.
- **Người đó nhìn/kiểm**: nến tuần đóng ở đâu, râu đã test chưa, vị trí so với MA34/89/200 tuần và Fibo tuần; cuối tuần đứng thì "reset" view.
- **Kết luận + hành động**: view tuần dùng cho cả tuần; giữa tuần chỉ thu ngắn lại, không đổi view đầu tuần.
- **Nến D1 thứ Hai** (đọc lại 180 buổi, 8 trong 21 lô ghi): xanh hay đỏ đều KHÔNG tự đổi view — thứ Bảy, Chủ nhật, thứ
  Hai hay đi chung một sóng, thứ Hai "hay lừa". Nến thứ Hai xanh → phòng thủ (không đuổi long, không giữ lệnh ngắn qua
  đêm thứ Hai), view tuần giữ nguyên. Đầu tuần đang hồi (H4 đáy cao dần) trong tuần trống tin → chưa short tới thứ Ba /
  thứ Tư, trừ khi giá chạm đích hồi hoặc H4 đóng thủng mốc. Ngoại lệ được tính: nến thứ Hai thân lớn bị từ chối đúng
  kháng cự + Fibo → dùng làm căn cứ D1 như nến thường; nến TUẦN vừa đóng xanh trên mốc → khung nhỏ hạn chế short.
- **Tần suất**: buổi thứ Hai có nhắc khung/nến tuần 36/36 = 100% (ngày khác 97/144 = 67%); buổi đầu mỗi tuần 42/43 = 98%. Hướng H4 thứ Hai so với view trước (nhãn): GIỮ 29/36 = 81%. [đo] GIU_LAT: thứ Hai GIỮ 81%, LẬT 7/36 = 19% (nền 24%). Lần đổi hướng view W1 rơi vào buổi đầu tuần: 19/33 = 58%.
## A3. Đầu tháng: đọc nến tháng

- **Tình huống**: buổi đầu tháng (nến tháng vừa đóng).
- **Người đó nhìn/kiểm**: nến tháng xanh/đỏ, là "nến mua" hay "nến bán" (râu, giá mở/đóng), so với nến tháng trước.
- **Kết luận + hành động**: nến tháng xác nhận hoặc tăng độ tin cho view trung hạn ("giúp tăng tỉ lệ chính xác của view").
- **Tần suất**: buổi đầu tháng có nói nến/khung tháng 7/10 = 70%; tổng số buổi nhắc nến tháng 18. [đo] Buổi đầu tháng: GIỮ 78% (n = 9, ít mẫu).
## A4. View trung hạn D1/W1 bền bao lâu

- **Tình huống**: đã nêu view khung ngày (D1) hoặc khung tuần (W1).
- **Người đó nhìn/kiểm**: cấu trúc khung lớn có đổi chưa; view có hạn dùng ("đến thứ ba tuần sau").
- **Kết luận + hành động**: view H4 thay theo từng cây nến; view tuần giữ đến khi cấu trúc khung lớn đổi.
- **Tần suất** (nhãn, đợt = các buổi liền nhau cùng hướng, chỉ tính buổi có nói khung đó):
  - D1: 166 buổi, 66 đợt; một đợt kéo dài trung vị **3 ngày** (2 buổi), dài nhất 28 ngày. Hướng: GIAM 73, TANG 71, PHAN_VAN 22.
  - W1: 122 buổi, 34 đợt; trung vị **6 ngày**, dài nhất 55 ngày. Hướng: GIAM 94, TANG 19, PHAN_VAN 9.
  - Dài hạn (M1): 119 buổi, 21 đợt; trung vị 5 ngày, dài nhất 84 ngày.
  - [đo] GIU_LAT §7 (đích cùng hướng view, tính bằng râu H4, ≤ 60 ngày, trước khi họ bỏ view): D1 chạm 36/105 = 34%, thời gian tới đích trung vị 2.5 ngày; W1 chạm 14/68 = 21%, thời gian tới đích trung vị 15.4 ngày.
## A5. Khi nào đổi view lớn (D1/W1/chu kỳ)

- **Tình huống**: nến tuần/ngày đóng qua mốc lớn; giá chạm đích lớn đã nêu từ lâu; nến tuần "khổng lồ".
- **Người đó nhìn/kiểm**: nến ĐÓNG (tuần/ngày) qua vùng cản/hỗ trợ lớn; đích lớn đã đủ chưa; tâm lý đám đông (F&G).
- **Kết luận + hành động**: đổi view khung lớn, nói rõ "đừng cản tàu" hoặc "đừng short nữa"; mốc hết downtrend họ nêu bằng một mức giá đóng nến (93–95k rồi 100k).
- **Tần suất**: view D1 đổi hướng 65 lần, W1 33 lần (nhãn). Buổi họ tự nói "đổi" có lý do khung lớn (nến tuần/ngày): 27/39 = 69%; có lý do đầu tuần/tháng: 17/39 = 44%; có lý do chạm đích: 16/39 = 41%.
---

# B. GIỮ / LẬT VIEW H4

[đo] Tóm tắt GIU_LAT:
- Giữ view (so với hướng gần nhất): **128/179 = 72%** buổi (học 76%, kiểm 65%); LẬT 24%, sang PV 4%.
- LẬT mạnh nhất khi: Giá đi ngược view ≥ 2% từ C buổi trước (61% vs 19%); Lúc C giá vẫn ở bên kia mốc sai (59% vs 20%); Giá H4 ngoài dải EMA34 phía SAI view (52% vs 16%).
- Hay BỎ QUA (LẬT không cao hơn nền): Giá D1 sai phía EMA200 (giữ 75%, n 106); Giá D1 sai phía EMA89 (giữ 76%, n 104); Râu chạm đích CHẶNG KẾ TIẾP buổi trước (giữ 73%, n 90).
- Mốc sai của chính họ bị phá mà vẫn GIỮ đa số: Râu chạm/qua mốc sai buổi trước (chưa cần đóng) (giữ 61%, n 33); ≥ 1 nến H4 ĐÓNG qua mốc sai buổi trước (giữ 58%, n 24); Đóng qua mốc sai ĐÚNG khung + số nến họ nói (giữ 55%, n 22).
- Bộ luật khoá (chọn trên học, K = 0): (không luật — giữ view).
- Ngoài mẫu (kiểm T7–T10, 77 buổi): bộ luật 50/77 = 65% · giữ view 65% · luôn GIẢM 64% · từ trên xuống 61%.

## B1. Mặc định: GIỮ view của buổi trước

- **Tình huống**: buổi mới; chưa có nến đóng qua mốc sai; giá đi trong kịch bản.
- **Người đó nhìn/kiểm**: plan hôm qua đã bị tác động chưa; khung lớn có gì thay đổi không.
- **Kết luận + hành động**: nhắc lại plan và vùng giá cũ; "không có thay đổi gì nhiều".
- **Tần suất**: nhãn (hướng cuối buổi so với view): GIỮ 128/179 = 72%, LẬT 43/179 = 24%, PV 8/179 = 4%. Tự nói: "giữ" 141/180 = 78%, "đổi" 39/180 = 22%. Lý do họ nêu khi GIỮ: khung lớn 100/141 = 71%, nến đóng/chưa gãy 94/141 = 67%, râu/quét/fake 65/141 = 46%, đúng kịch bản 43/141 = 30%. [đo] Giữ view (so với hướng gần nhất): **128/179 = 72%** buổi (học 76%, kiểm 65%); LẬT 24%, sang PV 4%
## B2. Râu quét qua mốc, nến chưa đóng → GIỮ (gọi là quét / fake out / trap)

- **Tình huống**: râu nến chạm hoặc vượt mốc sai, hoặc có nhịp ngược ngắn, nhưng thân nến chưa đóng qua.
- **Người đó nhìn/kiểm**: giá ĐÓNG ở đâu (không tính râu); có rút chân không; nhịp đó có phải để quét thanh khoản/SL của phe FOMO.
- **Kết luận + hành động**: giữ view, gọi nhịp ngược là "quét", "fake out", "trap", "chỉ là hồi"; không đổi lệnh.
- **Tần suất**: [đo] râu chạm/qua mốc sai buổi trước: 33 buổi → GIỮ 61%, LẬT 13/33 = 39% (khi không có râu qua mốc: LẬT 20%) → râu qua mốc làm họ lật nhiều hơn, nhưng đa số lần vẫn GIỮ. Nhãn: buổi có lời gạt nhịp ngược là quét/fake/trap/hồi 143/180 = 79%; buổi tự nói GIỮ vì râu/quét/fake 65/141 = 46%.
## B3. Nến H4/D1 ĐÓNG qua mốc sai → điều kiện CẦN (thoát lệnh); đổi nhãn khi đủ hội tụ (B11)

- **Tình huống**: nến đóng qua mốc họ đã báo trước, đúng khung và số nến họ nói.
- **Người đó nhìn/kiểm**: giá đóng của nến H4 (D1 cho view ngày); 1 cây hay 2 cây liền nhau.
- **Kết luận + hành động**: kích hoạt nhánh đã nói trước ("đóng dưới X thì short, trên Y thì long"); bỏ lệnh cũ. Bỏ lệnh ≠ đổi nhãn: hơn nửa số lần nến đóng qua mốc họ vẫn GIỮ hướng — xác định mốc thuộc tầng nào ở B11 trước khi đổi nhãn; ngược khung tuần thì xem thêm B12.
- **Tần suất**: [đo] ≥ 1 nến H4 đóng qua mốc sai: 24 buổi → LẬT 10/24 = 42%; đóng đúng khung + số nến họ nói: LẬT 10/22 = 45%; nến D1 đóng qua: LẬT 8/19 = 42%; lúc lên live giá vẫn ở bên kia mốc: LẬT 10/17 = 59% (khi không có nến đóng qua: LẬT 21%). Kể cả khi nến H4 đã đóng qua mốc, họ vẫn GIỮ hướng 58% số buổi. Nhãn: buổi có câu "nếu/khi nến đóng … thì …" 147/180 = 82%; buổi nói "hai cây H4 / cặp H4" 18.
## B4. Giá chạy xa ngược view / H4 nằm sai phía MA → LẬT

- **Tình huống**: giá đi ngược view mạnh từ buổi trước; H4 nằm ngoài dải EMA34 phía ngược view hoặc sai phía EMA89.
- **Người đó nhìn/kiểm**: vị trí giá so với MA34/89 trên H4 (luật chọn phe của họ).
- **Kết luận + hành động**: giá trên MA34 và MA89 thì không short; dưới thì không long.
- **Tần suất**: [đo] H4 ngoài dải EMA34 phía sai view: 40 buổi → LẬT 21/40 = 52% (không có: 16%); H4 sai phía EMA89: LẬT 22/59 = 37%; giá đi ngược view ≥ 2%: LẬT 14/23 = 61%. Ngược lại, giá D1 sai phía EMA89/EMA200 thì họ vẫn GIỮ 76% / 75% → quyết định hướng H4 dựa vào MA trên H4, không phải D1.
## B5. Một cây nến lớn / nhấn chìm ngược view → LẬT hoặc bỏ lệnh

- **Tình huống**: một cây H4 thân lớn (thường kèm volume) hoặc cây D1 nhấn chìm, ngược hướng view.
- **Người đó nhìn/kiểm**: cây nến đóng ở vị trí nhạy (Fibo, MA); lực của nến; nến đó có xóa nỗ lực mấy ngày trước không.
- **Kết luận + hành động**: "một cây nến làm thay đổi cấu trúc" → bỏ lệnh theo view cũ, đổi hoặc chuyển sang nhập nhằng.
- **Tần suất**: [đo] H4 thân ≥ 1,5 ATR ngược view: 30 buổi → LẬT 13/30 = 43% (không có: 20%); có volume ≥ 1,5 × TB20: LẬT 10/24 = 42%; D1 nhấn chìm ngược view: LẬT 7/20 = 35%. Lý do "nến lớn/lực/volume" khi họ tự nói đổi: 14/39 = 36%.
## B6. Nến D1 hôm qua đóng ngược màu view

- **Tình huống**: nến ngày gần nhất đóng màu ngược hướng view (nhất là cây đỏ đầu tiên sau chuỗi tăng).
- **Người đó nhìn/kiểm**: màu nến ngày hôm trước; vị trí đóng (đã chạm đích chưa).
- **Kết luận + hành động**: không đánh ngược màu nến ngày hôm trước. Nếu nến đỏ xuất hiện ngay sau khi đã chạm đích thì coi là điều chỉnh bình thường, view giữ.
- **Tần suất**: [đo] nến D1 gần nhất ngược màu view: 82 buổi → LẬT 25/82 = 30% (không có: 19%).
## B7. Trendline bị nến đóng phá → đi theo hướng phá

- **Tình huống**: nến H4 đóng vượt trendline / cạnh tam giác / kênh giá.
- **Người đó nhìn/kiểm**: nến đóng (không phải râu) qua trendline; trendline được test nhiều lần chưa; có cây H4 thứ hai không.
- **Kết luận + hành động**: ngừng đánh ngược hướng phá; chưa có nến đóng qua thì coi là chưa phá.
- **Tần suất**: [đo] trendline chính (H4/D1) bị nến H4 đóng phá NGƯỢC view giữa 2 buổi: 28 buổi → LẬT 12/28 = 43% (không có: 21%); bị phá THEO view: GIỮ 84%. Nhãn: trendline nêu ở 139 buổi (254 lần); "vừa phá" 55 lần; hướng họ rút ra từ lần phá trùng hướng H4 cuối buổi 30/47 = 64%.
## B8. Giá chạm đích ("xong việc") → hành động với lệnh; view thường GIỮ

- **Tình huống**: râu chạm đích chính hoặc đích chặng đã nói.
- **Người đó nhìn/kiểm**: lệnh đang có; nến tại đích (có nến đóng ngược không); tâm lý (F&G).
- **Kết luận + hành động**: "có target thì phải có hành động" → chốt; view chỉ đổi khi có thêm nến đóng ngược ngay tại đích (cây D1 đỏ đầu tiên, H1 gãy).
- **Tần suất**: [đo] râu chạm đích chính: 41 buổi → GIỮ 71%, LẬT 10/41 = 24% (không chạm: 25%); chạm đích chặng kế tiếp: 90 buổi → GIỮ 73%, LẬT 20/90 = 22% (không chạm: 22%) → chạm đích không làm họ lật nhiều hơn. Nhãn: lý do "chạm đích" khi tự nói GIỮ 50/141 = 35%, khi ĐỔI 16/39 = 41%.
## B9. PHÂN VÂN thật sự

- **Tình huống**: giá kẹt giữa hai mốc công tắc, đi ngang chờ phá; thường sát tin lớn (CPI, FOMC); MA chụm.
- **Người đó nhìn/kiểm**: hai mốc: "đóng dưới X thì short, trên Y thì long, ở giữa ngồi im"; giờ tin.
- **Kết luận + hành động**: không chọn phe, không vào lệnh, chờ nến phá. Đứng ngoài vì giá lưng chừng KHÔNG phải phân vân: hướng vẫn giữ.
- **Tần suất**: [đo] GIU_LAT §5: 8 buổi PHÂN VÂN / 180 buổi có nhãn (học 1, kiểm 7). PV đến từ view GIẢM là chủ yếu (Buổi PV đến từ TĂNG 0, GIẢM 7, PHÂN VÂN 1; buổi sau PV đi về TĂNG 1, GIẢM 6, PHÂN VÂN 1). Ngày thứ Hai: 0/8 = 0% PV (buổi có hướng 36/172 = 21%). Trong cửa sổ FOMC: PV 3/8 = 38% so với buổi có hướng 25/172 = 15%. Giá H4 trong dải EMA34: PV 3/8 = 38% so với 30/172 = 17%; EMA34/89/200 H4 chụm: PV 2/8 = 25% so với 11/172 = 6%. Nhãn `hoc_v5`: cuối buổi PV 8/180 = 4%; đứng ngoài (mọi lý do) 110/180 = 61%.
## B10. Đổi ý giữa buổi

- **Tình huống**: cây H4 11:00 (giờ VN) đóng ngay trong lúc live, hoặc giá quét qua SL lệnh đang giữ.
- **Người đó nhìn/kiểm**: giá đóng cây H4 vừa xong so với mốc đã nói đầu buổi.
- **Kết luận + hành động**: đổi hướng ngay trên live, bỏ lệnh cũ.
- **Tần suất**: nhãn 8/180 = 4%; [đo] Đổi giữa buổi (đầu buổi ≠ cuối buổi): 9/179 = 5%.
## B11. Thang ba tầng: thoát lệnh ≠ lật view

- **Tình huống**: một mốc ngược view đang giữ bị nến đóng qua, hoặc SL của lệnh bị quét.
- **Người đó nhìn/kiểm**: mốc đó thuộc tầng nào —
  1. **Mốc lệnh / mốc phụ**: SL lệnh lướt, hỗ trợ–kháng cự ngắn hạn, mốc H1/M15, một cây H4 đóng qua mốc không phải đỉnh/đáy cấu trúc.
  2. **Mốc cấu trúc của chính khung**: đỉnh/đáy H4–D1 gần nhất mà xu hướng đang dựa vào, đáy/đỉnh vùng tích lũy, Fibo 0.618 của nhịp vừa chạy.
  3. **Mốc xu hướng lớn**: mốc tuần đã nêu (nến TUẦN đóng qua).
- **Kết luận + hành động**:
  - Tầng 1 → THOÁT / ngừng lệnh theo hướng cũ ("đừng giữ lệnh short nào nữa", "thôi đừng có sell nữa"), không vào lại ngay, chờ setup mới; **nhãn GIỮ**.
  - Tầng 2 → đổi nhãn khung đó khi nến ĐÓNG qua **và** có ≥ 2 thứ gãy cùng lúc: trendline/kênh, cụm EMA bị đóng qua, cây nến chất lượng (nhấn chìm, thân dài, volume vượt), nến D1 đóng xác nhận. Một cây chưa đủ; nến D1 kế tiếp ngược màu = "ngày quan sát", chưa lật. Sau khi đổi: chờ hồi / test lại để vào theo hướng mới, không đuổi.
  - Tầng 3 → chỉ nến tuần đóng qua mới đổi view W1; vọt nhanh rồi quay về không tính. Nến D1/H4 đóng qua mốc ngược W1 nhiều khi chỉ là "trung hòa" (thôi view cũ), chưa phải đổi phe (B12).
  - Trả lời ghi rõ mốc vừa bị phá thuộc tầng nào.
- **Tần suất**: [đọc lại 180 buổi — bảng "ca mốc bị phá" do 21 subagent rút từ transcript, phân loại tự động theo từ khoá nên là ước lượng] 373 ca mốc / vùng / trendline bị phá hoặc bị quét: GIỮ 268 = 72%, LẬT 62 = 17%, lẫn 43. Râu quét: GIỮ 69 / LẬT 3. Nến H4 đóng qua: GIỮ 20 / LẬT 15. Nến D1 đóng qua: GIỮ 15 / LẬT 5. Nến tuần đóng qua: GIỮ 6 / LẬT 0. Phần lớn ca "LẬT" là thoát lệnh hoặc điều kiện nêu trước; ca đổi nhãn thật đều có ≥ 2 thứ gãy cùng lúc.
## B12. Sóng hồi ngược khung tuần: "hồi là hồi chứ không phải tăng"

- **Tình huống**: W1 (thường cả D1) đang GIẢM; giá bật mạnh từ hỗ trợ, H4 đóng lên trên dải EMA34 / EMA89, có khi phá trendline H4 hoặc "phá cấu trúc tuần". Đối xứng khi W1 TĂNG mà giá điều chỉnh sâu.
- **Người đó nhìn/kiểm**: (1) sóng hồi đã chạm kháng cự khung lớn chưa (EMA34 W1, EMA200 D1, Fibo 0.5–0.618 nhịp giảm, cạnh kênh/cờ giảm, đỉnh cũ đổi vai); (2) H4 đã ĐÓNG qua đỉnh H4 gần nhất **và** cụm EMA chưa; (3) D1 đã có đáy sau cao hơn **và** đỉnh sau cao hơn chưa; (4) nến D1 / tuần đã đóng qua cản họ nêu chưa.
- **Kết luận + hành động**:
  - Chưa có (2) và (3), giá chỉ bật lên hoặc chạm cản → nhãn vẫn **GIẢM** ("nhịp hồi", "hồi để short"): không short đuổi ở giữa, không long ngược, chờ hồi lên cản để short, tự đặt trần hồi.
  - Đã có (2) và (3), giá chưa tới cản khung lớn, đích hồi phía trên còn → **TĂNG (hồi kỹ thuật)** (NHAP_VAI §4.1): "không short", chỉ tìm long khi về hỗ trợ.
  - Đã chạm cản khung lớn mà chưa có (4) → nhãn quay về **GIẢM** (đích hồi xong = vùng short trung hạn).
  - Nến D1/H4 đóng qua mốc họ nêu → thường chỉ "trung hòa" (thôi view giảm); đổi view W1 cần nến tuần đóng qua mốc tuần (B11 tầng 3).
- **Tần suất**: bài thi v3 (đáp án v2): 14 buổi người đó GIẢM mà bot TĂNG — 12 trong 14 buổi đó là mốc sai đã bị chạm thật, người đó không đổi ("hồi để short") (`thi/BAO_CAO_XU_LY_P0.md` §3). [đo, `hoc_v5/giu_lat/dac_trung_moi.csv`, 172 buổi có hướng] View buổi trước GIẢM mà H4 đóng trên dải EMA34 + EMA89: trong 19 buổi như vậy người đó vẫn GIẢM 11, TĂNG 8 → lật chỉ vì EMA H4 thì đúng 42%, giữ view đúng 58%. EMA H4 đòi lật NGƯỢC pha tuần: họ giữ 13 trong 24 lần; đòi lật THUẬN pha tuần: họ lật 7 trong 9 lần. Chưa có luật cơ học nào (EMA, cấu trúc fractal H4/D1, vị trí so EMA34 tuần) tách được hai nhóm ổn định qua cả hai giai đoạn học / kiểm → điều kiện (1)–(4) phải đọc bằng mắt theo cách người đó.
---

# C. TIN TỨC, FED & DỮ LIỆU NGOÀI CHART (vàng, gap CME, USDT.D / BTC.D, phe đông)

Tin họ dùng (nhãn `tin_tuc`): 577 lời ở 176/180 = 98% buổi. Fed/FOMC/lãi suất 134, CPI 43, PPI 18, NFP 28, PCE/GDP 26, chiến sự 52, Trump/thuế 18, hack 7, ETF 4, khác 247.

## C1. Tin lớn sắp ra (trong ngày / 24h tới)

- **Tình huống**: CPI, PPI, NFP, PCE, FOMC ra tối nay hoặc ngày mai.
- **Người đó nhìn/kiểm**: lịch tin đỏ USD, giờ ra tin; giá đang chạy trước tin ra sao.
- **Kết luận + hành động**: né khung giờ tin (trước tin khoảng 1 tiếng đến sau tin 4–8 tiếng), không giữ lệnh qua tin, đánh nhẹ hoặc đứng ngoài; hướng H4 không đổi vì tin sắp ra.
- **Tần suất**: nhãn: tin lớn nói TRƯỚC khi ra 161 lời, trong đó dặn né/thận trọng/đứng ngoài 52; buổi có dặn né tin 80/176 = 45% số buổi có nói tin. [đo] có tin lớn trong 24h sau buổi: LẬT 6/24 = 25% (≈ nền 24%); buổi trước dặn chờ/né tin: buổi sau LẬT 12/70 = 17%.
## C2. Đọc đường giá TRƯỚC tin để đoán SAU tin

- **Tình huống**: vài ngày trước tin lớn, nhất là FOMC/CPI.
- **Người đó nhìn/kiểm**: trước tin giá đã tăng, đi ngang hay giảm.
- **Kết luận + hành động**: trước tin chạy hướng nào thì sau tin hay chạy ngược lại; trước tin đi ngang thì khoảng 12 tiếng sau tin mới chạy; giá tăng trước tin thì thận trọng vì dễ bị "lấy cớ" để xả.
- **Tin đỏ khi giá kẹt dưới cản lớn** (đọc lại 180 buổi; nêu rõ từ [10-01], 2 tin đỏ liền nhau cho cùng một kiểu): giá
  hay chạy trước tin; tin ra quét lên qua cản vài trăm giá (quét SL phe bán) rồi đảo xuống mạnh trong 1–2 nến H4, kể cả
  khi tin "tốt". Cây quét là râu → không đổi view theo chiều tin.
- **Tần suất**: nhãn: 16 buổi nói rõ kiểu "trước tin … sau tin …"; tin lớn kèm dự hướng ("ra X thì giá Y") 26 lời.
## C3. Tin đã ra: tin là "cái cớ", GIỮ view

- **Tình huống**: sáng hôm sau một tin lớn.
- **Người đó nhìn/kiểm**: giá phản ứng thế nào, có phá cấu trúc không (tin xấu mà giá vẫn giữ = lực mua tốt).
- **Kết luận + hành động**: tin chỉ tác động 1–2 tiếng rồi giá trở về xu hướng; giữ view. Chỉ đổi khi giá phản ứng tạo cấu trúc mới tại vùng kỹ thuật (vd CPI 11/06).
- **Tần suất**: [đo] tin lớn ra giữa 2 buổi: 26 buổi → GIỮ 81%, LẬT 4/26 = 15% (không có tin giữa 2 buổi: LẬT 25%). Nhãn: buổi nói tin là "cái cớ" / "hợp lý hóa đường giá" / "cho vui" 36.
## C4. Đọc Fed theo KỲ TỚI + xác suất

- **Tình huống**: trước/sau mỗi kỳ FOMC; khi CPI/PPI/PCE vừa ra.
- **Người đó nhìn/kiểm**: xác suất giữ/tăng/giảm lãi suất ở kỳ họp KẾ TIẾP (họ xem chủ yếu trên Investing/CME FedWatch; nhãn ghi nguồn "fedwatch" 8 lần; Polymarket chỉ nhắc 1 lần, 29/07 — ví dụ dưới); lộ trình Fed đã nói; số liệu lạm phát.
- **Kết luận + hành động**: kết quả kỳ hiện tại ít ý nghĩa nếu kỳ sau đã được định giá tăng; xác suất tăng cao → "thị trường sợ", "còn tâm trí đâu mà mua" → không có lực tăng; xác suất 30–60% thì "còn sai được", ~90% là "căng".
- **Tần suất**: nhãn: 134 lời về Fed; nói về kỳ tới / xác suất ở 55 buổi; [đo] GIU_LAT: Nhắc Polymarket / xác suất lãi suất: 21 lời ở 18 buổi. [đo] GIU_LAT §8 (Polymarket dùng làm thước đo thay cho Investing): P(tăng) kỳ tới > 70%: 6 buổi, H4 GIẢM 100%; 30–70%: 37 buổi, GIẢM 65%; < 30%: 134 buổi, GIẢM 49%. Kỳ gần nhất có phiếu muốn TĂNG: GIẢM 72%; kỳ gần nhất Fed TĂNG: GIẢM 70%.
| Lúc | Lời người đó | [đo] Polymarket cùng lúc |
|---|---|---|
| 30/10 sáng | BTC về ~76–77k (tin hack Binance chồng lên — xem C6) | kỳ 12: tăng ~72% |

  Hướng H4 cuối buổi của họ (nhãn) 26/10 → 30/10: 10-26 GIAM · 10-27 GIAM · 10-28 GIAM · 10-29 đêm GIAM · 10-29 GIAM · 10-30 GIAM. Giá BTC lúc nói: 10-26 79500 · 10-27 80200 · 10-28 81000 · 10-29 81000 · 10-29 79500 · 10-30 77000.

> **Nguồn khác — chỉ để GIẢI THÍCH nguyên do, KHÔNG phải người hình mẫu** (kênh @doantoancoin, `transcripts/khac/doantoancoin/NGUYEN_DO.md`; phụ đề không có mốc giờ): lãi suất tăng/giữ cao → thanh khoản thu hẹp, người vay phải bán tài sản, "Cá mập không dám gom hàng khi lãi suất sắp tăng vì làn sóng bán tháo của nhỏ lẻ sẽ đổ tới" ([01/09](https://www.youtube.com/watch?v=BJGUNjteHZY)); Fed giữ nguyên ở kỳ này nhưng kỳ sau vẫn tăng thì "giữ nguyên là trung lập: như án tử đổi thành chung thân" ([12/09](https://www.youtube.com/watch?v=Ac3cxiYEgMI)). Người hình mẫu FAM nói cùng chiều ở 17/09 (dòng tiền quay về trái phiếu, tiền gửi) và 29/10 ("làm sao đầu tư, làm sao thị trường tăng được").

## C5. Đêm FOMC: kết quả → hành động định sẵn

- **Tình huống**: live đêm ra quyết định lãi suất (khoảng 1:00 sáng giờ VN).
- **Người đó nhìn/kiểm**: con số Fed công bố so với 3 nhánh đã định trước; quan điểm Fed "diều hâu hay bồ câu".
- **Kết luận + hành động**: giữ nguyên → long market; tăng 50 điểm → đánh xuống không cần nghĩ; tăng 25 điểm → "đấu trí" (khoảng 70% xấu). Tăng 25 điểm là tin xấu trung hạn. Trước giờ tin thì giữ an toàn, không giữ lệnh qua tin (C1).
- **Tần suất**: [đo] trong cửa sổ FOMC (≤ 72h trước / ≤ 24h sau): 28 buổi → GIỮ 82%, LẬT 2/28 = 7% (ngoài cửa sổ: LẬT 27%); hướng H4 trong cửa sổ: GIẢM 64%.
## C6. Tin khác: chiến sự, Trump, hack, chủ tịch Fed mới

- **Tình huống**: tin địa chính trị (Mỹ–Iran), phát biểu Trump, sàn bị hack, chủ tịch Fed phát biểu.
- **Người đó nhìn/kiểm**: giá phản ứng có giữ được không; tin có trùng vùng kỹ thuật không; thanh khoản sau tin.
- **Kết luận + hành động**: tin xấu mà giá vẫn hồi nhanh → lực mua tốt, thôi short; tin trùng vùng kỹ thuật thì "mọi thứ tự động khớp"; tin không dự đoán được (hack) thì không đoán, nhìn áp lực thanh khoản; lúc chủ tịch Fed phát biểu thì đứng ngoài.
- **Tần suất**: nhãn: chiến sự 52 lời, Trump/thuế 18, hack 7, ETF 4.
## C7. Vàng / dầu ↔ BTC: quan hệ đổi theo giai đoạn, chỉ để HOÃN

- **Tình huống**: vàng (bạc, dầu) đang tăng mạnh, gãy cấu trúc, hoặc đi ngược BTC.
- **Người đó nhìn/kiểm**: vàng H4 so MA / cấu trúc; dầu có "ngóc lên" không; câu họ nói gần nhất về quan hệ vàng–BTC.
- **Kết luận + hành động**: dùng để lường rủi ro và HOÃN lệnh BTC (khoan long, khoan short); không đổi hướng BTC. Chiều
  quan hệ theo câu họ nói GẦN NHẤT trước T (có giai đoạn cùng chiều, có giai đoạn ngược chiều, có lúc nói không liên quan).
  Vàng / dầu đi ngang → bỏ qua.
- **Tần suất**: [đọc lại 180 buổi] 14/21 lô có nhắc vàng / dầu khi nhận định BTC; 5 lô ghi rõ trái luật cũ "vàng tăng →
  cấm GIẢM BTC" (vàng tăng mà BTC vẫn giảm, họ vẫn giữ GIẢM); chỉ 1 lô (cuối tháng 6 – đầu tháng 7) thấy họ dùng vàng
  làm một lý do đổi hướng BTC.
## C8. Gap CME: đích / nam châm và lý do HOÃN — không dùng chọn hướng

- **Tình huống**: còn gap CME chưa lấp gần giá (hồ sơ mục 7: gap chưa lấp hai phía, phần đã lấp, gap vừa lấp xong).
- **Người đó nhìn/kiểm**: chart CME (không phải chart sàn); gap chỉ coi là lấp khi nến / râu đi HẾT vùng — chạm một phần
  là chưa; gap nhỏ bỏ qua; thị trường "hay lấp gap hai lần" (lần đầu chạm mép, lần sau mới lấp hẳn); lấp xong thì xoá.
- **Kết luận + hành động**:
  - Còn gap phía trên → không short swing sớm, ăn bớt short; còn gap phía dưới → không long FOMO, chờ về gap + nến rồi
    mới long. Gap phía đó vừa lấp xong → "xong việc", hết một động lực theo phía đó; không tự động đảo hướng.
  - Gap là chỗ đặt TP (trước mép gap) và đích hồi phụ khi trùng Fibo / hỗ trợ; không dùng để chọn entry, không đổi nhãn
    H4 chỉ vì gap. Gap không có hạn lấp ("khi nào lấp thì hơi khó nói") → không gắn hạn ngày.
  - Từ [05-11]: người đó nói thẳng không dựa vào gap để đánh giá xu hướng; gap chỉ còn là nam châm / lý do phụ.
  - Từ [08-25]: CME mở gần như liên tục → "giảm mức độ uy tín của gap"; gap cũ còn treo vẫn được nêu là "thêm một lý do"
    cho nhịp kéo lên.
- **Tần suất**: [đọc lại 180 buổi] 10 trong 21 lô nhắc gap; không lô nào ghi người đó đổi nhãn H4 chỉ vì gap — khi gap
  góp vào nhãn luôn có căn cứ giá đi kèm. [đo] hồ sơ: gap = giá đóng trước kỳ nghỉ CME > 3 giờ so với giá mở sau, gốc
  ≥ 0,5%; lấp dần theo râu.
## C9. USDT.D / BTC.D: cảnh báo cho BTC, bộ lọc cho altcoin — không tự đổi hướng BTC

- **Tình huống**: USDT.D hay BTC.D (DOM) tăng mạnh, chạm hỗ trợ / kháng cự của chính nó, phá trendline (hồ sơ mục 7:
  proxy CMC theo ngày).
- **Người đó nhìn/kiểm**: USDT.D H4 / D1 như một chart riêng — MA34 / MA89, trendline, hai đáy / vai đầu vai, đích Fibo
  của nó; USDT.D "phản chiếu ngược" BTC. BTC.D chủ yếu để chọn có đánh altcoin hay không.
- **Kết luận + hành động**:
  - USDT.D tăng / phá lên / chạm hỗ trợ cứng rồi bật → cảnh báo BTC (hạn chế long, thêm lý do giữ GIẢM); USDT.D gãy
    xuống / bị từ chối ở cản của nó → động lực cho nhịp hồi BTC (không short đuổi, chỗ chốt short). Đang test MA mà chưa
    đóng qua = chưa tính là gãy.
  - BTC.D + USDT.D cùng tăng → altcoin xấu, không long altcoin. BTC tăng + BTC.D tăng + USDT.D đứng = tiền rút từ altcoin
    đẩy BTC → nhịp tăng BTC không bền, không đuổi long.
  - Cả hai chỉ xác nhận / cảnh báo, đứng SAU cấu trúc giá BTC: không đổi nhãn H4 một mình; BTC đã rõ xu hướng thì "các
    chỉ số không có ý nghĩa".
  - Hồ sơ là proxy CMC (mức % lệch chart TradingView người đó xem) → đọc hướng / vị trí so EMA / đỉnh đáy gần; không so
    thẳng mức % họ nêu. "Hướng" = mấy ngày gần nhất (dòng "10 ngày" của hồ sơ), không lấy mức đổi 30 ngày: USDT.D đang
    nhích xuống → thị trường có nhịp hồi (thường chỉ đủ cho BTC hồi kỹ thuật), không phải tín hiệu tăng.
- **Tần suất**: [đọc lại 180 buổi] 17 trong 21 lô nhắc USDT.D / BTC.D; các lô đều ghi tác động lên hướng BTC là phụ (đi
  cùng cấu trúc giá), chủ yếu lọc hành động và altcoin.
## C10. Phe đông (Hyblock delta, heatmap thanh lý): chỉ HOÃN lệnh — hồ sơ KHÔNG có dữ liệu này

- **Tình huống**: người đó xem delta cộng dồn Hyblock ("hai block"), heatmap thanh lý Coinglass, OI long / short.
- **Người đó nhìn/kiểm**: phe nào đông (đỏ = short dày), cụm thanh lý dày phía nào sát giá, cụm mới tạo hay cũ; ngưỡng
  "lớn" co giãn theo mặt bằng giá.
- **Kết luận + hành động**:
  - Short đông / cụm thanh lý short dày phía trên → "không short", chờ quét lên rồi mới short; nhãn vẫn GIẢM — "không
    short" không có nghĩa là long. Long đông / SL long chồng dưới đáy → không long, chờ quét xuống.
  - Cụm dày phía trên khi cấu trúc đang giảm = mồi dụ buy; "có tường không làm thay đổi cấu trúc thị trường". Phe đông
    không chắc bị quét ngay: đi ngang cũng là cách tiêu thanh khoản.
  - Khối lượng nhỏ, cụm mới tạo, giá quét hai biên → bỏ qua dữ liệu này.
  - Bot KHÔNG có dữ liệu này → ghi "không có dữ liệu Hyblock / heatmap"; không suy ra phe đông từ giá, không biến "không
    short" thành TĂNG.
- **Tần suất**: [đọc lại 180 buổi] 19 trong 21 lô nhắc; các lô đều ghi vai trò phụ (hoãn lệnh, chỗ chờ / chốt), không
  thay xu hướng.
---

# D. GIỮ / ĐÓNG LỆNH TRUNG HẠN

Nhãn `giu_dong`: 819 quyết định ở 176 buổi (đóng 430, giữ 238, chốt một phần 123, gồng 27). [đo] Đóng/chốt ở buổi họ đổi view H4 (LẬT/PV): 146/548 = 27% lần đóng; tỉ lệ buổi đổi view trong mọi buổi có `giu_dong`: 28%

## D1. Lệnh short từ đỉnh 124–126k: giữ cả năm, chốt dần

- **Tình huống**: lệnh short mở quanh đỉnh 10/2025, giá đã giảm sâu.
- **Người đó nhìn/kiểm**: view chu kỳ (A1); vùng giá mà "xác định có khả năng là đáy để mua spot".
- **Kết luận + hành động**: đã chốt 90% ở vùng 90–100k, giữ 10% "kỷ niệm", ăn funding; chỉ chốt nốt khi xác định đáy.
- **Tần suất**: nhãn 14 mục / 14 buổi.
## D2. Giá chạm đích / vùng cản đã định → chốt ngay

- **Tình huống**: giá tới TP, đích, MA200 D1, vùng gap đã nói từ trước.
- **Người đó nhìn/kiểm**: đích đã đủ chưa; không đoán sau đó lên hay xuống.
- **Kết luận + hành động**: chốt ngay (kể cả nửa đêm), không tham; "có target thì phải có hành động".
- **Tần suất**: nhãn: đóng/chốt khi chạm đích, cản, đủ lãi 145 mục / 104 buổi. [đo] GIU_LAT §7: trong các lần ĐÓNG, nhóm "chạm / gần TP, đích, vùng cản; đủ lãi" chiếm 271 lần = 64%.
## D3. Lệnh đang lãi, nhiều đích → chốt từng phần theo nấc định trước

- **Tình huống**: lệnh swing/spot lãi, phía trước có nhiều đích.
- **Người đó nhìn/kiểm**: các nấc đích (Fibo, cản), khối lượng ghi sẵn cho mỗi nấc.
- **Kết luận + hành động**: chốt 30% / 30% / 30%, chừa ít cho đích xa; chốt bớt ở vùng cản đầu tiên.
- **Tần suất**: nhãn: 123 mục chốt một phần (123 mục / 84 buổi).
## D4. Lý do vào lệnh mất (nến đóng thủng mốc) → đóng

- **Tình huống**: lệnh swing đang giữ, nến H4/D1 đóng thủng đáy/đỉnh làm SL.
- **Người đó nhìn/kiểm**: nến đóng (không tính râu) qua mốc SL đã đặt từ lúc vào.
- **Kết luận + hành động**: rời lệnh; "vào vì lý do gì ra vì lý do đó".
- **Tần suất**: nhãn: đóng vì thủng/gãy/SL/sai 158 mục / 106 buổi.
## D5. Theo lịch: tin, đêm Chủ nhật, thứ Hai → đóng lệnh ngắn; thứ Bảy–Chủ nhật giữ chung nhịp

- **Tình huống**: sắp có tin; tối Chủ nhật; thứ Hai tăng nóng; thứ Sáu.
- **Người đó nhìn/kiểm**: lịch trong tuần.
- **Kết luận + hành động**: không giữ lệnh từ thứ Hai sang thứ Ba; đêm Chủ nhật đóng hết, reset; thứ Sáu reset tài khoản; thứ Bảy–Chủ nhật chạy chung một nhịp nên giữ qua 2 ngày, xử lý trước khoảng 17h Chủ nhật.
- **Tần suất**: nhãn: đóng vì lịch 41 mục / 38 buổi; giữ vì lịch 9 mục / 8 buổi.
## D6. Spot: giữ phần dài hạn, chốt lướt theo F&G / vùng cản, DCA đều

- **Tình huống**: có spot mua ở vùng thấp; giá hồi lên vùng cản; F&G tăng.
- **Người đó nhìn/kiểm**: F&G (alternative.me) theo thang mùa downtrend; vùng cản D1; plan DCA dài hạn.
- **Kết luận + hành động**: phần lướt: F&G ~20 bớt FOMO, 30 chốt một ít, 50 phải chốt; chạm cản lớn thì chốt gần hết; phần dài hạn không chốt giữa chừng, DCA đều tới giữa 2027.
- **Tần suất**: nhãn: lệnh spot 102 mục / 84 buổi; dùng F&G để giữ/đóng 9 mục / 9 buổi.
## D7. Gồng: chỉ khi SL đã về entry

- **Tình huống**: lệnh đang lãi, muốn để chạy tiếp.
- **Người đó nhìn/kiểm**: SL đã kéo về entry chưa; lực nến khi tới đích.
- **Kết luận + hành động**: chỉ gồng khi SL ở entry; về entry thì cắt hòa; tuyệt đối không gồng lỗ; giữ view, không để sóng ngắn hạn "nuốt" góc nhìn.
- **Tần suất**: nhãn: 27 mục "gồng" (27 mục / 23 buổi).
## D8. Bot lưới short: giữ tới vùng đích, đủ thì chốt

- **Tình huống**: bot lưới short BTC đang chạy (biên rộng).
- **Người đó nhìn/kiểm**: giá về vùng đích dự kiến chưa; lãi đã "đủ" chưa.
- **Kết luận + hành động**: giá càng lên càng nhồi thêm vol vào bot (không mở bot mới); về vùng đích (72–71k) hoặc thấy đủ thì đóng.
- **Tần suất**: nhãn: 13 mục / 12 buổi.