> Lọc theo T = 2026-12-03 15:00 (giờ VN); bỏ 0 dòng có ngày ≥ T (mọi mốc ≥ 2026-12-03; dòng kết quả "Đo:" tính thêm 30 ngày; dòng không ngày mà có mức giá chỉ xuất hiện từ T trở đi cũng bỏ). Ví dụ còn lại đều trước T — không mở bản gốc.

# SỔ TAY BOT V5 — Phần 2: Trendline, nến và volume

> **Đã dùng 180/180 buổi có nhãn** (`hoc_v5/nhan/`, 2026-01-06 → 2026-10-30). Cập nhật lúc **2026-10-31 12:41** (giờ VN).
> Chỉ ghi điều người đó NÓI (có trích, giờ, link) hoặc điều ĐO ĐƯỢC (ảnh chart, hiệu chỉnh máy). Không có luật nào do người viết tự thêm.
> Chỗ người đó nói hai kiểu khác nhau thì ghi cả hai, kèm ngày, để người duyệt quyết định.

## Cách đọc

- Mỗi case gồm: **Tình huống** → **Người đó kẻ/nhìn gì** → **Phá thật / phá giả** → **Kết luận + hành động** → **Tần suất** → **Ví dụ**.
- Ví dụ ghi theo dạng `MM-DD` · khung · [giờ trong video](link) — "trích nguyên văn" · ảnh nếu có. Ảnh nằm ở `so_tay/khung/`.
- **Tần suất** = số buổi có ít nhất một câu khớp (đếm bằng biểu thức chính quy trên mọi trường của nhãn buổi đó), trên tổng 180 buổi. Đây là "người đó có nhắc", không phải "điều đó đúng". Riêng số liệu trendline thì đếm từ trường `trendline` của nhãn (254 lần nhắc trong 139 buổi).
- Nguồn đo bằng máy: `hoc_v5/trendline/CHON.md`, `khop_chi_tiet.tsv`, `tham_chieu_anh.tsv`, `volume_pha.tsv`; mô tả ảnh: `so_tay/ghi_chu/hinh_anh_1..4.md`.

## Tóm tắt một trang

| # | Điều người đó làm | Câu gốc tiêu biểu |
|---|---|---|
| 1 | Kẻ kháng cự giảm từ **râu đỉnh cao nhất qua râu đỉnh thấp hơn**, kéo dài sang phải; kẻ hỗ trợ tăng từ **râu đáy thấp nhất qua các đáy cao dần** (ảnh: 12/39 thời điểm thấy đường thẳng, đều neo râu trừ 2 ngoại lệ — A0) | "đánh dấu những cái điểm phản ứng của giá… đáy nó cứ cao dần" [01-13] |
| 2 | Hay **tắt MA** rồi mới nhìn trendline/mô hình | "tắt cái MA đi thì anh em cũng thấy cái trendline này" [02-27] |
| 3 | **Phá = nến đóng cửa qua đường**, râu không tính | "Break có nghĩa là nến H4 phải đóng cửa vượt qua khỏi trendline" [10-19] |
| 4 | Một cây đóng qua là **điều kiện cần**; cây thứ hai / test lại rồi đi tiếp là **điều kiện đủ** | "một cây H4 đôi khi dính fake, hai cây H4 thì confirm hơn" [10-14] |
| 5 | Phá rồi **về test lại** đường mà giữ được thì tin hướng mới | "break lên và về backtest lại, và tạo đáy sau cao hơn" [02-27] |
| 6 | Không nhảy vào ngay khi vừa chọc qua đường, nhất là khi giá đang đi trong hộp | "áp dụng… trendline breakout là sẽ nhảy vào ngay… là bị nó lừa" [09-29] |
| 7 | Volume dùng để **đọc lực của cây nến**, nhất là khung nhỏ lúc vào lệnh; rất ít khi đem volume ra để xác nhận một cú phá trendline | 6/80 lần báo phá có nhắc volume/lực |
| 8 | Nến xanh volume nhỏ sau nến đỏ volume lớn là **trap** | "cây xanh này bằng khoảng 1/5 volume bán… Cú này là cú trap" [01-30] |
| 9 | Mô hình kèm trendline: **cờ** (đo cột cờ), **vai đầu vai** (đo đỉnh → neckline), **hai đỉnh/đáy**, **tam giác**, **hộp đi ngang → fake out một đầu** | "TP flag 62.309" vẽ trên chart [02-27]; "kiểu gì cũng phải chờ fake out" [09-29] |

---

# A. CÁCH KẺ TRENDLINE

### A0. Bằng chứng ảnh: người đó thật sự kẻ thế nào
Người đó **gần như không nói điểm neo bằng lời** (chỉ 17/254 lần nhắc trendline có kèm giá điểm neo), nên ảnh chart là nguồn chính. Đã đọc ảnh chụp ±10 giây quanh **39 thời điểm** có nhắc trendline (`hoc_v5/trendline/CAN_ANH.tsv`, ảnh `so_tay/khung/<video>_<hhmmss>.jpg`), cộng 10 ảnh đã đo trước đó (`tham_chieu_anh.tsv`). Kết quả 39 thời điểm: **thấy đường thẳng kẻ bằng công cụ Trend Line: 12** · **chỉ có nét cọ vẽ tay: 8** · **không thấy đường nào trên màn hình: 19** (lời nói có, màn hình không có — chart khác, Telegram, coin khác, hoặc chưa vẽ).

**Đường thẳng (công cụ Trend Line, màu xanh ngọc), BTC:**

| Buổi · khung · giờ | Thấy gì trên ảnh | Ảnh |
|---|---|---|

