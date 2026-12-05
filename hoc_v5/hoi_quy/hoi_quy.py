#!/usr/bin/env python3
"""Hồi quy logistic GIỮ / LẬT view H4 — thử "dữ liệu thành trọng số" trên các điều kiện đã khoá ở hoc_v5/giu_lat/.

Thiết kế chốt TRƯỚC khi chạy: hoc_v5/hoi_quy/KHOA_THIET_KE.md (gồm sha256 của file này).
Đầu vào (chỉ đọc): hoc_v5/giu_lat/dac_trung_moi.csv + định nghĩa điều kiện DK / DK_TL trong phan_tich.py (file khoá).
Cách dùng (từ gốc repo):
  python -X utf8 hoc_v5/hoi_quy/hoi_quy.py --chi-hoc   # chỉ tập học (< 2026-07-01), không đọc nhãn tập kiểm — gỡ lỗi
  python -X utf8 hoc_v5/hoi_quy/hoi_quy.py             # đầy đủ → hoc_v5/hoi_quy/KET_QUA.md
"""
import datetime as dt
import hashlib
import math
import sys
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
sys.path.insert(0, str(GOC / "hoc_v5" / "giu_lat"))
import phan_tich as pt  # noqa: E402  (file khoá — chỉ import, không sửa)

# Đúng danh sách `ung_vien` trong hoc_v5/giu_lat/LUAT_KHOA.md (chọn trên tập học theo lời / hành vi người đó).
UNG_VIEN = [
    "vh_cham_rau", "vh_dong_1h4", "vh_dong_2h4", "vh_dong_dung_khung", "vh_dong_d1", "vh_ben_kia", "cham_dich",
    "cham_chang1", "vh_dong_vol", "h4_lon_nguoc", "h4_lon_nguoc_vol", "vol_h4_nguoc", "vol_d1_lon",
    "d1_nhan_chim_nguoc", "d1_cuoi_nguoc", "thu_hai", "dau_tuan", "dau_thang", "h4_sai_dai34", "h4_sai_e89",
    "h4_sai_e200", "d1_sai_dai34", "d1_sai_e89", "d1_sai_e200", "rsi_h4_cuc", "rsi_d1_cuc", "nguoc_pha_w1", "chum_h4",
    "tin_lon_giua", "tin_lon_sap24", "tin_lon_sap48", "cua_so_fomc", "pm_moi_truong_nguoc", "pm_7n_nguoc", "pm_nguoc",
    "truoc_nhac_tin", "truoc_cho_tin", "truoc_pv", "truoc_chac_thap", "truoc_doi_y", "truoc_chang1_nguoc",
    "tl_pha_nguoc", "tl_pha_nguoc_h4", "tl_pha_nguoc_d1", "tl_pha_nguoc_2nen", "tl_pha_nguoc_vol", "tl_pha_thuan",
]
# Trendline bị khoá biến thể trên CẢ 180 buổi → bản chính bỏ, chỉ chạy phụ để tham khảo.
UNG_CHINH = [m for m in UNG_VIEN if not m.startswith("tl_")]
K_MAX = 5
LAM_LUOI = (10.0, 3.0, 1.0, 0.3)  # thứ tự = ưu tiên khi hoà (phạt mạnh trước)
MIN_HO_TRO = 4
NGUONG = 0.5
THANG_CV_DAU = "2026-03"
TU_KIEM = "2026-07"
MOC = ["Giữ view", "Luôn GIẢM", "Luật từ trên xuống", "Chép buổi trước"]


def doc_du_lieu(chi_hoc):
    rows, _ = pt.doc("moi")
    if chi_hoc:
        rows = [r for r in rows if r["tap"] == "hoc"]
    fmap = {ma: f for ma, _, _, f, _ in pt.DK + pt.DK_TL}
    mota = {ma: mo for ma, _, mo, _, _ in pt.DK + pt.DK_TL}
    ds = []
    for r in rows:
        if r["view"] not in pt.DAU or r["nhan"] not in pt.NHAN:
            continue
        x = {ma: 1 if fmap[ma](r) is True else 0 for ma in UNG_VIEN}
        y = None if r["nhan"] == "PHAN_VAN" else int(r["nhan"] == pt.NGUOC[r["view"]])
        ds.append({"r": r, "thang": r["thang"], "x": x, "y": y})
    return ds, mota


