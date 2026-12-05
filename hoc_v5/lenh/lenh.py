#!/usr/bin/env python3
"""Lệnh theo view của người đó có lãi không? — giữ tới TP hoặc nến đóng xác nhận sai (user 24/11/2026).

Cách cầm lệnh (user): có view thì vào, "vững tay chèo": chỉ thoát khi RÂU chạm đích chính (chốt tại đích) hoặc khi đủ
số nến ĐÚNG KHUNG người đó nói (H4/D1/...) ĐÓNG qua mốc sai → cắt ở giá đóng nến đó. Không SL đặt sẵn, không hạn.
Chỉ giai đoạn người đó live (buổi 06/01 → 30/10/2026); giá Binance USDT-M perp BTCUSDT 5m từ 2026-01-01.
Nhãn: hoc_v5/nhan/*.json (thien_huong_h4, dich_chinh, vo_hieu, lenh); giờ C buổi: hoc_v5/giu_lat/dac_trung_moi.csv.
Thiết kế chốt trước: hoc_v5/lenh/KHOA_THIET_KE.md.
Cách dùng (từ gốc repo):
  python -X utf8 hoc_v5/lenh/lenh.py --tai     # tải / nối nến 5m
  python -X utf8 hoc_v5/lenh/lenh.py           # → hoc_v5/lenh/KET_QUA.md
"""
import bisect
import csv
import datetime as dt
import glob
import hashlib
import json
import math
import sys
import time
from pathlib import Path

RA = Path(__file__).resolve().parent
GOC = RA.parents[1]
DL = RA / "du_lieu" / "btcusdt_perp_5m.csv"
NGUON_C = GOC / "hoc_v5" / "giu_lat" / "dac_trung_moi.csv"
M5 = 300
KHUNG_S = {"M15": 900, "H1": 3600, "H4": 4 * 3600, "D1": 86400, "W1": 7 * 86400}
GOC_KHUNG = {"W1": 4 * 86400}  # tuần mở thứ Hai 00:00 UTC (1970-01-05)
PHI = 0.001
BO = {"tung_buoi_True": 0, "tung_buoi_False": 0, "tuan_tu_thi_truong": 0, "tuan_tu_vung": 0}


def ts(s, fmt="%Y-%m-%d %H:%M"):
    return int(dt.datetime.strptime(s, fmt).replace(tzinfo=dt.timezone.utc).timestamp())


def s_vn(t):
    return dt.datetime.fromtimestamp(t + 7 * 3600, dt.timezone.utc).strftime("%Y-%m-%d %H:%M")