**Chỉ có nét cọ (brush vàng 4px), không có đường thẳng:** 01-13 D1 [00:12:39] ∩/∪ đánh dấu đỉnh/đáy chu kỳ 2024–2025 ([ảnh](../../so_tay/khung/vg80vm31RLM_001239.jpg)) và [00:14:43] ∪ dưới 2 đáy cuối 11–12/2025 ([ảnh](../../so_tay/khung/vg80vm31RLM_001443.jpg)); 03-04 M30 [00:37:50] 3 nét ngang ~68,5k / ~67,9k / ~66,4k làm biên ([ảnh](../../so_tay/khung/OawlrpkFqQk_003750.jpg)); 03-05 M5 [01:05:23] một nét ở đáy ngang ~72,36k, không vẽ đường đỉnh ([ảnh](../../so_tay/khung/pbr4y9qP1Ys_010523.jpg)); 03-09 D1 [00:30:56] ∪ dưới 4 đáy cao dần + mũi tên lên — **30 giây sau mới kẻ đường thẳng** (ảnh 00:31:28 ở bảng trên) ([ảnh](../../so_tay/khung/-jRLufOuVEE_003056.jpg)); 03-10 M15 [00:59:27] zigzag "xuống lên xuống lên" ([ảnh](../../so_tay/khung/TXnTpUkc78s_005927.jpg)); 03-11 H4 [01:06:12] cốc + tay cầm và "trendline rộng, dài" vẽ cọ nối râu đỉnh ~79k (đầu 02) → ~74k (04/03) ([ảnh](../../so_tay/khung/q-9RpBVzOhU_010612.jpg)); 03-25 M15 [00:37:28] nét chéo từ đỉnh ~71,8k + vòng khoanh cú quét đáy ~69k + mũi tên lên ([ảnh](../../so_tay/khung/byYCWvbkZyU_003728.jpg)).

**Không thấy đường kẻ** (ghi đúng, không đoán): 01-13 H4 `vg80vm31RLM_001748`; 01-29 D1 `8NrjverKQpo_001012`; 02-02 `XD9H1FstBkE_000509/000529` (màn hình Telegram), `XD9H1FstBkE_002644` W1 (chỉ có đường ngang FIBO 0.5 87.523,5 và "TP flag" 62.309,1, không thấy neckline); 02-04 `c6WnN4Q9EXo_004635` (Diamond vẽ cọ nhưng trên **LINK** W1, không phải BTC); 02-05 `D6s6HggWgVQ_001502` (ETH), `_001522` D1 (chỉ TP flag); 03-04 H1 `OawlrpkFqQk_000545` (Fibo); 03-10 D1 `TXnTpUkc78s_002650`; 03-24 M30 `xKTPieljFuY_003639`; 03-25 H4 `byYCWvbkZyU_002046`; 03-27 `1RmIBcPxX2I_001350/001410`; 04-17 H1 `PH5pABMJ01k_002036` (hộp xám 74,8–75,6k); 04-21 H4 `AG126RfNCk4_001812`; 05-12 H4 `MsCi4yFXqZA_002107`; 05-18 W1 `phLlmyf_8-w_001814`; 06-05 `a6-MmsaBAfA_010323` (USDT.D); 06-09 H4 `UmnCq7p4NlU_000946` (Fibo + hộp vàng 0.5–0.618), H1 `_001341`; 06-10 H1 `38z3ITqKMkM_002938`, M15 `_002958`.

**Điều rút ra từ ảnh (chỉ là điều nhìn thấy):**
1. **Neo bằng râu**: mọi đường thẳng nhìn rõ đều bắt đầu ở **cực trị râu** của nhịp — hỗ trợ từ râu đáy thấp nhất (59,8k ngày 06/02), kháng cự từ râu đỉnh cao nhất (126k; 71.041,7; 74.096,7; 87,25k). Ngoại lệ: cạnh dưới kênh 01-12/01-19 và đường hỗ trợ 06-04 không đi qua râu thấp nhất.
2. **Một đường dùng nhiều buổi, nhiều khung**: đường đáy từ râu 59,8k xuất hiện ở 03-09 (D1 và H4), 03-11 (H4), 03-26 (D1), 03-30 (D1, lúc đã thủng và test lại từ dưới).
3. **Luôn kéo dài sang phải** quá giá hiện tại (04-17 kéo sang nhiều tháng).
4. **Mỗi lúc thường chỉ 1 đường thẳng**; kênh thì 2. Hay đặt cùng Fibo (thoái lui hoặc mở rộng) trên cùng chart.
5. **Đánh dấu phá / test lại**: con trỏ đặt đúng điểm phá (03-05, 04-21); mũi tên vẽ kịch bản "phá → về test lại → đi tiếp" (04-17); cọ vẽ "về chạm đường rồi bật" (03-11); cọ ∪ khoanh từng lần chạm (03-26).
6. **Thứ tự**: có lần đánh dấu đáy bằng cọ trước rồi mới kẻ đường thẳng (03-09, cách nhau ~30 giây). Khung nhỏ (M5/M15/M30) hay chỉ vẽ cọ (nét ngang, zigzag) thay vì đường thẳng.

### A1. Kẻ kháng cự giảm: nối râu đỉnh
- **Tình huống**: giá đang làm các đỉnh thấp dần (nhịp điều chỉnh / downtrend), cần biết chỗ cản và chỗ "break lên".
- **Người đó kẻ gì**: dùng công cụ Trend Line của TradingView, **neo 1 ở râu đỉnh cao nhất của nhịp**, đi qua **râu đỉnh thấp hơn kế tiếp**, rồi kéo dài sang phải (điểm neo 2 thường đặt ở vùng tương lai). Neo bằng **râu**, không bằng thân. Khung hay vẽ là H4 và D1; khi vào lệnh thì vẽ cả M5, M15, M30, H1.
  - Đo trên ảnh: 02-27 H4 neo râu 71.041,7 qua râu ~68,8k; 03-12 H4 neo râu 74.096,7 qua râu ~72k; 04-17 D1 neo râu ~126k (06/10/2025) qua râu ~107k; 04-21 H1 neo râu đỉnh cao nhất của nhịp; 10-02 H4 neo râu ~87,25k (22/09) nối các đỉnh thấp dần; 10-20 M15 neo râu ~83,1k (A0, `tham_chieu_anh.tsv`, `hinh_anh_1.md`, `hinh_anh_4.md`).
  - Hiệu chỉnh máy khớp nhất với đường người đó vẽ: **`rau|3|dai|nhieu_cham`** = neo râu, đỉnh fractal 3-3, neo đầu tối đa 90 ngày (H4) / 365 ngày (D1), chọn đường có nhiều lần chạm nhất. Trên 180 buổi: khớp giá đường chính ≤0,5% 13/33 (39%), có đường khớp trong tập 24/33 (73%), khớp trạng thái 60/80 (75%); chọn trên buổi trước 07-01 rồi đo trên buổi từ 07-01: 11/17 (65%) giá chính, 29/41 (71%) trạng thái (`CHON.md`, sinh 12:37). Không biến thể "neo thân" nào lọt top 10.