# ───────────────────────── logistic L2 (Newton) ─────────────────────────
def giai(A, b):
    n = len(b)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c]))
        M[c], M[p] = M[p], M[c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            for j in range(c, n + 1):
                M[i][j] -= f * M[c][j]
    z = [0.0] * n
    for i in range(n - 1, -1, -1):
        z[i] = (M[i][n] - sum(M[i][j] * z[j] for j in range(i + 1, n))) / M[i][i]
    return z


def sig(t):
    return 1 / (1 + math.exp(-t)) if t >= 0 else math.exp(t) / (1 + math.exp(t))


def fit(X, Y, lam):
    """X: list hàng [1, x1..xk]; phạt L2 lam/2·Σw² (không phạt hệ số chặn). Trả (beta, log-likelihood có phạt)."""
    p = len(X[0])
    b = [0.0] * p
    for _ in range(100):
        g = [0.0] * p
        H = [[0.0] * p for _ in range(p)]
        for x, y in zip(X, Y):
            mu = sig(sum(bi * xi for bi, xi in zip(b, x)))
            w = mu * (1 - mu)
            for i in range(p):
                if x[i]:
                    g[i] += (y - mu) * x[i]
                    for j in range(p):
                        if x[j]:
                            H[i][j] += w * x[i] * x[j]
        for i in range(1, p):
            g[i] -= lam * b[i]
            H[i][i] += lam
        d = giai(H, g)
        b = [bi + di for bi, di in zip(b, d)]
        if max(abs(di) for di in d) < 1e-9:
            break
    ll = 0.0
    for x, y in zip(X, Y):
        mu = min(max(sig(sum(bi * xi for bi, xi in zip(b, x))), 1e-12), 1 - 1e-12)
        ll += y * math.log(mu) + (1 - y) * math.log(1 - mu)
    return b, ll - lam / 2 * sum(bi * bi for bi in b[1:])


def ma_tran(ds, chon):
    return [[1] + [d["x"][m] for m in chon] for d in ds]


def duong_tien(ds_hoc, ung, lam):
    """Chọn tiến tham lam: mỗi bước thêm điều kiện làm log-likelihood (có phạt) trên tập đang học tăng nhất.
    Trả danh sách mô hình k = 0..K_MAX: (chon, beta)."""
    fit_ds = [d for d in ds_hoc if d["y"] is not None]
    Y = [d["y"] for d in fit_ds]
    du = [m for m in ung if sum(d["x"][m] for d in fit_ds) >= MIN_HO_TRO]
    chon = []
    beta, _ = fit(ma_tran(fit_ds, chon), Y, lam)
    out = [(list(chon), beta)]
    for _ in range(K_MAX):
        tot = None
        for m in du:
            if m in chon:
                continue
            b, ll = fit(ma_tran(fit_ds, chon + [m]), Y, lam)
            if tot is None or ll > tot[0] + 1e-12:
                tot = (ll, m, b)
        if tot is not None:
            chon.append(tot[1])
            beta = tot[2]
        out.append((list(chon), beta))  # hết ứng viên → giữ mô hình cũ cho k lớn hơn
    return out


def xac_suat(d, mh):
    chon, beta = mh
    return sig(beta[0] + sum(bi * d["x"][m] for bi, m in zip(beta[1:], chon)))


def du_doan(d, mh):
    v = d["r"]["view"]
    return pt.NGUOC[v] if xac_suat(d, mh) > NGUONG else v


def log_loss(ds, mh):
    s = 0.0
    for d in ds:
        if d["y"] is None:
            continue
        q = min(max(xac_suat(d, mh), 1e-12), 1 - 1e-12)
        s -= d["y"] * math.log(q) + (1 - d["y"]) * math.log(1 - q)
    return s


# ───────────────────────── quy trình ─────────────────────────
def chay(ds, ung, thang_du_bao):
    """Với mỗi tháng t (từ THANG_CV_DAU): học trên buổi < t, cho mọi (k, lam). Chọn (k, lam) cho tháng m bằng log-loss gộp
    trên các tháng t ∈ [THANG_CV_DAU, m) — mỗi tháng t đoán bởi mô hình học trên buổi < t. Trả dict kết quả."""
    cac_thang = sorted({d["thang"] for d in ds if d["thang"] >= THANG_CV_DAU})
    duong = {}
    for t in sorted(set(cac_thang) | set(thang_du_bao)):
        hoc = [d for d in ds if d["thang"] < t]
        for lam in LAM_LUOI:
            duong[(t, lam)] = duong_tien(hoc, ung, lam)

    def chon_sieu(m):
        tot, bang = None, []
        for k in range(K_MAX + 1):
            for lam in LAM_LUOI:
                ll, dung, n, nfit = 0.0, 0, 0, 0
                for t in cac_thang:
                    if t >= m:
                        continue
                    mh = duong[(t, lam)][k]
                    thu = [d for d in ds if d["thang"] == t]
                    ll += log_loss(thu, mh)
                    nfit += sum(d["y"] is not None for d in thu)
                    dung += sum(du_doan(d, mh) == d["r"]["nhan"] for d in thu)
                    n += len(thu)
                bang.append((k, lam, ll / nfit, dung, n))
                if tot is None or ll / nfit < tot[2] - 1e-12:
                    tot = (k, lam, ll / nfit)
        return tot, bang

    kq = {}
    for m in thang_du_bao:
        (k, lam, ll), bang = chon_sieu(m)
        mh = duong[(m, lam)][k]
        kq[m] = {"k": k, "lam": lam, "ll_cv": ll, "bang": bang, "mh": mh, "mh0": duong[(m, LAM_LUOI[0])][0],
                 "thu": [d for d in ds if d["thang"] == m]}
    return kq


def moc(d, ten):
    r = d["r"]
    return {"Giữ view": r["view"], "Luôn GIẢM": "GIAM", "Luật từ trên xuống": r["luat_tren_xuong"],
            "Chép buổi trước": r["nhan_truoc"]}[ten]


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) for i in range(b, n + 1)) / 2 ** n


