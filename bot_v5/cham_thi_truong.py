#!/usr/bin/env python3
"""Chấm nhận định bot v5 bằng THỊ TRƯỜNG: đúng hướng sau 72h tính từ gio_phat_hanh (thước chính user chốt 24/11/2026).

Cách dùng (từ thư mục gốc repo):
  python -X utf8 bot_v5/cham_thi_truong.py [--ma BTC] [--tu YYYY-MM-DD] [--csv <file ra>] [--offline] [--kiem]
  --ma       chỉ chấm một mã          --tu       chỉ nhận định có ngày phát hành (giờ VN) ≥ ngày này
  --csv      ghi một dòng mỗi (nhận định, khung)
  --offline  chỉ đọc bot_v5/cache/, không gọi mạng
  --kiem     tự kiểm, không cần mạng: in PASS / FAIL, exit 1 nếu có FAIL

Đọc: mọi bot_v5/doi_chieu/<YYYY-MM-DD>_<MÃ>[_n].md, CHỈ phần từ đầu file tới hết mục "Tóm tắt để chấm" — không đọc
"## Kết quả thật" (user ghi tay). Bắt buộc: gio_cat + gio_phat_hanh dạng YYYY-MM-DD HH:MM (giờ VN) ở bảng đầu, và hàng H4
có hướng nhận ra được trong bảng Tóm tắt; thiếu thì BỎ QUA kèm lý do, không đoán. Hướng: bắt đầu bằng "TĂNG" → TANG (kể cả
"TĂNG (hồi kỹ thuật)"), "GIẢM" → GIAM, "PHÂN VÂN" → PV.

Luật chấm (thước chính):
- Giá vào = close nến 15m cuối cùng có giờ ĐÓNG ≤ gio_phat_hanh; giá ra = close nến 15m cuối cùng có giờ đóng
  ≤ gio_phat_hanh + 72h (nen.lay_chuoi — nguồn hiện tại của nen.py). gio_phat_hanh + 72h > lúc chạy → CHƯA TỚI HẠN;
  nến tham chiếu cách mốc > 1 giờ (thiếu dữ liệu / thị trường nghỉ) hoặc lỗi tải giá của mã → THIẾU GIÁ. Cả hai không tính.
- Mỗi khung (H4 là thước chính; D1, W1 báo riêng): ĐÚNG khi TANG và ra > vào, hoặc GIAM và ra < vào;
  lãi % = ±(ra/vào − 1)·100 − 0,1 (phí khứ hồi). PV = không vào lệnh, đếm riêng.
- Mốc trên CÙNG tập thời điểm (đã tới hạn, có giá): luôn TĂNG, luôn GIẢM, giữ view = hướng cùng khung của nhận định liền
  trước cùng mã theo gio_phat_hanh (nhận định đầu của mã không có → loại khỏi mốc này; liền trước là PV → mốc đứng ngoài).
- Cắt: tất cả · từng mã · trước / từ 2026-11-30 (ngày khoá luật gần nhất) · không chồng lấn (mỗi mã chỉ giữ nhận định phát
  hành cách nhận định được giữ trước đó ≥ 72h) · bỏ chạy bù (phát hành > 24h sau gio_cat: nhận định hồi cứu / ghi bù, 72h
  tính từ lúc ghi chứ không từ T của nhận định).
Thước phụ (hàng H4, chỉ làm khi ≥ 80% hàng H4 TĂNG/GIẢM parse sạch): đích = mép gần (so với giá) của vùng đầu tiên ở cột
Đích, mốc sai = số đầu tiên sau "trên/dưới" ở cột "View sai khi" (GIẢM ↔ trên, TĂNG ↔ dưới). ĐÚNG = râu 15m chạm đích trước
khi có nến H4 ĐÓNG qua mốc sai; SAI = ngược lại; còn lại CHƯA RÕ; quét ≤ 14 ngày sau phát hành; giá vào đã qua đích → ĐÃ QUA
(không tính). Số viết tay ("69.337", "2.327,3", "87.610" của OKB) đọc theo cách gần giá vào nhất.
Lệnh theo plan (cách cầm lệnh của user, DESIGN.md "Cách cầm lệnh khi chấm lệnh"): dòng "Chỗ VÀO: … · Chỗ TRÁNH: …" trong
mục Tóm tắt → các vùng = khoảng a–b, hoặc một số đứng ngay sau SHORT/LONG (bỏ giờ, ngày, "phần/nấc N", "trên/dưới X");
chiều của vùng = chữ SHORT/LONG gần nhất đứng trước nó. Lệnh = vùng ĐẦU TIÊN bị râu 15m (mở ≥ gio_phat_hanh) chạm mép gần
(SHORT: high ≥ mép dưới; LONG: low ≤ mép trên) trong ≤ 7 ngày, giá vào = mép gần; không chạm → KHÔNG KHỚP (chưa hết 7
ngày → CHỜ KHỚP, không tính). Thoát: TP = mép gần đích H4 khi râu 15m chạm (từ nến sau nến khớp — trong nến khớp không
biết thứ tự); CẮT = nến H4 đầu tiên có giờ đóng ≥ giờ đóng nến 15m khớp mà ĐÓNG qua mốc sai H4, ra ở giá đóng của nó
(không SL). TP trước khi nến 15m chạm TP đóng ≤ giờ đóng nến H4 cắt. Quét ≤ 14 ngày từ lúc khớp; chưa thoát → ĐANG MỞ,
lãi tạm theo close 15m cuối trong cửa sổ đó, báo riêng, không cộng vào tổng. Lãi = theo chiều lệnh − 0,1%. Loại (đếm
riêng): H4 PHÂN VÂN, thiếu giá phát hành, không có dòng / không có vùng, không parse được, vùng cách giá phát hành > 40%
(coi như parse sai), chỉ có vùng ngược chiều H4, vùng chạm đầu tiên ngược chiều H4, đích / mốc sai H4 không parse được,
đích H4 sai phía giá vào. Mốc trên CÙNG tập (plan đã ngã ngũ TP / CẮT / KHÔNG KHỚP + đã qua 72h): (a) vào thẳng theo
hướng H4 ở giá phát hành giữ 72h (= "Bot" của thước chính), (b) luôn GIẢM 72h.
Theo dõi mốc sai: nhận định mới nhất mỗi mã, mốc ở cột "View sai khi" của H4 / D1 / W1; nến đúng khung (4H / 1D / 1W) đóng
SAU gio_phat_hanh tới nến đã đóng mới nhất → CÒN NGUYÊN hoặc ĐÃ BỊ ĐÓNG QUA (nến đầu tiên).
"""
import argparse, bisect, csv, datetime as dt, math, re, sys, time, unicodedata
from pathlib import Path

DAY = Path(__file__).resolve().parent
sys.path.insert(0, str(DAY))
import nen as NG  # noqa: E402

DOI_CHIEU = DAY / "doi_chieu"
VN = dt.timezone(dt.timedelta(hours=7))
GIO = 3600
HAN = 72 * GIO
LECH_NEN = GIO              # nến tham chiếu đóng sớm hơn mốc quá mức này → THIẾU GIÁ
PHI = 0.1                   # % phí khứ hồi
NGAY_KHOA = "2026-11-30"
CHAY_BU = 24 * GIO
QUET_PHU = 14 * 86400
NGUONG_PHU = 0.8
LECH_GIA_DONG = 3.0         # % giữa "Giá đóng cuối (hồ sơ)" và giá vào → cảnh báo
CHO_KHOP = 7 * 86400
GIU_LENH = 14 * 86400
LECH_VUNG = 0.4             # vùng Chỗ VÀO cách giá phát hành quá mức này → coi như parse sai
KHUNG = ("H4", "D1", "W1")
KHUNG_NEN = {"H4": "4H", "D1": "1D", "W1": "1W"}
TEN_HUONG = {"TANG": "TĂNG", "GIAM": "GIẢM", "PV": "PHÂN VÂN"}
TT_LENH = ("TP", "CẮT", "ĐANG MỞ", "KHÔNG KHỚP", "CHỜ KHỚP")
LOAI_PARSE = ("không parse được Chỗ VÀO", "vùng cách giá phát hành > 40% (coi như parse sai)")
LY_DO_LOAI = ("H4 PHÂN VÂN", "thiếu giá phát hành", "không có dòng Chỗ VÀO", "Chỗ VÀO không có vùng") + LOAI_PARSE + (
    "chỉ có vùng ngược chiều H4", "vùng chạm đầu tiên ngược chiều H4", "đích / mốc sai H4 không parse được",
    "đích H4 sai phía giá vào")

MAU_TEN = re.compile(r"^(\d{4}-\d{2}-\d{2})_([A-Z0-9]+)(?:_(\d+))?\.md$")
MAU_GIO = re.compile(r"(\d{4})-(\d{2})-(\d{2})[ T](\d{1,2}):(\d{2})")
SO = r"(?<![\w.,])(\d[\d.,]*\d|\d)([kK](?!\w))?"
MAU_SO = re.compile(SO)
MAU_VUNG = re.compile(SO + r"(?:\s*[–—-]\s*" + SO + ")?")
MAU_MOC = re.compile(r"(trên|dưới)\s*" + SO, re.I)
MAU_LENH = re.compile(r"\b(SHORT|LONG)\b", re.I)
MAU_KHOANG = re.compile(SO + r"\s*[–—-]\s*" + SO)
MAU_DON = re.compile(r"\b(?:SHORT|LONG)\b(?:\s+(?:chính|lướt|chủ lực))*\s*:?\s*" + SO + r"(?![\d.,]*\d)(?!\s*[–—-]\s*\d)",
                     re.I)
MAU_RAC = re.compile(r"\d{1,2}:\d{2}|\d{1,2}/\d{1,2}(?:/\d{2,4})?|\b(?:phần|nấc)\s*\d+|(?:trên|dưới)\s*\d[\d.,]*", re.I)


# ---------------- đọc file đối chiếu ----------------
def chuan(s):
    return unicodedata.normalize("NFC", s).replace("*", "").strip()


def o_bang(dong):
    return [chuan(x) for x in dong.strip().strip("|").split("|")]


def chuan_huong(o):
    s = chuan(o or "").upper()
    for dau, ma in (("TĂNG", "TANG"), ("GIẢM", "GIAM"), ("PHÂN VÂN", "PV")):
        if s.startswith(dau):
            return ma
    return None


