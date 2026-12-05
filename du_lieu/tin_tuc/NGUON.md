# Nguon du lieu tin tuc / vi mo 2026-2027

Nam 2026: tai ngay 2026-10-31 (~04:50-05:00 UTC). Phan sau 31/10 trong lich la lich du kien, chua co ket qua.
Nam 2027: tai ngay 2026-12-05 (~04:40-04:50 UTC), xem muc "Nam 2027" ben duoi.

## Nguon
- FOMC: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm va cac statement `pressreleases/monetary2026MMDDa.htm` (7 ky da hop). Quyet dinh 14:00 ET, hop bao 14:30 ET.
- BLS (CPI, PPI, Employment Situation=NFP, JOLTS, ECI): bls.gov tra 403 cho curl (Access Denied), nen lay ban luu Wayback `web.archive.org/web/2026id_/https://www.bls.gov/schedule/2026/MM_sched.htm` (lich thang; ban chup Wayback, vi du thang 10 la 2026-10-19). Lich cac thang qua da phan anh ngay thuc te (vd NFP Th1 doi sang 11/02, tre do dong cua chinh phu). Rui ro: ban chup co the cu so voi ngay tai, ngay thang 10-12 co the doi sau ban chup. `nguon_url` ghi URL bls.gov goc.
- BEA (PCE = "Personal Income and Outlays", GDP cac dot uoc tinh): https://www.bea.gov/news/schedule/full (tai truc tiep). Gio 8:30 hoac 10:00 ET.
- Polymarket: gamma `https://gamma-api.polymarket.com/events?slug=<slug>`; gia `https://clob.polymarket.com/prices-history?market=<token_id>&startTs&endTs&fidelity=60`. `interval=max` chi tra thua (~12h/diem, thua dau market), `startTs/endTs` toi da 14 ngay/lan -> cat khuc 14 ngay, fidelity 60 (diem theo gio). Slug: january `fed-decision-in-january`; march `-march-885`; april `-april`; june `-june-825`; july `-july-181`; september `-september-762` (chinh) va `-september-568` (phu, khoi luong ~53k USD, chi 04/05-11/05); october `-october-20260617190323537`; december `-december-20260729232808632`. Khong co market thang 5 (khong co hop FOMC).

## File
| File | So dong (gom header) | Ghi chu |
|---|---|---|
| lich_kinh_te_2026.csv | 102 | 101 su kien: CPI 12, PPI 13 (thang 1 co 2 ky do lich dong cua), NFP 12, JOLTS 12, PCE 13, GDP 13, FOMC 8, khac 18 (hop bao FOMC 8, bien ban FOMC 6, ECI 4) |
| fomc_ket_qua_2026.csv | 8 | 7 ky da hop (27-28/01 ... 27-28/10); hop 8-9/12 chua dien ra |
| lich_kinh_te_2027.csv | 81 | 80 su kien: CPI 12, PPI 12, NFP 12, PCE 12, GDP 12, FOMC 8, khac 12 (hop bao FOMC 8, ECI 4); CHUA co JOLTS, bien ban FOMC (xem muc 2027) |
| polymarket_fed.csv | 146575 (05/12/2026) | 12 chuoi (11 ky + 1 phu), xem duoi; luc tao 31/10 la 119197 dong |
| _goc/ | | ban goc HTML/PDF da tai de tai lap (BLS/BEA/Fed/OMB) |
| _xay_dung.py, _tai_polymarket.py | | tai lap lich/ket qua 2026 tu `_goc/`; tai lai TOAN BO Polymarket qua mang (ghi de) |
| _xay_dung_2027.py | | tai lap lich_kinh_te_2027.csv tu `_goc/` (script rieng, khong dong vao dau ra 2026) |
| _noi_polymarket.py | | chi THEM dong vao polymarket_fed.csv: noi diem moi cho chuoi da co; `--them <ky> <slug>` khoi tao ky moi |

Cot `ngay_gio_vn` = UTC+7 tinh bang zoneinfo (DST My dung: vd FOMC 28/01 14:00 EST = 29/01 02:00 VN; FOMC 29/04 14:00 EDT = 30/04 01:00 VN).