# ───────────────────────── dữ liệu ─────────────────────────
def tai():
    sys.path.insert(0, str(GOC / "bot_v5"))
    import nen
    cu = doc_nen() if DL.exists() else []
    tu = (cu[-1][0] + M5 if cu else ts("2026-01-01 00:00")) * 1000
    now = int(time.time())
    den = (now - now % M5) * 1000  # giờ mở nến đang chạy → chỉ nến đã đóng
    moi = {}
    while tu < den:
        j = nen._get_json(f"https://fapi.binance.com/fapi/v1/klines?symbol=BTCUSDT&interval=5m&startTime={tu}"
                          f"&endTime={den - 1}&limit=1500")
        for k in j:
            moi[int(k[0]) // 1000] = tuple(float(x) for x in k[1:6])
        if len(j) < 1500:
            break
        tu = int(j[-1][0]) + 1
    ra = cu + [(t,) + moi[t] for t in sorted(moi)]
    DL.parent.mkdir(parents=True, exist_ok=True)
    with DL.open("w", encoding="utf-8", newline="\n") as f:
        f.write("mo_utc,o,h,l,c,v\n")
        for x in ra:
            f.write(f"{dt.datetime.fromtimestamp(x[0], dt.timezone.utc):%Y-%m-%d %H:%M},{x[1]},{x[2]},{x[3]},{x[4]},{x[5]}\n")
    thieu = sum((ra[i][0] - ra[i - 1][0]) // M5 - 1 for i in range(1, len(ra)))
    print(f"{len(ra)} nến 5m, thêm {len(moi)}, thiếu {thieu} nến; cuối = mở {s_vn(ra[-1][0])} VN")


def doc_nen():
    ra = []
    for r in csv.reader(DL.open(encoding="utf-8")):
        if r[0] != "mo_utc":
            ra.append((ts(r[0]),) + tuple(float(x) for x in r[1:6]))
    return ra


def doc_buoi():
    C = {r["ten"]: ts(r["C_vn"]) - 7 * 3600 for r in csv.DictReader(NGUON_C.open(encoding="utf-8"))}
    ds = []
    for f in sorted(glob.glob(str(GOC / "hoc_v5" / "nhan" / "*.json"))):
        x = json.loads(Path(f).read_text(encoding="utf-8"))
        ten = Path(f).stem
        h = (x.get("cuoi_buoi") or {}).get("thien_huong_h4")
        if h not in ("TANG", "GIAM") or x.get("dich_chinh") is None or ten not in C:
            continue
        s = 1 if h == "TANG" else -1
        d = x["dich_chinh"]
        tp = (min(d) if s > 0 else max(d)) if isinstance(d, list) else d  # mép gần (như cham_dich)
        v = x.get("vo_hieu")
        vh = (v["gia"], v["khung"], v["so_nen"]) if v and v.get("gia") and v.get("khung") in KHUNG_S else None
        vao = None
        for l in x.get("lenh") or []:
            if l.get("chieu") == ("LONG" if s > 0 else "SHORT") and l.get("vao") and l.get("trang_thai") in ("de_xuat_moi", "dang_giu"):
                z = l["vao"]
                vao = (max(z) if s > 0 else min(z)) if isinstance(z, list) else z  # mép giá chạm tới trước
                break
        ds.append({"ten": ten, "C": C[ten], "s": s, "tp": float(tp), "vh": vh, "vao": vao})
    ds.sort(key=lambda b: b["C"])
    return ds


# ───────────────────────── mô phỏng ─────────────────────────
class Gia:
    def __init__(self, nen):
        self.n = nen
        self.t = [x[0] for x in nen]

    def gia_tai(self, t):
        """Close nến 5m cuối cùng có giờ ĐÓNG ≤ t."""
        i = bisect.bisect_right(self.t, t - M5) - 1
        return self.n[i][4]

    def tu(self, t):
        """Chỉ số nến 5m đầu tiên có giờ MỞ ≥ t."""
        return bisect.bisect_left(self.t, t)


def chay_lenh(G, vao_t, vao_gia, s, tp, vh):
    """Từ vao_t: râu chạm tp → thoát tại tp; vh = (giá, khung, n): n nến khung liên tiếp ĐÓNG qua giá (đóng sau vao_t)
    → thoát ở giá đóng. Chạm tp trong nến 5m kết thúc đúng lúc nến khung đóng → tp trước. Hết dữ liệu → giá cuối, 'mo'."""
    i = G.tu(vao_t)
    if vh:
        g, k, n = vh
        do_dai, goc = KHUNG_S[k], GOC_KHUNG.get(k, 0)
    dem = 0
    for j in range(i, len(G.n)):
        mo, o, h, l, c, _ = G.n[j]
        if (s > 0 and h >= tp) or (s < 0 and l <= tp):
            return mo + M5, tp, "tp"
        dong = mo + M5
        if vh and (dong - goc) % do_dai == 0 and dong > vao_t:
            sai = c < g if s > 0 else c > g  # close nến 5m cuối = close nến khung
            dem = dem + 1 if sai else 0
            if dem >= n:
                return dong, c, "sai"
    mo, _, _, _, c, _ = G.n[-1]
    return mo + M5, c, "mo"


def lai(s, vao, ra):
    return s * (ra / vao - 1) - PHI


def guong(b, gia):
    """Lệnh gương: đảo chiều, đích / mốc sai đối xứng qua giá vào."""
    vh = (2 * gia - b["vh"][0],) + b["vh"][1:] if b["vh"] else None
    return {**b, "s": -b["s"], "tp": 2 * gia - b["tp"], "vh": vh}


def vao_vung(G, b, het_t):
    """Vào theo vùng người đó: giá lúc C đã ở phía có lợi của mép → vào luôn; không thì chờ râu chạm mép tới het_t."""
    g0 = G.gia_tai(b["C"])
    if b["vao"] is None:
        return None
    if (b["s"] > 0 and g0 <= b["vao"]) or (b["s"] < 0 and g0 >= b["vao"]):
        return b["C"], g0
    for j in range(G.tu(b["C"]), len(G.n)):
        mo, o, h, l, c, _ = G.n[j]
        if mo >= het_t:
            return None
        if (b["s"] > 0 and l <= b["vao"]) or (b["s"] < 0 and h >= b["vao"]):
            return mo, b["vao"]  # giờ mở nến chạm; tp / mốc sai quét từ chính nến này
    return None


def tung_buoi(G, ds, co_vh):
    ra = []
    for b in ds:
        if bool(b["vh"]) != co_vh:
            continue
        g0 = G.gia_tai(b["C"])
        if b["s"] * (b["tp"] - g0) <= 0:  # giá lúc vào đã vượt đích
            BO[f"tung_buoi_{co_vh}"] += 1
            continue
        t, p, kq = chay_lenh(G, b["C"], g0, b["s"], b["tp"], b["vh"])
        bg = guong(b, g0)
        tg, pg, kg = chay_lenh(G, b["C"], g0, bg["s"], bg["tp"], bg["vh"])
        ra.append({"b": b, "vao_t": b["C"], "vao": g0, "ra_t": t, "ra": p, "kq": kq, "lai": lai(b["s"], g0, p),
                   "lai_g": lai(bg["s"], g0, pg)})
    return ra


def tuan_tu(G, ds, kieu):
    """Mỗi lúc 1 lệnh. Chỉ buổi có đủ đích + mốc sai. kieu: 'thi_truong' (vào lúc C) | 'vung' (vào theo vùng người đó,
    hiệu lực tới C buổi kế tiếp)."""
    ra, ranh_t = [], 0
    du = [b for b in ds if b["vh"]]
    for k, b in enumerate(du):
        if b["C"] < ranh_t:
            continue
        if kieu == "thi_truong":
            v = (b["C"], G.gia_tai(b["C"]))
        else:
            het = du[k + 1]["C"] if k + 1 < len(du) else b["C"] + 86400
            v = vao_vung(G, b, het)
            if v is None:
                continue
        if b["s"] * (b["tp"] - v[1]) <= 0:
            BO[f"tuan_tu_{kieu}"] += 1
            continue
        t, p, kq = chay_lenh(G, v[0], v[1], b["s"], b["tp"], b["vh"])
        bg = guong(b, v[1])
        tg, pg, _ = chay_lenh(G, v[0], v[1], bg["s"], bg["tp"], bg["vh"])
        ra.append({"b": b, "vao_t": v[0], "vao": v[1], "ra_t": t, "ra": p, "kq": kq, "lai": lai(b["s"], v[1], p),
                   "lai_g": lai(bg["s"], v[1], pg)})
        ranh_t = t
    return ra


# ───────────────────────── báo cáo ─────────────────────────
def t_test(xs):
    n = len(xs)
    if n < 3:
        return float("nan")
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return 0.5 * math.erfc(m / (sd / math.sqrt(n)) / math.sqrt(2)) if sd > 0 else float("nan")


def sut_giam(xs):
    dinh = cur = sg = 0.0
    for x in xs:
        cur += x
        dinh = max(dinh, cur)
        sg = max(sg, dinh - cur)
    return sg


def tom(L, ten, ra):
    if not ra:
        L.append(f"| {ten} | 0 | — | — | — | — | — | — |")
        return
    n = len(ra)
    tp = sum(r["kq"] == "tp" for r in ra)
    sai = sum(r["kq"] == "sai" for r in ra)
    mo = n - tp - sai
    ln = [r["lai"] for r in ra]
    gio = sorted((r["ra_t"] - r["vao_t"]) / 3600 for r in ra)
    L.append(f"| {ten} | {n} | {tp} / {sai} / {mo} | {100 * sum(x > 0 for x in ln) / n:.0f}% | "
             f"{100 * sum(ln) / n:+.2f}% (p {t_test(ln):.3f}) | **{100 * sum(ln):+.1f}%** | "
             f"{100 * sum(r['lai_g'] for r in ra):+.1f}% | {gio[n // 2]:.0f}h |")


HEAD = ["| Cách | Số lệnh | TP / cắt sai / còn mở | Lệnh lãi | Lãi TB/lệnh (p > 0) | Tổng lãi (cộng %) | Tổng lệnh gương | "
        "Giữ lệnh (trung vị) |", "|---|---|---|---|---|---|---|---|"]


def chi_tiet(L, ra):
    L.append("| Vào (VN) | Hướng | Giá vào | Đích | Mốc sai | Ra (VN) | Kết quả | Giá ra | Lãi |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for r in ra:
        b = r["b"]
        vh = f"{b['vh'][0]:g} ({b['vh'][2]} {b['vh'][1]})" if b["vh"] else "—"
        L.append(f"| {s_vn(r['vao_t'])} | {'TĂNG' if b['s'] > 0 else 'GIẢM'} | {r['vao']:,.0f} | {b['tp']:,.0f} | {vh} | "
                 f"{s_vn(r['ra_t'])} | {r['kq']} | {r['ra']:,.0f} | {100 * r['lai']:+.2f}% |")


def main():
    if "--tai" in sys.argv:
        tai()
        return
    G = Gia(doc_nen())
    ds = doc_buoi()
    sha = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    L = []
    p = L.append
    p("# Lệnh theo view của người đó — giữ tới TP hoặc nến đóng xác nhận sai")
    p("")
    p(f"Tạo lúc {dt.datetime.now():%Y-%m-%d %H:%M} · `python -X utf8 hoc_v5/lenh/lenh.py` · sha256(lenh.py) = `{sha}`.")
    p(f"Giá Binance USDT-M perp BTCUSDT 5m {s_vn(G.t[0])} → {s_vn(G.t[-1] + M5)} VN. {len(ds)} buổi có hướng + đích chính "
      f"({sum(bool(b['vh']) for b in ds)} có mốc sai). Phí khứ hồi {100 * PHI:.1f}%, bỏ qua funding. "
      "'còn mở' = tới cuối dữ liệu chưa TP / chưa sai → tính theo giá cuối. Lệnh gương = đảo chiều, đích / mốc sai đối "
      "xứng qua giá vào (cùng cách cầm lệnh). Tổng lãi = cộng % từng lệnh (không lãi kép).")
    p("")
    A = tuan_tu(G, ds, "thi_truong")
    Bv = tung_buoi(G, ds, True)
    Bk = tung_buoi(G, ds, False)
    Cv = tuan_tu(G, ds, "vung")
    p(f"Bỏ vì giá lúc vào đã vượt đích: {BO}.")
    p("")
    p("## Tổng hợp")
    p("")
    L.extend(HEAD)
    tom(L, "**CHÍNH: mỗi lúc 1 lệnh, vào giá thị trường cuối buổi**", A)
    tom(L, "Mỗi lúc 1 lệnh, vào theo vùng người đó (chờ tới buổi sau)", Cv)
    tom(L, "Từng buổi riêng (chồng lệnh), có mốc sai", Bv)
    tom(L, "Từng buổi riêng, KHÔNG có mốc sai (chỉ thoát khi TP)", Bk)
    p("")
    g_dau = G.gia_tai(ds[0]["C"])
    g_cuoi = G.gia_tai(ds[-1]["C"])
    p(f"Mốc cả kỳ ({s_vn(ds[0]['C'])} → {s_vn(ds[-1]['C'])} VN, giá {g_dau:,.0f} → {g_cuoi:,.0f}): "
      f"giữ TĂNG {100 * lai(1, g_dau, g_cuoi):+.1f}% · giữ GIẢM {100 * lai(-1, g_dau, g_cuoi):+.1f}%.")
    p("")
    tong = sum(r["lai"] for r in A)
    pv = t_test([r["lai"] for r in A])
    hold = max(lai(1, g_dau, g_cuoi), lai(-1, g_dau, g_cuoi))
    if tong > 0 and pv < 0.05 and tong > hold:
        kl = "**THẮNG**: có lãi, lãi TB/lệnh dương có ý nghĩa (p < 0,05) và hơn cả giữ TĂNG lẫn giữ GIẢM cả kỳ."
    elif tong > 0:
        kl = "**Có lãi nhưng chưa chứng minh được** (thiếu ý nghĩa thống kê hoặc thua giữ một chiều cả kỳ)."
    else:
        kl = "**Lỗ.**"
    p(f"## Kết luận (luật chốt trước — bản CHÍNH)")
    p("")
    p(f"Tổng {100 * tong:+.1f}% qua {len(A)} lệnh, lãi TB/lệnh p = {pv:.3f} → {kl}")
    p("")
    p("## Chi tiết bản CHÍNH")
    p("")
    chi_tiet(L, A)
    p("")
    p("## Chi tiết: vào theo vùng người đó")
    p("")
    chi_tiet(L, Cv)
    (RA / "KET_QUA.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
