"""Ảnh kế hoạch H4 BTC + ETH cho plan live T = 24/11 15:00 (bot trả lời 17:55).
Nến ≤ T_CAT từ cache Binance perp (đúng dữ liệu bot đã dùng); vùng / mốc / đường đi lấy từ bot_v5/doi_chieu/2026-11-24_<MÃ>.md.
Chạy: python -X utf8 bot_v5/_so_tay_T/20261124_1500/ve_ke_hoach.py → bot_v5/doi_chieu/2026-11-24_<MÃ>.png"""
import csv
import datetime as dt
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(GOC / "cong_cu"))
from chi_bao import ema  # noqa: E402

T_CAT = dt.datetime(2026, 11, 24, 15, 0)  # giờ VN, nến H4 cuối đã đóng
TIN = (dt.datetime(2026, 11, 25, 20, 30), "PCE + GDP 20:30")
VN = dt.timedelta(hours=7)
SO_NEN, SO_O_TUONG_LAI = 48, 16
F = lambda n, dam=False: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if dam else "C:/Windows/Fonts/arial.ttf", n)
NEN, CHU, CHU_NHAT, LUOI = (255, 255, 255), (30, 41, 59), (100, 116, 139), (232, 236, 241)
MAU = {"short": (229, 57, 53), "luot": (245, 124, 0), "dich": (0, 137, 123), "tranh": (120, 130, 145),
       "xanh": (38, 166, 154), "do": (239, 83, 80), "e34": (230, 180, 60),
       "e89": (55, 110, 150), "e200": (123, 63, 196), "duong": (25, 42, 70)}