`xac_suat` Polymarket = gia token "Yes" cua tung ket qua (khong chuan hoa, tong ~1). Ket qua: No change, 25 bps decrease, 50+ bps decrease, 25(+) bps increase, 50+ bps increase (thang 1/3/4 chi co 4 muc, khong co 50+ increase). Diem cuoi cua moi chuoi thuong nam SAU gio quyet dinh (da chot 0/1): khi dung phai loc `ts <= t` (cong_cu/tin_tuc.py da lam).

## Phu song Polymarket (UTC)
| ky_hop | tu | den | so dong |
|---|---|---|---|
| 2026-01 | 2025-09-17 | 2026-01-28 | 12746 |
| 2026-03 | 2025-10-29 | 2026-03-18 | 13410 |
| 2026-04 | 2025-11-13 | 2026-04-29 | 14828 |
| 2026-06 | 2025-12-10 | 2026-06-17 | 20719 |
| 2026-07 | 2026-03-20 | 2026-07-29 | 14531 |
| 2026-09 | 2026-05-13 | 2026-09-16 | 15016 |
| 2026-09_phu | 2026-04-30 | 2026-05-11 | 1390 |
| 2026-10 | 2026-06-18 | 2026-10-28 | 15676 |
| 2026-12 | 2026-07-30 | 2026-12-05 (chua chot; luc tao 31/10 la 10880 dong) | 14871 |
| 2027-01 | 2026-07-30 | 2026-12-05 (chua chot) | 14830 |
| 2027-03 | 2026-10-27 | 2026-12-05 (chua chot) | 4328 |
| 2027-04 | 2026-10-28 | 2026-12-05 (chua chot) | 4229 |

## Cho thieu / han che
- Khong co gia tri thuc te cua CPI/PPI/NFP/PCE/GDP/JOLTS (chi gio cong bo + ky); chua tim nguon cong khai on dinh cho so lieu va bang so voi du bao.
- Bien ban FOMC ky 27-28/10 va 8-9/12: chua co ngay cong bo tren trang Fed. Gio 14:00 ET cua bien ban la thong le, chua xac minh (ghi trong ghi_chu).
- Hop 8-9/12: chua co statement; market Polymarket cua no van mo.
- Gio chinh xac cua cac su kien BLS/BEA ngoai 8:30/10:00 khong co ngoai le; da lay dung theo cot gio cua trang nguon.
- Cot `phieu` trong fomc_ket_qua_2026.csv de trong cho 3 ky dau (28/01, 18/03, 29/04): statement tuong ung khong co cum "by a X-Y vote" dang van ban; xem `phan_doi`.
- Lich BLS qua Wayback: neu can chac chan hon, doi chieu voi bls.gov bang trinh duyet.

## Kiem tra toan ven (shasum -a 256, tai thoi diem tao)
```
eb2b926e261003326973d260b49c723cd4bac149a4a23ff4e85f21e96740d04f  fomc_ket_qua_2026.csv
81d3f0548a9b1b589186e2d7c49066be093a3b35d68bbc089245ef5eff009efc  lich_kinh_te_2026.csv
88c8f2e336a8ce04777fb1715a8ea3140cd8a6eacaaa2d99e0b56f58e6fff08c  polymarket_fed.csv
```
(polymarket_fed.csv da duoc noi them dong sau do nen sha tren khong con khop; dong cu giu nguyen.)

## Nam 2027 (tai 2026-12-05 ~04:40-04:50 UTC)
Dung bang `cd du_lieu/tin_tuc && python -X utf8 -I _xay_dung_2027.py` (chi doc `_goc/`, khong goi mang).

| Loai | Dong 2027 | Nguon | File goc | Con thieu |
|---|---|---|---|---|
| FOMC + hop bao | 8 + 8 | Fed fomccalendars.htm (Last Update November 18, 2026) | `_goc/fomc_2027.html` | bien ban (Fed chi dang ngay sau khi cong bo); dau * SEP |
| CPI, PPI, NFP | 12, 12, 12 | OMB "Schedule of Release Dates for Principal Federal Economic Indicators for 2027" `whitehouse.gov/wp-content/uploads/2026/10/FY2027-PFEI.pdf` | `_goc/omb_pfei_2027.pdf` (+ `.txt` = `pdftotext -layout`, script doc file nay) | gio: nguon khong ghi -> 08:30 ET theo thong le BLS (ghi trong ghi_chu) |
| ECI (`khac`) | 4 | nhu tren | nhu tren | nhu tren; ky = quy lien truoc (PDF ghi "previous month", ECI la so quy) |
| JOLTS | 0 | - | - | CA NAM: JOLTS khong nam trong PFEI; bls.gov tra 403, Wayback tra 429 (CDX + 1 lan tai) -> da dung |
| PCE, GDP | 12, 12 | BEA `bea.gov/news/schedule/next-year` (tab "2027 Schedule", page last modified 12/4/26) | `_goc/bea_2027.html` | khong |

