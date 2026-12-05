#!/usr/bin/env python3
"""Vẽ chart nến (mặc định H4) + vùng / mốc của nhận định → PNG, để user nhìn plan trên ảnh.

Chỉ dùng nến ĐÃ ĐÓNG ≤ T (nen.lay_chuoi, offline: đọc cache mà ngu_canh.py vừa tải) — vẽ không thêm dữ liệu sau T.
Dải EMA34 (high/close/low) + EMA89 + EMA200 tính trên cả cửa sổ rồi mới cắt N nến cuối, giống ngu_canh.py.
Ảnh chụp bằng Chrome của chup_ngoai.py (cổng 9333, cong_cu/chup_web.mjs) từ một file HTML/SVG tạm.

Cách dùng: python -X utf8 bot_v5/ve_chart.py <MÃ> <KHUNG> "<T giờ VN>" <spec.json> <ra.png> [--so-nen 90]
spec.json:
  {"tieu_de": "...", "ghi_chu": ["dòng chữ góc trái", ...],
   "vung":  [{"tu": 60600, "den": 60950, "mau": "#d33", "nhan": "SHORT phần 1"}],
   "duong": [{"gia": 62207, "mau": "#000", "nhan": "H4 sai nếu ĐÓNG trên", "net": "dut"}],
   "heatmap": [{"gia": 62521, "gt": "52.9M", "phia": "short"}],     (thanh ngang ở mép phải, dài theo giá trị)
   "duong_di": [60900, 58500, 57100]}                               (nét đứt từ nến cuối sang vùng tương lai)
"""
import argparse, html, json, shutil, subprocess, sys, tempfile
from pathlib import Path

DAY = Path(__file__).resolve().parent
GOC = DAY.parent
sys.path.insert(0, str(DAY))
sys.path.insert(0, str(GOC / "cong_cu"))
import nen as NG  # noqa: E402
import ngu_canh as NC  # noqa: E402
from chi_bao import ema  # noqa: E402

RONG, CAO = 1600, 1000
TRAI, PHAI, TREN, DUOI = 20, 330, 70, 50     # lề; bên phải chừa chỗ cho đường đi + nhãn + heatmap
PHAN_TUONG_LAI = 0.26                        # tỉ lệ bề ngang dành cho đường đi dự kiến


def so_tien(x):
    return float(str(x).rstrip("MmKkBb")) * {"k": 1e3, "m": 1e6, "b": 1e9}.get(str(x)[-1:].lower(), 1.0)


def dinh_dang(g):
    return f"{g:,.0f}" if g >= 1000 else f"{g:,.1f}"