KE_HOACH = {
    "BTC": dict(
        tieu_de="BTCUSDT perp · H4 · plan bot v5 — H4 GIẢM · D1 GIẢM · W1 GIẢM",
        phu="T = 24/11 15:00 VN (bot trả lời 17:55) · giá đóng 60,399 · hành động: CHỜ hồi lên vùng short — "
            "không short đuổi quanh 60k, không long · F&G 11 · USDT.D đang bật lên",
        vung=[(64900, 65400, "short", "SHORT chính 64,900–65,400"),
              (61900, 62400, "luot", "SHORT lướt 61,900–62,400 (chặng 1)"),
              (62400, 64900, "tranh", "KHÔNG VÀO GIỮA 62,400–64,900"),
              (59400, 60400, "tranh", "TRÁNH short đuổi 59,400–60,400"),
              (58300, 58800, "dich", "Đích H4 58,300–58,800 (26/11)"),
              (57000, 57800, "dich", "Đích D1 57,000–57,800 (~28/11)"),
              (55100, 56600, "dich", "Đích W1 55,100–56,600 (~08/12)")],
        moc=[(64573, "Mốc sai H4: nến H4 ĐÓNG > 64,573", True),
             (62484, "D1: nến D1 ĐÓNG > 62,484", False),
             (65679, "W1: nến W1 ĐÓNG > 65,679", False)],
        duong=[("2026-11-25 07:00", 62150, "Chặng 1: hồi 61,9–62,4k"),
               ("2026-11-26 03:00", 58550, "Chặng 2: đích H4 ~58,5k"),
               ("2026-11-27 03:00", 57400, "→ đích D1")],
        hom_nay=["Không short đuổi 59,4–60,4k, không long bắt đáy", "Hồi 61,9–62,4k → lướt SHORT khi H1 bị từ chối",
                 "Né 25/11 19:30 → 26/11 04:30 (PCE + GDP)"],
        ngay_mai=["Chốt bớt short ở 58,3–58,8k (non trên 58,746)", "Phần còn lại chờ 57,0–57,8k rồi 55,1–56,6k",
                  "Short chủ lực chỉ ở 64,9–65,4k (chờ nến H1)"],
        doi=["H4 ĐÓNG > 62,607 → bỏ lệnh lướt short", "H4 ĐÓNG > 64,573 → hết view giảm H4",
             "D1 > 62,484 · W1 > 65,679 → hết view D1 / W1"]),
    "ETH": dict(
        tieu_de="ETHUSDT perp · H4 · plan bot v5 — H4 GIẢM · D1 GIẢM · W1 GIẢM",
        phu="T = 24/11 15:00 VN (bot trả lời 17:55) · giá đóng 1,697.1 · đi theo BTC · hành động: CHỜ hồi lên vùng short — "
            "không short đuổi ở hỗ trợ, không long altcoin",
        vung=[(1835, 1860, "short", "SHORT chính 1,835–1,860"),
              (1723, 1740, "luot", "SHORT lướt 1,723–1,740 (chặng 1)"),
              (1740, 1835, "tranh", "KHÔNG VÀO GIỮA 1,740–1,835"),
              (1667, 1700, "tranh", "TRÁNH short đuổi 1,667–1,700"),
              (1645, 1660, "dich", "Đích H4 1,645–1,660 (26/11)"),
              (1600, 1630, "dich", "Đích D1 1,600–1,630 (~28/11)"),
              (1530, 1575, "dich", "Đích W1 1,530–1,575 (~08/12)")],
        moc=[(1845.0, "Mốc sai H4: nến H4 ĐÓNG > 1,845", True),
             (1744.5, "D1: nến D1 ĐÓNG > 1,744.5", False),
             (1866.2, "W1: nến W1 ĐÓNG > 1,866.2", False)],
        duong=[("2026-11-25 07:00", 1732, "Chặng 1: hồi 1,723–1,740"),
               ("2026-11-26 03:00", 1652, "Chặng 2: đích H4 ~1,652"),
               ("2026-11-27 03:00", 1615, "→ đích D1")],
        hom_nay=["Không short đuổi 1,667–1,700, không long ETH", "Hồi 1,723–1,740 → lướt SHORT khi H1 bị từ chối",
                 "Né 25/11 19:30 → 26/11 04:30 (PCE + GDP)"],
        ngay_mai=["Chốt bớt short ở 1,645–1,660 (non trên 1,647.5)", "Phần còn lại chờ 1,600–1,630 rồi 1,530–1,575",
                  "Short chủ lực chỉ ở 1,835–1,860 (chờ nến H1)"],
        doi=["H4 ĐÓNG > 1,756 → bỏ lệnh lướt short", "H4 ĐÓNG > 1,845 → hết view giảm H4",
             "D1 > 1,744.5 · W1 > 1,866.2 → hết view D1 / W1"]),
}


def lay_nen(ma):
    with open(GOC / f"bot_v5/cache/binance_fapi_{ma}USDT_4H.csv", encoding="utf-8") as f:
        ds = [dict(mo=dt.datetime.strptime(r["mo_utc"], "%Y-%m-%d %H:%M") + VN,
                   dong=dt.datetime.strptime(r["dong_utc"], "%Y-%m-%d %H:%M") + VN,
                   o=float(r["open"]), h=float(r["high"]), l=float(r["low"]), c=float(r["close"]), v=float(r["vol"]))
              for r in csv.DictReader(f)]
    ds = [n for n in ds if n["dong"] <= T_CAT][-2500:]  # cửa sổ cố định như ngu_canh.py
    assert ds[-1]["dong"] == T_CAT, ds[-1]["dong"]
    for ten, cot, k in (("e34", "c", 34), ("e34h", "h", 34), ("e34l", "l", 34), ("e89", "c", 89), ("e200", "c", 200)):
        for n, g in zip(ds, ema([n[cot] for n in ds], k)):
            n[ten] = g
    return ds[-SO_NEN:]


def so(g):
    return f"{g:,.0f}" if g >= 10000 else f"{g:,.1f}"


def net_dut(d, a, b, mau, rong=3, net=7, ho=12):
    (xa, ya), (xb, yb) = a, b
    dai = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    for k in range(0, int(dai), ho):
        p, q = k / dai, min(k + net, dai) / dai
        d.line((xa + (xb - xa) * p, ya + (yb - ya) * p, xa + (xb - xa) * q, ya + (yb - ya) * q), fill=mau, width=rong)