def doc_gio(s):
    m = MAU_GIO.search(s)
    return int(dt.datetime(*map(int, m.groups()), tzinfo=VN).timestamp()) if m else None


def lay_truong(dau, khoa):
    """Giờ ghi sau `khoa` ở dòng đầu tiên có `khoa` (cắt trước khoá giờ khác cùng dòng, vd 'gio_phat_hanh … · gio_cat: …')."""
    for d in dau:
        k = d.find(khoa)
        if k < 0:
            continue
        sau = d[k + len(khoa):]
        for khac in ("gio_live", "gio_cat", "gio_phat_hanh"):
            if khac != khoa and khac in sau:
                sau = sau[:sau.find(khac)]
        return doc_gio(chuan(sau))
    return None


def doc_nhan_dinh(ten, van):
    """(nhận định, None) hoặc (None, lý do bỏ qua)."""
    m = MAU_TEN.match(ten)
    if not m:
        return None, "tên file không theo mẫu <YYYY-MM-DD>_<MÃ>[_n].md"
    dong = unicodedata.normalize("NFC", van).split("\n")
    i_tt = next((k for k, d in enumerate(dong) if re.match(r"^#+\s*Tóm tắt để chấm", chuan(d), re.I)), None)
    if i_tt is None:
        return None, "không có mục \"Tóm tắt để chấm\""
    j_tt = next((k for k in range(i_tt + 1, len(dong)) if dong[k].lstrip().startswith("#")), len(dong))
    i_h2 = next((k for k, d in enumerate(dong) if d.startswith("##")), i_tt)
    dau = dong[:i_h2]
    gio_cat, gio_ph = lay_truong(dau, "gio_cat"), lay_truong(dau, "gio_phat_hanh")
    if gio_cat is None:
        return None, "bảng đầu thiếu gio_cat dạng YYYY-MM-DD HH:MM"
    if gio_ph is None:
        return None, "bảng đầu thiếu gio_phat_hanh dạng YYYY-MM-DD HH:MM"
    if gio_ph < gio_cat:
        return None, "gio_phat_hanh sớm hơn gio_cat"
    gia_dong = None
    for d in dau:
        if "Giá đóng cuối" in d:
            s = MAU_SO.search(" ".join(o_bang(d)[1:]))
            gia_dong = (s[1], bool(s[2])) if s else None
            break

    cot, hang = None, {}
    for d in dong[i_tt + 1:j_tt]:
        if not d.lstrip().startswith("|"):
            continue
        o = o_bang(d)
        if cot is None and o[0].lower().startswith("khung"):
            cot = {}
            for k, x in enumerate(o):
                x = x.lower()
                if x.startswith("hướng"):
                    cot["huong"] = k
                elif x.startswith("đích"):
                    cot["dich"] = k
                elif x.startswith(("view sai", "sai khi")):
                    cot["sai"] = k
            continue
        mk = re.match(r"^(H4|D1|W1)\b", o[0])
        if mk and mk[1] not in hang:
            hang[mk[1]] = o
    cho_vao = None
    for d in dong[i_tt + 1:j_tt]:
        mv = re.match(r"^[-•]?\s*Chỗ VÀO\s*:?\s*(.*)$", chuan(d), re.I)
        if mv:
            cho_vao = re.split(r"Chỗ TRÁNH", mv[1], flags=re.I)[0].strip(" ·;,")
            break
    if cot is None:
        cot = {"huong": 1, "dich": 2, "sai": 4}

    def o_cua(k, ten_cot):
        o, c = hang.get(k), cot.get(ten_cot)
        return o[c] if o and c is not None and c < len(o) else None

    if "H4" not in hang:
        return None, "bảng Tóm tắt không có hàng H4"
    huong = {k: chuan_huong(o_cua(k, "huong")) for k in KHUNG}
    if huong["H4"] is None:
        return None, f"hướng H4 không nhận ra: «{o_cua('H4', 'huong')}»"
    return {"tep": ten, "ma": m[2], "gio_cat": gio_cat, "gio_ph": gio_ph, "gia_dong": gia_dong, "huong": huong,
            "dich_H4": o_cua("H4", "dich"), "sai_H4": o_cua("H4", "sai"), "sai": {k: o_cua(k, "sai") for k in KHUNG},
            "cho_vao": cho_vao}, None


def doc_thu_muc():
    ds, bo = [], []
    for f in sorted(DOI_CHIEU.glob("*.md")):
        p, ly_do = doc_nhan_dinh(f.name, f.read_text(encoding="utf-8"))
        if p:
            ds.append(p)
        else:
            bo.append((f.name, ly_do))
    return ds, bo


# ---------------- số viết tay ----------------
def ung_vien(tok):
    """Các cách đọc một số: '2.327,3' / '2,676.8' rõ; '87.610' / '64,056' (một dấu + đúng 3 chữ số) có 2 cách."""
    tok = tok.rstrip(".,")
    if "." in tok and "," in tok:
        tp = max(tok.rfind("."), tok.rfind(","))
        return [float(re.sub(r"[.,]", "", tok[:tp]) + "." + tok[tp + 1:])]
    dau = "." if "." in tok else "," if "," in tok else None
    if dau is None:
        return [float(tok)]
    phan = tok.split(dau)
    if len(phan) > 2:
        return [float("".join(phan))]
    if len(phan[1]) != 3:
        return [float(phan[0] + "." + phan[1])]
    return [float("".join(phan)), float(phan[0] + "." + phan[1])]


def gia_so(tok, k, ref):
    ds = [x * (1000 if k else 1) for x in ung_vien(tok)]
    if not ref:
        return ds[0]
    return min(ds, key=lambda x: abs(math.log(x / ref)) if x > 0 else math.inf)


def doc_moc(huong, o_sai):
    """(tok, k) của mốc sai "trên/dưới X" khớp hướng (GIẢM ↔ trên, TĂNG ↔ dưới), ngược lại None."""
    if huong not in ("TANG", "GIAM") or not o_sai:
        return None
    m = MAU_MOC.search(o_sai)
    if not m or (m[1].lower() == "trên") != (huong == "GIAM"):
        return None
    return m[2], bool(m[3])


def doc_dich_moc(huong, o_dich, o_sai):
    """([(tok, k)] của vùng đích, (tok, k) mốc sai) nếu parse sạch, ngược lại None — chưa quy ra số (cần giá tham chiếu)."""
    moc = doc_moc(huong, o_sai)
    v = MAU_VUNG.search(o_dich) if o_dich else None
    if not v or not moc:
        return None
    k = bool(v[2] or v[4])
    return [(v[1], k)] + ([(v[3], k)] if v[3] else []), moc


def doc_cho_vao(s, ref):
    """([(chiều, mép dưới, mép trên)] theo thứ tự trong dòng, None) hoặc (None, (lý do loại, chi tiết))."""
    if s is None:
        return None, ("không có dòng Chỗ VÀO", "")
    sach = MAU_RAC.sub(" ", s)
    vung = [(m.start(), (m[1], m[3]), bool(m[2] or m[4])) for m in MAU_KHOANG.finditer(sach)]
    vung += [(m.start(1), (m[1],), bool(m[2])) for m in MAU_DON.finditer(sach)]
    if not vung:
        if MAU_SO.search(sach):
            return None, ("không parse được Chỗ VÀO", "có số nhưng không đọc ra vùng")
        return None, ("Chỗ VÀO không có vùng", "")
    lenh = [(m.end(), m[1].upper()) for m in MAU_LENH.finditer(sach)]
    ra = []
    for vt, toks, k in sorted(vung):
        chieu = [c for e, c in lenh if e <= vt]
        if not chieu:
            return None, ("không parse được Chỗ VÀO", "có vùng không có SHORT/LONG đứng trước")
        gia = sorted(gia_so(t, k, ref) for t in toks)
        if any(abs(x / ref - 1) > LECH_VUNG for x in gia):
            return None, (LOAI_PARSE[1], f"{gia[0]:g}–{gia[-1]:g} so với giá phát hành {ref:g}")
        ra.append((chieu[-1], gia[0], gia[-1]))
    return ra, None


# ---------------- giá ----------------
def tai_nen(ma, tu, den, offline):
    """Nến 15m phủ [tu, den] (lay_chuoi lùi dần từng cửa sổ ~26 ngày) + nến 4H tới `den`."""
    nen, t = {}, den
    while True:
        nguon, ds = NG.lay_chuoi(ma, "15m", t, offline=offline)
        nen.update((n.mo, n) for n in ds)
        if t - NG.CUA_SO["15m"] <= tu:
            break
        t -= NG.CUA_SO["15m"] - GIO
    _, n4 = NG.lay_chuoi(ma, "4H", den, offline=offline)
    return nguon, [nen[k] for k in sorted(nen)], n4


def chon_gia(nen, moc):
    """(close, giờ đóng) của nến cuối cùng có giờ đóng ≤ moc; None nếu không có hoặc nến đó đóng sớm hơn moc > 1 giờ."""
    i = bisect.bisect_right([n.dong for n in nen], moc) - 1
    if i < 0 or moc - nen[i].dong > LECH_NEN:
        return None
    return nen[i].c, nen[i].dong


def trang_thai_gia(gio_ph, nen, bay_gio):
    """(trạng thái, lý do, (giá vào, giờ nến) | None, (giá ra, giờ nến) | None)."""
    vao = chon_gia(nen, gio_ph)
    if gio_ph + HAN > bay_gio:
        return "CHƯA TỚI HẠN", f"tới hạn {NG.s_vn(gio_ph + HAN)} VN", vao, None
    ra = chon_gia(nen, gio_ph + HAN)
    if vao is None:
        return "THIẾU GIÁ", "không có nến 15m đóng trong 1 giờ trước gio_phat_hanh", None, ra
    if ra is None:
        return "THIẾU GIÁ", "không có nến 15m đóng trong 1 giờ trước gio_phat_hanh + 72h", vao, None
    return "ĐÃ CHẤM", "", vao, ra


def ket_qua(huong, vao, ra):
    """(đúng?, lãi % sau phí) cho lệnh theo `huong` giữ 72h."""
    bien = (ra / vao - 1) * 100
    if huong == "TANG":
        return ra > vao, bien - PHI
    return ra < vao, -bien - PHI


