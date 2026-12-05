#!/usr/bin/env python3
"""Công cụ của người đó có thắng thị trường không? — BTC, đúng hướng sau 72h (thước chính từ 24/11/2026, DESIGN.md).

Mỗi ngày 1 quyết định lúc 11:00 VN (nến H4 00:00–04:00 UTC vừa đóng), chấm bằng giá đóng nến H4 72h sau, trừ phí.
Đặc trưng = bộ công cụ người đó dùng (dải EMA34 Sonic R, EMA89/200/610, RSI, nến ngày/tuần, nhấn chìm, phá fractal,
volume, đà giá, vị trí trong sóng D1, F&G), chỉ từ nến ĐÃ ĐÓNG ≤ T. Trọng số = logistic L2, học walk-forward theo quý,
chỉ dùng mẫu đã biết đích lúc học (đích ≤ giờ học).
Thiết kế chốt trước: hoc_v5/thi_truong/KHOA_THIET_KE.md.
Cách dùng (từ gốc repo):
  python -X utf8 hoc_v5/thi_truong/thi_truong.py --tai          # tải / nối nến Binance USDT-M perp BTCUSDT 4h
  python -X utf8 hoc_v5/thi_truong/thi_truong.py --phat-trien   # chỉ nến < 2025-01-01 (chọn λ, gỡ lỗi)
  python -X utf8 hoc_v5/thi_truong/thi_truong.py                # đầy đủ → hoc_v5/thi_truong/KET_QUA.md
"""
import bisect
import csv
import datetime as dt
import hashlib
import json
import math
import sys
import time
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
sys.path.insert(0, str(GOC / "cong_cu"))
import chi_bao as cb  # noqa: E402

DL = RA / "du_lieu" / "btcusdt_perp_4h.csv"
FNG = GOC / "bot_v5" / "cache" / "fng.json"
NGUOI = GOC / "hoc_v5" / "giu_lat" / "dac_trung_moi.csv"
H4, NGAY, TUAN = 4 * 3600, 86400, 7 * 86400
GIO_QD = 4 * 3600          # 04:00 UTC = 11:00 VN
HAN_S = 72 * 3600
PHI = 0.001                # phí khứ hồi (taker 0,05% × 2), bỏ qua funding
TU_DEV, DEN_DEV = "2021-01-01", "2024-12-28"
TU_KIEM, DEN_KIEM = "2025-01-01", "2026-10-31"
TU_LIVE = "2026-11-01"
LAM_LUOI = (10000.0, 3000.0, 1000.0, 300.0, 100.0, 30.0, 10.0, 3.0, 1.0)  # thứ tự = ưu tiên khi hoà
HAC_LAG = 2                # quyết định hằng ngày, đích 72h → chồng 2 ngày


def ts(s):
    return int(dt.datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc).timestamp())


def s_utc(t, f="%Y-%m-%d %H:%M"):
    return dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime(f)


CAT_DEV = ts("2025-01-01 00:00")


# ───────────────────────── dữ liệu ─────────────────────────
def doc_nen(cat=None):
    ra = []
    for r in csv.reader(DL.open(encoding="utf-8")):
        if r[0] == "mo_utc":
            continue
        mo = ts(r[0])
        if cat is not None and mo + H4 > cat:
            break
        ra.append((mo,) + tuple(float(x) for x in r[1:6]))
    return ra


