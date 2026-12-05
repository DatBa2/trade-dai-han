#!/usr/bin/env python3
"""Lệnh MÁY MÓC theo sổ tay người đó, giữ tới TP hoặc nến đóng qua mốc sai — hai hệ khung H4 và D1, BTC perp.

Mỗi nến khung K (H4 / D1) đóng, đang không có lệnh:
  1. Phe (NHAP_VAI Bước 5): đóng trên dải EMA34 (high/low) và trên EMA89 → chỉ LONG; đóng dưới dải EMA34, dưới EMA89 và
     EMA200 → chỉ SHORT; còn lại → không đặt. Khung lớn hơn (H4 → D1, D1 → W1) phải đóng cùng phía EMA89 của nó.
  2. Sóng (§6.1): đỉnh B = fractal 7 nến gần nhất đã xác nhận theo chiều lệnh, A = fractal ngược chiều ngay trước B.
     Chưa có nến đóng qua A kể từ B. Vào = limit ở Fibo 0.5 của A→B, giá đóng hiện tại chưa tới đó.
  3. Limit chỉ sống trong nến K kế tiếp; khớp → giữ tới TP (râu chạm; CHÍNH: Fibo mở rộng 1.0 = vào ± |B − A|, PHỤ: B)
     hoặc nến K ĐÓNG qua A (thoát ở giá đóng). Không SL, không hạn, mỗi hệ 1 lệnh một lúc. Phí khứ hồi 0,1%.
Thiết kế chốt trước: hoc_v5/lenh_may/KHOA_THIET_KE.md.
Cách dùng (từ gốc repo):
  python -X utf8 hoc_v5/lenh_may/lenh_may.py --tai    # tải nến 1h Binance USDT-M perp (khớp lệnh / chạm TP)
  python -X utf8 hoc_v5/lenh_may/lenh_may.py --mau    # tự kiểm logic + rò tương lai + khớp 1h/4h, không chấm
  python -X utf8 hoc_v5/lenh_may/lenh_may.py          # đầy đủ → hoc_v5/lenh_may/KET_QUA.md
"""
import bisect
import datetime as dt
import hashlib
import math
import sys
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
sys.path.insert(0, str(GOC / "hoc_v5" / "thi_truong"))
import thi_truong as TT  # noqa: E402
import chi_bao as cb  # noqa: E402  (thi_truong đã thêm cong_cu vào sys.path)

DL1 = RA / "du_lieu" / "btcusdt_perp_1h.csv"
H1, H4, NGAY = 3600, TT.H4, TT.NGAY
TUAN = 7 * NGAY
PHI = 0.001
TAI_TU = "2025-08-01 00:00"
TU = "2025-09-01 00:00"          # UTC; lệnh đầu tiên đặt từ đây (≤ 15 tháng trước dữ liệu cuối)
GIUA = "2026-03-01 00:00"
FIB_VAO = 0.5
K = 3
P_NGUONG = 0.025                  # 2 hệ (H4, D1) → Bonferroni


