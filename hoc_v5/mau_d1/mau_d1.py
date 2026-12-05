#!/usr/bin/env python3
"""Đoán màu nến D1 BTC (XANH / ĐỎ) lúc 07:00 VN bằng trọng số học từ video + nến thật.

Video = nhãn LLM rút mù từ 180 buổi live (`hoc_v5/nhan/`): hướng H4 cuối buổi, view D1 / W1, chặng kế tiếp, chiều lệnh.
Nến = 22 công cụ người đó dùng (`hoc_v5/thi_truong/thi_truong.py`, tính lại ở 00:00 UTC = 07:00 VN).
Đích = nến D1 Binance USDT-M perp BTCUSDT mở 07:00 VN ngày d đóng trên (XANH) hay dưới (ĐỎ) giá mở.
Trọng số = logistic L2, walk-forward theo tháng. Đánh giá từng trọng số: tăng / giữ / bớt theo phép bỏ-từng-cái.
Mọi đặc trưng định hướng dương = nghiêng TĂNG theo cách đọc của sách / người đó → hệ số âm = thị trường đi NGƯỢC sách.
Thiết kế chốt trước: hoc_v5/mau_d1/KHOA_THIET_KE.md.
Cách dùng (từ gốc repo):
  python -X utf8 hoc_v5/mau_d1/mau_d1.py --mau     # đếm mẫu + kiểm rò tương lai, không chấm
  python -X utf8 hoc_v5/mau_d1/mau_d1.py           # đầy đủ → hoc_v5/mau_d1/KET_QUA.md
"""
import bisect
import csv
import datetime as dt
import hashlib
import json
import math
import sys
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
sys.path.insert(0, str(GOC / "hoc_v5" / "thi_truong"))
import thi_truong as TT  # noqa: E402

NHAN = GOC / "hoc_v5" / "nhan"
GIO_BUOI = GOC / "hoc_v5" / "giu_lat" / "dac_trung_moi.csv"
H4, NGAY, PHI = TT.H4, TT.NGAY, TT.PHI
TU, DEN = "2026-01-07", "2026-11-02"      # ngày d có buổi trong bộ 180 làm nguồn
TU_CHON, DEN_CHON = "2026-03-01", "2026-06-30"
TU_KIEM = "2026-07-01"
TU_LIVE = "2026-11-03"
TUOI_MAX = 96 * 3600                       # buổi cũ hơn 96h lúc 07:00 → bỏ ngày đó
LAM_LUOI = TT.LAM_LUOI                     # thứ tự = ưu tiên khi hoà (λ lớn trước)
NGUONG_TANG = 0.002                        # Δlog-loss khi bỏ đặc trưng, trên tập học
HUONG = {"TANG": 1, "GIAM": -1}

TT.GIO_QD = 0                              # quyết định 00:00 UTC = 07:00 VN
_f_t, _f_v = TT.doc_fng()
# F&G gắn mốc 00:00 UTC ngày d → coi như chưa có lúc 00:00, dùng giá trị ngày d−1
TT.doc_fng = lambda: ([t + 1 for t in _f_t], _f_v)

DT_VIDEO = {
    "v_h4": "Người đó: hướng H4 cuối buổi",
    "v_d1": "Người đó: view D1",
    "v_w1": "Người đó: view W1",
    "v_chang": "Người đó: hướng chặng kế tiếp",
    "v_lenh": "Người đó: chiều lệnh đang giữ + đề xuất mới",
}
DT_ALL = {**DT_VIDEO, **TT.DT}
TEN_VIDEO, TEN_NEN = list(DT_VIDEO), list(TT.DT)
TEN_CHINH = TEN_VIDEO + TEN_NEN
MO_HINH = {"M1 video + nến (CHÍNH)": TEN_CHINH, "M2 chỉ nến": TEN_NEN, "M3 chỉ video": TEN_VIDEO}


def vn_epoch(s):
    return int(dt.datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone(dt.timedelta(hours=7))).timestamp())