- FOMC 2027 theo trang Fed (quyet dinh 14:00 ET theo thong le, hop bao 14:30 ET): 26-27/01, 16-17/03, 27-28/04, 8-9/06,
  27-28/07, 14-15/09, 26-27/10, 16-17/11. Trang ghi "Each meeting date is tentative until confirmed at the meeting
  immediately preceding it"; ky hop dau 2028: 25-26/01.
- Trang Fed DA DOI so voi ban 31/10 (`_goc/fomc.html`, Last Update October 28, 2026): ban cu co 7-8/12 thay cho 16-17/11
  va danh dau * SEP cho 3/6/9/12; ban 05/12 khong con ky thang 12, khong con dau * nao cho 2027, va ky 26-27/10 co ghi chu
  "Monetary Policy Strategy Meeting" (chua ro co quyet dinh lai suat / thong cao hay khong -> van ghi la FOMC, ghi_chu
  canh bao; kiem lai truoc ky hop, hoac khi Polymarket mo market "Fed decision in October" 2027).
- Gio VN tinh bang zoneinfo; DST My 2027 kiem bang zoneinfo: bat dau 2027-03-14, ket thuc 2027-11-07 (vd CPI 10/03 = 20:30 VN,
  FOMC 17/03 = 18/03 01:00 VN, NFP 05/11 = 19:30 VN, CPI 10/11 = 20:30 VN).
- Ngay 2026 bi thieu ma file 2026 khong sua (giu nguyen byte): bien ban FOMC 27-28/10/2026 (Fed: Released November 18, 2026);
  bien ban FOMC 8-9/12/2026 (chua cong bo, se ra cuoi 12/2026 hoac 01/2027 - ca hai file deu chua co). Tu 2026-12-24 toi
  2027-01-07 lich khong co su kien nao (JOLTS / bien ban neu co roi vao day se khong thay).
- Polymarket 2027: tim bang `https://gamma-api.polymarket.com/public-search?q=fed%20decision&events_status=active`
  (05/12/2026: 9 event, 3 event "Fed Decision in ..." cua 2027). Slug: 2027-01 `fed-decision-in-january-20260729233815502`
  (mo ta: hop 26-27/01/2027); 2027-03 `fed-decision-in-march-2027` (16-17/03/2027); 2027-04 `fed-decision-in-april-2027`
  ("conclude on April 28, 2027"). Nhan ket qua ca 3: 50+ bps decrease, 25 bps decrease, No change, 25 bps increase,
  50+ bps increase (khop TEN_KQ cua bot_v5/ngu_canh.py). Chua co market cho 06/07/09/10/11 2027. Da khoi tao bang
  `_noi_polymarket.py --them` (+23387 dong, 0 dong cu doi).

```
a032f372ae7d46d69884d12108eca99ce7e860e0a6521e157ac5ee45e9b038b5  lich_kinh_te_2027.csv
a0584113ad94ba55e2a7564c62830ee6e13cc51f0d631d75993fdbbf5dcf239e  _goc/fomc_2027.html
be6f1684965f0fcec7dbe7005407322a0bdc3fbceeb5af0ee4e92581228ab5b7  _goc/bea_2027.html
20482c7a2c35871c387c0d86d77d2f63a9e1dcc53ec301b32d331845414bde20  _goc/omb_pfei_2027.pdf
2efeae5a276457691be1e0331605c38c4d75a0dc7a7cd99c6fe7d6b4f7bd3608  _goc/omb_pfei_2027.txt
```

Cap nhat khi nguon cong bo them:
- BLS (JOLTS + gio + doi chieu ngay PFEI): luu nguyen HTML `https://www.bls.gov/schedule/2027/MM_sched.htm` (trinh duyet,
  hoac Wayback `web.archive.org/web/<timestamp>id_/...` khi het 429) vao `_goc/bls_2027_MM_sched.html`, chay lai
  `_xay_dung_2027.py`: thang nao co file thi lay toan bo CPI/PPI/NFP/JOLTS/ECI tu lich BLS (giong 2026, da thu nhanh nay
  voi ban goc 2026 -> ra dung 53 dong BLS cua lich_kinh_te_2026.csv), thang chua co van dung PFEI. Lam SOM: doi ngay cua su
  kien sap toi se doi ho so cua cac T trong 7 ngay truoc no.