def ty(a, b):
    return f"{a}/{b} = {100 * a / b:.0f}%" if b else f"{a}/0"


def mo_ta_mh(mh, mota):
    chon, beta = mh
    s = [f"chặn {beta[0]:+.2f}"] + [f"`{m}` ({mota[m]}) {b:+.2f}" for m, b in zip(chon, beta[1:])]
    return " · ".join(s)


def bang_cv(L, bang):
    L.append("| k | λ | log-loss TB | trùng nhãn 3 lớp |")
    L.append("|---|---|---|---|")
    for k, lam, ll, dung, n in bang:
        L.append(f"| {k} | {lam:g} | {ll:.4f} | {ty(dung, n)} |")


def bao_cao_kiem(L, ten, cap3):
    """cap3: list (d, mô hình, mô hình k = 0 cùng tập học). Log-loss chỉ trên buổi không PHÂN VÂN."""
    cap = [(d, du_doan(d, mh)) for d, mh, _ in cap3]
    nfit = sum(d["y"] is not None for d, _, _ in cap3)
    ll = sum(log_loss([d], mh) for d, mh, _ in cap3) / nfit
    ll0 = sum(log_loss([d], mh0) for d, _, mh0 in cap3) / nfit
    n = len(cap)
    dung = sum(p == d["r"]["nhan"] for d, p in cap)
    gv = [d["r"]["view"] == d["r"]["nhan"] for d, _ in cap]
    md = [p == d["r"]["nhan"] for d, p in cap]
    b = sum(m and not g for m, g in zip(md, gv))
    c = sum(g and not m for m, g in zip(md, gv))
    pv = mcnemar(b, c)
    so_lat = sum(p != d["r"]["view"] for d, p in cap)
    lat_dung = sum(p != d["r"]["view"] and p == d["r"]["nhan"] for d, p in cap)
    L.append(f"| {ten} | {n} | **{ty(dung, n)}** | " + " | ".join(
        ty(sum(moc(d, k) == d["r"]["nhan"] for d, _ in cap), n) for k in MOC) + f" | {so_lat} ({lat_dung} đúng) | "
        f"{b} / {c} | {pv:.3f} | {ll:.4f} / {ll0:.4f} |")
    return n, dung, sum(gv), b, c, pv, ll, ll0


def ket_luan(b, c, pv):
    if b > c and pv < 0.05:
        return "**CÓ GIÁ TRỊ**: hơn giữ view có ý nghĩa thống kê (McNemar một phía p < 0,05)."
    if b > c:
        return f"**Nhỉnh hơn nhưng chưa chứng minh được** (p = {pv:.3f} ≥ 0,05)."
    return "**Không hơn giữ view.**"