def doc_video():
    """→ [(giờ kết thúc buổi epoch, tên buổi, 5 đặc trưng)] theo thời gian."""
    gio = {r["ten"]: vn_epoch(r["C_vn"]) for r in csv.DictReader(GIO_BUOI.open(encoding="utf-8"))}
    ra = []
    for p in sorted(NHAN.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        vth = d.get("view_trung_han") or []

        def khung(k):
            return TT.dau(sum(HUONG.get(v.get("huong"), 0) for v in vth if v.get("khung") == k))

        chieu = {"LONG": 1, "SHORT": -1}
        lenh = TT.dau(sum(chieu.get((x.get("chieu") or "").upper(), 0) for x in d.get("lenh") or []
                          if x.get("trang_thai") in ("dang_giu", "de_xuat_moi")))
        f = {"v_h4": HUONG.get(d["cuoi_buoi"].get("thien_huong_h4"), 0), "v_d1": khung("D1"), "v_w1": khung("W1"),
             "v_chang": HUONG.get((d.get("chang_ke_tiep") or {}).get("huong"), 0), "v_lenh": lenh}
        ra.append((gio[d["buoi"]], d["buoi"], f))
    return sorted(ra)


def lap(nen4, vid=None):
    """Mỗi ngày d: đặc trưng lúc 00:00 UTC + màu nến D1 mở lúc đó + buổi live gần nhất đã kết thúc trước đó."""
    vt = {x[0]: x for x in nen4}
    vid = vid or doc_video()
    vid_t = [x[0] for x in vid]
    ra = []
    for m in TT.lap_mau(nen4):
        T = m["T"]
        cs = [vt.get(T + j * H4) for j in range(6)]
        mau = None
        if all(cs) and cs[5][4] != cs[0][1]:
            mau = int(cs[5][4] > cs[0][1])
        j = bisect.bisect_left(vid_t, T) - 1
        v = vid[j] if j >= 0 and T - vid[j][0] <= TUOI_MAX else None
        f = dict(m["f"])
        if v:
            f.update(v[2])
        ra.append({"T": T, "ngay": m["ngay"], "f": f, "y": mau, "o": cs[0][1] if all(cs) else None,
                   "c": cs[5][4] if all(cs) else None, "buoi": v[1] if v else None,
                   "tuoi_h": (T - v[0]) / 3600 if v else None})
    return ra


# ───────────────────────── mô hình ─────────────────────────
def chuan_hoa(hoc, ten):
    tb = {k: sum(m["f"][k] for m in hoc) / len(hoc) for k in ten}
    lc = {}
    for k in ten:
        s = math.sqrt(sum((m["f"][k] - tb[k]) ** 2 for m in hoc) / len(hoc))
        lc[k] = s if s > 0 else 1.0
    return lambda m: [1.0] + [(m["f"][k] - tb[k]) / lc[k] for k in ten]


def thang_sau(s):
    y, mo = int(s[:4]), int(s[5:7])
    return f"{y + (mo == 12)}-{mo % 12 + 1:02d}-01"


def walk(ds, ten, lam, tu, den):
    """Đầu tháng m: học trên mọi ngày TU ≤ d < m (màu đã biết lúc 07:00 ngày 1 tháng m), đoán các ngày trong tháng m."""
    ket, fits = [], []
    m0 = tu[:7] + "-01"
    while m0 <= den:
        m1 = thang_sau(m0)
        thu = [m for m in ds if max(m0, tu) <= m["ngay"] < m1 and m["ngay"] <= den]
        if thu:
            hoc = [m for m in ds if TU <= m["ngay"] < m0]
            xf = chuan_hoa(hoc, ten)
            b = TT.fit([xf(m) for m in hoc], [m["y"] for m in hoc], lam)
            fits.append((m0, b, len(hoc)))
            ket += [(m, TT.sig(sum(bi * xi for bi, xi in zip(b, xf(m))))) for m in thu]
        m0 = m1
    return ket, fits


def log_loss(ket):
    s = 0.0
    for m, p in ket:
        q = min(max(p, 1e-12), 1 - 1e-12)
        s -= m["y"] * math.log(q) + (1 - m["y"]) * math.log(1 - q)
    return s / len(ket)


def cap(ket):
    return [(m, 1 if p > 0.5 else -1) for m, p in ket]


# ───────────────────────── chấm ─────────────────────────
def binom_p(k, n):
    return sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n if n else 1.0


def dung(m, h):
    return (m["y"] == 1) == (h == 1)


def tk(cp):
    n = len(cp)
    k = sum(dung(m, h) for m, h in cp)
    ln = [h * (m["c"] / m["o"] - 1) - PHI for m, h in cp]
    tb, _, pl = TT.hac(ln, 0.0, L=0)
    return n, k, 100 * k / n, binom_p(k, n), 100 * tb, pl


HEAD = ["| Cách đoán | n | Đúng màu | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) | log-loss |",
        "|---|---|---|---|---|---|---|"]


def dong(ten, cp, ll=None):
    if not cp:
        return f"| {ten} | 0 | — | — | — | — | — |"
    n, k, a, pa, b, pb = tk(cp)
    return f"| {ten} | {n} | {k}/{n} = {a:.1f}% | {pa:.3f} | {b:+.3f}% | {pb:.3f} | {f'{ll:.4f}' if ll else '—'} |"


def mcnemar(ca, cb):
    b = sum(dung(m, ha) and not dung(m, hb) for (m, ha), (_, hb) in zip(ca, cb))
    c = sum(dung(m, hb) and not dung(m, ha) for (m, ha), (_, hb) in zip(ca, cb))
    return b, c, binom_p(b, b + c)


def moc(ds):
    # ngày live tháng 11 không có khoá video → .get
    co = lambda k, s=1: [(m, s * TT.dau(m["f"].get(k, 0))) for m in ds if TT.dau(m["f"].get(k, 0))]  # noqa: E731
    return {
        "Luôn XANH": [(m, 1) for m in ds],
        "Luôn ĐỎ": [(m, -1) for m in ds],
        "Theo màu nến hôm qua": co("d1_mau"),
        "Ngược màu nến hôm qua": co("d1_mau", -1),
        "Theo người đó (hướng H4 cuối buổi)": co("v_h4"),
        "Ngược người đó (hướng H4 cuối buổi)": co("v_h4", -1),
        "Theo người đó (chặng kế tiếp)": co("v_chang"),
    }


def chon_lam(S, ten, p):
    p("| λ | log-loss | Đúng màu |")
    p("|---|---|---|")
    tot = None
    for lam in LAM_LUOI:
        ket, _ = walk(S, ten, lam, TU_CHON, DEN_CHON)
        ll = log_loss(ket)
        p(f"| {lam:g} | {ll:.4f} | {tk(cap(ket))[2]:.1f}% |")
        if tot is None or ll < tot[1] - 1e-12:
            tot = (lam, ll)
    p("")
    return tot[0]


def kiem_ro(nen4, ra):
    """Cắt nến sau X + đầu độc F&G (mốc ≥ X → 999) + đảo dấu nhãn buổi kết thúc ≥ X
    → đặc trưng của mọi ngày có T ≤ X phải y hệt bản đủ."""
    goc = {m["T"]: m["f"] for m in ra}
    vid = doc_video()
    doc_fng_that = TT.doc_fng
    kq = []
    for x in ("2026-03-10 00:00", "2026-07-01 00:00", "2026-09-17 00:00"):
        X = TT.ts(x)
        TT.doc_fng = lambda: ([t + 1 for t in _f_t], [999 if t >= X else v for t, v in zip(_f_t, _f_v)])
        doc = [(t, ten, {k: -v for k, v in f.items()} if t >= X else f) for t, ten, f in vid]
        cat = lap([n for n in nen4 if n[0] + H4 <= X], doc)
        TT.doc_fng = doc_fng_that
        lech = sum(1 for m in cat if m["T"] <= X and m["f"] != goc[m["T"]])
        kq.append((x, len([m for m in cat if m["T"] <= X]), lech))
    return kq


def main():
    nen4 = TT.doc_nen()
    ra = lap(nen4)
    S = [m for m in ra if TU <= m["ngay"] <= DEN and m["buoi"] and m["y"] is not None]
    hoc = [m for m in S if m["ngay"] < TU_KIEM]
    kiem = [m for m in S if m["ngay"] >= TU_KIEM]
    live = [m for m in ra if m["ngay"] >= TU_LIVE and m["y"] is not None]
    bo = [m["ngay"] for m in ra if TU <= m["ngay"] <= DEN and not m["buoi"]]
    if "--mau" in sys.argv:
        print(f"Mẫu {len(S)} ngày ({S[0]['ngay']} → {S[-1]['ngay']}); học {len(hoc)}, kiểm {len(kiem)}, live {len(live)}")
        print(f"Bỏ vì buổi cũ > 96h: {len(bo)} ngày: {bo}")
        print(f"Tuổi buổi (giờ): min {min(m['tuoi_h'] for m in S):.1f}, max {max(m['tuoi_h'] for m in S):.1f}")
        print(f"Ngày 1: {S[0]['ngay']} buổi {S[0]['buoi']} f={S[0]['f']}")
        for x, n, lech in kiem_ro(nen4, ra):
            print(f"Kiểm rò: cắt {x} UTC — {n} ngày so, lệch {lech} → {'PASS' if lech == 0 else 'FAIL'}")
        return

    L = []
    p = L.append
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    p("# Màu nến D1 BTC lúc 07:00 VN — trọng số từ video (nhãn LLM) + nến thật")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/mau_d1/mau_d1.py` · sha256(mau_d1.py) = `{sha}`.")
    p(f"Nến Binance USDT-M perp BTCUSDT (`hoc_v5/thi_truong/du_lieu/btcusdt_perp_4h.csv`). Mẫu = {len(S)} ngày "
      f"{S[0]['ngay']} → {S[-1]['ngay']} có buổi live ≤ 96h trước 07:00 (bỏ {len(bo)} ngày). Học (chọn λ, đánh giá trọng số) "
      f"= d < {TU_KIEM} ({len(hoc)} ngày, đoán thử {TU_CHON} → {DEN_CHON}); kiểm = {TU_KIEM} → {DEN} ({len(kiem)} ngày). "
      f"Phí khứ hồi {100 * PHI:.1f}%. Thiết kế: `KHOA_THIET_KE.md`.")
    p("")

    p("## 1. Chọn λ trên tập học (walk-forward theo tháng, log-loss nhỏ nhất)")
    p("")
    p(f"Bảng tổng ở cuối mục là đoán thử {TU_CHON} → {DEN_CHON} với λ chọn trên CHÍNH khoảng này → hơi lạc quan; "
      "con số ngoài mẫu thật là mục 2.")
    p("")
    lam, ket_k, fit_k, ket_c = {}, {}, {}, {}
    for ten_mh, ten in MO_HINH.items():
        p(f"### {ten_mh}")
        p("")
        lam[ten_mh] = chon_lam(hoc, ten, p)
        p(f"→ **λ = {lam[ten_mh]:g}**")
        p("")
        ket_c[ten_mh], _ = walk(hoc, ten, lam[ten_mh], TU_CHON, DEN_CHON)
        ket_k[ten_mh], fit_k[ten_mh] = walk(S, ten, lam[ten_mh], TU_KIEM, DEN)
    ket0_c, _ = walk(hoc, [], 1.0, TU_CHON, DEN_CHON)
    ket0, _ = walk(S, [], 1.0, TU_KIEM, DEN)
    thu_c = [m for m, _ in ket0_c]
    L.extend(HEAD)
    for ten_mh in MO_HINH:
        p(dong(f"{ten_mh} (λ {lam[ten_mh]:g})", cap(ket_c[ten_mh]), log_loss(ket_c[ten_mh])))
    p(dong("M0 hằng số (tỉ lệ xanh của tập học)", cap(ket0_c), log_loss(ket0_c)))
    for ten, cp in moc(thu_c).items():
        p(dong(ten, cp))
    p("")

    M1 = "M1 video + nến (CHÍNH)"
    c1 = cap(ket_k[M1])
    p(f"## 2. Tập kiểm {TU_KIEM} → {DEN} (khoá trước khi chạy)")
    p("")
    L.extend(HEAD)
    for ten_mh in MO_HINH:
        p(dong(f"**{ten_mh}**" if ten_mh == M1 else ten_mh, cap(ket_k[ten_mh]), log_loss(ket_k[ten_mh])))
    p(dong("M0 hằng số", cap(ket0), log_loss(ket0)))
    for ten, cp in moc(kiem).items():
        p(dong(ten, cp))
    p("")
    b, c, pm = mcnemar(c1, cap(ket_k["M2 chỉ nến"]))
    p(f"- M1 vs M2 (video có thêm gì không): M1 đúng / M2 sai = {b}, ngược lại = {c}, McNemar một phía p = {pm:.3f}.")
    nd = {m["T"]: h for m, h in moc(kiem)["Theo người đó (hướng H4 cuối buổi)"]}
    b2, c2, pm2 = mcnemar([x for x in c1 if x[0]["T"] in nd], [(m, nd[m["T"]]) for m, _ in c1 if m["T"] in nd])
    p(f"- M1 vs theo người đó (ngày người đó có hướng): {b2} / {c2}, p = {pm2:.3f}.")
    p("")
    p("Theo tháng (M1 · luôn XANH):")
    p("")
    L.extend(HEAD)
    m0 = TU_KIEM
    while m0 <= DEN:
        m1 = thang_sau(m0)
        sub = [x for x in c1 if m0 <= x[0]["ngay"] < m1]
        if sub:
            p(dong(f"M1 {m0[:7]}", sub))
            p(dong(f"  Luôn XANH {m0[:7]}", [(m, 1) for m, _ in sub]))
        m0 = m1
    p("")

    p("## 3. Đánh giá từng trọng số của M1 — tăng / giữ / bớt")
    p("")
    lam1 = lam[M1]
    _, fit_c = walk(hoc, TEN_CHINH, lam1, TU_CHON, DEN_CHON)
    ll_c, ll_k = log_loss(ket_c[M1]), log_loss(ket_k[M1])
    xh = chuan_hoa(hoc, TEN_CHINH)
    b_hoc = TT.fit([xh(m) for m in hoc], [m["y"] for m in hoc], lam1)
    xf = chuan_hoa(S, TEN_CHINH)
    b_cuoi = TT.fit([xf(m) for m in S], [m["y"] for m in S], lam1)
    p(f"Hệ số học = M1 học trên {len(hoc)} ngày tập học; \"Chiều\" và khuyến nghị chỉ dựa vào tập học. Hệ số cuối = học "
      f"trên toàn bộ {len(S)} ngày — bộ trọng số dùng cho dự đoán sau này, KHÔNG dùng để quyết định tăng/bớt "
      f"(λ {lam1:g}, đặc trưng chuẩn hoá; dương = đẩy về XANH). Δ = log-loss khi BỎ đặc trưng − log-loss đủ (học: "
      f"{ll_c:.4f} — λ chọn trên chính khoảng này; kiểm: {ll_k:.4f}); Δ > 0 = đặc trưng có ích. Khuyến nghị: TĂNG khi "
      f"Δ học > {NGUONG_TANG} và hệ số cùng dấu cả {len(fit_c)} lần học; GIỮ khi Δ học > 0; BỚT/BỎ khi Δ học ≤ 0. "
      "Ba cột cuối (tập kiểm) chỉ để đối chiếu. \"Chiều\": hệ số học dương = thị trường đi THEO cách đọc của sách / "
      "người đó, âm = đi NGƯỢC.")
    p("")
    p("| Đặc trưng | Hệ số học | Chiều | Dấu qua các lần học (học · kiểm) | Δ học | Khuyến nghị | Hệ số cuối | Δ kiểm | "
      "Khớp? | Đứng riêng trên kiểm (theo dấu) |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    hang = []
    for i, k in enumerate(TEN_CHINH):
        con = [x for x in TEN_CHINH if x != k]
        dc = log_loss(walk(hoc, con, lam1, TU_CHON, DEN_CHON)[0]) - ll_c
        dk = log_loss(walk(S, con, lam1, TU_KIEM, DEN)[0]) - ll_k
        dau_c = [TT.dau(f[1][i + 1]) for f in fit_c]
        dau_k = [TT.dau(f[1][i + 1]) for f in fit_k[M1]]
        cung = abs(sum(dau_c)) == len(dau_c)
        kn = "TĂNG" if dc > NGUONG_TANG and cung else ("GIỮ" if dc > 0 else "BỚT/BỎ")
        rieng = [(m, TT.dau(m["f"][k])) for m in kiem if TT.dau(m["f"][k])]
        rr = f"{tk(rieng)[2]:.1f}% ({len(rieng)})" if rieng else "—"
        w = b_hoc[i + 1]
        chieu = ("theo người đó" if w > 0 else "ngược người đó") if k in DT_VIDEO else ("theo sách" if w > 0 else "ngược sách")
        hang.append((dc, f"| `{k}` {DT_ALL[k]} | {w:+.3f} | {chieu} | +{dau_c.count(1)}/−{dau_c.count(-1)} · "
                         f"+{dau_k.count(1)}/−{dau_k.count(-1)} | {dc:+.4f} | **{kn}** | {b_cuoi[i + 1]:+.3f} | "
                         f"{dk:+.4f} | {'khớp' if (dc > 0) == (dk > 0) else 'ngược'} | {rr} |"))
    for _, h in sorted(hang, key=lambda x: -x[0]):
        p(h)
    p(f"| (hệ số chặn) | {b_hoc[0]:+.3f} | | | | | {b_cuoi[0]:+.3f} | | | |")
    p("")

    p(f"## 4. Live mới từ {TU_LIVE} — chỉ M2 (buổi tháng 11 chưa có nhãn video, mô hình học tới 31/10), quá ít để "
      "kết luận")
    p("")
    ket_l, _ = walk(S + live, TEN_NEN, lam["M2 chỉ nến"], TU_LIVE, live[-1]["ngay"]) if live else ([], [])
    L.extend(HEAD)
    p(dong("M2 chỉ nến", cap(ket_l), log_loss(ket_l) if ket_l else None))
    for ten, cp in list(moc([m for m, _ in ket_l]).items())[:4]:
        p(dong(ten, cp))
    p("")

    p("## Kết luận (luật chốt trước — M1 trên tập kiểm)")
    p("")
    n, k, a, pa, bl, pb = tk(c1)
    ax, ad = tk([(m, 1) for m in kiem])[2], tk([(m, -1) for m in kiem])[2]
    if a > 50 and pa < 0.05 and bl > 0 and a > ax and a > ad and ll_k < log_loss(ket0):
        kl = "**CÓ LỢI THẾ**"
    elif a > 50 and bl > 0:
        kl = "**Dương nhưng chưa chứng minh được**"
    else:
        kl = "**Không có lợi thế**"
    a2 = tk(cap(ket_k["M2 chỉ nến"]))[2]
    p(f"- M1 đúng màu {k}/{n} = {a:.1f}% (p = {pa:.3f}), lãi TB {bl:+.3f}%/lệnh (p = {pb:.3f}), log-loss {ll_k:.4f} "
      f"vs hằng số {log_loss(ket0):.4f} → {kl}.")
    p(f"- Video có thêm thông tin so với chỉ nến: {'**có**' if pm < 0.05 and a > a2 else '**chưa thấy**'} "
      f"(McNemar p = {pm:.3f}).")
    (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