def cham_phu(huong, dich, moc, vao, gio_ph, nen15, nen4, bay_gio):
    if (huong == "GIAM" and vao <= dich) or (huong == "TANG" and vao >= dich):
        return "ĐÃ QUA"
    het = min(gio_ph + QUET_PHU, bay_gio)
    cham = next((n.dong for n in nen15 if n.mo >= gio_ph and n.dong <= het
                 and (n.l <= dich if huong == "GIAM" else n.h >= dich)), None)
    gay = next((n.dong for n in nen4 if gio_ph < n.dong <= het
                and (n.c > moc if huong == "GIAM" else n.c < moc)), None)
    if cham is not None and (gay is None or cham <= gay):
        return "ĐÚNG"
    if gay is not None:
        return "SAI"
    return "CHƯA RÕ" if gio_ph + QUET_PHU <= bay_gio else "CHƯA RÕ (chưa hết 14 ngày)"


def cham_tp(chieu, tp, tu, den, nen15):
    """Giờ đóng nến 15m đầu tiên (mở ≥ tu, đóng ≤ den) có râu chạm tp theo chiều lệnh; None nếu không."""
    return next((n.dong for n in nen15 if n.mo >= tu and n.dong <= den
                 and (n.l <= tp if chieu == "SHORT" else n.h >= tp)), None)


def sai_phia(chieu, vao, tp):
    return tp >= vao if chieu == "SHORT" else tp <= vao


def khop_lenh(vung, gio_ph, nen15):
    """(chỉ số vùng, giá vào = mép gần, giờ đóng nến 15m khớp) của vùng đầu tiên bị râu chạm trong 7 ngày; None×3 nếu không.
    Một nến chạm nhiều vùng → vùng có mép gần sát giá mở nến nhất."""
    het = gio_ph + CHO_KHOP
    for n in nen15:
        if n.dong > het:
            break
        if n.mo < gio_ph:
            continue
        cham_ = [(abs((lo if c == "SHORT" else hi) - n.o), i) for i, (c, lo, hi) in enumerate(vung)
                 if (n.h >= lo if c == "SHORT" else n.l <= hi)]
        if cham_:
            i = min(cham_)[1]
            c, lo, hi = vung[i]
            return i, (lo if c == "SHORT" else hi), n.dong
    return None, None, None


def thoat_lenh(chieu, vao, t_khop, tp, moc, nen15, nen4, bay_gio):
    """(TP / CẮT / ĐANG MỞ, giá ra, giờ ra) cho lệnh khớp ở nến 15m đóng lúc t_khop."""
    het = min(t_khop + GIU_LENH, bay_gio)
    t_tp = cham_tp(chieu, tp, t_khop, het, nen15)
    cat = next((n for n in nen4 if t_khop <= n.dong <= het and (n.c > moc if chieu == "SHORT" else n.c < moc)), None)
    if t_tp is not None and (cat is None or t_tp <= cat.dong):
        return "TP", tp, t_tp
    if cat is not None:
        return "CẮT", cat.c, cat.dong
    cuoi = nen15[bisect.bisect_right([n.dong for n in nen15], het) - 1]
    return "ĐANG MỞ", cuoi.c, cuoi.dong


def cham_lenh(p, nen15, nen4, bay_gio):
    """Gắn p["lenh"]: "loai" = lý do loại (None nếu chấm được), "tt" = trạng thái lệnh theo plan Chỗ VÀO."""
    l = p["lenh"] = {"loai": None, "chi_tiet": "", "tt": None, "vung_ds": [], "dich_som": None, "ghi_chu": []}

    def loai(ly_do, chi_tiet=""):
        l["loai"], l["chi_tiet"] = ly_do, chi_tiet

    h4 = p["huong"]["H4"]
    if h4 == "PV":
        return loai("H4 PHÂN VÂN")
    if not p["vao"]:
        return loai("thiếu giá phát hành")
    vung, ly_do = doc_cho_vao(p["cho_vao"], p["vao"])
    if vung is None:
        return loai(*ly_do)
    l["vung_ds"] = vung
    chieu = "SHORT" if h4 == "GIAM" else "LONG"
    if all(c != chieu for c, _, _ in vung):
        return loai("chỉ có vùng ngược chiều H4", ", ".join(f"{c} {lo:g}–{hi:g}" for c, lo, hi in vung))
    if p["dich"] is None or p["moc"] is None:
        return loai("đích / mốc sai H4 không parse được")
    tp, moc = p["dich"], p["moc"]
    if all(sai_phia(c, lo if c == "SHORT" else hi, tp) for c, lo, hi in vung if c == chieu):
        return loai("đích H4 sai phía giá vào", f"mọi vùng {chieu} đều ở phía sai của đích {tp:g}")
    i, vao, t_khop = khop_lenh(vung, p["gio_ph"], nen15)
    if i is None:
        l["tt"] = "KHÔNG KHỚP" if p["gio_ph"] + CHO_KHOP <= bay_gio else "CHỜ KHỚP"
        l["dich_som"] = cham_tp(chieu, tp, p["gio_ph"], p["gio_ph"] + CHO_KHOP, nen15)
        return
    c, lo, hi = vung[i]
    if c != chieu:
        return loai("vùng chạm đầu tiên ngược chiều H4", f"{c} {lo:g}–{hi:g} chạm lúc {NG.s_vn(t_khop)}")
    if sai_phia(c, vao, tp):
        return loai("đích H4 sai phía giá vào", f"vào {vao:g}, đích {tp:g}")
    tt, ra, t_ra = thoat_lenh(c, vao, t_khop, tp, moc, nen15, nen4, bay_gio)
    l.update(tt=tt, chieu=c, vung=(lo, hi), vao=vao, t_khop=t_khop, ra=ra, t_ra=t_ra,
             lai=ket_qua("GIAM" if c == "SHORT" else "TANG", vao, ra)[1], het_14=t_khop + GIU_LENH <= bay_gio)
    if (p["vao"] >= lo) if c == "SHORT" else (p["vao"] <= hi):
        l["ghi_chu"].append("giá phát hành đã chạm vùng → khớp ngay ở mép gần")
    if (vao >= moc) if c == "SHORT" else (vao <= moc):
        l["ghi_chu"].append(f"vào ở phía sai của mốc sai H4 {moc:g}")


def cham(p, nen15, nen4, bay_gio, loi_tai):
    tt, ly_do, vao, ra = trang_thai_gia(p["gio_ph"], nen15, bay_gio)
    if loi_tai and tt == "THIẾU GIÁ":
        ly_do = f"lỗi tải giá: {loi_tai}"
    p["trang_thai"], p["ly_do"] = tt, ly_do
    p["vao"], p["gio_vao"] = vao or (None, None)
    p["ra"], p["gio_ra"] = ra or (None, None)
    dm = doc_dich_moc(p["huong"]["H4"], p["dich_H4"], p["sai_H4"])
    p["phu_sach"], p["phu"], p["dich"], p["moc"] = dm is not None, None, None, None
    if dm and p["vao"]:
        canh = [gia_so(tok, k, p["vao"]) for tok, k in dm[0]]
        p["dich"] = max(canh) if p["huong"]["H4"] == "GIAM" else min(canh)
        p["moc"] = gia_so(*dm[1], p["vao"])
        p["phu"] = cham_phu(p["huong"]["H4"], p["dich"], p["moc"], p["vao"], p["gio_ph"], nen15, nen4, bay_gio)
    cham_lenh(p, nen15, nen4, bay_gio)


# ---------------- tổng hợp ----------------
def wilson(k, n, z=1.96):
    mau = 1 + z * z / n
    tam = (k / n + z * z / (2 * n)) / mau
    nua = z * math.sqrt(k / n * (1 - k / n) / n + z * z / (4 * n * n)) / mau
    return tam - nua, tam + nua


def gan_giu_view(ds):
    truoc = {}
    for p in sorted(ds, key=lambda p: (p["gio_ph"], p["gio_cat"], p["tep"])):
        p["giu"] = truoc.get(p["ma"])
        truoc[p["ma"]] = p["huong"]


def khong_chong_lan(ds):
    giu, cuoi = [], {}
    for p in sorted(ds, key=lambda p: (p["gio_ph"], p["gio_cat"], p["tep"])):
        if p["ma"] not in cuoi or p["gio_ph"] - cuoi[p["ma"]] >= HAN:
            giu.append(p)
            cuoi[p["ma"]] = p["gio_ph"]
    return giu


def chien_luoc(khung):
    return [("Bot", lambda p: p["huong"][khung]), ("Luôn TĂNG", lambda p: "TANG"), ("Luôn GIẢM", lambda p: "GIAM"),
            ("Giữ view", lambda p: (p["giu"] or {}).get(khung))]


def tong_hop(ds, cl):
    t = {"n": 0, "dung": 0, "lai": [], "pv": 0, "khong": 0}
    for p in ds:
        h = cl(p)
        if h is None:
            t["khong"] += 1
        elif h == "PV":
            t["pv"] += 1
        else:
            d, lai = ket_qua(h, p["vao"], p["ra"])
            t["n"] += 1
            t["dung"] += d
            t["lai"].append(lai)
    return t


def ph(x, so=1):
    return f"{x:.{so}f}".replace(".", ",")


def ph_dau(x, so=2):
    return f"{x:+.{so}f}".replace(".", ",")


def in_bang(lat_cat, khung):
    print("| Lát cắt | Chiến lược | n lệnh | Đúng | Tỉ lệ đúng | Wilson 95% | Lãi TB/lệnh | Tổng lãi | Ngoài lệnh |")
    print("|---|---|---|---|---|---|---|---|---|")
    for ten, ds in lat_cat:
        for ten_cl, cl in chien_luoc(khung):
            t = tong_hop(ds, cl)
            ngoai = " · ".join(([f"PV {t['pv']}"] if t["pv"] else []) + ([f"không có {t['khong']}"] if t["khong"] else []))
            if t["n"]:
                lo, hi = wilson(t["dung"], t["n"])
                o = [t["n"], t["dung"], ph(100 * t["dung"] / t["n"]) + "%", f"{ph(100 * lo)}–{ph(100 * hi)}%",
                     ph_dau(sum(t["lai"]) / t["n"]) + "%", ph_dau(sum(t["lai"]), 1) + "%"]
            else:
                o = [0, "—", "—", "—", "—", "—"]
            print(f"| {ten} | {ten_cl} | " + " | ".join(map(str, o)) + f" | {ngoai or '—'} |")