def ve(ma, khung, t_str, spec, so_nen):
    t = NC.doc_t(t_str)
    nguon, ds = NG.lay_chuoi(ma, khung, t, offline=True)
    if len(ds) < 210:
        raise SystemExit(f"■ thiếu nến ({len(ds)}) — chạy ngu_canh.py {ma} {khung} \"{t_str}\" trước để có cache")
    e34h, e34c, e34l = ema([n.h for n in ds], 34), ema([n.c for n in ds], 34), ema([n.l for n in ds], 34)
    e89, e200 = ema([n.c for n in ds], 89), ema([n.c for n in ds], 200)
    k = len(ds) - so_nen
    ds, e34h, e34c, e34l, e89, e200 = (x[k:] for x in (ds, e34h, e34c, e34l, e89, e200))

    gia_spec = [v for z in spec.get("vung", []) for v in (z["tu"], z["den"])] + \
               [d["gia"] for d in spec.get("duong", [])] + [h["gia"] for h in spec.get("heatmap", [])] + \
               list(spec.get("duong_di", []))
    lo = min([n.l for n in ds] + gia_spec)
    hi = max([n.h for n in ds] + gia_spec)
    lo, hi = lo - (hi - lo) * 0.03, hi + (hi - lo) * 0.03
    w_ve = RONG - TRAI - PHAI
    w_nen = w_ve * (1 - PHAN_TUONG_LAI)
    buoc = w_nen / len(ds)
    x = lambda i: TRAI + buoc * (i + 0.5)
    y = lambda g: TREN + (hi - g) / (hi - lo) * (CAO - TREN - DUOI)
    x_cuoi_ve = TRAI + w_ve
    S, NHAN = [], []   # NHAN: (y, màu, chữ, đậm) — dàn lại cho khỏi đè nhau rồi mới vẽ

    # lưới giá
    nac = (hi - lo) / 12
    bac = 10 ** len(str(int(nac))) / 10
    nac = max(bac, round(nac / bac) * bac) if bac >= 1 else nac
    g = (lo // nac + 1) * nac
    while g < hi:
        S.append(f'<line x1="{TRAI}" x2="{x_cuoi_ve}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="#eee"/>'
                 f'<text x="{x_cuoi_ve + 4}" y="{y(g) + 4:.1f}" font-size="11" fill="#999">{dinh_dang(g)}</text>')
        g += nac
    # vùng
    for z in spec.get("vung", []):
        y1, y2 = y(max(z["tu"], z["den"])), y(min(z["tu"], z["den"]))
        S.append(f'<rect x="{TRAI}" y="{y1:.1f}" width="{w_ve}" height="{max(y2 - y1, 2):.1f}" fill="{z["mau"]}" '
                 f'fill-opacity="0.16" stroke="{z["mau"]}" stroke-opacity="0.5"/>')
        NHAN.append(((y1 + y2) / 2 + 4, z["mau"], f'{z["nhan"]} {dinh_dang(min(z["tu"], z["den"]))}–'
                     f'{dinh_dang(max(z["tu"], z["den"]))}', 600))
    # EMA
    for xs, mau, rong in ((e34h, "#e8a33d", 1), (e34l, "#e8a33d", 1), (e34c, "#e8a33d", 1.6), (e89, "#2f6fdb", 1.8),
                          (e200, "#8e44ad", 1.8)):
        diem = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(xs) if v is not None and lo <= v <= hi)
        S.append(f'<polyline points="{diem}" fill="none" stroke="{mau}" stroke-width="{rong}"/>')
    # nến
    for i, n in enumerate(ds):
        mau = "#26a69a" if n.c >= n.o else "#ef5350"
        S.append(f'<line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{y(n.h):.1f}" y2="{y(n.l):.1f}" stroke="{mau}"/>'
                 f'<rect x="{x(i) - buoc * 0.35:.1f}" y="{y(max(n.o, n.c)):.1f}" width="{buoc * 0.7:.1f}" '
                 f'height="{max(abs(y(n.o) - y(n.c)), 1):.1f}" fill="{mau}"/>')
    # trục thời gian: mỗi ngày 07:00 VN một nhãn
    for i, n in enumerate(ds):
        s = NC.vn(n.mo)
        if s.endswith("07:00") and khung in ("4H", "1H"):
            S.append(f'<line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{TREN}" y2="{CAO - DUOI}" stroke="#f3f3f3"/>'
                     f'<text x="{x(i):.1f}" y="{CAO - DUOI + 16}" font-size="11" fill="#888" text-anchor="middle">'
                     f'{s[8:10]}/{s[5:7]}</text>')
    # đường mốc
    for d in spec.get("duong", []):
        net = ' stroke-dasharray="7,5"' if d.get("net") == "dut" else ""
        S.append(f'<line x1="{TRAI}" x2="{x_cuoi_ve}" y1="{y(d["gia"]):.1f}" y2="{y(d["gia"]):.1f}" '
                 f'stroke="{d["mau"]}" stroke-width="1.6"{net}/>')
        NHAN.append((y(d["gia"]) - 4, d["mau"], f'{d["nhan"]} {dinh_dang(d["gia"])}', 400))
    # đường đi dự kiến
    dd = spec.get("duong_di", [])
    if dd:
        xs = [x(len(ds) - 1)] + [x(len(ds) - 1) + (w_ve - w_nen) * (j + 1) / len(dd) * 0.9 for j in range(len(dd))]
        ys = [y(ds[-1].c)] + [y(v) for v in dd]
        S.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in zip(xs, ys))}" fill="none" '
                 f'stroke="#222" stroke-width="2.2" stroke-dasharray="9,6" marker-end="url(#mui)"/>')
    # heatmap thanh lý ở mép phải
    hm = spec.get("heatmap", [])
    if hm:
        lon = max(so_tien(h["gt"]) for h in hm)
        x0 = x_cuoi_ve + 70
        S.append(f'<text x="{x0}" y="{TREN - 8}" font-size="12" fill="#555">Thanh lý Coinglass (đỏ = short, xanh = long)</text>')
        for h in hm:
            dai = 150 * so_tien(h["gt"]) / lon
            mau = "#e53935" if h["phia"] == "short" else "#2e7d32"
            S.append(f'<rect x="{x0}" y="{y(h["gia"]) - 4:.1f}" width="{dai:.1f}" height="8" fill="{mau}" fill-opacity="0.75"/>'
                     f'<text x="{x0 + dai + 4}" y="{y(h["gia"]) + 4:.1f}" font-size="11" fill="{mau}">'
                     f'{dinh_dang(h["gia"])} · {html.escape(h["gt"])}</text>')
    NHAN.sort()
    for j in range(1, len(NHAN)):
        if NHAN[j][0] < NHAN[j - 1][0] + 15:
            NHAN[j] = (NHAN[j - 1][0] + 15, *NHAN[j][1:])
    S += [f'<text x="{TRAI + w_nen + 8}" y="{yy:.1f}" font-size="12" font-weight="{dam}" fill="{mau}" '
          f'paint-order="stroke" stroke="#fff" stroke-width="3">{html.escape(c)}</text>' for yy, mau, c, dam in NHAN]
    # giá đóng cuối
    gc = ds[-1].c
    S.append(f'<line x1="{TRAI}" x2="{x_cuoi_ve}" y1="{y(gc):.1f}" y2="{y(gc):.1f}" stroke="#555" stroke-dasharray="2,3"/>'
             f'<rect x="{x_cuoi_ve + 2}" y="{y(gc) - 9:.1f}" width="62" height="18" fill="#333"/>'
             f'<text x="{x_cuoi_ve + 6}" y="{y(gc) + 4:.1f}" font-size="11" fill="#fff">{dinh_dang(gc)}</text>')
    ghi = [f"{ma} {khung} · {nguon} · nến cuối đã đóng {NC.vn(ds[-1].dong)} VN · đóng {dinh_dang(gc)}",
           "Cam: dải EMA34 (high/close/low) · Xanh dương: EMA89 · Tím: EMA200"] + spec.get("ghi_chu", [])
    chu = "".join(f'<text x="{TRAI}" y="{22 + 17 * j}" font-size="{15 if j == 0 else 12}" '
                  f'font-weight="{700 if j == 0 else 400}" fill="#222">{html.escape(s)}</text>'
                  for j, s in enumerate([spec.get("tieu_de", "")] + ghi) if s)
    tren = TREN + 17 * max(0, len(ghi) - 2)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{RONG}" height="{CAO + tren - TREN}" '
           f'font-family="Segoe UI, Arial"><defs><marker id="mui" markerWidth="10" markerHeight="10" refX="8" refY="5" '
           f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker></defs>'
           f'<rect width="100%" height="100%" fill="#fff"/>{chu}<g transform="translate(0,{tren - TREN})">'
           f'{"".join(S)}</g></svg>')
    return svg, CAO + tren - TREN


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma"); ap.add_argument("khung"); ap.add_argument("t"); ap.add_argument("spec"); ap.add_argument("ra")
    ap.add_argument("--so-nen", type=int, default=90)
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    svg, cao = ve(a.ma.upper(), a.khung, a.t, spec, a.so_nen)
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "chart.html"
        f.write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;overflow:hidden}}svg{{display:block}}</style>'
                     f'<body>{svg}</body>', encoding="utf-8")
        png = Path(tmp) / "chart.png"
        r = subprocess.run(["node", str(GOC / "cong_cu" / "chup_web.mjs"), f.as_uri(), str(png), str(RONG), str(cao),
                            "800"], capture_output=True, text=True, encoding="utf-8")
        if r.returncode or not png.exists():
            raise SystemExit(f"■ chụp lỗi (Chrome cổng 9333 — chạy chup_ngoai.py để mở): {(r.stderr or r.stdout)[-300:]}")
        Path(a.ra).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(png, a.ra)
    print("■", a.ra)


if __name__ == "__main__":
    main()