def tai():
    sys.path.insert(0, str(GOC / "bot_v5"))
    import nen
    cu = doc_nen() if DL.exists() else []
    a = cu[-1][0] + H4 if cu else ts("2019-09-01 00:00")
    now = int(time.time())
    b = now - now % H4  # giờ mở nến đang chạy → chỉ lấy nến đã đóng
    moi = nen._binance_tai("binance_fapi", "BTCUSDT", "4H", a, b)
    ra = cu + [(mo, float(o), float(h), float(l), float(c), float(v)) for mo, _, o, h, l, c, v in sorted(moi.values())]
    DL.parent.mkdir(parents=True, exist_ok=True)
    with DL.open("w", encoding="utf-8", newline="\n") as f:
        f.write("mo_utc,o,h,l,c,v\n")
        for x in ra:
            f.write(f"{s_utc(x[0])},{x[1]},{x[2]},{x[3]},{x[4]},{x[5]}\n")
    thieu = sum((ra[i][0] - ra[i - 1][0]) // H4 - 1 for i in range(1, len(ra)))
    print(f"{len(ra)} nến 4h {s_utc(ra[0][0])} → {s_utc(ra[-1][0])} (mở, UTC); thêm {len(moi)}; thiếu {thieu} nến")


def gop(nen4, do_dai, goc):
    """Gộp 4h → khung lớn: (mo, dong, o, h, l, c, v). Nhóm theo floor((mo − goc) / do_dai)."""
    ra, cur = [], None
    for mo, o, h, l, c, v in nen4:
        k = (mo - goc) // do_dai
        if cur is None or k != cur[0]:
            if cur:
                ra.append(tuple(cur[1:]))
            bd = goc + k * do_dai
            cur = [k, bd, bd + do_dai, o, h, l, c, v]
        else:
            cur[4] = max(cur[4], h)
            cur[5] = min(cur[5], l)
            cur[6] = c
            cur[7] += v
    if cur:
        ra.append(tuple(cur[1:]))
    return ra


def doc_fng():
    ds = json.loads(FNG.read_text(encoding="utf-8"))
    return [x[0] for x in ds], [x[1] for x in ds]


def dau(x):
    return (x > 0) - (x < 0)


def dai(c, eh, el):
    return 1 if c > eh else (-1 if c < el else 0)


# Tên đặc trưng → mô tả (đều định hướng: dương = nghiêng TĂNG theo cách đọc thông thường).
DT = {
    "h4_dai34": "Giá H4 so với dải EMA34 (trên +1 / trong 0 / dưới −1)",
    "h4_e89": "Giá H4 trên/dưới EMA89",
    "h4_e200": "Giá H4 trên/dưới EMA200",
    "h4_e610": "Giá H4 trên/dưới EMA610",
    "h4_xep": "EMA34/89/200 H4 xếp tăng (+1) / giảm (−1)",
    "h4_rsi": "RSI14 H4 (−50 → ±1)",
    "h4_keo": "Khoảng cách giá − EMA34 H4 theo ATR (kéo giãn)",
    "h4_pha_ct": "Giá H4 vượt fractal đỉnh (+1) / thủng fractal đáy (−1) gần nhất",
    "d1_dai34": "Nến D1 so với dải EMA34 D1",
    "d1_e89": "D1 trên/dưới EMA89",
    "d1_e200": "D1 trên/dưới EMA200",
    "d1_rsi": "RSI14 D1",
    "d1_mau": "Màu nến D1 vừa đóng",
    "d1_nhan_chim": "Nến D1 nhấn chìm tăng (+1) / giảm (−1)",
    "d1_vol": "Nến D1 volume ≥ 1,5 × TB20 (theo màu nến)",
    "d1_pha_ct": "D1 vượt fractal đỉnh / thủng fractal đáy gần nhất",
    "d1_song": "Vị trí giá trong sóng D1 (fractal đáy → đỉnh gần nhất, −0,5…+0,5)",
    "w1_e34": "Nến tuần trên/dưới EMA34 tuần",
    "w1_mau": "Màu nến tuần vừa đóng",
    "da_1n": "Đà giá 24h qua (%)",
    "da_3n": "Đà giá 72h qua (%)",
    "fng": "Fear & Greed (−50 → ±1)",
}
TEN = list(DT)


def lap_mau(nen4):
    mo = [x[0] for x in nen4]
    o, h, l, c, v = ([x[k] for x in nen4] for k in range(1, 6))
    e34h, e34l, e34, e89, e200, e610 = cb.ema(h, 34), cb.ema(l, 34), cb.ema(c, 34), cb.ema(c, 89), cb.ema(c, 200), cb.ema(c, 610)
    rsi, atr = cb.rsi_wilder(c, 14), cb.atr_wilder(h, l, c, 14)
    fd, fl = cb.fractal(h, l)
    fd_i, fl_i = [i for i, _ in fd], [i for i, _ in fl]
    D = gop(nen4, NGAY, 0)
    W = gop(nen4, TUAN, 4 * NGAY)  # 1970-01-05 là thứ Hai
    d_end = [x[1] for x in D]
    do_, dh, dl, dc, dv = ([x[k] for x in D] for k in range(2, 7))
    de34h, de34l, de89, de200, drsi = cb.ema(dh, 34), cb.ema(dl, 34), cb.ema(dc, 89), cb.ema(dc, 200), cb.rsi_wilder(dc, 14)
    dfd, dfl = cb.fractal(dh, dl)
    dfd_i, dfl_i = [i for i, _ in dfd], [i for i, _ in dfl]
    w_end = [x[1] for x in W]
    wo, wc = [x[2] for x in W], [x[5] for x in W]
    we34 = cb.ema(wc, 34)
    f_t, f_v = doc_fng()
    vt = {t: i for i, t in enumerate(mo)}
    ds = []
    for i in range(len(nen4)):
        T = mo[i] + H4
        if T % NGAY != GIO_QD or i < 18:
            continue
        jd = bisect.bisect_right(d_end, T) - 1
        jw = bisect.bisect_right(w_end, T) - 1
        jf = bisect.bisect_right(f_t, T) - 1
        nd = cb.fractal_da_xac_nhan(fd, fd_i, i)
        nl = cb.fractal_da_xac_nhan(fl, fl_i, i)
        ndd = cb.fractal_da_xac_nhan(dfd, dfd_i, jd) if jd >= 0 else 0
        ndl = cb.fractal_da_xac_nhan(dfl, dfl_i, jd) if jd >= 0 else 0
        if (e610[i] is None or atr[i] is None or jd < 21 or de200[jd] is None or drsi[jd] is None or jw < 0
                or we34[jw] is None or jf < 0 or not (nd and nl and ndd and ndl)):
            continue
        tb20 = sum(dv[jd - 20:jd]) / 20
        dm = dau(dc[jd] - do_[jd])
        nc = 0
        if dc[jd - 1] < do_[jd - 1] and dm > 0 and do_[jd] <= dc[jd - 1] and dc[jd] >= do_[jd - 1]:
            nc = 1
        elif dc[jd - 1] > do_[jd - 1] and dm < 0 and do_[jd] >= dc[jd - 1] and dc[jd] <= do_[jd - 1]:
            nc = -1
        H_, L_ = dfd[ndd - 1][1], dfl[ndl - 1][1]
        f = {
            "h4_dai34": dai(c[i], e34h[i], e34l[i]),
            "h4_e89": dau(c[i] - e89[i]),
            "h4_e200": dau(c[i] - e200[i]),
            "h4_e610": dau(c[i] - e610[i]),
            "h4_xep": 1 if e34[i] > e89[i] > e200[i] else (-1 if e34[i] < e89[i] < e200[i] else 0),
            "h4_rsi": (rsi[i] - 50) / 50,
            "h4_keo": (c[i] - e34[i]) / atr[i],
            "h4_pha_ct": 1 if c[i] > fd[nd - 1][1] else (-1 if c[i] < fl[nl - 1][1] else 0),
            "d1_dai34": dai(dc[jd], de34h[jd], de34l[jd]),
            "d1_e89": dau(dc[jd] - de89[jd]),
            "d1_e200": dau(dc[jd] - de200[jd]),
            "d1_rsi": (drsi[jd] - 50) / 50,
            "d1_mau": dm,
            "d1_nhan_chim": nc,
            "d1_vol": dm if dv[jd] >= 1.5 * tb20 else 0,
            "d1_pha_ct": 1 if dc[jd] > H_ else (-1 if dc[jd] < L_ else 0),
            "d1_song": max(-1.0, min(1.0, (c[i] - L_) / (H_ - L_) - 0.5)) if H_ > L_ else 0.0,
            "w1_e34": dau(wc[jw] - we34[jw]),
            "w1_mau": dau(wc[jw] - wo[jw]),
            "da_1n": 100 * (c[i] / c[i - 6] - 1),
            "da_3n": 100 * (c[i] / c[i - 18] - 1),
            "fng": (f_v[jf] - 50) / 50,
        }
        k = vt.get(mo[i] + HAN_S)
        ds.append({"T": T, "ngay": s_utc(T, "%Y-%m-%d"), "f": f, "gia": c[i], "sau": c[k] if k is not None else None})
    return ds


# ───────────────────────── logistic L2 ─────────────────────────
def sig(t):
    return 1 / (1 + math.exp(-t)) if t >= 0 else math.exp(t) / (1 + math.exp(t))


def giai(A, b):
    n = len(b)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for col in range(n):
        p = max(range(col, n), key=lambda i: abs(M[i][col]))
        M[col], M[p] = M[p], M[col]
        for i in range(col + 1, n):
            f = M[i][col] / M[col][col]
            if f:
                for j in range(col, n + 1):
                    M[i][j] -= f * M[col][j]
    z = [0.0] * n
    for i in range(n - 1, -1, -1):
        z[i] = (M[i][n] - sum(M[i][j] * z[j] for j in range(i + 1, n))) / M[i][i]
    return z


def fit(X, Y, lam):
    p = len(X[0])
    b = [0.0] * p
    for _ in range(50):
        g = [0.0] * p
        H = [[0.0] * p for _ in range(p)]
        for x, y in zip(X, Y):
            mu = sig(sum(bi * xi for bi, xi in zip(b, x)))
            w, r = mu * (1 - mu), y - mu
            for a in range(p):
                xa = x[a]
                g[a] += r * xa
                wa, Ha = w * xa, H[a]
                for j in range(a, p):
                    Ha[j] += wa * x[j]
        for a in range(p):
            for j in range(a):
                H[a][j] = H[j][a]
        for a in range(1, p):
            g[a] -= lam * b[a]
            H[a][a] += lam
        d = giai(H, g)
        b = [bi + di for bi, di in zip(b, d)]
        if max(abs(di) for di in d) < 1e-7:
            break
    return b


def chuan_hoa(hoc):
    tb = {k: sum(m["f"][k] for m in hoc) / len(hoc) for k in TEN}
    lc = {}
    for k in TEN:
        s = math.sqrt(sum((m["f"][k] - tb[k]) ** 2 for m in hoc) / len(hoc))
        lc[k] = s if s > 0 else 1.0
    return lambda m: [1.0] + [(m["f"][k] - tb[k]) / lc[k] for k in TEN]


def walk(ds, lam, tu, den):
    """Walk-forward theo quý: đầu mỗi quý Q, học trên mẫu có đích ≤ Q; đoán các ngày [tu, den] trong quý."""
    q = dt.date.fromisoformat(tu).replace(day=1)
    q = q.replace(month=(q.month - 1) // 3 * 3 + 1)
    ket, mh_cuoi = [], None
    while q.isoformat() <= den:
        q2 = q.replace(year=q.year + (q.month == 10), month=(q.month + 2) % 12 + 1)
        Q = ts(f"{q.isoformat()} 00:00")
        thu = [m for m in ds if q.isoformat() <= m["ngay"] < q2.isoformat() and tu <= m["ngay"] <= den and m["sau"]]
        if thu:
            hoc = [m for m in ds if m["sau"] and m["T"] + HAN_S <= Q]
            xf = chuan_hoa(hoc)
            b = fit([xf(m) for m in hoc], [int(m["sau"] > m["gia"]) for m in hoc], lam)
            mh_cuoi = (q.isoformat(), b, len(hoc))
            for m in thu:
                ket.append((m, sig(sum(bi * xi for bi, xi in zip(b, xf(m))))))
        q = q2
    return ket, mh_cuoi


# ───────────────────────── chấm ─────────────────────────
def lai(m, huong):
    return huong * (m["sau"] / m["gia"] - 1) - PHI


def hac(xs, mu0, L=HAC_LAG):
    """Trung bình + t Newey-West (Bartlett, lag L) + p một phía P(Z ≥ t)."""
    n = len(xs)
    if n < 3:
        return (sum(xs) / n if n else float("nan")), float("nan"), float("nan")
    m = sum(xs) / n
    d = [x - m for x in xs]
    S = sum(x * x for x in d) / n
    for k in range(1, L + 1):
        S += 2 * (1 - k / (L + 1)) * sum(d[i] * d[i - k] for i in range(k, n)) / n
    if S <= 0:
        return m, float("nan"), float("nan")
    t = (m - mu0) / math.sqrt(S / n)
    return m, t, 0.5 * math.erfc(t / math.sqrt(2))


def tk(cap):
    """cap: list (m, hướng ±1, theo thời gian). → (n, % đúng, p đúng>50%, lãi TB %, p lãi>0)."""
    dung = [int(h * (m["sau"] - m["gia"]) > 0) for m, h in cap]
    ln = [lai(m, h) for m, h in cap]
    a, _, pa = hac(dung, 0.5)
    b, _, pb = hac(ln, 0.0)
    return len(cap), 100 * a, pa, 100 * b, pb


def dong(ten, cap, nhan_n=None):
    if not cap:
        return f"| {ten} | 0 | — | — | — | — |"
    n, a, pa, b, pb = tk(cap)
    return f"| {ten} | {nhan_n or n} | {a:.1f}% | {pa:.3f} | {b:+.3f}% | {pb:.3f} |"


HEAD = ["| Cách đoán | n | Đúng hướng 72h | p (đúng > 50%) | Lãi TB/lệnh sau phí | p (lãi > 0) |",
        "|---|---|---|---|---|---|"]


def moc(ds_thu):
    return {
        "Luôn TĂNG": [(m, 1) for m in ds_thu],
        "Luôn GIẢM": [(m, -1) for m in ds_thu],
        "Theo đà 72h": [(m, 1 if m["f"]["da_3n"] >= 0 else -1) for m in ds_thu],
    }


def bang_cong_cu(L, ds_thu):
    L.append("| Công cụ (đi theo dấu; 0 = không vào) | Số ngày có tín hiệu | Đúng hướng 72h | p (đúng > 50%) | "
             "Lãi TB/lệnh sau phí | p (lãi > 0) |")
    L.append("|---|---|---|---|---|---|")
    for k in TEN:
        cap = [(m, dau(m["f"][k])) for m in ds_thu if dau(m["f"][k])]
        L.append(dong(f"`{k}` {DT[k]}", cap, f"{len(cap)}/{len(ds_thu)}"))


def he_so(L, mh):
    q, b, n = mh
    L.append(f"Mô hình học đầu quý {q} trên {n} mẫu (hệ số trên đặc trưng đã chuẩn hoá; dương = đẩy về TĂNG):")
    L.append("")
    L.append("| Đặc trưng | Hệ số |")
    L.append("|---|---|")
    for k, w in sorted(zip(TEN, b[1:]), key=lambda x: -abs(x[1])):
        L.append(f"| `{k}` {DT[k]} | {w:+.3f} |")
    L.append(f"| (hệ số chặn) | {b[0]:+.3f} |")


def log_loss(ket):
    s = 0.0
    for m, p in ket:
        y = int(m["sau"] > m["gia"])
        q = min(max(p, 1e-12), 1 - 1e-12)
        s -= y * math.log(q) + (1 - y) * math.log(1 - q)
    return s / len(ket)


def chon_lam(ds, L):
    L.append(f"### Chọn λ trên tập phát triển ({TU_DEV} → {DEN_DEV}, walk-forward theo quý; chọn log-loss nhỏ nhất)")
    L.append("")
    L.append("| λ | log-loss | Đúng hướng 72h | Lãi TB/lệnh sau phí |")
    L.append("|---|---|---|---|")
    tot, ket_tot = None, None
    for lam in LAM_LUOI:
        ket, mh = walk(ds, lam, TU_DEV, DEN_DEV)
        ll = log_loss(ket)
        n, a, _, b, _ = tk([(m, 1 if p > 0.5 else -1) for m, p in ket])
        L.append(f"| {lam:g} | {ll:.4f} | {a:.1f}% | {b:+.3f}% |")
        if tot is None or ll < tot[1] - 1e-12:
            tot, ket_tot = (lam, ll, mh), ket
    L.append("")
    L.append(f"→ **λ = {tot[0]:g}**")
    L.append("")
    return tot[0], ket_tot, tot[2]


def nguoi_do(ds_theo_ngay):
    """Buổi live của người đó: mỗi ngày lấy buổi có C gần 11:00 VN nhất, nhãn TĂNG/GIẢM. → {ngay: ±1}."""
    tot = {}
    for r in csv.DictReader(NGUOI.open(encoding="utf-8")):
        if r["nhan"] not in ("TANG", "GIAM") or r["ngay"] not in ds_theo_ngay:
            continue
        hh, mm = map(int, r["C_vn"][11:16].split(":"))
        lech = abs(hh * 60 + mm - 11 * 60)
        if r["ngay"] not in tot or lech < tot[r["ngay"]][0]:
            tot[r["ngay"]] = (lech, 1 if r["nhan"] == "TANG" else -1)
    return {k: v[1] for k, v in tot.items()}


def ket_luan(cap_mh, ds_thu):
    n, a, pa, b, _ = tk(cap_mh)
    at = tk([(m, 1) for m in ds_thu])[1]
    ag = tk([(m, -1) for m in ds_thu])[1]
    if a > 50 and pa < 0.05 and b > 0 and a > at and a > ag:
        return "**CÓ LỢI THẾ**"
    if a > 50 and b > 0:
        return "**Dương nhưng chưa chứng minh được**"
    return "**Không có lợi thế**"


def main():
    if "--tai" in sys.argv:
        tai()
        return
    phat_trien = "--phat-trien" in sys.argv
    nen4 = doc_nen(CAT_DEV if phat_trien else None)
    ds = lap_mau(nen4)
    L = []
    p = L.append
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    p("# Công cụ của người đó vs thị trường — BTC, đúng hướng sau 72h")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/thi_truong/thi_truong.py"
      f"{' --phat-trien' if phat_trien else ''}` · sha256(thi_truong.py) = `{sha}`.")
    p(f"Nến Binance USDT-M perp BTCUSDT 4h {s_utc(nen4[0][0])} → {s_utc(nen4[-1][0] + H4)} UTC; quyết định 11:00 VN mỗi ngày; "
      f"{len(ds)} ngày đủ đặc trưng từ {ds[0]['ngay']}. Phí khứ hồi {100 * PHI:.1f}%, bỏ qua funding. "
      f"p = một phía, sai số Newey-West lag {HAC_LAG} (đích 72h chồng nhau). Thiết kế: `KHOA_THIET_KE.md`.")
    p("")
    p("## 1. Tập phát triển")
    p("")
    lam, ket_dev, mh_dev = chon_lam(ds, L)
    dev = [m for m, _ in ket_dev]
    L.extend(HEAD)
    p(dong("**Mô hình (trọng số học walk-forward)**", [(m, 1 if q > 0.5 else -1) for m, q in ket_dev]))
    for ten, cap in moc(dev).items():
        p(dong(ten, cap))
    p("")
    p("Từng công cụ đứng riêng (luật cố định, không học → cả giai đoạn là ngoài mẫu):")
    p("")
    bang_cong_cu(L, dev)
    p("")
    he_so(L, mh_dev)
    p("")
    if phat_trien:
        print("\n".join(L))
        return

    ket_k, mh_k = walk(ds, lam, TU_KIEM, DEN_KIEM)
    kiem = [m for m, _ in ket_k]
    cap_mh = [(m, 1 if q > 0.5 else -1) for m, q in ket_k]
    p(f"## 2. Tập kiểm {TU_KIEM} → {DEN_KIEM} (khoá trước khi chạy; λ = {lam:g} chọn ở mục 1)")
    p("")
    L.extend(HEAD)
    p(dong("**Mô hình**", cap_mh))
    for ten, cap in moc(kiem).items():
        p(dong(ten, cap))
    p("")
    p("Theo nửa năm:")
    p("")
    L.extend(HEAD)
    for a, b in (("2025-01-01", "2025-06-30"), ("2025-07-01", "2025-12-31"), ("2026-01-01", "2026-06-30"),
                 ("2026-07-01", "2026-10-31")):
        sub = [(m, h) for m, h in cap_mh if a <= m["ngay"] <= b]
        p(dong(f"Mô hình {a[:7]}…{b[:7]}", sub))
        p(dong(f"  Luôn TĂNG {a[:7]}…{b[:7]}", [(m, 1) for m, _ in sub]))
    p("")
    theo_ngay = {m["ngay"]: (m, h) for m, h in cap_mh}
    nd = nguoi_do(theo_ngay)
    ngay_nd = sorted(nd)
    p(f"### Trên các ngày người đó live ({len(ngay_nd)} ngày, {ngay_nd[0]} → {ngay_nd[-1]}; buổi gần 11:00 VN nhất, "
      "chấm từ 11:00 VN)")
    p("")
    L.extend(HEAD)
    p(dong("Người đó (hướng H4 cuối buổi)", [(theo_ngay[d][0], nd[d]) for d in ngay_nd]))
    p(dong("Mô hình", [theo_ngay[d] for d in ngay_nd]))
    for ten, cap in moc([theo_ngay[d][0] for d in ngay_nd]).items():
        p(dong(ten, cap))
    p("")
    p("Từng công cụ đứng riêng trên tập kiểm:")
    p("")
    bang_cong_cu(L, kiem)
    p("")
    he_so(L, mh_k)
    p("")
    ket_l, _ = walk(ds, lam, TU_LIVE, ds[-1]["ngay"])
    p(f"## 3. Live mới từ {TU_LIVE} ({len(ket_l)} ngày đã có đích — quá ít để kết luận, chỉ để theo dõi)")
    p("")
    L.extend(HEAD)
    p(dong("Mô hình", [(m, 1 if q > 0.5 else -1) for m, q in ket_l]))
    for ten, cap in moc([m for m, _ in ket_l]).items():
        p(dong(ten, cap))
    p("")
    p("## Kết luận (luật chốt trước — mô hình trên tập kiểm)")
    p("")
    n, a, pa, b, pb = tk(cap_mh)
    p(f"Mô hình đúng hướng {a:.1f}% / {n} ngày (p = {pa:.3f}), lãi TB {b:+.3f}%/lệnh (p = {pb:.3f}) → "
      f"{ket_luan(cap_mh, kiem)}.")
    (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