def main():
    chi_hoc = "--chi-hoc" in sys.argv
    ds, mota = doc_du_lieu(chi_hoc)
    L = []
    p = L.append
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()  # git autocrlf
    p("# Hồi quy logistic GIỮ / LẬT view H4 — kết quả")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/hoi_quy/hoi_quy.py"
      f"{' --chi-hoc' if chi_hoc else ''}` · sha256(hoi_quy.py) = `{sha}`.")
    p("Thiết kế chốt trước: `hoc_v5/hoi_quy/KHOA_THIET_KE.md`. Thước đo = % trùng nhãn 3 lớp (như `LUAT_KHOA.md`).")
    p("")

    if chi_hoc:
        kq = chay(ds, UNG_CHINH, [TU_KIEM])
        x = kq[TU_KIEM]
        p(f"## Chỉ tập học — kiểm chéo theo tháng {THANG_CV_DAU}…2026-06 (mỗi tháng đoán bởi mô hình học trên buổi trước nó)")
        p("")
        bang_cv(L, x["bang"])
        p("")
        p(f"Chọn: k = {x['k']}, λ = {x['lam']:g} (log-loss {x['ll_cv']:.4f}). Mô hình học trên toàn tập học: "
          f"{mo_ta_mh(x['mh'], mota)}")
        print("\n".join(L))
        return

    thang_kiem = sorted({d["thang"] for d in ds if d["thang"] >= TU_KIEM})
    HEAD = ["| Lượt | n | Mô hình | " + " | ".join(MOC) + " | Số buổi đoán LẬT | b / c | p McNemar | log-loss mô hình / k=0 |",
            "|---|---|---|" + "---|" * len(MOC) + "---|---|---|---|"]
    tong = {}
    for nhan_ban, ung in (("chinh", UNG_CHINH), ("phu_tl", UNG_VIEN)):
        kq = chay(ds, ung, thang_kiem)
        tieu = "CHÍNH — 41 điều kiện (bỏ trendline)" if nhan_ban == "chinh" else "PHỤ (tham khảo) — 47 điều kiện, có trendline"
        p(f"## {tieu}")
        p("")
        p("### Walk-forward (kết quả chính): tháng m đoán bởi mô hình học trên mọi buổi < m; k, λ chọn lại mỗi tháng")
        p("")
        for m in thang_kiem:
            x = kq[m]
            p(f"- **{m}**: k = {x['k']}, λ = {x['lam']:g} (log-loss CV {x['ll_cv']:.4f}) → {mo_ta_mh(x['mh'], mota)}")
        p("")
        L.extend(HEAD)
        cap_wf = []
        for m in thang_kiem:
            cap = [(d, kq[m]["mh"], kq[m]["mh0"]) for d in kq[m]["thu"]]
            cap_wf += cap
            bao_cao_kiem(L, f"kiểm {m}", cap)
        r_wf = bao_cao_kiem(L, "**Gộp T7–T10**", cap_wf)
        p("")
        p("### Tĩnh (như `LUAT_KHOA.md`): chọn + học chỉ trên buổi < 2026-07-01, đoán cả T7–T10")
        p("")
        x7 = kq[TU_KIEM]
        p(f"k = {x7['k']}, λ = {x7['lam']:g} → {mo_ta_mh(x7['mh'], mota)}")
        p("")
        L.extend(HEAD)
        cap_tinh = [(d, x7["mh"], x7["mh0"]) for m in thang_kiem for d in kq[m]["thu"]]
        r_tinh = bao_cao_kiem(L, "Gộp T7–T10 (tĩnh)", cap_tinh)
        p("")
        p(f"Kiểm chéo trong tập học ({THANG_CV_DAU}…2026-06) dùng để chọn k, λ cho bản tĩnh / tháng 07:")
        p("")
        bang_cv(L, x7["bang"])
        p("")
        tong[nhan_ban] = (r_wf, r_tinh)

    n, dung, gv, b, c, pv, ll, ll0 = tong["chinh"][0]
    p("## Kết luận (theo luật chốt trước — chỉ bản CHÍNH, walk-forward)")
    p("")
    p(f"Mô hình {ty(dung, n)} vs giữ view {ty(gv, n)} — b (mô hình đúng, giữ view sai) = {b}, "
      f"c (ngược lại) = {c}. {ket_luan(b, c, pv)}")
    p("")
    p(f"Phụ — xác suất có mang thông tin ngoài mẫu không: log-loss mô hình {ll:.4f} vs tỉ lệ nền (k = 0) {ll0:.4f} → "
      + ("mô hình TỐT hơn tỉ lệ nền." if ll < ll0 else "mô hình KHÔNG tốt hơn tỉ lệ nền."))
    (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