- **Phá thật / giả**: xem nhóm B.
- **Kết luận + hành động**: chưa phá thì đường là cản ("trendline là một đường cản"); phá lên bằng nến đóng thì thôi short (B2).
- **Tần suất**: 70/254 lần nhắc trendline là kháng cự giảm; 29/180 buổi có nói "đỉnh thấp dần".
### A2. Kẻ hỗ trợ tăng: nối các đáy cao dần
- **Tình huống**: giá đang hồi / tăng, các đáy sau cao hơn đáy trước; cần chỗ chờ long và mốc gãy.
- **Người đó kẻ gì**: đánh dấu các điểm giá phản ứng (cọ ∪ dưới từng đáy), rồi nối **các râu đáy cao dần**, neo đầu ở râu đáy thấp nhất của nhịp (ảnh 03-09/03-11/03-26: neo râu ~59,8k ngày 06/02; 04-20 H4: râu ~66k → ~68,6k → ~70,7k; 06-25 D1 nối 2 râu đáy ~59,1k → ~59,0k). Có thể có **trendline 1, trendline 2** song song phía dưới (02-16). Tắt MA khi kẻ.
- **Phá thật / giả**: "thủng trendline thì mới thủng hỗ trợ thôi chứ chưa phá vỡ cấu trúc xu hướng" — phải nến đóng và giao dịch dưới đường (06-30); gãy mà đáy vẫn giữ thì chưa coi là hết tăng (03-09, 07-22).
- **Kết luận + hành động**: giữ đường → chờ long gần đường, SL khi thủng đường hoặc đáy gần nhất (03-12: SL dưới 65.200; 04-07: an toàn thủng 66k, tham lam thủng 65k). Đóng H4 thủng đường → "xu hướng này nó thất bại", cấu trúc mới đỉnh đáy thấp dần (06-12).
- **Tần suất**: 66/254 lần nhắc là hỗ trợ tăng; 41/180 buổi có nói "đáy cao dần".
### A3. Kênh song song / biên giá
- **Tình huống**: giá chạy lên xuống đều giữa hai đường.
- **Người đó kẻ gì**: công cụ **Parallel Channel** (có đường giữa nét đứt) hoặc 2 đường thẳng song song (03-09 D1: cạnh dưới neo râu đáy thấp nhất ~59,8k, cạnh trên chạm râu đỉnh ~74,4k), hoặc 2 nét cọ song song. Ở M15 có lúc chỉ vẽ zigzag bằng cọ (03-10). Ảnh 01-12/01-19 D1: neo 93.168,3 (20/11/2025) → 99.138,4 (02/02/2026); **cạnh trên chạm râu đỉnh** ~97,9k, **cạnh dưới không trùng râu thấp nhất** (`hinh_anh_1.md`). Kênh thường được gọi luôn là "mô hình cờ" (D1).
- **Phá thật / giả**: kênh cong, không còn song song, đã fail ở các đỉnh gần đây → "mô hình kênh này không còn giá trị nữa", gãy thì chỉ coi là gãy đáy (04-27).
- **Kết luận + hành động**: chạm cạnh trên → "nếu có điểm đẹp thì sell xuống" (01-19); khung nhỏ thì "ăn theo từng nhịp" trong biên (03-10 M15).
- **Tần suất**: 67/254 lần nhắc là kênh/cờ; 23/180 buổi nói "kênh giá / kênh song song".
### A4. Tắt MA / indicator rồi mới nhìn trendline
- **Tình huống**: chart nhiều đường MA che cấu trúc.
- **Người đó làm gì**: tắt MA (có lúc xóa hết indicator) để thấy đỉnh/đáy, trendline, vai đầu vai. Ảnh nửa cuối năm: MA gần như tắt 24/07–05/08 (1/19 ảnh có MA), trendline xuất hiện ~29/101 ảnh so với ~6/75 ảnh đầu năm (`hinh_anh_4.md`). Lý do họ tự nói (08-18): giá phản ứng với trendline tốt hơn MA trong năm 2026.
- **Kết luận + hành động**: không phải luật hướng; là cách nhìn trước khi kẻ.
- **Tần suất**: 12/180 buổi có nói "tắt MA / xóa indicator".
### A5. Chọn khung
- **Tình huống**: cùng lúc có đường ở nhiều khung.
- **Người đó nhìn gì**: trendline được nhắc theo khung: D1 61, H4 82, H1 40, M5/M15/M30 (nhãn gộp vào M15) 26, W1 21 (trên 254 lần). Tuần/ngày để xem xu hướng lớn ("Khái niệm up hay down nằm trên khung tuần" [09-22]); H4 để xác nhận phá; khung nhỏ để vào lệnh.
- **Kết luận + hành động**: phá đường khung tuần mới là đổi xu hướng lớn: "Cho đến khi nào cái trendline này của khung tuần nó bị mất đi thì may ra nó mới phá được cái xu hướng giảm" [07-21]. Phá ở khung nhỏ chỉ cho lệnh nhỏ: "5 phút chưa giải quyết được vấn đề gì… phải chờ… đóng những cây nến H1 hoặc H4" [03-30].
### A6. Đường nào đáng tin, khi nào bỏ đường cũ / vẽ lại
- **Tình huống**: trên chart có nhiều đường; một đường đã bị test nhiều lần; một mô hình chạy lần hai.
- **Người đó nói gì** (hai ý ngược nhau, ghi cả hai):
  - (a) **Test nhiều lần = mạnh**: "một cái trend line nó mạnh đó là một cái trendline được kiểm nhiều lần" [08-27]; và phải xét xu hướng để đánh giá độ quan trọng, "chứ chúng ta chỉ cứ mỗi trend line cứ break nhảy vào đánh thì nó không phải là lúc nào cũng đúng" [08-27].
  - (b) **Test quá nhiều = hết hiệu lực**: "trendline này thì nó khó bởi vì nó test nhiều quá rồi cho nên mức độ hữu hiệu của cái trendline này nó không cao" [03-11]; đường hỗ trợ bị test lần thứ ba: "Mình thì không đánh giá cao trendline này" [06-25]; cờ chạy lần hai "mức độ hiệu quả nó không còn được giữ nữa" [03-31].
