#!/usr/bin/env python3
"""Kiểm luật "ngược động lượng H4" trên mẫu độc lập: nến D1 BTC 08–12/2025.

Luật CHÍNH (chốt trước): 07:00 VN, nến H4 vừa đóng TRÊN dải EMA34 (high/low) → đoán nến D1 vừa mở ĐỎ; DƯỚI dải → XANH;
trong dải → không vào. Luật PHỤ: ngược dấu đa số 6 tín hiệu động lượng (dải EMA34 H4, EMA200 H4, RSI H4, kéo giãn,
đà 24h, đà 72h); hoà → không vào. Giả thuyết nảy ra từ dữ liệu 2026 (`hoc_v5/mau_d1/KET_QUA.md`).
Đặc trưng / đích dùng lại `hoc_v5/mau_d1/mau_d1.py` (đã soát + kiểm rò). Thiết kế: hoc_v5/nguoc_h4/KHOA_THIET_KE.md.
Cách dùng (từ gốc repo):
  python -X utf8 hoc_v5/nguoc_h4/nguoc_h4.py --mau   # chỉ đếm ngày / ngày có lệnh, không chấm
  python -X utf8 hoc_v5/nguoc_h4/nguoc_h4.py         # đầy đủ → hoc_v5/nguoc_h4/KET_QUA.md
"""
import datetime as dt
import hashlib
import sys
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
sys.path.insert(0, str(GOC / "hoc_v5" / "mau_d1"))
import mau_d1 as M  # noqa: E402  (import là đã vá GIO_QD = 0 + F&G ngày d−1)

TT = M.TT
KIEM = ("2025-08-01", "2025-12-31")
NGUON = ("2026-01-07", "2026-11-02")     # nơi giả thuyết nảy ra — trong mẫu, chỉ để tham chiếu
LIVE = ("2026-11-03", "2026-12-31")
DL6 = ["h4_dai34", "h4_e200", "h4_rsi", "h4_keo", "da_1n", "da_3n"]


def chinh(m):
    return -TT.dau(m["f"]["h4_dai34"])


def phu(m):
    return -TT.dau(sum(TT.dau(m["f"][k]) for k in DL6))


def lenh(ds, luat):
    return [(m, luat(m)) for m in ds if luat(m)]


def bang(p, ds, ten_mau):
    c, f = lenh(ds, chinh), lenh(ds, phu)
    p(f"### {ten_mau}: {len(ds)} ngày {ds[0]['ngay']} → {ds[-1]['ngay']}")
    p("")
    p(M.HEAD[0].replace(" log-loss |", "").replace("| Cách đoán", "| Cách đoán"))
    p("|---|---|---|---|---|---|")
    for ten, cp in (("**CHÍNH: ngược dải EMA34 H4** (ngày ngoài dải)", c),
                    ("  Luôn XANH — cùng ngày có lệnh", [(m, 1) for m, _ in c]),
                    ("  Luôn ĐỎ — cùng ngày có lệnh", [(m, -1) for m, _ in c]),
                    ("  Theo sách (theo dải EMA34 H4)", [(m, -h) for m, h in c]),
                    ("PHỤ: ngược đa số 6 tín hiệu động lượng", f),
                    ("  Luôn XANH — cùng ngày có lệnh", [(m, 1) for m, _ in f]),
                    ("  Luôn ĐỎ — cùng ngày có lệnh", [(m, -1) for m, _ in f]),
                    ("Luôn XANH — mọi ngày", [(m, 1) for m in ds])):
        p(M.dong(ten, cp)[:-4] if cp else f"| {ten} | 0 | — | — | — | — |")
    p("")
    xanh_nen = 100 * sum(m["y"] for m in ds) / len(ds)
    do_ = [(m, h) for m, h in c if h < 0]
    xa = [(m, h) for m, h in c if h > 0]
    p(f"Hai phía của luật CHÍNH (tỉ lệ nền: {xanh_nen:.1f}% ngày xanh / {100 - xanh_nen:.1f}% ngày đỏ trong mẫu):")
    p("")
    p(f"- H4 trên dải → đoán ĐỎ: {len(do_)} ngày, đúng {M.tk(do_)[2]:.1f}% (nền đỏ {100 - xanh_nen:.1f}%), "
      f"lãi TB {M.tk(do_)[4]:+.3f}%" if do_ else "- H4 trên dải: 0 ngày")
    p(f"- H4 dưới dải → đoán XANH: {len(xa)} ngày, đúng {M.tk(xa)[2]:.1f}% (nền xanh {xanh_nen:.1f}%), "
      f"lãi TB {M.tk(xa)[4]:+.3f}%" if xa else "- H4 dưới dải: 0 ngày")
    p("")
    return c