# ───────────────────────── dữ liệu ─────────────────────────
def tai():
    sys.path.insert(0, str(GOC / "bot_v5"))
    import nen
    nen4 = TT.doc_nen()
    a, b = TT.ts(TAI_TU), nen4[-1][0] + H4
    moi = nen._binance_tai("binance_fapi", "BTCUSDT", "1H", a, b)
    DL1.parent.mkdir(parents=True, exist_ok=True)
    ra = sorted(moi.values())
    with DL1.open("w", encoding="utf-8", newline="\n") as f:
        f.write("mo_utc,o,h,l,c\n")
        for mo, _, o, h, l, c, _ in ra:
            f.write(f"{TT.s_utc(mo)},{o},{h},{l},{c}\n")
    thieu = sum((ra[i][0] - ra[i - 1][0]) // H1 - 1 for i in range(1, len(ra)))
    print(f"{len(ra)} nến 1h {TT.s_utc(ra[0][0])} → {TT.s_utc(ra[-1][0])} (mở, UTC); thiếu {thieu}")


class G1:
    def __init__(self, rows):
        self.mo = [r[0] for r in rows]
        self.o, self.h, self.l, self.c = ([r[k] for r in rows] for k in range(1, 5))


def doc_1h():
    rows = []
    for dong in DL1.read_text(encoding="utf-8").splitlines()[1:]:
        x = dong.split(",")
        rows.append((TT.ts(x[0]),) + tuple(float(v) for v in x[1:5]))
    return G1(rows)


class Khung:
    def __init__(self, nen4, do_dai, goc=0):
        het = nen4[-1][0] + H4
        ds = [(mo, mo + H4, o, h, l, c, v) for mo, o, h, l, c, v in nen4] if do_dai == H4 else TT.gop(nen4, do_dai, goc)
        ds = [x for x in ds if x[1] <= het]          # bỏ nến khung lớn chưa đóng ở cuối dữ liệu
        self.do_dai, self.goc = do_dai, goc
        self.mo, self.dong = [x[0] for x in ds], [x[1] for x in ds]
        self.h, self.l, self.c = ([x[k] for x in ds] for k in (3, 4, 5))
        self.e34h, self.e34l = cb.ema(self.h, 34), cb.ema(self.l, 34)
        self.e89, self.e200 = cb.ema(self.c, 89), cb.ema(self.c, 200)
        self.fd, self.fl = cb.fractal(self.h, self.l, K)
        self.fd_i, self.fl_i = [i for i, _ in self.fd], [i for i, _ in self.fl]

    def chi_so(self, T):
        return bisect.bisect_right(self.dong, T) - 1

    def phe(self, t):
        if None in (self.e34h[t], self.e34l[t], self.e89[t], self.e200[t]):
            return 0
        c = self.c[t]
        if c > self.e34h[t] and c > self.e89[t]:
            return 1
        if c < self.e34l[t] and c < self.e89[t] and c < self.e200[t]:
            return -1
        return 0


def setup(F, Fl, t):
    """Tại nến t (đã đóng) của khung F → (s, A, B, vào, tp_chinh, tp_phu) hoặc None."""
    s = F.phe(t)
    if not s:
        return None
    tl = Fl.chi_so(F.dong[t])
    if tl < 0 or Fl.e89[tl] is None or (Fl.c[tl] - Fl.e89[tl]) * s <= 0:
        return None
    dinh = F.fd[:cb.fractal_da_xac_nhan(F.fd, F.fd_i, t, K)]
    day = F.fl[:cb.fractal_da_xac_nhan(F.fl, F.fl_i, t, K)]
    cuc, nguoc = (dinh, day) if s > 0 else (day, dinh)
    if not cuc:
        return None
    ib, B = cuc[-1]
    truoc = [x for x in nguoc if x[0] < ib]
    if not truoc:
        return None
    A = truoc[-1][1]
    sau = F.c[ib + 1:t + 1]
    if sau and (min(sau) <= A if s > 0 else max(sau) >= A):
        return None
    vao = B - FIB_VAO * (B - A)                      # đúng cho cả hai chiều
    if (F.c[t] - vao) * s <= 0:
        return None
    return s, A, B, vao, vao + (B - A), B


def chay(G, do_dai, goc, T, s, A, vao, tp):
    """Limit `vao` sống trong (T, T + do_dai]; khớp → râu chạm tp (từ nến 1h sau nến khớp) → thoát ở tp; nến khung
    ĐÓNG qua A (kể cả nến 1h khớp) → thoát ở giá đóng. Cùng nến 1h: tp trước. Hết dữ liệu → giá cuối, 'mo'."""
    i = bisect.bisect_left(G.mo, T)
    while i < len(G.mo) and G.mo[i] < T + do_dai:
        if (G.l[i] <= vao) if s > 0 else (G.h[i] >= vao):
            break
        i += 1
    else:
        return None
    if i >= len(G.mo) or G.mo[i] >= T + do_dai:
        return None
    vao_t = G.mo[i]
    for j in range(i, len(G.mo)):
        if j > i and ((G.h[j] >= tp) if s > 0 else (G.l[j] <= tp)):
            return vao_t, G.mo[j] + H1, tp, "tp"
        dong = G.mo[j] + H1
        if (dong - goc) % do_dai == 0 and ((G.c[j] < A) if s > 0 else (G.c[j] > A)):
            return vao_t, dong, G.c[j], "sai"
    return vao_t, G.mo[-1] + H1, G.c[-1], "mo"


def he(G, F, Fl, phu=False):
    lenh, ranh = [], TT.ts(TU)
    for t in range(len(F.dong)):
        T = F.dong[t]
        if T < ranh:
            continue
        st = setup(F, Fl, t)
        if not st:
            continue
        s, A, B, vao, tp_c, tp_p = st
        r = chay(G, F.do_dai, F.goc, T, s, A, vao, tp_p if phu else tp_c)
        if r:
            vao_t, ra_t, ra, kq = r
            lenh.append({"dat": T, "s": s, "A": A, "B": B, "vao": vao, "tp": tp_p if phu else tp_c,
                         "vao_t": vao_t, "ra_t": ra_t, "ra": ra, "kq": kq})
            ranh = ra_t
    return lenh


# ───────────────────────── chấm ─────────────────────────
def lai(r):
    return r["s"] * (r["ra"] / r["vao"] - 1) - PHI


def _betacf(a, b, x):
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / (d if abs(d) > 1e-30 else 1e-30)
    h = d
    for m in range(1, 300):
        m2 = 2 * m
        for aa in (m * (b - m) * x / ((qam + m2) * (a + m2)), -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))):
            d = 1 + aa * d
            d = 1 / (d if abs(d) > 1e-30 else 1e-30)
            c = 1 + aa / c
            c = c if abs(c) > 1e-30 else 1e-30
            h *= d * c
    return h


