#!/usr/bin/env python3
"""Lấy người đó làm tham khảo rồi tự chỉnh trọng số — thử lại 2 bài: hướng sau 72h và lệnh TP / nến đóng qua mốc sai.

Chỉ giai đoạn người đó live (2026). Chỉnh CHỈ trên tập học (buổi < 2026-07-01 VN, giá cắt ở mốc đó); chấm trên tập
kiểm (buổi ≥ 2026-07-01). Thiết kế chốt trước: hoc_v5/dieu_chinh/KHOA_THIET_KE.md.

Bài 1 — hướng 72h: đích y = 1 nếu hướng người đó ĐÚNG sau 72h. Đặc trưng = 22 công cụ (hoc_v5/thi_truong) tại nến H4
  đã đóng cuối cùng ≤ C, nhân với hướng người đó (dương = công cụ ủng hộ họ) + độ chắc + có lật view + có mốc sai.
  Logistic L2, chọn tiến ≤ 3 đặc trưng; k = 0 = luôn theo người đó (nếu tỉ lệ đúng nền > 50%). P > 0,5 → theo, không
  thì đánh ngược. (k, λ) chọn bằng log-loss kiểm chéo theo tháng; tập kiểm walk-forward theo tháng.
  Quyết định: P(họ đúng) ≥ NGUONG_DAO → theo họ, < NGUONG_DAO → đánh ngược.
Bài 2 — lệnh: mỗi lúc 1 lệnh, vào giá thị trường lúc C, buổi có đích + mốc sai (như hoc_v5/lenh bản chính). Chỉnh 3 núm:
  hệ số đích m (đích = giá vào + m × khoảng cách tới đích người đó), khung xác nhận mốc sai (của người đó / ép H4 / ép
  D1), lọc buổi (tất cả / bỏ buổi độ chắc thấp / chỉ khi dải EMA34 D1 thuận hướng họ). Chọn núm có tổng lãi cao nhất trên
  tập học (hoà → mặc định m = 1, khung người đó, tất cả).
Cách dùng: python -X utf8 hoc_v5/dieu_chinh/dieu_chinh.py [--chi-hoc]
"""
import csv
import datetime as dt
import hashlib
import json
import math
import sys
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
sys.path.insert(0, str(GOC / "hoc_v5" / "lenh"))
sys.path.insert(0, str(GOC / "hoc_v5" / "thi_truong"))
import lenh as LN  # noqa: E402
import thi_truong as TT  # noqa: E402

CAT = LN.ts("2026-06-30 17:00")  # = 2026-07-01 00:00 VN: ranh học / kiểm
THANG_CV_DAU = "2026-03"
K_MAX = 3
LAM_LUOI = (10.0, 3.0, 1.0, 0.3)
MIN_HO_TRO = 4  # đặc trưng ±1/0 phải khác 0 ở ≥ 4 buổi tập đang học
M_LUOI = (1.0, 0.5, 0.75, 1.5)          # đầu = mặc định (ưu tiên khi hoà)
KHUNG_LUOI = ("nguoi_do", "H4", "D1")
LOC_LUOI = ("tat_ca", "bo_chac_thap", "thuan_d1")
NGUONG_DAO = 0.45  # người đó là tham khảo: chỉ đánh ngược khi P(họ đúng) < 0,45
H72 = 72 * 3600
CHAC = {"cao": 1, "vua": 0, "thap": -1}


def thang_vn(t):
    return LN.s_vn(t)[:7]


# ───────────────────────── dữ liệu ─────────────────────────
def dac_trung_h4():
    """Đặc trưng thi_truong tại MỌI nến H4 đóng (giờ đóng UTC → dict). lap_mau chỉ lấy 1 giờ / ngày → chạy 6 lần."""
    nen4 = TT.doc_nen()
    ra = {}
    goc = TT.GIO_QD
    for h in range(0, 24, 4):
        TT.GIO_QD = h * 3600
        for m in TT.lap_mau(nen4):
            ra[m["T"]] = m["f"]
    TT.GIO_QD = goc
    return ra


