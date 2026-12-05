"""Ảnh kế hoạch H4 BTC + ETH cho 19/11 (hôm nay) và 20/11 (ngày mai).
Nến thật Binance perp đã đóng ≤ T_CAT; vùng / mốc / đường đi lấy từ bot_v5/doi_chieu/2026-11-19_<MÃ>.md.
Chạy: python -X utf8 bot_v5/_so_tay_T/20261119_1100/ve_ke_hoach.py → bot_v5/doi_chieu/2026-11-19_<MÃ>.png"""
import csv
import datetime as dt
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(GOC / "cong_cu"))
from chi_bao import ema  # noqa: E402

T_CAT = dt.datetime(2026, 11, 19, 11, 0)  # giờ VN, nến H4 cuối đã đóng
VN = dt.timedelta(hours=7)
SO_NEN, SO_O_TUONG_LAI = 48, 11
F = lambda n, dam=False: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if dam else "C:/Windows/Fonts/arial.ttf", n)
NEN, CHU, CHU_NHAT, LUOI = (255, 255, 255), (30, 41, 59), (100, 116, 139), (232, 236, 241)
MAU = {"short": (229, 57, 53), "luot": (245, 124, 0), "dich": (0, 137, 123), "tranh": (120, 130, 145),
       "thanh_ly": (126, 87, 194), "xanh": (38, 166, 154), "do": (239, 83, 80), "e34": (230, 180, 60),
       "e89": (55, 110, 150), "e200": (123, 63, 196), "duong": (25, 42, 70)}