def ket_luan(ten, ds, khung):
    kq = {ten_cl: tong_hop(ds, cl) for ten_cl, cl in chien_luoc(khung)}
    bot = kq.pop("Bot")
    moc = {k: v for k, v in kq.items() if v["n"]}
    if not bot["n"] or not moc:
        return f"Kết luận ({khung}, {ten}): chưa đủ dữ liệu để so (bot {bot['n']} lệnh)."
    ten_m, m = max(moc.items(), key=lambda kv: (kv[1]["dung"] / kv[1]["n"], sum(kv[1]["lai"])))
    tb, tm = bot["dung"] / bot["n"], m["dung"] / m["n"]
    wb, wm = wilson(bot["dung"], bot["n"]), wilson(m["dung"], m["n"])
    so_sanh = "HƠN" if tb > tm else "BẰNG" if tb == tm else "KHÔNG hơn (thua)"
    chong = wb[0] <= wm[1] and wm[0] <= wb[1]
    return (f"Kết luận ({khung}, {ten}): bot đúng {ph(100 * tb)}% (n={bot['n']}, KTC {ph(100 * wb[0])}–{ph(100 * wb[1])}%)"
            f" — {so_sanh} mốc tốt nhất «{ten_m}» {ph(100 * tm)}% (n={m['n']}, KTC {ph(100 * wm[0])}–{ph(100 * wm[1])}%);"
            " hai khoảng tin cậy " + ("CHỒNG nhau → chưa phân biệt được bot với mốc này về thống kê" if chong else
                                      "KHÔNG chồng nhau → khác biệt có ý nghĩa ở mức 95%") +
            f". Tổng lãi: bot {ph_dau(sum(bot['lai']), 1)}% / {bot['n']} lệnh, «{ten_m}» {ph_dau(sum(m['lai']), 1)}%"
            f" / {m['n']} lệnh.")


def ngay(p):
    return NG.s_vn(p["gio_ph"])[:10]


def mau_lenh(nhom):
    """Tập so của plan (đã ngã ngũ TP / CẮT / KHÔNG KHỚP + đã qua 72h) và lãi từng chiến lược trên đúng tập đó."""
    tap = [p for p in nhom if p["lenh"]["tt"] in ("TP", "CẮT", "KHÔNG KHỚP") and p["trang_thai"] == "ĐÃ CHẤM"]
    dong = [p for p in tap if p["lenh"]["tt"] != "KHÔNG KHỚP"]

    def giu(ds_, huong):
        return [ket_qua(huong(p), p["vao"], p["ra"])[1] for p in ds_]

    h4, giam = (lambda p: p["huong"]["H4"]), (lambda p: "GIAM")
    return [("Plan (TP / cắt nến H4 đóng qua mốc sai)", len(tap), [p["lenh"]["lai"] for p in dong]),
            ("(a) Vào thẳng theo H4 ở giá phát hành, giữ 72h", len(tap), giu(tap, h4)),
            ("(b) Luôn GIẢM, giữ 72h", len(tap), giu(tap, giam)),
            ("(a) chỉ trên nhận định plan có lệnh đã đóng", len(dong), giu(dong, h4)),
            ("(b) chỉ trên nhận định plan có lệnh đã đóng", len(dong), giu(dong, giam))]