- **Bỏ / vẽ lại**: kênh cong, fail ở đỉnh → bỏ (A3, 04-27). Vẽ sai thì vẽ lại: "Cờ nó phải vẽ như này mới đúng" [01-21, [00:17:43](https://www.youtube.com/watch?v=LRkYCtbojb0&t=1063s)]; "Cờ lúc nãy vẽ còn hơi ẩu… canh từng tí một thì phải vẽ như thế mới đúng" [06-25, ảnh: vẽ lại bằng công cụ trendline nối râu đỉnh]. Vẽ lệch một chút vẫn dùng: "trendline này mình vẽ không thẳng lắm nhưng mà nó cũng vậy thôi" [03-31, [00:33:35](https://www.youtube.com/watch?v=bz8_iuwosGs&t=2015s)].
- **Tần suất**: 23/180 buổi có câu kiểu "test nhiều lần / lần thứ hai, thứ ba".
### A7. Trendline làm một căn cứ trong vùng hội tụ
- **Tình huống**: chọn vùng chờ vào lệnh hoặc vùng chốt.
- **Người đó làm gì**: trendline được cộng với Fibo / MA / đỉnh cũ / gap; vùng nhiều thứ trùng nhau mới chờ. Trong thống kê mốc của sổ tay tinh hoa, trendline là căn cứ của 112 mốc; tỉ trọng mốc có trendline: tháng 1 2%, tháng 7 5%, **tháng 8 8%**, tháng 10 5% (`SO_TAY_TINH_HOA.md` A4.1, A7).
- **Kết luận + hành động**: "Nhiều phương pháp vẫn cho chung một kết quả thì… chờ ở đây cho chắc kèo" [01-09].
---

# B. PHÁ TRENDLINE

Thống kê trạng thái người đó báo khi nhắc trendline (254 lần): chưa phá 90 · đang giữ 77 · vừa phá 55 · phá rồi test lại 25 · tự gọi là phá giả 3. Trong 194 lần có nêu điều kiện phá, **57 lần ghi rõ "đóng (nến/cửa)"**.

### B1. Phá thật = nến đóng cửa qua đường; râu không tính
- **Tình huống**: giá chọc qua trendline.
- **Người đó nhìn gì**: **giá đóng nến** của khung đang xét (H4 là chính; H1/M30 khi scalp; D1/W1 với đường khung lớn). Râu không tính. Một cây đóng qua mới là **điều kiện cần**; **điều kiện đủ** là cây thứ hai cùng phía, hoặc test lại rồi đi tiếp.
- **Điều kiện phá thật / giả**: chưa đóng mà vượt → "đừng vội tin… có thể… tạo cái râu rồi nó quay xuống" [10-19]. 1 cây H4 "đôi khi dính fake", 2 cây H4 "confirm hơn" [10-14], "hai cây nến H4 vượt qua thì mới an toàn" [10-20]. Đường hỗ trợ khung nhỏ: thủng chưa đủ, phải "xuyên qua khỏi 30 phút và bắt đầu đóng nến và giao dịch ở dưới này" [06-30]. Volume: không có trong định nghĩa phá họ nói ra (xem B3).
- **Kết luận + hành động**: xem B2. Mốc sai / SL cũng đặt theo nến đóng: "có bất kỳ cây nến H4 nào đóng cửa, phải nhớ từ đóng cửa chứ không tính cái râu" [03-04].
- **Tần suất**: 57/194 điều kiện phá có chữ "đóng"; 27/180 buổi nói "hai cây H4 / thêm một cây H4"; 3/180 buổi nói thẳng "không tính râu".
### B2. Sau phá thật: đổi phe / ngừng đánh ngược
- **Tình huống**: nến đã đóng qua đường.
- **Người đó làm gì**: phá kháng cự giảm → **không short nữa**, tìm long khi về test; phá hỗ trợ tăng → **xu hướng tăng thất bại**, short thuận xu hướng. Phá mô hình khung lớn (cờ D1, vai đầu vai W1) → đi theo đích của mô hình (D1, D2).
- **Phá thật / giả**: như B1.
- **Kết luận + hành động**: "Chúng ta đâu có lý do gì để đi short ở đây" [03-05]; "đã phá qua được cái đoạn này rồi. Chúng ta không nên short nữa" [03-17]; "Nếu mà H4 đóng thủng khỏi cái này, thủng khỏi trend line này thì coi như là xu hướng này nó thất bại" [06-12]. Năm 2026 họ nói: "khi nào nó break trendline thì nó sẽ đi lên rất là mạnh" [10-19]; "Cứ break trend line là bay" [09-04, M5].
- **Tần suất**: 55 + 25 = 80 lần báo "vừa phá / phá rồi test lại".
### B3. Phá + volume (lực của cây nến phá)
- **Tình huống**: cây nến phá trendline có / không có lực.
- **Người đó nhìn gì**: khi có nhắc, họ nói về **lực của cây nến** ("cây nến H4 khá đẹp, khá lực", "full lực bán", "lực mua không bẻ được") nhiều hơn là con số volume. Ở khung M1–M5 khi scalp thì họ đòi volume mua đi kèm cú break.
- **Theo lời họ** (đếm trên nhãn): trong **80 lần báo phá** (vừa phá + phá rồi test lại), chỉ **6 lần (~8%)** câu nói về cú phá có nhắc volume/lực/thanh khoản, trong đó **1 lần** nói đúng chữ "volume/khối lượng" (01-21); các lần còn lại nói "lực" của nến (05-04 "khá lực"; 06-24 "lực mua không nổi"; 07-13, 10-19 "lực bán") và 1 lần (10-28) là "thanh khoản" theo nghĩa vùng giá, không phải volume nến. Nới ra: 18/63 lần phá (có giờ) có một câu nói về volume trong vòng ±3 phút.
- **Đo bằng máy** (`volume_pha.tsv`, volume nến H4 phá / TB 20 nến trước, chỉ ghi, không dùng để chọn đường): trong 41 lần người đó gọi là phá thật so được: ≥1,2× TB: 14 · 0,8–1,2×: 3 · <0,8×: 8 · máy không thấy cú phá: 16. Lần người đó gọi phá giả có số liệu: 0.
- **Kết luận + hành động**: không có câu nào của họ nói "phá trendline mà không có volume thì là phá giả". Khi họ nhắc lực/volume lúc phá, nó đi cùng hướng với kết luận phá thật (01-21, 05-04) hoặc là lý do bỏ hy vọng "trap" (06-24).
### B4. Phá rồi test lại (backtest) → giữ hướng mới
- **Tình huống**: sau cú phá, giá quay về chạm lại đường.
- **Người đó nhìn gì**: giá về đúng đường rồi bật đi theo hướng phá, hoặc tạo đáy/đỉnh mới theo hướng phá. Neckline vai đầu vai cũng được test lại theo cách này.
- **Phá thật / giả**: test lại thất bại (không lấy lại được phía cũ) = **break thật** (01-26). Đang backtest mà đáy sau cao hơn = tiếp tục hướng phá (02-27).
- **Kết luận + hành động**: không đánh ngược trong lúc backtest ("Cho nên đoạn này tốt nhất là chưa nên short" [02-27]); muốn long sau phá thì chờ phá + về test mới vào (06-10, 07-13 cờ: "các bạn phải chờ breakout và xác nhận. Lên đây, backtest ở đây, và đi lên, lúc đó chúng ta mới vào lệnh" [[00:08:31](https://www.youtube.com/watch?v=O3q2fmXlwhk&t=511s)]).
- **Tần suất**: 25/254 lần nhắc trendline ở trạng thái "phá rồi test lại"; 85/180 buổi nói "backtest / test lại".
### B5. Phá giả / chưa tin
- **Tình huống**: giá vừa vượt đường, hoặc vượt rồi quay lại, hoặc giá đang đi ngang trong hộp.
- **Người đó nhìn gì**: (1) nến **chưa đóng** mà đã vượt; (2) nến phá để lại **râu** rồi quay về; (3) cây sau đóng ngược lại (D1 đóng xanh lại sau khi thủng); (4) bối cảnh **hộp đi ngang** (D7); (5) lực phía bên kia có bẻ lại được không.
- **Phá thật / giả**: họ gọi "fake out / trap" khi giá chọc qua rồi quay lại nhanh, thường kèm cây volume lớn ở khung nhỏ (07-01). Ngược lại, có lần họ mong là trap nhưng lực không bẻ lại được → nhận là thủng thật (06-24).
- **Kết luận + hành động**: không nhảy vào ngay lúc vừa chọc qua; chờ đóng nến / cây thứ hai / test lại. "Chứ còn nếu mà chỉ áp dụng một cái lý thuyết bình thường à trendline [break]out là sẽ nhảy vào ngay… là bị nó lừa" [09-29]. Có lần họ tự phủ định cú gãy H4: "H4 đóng đây. Gãy trend. Mình nghĩ là chưa đâu" [04-02] (nhãn ghi sau đó giá rụng tiếp).
- **Tần suất**: 106/180 buổi có nói "fake / trap / dụ / đánh lừa" (mọi ngữ cảnh, không chỉ trendline); 3 lần nhắc trendline được họ gọi thẳng là phá giả.
### B6. Giá chạm trendline nhưng chưa phá
- **Tình huống**: giá về chạm đường hỗ trợ, hoặc lên chạm đường kháng cự.
- **Người đó nhìn gì**: chạm hỗ trợ → chờ nến/volume khung nhỏ (C1) rồi long, SL thủng đường; chạm kháng cự → đường là cản, nhưng **chạm cản không phải lý do short** nếu cấu trúc lớn đang tăng; ở trendline H4 phía trên thì **không limit**, chờ vài nến gãy mới đánh, lực mạnh thì để nó fake out lên trước (08-26).
- **Kết luận + hành động**: hỗ trợ: "Nếu mà anh em nào muốn chơi muốn chờ trendline thì đoạn này vẫn có thể chờ lại ở cái vùng này… SL chỉ cần đặt ở dưới khoảng 65.200" [03-12]; "Đừng có gãy khỏi cái trendline này là ok thôi… SL khi nào nó thủng khỏi, nếu an toàn thủng 66.000 hoặc… tham lam… 65.000" [04-07]. Kháng cự: "Đường trendline nó lên test đúng ở đó nó gãy thì bình thường… Nhưng không có nghĩa là nó đi như thế này chúng ta vào short" [06-23].
- **Tần suất**: 77 + 90 lần nhắc trendline ở trạng thái đang giữ / chưa phá.
- Thêm (ảnh): **03-11** H4 · [00:42:03](https://www.youtube.com/watch?v=q-9RpBVzOhU&t=2523s) — "Chẳng lẽ tầm này market nó vẫn chạy tiếp cái trendline này thì về đâu đó khoảng 66.000. Rồi lại bật lên đâu đó khoảng độ 74." · [ảnh 00:43:15](../../so_tay/khung/q-9RpBVzOhU_004315.jpg): cọ vẽ đường đi về chạm đường đáy (~66k) rồi bật lên ~74k.

### B7. Qua trendline nhưng còn cản khác → chưa tính là break
- **Tình huống**: giá vượt trendline nhưng ngay trên/dưới còn đỉnh cũ, cản ngang, MA, hoặc trendline thứ hai.
- **Người đó nhìn gì**: đếm các "lớp cản" còn lại; phá trendline phải kèm vượt đỉnh bên trái / vùng ngang mới tính là đổi cấu trúc.
- **Kết luận + hành động**: "muốn đánh được long thực sự thì sẽ phải chờ nó break ra khỏi trendline này" và vượt "ít nhất một đỉnh mới" rồi về test [06-10]; H4 đã break "Còn mỗi cái trend line cao này thôi" [07-10]; cốc tay cầm chỉ có giá trị khi "đi qua khỏi trend line" [03-11].
---

# C. ĐỌC NẾN + VOLUME

Số liệu: 1252 câu nói về nến trong nhãn, 268 câu có nhắc volume (128/180 buổi). Khung của câu có volume: H4 69 · H1 37 · M30 14 · M15 22 · M5 35 · D1 36 · W1 6. Chỉ báo volume trên chart là **FxCanli_Volume_Hacim** (3 vạch vàng mép phải) đặt ở đáy chart (`SO_TAY_TINH_HOA.md` D3).

### C1. Vùng giá = điều kiện cần; nến đảo chiều + volume ở khung nhỏ = điều kiện đủ
- **Tình huống**: giá về vùng chờ (Fibo, trendline, hỗ trợ).
- **Người đó nhìn gì**: vào M5/M15/M30 tìm **nến rút chân / rút lên xanh**, **volume mua vượt** các cây trước, không tạo đáy thấp hơn.
- **Kết luận + hành động**: có nến đẹp + volume mua → vào; "Còn nếu thấy lực [xả liên tục]" → không vào (03-25); nhãn 03-05: nến bán đâm thủng thì bỏ entry.
- **Tần suất**: 54/180 buổi nói "rút chân / rút râu / nến rút".
### C2. Râu nến: "râu sinh ra để test"; râu không uy tín khi không có lực; thân quan trọng hơn râu
- **Tình huống**: nến để lại râu dài ở hỗ trợ/kháng cự.
- **Người đó nhìn gì**: râu có kèm lực (volume) bên đúng phía không; thân nến đã phá vùng chưa.
- **Kết luận + hành động**: râu rút chân mà lực bán vẫn áp đảo → râu sẽ bị test lại, không tin (01-08). H4 có râu nhưng volume yếu → "không có uy tín" (04-01). Thân nến phá vùng thì râu chỉ là test (06-08 W1). Nhiều râu mà chưa có cây xả mạnh → chưa thấy cửa hồi (06-26).
- **Tần suất**: 65/180 buổi có câu "râu… test / test… râu".
### C3. Nến tăng mà volume thấp → trap / hồi yếu / kill short
- **Tình huống**: xuất hiện nến xanh đẹp (đảo chiều theo sách) hoặc giá kéo lên.
- **Người đó nhìn gì**: so volume cây xanh với các cây đỏ trước nó; xem lên "có lực" hay "yếu ớt".
- **Kết luận + hành động**: volume cây xanh nhỏ hơn hẳn → trap, không long; kéo lên không volume → chỉ hồi kỹ thuật / kill short, không FOMO.
- **Tần suất**: 52/180 buổi có câu "volume yếu / không có volume / thiếu volume / thanh khoản yếu".
### C4. Nến bán lớn + volume lớn: sau nhịp tăng là xấu, sau nhịp giảm dài là gần cạn
- **Tình huống**: cây đỏ thân dài, volume lớn.
- **Người đó nhìn gì**: **vị trí** của cây đó trong sóng (sau tăng hay sau một chuỗi giảm dài) và có phân kỳ không.
- **Kết luận + hành động**: sau tăng / giữa xu hướng → khó hồi ngay, không long ("Về cơ bản volume như cây này, cây nến màu đỏ và volume đỏ lớn thì gần như rất khó để hồi" [01-20]). Sau chuỗi giảm dài → "nhịp dốc sức gần cuối", sắp hồi; nhưng **không mua ở cây xanh ngay sau**, chờ test lại đáy rồi chia nhỏ (04-13, theo nhãn). Short lúc đó "không phải là lựa chọn sáng suốt" (06-04).
- **Tần suất**: 40/180 buổi có câu "volume lớn / khủng / đột biến / cột to"; 16/180 buổi nói "full lực".
### C5. Nến bán volume thấp → chỉ là điều chỉnh, dễ hồi
- **Tình huống**: nến đỏ nhưng volume bán bình thường / thấp hơn các ngày trước.
- **Kết luận + hành động**: "xét theo volume thì nó không phải là xấu" [04-07]; "mang tính điều chỉnh là cao" [04-13]; "Vùng này rất dễ hồi… chủ yếu để quét stop loss của các anh em short" [07-01]. Không phải tín hiệu short đuổi.
### C6. Cây volume đột biến: vào SAU cây đó; lực xả phải bị triệt tiêu / hấp thụ
- **Tình huống**: sau một nhịp xả, xuất hiện cây volume mua đột biến; hoặc đang xả mà muốn bắt đáy.
- **Người đó nhìn gì**: phải thấy một cây volume lớn nhảy vào trước; sau đó lực xả phải bị triệt tiêu (nến mua hấp thụ, phá lên trên các ngày bán). Cụm nến mua lớn thường bị điều chỉnh sâu về Fibo 0.618–0.786 của nhịp trước.
- **Kết luận + hành động**: không bắt đáy trước cây volume; vào sau cây đó và chờ giá về test lại (02-26). Sau cụm mua lớn "Đừng FOMO long market, chờ về" (03-10).
- **Tần suất**: 14/180 buổi nói "triệt tiêu / hấp thụ".
### C7. Volume giảm khi giá tăng (phân kỳ volume); combo RSI–volume–nến; phân kỳ ≠ đảo chiều
- **Tình huống**: giá đi lên nhưng volume (và RSI) yếu dần; hoặc giá phá đáy mà RSI không phá.
- **Người đó nhìn gì**: volume theo **cả quá trình**, không chỉ 1–2 cây (05-05). RSI và volume cùng phân kỳ ở đỉnh.
- **Kết luận + hành động**: tăng mà volume giảm → lực không bền, dễ điều chỉnh; "RSI giảm, volume giảm, nến tăng: combo sập" [09-04]. Phân kỳ đáy chỉ là "lực bán yếu hơn", **không phải lực mua mạnh hơn**, không coi là đảo chiều (06-26, 06-29).
- **Tần suất**: 38/180 buổi nói "phân kỳ"; 47/180 buổi nói RSI.
### C8. Bộ nến đảo chiều họ gọi tên
- **Tình huống**: cuối nhịp giảm/tăng.
- **Người đó nhìn gì**: bộ 3 nến (full bán → rút lên nhỏ → xanh kẹp lại); cặp nến xanh–đỏ; nhấn chìm; H4 đóng xanh có thân (không phải râu hẹp).
- **Kết luận + hành động**: bộ 3 nến D1 → nhãn ghi "khả năng phục hồi ngắn hạn rất cao; không short hôm nay" (06-08). Cặp xanh–đỏ + liquid dưới → không short đuổi (04-27). Nhấn chìm đẹp vẫn có lúc "cắm xuống là cắm xuống" (06-04) — họ không coi nhấn chìm là đủ.
- **Tần suất**: 8/180 buổi nói "nhấn chìm".
### C9. Thanh khoản yếu → quét hai đầu, nến không có ý nghĩa
- **Tình huống**: volume thấp, giá lên xuống lắt nhắt.
- **Kết luận + hành động**: "Nó sẽ đảo lên đảo xuống và quét hai đầu" [06-11]; "thanh khoản yếu nên nó cứ húp hai đầu" [06-23]; H4 đóng không thanh khoản "cũng không có ý nghĩa gì" [04-03].
- **Tần suất**: 60/180 buổi nói "hai đầu".
### C10. Thái độ với volume đổi trong năm (ghi cả hai)
- **Tháng 1**: "Chỉ có vài indicator bắt buộc phải dùng là RSI và volume. Đó là hai cái tối thiểu các bạn phải hiểu." — **01-30** · [00:22:01](https://www.youtube.com/watch?v=4PUqxjVBR4M&t=1321s)
- **Tháng 7**: "Cây volume này cũng chưa chắc đâu… Volume bán cũng mạnh chứ đâu phải yếu. Volume ở đoạn này nó cũng ảo lắm, không confirm được quá nhiều điều." — **07-07** · [00:59:32](https://www.youtube.com/watch?v=uvBnzq6-k-M&t=3572s)
- **Tháng 9–10**: dùng lại để đo lực ("RSI giảm, volume giảm, nến tăng: combo sập" [09-04]; "cây H1 hiện tại bắt đầu có volume mua nhảy vào cũng khá" [09-28, [00:44:49](https://www.youtube.com/watch?v=G5Q1ATx_1ho&t=2689s)]).
- Bot nên biết: volume có trong 156/180 buổi, nhưng chưa có câu nào nói volume là điều kiện bắt buộc để công nhận một cú phá trendline (B3).

---

# D. MÔ HÌNH DÙNG KÈM

### D1. Cờ (flag) — đo cột cờ, xác nhận khi breakout
- **Tình huống**: sau một nhịp mạnh, giá đi kênh ngược chiều / đi ngang hẹp.
- **Người đó kẻ gì**: kênh song song (Parallel Channel hoặc cọ tay) làm lá cờ; **đích = chiều dài cột cờ chiếu từ điểm phá** ("Từ đây lên đây thì nó bằng từ đây lên đây thôi" [03-02]; "nếu mà thằng bit này nó phá qua được cái trendline 15 phút ha thì nó sẽ chạy tiếp cái mô hình cờ nó sẽ lên được lại 83" [10-20, [00:11:18](https://www.youtube.com/watch?v=zzhCJ1Bb_vg&t=678s)]); ghi đích lên chart (đường cam "TP flag" 62.309,1 trên ảnh 02-27).
- **Phá thật / giả**: cờ chỉ được xác nhận khi phá (D1 đóng thủng 90k [01-20]; "Nó được xác nhận khi vượt qua được 82 thì vẫn là cái câu chuyện là phải break ra được cái thằng 82 này" [09-15, [00:12:37](https://www.youtube.com/watch?v=M1ZThKy2Ylk&t=757s)]); "khi nó breakout ra chúng ta mới biết được" [03-23, [00:40:18](https://www.youtube.com/watch?v=bSnFyHqyo5c&t=2418s)]. Không phá mà gãy ngược → "Hiện tại nó không phá lên được cho nên đoạn này nó gãy mất mô hình rồi" [07-13, [00:08:31](https://www.youtube.com/watch?v=O3q2fmXlwhk&t=511s)].
- **Kết luận + hành động**: cờ khung lớn chạy thì "tỉ lệ để nó hồi lên cực kỳ ít" [02-06, [00:07:59](https://www.youtube.com/watch?v=PLl8AM0RxEM&t=479s)]. **Cờ lần thứ hai** trên cùng khung thì họ không tin ("mức độ hiệu quả nó không còn được giữ nữa" [03-31]; "Mô hình này không có chạy được đâu" [03-10, [00:27:14](https://www.youtube.com/watch?v=TXnTpUkc78s&t=1634s)]). Cờ đi ngang hẹp **không phải** cờ tăng dù trước đó tăng (05-12).
- **Tần suất**: 68/180 buổi nói "mô hình cờ / cờ giảm / cờ tăng".
### D2. Vai đầu vai — neckline là trendline; đích = đỉnh đầu → neckline
- **Tình huống**: ba đỉnh, đỉnh giữa cao nhất, ở cuối một nhịp tăng (khung tuần/ngày) hoặc khung nhỏ.
- **Người đó kẻ gì**: đầu năm vẽ cọ 3 vòng cung; 06-08 dùng công cụ Head and Shoulders của TradingView, mũi tên đo biên độ (`hinh_anh_4.md`). Neckline gọi là "trendline" / "đường màu vàng". Tắt MA mới thấy (06-01).
- **Phá thật / giả**: nến tuần/ngày đóng gãy neckline; sau đó hay có nhịp **lên test lại neckline** (05-18, 06-01). Chỉ dùng **ở trên đỉnh**: "Vai đầu vai nó chỉ áp dụng ở trên đỉnh thôi" [04-02, [00:23:47](https://www.youtube.com/watch?v=orDQVRuxI1E&t=1427s)].
- **Kết luận + hành động**: "biên độ TP sẽ bằng khoảng cách từ đỉnh về trendline" [06-08] → đích 59–60k [02-26], đáy 52 [06-08]. Vai đầu vai ngược ở khung nhỏ: chờ break lên rồi quay về tạo vai mới long (03-05).
- **Tần suất**: 47/180 buổi nói "vai đầu vai / neckline / đường cổ".
### D3. Hai đỉnh / hai đáy (đọc kèm volume)
- **Tình huống**: giá test đỉnh/đáy cũ lần hai.
- **Người đó nhìn gì**: volume lúc thủng / lúc bật; phân kỳ; có neckline/trendline bị phá chưa.
- **Kết luận + hành động**: hai đỉnh thủng **kèm volume bán cực mạnh** → thoát lệnh là bình thường (04-01). Hai đỉnh mà **không có volume lớn** → short "rất dễ bị lừa" (03-12). Hai đáy + volume đẹp → "dụ short… đừng có short" (02-05). Hai đáy khung tuần + phá trendline → không chủ quan short (09-28). Neckline hai đáy bị thủng ngược → gọi là fake out (10-26).
- **Tần suất**: 33/180 buổi nói "hai đỉnh"; 76/180 buổi nói "hai đáy".
### D4. Đỉnh thấp dần + đáy đi ngang → dễ gãy xuống
- **Tình huống**: các đỉnh bị đạp thấp dần, đáy giữ ngang.
- **Người đó nhìn gì**: nối các đỉnh thấp dần (trendline) + đường ngang ở đáy; đọc là "lực bán liên tục xuất hiện", "lực mua càng ngày càng yếu".
- **Phá thật / giả**: thủng đáy ngang → gãy tiếp; muốn long thì phải break lên đường đỉnh rồi quay về tạo vai đầu vai ngược (03-05).
- **Kết luận + hành động**: nghiêng giảm; không long; thủng đáy ngang thì đi theo.
- **Tần suất**: 29/180 buổi nói "đỉnh thấp dần"; 6/180 buổi nói "đáy ngang / đáy bằng".
### D5. Đáy cao dần + đỉnh đi ngang → dễ break lên
- **Tình huống**: các đáy nâng dần, đỉnh chạm cùng một mức.
- **Người đó nhìn gì**: trendline đáy + đường ngang đỉnh; mốc break là đỉnh ngang.
- **Kết luận + hành động**: "rất dễ break out lên. Thành ra… chúng ta không short" [04-17]; nến H4 break qua đỉnh ngang → đi tiếp tới MA/đích kế (02-16: 71 → 75 → 80; 03-16: 73,5 → 79).
- **Tần suất**: 9/180 buổi nói "đỉnh đi ngang / đỉnh bằng".
### D6. Tam giác cân / biên hẹp dần → chờ nến đóng ra khỏi biên
- **Tình huống**: đỉnh thấp dần + đáy cao dần, giá bị bó hẹp.
- **Người đó kẻ gì**: 2 trendline nối râu (ảnh 08-18 D1: cạnh trên từ râu đỉnh ~67,2k, cạnh dưới từ đáy ~61k; 10-20 M5: râu đỉnh ~83,0k → 82,2k, râu đáy ~80,6k → 81,15k).
- **Phá thật / giả**: "phải chờ nến đóng cửa break ra khỏi cái biên… tam giác này" [10-20]. SL đặt theo nến đóng qua cạnh tam giác: "SL trên 65.000 khi nó đóng nến vượt qua khỏi cái thằng này… SL theo nến chứ đừng SL giá" [08-18, [00:42:30](https://www.youtube.com/watch?v=_c0_SERWnz0&t=2550s), [ảnh](../../so_tay/khung/_c0_SERWnz0_004230.jpg)].
- **Kết luận + hành động**: chưa ra khỏi biên → chưa có hướng.
- **Tần suất**: 15/180 buổi nói "tam giác".
### D7. Hộp đi ngang → fake out một đầu trước
- **Tình huống**: giá đi ngang trong một biên/hộp.
- **Người đó nhìn gì**: hai cạnh hộp; cú chọc ra một đầu rồi quay lại.
- **Phá thật / giả**: cú chọc đầu tiên ra khỏi hộp thường là **fake**: muốn giảm thì fake lên trước, muốn tăng thì fake xuống trước.
- **Kết luận + hành động**: "Nếu nó có fake… out đã rồi tính, còn không thì thôi cứ ngồi im cho nó chắc" [09-29]. Thanh khoản yếu trong biên → quét hai đầu (C9).
- **Tần suất**: 13/180 buổi nói "hộp / biên hẹp / bó hẹp"; 115/180 buổi nói "sideway / đi ngang"; 60/180 buổi nói "hai đầu".
### D8. Mô hình ít gặp
- **Cốc tay cầm** (5 buổi): chỉ có giá trị khi qua được trendline phía trên — **03-11** H4 · [01:06:02](https://www.youtube.com/watch?v=q-9RpBVzOhU&t=3962s) — "Đó cũng là cốc tay cầm nhưng nó phải đi qua khỏi trend line. Đây có một trend line rộng, trend line dài." · [ảnh 01:06:12](../../so_tay/khung/q-9RpBVzOhU_010612.jpg): cọ vẽ cốc + tay cầm, "trendline" vẽ cọ nối râu đỉnh ~79k → ~74k
- **Diamond** (2 buổi): **02-04** · [00:46:25](https://www.youtube.com/watch?v=c6WnN4Q9EXo&t=2785s) — "Cái mô hình Diamond này kiểu gì cũng rớt thôi các bạn ơi, rồi về dưới này đơn giản." (ảnh 00:46:35 `c6WnN4Q9EXo_004635`: Diamond vẽ cọ trên chart **LINK** tuần, không phải BTC)

---

# MÂU THUẪN / CHƯA RÕ (không tự giải, để người duyệt chọn)

| # | Chủ đề | Lời A | Lời B |
|---|---|---|---|
| 1 | Test nhiều lần | "trendline mạnh… được kiểm nhiều lần" [08-27] | "test nhiều quá rồi… mức độ hữu hiệu… không cao" [03-11]; "không đánh giá cao" đường test lần 3 [06-25] |
| 2 | 1 hay 2 nến xác nhận | 1 cây đóng qua là "điều kiện cần… đã đủ rồi… đã đẹp rồi" [04-07] | "Một cây H4 không đủ… hai cây H4 thì confirm hơn" [10-14], [10-20] |
| 3 | Volume | "bắt buộc phải dùng là RSI và volume" [01-30] | "Volume ở đoạn này nó cũng ảo lắm, không confirm được quá nhiều điều" [07-07] |
| 4 | Break trendline có đáng tin | "cứ break trendline là bay" [09-04]; "khi nào nó break trendline thì nó sẽ đi lên rất là mạnh" [10-19] | "cứ mỗi trend line cứ break nhảy vào đánh thì nó không phải là lúc nào cũng đúng" [08-27]; trong hộp "nhảy vào ngay… là bị nó lừa" [09-29] |
| 5 | Neo đường | đa số đường thẳng trên ảnh neo ở râu cực trị (râu đáy 59,8k; râu đỉnh 126k, 71.041,7, 74.096,7, 87,25k) | cạnh dưới kênh 01-12/01-19 và đường hỗ trợ 06-04 không đi qua râu thấp nhất — chưa biết neo theo gì |
| 6 | Volume khi phá | không có câu nào nói "phá không volume = phá giả" | máy đo: 14/41 lần phá thật có volume ≥1,2× TB20, 8 lần <0,8× (mẫu nhỏ) |