KE_HOACH = {
    "BTC": dict(
        tieu_de="BTCUSDT perp · H4 · plan bot v5 — H4 GIẢM · D1 GIẢM · W1 GIẢM",
        phu="Plan tại T = 19/11 07:00 (nến 11:00 đóng 63,182: không chạm mốc nào → giữ nguyên) · heatmap Coinglass chụp 10:43 · "
            "hành động: CHỜ quét lên rồi lướt short, không short đuổi, không long",
        vung=[(72100, 73000, "short", "SHORT chủ lực 72,100–73,000"),
              (64000, 64600, "luot", "SHORT lướt 64,000–64,600"),
              (63700, 64300, "thanh_ly", "Cụm thanh lý short 63,7–64,3k (chặng 1 quét)"),
              (61300, 63300, "tranh", "TRÁNH short đuổi 61,300–63,300"),
              (61300, 62000, "dich", "Đích H4 61,300–62,000"),
              (59600, 60600, "dich", "Đích D1 59,600–60,600"),
              (57700, 59800, "dich", "Đích W1 57,700–59,800")],
        moc=[(65430, "Mốc sai H4: nến H4 ĐÓNG > 65,430", True),
             (66100, "D1: nến D1 ĐÓNG > 66,100", False),
             (69910, "W1: nến W1 ĐÓNG > 69,910 (EMA200 tuần)", False)],
        duong=[("2026-11-19 19:00", 63900, ""), ("2026-11-19 23:00", 64350, "Chặng 1: quét lên ~64,3k"),
               ("2026-11-20 07:00", 62900, ""), ("2026-11-20 15:00", 61650, "Chặng 2: đích H4 ~61,6k"),
               ("2026-11-21 07:00", 60700, "→ đích D1")],
        hom_nay=["Không short đuổi 61,3–63,3k, không long", "Chờ giá quét lên cụm short 63,7–64,3k",
                 "Lướt SHORT 64,0–64,6k khi H1 bị từ chối (vốn nhỏ)"],
        ngay_mai=["Chốt lướt short ở 61,3–62,0k, không gồng", "Về 61,3–62,0k: hỗ trợ + cụm long → không short tiếp",
                  "Chủ lực chỉ short ở 72,1–73,0k · trống tin tới 25/11"],
        doi=["H4 ĐÓNG > 65,430 → bỏ lướt short", "D1 ĐÓNG > 66,100 → hết view giảm D1",
             "W1 ĐÓNG > 69,910 → hết view giảm tuần"]),
    "ETH": dict(
        tieu_de="ETHUSDT perp · H4 · plan bot v5 — H4 GIẢM · D1 GIẢM · W1 GIẢM",
        phu="Plan tại T = 19/11 11:00 · đi theo BTC (BTC GIẢM cả 3 khung) · "
            "hành động: CHỜ hồi lên MA34 H4 rồi lướt short, không short đuổi, không long",
        vung=[(2080, 2110, "short", "SHORT chủ lực 2,080–2,110"),
              (1813, 1836, "luot", "SHORT lướt 1,813–1,836 (chặng 1)"),
              (1731, 1790, "tranh", "TRÁNH short đuổi 1,731–1,790 (hỗ trợ tuần)"),
              (1731, 1745, "dich", "Đích H4 1,731–1,745"),
              (1685, 1712, "dich", "Đích D1 1,685–1,712")],
        moc=[(1836, "Mốc sai H4: nến H4 ĐÓNG > 1,836", True),
             (1867, "D1: nến D1 ĐÓNG > 1,867", False),
             (2031, "W1: nến W1 ĐÓNG > 2,031", False)],
        ngoai_khung="Đích W1 1,500–1,520 (ngoài khung ảnh)",
        duong=[("2026-11-19 19:00", 1815, ""), ("2026-11-19 23:00", 1828, "Chặng 1: hồi ~1,83k"),
               ("2026-11-20 07:00", 1778, ""), ("2026-11-20 15:00", 1738, "Chặng 2: đích H4 ~1,74k"),
               ("2026-11-21 07:00", 1708, "→ đích D1")],
        hom_nay=["Không short đuổi 1,73–1,79k, không long", "Chờ hồi lên 1,813–1,836 (MA34 H4 + đỉnh 1,835)",
                 "Lướt SHORT ở đó khi H1 bị từ chối, BTC cũng bị từ chối"],
        ngay_mai=["Chốt lướt short ở 1,731–1,745, không gồng", "Thủng 1,731 bằng nến đóng → nấc sau 1,685–1,712",
                  "Chủ lực chỉ short ở 2,080–2,110 · trống tin tới 25/11"],
        doi=["H4 ĐÓNG > 1,836 → bỏ lướt short", "D1 ĐÓNG > 1,867 → hết view giảm D1",
             "W1 ĐÓNG > 2,031 → hết view giảm tuần"]),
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
    return f"{g:,.0f}" if g >= 1000 else f"{g:,.1f}"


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
        x0 = trai if loai in ("short", "tranh") else x_t
        if loai == "tranh":
            for k in range(int(x0) - int(y(lo) - y(hi)), x_f, 12):
                dp.line((k, y(lo), k + (y(lo) - y(hi)), y(hi)), fill=MAU["tranh"] + (70,), width=1)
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
        d.rectangle((x - w * 0.36, vd - (vd - vt) * n["v"] / vmax, x + w * 0.36, vd), fill=mau + (0,) if False else
                    tuple(int(c + (255 - c) * 0.35) for c in mau))
        if n["mo"].hour == 7:
            d.text((x - 16, vd + 6), n["mo"].strftime("%d/%m"), font=F(13), fill=CHU_NHAT)
    d.text((trai, vt - 20), "Volume H4", font=F(13), fill=CHU_NHAT)

    # vạch T + ranh giới ngày trong vùng tương lai
    for yy in range(tren - 30, duoi, 10):
        d.line((x_t, yy, x_t, yy + 5), fill=(90, 100, 120), width=1)
    d.text((x_t + 6, tren - 28), f"T = {T_CAT:%d/%m %H:%M} VN · bên phải: dự kiến (trục giãn ×2)", font=F(13, True),
           fill=CHU)
    for ngay, nhan in ((dt.datetime(2026, 11, 20), "NGÀY MAI 20/11"), (dt.datetime(2026, 11, 21), "21/11")):
        xn = x_luc(ngay)
        for yy in range(tren - 8, duoi, 8):
            d.line((xn, yy, xn, yy + 4), fill=(170, 180, 195))
        d.text((xn + 5, tren - 8), nhan, font=F(13, True), fill=CHU_NHAT)
    d.text((x_t + 6, tren - 8), "HÔM NAY 19/11", font=F(13, True), fill=CHU_NHAT)
    x_d1 = x_luc(dt.datetime(2026, 11, 20, 7))
    d.text((x_d1 - 22, duoi + 4), "D1 đóng", font=F(12), fill=CHU_NHAT)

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
    for (xa, ya), (xb, yb) in zip(diem, diem[1:]):
        dai = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
        for k in range(0, int(dai), 12):
            p, q = k / dai, min(k + 7, dai) / dai
            d.line((xa + (xb - xa) * p, ya + (yb - ya) * p, xa + (xb - xa) * q, ya + (yb - ya) * q),
                   fill=MAU["duong"], width=3)
    (xa, ya), (xb, yb) = diem[-2], diem[-1]
    dai = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    ux, uy = (xb - xa) / dai, (yb - ya) / dai
    d.polygon([(xb, yb), (xb - 18 * ux - 8 * uy, yb - 18 * uy + 8 * ux), (xb - 18 * ux + 8 * uy, yb - 18 * uy - 8 * ux)],
              fill=MAU["duong"])
    for (x, yy), (_, g, nhan) in zip(diem[1:-1], kh["duong"][:-1]):
        d.ellipse((x - 4, yy - 4, x + 4, yy + 4), fill=MAU["duong"])
        if nhan:
            tw = d.textlength(nhan, font=F(13, True))
            xx, y2 = (x - tw / 2, yy - 24) if nhan.startswith("Chặng 1") else (x - tw - 10, yy + 6)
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
    if kh.get("ngoai_khung"):
        d.text((x_f + 10, duoi - 4), "↓ " + kh["ngoai_khung"], font=F(13, True), fill=MAU["dich"])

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
    cot = [("HÔM NAY 19/11", kh["hom_nay"], (245, 124, 0)), ("NGÀY MAI 20/11", kh["ngay_mai"], MAU["dich"]),
           ("ĐỔI KẾ HOẠCH KHI (nến ĐÓNG)", kh["doi"], (183, 28, 28))]
    rong = (W - 2 * trai + 40) / 3
    for k, (td, dong, mau) in enumerate(cot):
        x0 = trai - 20 + k * rong
        d.rounded_rectangle((x0, 935, x0 + rong - 14, 1052), radius=8, outline=mau, width=2, fill=(250, 251, 253))
        d.text((x0 + 12, 943), td, font=F(16, True), fill=mau)
        for j, s in enumerate(dong):
            d.text((x0 + 12, 970 + j * 25), "• " + s, font=F(14), fill=CHU)
    d.text((W - 20 - d.textlength(CHAN := "Nến Binance USDT-M perp đã đóng ≤ 19/11 11:00 VN · bot v5 · đường đi là kịch bản chính, "
                                  "không phải lời khuyên đầu tư", font=F(12)), 1060), CHAN, font=F(12), fill=CHU_NHAT)

    ra = GOC / f"bot_v5/doi_chieu/2026-11-19_{ma}.png"
    im.convert("RGB").save(ra)
    print(ra, "· đóng", so(c), "· EMA34/89/200 =", so(nen[-1]["e34"]), so(nen[-1]["e89"]), so(nen[-1]["e200"]))


if __name__ == "__main__":
    for ma in sys.argv[1:] or KE_HOACH:
        ve(ma, KE_HOACH[ma])