- Fed: tai lai fomccalendars.htm de `_goc/fomc_2027.html` roi chay lai script (ngay hop co the doi; ngay bien ban hien ra sau
  khi cong bo; neu xuat hien dang ngay khac `D-D` vd "Apr/May", "notation vote" thi script dung lai bang assert -> sua script).
- BEA: tu 01/2027 trang `next-year` se chuyen sang lich 2028; tai `https://www.bea.gov/news/schedule/full` de
  `_goc/bea_2027.html` (script chi lay doan "Year 2027").
- Ky Polymarket moi mo: tim slug nhu tren, them vao `S` cua `_tai_polymarket.py`, chay
  `python -X utf8 du_lieu/tin_tuc/_noi_polymarket.py --them 2027-MM <slug>`; script canh bao neu nhan ket qua la so voi
  TEN_KQ. Ky phai co dong FOMC trong lich (ky = nam-thang theo gio ET cua ngay quyet dinh).

## Viec phai lam sau moi ky FOMC
(Ky 8-9/12/2026: quyet dinh 2026-12-09 14:00 ET = 2026-12-10 02:00 VN - CHUA co ket qua.)
1. Trong vong 2 ngay sau quyet dinh: `python -X utf8 du_lieu/tin_tuc/_noi_polymarket.py` (khong tham so) -> chot chuoi ky vua
   hop (diem da 0/1) va noi tiep cac ky sau. Qua quyet dinh + 2 ngay script bo qua ky do.
2. Tai thong cao `https://www.federalreserve.gov/newsevents/pressreleases/monetaryYYYYMMDDa.htm` vao
   `_goc/fomc_statement_YYYYMMDD.html` (YYYYMMDD = ngay quyet dinh theo ET, vd 20261209); bot_v5/ngu_canh.py trich cau dinh
   huong tu file nay.
3. Them 1 dong vao `fomc_ket_qua_<nam>.csv` (nam cua ngay quyet dinh ET; 2027 chua co file -> tao voi cung header nhu 2026):
   `ngay_quyet_dinh` YYYY-MM-DD (ET), `ky_hop` dung nguyen `ky` trong lich (vd `Hop 8-9/12`), `quyet_dinh`
   giu nguyen / tang 25 bps / cat 25 bps, `thay_doi_bps` 0 / 25 / -25, `dai_lai_suat_sau_hop_pct` vd 3.75-4.00, `phieu`
   tu cum "by a X-Y vote" (trong neu khong co), `phan_doi` cau "Voting against ..." hoac `khong co`, `nguon_url` = URL thong
   cao. Luu y: chay lai `_xay_dung.py` se ghi de fomc_ket_qua_2026.csv tu danh sach `FOMC` trong script (ky 12/2026 dang la
   `None`) -> dong them tay bi mat, tru khi sua `None` thanh `'1209'` (khi do dong FOMC 12/2026 trong lich 2026 doi nguon_url).
4. Khi Fed dang ngay bien ban (~3 tuan sau): 2027 -> tai lai trang Fed + chay `_xay_dung_2027.py`; ky 12/2026 -> them tay
   (script 2027 chi doc panel 2027).

## Cap nhat 05/12/2026 (chieu): lich BLS 2027 da du
bls.gov tra 403 cho curl va Wayback tra 429, nhung mo bang trinh duyet thi binh thuong -> luu 12 trang
`https://www.bls.gov/schedule/2027/MM_sched.htm` bang Chrome cua bot (cong 9333):
`node cong_cu/lay_html.mjs <url> du_lieu/tin_tuc/_goc/bls_2027_MM_sched.html`, roi chay lai `_xay_dung_2027.py`.
Ket qua: 92 su kien (them 12 ky JOLTS, gio 10:00 ET); 36 dong CPI / PPI / NFP lay tu trang BLS trung khop tung ngay voi ban
dung tu lich OMB truoc do (0 dong doi) -> hai nguon xac nhan nhau. Con thieu: bien ban FOMC. Nam sau lam y nhu vay.