def ve(ma, kh):
    nen = lay_nen(ma)
    W, H = 1720, 1080
    im = Image.new("RGBA", (W, H), NEN + (255,))
    d = ImageDraw.Draw(im)
    trai, x_t, x_f, tren, duoi = 80, 900, 1300, 118, 760
    vt, vd = 790, 900
    w = (x_t - trai) / len(nen)
    wf = (x_f - x_t) / SO_O_TUONG_LAI

    gia = [n["h"] for n in nen] + [n["l"] for n in nen] + [g for v in kh["vung"] for g in v[:2]] + \
          [m[0] for m in kh["moc"]] + [p[1] for p in kh["duong"]]
    thap, cao = min(gia), max(gia)
    dem = (cao - thap) * 0.03
    thap, cao = thap - dem, cao + dem
    y = lambda g: duoi - (g - thap) / (cao - thap) * (duoi - tren)
    x_luc = lambda t: x_t + (t - T_CAT).total_seconds() / 14400 * wf

    # lưới giá + nền vùng tương lai
    d.rectangle((x_t, tren - 30, x_f, duoi), fill=(244, 247, 252))
    buoc_g = 10 ** len(str(int((cao - thap) / 8))) / 10
    buoc_g = next(b for b in (buoc_g, buoc_g * 2, buoc_g * 2.5, buoc_g * 5, buoc_g * 10) if (cao - thap) / b <= 12)
    g = (thap // buoc_g + 1) * buoc_g
    while g < cao:
        d.line((trai, y(g), x_f, y(g)), fill=LUOI)
        if abs(y(g) - y(nen[-1]["c"])) > 16:
            d.text((8, y(g) - 8), so(g), font=F(14), fill=CHU_NHAT)
        g += buoc_g

    # vùng (tô mờ), vùng tránh gạch chéo
    phu = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dp = ImageDraw.Draw(phu)
    for lo, hi, loai, _ in kh["vung"]:
        x0 = trai if loai in ("short", "luot", "tranh") else x_t
        if loai == "tranh":
            for k in range(int(x0) - int(y(lo) - y(hi)), x_f, 12):
                dp.line((k, y(lo), k + (y(lo) - y(hi)), y(hi)), fill=MAU["tranh"] + (60,), width=1)
            dp.rectangle((x0, y(hi), x_f, y(lo)), outline=MAU["tranh"] + (110,))
        else:
            dp.rectangle((x0, y(hi), x_f, y(lo)), fill=MAU[loai] + (48 if loai != "dich" else 60,))
    mat_na = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mat_na).rectangle((trai, tren - 30, x_f, duoi), fill=255)
    im.paste(phu, (0, 0), Image.composite(phu, Image.new("RGBA", (W, H)), mat_na))
    d = ImageDraw.Draw(im)

    # dải EMA34 H/L + EMA
    da_giac = [(trai + w * (i + 0.5), y(n["e34h"])) for i, n in enumerate(nen)] + \
              [(trai + w * (i + 0.5), y(n["e34l"])) for i, n in reversed(list(enumerate(nen)))]
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lop).polygon(da_giac, fill=(150, 160, 175, 55))
    cat = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cat.paste(lop, (0, 0), mat_na)
    im = Image.alpha_composite(im, cat)
    d = ImageDraw.Draw(im)
    for ten in ("e34", "e89", "e200"):
        diem = [(trai + w * (i + 0.5), y(n[ten])) for i, n in enumerate(nen) if thap < n[ten] < cao]
        if len(diem) > 1:
            d.line(diem, fill=MAU[ten], width=2)

    # nến + volume
    vmax = max(n["v"] for n in nen)
    for i, n in enumerate(nen):
        x = trai + w * (i + 0.5)
        mau = MAU["xanh"] if n["c"] >= n["o"] else MAU["do"]
        d.line((x, y(n["h"]), x, y(n["l"])), fill=mau, width=1)
        d.rectangle((x - w * 0.36, min(y(n["o"]), y(n["c"])), x + w * 0.36, max(y(n["o"]), y(n["c"])) + 1), fill=mau)
        d.rectangle((x - w * 0.36, vd - (vd - vt) * n["v"] / vmax, x + w * 0.36, vd),
                    fill=tuple(int(c + (255 - c) * 0.35) for c in mau))
        if n["mo"].hour == 7:
            d.text((x - 16, vd + 6), n["mo"].strftime("%d/%m"), font=F(13), fill=CHU_NHAT)
    d.text((trai, vt - 20), "Volume H4", font=F(13), fill=CHU_NHAT)

    # vạch T + ranh giới ngày + giờ tin trong vùng tương lai
    for yy in range(tren - 30, duoi, 10):
        d.line((x_t, yy, x_t, yy + 5), fill=(90, 100, 120), width=1)
    d.text((x_t + 6, tren - 28), f"T = {T_CAT:%d/%m %H:%M} VN · bên phải: dự kiến (trục giãn ×2)", font=F(13, True),
           fill=CHU)
    for ngay in (dt.datetime(2026, 11, 25), dt.datetime(2026, 11, 26), dt.datetime(2026, 11, 27)):
        xn = x_luc(ngay)
        if xn < x_f:
            for yy in range(tren - 8, duoi, 8):
                d.line((xn, yy, xn, yy + 4), fill=(170, 180, 195))
            d.text((xn + 5, tren - 8), ngay.strftime("%d/%m"), font=F(13, True), fill=CHU_NHAT)
        xd = x_luc(ngay + dt.timedelta(hours=7))
        if xd < x_f:
            d.text((xd - 22, duoi + 4), "D1 đóng", font=F(12), fill=CHU_NHAT)
    xt = x_luc(TIN[0])
    for yy in range(tren + 12, duoi, 6):
        d.line((xt, yy, xt, yy + 3), fill=(183, 28, 28), width=2)
    tw = d.textlength(TIN[1], font=F(12, True))
    d.rectangle((xt - tw / 2 - 3, duoi - 20, xt + tw / 2 + 3, duoi - 4), fill=(255, 235, 238))
    d.text((xt - tw / 2, duoi - 19), TIN[1], font=F(12, True), fill=(183, 28, 28))

    # mốc sai
    for g, nhan, lien in kh["moc"]:
        if lien:
            d.line((trai, y(g), x_f, y(g)), fill=MAU["short"], width=2)
        else:
            for x in range(trai, x_f, 12):
                d.line((x, y(g), x + 6, y(g)), fill=(183, 28, 28), width=2)

    # đường đi dự kiến
    c = nen[-1]["c"]
    diem = [(trai + w * (len(nen) - 0.5), y(c))] + [(x_luc(dt.datetime.strptime(t, "%Y-%m-%d %H:%M")), y(g))
                                                     for t, g, _ in kh["duong"]]
    for a, b in zip(diem, diem[1:]):
        net_dut(d, a, b, MAU["duong"])
    (xa, ya), (xb, yb) = diem[-2], diem[-1]
    dai = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    ux, uy = (xb - xa) / dai, (yb - ya) / dai
    d.polygon([(xb, yb), (xb - 18 * ux - 8 * uy, yb - 18 * uy + 8 * ux), (xb - 18 * ux + 8 * uy, yb - 18 * uy - 8 * ux)],
              fill=MAU["duong"])
    for (x, yy), (_, g, nhan) in zip(diem[1:-1], kh["duong"][:-1]):
        d.ellipse((x - 4, yy - 4, x + 4, yy + 4), fill=MAU["duong"])
        tw = d.textlength(nhan, font=F(13, True))
        xx, y2 = (x - tw / 2, yy - 24) if nhan.startswith("Chặng 1") else (x + 8, yy + 6)
        d.rectangle((xx - 3, y2 - 1, xx + tw + 3, y2 + 16), fill=(244, 247, 252))
        d.text((xx, y2), nhan, font=F(13, True), fill=MAU["duong"])
    d.ellipse((diem[0][0] - 6, diem[0][1] - 6, diem[0][0] + 6, diem[0][1] + 6), fill=(255, 193, 7), outline=CHU)
    s = so(c)
    d.rectangle((2, y(c) - 11, 74, y(c) + 11), fill=CHU)
    d.text((38 - d.textlength(s, font=F(14, True)) / 2, y(c) - 9), s, font=F(14, True), fill=NEN)

    # nhãn vùng / mốc bên phải, tránh chồng nhau
    nhan_ds = [(y((lo + hi) / 2), MAU[loai] if loai != "tranh" else CHU_NHAT, nhan) for lo, hi, loai, nhan in kh["vung"]]
    nhan_ds += [(y(g), (183, 28, 28), nhan) for g, nhan, _ in kh["moc"]]
    nhan_ds.sort()
    y_cuoi = -99
    for yy, mau, nhan in nhan_ds:
        yy = max(yy - 8, y_cuoi + 18)
        d.text((x_f + 10, yy), nhan, font=F(14, True), fill=mau)
        y_cuoi = yy

    # chú giải
    gx, gy = x_f + 10, vt
    for mau, nhan in ((MAU["e34"], "EMA34 (+ dải H/L xám)"), (MAU["e89"], "EMA89"), (MAU["e200"], "EMA200"),
                      ((183, 28, 28), "Mốc sai (nến ĐÓNG qua)"), (MAU["duong"], "Đường đi dự kiến")):
        d.line((gx, gy + 8, gx + 22, gy + 8), fill=mau, width=3)
        d.text((gx + 30, gy), nhan, font=F(13), fill=CHU)
        gy += 20

    # tiêu đề + 3 khối kế hoạch
    d.text((trai, 18), kh["tieu_de"], font=F(25, True), fill=CHU)
    d.text((trai, 54), kh["phu"], font=F(14), fill=CHU_NHAT)
    cot = [("TỚI TRƯỚC TIN 25/11 20:30", kh["hom_nay"], (245, 124, 0)), ("SAU TIN 25/11 → 28/11", kh["ngay_mai"], MAU["dich"]),
           ("ĐỔI KẾ HOẠCH KHI (nến ĐÓNG)", kh["doi"], (183, 28, 28))]
    rong = (W - 2 * trai + 40) / 3
    for k, (td, dong, mau) in enumerate(cot):
        x0 = trai - 20 + k * rong
        d.rounded_rectangle((x0, 935, x0 + rong - 14, 1052), radius=8, outline=mau, width=2, fill=(250, 251, 253))
        d.text((x0 + 12, 943), td, font=F(16, True), fill=mau)
        for j, s in enumerate(dong):
            d.text((x0 + 12, 970 + j * 25), "• " + s, font=F(14), fill=CHU)
    chan = (f"Nến Binance USDT-M perp đã đóng ≤ {T_CAT:%d/%m %H:%M} VN · bot v5 · "
            "đường đi là kịch bản chính, không phải lời khuyên đầu tư")
    d.text((W - 20 - d.textlength(chan, font=F(12)), 1060), chan, font=F(12), fill=CHU_NHAT)

    ra = GOC / f"bot_v5/doi_chieu/2026-11-24_{ma}.png"
    im.convert("RGB").save(ra)
    print(ra, "· đóng", so(c), "· EMA34/89/200 =", so(nen[-1]["e34"]), so(nen[-1]["e89"]), so(nen[-1]["e200"]),
          "· dải EMA34", so(nen[-1]["e34l"]), "–", so(nen[-1]["e34h"]))


if __name__ == "__main__":
    for ma in sys.argv[1:] or KE_HOACH:
        ve(ma, KE_HOACH[ma])