def doc_buoi(FT, G):
    view = {r["ten"]: r["view"] for r in csv.DictReader(LN.NGUON_C.open(encoding="utf-8"))}
    ds = []
    for b in LN.doc_buoi():
        x = json.loads((GOC / "hoc_v5" / "nhan" / f"{b['ten']}.json").read_text(encoding="utf-8"))
        T4 = b["C"] - b["C"] % (4 * 3600)
        f = FT.get(T4)
        if f is None:
            continue
        g0 = G.gia_tai(b["C"])
        g72 = G.gia_tai(b["C"] + H72) if b["C"] + H72 <= G.t[-1] + LN.M5 else None
        s = b["s"]
        v = view.get(b["ten"]) or ""
        o = {f"{k}_x": s * f[k] for k in TT.TEN}
        o["do_chac"] = CHAC.get((x.get("cuoi_buoi") or {}).get("do_chac"), 0)
        o["lat_view"] = int(v in ("TANG", "GIAM") and v != ("TANG" if s > 0 else "GIAM"))
        o["co_moc_sai"] = int(bool(b["vh"]))
        ds.append({**b, "g0": g0, "g72": g72, "x": o, "thang": thang_vn(b["C"]),
                   "dung": None if g72 is None else int(s * (g72 - g0) > 0)})
    return ds


TEN_X = [f"{k}_x" for k in TT.TEN] + ["do_chac", "lat_view", "co_moc_sai"]
LIEN_TUC = ("h4_rsi", "h4_keo", "d1_rsi", "d1_song", "da_1n", "da_3n", "fng")
ROI = {k for k in TEN_X if k.endswith("_x") and k[:-2] not in LIEN_TUC} | {"do_chac", "lat_view", "co_moc_sai"}


# ───────────────────────── bài 1: logistic chọn tiến ─────────────────────────
def chuan(hoc, chon):
    tb, lc = {}, {}
    for k in chon:
        xs = [d["x"][k] for d in hoc]
        tb[k] = sum(xs) / len(xs)
        sd = math.sqrt(sum((v - tb[k]) ** 2 for v in xs) / len(xs))
        lc[k] = sd if sd > 0 else 1.0
    return lambda d: [1.0] + [(d["x"][k] - tb[k]) / lc[k] for k in chon]


def fit_chon(hoc, chon, lam):
    chon = list(chon)  # duong_tien còn append vào list gốc
    xf = chuan(hoc, chon)
    X = [xf(d) for d in hoc]
    Y = [d["dung"] for d in hoc]
    b = TT.fit(X, Y, lam)
    ll = 0.0
    for x, y in zip(X, Y):
        q = min(max(TT.sig(sum(bi * xi for bi, xi in zip(b, x))), 1e-12), 1 - 1e-12)
        ll += y * math.log(q) + (1 - y) * math.log(1 - q)
    return (chon, b, xf), ll - lam / 2 * sum(bi * bi for bi in b[1:])


def duong_tien(hoc, lam):
    du = [k for k in TEN_X if (sum(d["x"][k] != 0 for d in hoc) >= MIN_HO_TRO if k in ROI else True)]
    chon = []
    mh, _ = fit_chon(hoc, chon, lam)
    out = [mh]
    for _ in range(K_MAX):
        tot = None
        for k in du:
            if k in chon:
                continue
            m2, ll = fit_chon(hoc, chon + [k], lam)
            if tot is None or ll > tot[0] + 1e-12:
                tot = (ll, k, m2)
        if tot:
            chon.append(tot[1])
            mh = tot[2]
        out.append(mh)
    return out


def xs(d, mh):
    chon, b, xf = mh
    return TT.sig(sum(bi * xi for bi, xi in zip(b, xf(d))))