def main():
    ra = [m for m in M.lap(TT.doc_nen()) if m["y"] is not None]
    lay = lambda a, b: [m for m in ra if a <= m["ngay"] <= b]  # noqa: E731
    kiem = lay(*KIEM)
    if "--mau" in sys.argv:
        print(f"Kiểm {len(kiem)} ngày {kiem[0]['ngay']} → {kiem[-1]['ngay']}; luật CHÍNH có lệnh "
              f"{len(lenh(kiem, chinh))} ngày, PHỤ {len(lenh(kiem, phu))} ngày")
        return
    L = []
    p = L.append
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    p("# Luật ngược động lượng H4 — màu nến D1 BTC, mẫu độc lập 08–12/2025")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/nguoc_h4/nguoc_h4.py` · "
      f"sha256(nguoc_h4.py) = `{sha}`. Quyết định 07:00 VN, đích = nến D1 Binance USDT-M perp vừa mở đóng xanh/đỏ, vào giá "
      f"mở ra giá đóng, phí khứ hồi {100 * M.PHI:.1f}%. Thiết kế: `KHOA_THIET_KE.md`.")
    p("")
    p("## 1. Mẫu kiểm độc lập (khoá trước khi chạy)")
    p("")
    c = bang(p, kiem, "08–12/2025")
    p("Theo tháng (luật CHÍNH · luôn XANH cùng ngày):")
    p("")
    p("| Tháng | n | Luật CHÍNH đúng | Lãi TB | Luôn XANH đúng |")
    p("|---|---|---|---|---|")
    for th in ("2025-08", "2025-09", "2025-10", "2025-11", "2025-12"):
        sub = [(m, h) for m, h in c if m["ngay"][:7] == th]
        if sub:
            a, x = M.tk(sub), M.tk([(m, 1) for m, _ in sub])
            p(f"| {th} | {a[0]} | {a[1]}/{a[0]} = {a[2]:.1f}% | {a[4]:+.3f}% | {x[2]:.1f}% |")
    p("")
    p("## 2. Tham chiếu (trong mẫu — nơi giả thuyết nảy ra, không dùng để kết luận)")
    p("")
    bang(p, lay(*NGUON), "2026-01-07 → 2026-11-02")
    lv = lay(*LIVE)
    if lv:
        bang(p, lv, "Live mới từ 2026-11-03 (rất ít ngày)")
    p("## Kết luận (luật chốt trước — luật CHÍNH trên 08–12/2025)")
    p("")
    n, k, a, pa, bl, pb = M.tk(c)
    ax = M.tk([(m, 1) for m, _ in c])[2]
    ad = M.tk([(m, -1) for m, _ in c])[2]
    if a > 50 and pa < 0.05 and bl > 0 and a > ax and a > ad:
        kl = "**ĐỨNG ĐƯỢC trên mẫu độc lập**"
    elif a > 50 and bl > 0:
        kl = "**Dương nhưng chưa chứng minh được**"
    else:
        kl = "**KHÔNG đứng được**"
    p(f"- Luật CHÍNH đúng {k}/{n} = {a:.1f}% (p = {pa:.3f}), lãi TB {bl:+.3f}%/lệnh (p = {pb:.3f}); cùng ngày: luôn XANH "
      f"{ax:.1f}%, luôn ĐỎ {ad:.1f}% → {kl}.")
    (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