def p_t(t, df):
    """P(T ≥ t), Student-t df bậc tự do (một phía)."""
    x = df / (df + t * t)
    lb = math.lgamma(df / 2 + 0.5) - math.lgamma(df / 2) - math.lgamma(0.5)
    bt = math.exp(lb + (df / 2) * math.log(x) + 0.5 * math.log(1 - x))
    ib = bt * _betacf(df / 2, 0.5, x) / (df / 2) if x < (df / 2 + 1) / (df / 2 + 1.5) \
        else 1 - bt * _betacf(0.5, df / 2, 1 - x) / 0.5
    return ib / 2 if t > 0 else 1 - ib / 2


def tom(ds):
    """→ (n, tp, sai, mở, % lãi, TB %, p, tổng %, sụt giảm lớn nhất %, giữ trung vị giờ)."""
    n = len(ds)
    if not n:
        return None
    x = [lai(r) for r in ds]
    tb = sum(x) / n
    sd = math.sqrt(sum((v - tb) ** 2 for v in x) / (n - 1)) if n > 1 else 0
    p = p_t(tb / (sd / math.sqrt(n)), n - 1) if sd > 0 else float("nan")
    dinh, cong, sut = 0.0, 0.0, 0.0
    for v in x:
        cong += v
        dinh = max(dinh, cong)
        sut = max(sut, dinh - cong)
    giu = sorted((r["ra_t"] - r["vao_t"]) / 3600 for r in ds)
    return (n, sum(r["kq"] == "tp" for r in ds), sum(r["kq"] == "sai" for r in ds), sum(r["kq"] == "mo" for r in ds),
            100 * sum(v > 0 for v in x) / n, 100 * tb, p, 100 * sum(x), 100 * sut, giu[n // 2])


HEAD = ["| Hệ | Số lệnh | TP / sai / còn mở | Lệnh lãi | Lãi TB/lệnh (p > 0) | Tổng lãi (cộng %) | Sụt giảm lớn nhất | "
        "Giữ trung vị |", "|---|---|---|---|---|---|---|---|"]


def dong(ten, ds):
    t = tom(ds)
    if not t:
        return f"| {ten} | 0 | — | — | — | — | — | — |"
    n, a, b, c, w, tb, p, s, sut, g = t
    return (f"| {ten} | {n} | {a} / {b} / {c} | {w:.0f}% | {tb:+.2f}% (p {p:.3f}) | **{s:+.1f}%** | {sut:.1f}% | "
            f"{g:.0f}h |")


def s_vn(t):
    return (dt.datetime.fromtimestamp(t, dt.timezone.utc) + dt.timedelta(hours=7)).strftime("%Y-%m-%d %H:%M")


# ───────────────────────── tự kiểm (--mau) ─────────────────────────
def tu_kiem():
    T0 = TT.ts("2030-01-01 00:00")

    def g(*bars):  # (o, h, l, c) từng nến 1h kể từ T0
        return G1([(T0 + k * H1, *b) for k, b in enumerate(bars)])
    kq = []
    # 1. LONG khớp nến 0, râu nến 0 chạm tp (bỏ qua), nến 1 chạm tp
    kq.append(chay(g((101, 111, 99, 105), (105, 111, 104, 106)), H4, 0, T0, 1, 90, 100, 110) == (T0, T0 + 2 * H1, 110, "tp"))
    # 2. LONG khớp, nến 1h đóng dưới A ở giờ không đóng H4 → chưa thoát; nến 4 (đóng H4) dưới A → sai
    bars = [(101, 101, 99, 100), (100, 100, 85, 88), (88, 89, 86, 87), (87, 88, 86, 87), (87, 88, 85, 86)]
    kq.append(chay(g(*bars), H4, 0, T0, 1, 90, 100, 110) == (T0, T0 + 4 * H1, 87, "sai"))
    # 3. Không chạm limit trong nến khung kế tiếp → None
    kq.append(chay(g(*[(105, 106, 104, 105)] * 6), H4, 0, T0, 1, 90, 100, 110) is None)
    # 4. SHORT khớp nến 1, chạm tp nến 2
    kq.append(chay(g((98, 99, 97, 98), (99, 101, 98, 100), (100, 100, 89, 90)), H4, 0, T0, -1, 110, 100, 90)
              == (T0 + H1, T0 + 3 * H1, 90, "tp"))
    # 5. Hết dữ liệu chưa TP / sai → 'mo' ở giá cuối
    kq.append(chay(g((101, 101, 99, 100), (100, 103, 99, 102)), H4, 0, T0, 1, 90, 100, 110) == (T0, T0 + 2 * H1, 102, "mo"))
    return kq


def tat_ca_setup(nen4):
    F4, F1, FW = Khung(nen4, H4), Khung(nen4, NGAY), Khung(nen4, TUAN, 4 * NGAY)
    return ({F4.dong[t]: setup(F4, F1, t) for t in range(len(F4.dong))},
            {F1.dong[t]: setup(F1, FW, t) for t in range(len(F1.dong))})


def main():
    if "--tai" in sys.argv:
        tai()
        return
    nen4 = TT.doc_nen()
    G = doc_1h()
    F4, F1, FW = Khung(nen4, H4), Khung(nen4, NGAY), Khung(nen4, TUAN, 4 * NGAY)
    if "--mau" in sys.argv:
        print("Tự kiểm logic thoát lệnh:", ["PASS" if x else "FAIL" for x in tu_kiem()])
        v4 = {x[0]: x for x in nen4}
        lech = 0
        for k in range(0, len(G.mo) - 3):
            if G.mo[k] % H4 == 0 and G.mo[k] in v4:
                o, h, l, c = G.o[k], max(G.h[k:k + 4]), min(G.l[k:k + 4]), G.c[k + 3]
                x = v4[G.mo[k]]
                lech += any(abs(a - b) > 0.05 for a, b in zip((o, h, l, c), x[1:5]))
        print(f"Nến 1h {len(G.mo)} ({TT.s_utc(G.mo[0])} → {TT.s_utc(G.mo[-1])} UTC); gộp 4h lệch file 4h: {lech} nến")
        goc4, goc1 = tat_ca_setup(nen4)
        for x in ("2025-11-15 00:00", "2026-03-10 00:00", "2026-08-20 00:00"):
            X = TT.ts(x)
            c4, c1 = tat_ca_setup([n for n in nen4 if n[0] + H4 <= X])
            l4 = sum(1 for T, v in c4.items() if T <= X and v != goc4[T])
            l1 = sum(1 for T, v in c1.items() if T <= X and v != goc1[T])
            print(f"Kiểm rò: cắt {x} UTC — setup H4 lệch {l4}, D1 lệch {l1} → {'PASS' if l4 == l1 == 0 else 'FAIL'}")
        n4 = sum(1 for T, v in goc4.items() if v and T >= TT.ts(TU))
        n1 = sum(1 for T, v in goc1.items() if v and T >= TT.ts(TU))
        print(f"Số nến có setup (chưa tính khớp / 1 lệnh một lúc): H4 {n4}, D1 {n1}")
        return

    L = []
    p = L.append
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    he_ = {"H4 CHÍNH (TP Fibo mở rộng 1.0)": he(G, F4, F1), "D1 CHÍNH (TP Fibo mở rộng 1.0)": he(G, F1, FW),
           "H4 phụ (TP = đỉnh/đáy B)": he(G, F4, F1, True), "D1 phụ (TP = đỉnh/đáy B)": he(G, F1, FW, True)}
    i0 = bisect.bisect_left(G.mo, TT.ts(TU))
    o0, c1 = G.o[i0], G.c[-1]
    giu_t, giu_g = 100 * (c1 / o0 - 1 - PHI), 100 * (1 - c1 / o0 - PHI)
    p("# Lệnh máy móc theo sổ tay người đó — giữ tới TP hoặc nến đóng qua mốc sai (H4, D1)")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/lenh_may/lenh_may.py` · sha256(lenh_may.py) = "
      f"`{sha}`. BTCUSDT Binance USDT-M perp; tín hiệu trên nến 4h (`hoc_v5/thi_truong/du_lieu/`), khớp / chạm TP trên nến 1h "
      f"(`du_lieu/btcusdt_perp_1h.csv`). Lệnh đặt từ {s_vn(TT.ts(TU))} → hết dữ liệu {s_vn(G.mo[-1] + H1)} VN. Phí khứ hồi "
      f"{100 * PHI:.1f}%, bỏ qua funding. Thiết kế: `KHOA_THIET_KE.md`.")
    p("")
    p(f"Mốc cả kỳ (giá {o0:,.0f} → {c1:,.0f}): giữ LONG {giu_t:+.1f}% · giữ SHORT {giu_g:+.1f}%.")
    p("")
    p("## 1. Tổng hợp")
    p("")
    L.extend(HEAD)
    for ten, ds in he_.items():
        p(dong(ten, ds))
    p("")
    for ten in ("H4 CHÍNH (TP Fibo mở rộng 1.0)", "D1 CHÍNH (TP Fibo mở rộng 1.0)"):
        ds = he_[ten]
        p(f"### {ten} — tách chiều / giai đoạn")
        p("")
        L.extend(HEAD)
        p(dong("LONG", [r for r in ds if r["s"] > 0]))
        p(dong("SHORT", [r for r in ds if r["s"] < 0]))
        p(dong(f"Đặt trước {GIUA[:10]}", [r for r in ds if r["dat"] < TT.ts(GIUA)]))
        p(dong(f"Đặt từ {GIUA[:10]}", [r for r in ds if r["dat"] >= TT.ts(GIUA)]))
        p("")
    p("## 2. Kết luận (luật chốt trước — hai hệ CHÍNH, ngưỡng p < 0,025 mỗi hệ)")
    p("")
    for ten in ("H4 CHÍNH (TP Fibo mở rộng 1.0)", "D1 CHÍNH (TP Fibo mở rộng 1.0)"):
        t = tom(he_[ten])
        if not t:
            p(f"- {ten}: không có lệnh → **Không kết luận được**.")
            continue
        s, pv = t[7], t[6]
        if s > 0 and t[5] > 0 and pv < P_NGUONG and s > max(giu_t, giu_g):
            kl = "**THẮNG**"
        elif s > 0:
            kl = "**Có lãi nhưng chưa chứng minh được**"
        else:
            kl = "**Lỗ**"
        p(f"- {ten}: {t[0]} lệnh, tổng {s:+.1f}%, TB {t[5]:+.2f}%/lệnh (p = {pv:.3f}); giữ LONG {giu_t:+.1f}% / giữ SHORT "
          f"{giu_g:+.1f}% → {kl}.")
    p("")
    p("## 3. Chi tiết lệnh (hai hệ CHÍNH, giờ VN)")
    for ten in ("H4 CHÍNH (TP Fibo mở rộng 1.0)", "D1 CHÍNH (TP Fibo mở rộng 1.0)"):
        p("")
        p(f"### {ten}")
        p("")
        p("| Đặt | Chiều | A (mốc sai) | B | Vào | TP | Khớp | Ra | Kết quả | Giá ra | Lãi |")
        p("|---|---|---|---|---|---|---|---|---|---|---|")
        for r in he_[ten]:
            p(f"| {s_vn(r['dat'])} | {'LONG' if r['s'] > 0 else 'SHORT'} | {r['A']:,.0f} | {r['B']:,.0f} | {r['vao']:,.0f} | "
              f"{r['tp']:,.0f} | {s_vn(r['vao_t'])} | {s_vn(r['ra_t'])} | {r['kq']} | {r['ra']:,.0f} | {100 * lai(r):+.2f}% |")
    (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