def hoc_truoc(ds, t_bat_dau):
    """Mẫu đã biết đích 72h trước thời điểm t."""
    return [d for d in ds if d["dung"] is not None and d["C"] + H72 <= t_bat_dau]


def bat_dau_thang(th):
    return LN.ts(f"{th}-01 00:00") - 7 * 3600


def bai1(ds, thang_du_bao):
    cac = sorted({d["thang"] for d in ds if d["thang"] >= THANG_CV_DAU})
    duong = {}
    for t in sorted(set(cac) | set(thang_du_bao)):
        hoc = hoc_truoc(ds, bat_dau_thang(t))
        for lam in LAM_LUOI:
            duong[(t, lam)] = duong_tien(hoc, lam)
    kq = {}
    for m in thang_du_bao:
        tot, bang = None, []
        for k in range(K_MAX + 1):
            for lam in LAM_LUOI:
                ll = n = dung = 0
                for t in cac:
                    if t >= m:
                        continue
                    mh = duong[(t, lam)][k]
                    for d in ds:
                        if d["thang"] == t and d["dung"] is not None:
                            q = min(max(xs(d, mh), 1e-12), 1 - 1e-12)
                            ll -= d["dung"] * math.log(q) + (1 - d["dung"]) * math.log(1 - q)
                            dung += int((q > 0.5) == bool(d["dung"]))
                            n += 1
                bang.append((k, lam, ll / n, dung, n))
                if tot is None or ll / n < tot[2] - 1e-12:
                    tot = (k, lam, ll / n)
        mh = duong[(m, tot[1])][tot[0]]
        kq[m] = {"k": tot[0], "lam": tot[1], "ll": tot[2], "bang": bang, "mh": mh,
                 "thu": [d for d in ds if d["thang"] == m and d["dung"] is not None]}
    return kq


# ───────────────────────── bài 2: lệnh có núm chỉnh ─────────────────────────
def he_thong(G, ds, m_tp, khung, loc, dao=None):
    """Mỗi lúc 1 lệnh, vào lúc C. dao: {ten: True} → đánh ngược người đó (đích / mốc sai đối xứng qua giá vào)."""
    ra, ranh = [], 0
    for b in ds:
        if not b["vh"] or b["C"] < ranh or b["C"] > G.t[-1]:
            continue
        if (loc == "bo_chac_thap" and b["x"]["do_chac"] < 0) or (loc == "thuan_d1" and b["x"]["d1_dai34_x"] <= 0):
            continue
        g0 = G.gia_tai(b["C"])
        s, tp, vh = b["s"], b["tp"], b["vh"]
        if s * (tp - g0) <= 0:
            continue
        if dao and dao.get(b["ten"]):
            s, tp, vh = -s, 2 * g0 - tp, (2 * g0 - vh[0],) + vh[1:]
        tp2 = g0 + m_tp * (tp - g0)
        vh2 = vh if khung == "nguoi_do" else (vh[0], khung, 1)
        t, p, kq = LN.chay_lenh(G, b["C"], g0, s, tp2, vh2)
        ra.append({"b": b, "s": s, "vao": g0, "ra": p, "kq": kq, "lai": LN.lai(s, g0, p), "vao_t": b["C"], "ra_t": t})
        ranh = t
    return ra


def tom2(ra):
    if not ra:
        return 0, 0.0, 0.0, float("nan")
    ln = [r["lai"] for r in ra]
    return len(ra), 100 * sum(ln), 100 * sum(x > 0 for x in ln) / len(ra), LN.t_test(ln)


# ───────────────────────── báo cáo ─────────────────────────
def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(b, n + 1)) / 2 ** n


def mo_ta(mh):
    chon, b, _ = mh
    return " · ".join([f"chặn {b[0]:+.2f}"] + [f"`{k}` {w:+.2f}" for k, w in zip(chon, b[1:])])