def in_lenh(ds):
    cd = [p for p in ds if not p["lenh"]["loai"]]
    bi_loai = [p for p in ds if p["lenh"]["loai"]]
    print("\n## Lệnh theo plan — vùng Chỗ VÀO cùng chiều H4, TP = mép gần đích H4, cắt ở giá đóng nến H4 qua mốc sai"
          " (không SL)\n")
    print(f"Trong phạm vi {len(ds)} nhận định: plan chấm được {len(cd)} · loại {len(bi_loai)}. Khớp = râu 15m chạm mép gần"
          " của vùng đầu tiên trong ≤ 7 ngày; quét TP / cắt ≤ 14 ngày từ lúc khớp; phí khứ hồi 0,1%.\n")
    lat = [("Tất cả", cd), (f"Trước {NGAY_KHOA}", [p for p in cd if ngay(p) < NGAY_KHOA]),
           (f"Từ {NGAY_KHOA}", [p for p in cd if ngay(p) >= NGAY_KHOA]), ("Không chồng lấn 72h", khong_chong_lan(cd))]
    print("| Lát cắt | n chấm được | Khớp | TP | Cắt | Đang mở | Không khớp | Chờ khớp (chưa hết 7 ngày) | Tỉ lệ khớp"
          " | Lệnh đã đóng | Lãi > 0 | Tổng lãi đã chốt | Lãi TB/lệnh đóng |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for ten, nhom in lat:
        c = {k: sum(p["lenh"]["tt"] == k for p in nhom) for k in TT_LENH}
        khop = c["TP"] + c["CẮT"] + c["ĐANG MỞ"]
        lai = [p["lenh"]["lai"] for p in nhom if p["lenh"]["tt"] in ("TP", "CẮT")]
        ti = f"{khop}/{khop + c['KHÔNG KHỚP']} = {ph(100 * khop / (khop + c['KHÔNG KHỚP']))}%" if khop + c["KHÔNG KHỚP"] \
            else "—"
        so = [len(lai), sum(x > 0 for x in lai), ph_dau(sum(lai), 1) + "%", ph_dau(sum(lai) / len(lai)) + "%"] if lai \
            else [0, "—", "—", "—"]
        print(f"| {ten} | {len(nhom)} | {khop} | {c['TP']} | {c['CẮT']} | {c['ĐANG MỞ']} | {c['KHÔNG KHỚP']}"
              f" | {c['CHỜ KHỚP']} | {ti} | " + " | ".join(map(str, so)) + " |")

    print("\nSo với mốc trên CÙNG tập: nhận định plan đã ngã ngũ (TP / CẮT / KHÔNG KHỚP) và đã qua 72h. KHÔNG KHỚP = plan"
          " không vào lệnh (0%) trong khi (a) / (b) vẫn vào.\n")
    print("| Lát cắt | Chiến lược | n nhận định | n lệnh | Lãi > 0 | Tổng lãi | Lãi TB/lệnh |")
    print("|---|---|---|---|---|---|---|")
    for ten, nhom in lat:
        for ten_cl, n_nd, lai in mau_lenh(nhom):
            so = [len(lai), sum(x > 0 for x in lai), ph_dau(sum(lai), 1) + "%", ph_dau(sum(lai) / len(lai)) + "%"] \
                if lai else [0, "—", "—", "—"]
            print(f"| {ten} | {ten_cl} | {n_nd} | " + " | ".join(map(str, so)) + " |")
    print()
    for ten, nhom in (lat[0], lat[3]):
        (_, n_nd, lp), (_, _, la), (_, _, lb) = mau_lenh(nhom)[:3]
        if not n_nd:
            print(f"- Kết luận (plan, {ten.lower()}): chưa có nhận định nào đã ngã ngũ.")
            continue
        sp, sa, sb = sum(lp), sum(la), sum(lb)
        print(f"- Kết luận (plan, {ten.lower()}): trên cùng {n_nd} nhận định, plan {ph_dau(sp, 1)}% / {len(lp)} lệnh —"
              f" {'HƠN' if sp > sa else 'THUA'} (a) {ph_dau(sa, 1)}% / {len(la)} lệnh,"
              f" {'HƠN' if sp > sb else 'THUA'} (b) {ph_dau(sb, 1)}% / {len(lb)} lệnh (tổng lãi; chưa kiểm định thống kê).")

    print("\nLoại (mỗi nhận định một lý do, xét theo thứ tự):")
    for ld in LY_DO_LOAI:
        nhom = [p for p in bi_loai if p["lenh"]["loai"] == ld]
        if not nhom:
            continue
        if ld in LOAI_PARSE:
            print(f"- {ld}: {len(nhom)}")
            for p in nhom:
                ct = f" [{p['lenh']['chi_tiet']}]" if p["lenh"]["chi_tiet"] else ""
                print(f"  - {p['tep']}{ct}: «{(p['cho_vao'] or '')[:120]}»")
        else:
            print(f"- {ld}: {len(nhom)} — " + ", ".join(
                p["tep"] + (f" ({p['lenh']['chi_tiet']})" if p["lenh"]["chi_tiet"] else "") for p in nhom))

    thang = [p for p in cd if p["lenh"]["tt"] in ("KHÔNG KHỚP", "CHỜ KHỚP") and p["lenh"]["dich_som"]]
    print(f"\nKHÔNG KHỚP mà giá đi thẳng tới đích H4 (râu chạm mép gần đích trong 7 ngày chờ, không chạm vùng vào nào):"
          f" {sum(p['lenh']['tt'] == 'KHÔNG KHỚP' for p in thang)}"
          f" (+ {sum(p['lenh']['tt'] == 'CHỜ KHỚP' for p in thang)} chưa hết 7 ngày)")
    for p in thang:
        chieu = "SHORT" if p["huong"]["H4"] == "GIAM" else "LONG"
        gan = min(((lo if c == "SHORT" else hi) for c, lo, hi in p["lenh"]["vung_ds"] if c == chieu),
                  key=lambda x: abs(x - p["vao"]))
        them = (" · đích đã qua lúc phát hành" if p["phu"] == "ĐÃ QUA" else "") + \
            (" · CHỜ KHỚP (chưa hết 7 ngày)" if p["lenh"]["tt"] == "CHỜ KHỚP" else "")
        print(f"- {p['tep']}: giá phát hành {p['vao']:g}, mép vùng {chieu} gần nhất {gan:g}"
              f" ({ph_dau((gan / p['vao'] - 1) * 100, 1)}%), đích {p['dich']:g} chạm lúc"
              f" {NG.s_vn(p['lenh']['dich_som'])}{them}")

    mo = [p for p in cd if p["lenh"]["tt"] == "ĐANG MỞ"]
    print(f"\nĐANG MỞ (lãi TẠM, không cộng vào tổng đã chốt): {len(mo)}")
    for p in mo:
        l = p["lenh"]
        print(f"- {p['tep']}: {l['chieu']} vào {l['vao']:g} lúc {NG.s_vn(l['t_khop'])}, close 15m {l['ra']:g} lúc"
              f" {NG.s_vn(l['t_ra'])} → tạm {ph_dau(l['lai'])}% ({'hết' if l['het_14'] else 'chưa hết'} 14 ngày)")

    print("\nChi tiết từng nhận định chấm được:\n")
    print("| Tệp | Phát hành | H4 | Vùng khớp | Vào · lúc khớp | Kết quả | Ra · lúc | Lãi % | (a) 72h | Ghi chú |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for p in sorted(cd, key=lambda p: (p["gio_ph"], p["tep"])):
        l = p["lenh"]
        a72 = ph_dau(ket_qua(p["huong"]["H4"], p["vao"], p["ra"])[1]) + "%" if p["trang_thai"] == "ĐÃ CHẤM" else \
            p["trang_thai"].lower()
        if "vao" in l:
            o = [f"{l['chieu']} {l['vung'][0]:g}–{l['vung'][1]:g}", f"{l['vao']:g} · {NG.s_vn(l['t_khop'])}",
                 l["tt"] + (" (tạm)" if l["tt"] == "ĐANG MỞ" else ""), f"{l['ra']:g} · {NG.s_vn(l['t_ra'])}",
                 ph_dau(l["lai"]) + "%"]
        else:
            o = ["—", "—", l["tt"], "—", "—"]
        gc = l["ghi_chu"] + ([f"đích chạm lúc {NG.s_vn(l['dich_som'])}"] if l["dich_som"] else []) + \
            (["chạy bù"] if p["gio_ph"] - p["gio_cat"] > CHAY_BU else [])
        print(f"| {p['tep']} | {NG.s_vn(p['gio_ph'])} | {TEN_HUONG[p['huong']['H4']]} | " + " | ".join(o)
              + f" | {a72} | {'; '.join(gc) or '—'} |")


def trang_thai_moc(huong, moc, gio_ph, nen):
    """Nến đầu tiên ĐÓNG sau gio_ph có giá đóng qua mốc sai (GIẢM: trên, TĂNG: dưới); None = còn nguyên."""
    return next((n for n in nen if n.dong > gio_ph and (n.c > moc if huong == "GIAM" else n.c < moc)), None)


def in_theo_doi(moi_nhat, nen_td):
    print("\n## Theo dõi mốc sai — nhận định mới nhất mỗi mã, nến đúng khung ĐÓNG sau gio_phat_hanh\n")
    print("| Mã | Nhận định (phát hành) | Khung | Hướng | Mốc sai | Trạng thái | Nến đã đóng mới nhất |")
    print("|---|---|---|---|---|---|---|")
    for ma, p in sorted(moi_nhat.items()):
        nd = f"{p['tep']} ({NG.s_vn(p['gio_ph'])})"
        for k in KHUNG:
            h = p["huong"][k]
            dau = f"| {ma} | {nd} | {k} | {TEN_HUONG.get(h, '—')} | "
            if isinstance(nen_td.get(ma), str):
                print(dau + f"— | lỗi tải nến: {nen_td[ma]} | — |")
                continue
            nen = nen_td[ma][k]
            dm = doc_moc(h, p["sai"][k])
            if not nen:
                print(dau + "— | không có nến | — |")
                continue
            sau = sum(n.dong > p["gio_ph"] for n in nen)
            cuoi = f"{NG.s_vn(nen[-1].dong)} · {nen[-1].c:g}"
            if dm is None:
                vi_sao = "PHÂN VÂN" if h == "PV" else f"không parse được: «{p['sai'][k] or ''}»"
                print(dau + f"không có mốc ({vi_sao}) | — | {cuoi} |")
                continue
            moc = gia_so(*dm, p["vao"] or nen[-1].c)
            gay = trang_thai_moc(h, moc, p["gio_ph"], nen)
            tt = f"ĐÃ BỊ ĐÓNG QUA lúc {NG.s_vn(gay.dong)} (giá đóng {gay.c:g})" if gay else \
                "CÒN NGUYÊN" + ("" if sau else f" (chưa có nến {k} nào đóng sau phát hành)")
            print(dau + f"nến {k} ĐÓNG {'trên' if h == 'GIAM' else 'dưới'} {moc:g} | {tt} | {cuoi}"
                  f" ({ph_dau((nen[-1].c / moc - 1) * 100, 1)}% so với mốc); {sau} nến đóng sau phát hành |")


def in_bao_cao(ds, bo, so_file, so_parse, nguon, boi_canh, bay_gio):
    da = [p for p in ds if p["trang_thai"] == "ĐÃ CHẤM"]
    kcl = khong_chong_lan(da)
    for p in ds:
        p["kcl"] = p in kcl
    ma_ds = sorted({p["ma"] for p in da})
    print(f"# Chấm thị trường — đúng hướng sau 72h từ gio_phat_hanh (chạy lúc {NG.s_vn(bay_gio)} VN)\n")
    print(f"Đọc {so_file} file đối chiếu: parse được {so_parse}, bỏ qua {len(bo)}. Trong phạm vi chấm {len(ds)} nhận định"
          f" → đã chấm {len(da)} · chưa tới hạn {sum(p['trang_thai'] == 'CHƯA TỚI HẠN' for p in ds)}"
          f" · thiếu giá {sum(p['trang_thai'] == 'THIẾU GIÁ' for p in ds)}.")
    for ma in sorted(nguon):
        bc = boi_canh.get(ma)
        them = (f"; giá {NG.s_vn(bc[0])[:10]} {bc[1]:g} → {NG.s_vn(bc[2])[:10]} {bc[3]:g}"
                f" ({ph_dau((bc[3] / bc[1] - 1) * 100, 1)}%)") if bc else ""
        print(f"- {ma}: {nguon[ma]}{them}")

    print("\n## Thước chính — hướng H4 sau 72h (phí khứ hồi 0,1%)\n")
    lat = ([("Tất cả", da)] + [(f"Mã {m}", [p for p in da if p["ma"] == m]) for m in ma_ds]
           + [(f"Trước {NGAY_KHOA}", [p for p in da if ngay(p) < NGAY_KHOA]),
              (f"Từ {NGAY_KHOA}", [p for p in da if ngay(p) >= NGAY_KHOA]),
              ("Không chồng lấn 72h", kcl),
              ("Bỏ chạy bù (phát hành > 24h sau gio_cat)", [p for p in da if p["gio_ph"] - p["gio_cat"] <= CHAY_BU])])
    in_bang(lat, "H4")
    print()
    for ten, ds_lat in (("tất cả", da), ("không chồng lấn 72h", kcl), (f"từ {NGAY_KHOA}", lat[-3][1]),
                        ("bỏ chạy bù", lat[-1][1])):
        print("- " + ket_luan(ten, ds_lat, "H4"))
    dem = {h: sum(p["huong"]["H4"] == h for p in da) for h in ("TANG", "GIAM", "PV")}
    print(f"- Bot H4 trên {len(da)} nhận định đã chấm: GIẢM {dem['GIAM']} · TĂNG {dem['TANG']} · PHÂN VÂN {dem['PV']}.")
    print("- Lưu ý: các nhận định không độc lập (cửa sổ 72h chồng nhau, nhiều mã cùng chiều với BTC) → KTC Wilson ở trên"
          " hẹp hơn thực tế; dòng \"Không chồng lấn 72h\" gần mẫu độc lập theo thời gian hơn nhưng vẫn còn tương quan giữa"
          " các mã.")

    for khung in ("D1", "W1"):
        print(f"\n## {khung} — hướng {khung} chấm cùng thước 72h (báo riêng; giữ view = hướng {khung} liền trước)\n")
        in_bang([("Tất cả", da), ("Không chồng lấn 72h", kcl), (f"Từ {NGAY_KHOA}", lat[-3][1])], khung)
        print("\n- " + ket_luan("tất cả", da, khung))

    print("\n## Thước phụ — H4 chạm đích (mép gần) trước khi nến H4 ĐÓNG qua mốc sai, quét ≤ 14 ngày\n")
    co_huong = [p for p in ds if p["huong"]["H4"] in ("TANG", "GIAM")]
    sach = [p for p in co_huong if p["phu_sach"]]
    if not co_huong or len(sach) / len(co_huong) < NGUONG_PHU:
        print(f"BỎ thước phụ: chỉ {len(sach)}/{len(co_huong)} hàng H4 TĂNG/GIẢM parse sạch đích + mốc sai (< 80%).")
    else:
        print(f"Parse sạch {len(sach)}/{len(co_huong)} hàng H4 TĂNG/GIẢM ({ph(100 * len(sach) / len(co_huong))}%)."
              " Không có mốc so sánh cho thước này — chỉ để chẩn đoán đích / mốc sai.\n")
        print("| Lát cắt | n có giá | ĐÚNG | SAI | CHƯA RÕ (hết 14 ngày) | CHƯA RÕ (chưa hết 14 ngày) | ĐÃ QUA lúc phát hành"
              " | ĐÚNG / (ĐÚNG+SAI) | Wilson 95% |")
        print("|---|---|---|---|---|---|---|---|---|")
        co_gia = [p for p in sach if p["phu"]]
        for ten, nhom in (("Tất cả", co_gia), (f"Trước {NGAY_KHOA}", [p for p in co_gia if ngay(p) < NGAY_KHOA]),
                          (f"Từ {NGAY_KHOA}", [p for p in co_gia if ngay(p) >= NGAY_KHOA])):
            c = {k: sum(p["phu"] == k for p in nhom) for k in ("ĐÚNG", "SAI", "CHƯA RÕ", "CHƯA RÕ (chưa hết 14 ngày)",
                                                                 "ĐÃ QUA")}
            ds_ = c["ĐÚNG"] + c["SAI"]
            ti = f"{ph(100 * c['ĐÚNG'] / ds_)}%" if ds_ else "—"
            w = "{}–{}%".format(*(ph(100 * x) for x in wilson(c["ĐÚNG"], ds_))) if ds_ else "—"
            print(f"| {ten} | {len(nhom)} | {c['ĐÚNG']} | {c['SAI']} | {c['CHƯA RÕ']} | {c['CHƯA RÕ (chưa hết 14 ngày)']}"
                  f" | {c['ĐÃ QUA']} | {ti} | {w} |")
        khong_sach = [p["tep"] for p in co_huong if not p["phu_sach"]]
        if khong_sach:
            print("\nHàng H4 không parse sạch đích / mốc sai: " + ", ".join(khong_sach))

    in_lenh(ds)

    print("\n## Chưa tới hạn (không tính)\n")
    for p in ds:
        if p["trang_thai"] == "CHƯA TỚI HẠN":
            print(f"- {p['tep']} — phát hành {NG.s_vn(p['gio_ph'])}, {p['ly_do']}")
    print("\n## Thiếu giá (không tính)\n")
    for p in ds:
        if p["trang_thai"] == "THIẾU GIÁ":
            print(f"- {p['tep']} — {p['ly_do']}")
    print("\n## File bỏ qua\n")
    for ten, ly_do in bo:
        print(f"- {ten} — {ly_do}")
    print("\n## Cảnh báo dữ liệu\n")
    for p in ds:
        tre = (p["gio_ph"] - p["gio_cat"]) / GIO
        if tre * GIO > CHAY_BU:
            print(f"- {p['tep']}: phát hành {NG.s_vn(p['gio_ph'])}, sau gio_cat {NG.s_vn(p['gio_cat'])} {ph(tre, 0)} giờ"
                  " (chạy bù / hồi cứu — 72h đo từ lúc ghi, không từ T)")
    for p in ds:
        if p["gia_dong"] and p["vao"]:
            g = gia_so(*p["gia_dong"], p["vao"])
            if abs(g / p["vao"] - 1) * 100 > LECH_GIA_DONG:
                print(f"- {p['tep']}: giá đóng cuối (hồ sơ) {g:g} lệch giá vào {p['vao']:g}"
                      f" {ph_dau((p['vao'] / g - 1) * 100, 1)}% (giá đã chạy giữa gio_cat và gio_phat_hanh, hoặc khác nguồn)")


def ghi_csv(duong, ds):
    with open(duong, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tep", "ma", "gio_cat", "gio_phat_hanh", "khung", "huong", "trang_thai", "ly_do", "gia_vao",
                    "gio_nen_vao", "gia_ra", "gio_nen_ra", "dung", "lai_pct", "giu_view", "khong_chong_lan", "chay_bu",
                    "gia_dong_cuoi", "phu_dich", "phu_moc_sai", "phu_ket_qua"])
        for p in sorted(ds, key=lambda p: (p["gio_ph"], p["tep"])):
            for k in KHUNG:
                h = p["huong"][k]
                d = lai = ""
                if p["trang_thai"] == "ĐÃ CHẤM" and h in ("TANG", "GIAM"):
                    d, lai = ket_qua(h, p["vao"], p["ra"])
                    d, lai = int(d), round(lai, 4)
                h4 = k == "H4"
                w.writerow([p["tep"], p["ma"], NG.s_vn(p["gio_cat"]), NG.s_vn(p["gio_ph"]), k, h or "",
                            p["trang_thai"], p["ly_do"], p["vao"] or "", NG.s_vn(p["gio_vao"]) if p["gio_vao"] else "",
                            p["ra"] or "", NG.s_vn(p["gio_ra"]) if p["gio_ra"] else "", d, lai,
                            (p["giu"] or {}).get(k) or "", int(p.get("kcl", False)),
                            int(p["gio_ph"] - p["gio_cat"] > CHAY_BU),
                            gia_so(*p["gia_dong"], p["vao"]) if p["gia_dong"] else "",
                            p["dich"] if h4 and p["dich"] else "", p["moc"] if h4 and p["moc"] else "",
                            p["phu"] if h4 and p["phu"] else ""])


# ---------------- tự kiểm ----------------
MAU_CHUAN = """# BTC 4H — nhận định tại 2026-11-20 13:00 VN

| Trường | Giá trị |
|---|---|
| gio_live (giờ user yêu cầu) | 2026-11-20 13:55 |
| gio_cat (nến cuối đã đóng dùng làm dữ liệu) | 2026-11-20 13:00 VN |
| gio_phat_hanh (giờ bot trả lời) | 2026-11-20 14:00 |
| Giá đóng cuối (hồ sơ) | 61,888 |

## Nhận định của bot
### 1. Kết luận
| Khung | Hướng | Độ chắc | Vì sao |
|---|---|---|---|
| H4 | TĂNG | vừa | bảng ngoài mục Tóm tắt — không được dùng |

## Tóm tắt để chấm
| Khung | Hướng | Đích của khung này (theo hướng của chính nó) | Hạn | View sai khi (nến đóng) |
|---|---|---|---|---|
| H4 | GIẢM | 61,000–61,300 | 21/11 11:00 | nến H4 ĐÓNG trên 64,056 |
| D1 | TĂNG (hồi kỹ thuật) | 63,000–63,500 | ~23/11 | nến D1 ĐÓNG dưới 60,100 |
| W1 | PHÂN VÂN (CHỜ) | chờ nến W1 ĐÓNG trên 66,924 / dưới 57,700 | — | — |
Chỗ VÀO: SHORT 62,950–63,400 · Chỗ TRÁNH: long bắt đáy

## Kết quả thật (USER ghi sau — bot không điền, không đọc phần này khi nhận định)
| H4 | TĂNG | user ghi tay — không được đọc | | |
"""

MAU_LECH = """# ETH 4H — nhận định tại 2026-11-04 19:00 VN

| Trường | Giá trị |
|---|---|
| gio_cat | **2026-11-04 19:00 VN** (H4) · 2026-11-04 22:00 VN (H1, chỉ để chọn điểm vào) |
| gio_phat_hanh | 2026-11-04 22:32 VN — giờ lưu bản nhận định |
| Giá đóng cuối (hồ sơ) | 2.327,3 (H4 19:00) · 2.378,4 (H1 22:00) |

## Nhận định của bot
lời bình…

### **Tóm tắt để chấm**
| Khung | **Hướng** | Đích chính | View sai khi |
|---|---|---|---|
| **H4** | **TĂNG (hồi kỹ thuật)** | 2.410–2.425 (nấc 2: 2.460–2.470) | nến H4 ĐÓNG dưới 2.236,0 |
| W1 | GIẢM (điều chỉnh) | 2,110–2,150 | nến W1 ĐÓNG trên 2,463.9 |
Chỗ VÀO: LONG 2.330–2.345
(File KHÔNG mù — ghi chú thêm.)

## Kết quả thật — USER ghi sau
| H4 | GIẢM | … |
"""


def nen_gia(dau, so, buoc=900, gia=lambda i: 100.0 + i):
    return [NG.NenGia(dau + i * buoc, dau + (i + 1) * buoc, gia(i), gia(i) + 0.5, gia(i) - 0.5, gia(i), 1.0, "")
            for i in range(so)]


def tu_kiem():
    loi = []

    def kiem(dk, ten):
        print(("PASS " if dk else "FAIL ") + ten)
        if not dk:
            loi.append(ten)

    def vn(s):
        return int(dt.datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=VN).timestamp())

    # (1) parse
    p, _ = doc_nhan_dinh("2026-11-20_BTC.md", MAU_CHUAN)
    kiem(p is not None and p["ma"] == "BTC" and p["gio_cat"] == vn("2026-11-20 13:00")
         and p["gio_ph"] == vn("2026-11-20 14:00") and p["huong"] == {"H4": "GIAM", "D1": "TANG", "W1": "PV"},
         "parse mẫu chuẩn: mã, gio_cat, gio_phat_hanh; H4 GIẢM / D1 'TĂNG (hồi kỹ thuật)' → TANG / W1 'PHÂN VÂN (CHỜ)' → PV;"
         " không lấy hàng H4 ở bảng Kết luận hay ở '## Kết quả thật'")
    kiem(p is not None and gia_so(*p["gia_dong"], 61900) == 61888, "parse mẫu chuẩn: giá đóng cuối 61,888")
    dm = doc_dich_moc(p["huong"]["H4"], p["dich_H4"], p["sai_H4"]) if p else None
    kiem(dm is not None and max(gia_so(t, k, 61900) for t, k in dm[0]) == 61300 and gia_so(*dm[1], 61900) == 64056,
         "thước phụ mẫu chuẩn: GIẢM → mép gần 61,300, mốc sai trên 64,056")
    p, _ = doc_nhan_dinh("2026-11-04_ETH_3.md", MAU_LECH)
    kiem(p is not None and p["ma"] == "ETH" and p["gio_cat"] == vn("2026-11-04 19:00")
         and p["gio_ph"] == vn("2026-11-04 22:32") and p["huong"] == {"H4": "TANG", "D1": None, "W1": "GIAM"},
         "parse mẫu lệch (đậm, '###', thiếu cột Hạn, thiếu hàng D1, giờ kèm ghi chú, hai giờ trên một ô, đuôi _3)")
    dm = doc_dich_moc(p["huong"]["H4"], p["dich_H4"], p["sai_H4"]) if p else None
    kiem(p is not None and gia_so(*p["gia_dong"], 2350) == 2327.3 and dm is not None
         and min(gia_so(t, k, 2350) for t, k in dm[0]) == 2410 and gia_so(*dm[1], 2350) == 2236.0,
         "mẫu lệch: giá đóng '2.327,3' = 2327,3; TĂNG → mép gần 2.410 (bỏ nấc 2), mốc sai dưới 2.236,0")
    hong = {
        "không có mục Tóm tắt": ("2026-11-20_BTC.md", MAU_CHUAN.split("## Tóm tắt")[0], "Tóm tắt"),
        "thiếu gio_phat_hanh": ("2026-11-20_BTC.md", re.sub(r"\| gio_phat_hanh.*\n", "", MAU_CHUAN), "gio_phat_hanh"),
        "gio_cat không có ngày": ("2026-11-20_BTC.md", MAU_CHUAN.replace("| 2026-11-20 13:00 VN |", "| H4 đóng 13:00 |"),
                                  "gio_cat"),
        "hướng H4 'CHỜ'": ("2026-11-20_BTC.md", MAU_CHUAN.replace("| H4 | GIẢM |", "| H4 | CHỜ |"), "hướng H4"),
        "không có hàng H4": ("2026-11-20_BTC.md", MAU_CHUAN.replace("| H4 | GIẢM |", "| H1 | GIẢM |"), "hàng H4"),
        "tên file XEP_HANG_20_COIN": ("2026-11-03_XEP_HANG_20_COIN.md", MAU_CHUAN, "tên file"),
        "gio_phat_hanh < gio_cat": ("2026-11-20_BTC.md", MAU_CHUAN.replace("| 2026-11-20 14:00 |", "| 2026-11-20 12:00 |"),
                                    "sớm hơn"),
    }
    for ten, (tep, van, khoa) in hong.items():
        p, ly_do = doc_nhan_dinh(tep, van)
        kiem(p is None and khoa in (ly_do or ""), f"mẫu thiếu trường bị BỎ QUA kèm lý do: {ten} → «{ly_do}»")
    kiem(doc_dich_moc("GIAM", "61,000–61,300", "nến H4 ĐÓNG dưới 59,000") is None
         and doc_dich_moc("PV", "chờ nến H4 ĐÓNG dưới 59,554 / trên 62,207", "—") is None,
         "thước phụ: mốc sai ngược hướng (GIẢM mà 'dưới') hoặc PV → không parse sạch")

    # (2) số viết tay
    ca = [("87.610", False, 88, 87.61), ("60.430", False, 60000, 60430), ("2.327,3", False, 2300, 2327.3),
          ("2,676.8", False, 2700, 2676.8), ("41,7", True, 43000, 41700), ("599,92", False, 590, 599.92),
          ("1.041", False, 919, 1041), ("120.19", False, 120, 120.19)]
    sai = [(t, gia_so(t, k, r), x) for t, k, r, x in ca if abs(gia_so(t, k, r) - x) > 1e-9]
    kiem(not sai, f"đọc số viết tay theo giá tham chiếu ({len(ca)} ca){'' if not sai else ' — sai: ' + str(sai)}")

    # (3) chọn giá vào / ra trên nến giả
    t0 = vn("2026-11-20 14:07")
    goc = vn("2026-11-20 09:00")
    nen = nen_gia(goc, 400)                     # nến 15m 09:00 → +100h, close = 100 + i
    tt, _, vao, ra = trang_thai_gia(t0, nen, t0 + 80 * GIO)
    i_vao = (vn("2026-11-20 14:00") - goc) // 900 - 1
    i_ra = (vn("2026-11-23 14:00") - goc) // 900 - 1
    kiem(tt == "ĐÃ CHẤM" and vao == (100.0 + i_vao, vn("2026-11-20 14:00"))
         and ra == (100.0 + i_ra, vn("2026-11-23 14:00")),
         "giá vào = close nến đóng 14:00 (≤ 14:07), KHÔNG lấy nến đóng 14:15 sau gio_phat_hanh; giá ra = nến đóng"
         " 14:00 ba ngày sau")
    _, _, vao2, _ = trang_thai_gia(vn("2026-11-20 14:00"), nen, t0 + 80 * GIO)
    kiem(vao2 == (100.0 + i_vao, vn("2026-11-20 14:00")), "nến đóng ĐÚNG lúc gio_phat_hanh được làm giá vào")
    tt, ly_do, _, _ = trang_thai_gia(t0, nen, t0 + 71 * GIO)
    kiem(tt == "CHƯA TỚI HẠN", f"nhận định mới 71h → CHƯA TỚI HẠN, không tính ({ly_do})")
    thung = [n for n in nen if not (t0 - 2 * GIO < n.dong <= t0)]
    tt, ly_do, _, _ = trang_thai_gia(t0, thung, t0 + 80 * GIO)
    kiem(tt == "THIẾU GIÁ", f"nến 15m cuối trước gio_phat_hanh cách > 1 giờ → THIẾU GIÁ ({ly_do})")
    kiem(trang_thai_gia(t0, [], t0 + 80 * GIO)[0] == "THIẾU GIÁ", "không có nến (lỗi tải) → THIẾU GIÁ")
    d1, l1 = ket_qua("GIAM", 100.0, 90.0)
    d2, l2 = ket_qua("TANG", 100.0, 90.0)
    d3, _ = ket_qua("TANG", 100.0, 100.0)
    kiem(d1 and abs(l1 - 9.9) < 1e-9 and not d2 and abs(l2 + 10.1) < 1e-9 and not d3,
         "GIẢM 100 → 90: đúng, +9,9% sau phí; TĂNG: sai, −10,1%; giá đứng yên: sai")

    # (4) Wilson — tính tay 7/10: tâm (0,7 + 1,9208/10)/1,38416 = 0,644492; nửa 1,96·√(0,021 + 0,009604)/1,38416 = 0,247718
    lo, hi = wilson(7, 10)
    kiem(abs(lo - 0.396774) < 1e-5 and abs(hi - 0.892210) < 1e-5, f"Wilson 95% 7/10 = {lo:.6f}–{hi:.6f} (tay 0,396774–0,892210)")

    # (5) giữ view + không chồng lấn
    ds = [{"tep": f"f{i}", "ma": ma, "gio_cat": g, "gio_ph": g, "huong": {"H4": h, "D1": None, "W1": None}}
          for i, (ma, g, h) in enumerate([("BTC", 0, "GIAM"), ("BTC", 24 * GIO, "PV"), ("ETH", 30 * GIO, "TANG"),
                                          ("BTC", 80 * GIO, "TANG"), ("BTC", 100 * GIO, "GIAM"),
                                          ("BTC", 160 * GIO, "GIAM")])]
    gan_giu_view(ds)
    kiem([(p["giu"] or {}).get("H4") for p in ds] == [None, "GIAM", None, "PV", "TANG", "GIAM"],
         "giữ view = hướng H4 nhận định liền trước CÙNG mã (đầu mỗi mã: không có)")
    kiem([p["tep"] for p in khong_chong_lan(ds)] == ["f0", "f2", "f3", "f5"],
         "không chồng lấn: mỗi mã giữ nhận định cách nhận định được giữ trước ≥ 72h (BTC 0h, 80h, 160h; ETH 30h)")

    # (6) thước phụ trên nến giả: GIẢM, đích 95, mốc sai 110
    t1 = vn("2026-11-20 11:00")
    n15 = nen_gia(t1, 200, gia=lambda i: 100.0 - i * 0.1)        # giảm đều, chạm 95 sau ~45 nến
    n4 = nen_gia(t1, 10, buoc=4 * GIO, gia=lambda i: 100.0)
    kiem(cham_phu("GIAM", 95.0, 110.0, 100.0, t1, n15, n4, t1 + 20 * 86400) == "ĐÚNG",
         "thước phụ: râu 15m chạm đích trước, không nến H4 nào đóng qua mốc sai → ĐÚNG")
    n4_gay = nen_gia(t1, 10, buoc=4 * GIO, gia=lambda i: 111.0)
    kiem(cham_phu("GIAM", 95.0, 110.0, 100.0, t1, n15, n4_gay, t1 + 20 * 86400) == "SAI",
         "thước phụ: nến H4 đầu tiên đóng 111 > mốc sai 110 trước khi chạm đích → SAI")
    kiem(cham_phu("GIAM", 101.0, 110.0, 100.0, t1, n15, n4, t1 + 20 * 86400) == "ĐÃ QUA",
         "thước phụ: giá vào đã dưới đích GIẢM → ĐÃ QUA (không tính)")

    # (7) Lệnh theo plan — đọc dòng Chỗ VÀO
    p, _ = doc_nhan_dinh("2026-11-20_BTC.md", MAU_CHUAN + "Chỗ VÀO: LONG 50,000–50,100\n")
    kiem(p is not None and p["cho_vao"] == "SHORT 62,950–63,400" and p["sai"]["D1"] == "nến D1 ĐÓNG dưới 60,100",
         "file đối chiếu: lấy dòng Chỗ VÀO trong mục Tóm tắt (cắt trước 'Chỗ TRÁNH'), không lấy dòng ở '## Kết quả thật';"
         " lấy cột View sai khi của D1")
    p, _ = doc_nhan_dinh("2026-11-04_ETH_3.md", MAU_LECH)
    kiem(p is not None and p["cho_vao"] == "LONG 2.330–2.345", "mẫu lệch: dòng Chỗ VÀO không có Chỗ TRÁNH")
    ca_vao = [
        ("SHORT phần 1 48,9–49,5k · SHORT phần 2 51,6–52,0k", 47000,
         [("SHORT", 48900, 49500), ("SHORT", 51600, 52000)]),
        ("SHORT 60,600–60,950 + 61,350–61,800 (chia entry)", 59000, [("SHORT", 60600, 60950), ("SHORT", 61350, 61800)]),
        ("lướt short H1 62,950–63,400 (chờ nến, bỏ khi H1 ĐÓNG trên 63,392); SHORT chính 69,300–70,200 + 71,300–72,200",
         61900, [("SHORT", 62950, 63400), ("SHORT", 69300, 70200), ("SHORT", 71300, 72200)]),
        ("SHORT chính 1.982–2.004 + 2.080–2.110 (chờ nến); lướt short 1.817–1.835", 1780,
         [("SHORT", 1982, 2004), ("SHORT", 2080, 2110), ("SHORT", 1817, 1835)]),
        ("LONG 1,120–1,135 (short chỉ lướt 1,235–1,247)", 1180, [("LONG", 1120, 1135), ("SHORT", 1235, 1247)]),
        ("SHORT 79.200–79.800, chỉ sau khi nến H4 23:00 ĐÓNG lại dưới 79.860 và có tín hiệu H1", 78000,
         [("SHORT", 79200, 79800)]),
        ("lướt short 61,950–62,350 (sau 10:00 24/11, bỏ khi H4 ĐÓNG trên 62,484); SHORT chính 68,100–68,300", 60500,
         [("SHORT", 61950, 62350), ("SHORT", 68100, 68300)]),
        ("SHORT chính 91,8–92,8; SHORT lướt 88,7–89,5", 87.0, [("SHORT", 91.8, 92.8), ("SHORT", 88.7, 89.5)]),
        ("LONG 116.5–117.0 (chính, 4 căn cứ) + LONG 118.2–118.8 (phá rồi test lại, phần nhỏ); không có short", 121.0,
         [("LONG", 116.5, 117.0), ("LONG", 118.2, 118.8)]),
        ("SHORT 590 (chờ nến H1)", 580, [("SHORT", 590, 590)]),
    ]
    for s, ref, mong in ca_vao:
        ra, ly_do = doc_cho_vao(s, ref)
        dung = ra is not None and len(ra) == len(mong) and all(
            c == mc and abs(lo - mlo) < 1e-6 and abs(hi - mhi) < 1e-6 for (c, lo, hi), (mc, mlo, mhi) in zip(ra, mong))
        kiem(dung, f"Chỗ VÀO «{s[:60]}» → {ra if ra else ly_do}")
    ca_loai = [(None, 100.0, "không có dòng Chỗ VÀO"), ("không có", 100.0, "Chỗ VÀO không có vùng"),
               ("SHORT quanh 60k nếu hồi", 59000, "không parse được Chỗ VÀO"),
               ("2,610–2,635 (chờ nến H1 rút chân)", 2650, "không parse được Chỗ VÀO"),
               ("SHORT 2.464–2.478 (cùng BTC 81.400–81.550, H1 2 đỉnh)", 2450, LOAI_PARSE[1])]
    for s, ref, ld in ca_loai:
        ra, ly_do = doc_cho_vao(s, ref)
        kiem(ra is None and ly_do[0] == ld, f"Chỗ VÀO «{s}» bị loại: {ly_do}")

    # (8) Lệnh theo plan trên nến giả: GIẢM, vùng SHORT 104–105, đích (TP) 95; nến 15m râu ±0,5; nến H4 gộp từ 15m
    def nen_tu(duong):
        return nen_gia(t1, len(duong), gia=lambda i: duong[i])

    def gop_h4(n15_):
        return [NG.NenGia(g[0].mo, g[-1].dong, g[0].o, max(n.h for n in g), min(n.l for n in g), g[-1].c, 1.0, "")
                for g in (n15_[i:i + 16] for i in range(0, len(n15_) - 15, 16))]

    def p_gia(huong="GIAM", cho_vao="SHORT 104–105", dich=95.0, moc=106.0):
        return {"tep": "gia.md", "huong": {"H4": huong, "D1": None, "W1": None}, "vao": 100.0, "cho_vao": cho_vao,
                "dich": dich, "moc": moc, "gio_ph": t1}

    def chay(duong, bay=t1 + 30 * 86400, **kw):
        n15_ = nen_tu(duong)
        p_ = p_gia(**kw)
        cham_lenh(p_, n15_, gop_h4(n15_), bay)
        return p_["lenh"]

    len_ = [103.2] * 16 + [103.6]                              # H4 #1 đóng 103,2; nến 15m thứ 17 râu 104,1 → khớp
    xuong = [102.0 - 0.5 * j for j in range(40)]               # râu dưới chạm 95 ở nến thứ 31
    l = chay(len_ + xuong)
    kiem(l["loai"] is None and l["tt"] == "TP" and l["vao"] == 104 and l["t_khop"] == t1 + 17 * 900
         and l["ra"] == 95 and l["t_ra"] == t1 + 31 * 900 and abs(l["lai"] - ((1 - 95 / 104) * 100 - PHI)) < 1e-9,
         f"plan: râu chạm mép dưới 104 → khớp SHORT ở 104, râu chạm đích 95 → TP, lãi {ph_dau(l.get('lai', 0))}%")
    l = chay(len_ + [107.0] * 31)
    kiem(l["tt"] == "CẮT" and l["ra"] == 107 and l["t_ra"] == t1 + 32 * 900
         and abs(l["lai"] - ((1 - 107 / 104) * 100 - PHI)) < 1e-9,
         f"plan: khớp 104 rồi nến H4 đóng 107 > mốc sai 106 → CẮT ở GIÁ ĐÓNG 107 (lãi {ph_dau(l.get('lai', 0))}%)")
    l = chay(len_ + xuong, moc=103.0)
    kiem(l["tt"] == "TP" and any("phía sai của mốc sai" in g for g in l["ghi_chu"]),
         "plan: nến H4 #1 đóng 103,2 > mốc sai 103 nhưng đóng TRƯỚC lúc khớp → không dùng để cắt; sau khớp không nến H4"
         " nào đóng trên 103 → TP (ghi chú vào ở phía sai của mốc sai)")
    l = chay(len_ + [100.0, 97.0, 94.6] + [107.0] * 12)
    kiem(l["tt"] == "TP" and l["t_ra"] == t1 + 20 * 900,
         "plan: TP (nến 15m đóng 3 nến sau khớp) và nến H4 #2 đóng 107 qua mốc sai cùng một nến H4 → TP trước")
    l = chay([100.0] * 800)
    kiem(l["tt"] == "KHÔNG KHỚP" and l["dich_som"] is None, "plan: 8 ngày không chạm vùng → KHÔNG KHỚP")
    l = chay([100.0] * 300, bay=t1 + 3 * 86400)
    kiem(l["tt"] == "CHỜ KHỚP", "plan: mới 3 ngày chưa chạm vùng → CHỜ KHỚP (chưa hết 7 ngày, không tính)")
    l = chay([100.0 - 0.01 * i for i in range(800)])
    kiem(l["tt"] == "KHÔNG KHỚP" and l["dich_som"] == t1 + 451 * 900,
         "plan: giá đi thẳng xuống đích không chạm vùng SHORT → KHÔNG KHỚP + ghi giờ râu chạm đích")
    l = chay([100.0 - 0.1 * i for i in range(100)], cho_vao="LONG 96–97 · SHORT 104–105")
    kiem(l["loai"] == "vùng chạm đầu tiên ngược chiều H4",
         f"plan: H4 GIẢM, vùng LONG 96–97 bị chạm trước vùng SHORT → loại «{l['loai']}»")
    l = chay(len_ + xuong, cho_vao="LONG 96–97")
    kiem(l["loai"] == "chỉ có vùng ngược chiều H4", f"plan: H4 GIẢM chỉ có vùng LONG → loại «{l['loai']}»")
    l = chay(len_ + xuong, dich=106.0, moc=110.0)
    kiem(l["loai"] == "đích H4 sai phía giá vào", f"plan: đích 106 trên giá vào SHORT 104 → loại «{l['loai']}»")
    l = chay(len_ + xuong, huong="PV")
    kiem(l["loai"] == "H4 PHÂN VÂN", "plan: H4 PHÂN VÂN → loại")
    l = chay(len_ + xuong, cho_vao="SHORT 150–152")
    kiem(l["loai"] == LOAI_PARSE[1], "plan: vùng cách giá phát hành > 40% → loại như parse sai")

    # (9) Theo dõi mốc sai: nến D1 giả, giờ đóng t1 + (i − 2) ngày
    dong_d1 = [111, 100, 100, 101, 105, 109, 111.5, 104, 100, 100]
    nd = nen_gia(t1 - 3 * 86400, 10, buoc=86400, gia=lambda i: dong_d1[i])
    gay = trang_thai_moc("GIAM", 110.0, t1, nd)
    kiem(gay is not None and gay.dong == t1 + 4 * 86400 and gay.c == 111.5,
         "theo dõi: GIẢM mốc 110 → ĐÃ BỊ ĐÓNG QUA ở nến đóng t1+4 ngày (111,5); nến đóng 111 trước phát hành không tính")
    kiem(trang_thai_moc("GIAM", 112.0, t1, nd) is None, "theo dõi: GIẢM mốc 112 → CÒN NGUYÊN")
    gay = trang_thai_moc("TANG", 100.5, t1, nd)
    kiem(gay is not None and gay.dong == t1 + 6 * 86400,
         "theo dõi: TĂNG mốc 100,5 → đóng qua ở t1+6 ngày; nến đóng 100 lúc/trước gio_phat_hanh không tính")
    kiem(doc_moc("TANG", "nến D1 ĐÓNG dưới 60,100") == ("60,100", False) and doc_moc("PV", "—") is None
         and doc_moc("GIAM", "nến W1 ĐÓNG dưới 57,700") is None and doc_moc("GIAM", "nến H4 ĐÓNG trên 52.8k") == ("52.8", True),
         "theo dõi: đọc mốc sai 'dưới 60,100' (TĂNG); PV / ngược hướng → không có mốc; '52.8k'")

    print("KẾT QUẢ:", "PASS hết" if not loi else f"{len(loi)} FAIL")
    return 1 if loi else 0