def main():
    chi_hoc = "--chi-hoc" in sys.argv
    nen5 = LN.doc_nen()
    G_hoc = LN.Gia([x for x in nen5 if x[0] + LN.M5 <= CAT])
    G_du = LN.Gia(nen5)
    FT = dac_trung_h4()
    ds_hoc = [d for d in doc_buoi(FT, G_hoc) if d["C"] < CAT]
    L = []
    p = L.append
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    p("# Lấy người đó làm tham khảo, tự chỉnh trọng số — thử lại hướng 72h và lệnh TP / mốc sai")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/dieu_chinh/dieu_chinh.py"
      f"{' --chi-hoc' if chi_hoc else ''}` · sha256(dieu_chinh.py) = `{sha}`. Thiết kế: `KHOA_THIET_KE.md`.")
    p("Học = buổi < 2026-07-01 VN (giá cắt ở mốc đó); kiểm = buổi ≥ 2026-07-01. Giá Binance USDT-M perp. Phí 0,1%.")
    p("")

    # ── bài 1
    p("## Bài 1 — hướng sau 72h: khi nào theo, khi nào đánh ngược người đó")
    p("")
    if chi_hoc:
        k1 = bai1(ds_hoc, ["2026-07"])
        x = k1["2026-07"]
        p("Kiểm chéo trong tập học (tháng t đoán bởi mô hình học trên buổi đã biết đích trước t):")
        p("")
        p("| k | λ | log-loss | Đúng hướng |")
        p("|---|---|---|---|")
        for k, lam, ll, dung, n in x["bang"]:
            p(f"| {k} | {lam:g} | {ll:.4f} | {dung}/{n} = {100 * dung / n:.0f}% |")
        p("")
        p(f"Chọn k = {x['k']}, λ = {x['lam']:g} → mô hình học trên cả tập học: {mo_ta(x['mh'])}; "
          f"P(họ đúng) khi mọi đặc trưng ở trung bình = {TT.sig(x['mh'][1][0]):.3f} (ngưỡng đánh ngược {NGUONG_DAO})")
    else:
        ds = doc_buoi(FT, G_du)
        thang_k = sorted({d["thang"] for d in ds if d["C"] >= CAT})
        k1 = bai1(ds, thang_k)
        for m in thang_k:
            x = k1[m]
            p(f"- **{m}**: k = {x['k']}, λ = {x['lam']:g} → {mo_ta(x['mh'])}")
        p("")
        cap = [(d, xs(d, k1[m]["mh"]) >= NGUONG_DAO) for m in thang_k for d in k1[m]["thu"]]
        n = len(cap)
        md = [int(theo == bool(d["dung"])) for d, theo in cap]
        nd = [d["dung"] for d, _ in cap]
        b_ = sum(a and not c for a, c in zip(md, nd))
        c_ = sum(c and not a for a, c in zip(md, nd))
        p("| Cách (tập kiểm, buổi người đó) | n | Đúng hướng 72h | Lãi TB/lệnh sau phí |")
        p("|---|---|---|---|")
        for ten, h in (("**Mô hình (người đó + chỉnh)**", [d["s"] * (1 if t else -1) for d, t in cap]),
                       ("Theo người đó", [d["s"] for d, _ in cap]),
                       ("Ngược người đó", [-d["s"] for d, _ in cap]),
                       ("Luôn TĂNG", [1] * n), ("Luôn GIẢM", [-1] * n)):
            dung = sum(int(hh * (d["g72"] - d["g0"]) > 0) for hh, (d, _) in zip(h, cap))
            lai = sum(hh * (d["g72"] / d["g0"] - 1) - LN.PHI for hh, (d, _) in zip(h, cap)) / n
            p(f"| {ten} | {n} | {dung}/{n} = {100 * dung / n:.0f}% | {100 * lai:+.2f}% |")
        p("")
        p(f"Số buổi mô hình đánh ngược người đó: {sum(not t for _, t in cap)}/{n}. So với theo người đó: b (mô hình đúng, "
          f"theo sai) = {b_}, c = {c_}, McNemar một phía p = {mcnemar(b_, c_):.3f}.")
        kl1 = ("**Cải thiện** (p < 0,05)" if b_ > c_ and mcnemar(b_, c_) < 0.05 else
               "**Nhỉnh hơn nhưng chưa chứng minh được**" if b_ > c_ else "**Không cải thiện**")
        p(f"→ Bài 1: {kl1}.")
    p("")

    # ── bài 2
    p("## Bài 2 — lệnh giữ tới TP / nến đóng qua mốc sai: chỉnh hệ số đích và khung xác nhận")
    p("")
    p("Tập học (mỗi lúc 1 lệnh, vào lúc C; lệnh chưa đóng tới 2026-07-01 tính theo giá lúc đó):")
    p("")
    p("| Hệ số đích m | Khung xác nhận sai | Lọc buổi | Số lệnh | Tổng lãi | Lệnh lãi |")
    p("|---|---|---|---|---|---|")
    tot = None
    for m_tp in M_LUOI:
        for kh in KHUNG_LUOI:
            for lc in LOC_LUOI:
                n, tong, th, _ = tom2(he_thong(G_hoc, ds_hoc, m_tp, kh, lc))
                p(f"| {m_tp:g} | {kh} | {lc} | {n} | {tong:+.1f}% | {th:.0f}% |")
                if tot is None or tong > tot[3] + 1e-9:
                    tot = (m_tp, kh, lc, tong)
    p("")
    p(f"→ Chọn **m = {tot[0]:g}, khung = {tot[1]}, lọc = {tot[2]}** (tổng tập học {tot[3]:+.1f}%).")
    p("")
    if not chi_hoc:
        ds_k = [d for d in ds if d["C"] >= CAT]
        dao = {d["ten"]: xs(d, k1[d["thang"]]["mh"]) < NGUONG_DAO for d in ds_k if d["thang"] in k1}
        p("Tập kiểm (buổi ≥ 2026-07-01, giá tới cuối dữ liệu):")
        p("")
        p("| Cách | Số lệnh | Tổng lãi | Lệnh lãi | Lãi TB/lệnh p (> 0) |")
        p("|---|---|---|---|---|")
        hang = {}
        for ten, ra in (("**Đã chỉnh (núm chọn ở tập học)**", he_thong(G_du, ds_k, tot[0], tot[1], tot[2])),
                        ("Mặc định — đúng plan người đó", he_thong(G_du, ds_k, 1.0, "nguoi_do", "tat_ca")),
                        ("Đã chỉnh + hướng theo bài 1 (phụ)", he_thong(G_du, ds_k, tot[0], tot[1], tot[2], dao))):
            n, tong, th, pv = tom2(ra)
            hang[ten] = (n, tong, pv)
            p(f"| {ten} | {n} | {tong:+.1f}% | {th:.0f}% | {pv:.3f} |")
        g_a, g_b = G_du.gia_tai(ds_k[0]["C"]), G_du.gia_tai(ds_k[-1]["C"])
        p("")
        p(f"Giữ một chiều cả kỳ kiểm ({g_a:,.0f} → {g_b:,.0f}): TĂNG {100 * LN.lai(1, g_a, g_b):+.1f}% · "
          f"GIẢM {100 * LN.lai(-1, g_a, g_b):+.1f}%.")
        n, tong, pv = hang["**Đã chỉnh (núm chọn ở tập học)**"]
        _, tong0, _ = hang["Mặc định — đúng plan người đó"]
        kl2 = ("**Cải thiện có ý nghĩa**" if tong > tong0 and tong > 0 and pv < 0.05 else
               "**Nhỉnh hơn nhưng chưa chứng minh được**" if tong > tong0 else "**Không cải thiện**")
        p("")
        p(f"→ Bài 2: đã chỉnh {tong:+.1f}% vs mặc định {tong0:+.1f}% → {kl2}.")
        (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