# ---------------- CLI ----------------
def main(argv=None):
    ap = argparse.ArgumentParser(description="Chấm nhận định bot v5: đúng hướng sau 72h từ gio_phat_hanh.")
    ap.add_argument("--ma", help="chỉ chấm một mã, vd BTC")
    ap.add_argument("--tu", type=lambda s: dt.date.fromisoformat(s).isoformat(),
                    help="chỉ nhận định có ngày phát hành (VN) ≥ YYYY-MM-DD")
    ap.add_argument("--csv", help="ghi một dòng mỗi (nhận định, khung) ra file này")
    ap.add_argument("--offline", action="store_true", help="chỉ đọc cache, không gọi mạng")
    ap.add_argument("--kiem", action="store_true", help="tự kiểm (không cần mạng)")
    a = ap.parse_args(argv)
    if a.kiem:
        return tu_kiem()

    bay_gio = int(time.time())
    ds, bo = doc_thu_muc()
    so_parse = len(ds)
    gan_giu_view(ds)
    if a.ma:
        ds = [p for p in ds if p["ma"] == a.ma.upper()]
    if a.tu:
        ds = [p for p in ds if ngay(p) >= a.tu]
    nguon, boi_canh = {}, {}
    for ma in sorted({p["ma"] for p in ds}):
        nhom = [p for p in ds if p["ma"] == ma]
        tu = min(p["gio_ph"] for p in nhom) - 2 * GIO
        den_phu = min(bay_gio, max(p["gio_ph"] for p in nhom) + QUET_PHU)
        den = min(bay_gio, max(p["gio_ph"] for p in nhom) + CHO_KHOP + GIU_LENH)
        loi_tai = None
        try:
            nguon[ma], n15, n4 = tai_nen(ma, tu, den, a.offline)
        except Exception as e:  # một mã lỗi mạng / sàn không được làm hỏng cả lần chạy
            loi_tai, n15, n4 = f"{type(e).__name__}: {e}", [], []
            nguon[ma] = f"LỖI — {loi_tai}"
        for p in nhom:
            cham(p, n15, n4, bay_gio, loi_tai)
        dau = chon_gia(n15, tu + 2 * GIO)
        cuoi = [n for n in n15 if n.dong <= den_phu]
        if dau and cuoi:
            boi_canh[ma] = (dau[1], dau[0], cuoi[-1].dong, cuoi[-1].c)
    moi_nhat = {}
    for p in sorted(ds, key=lambda p: (p["gio_ph"], p["gio_cat"], p["tep"])):
        moi_nhat[p["ma"]] = p
    nen_td = {}
    for ma in sorted(moi_nhat):
        try:
            nen_td[ma] = {k: NG.lay_chuoi(ma, kn, bay_gio, offline=a.offline)[1] for k, kn in KHUNG_NEN.items()}
        except NG.LoiDuLieu as e:
            nen_td[ma] = f"{type(e).__name__}: {e}"
    in_bao_cao(ds, bo, so_parse + len(bo), so_parse, nguon, boi_canh, bay_gio)
    in_theo_doi(moi_nhat, nen_td)
    if a.csv:
        ghi_csv(a.csv, ds)
        print(f"\nĐã ghi {len(ds) * len(KHUNG)} dòng vào {a.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
